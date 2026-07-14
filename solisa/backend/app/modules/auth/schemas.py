from pydantic import BaseModel, Field, field_validator

PHONE_PATTERN_MIN_DIGITS = 8


class RequestOtpIn(BaseModel):
    phone: str = Field(min_length=8, max_length=20)

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value: str) -> str:
        stripped = value.strip()
        digits = stripped[1:] if stripped.startswith("+") else stripped
        if not digits.isdigit() or len(digits) < PHONE_PATTERN_MIN_DIGITS:
            raise ValueError("invalid_phone_number")
        return stripped


class VerifyOtpIn(BaseModel):
    phone: str = Field(min_length=8, max_length=20)
    code: str = Field(min_length=6, max_length=6)


class RefreshIn(BaseModel):
    refresh_token: str


class LogoutIn(BaseModel):
    refresh_token: str


class TokenPair(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class RequestOtpOut(BaseModel):
    expires_in_minutes: int
