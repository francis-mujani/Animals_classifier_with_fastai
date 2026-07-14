from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_env: str = "local"
    database_url: str = "postgresql+psycopg://solisa:solisa@localhost:5432/solisa"

    jwt_secret: str = "change-me"
    jwt_issuer: str = "solisa"
    jwt_audience: str = "solisa-mobile"
    jwt_algorithm: str = "HS256"
    access_token_minutes: int = 15
    refresh_token_days: int = 30

    otp_provider: str = "mock"
    otp_ttl_minutes: int = 5
    otp_max_attempts: int = 5
    otp_request_max_per_hour: int = 5

    firebase_enabled: bool = False

    cors_origins: str = "http://localhost:3000"

    log_level: str = "INFO"

    @property
    def cors_origins_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
