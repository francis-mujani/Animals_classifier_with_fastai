import os

os.environ["APP_ENV"] = "local"
os.environ["OTP_PROVIDER"] = "mock"
os.environ["DATABASE_URL"] = "sqlite+aiosqlite:///./_test_solisa.db"
os.environ["JWT_SECRET"] = "test-secret"
os.environ["OTP_REQUEST_MAX_PER_HOUR"] = "5"
os.environ["OTP_MAX_ATTEMPTS"] = "5"
os.environ["OTP_TTL_MINUTES"] = "5"

import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient

from app.core.config import get_settings

get_settings.cache_clear()

from app.db import models_registry  # noqa: F401,E402
from app.db.base import Base  # noqa: E402
from app.db.session import get_engine  # noqa: E402
from app.main import app  # noqa: E402


@pytest_asyncio.fixture(autouse=True)
async def _prepare_database():
    engine = get_engine()
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest_asyncio.fixture
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac


@pytest.fixture(autouse=True, scope="session")
def _cleanup_test_db_file():
    yield
    try:
        os.remove("./_test_solisa.db")
    except FileNotFoundError:
        pass
