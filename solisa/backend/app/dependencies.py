from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.enums import UserStatus
from app.core.exceptions import Forbidden, NotAuthenticated, UserBlocked
from app.core.security import decode_access_token
from app.db.session import get_db
from app.modules.auth.repository import get_user_by_id
from app.modules.users.models import User

bearer_scheme = HTTPBearer(auto_error=False)


async def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    session: AsyncSession = Depends(get_db),
) -> User:
    if credentials is None:
        raise NotAuthenticated()

    try:
        payload = decode_access_token(credentials.credentials)
    except ValueError as exc:
        raise NotAuthenticated() from exc

    user = await get_user_by_id(session, payload["sub"])
    if user is None:
        raise NotAuthenticated()

    if user.status in (UserStatus.BLOCKED, UserStatus.SUSPENDED, UserStatus.DELETED):
        raise UserBlocked()

    return user


def require_roles(*roles: str):
    async def _dependency(user: User = Depends(get_current_user)) -> User:
        if user.role.value not in roles:
            raise Forbidden()
        return user

    return _dependency
