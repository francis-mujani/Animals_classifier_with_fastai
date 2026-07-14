from pydantic import BaseModel, ConfigDict


class MeOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    phone: str | None
    display_name: str | None
    province: str | None
    city: str | None
    language: str | None
    role: str


class UpdateMeIn(BaseModel):
    display_name: str | None = None
    province: str | None = None
    city: str | None = None
    language: str | None = None
