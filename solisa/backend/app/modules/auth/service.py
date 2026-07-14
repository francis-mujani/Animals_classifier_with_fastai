from datetime import timedelta

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import get_settings
from app.core.enums import UserStatus
from app.core.exceptions import (
    InvalidOtp,
    InvalidRefreshToken,
    OtpExpired,
    TooManyOtpRequests,
    UserBlocked,
)
from app.core.security import (
    create_access_token,
    generate_otp_code,
    generate_refresh_token,
    hash_otp_code,
    hash_refresh_token,
)
from app.db.base import utcnow
from app.modules.auth import repository
from app.modules.auth.otp_provider import get_otp_provider
from app.modules.auth.schemas import TokenPair
from app.modules.users.models import User


async def request_otp(session: AsyncSession, phone: str) -> int:
    settings = get_settings()
    since = utcnow() - timedelta(hours=1)
    recent_count = await repository.count_recent_otp_requests(session, phone, since)
    if recent_count >= settings.otp_request_max_per_hour:
        raise TooManyOtpRequests()

    provider = get_otp_provider()
    code = provider.fixed_code() or generate_otp_code()
    expires_at = utcnow() + timedelta(minutes=settings.otp_ttl_minutes)

    await repository.create_otp_code(session, phone, hash_otp_code(code), expires_at)
    await provider.send(phone, code)
    await session.commit()
    return settings.otp_ttl_minutes


async def _issue_token_pair(session: AsyncSession, user: User) -> TokenPair:
    settings = get_settings()
    access_token = create_access_token(user_id=user.id, role=user.role.value)
    refresh_token = generate_refresh_token()
    expires_at = utcnow() + timedelta(days=settings.refresh_token_days)
    await repository.create_refresh_token(session, user.id, hash_refresh_token(refresh_token), expires_at)
    return TokenPair(access_token=access_token, refresh_token=refresh_token)


async def verify_otp(session: AsyncSession, phone: str, code: str) -> TokenPair:
    settings = get_settings()
    otp = await repository.get_latest_active_otp(session, phone)
    if otp is None:
        raise InvalidOtp()

    if otp.expires_at < utcnow():
        raise OtpExpired()

    if otp.attempts >= settings.otp_max_attempts:
        raise InvalidOtp("Nombre maximal de tentatives atteint pour ce code.")

    if otp.code_hash != hash_otp_code(code):
        otp.attempts += 1
        await session.commit()
        raise InvalidOtp()

    otp.consumed_at = utcnow()

    user = await repository.get_user_by_phone(session, phone)
    if user is None:
        user = await repository.create_citizen_user(session, phone)

    if user.status in (UserStatus.BLOCKED, UserStatus.SUSPENDED, UserStatus.DELETED):
        raise UserBlocked()

    tokens = await _issue_token_pair(session, user)
    await session.commit()
    return tokens


async def refresh_session(session: AsyncSession, refresh_token: str) -> TokenPair:
    token_hash = hash_refresh_token(refresh_token)
    stored = await repository.get_refresh_token_by_hash(session, token_hash)
    if stored is None:
        raise InvalidRefreshToken()

    if stored.revoked_at is not None:
        # Réutilisation d'un refresh token déjà révoqué : signal de compromission possible.
        raise InvalidRefreshToken()

    if stored.expires_at < utcnow():
        raise InvalidRefreshToken()

    user = await repository.get_user_by_id(session, stored.user_id)
    if user is None or user.status in (UserStatus.BLOCKED, UserStatus.SUSPENDED, UserStatus.DELETED):
        raise UserBlocked()

    tokens = await _issue_token_pair(session, user)
    new_hash = hash_refresh_token(tokens.refresh_token)
    new_stored = await repository.get_refresh_token_by_hash(session, new_hash)
    await repository.revoke_refresh_token(session, stored, replaced_by_id=new_stored.id if new_stored else None)
    await session.commit()
    return tokens


async def logout(session: AsyncSession, refresh_token: str) -> None:
    token_hash = hash_refresh_token(refresh_token)
    stored = await repository.get_refresh_token_by_hash(session, token_hash)
    if stored is not None and stored.revoked_at is None:
        await repository.revoke_refresh_token(session, stored)
        await session.commit()
