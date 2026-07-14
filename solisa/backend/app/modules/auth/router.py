from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.modules.auth import service
from app.modules.auth.schemas import (
    LogoutIn,
    RefreshIn,
    RequestOtpIn,
    RequestOtpOut,
    TokenPair,
    VerifyOtpIn,
)

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/request-otp", response_model=RequestOtpOut, status_code=status.HTTP_200_OK)
async def request_otp(payload: RequestOtpIn, session: AsyncSession = Depends(get_db)) -> RequestOtpOut:
    expires_in_minutes = await service.request_otp(session, payload.phone)
    return RequestOtpOut(expires_in_minutes=expires_in_minutes)


@router.post("/verify-otp", response_model=TokenPair, status_code=status.HTTP_200_OK)
async def verify_otp(payload: VerifyOtpIn, session: AsyncSession = Depends(get_db)) -> TokenPair:
    return await service.verify_otp(session, payload.phone, payload.code)


@router.post("/refresh", response_model=TokenPair, status_code=status.HTTP_200_OK)
async def refresh(payload: RefreshIn, session: AsyncSession = Depends(get_db)) -> TokenPair:
    return await service.refresh_session(session, payload.refresh_token)


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout(payload: LogoutIn, session: AsyncSession = Depends(get_db)) -> None:
    await service.logout(session, payload.refresh_token)
