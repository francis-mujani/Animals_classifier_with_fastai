from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies import get_current_user
from app.db.session import get_db
from app.modules.users.models import User
from app.modules.users.schemas import MeOut, UpdateMeIn

router = APIRouter(tags=["users"])


@router.get("/me", response_model=MeOut)
async def get_me(user: User = Depends(get_current_user)) -> User:
    return user


@router.patch("/me", response_model=MeOut)
async def update_me(
    payload: UpdateMeIn,
    user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_db),
) -> User:
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(user, field, value)
    await session.commit()
    await session.refresh(user)
    return user
