from datetime import datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.enums import UserRole, UserStatus
from app.db.base import utcnow
from app.modules.auth.models import OtpCode, RefreshToken
from app.modules.users.models import User


async def get_user_by_phone(session: AsyncSession, phone: str) -> User | None:
    result = await session.execute(select(User).where(User.phone == phone))
    return result.scalar_one_or_none()


async def get_user_by_id(session: AsyncSession, user_id: str) -> User | None:
    result = await session.execute(select(User).where(User.id == user_id))
    return result.scalar_one_or_none()


async def create_citizen_user(session: AsyncSession, phone: str) -> User:
    user = User(phone=phone, role=UserRole.CITIZEN, status=UserStatus.ACTIVE)
    session.add(user)
    await session.flush()
    return user


async def count_recent_otp_requests(session: AsyncSession, phone: str, since: datetime) -> int:
    result = await session.execute(
        select(OtpCode).where(OtpCode.phone == phone, OtpCode.created_at >= since)
    )
    return len(result.scalars().all())


async def create_otp_code(session: AsyncSession, phone: str, code_hash: str, expires_at: datetime) -> OtpCode:
    otp = OtpCode(phone=phone, code_hash=code_hash, expires_at=expires_at)
    session.add(otp)
    await session.flush()
    return otp


async def get_latest_active_otp(session: AsyncSession, phone: str) -> OtpCode | None:
    result = await session.execute(
        select(OtpCode)
        .where(OtpCode.phone == phone, OtpCode.consumed_at.is_(None))
        .order_by(OtpCode.created_at.desc())
        .limit(1)
    )
    return result.scalar_one_or_none()


async def create_refresh_token(
    session: AsyncSession, user_id: str, token_hash: str, expires_at: datetime
) -> RefreshToken:
    token = RefreshToken(user_id=user_id, token_hash=token_hash, expires_at=expires_at)
    session.add(token)
    await session.flush()
    return token


async def get_refresh_token_by_hash(session: AsyncSession, token_hash: str) -> RefreshToken | None:
    result = await session.execute(select(RefreshToken).where(RefreshToken.token_hash == token_hash))
    return result.scalar_one_or_none()


async def revoke_refresh_token(session: AsyncSession, token: RefreshToken, replaced_by_id: str | None = None) -> None:
    token.revoked_at = utcnow()
    token.replaced_by_token_id = replaced_by_id
    await session.flush()
