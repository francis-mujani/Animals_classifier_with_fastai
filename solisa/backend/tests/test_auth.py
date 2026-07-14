from datetime import timedelta

from sqlalchemy import select

from app.db.base import utcnow
from app.db.session import get_session_factory
from app.modules.auth.models import OtpCode

PHONE = "+243900000001"
FIXED_CODE = "123456"


async def _request_otp(client, phone: str = PHONE):
    return await client.post("/api/v1/auth/request-otp", json={"phone": phone})


async def test_request_otp_then_verify_creates_session(client):
    resp = await _request_otp(client)
    assert resp.status_code == 200
    assert resp.json()["expires_in_minutes"] == 5

    resp = await client.post(
        "/api/v1/auth/verify-otp", json={"phone": PHONE, "code": FIXED_CODE}
    )
    assert resp.status_code == 200
    body = resp.json()
    assert "access_token" in body
    assert "refresh_token" in body
    assert body["token_type"] == "bearer"


async def test_verify_otp_with_wrong_code_is_rejected(client):
    await _request_otp(client)
    resp = await client.post(
        "/api/v1/auth/verify-otp", json={"phone": PHONE, "code": "000000"}
    )
    assert resp.status_code == 400
    assert resp.json()["error"]["code"] == "INVALID_OTP"


async def test_verify_otp_expired_is_rejected(client):
    await _request_otp(client)

    session_factory = get_session_factory()
    async with session_factory() as session:
        result = await session.execute(select(OtpCode).where(OtpCode.phone == PHONE))
        otp = result.scalar_one()
        otp.expires_at = utcnow() - timedelta(minutes=1)
        await session.commit()

    resp = await client.post(
        "/api/v1/auth/verify-otp", json={"phone": PHONE, "code": FIXED_CODE}
    )
    assert resp.status_code == 400
    assert resp.json()["error"]["code"] == "OTP_EXPIRED"


async def test_second_login_reuses_same_user(client):
    await _request_otp(client)
    first = await client.post(
        "/api/v1/auth/verify-otp", json={"phone": PHONE, "code": FIXED_CODE}
    )
    access_token = first.json()["access_token"]
    me = await client.get(
        "/api/v1/me", headers={"Authorization": f"Bearer {access_token}"}
    )
    assert me.status_code == 200
    first_user_id = me.json()["id"]

    await _request_otp(client)
    second = await client.post(
        "/api/v1/auth/verify-otp", json={"phone": PHONE, "code": FIXED_CODE}
    )
    access_token_2 = second.json()["access_token"]
    me2 = await client.get(
        "/api/v1/me", headers={"Authorization": f"Bearer {access_token_2}"}
    )
    assert me2.json()["id"] == first_user_id


async def test_me_requires_authentication(client):
    resp = await client.get("/api/v1/me")
    assert resp.status_code == 401
    assert resp.json()["error"]["code"] == "NOT_AUTHENTICATED"


async def test_refresh_rotates_token_and_old_one_becomes_invalid(client):
    await _request_otp(client)
    tokens = (
        await client.post("/api/v1/auth/verify-otp", json={"phone": PHONE, "code": FIXED_CODE})
    ).json()

    refreshed = await client.post(
        "/api/v1/auth/refresh", json={"refresh_token": tokens["refresh_token"]}
    )
    assert refreshed.status_code == 200
    new_tokens = refreshed.json()
    assert new_tokens["refresh_token"] != tokens["refresh_token"]

    reuse_attempt = await client.post(
        "/api/v1/auth/refresh", json={"refresh_token": tokens["refresh_token"]}
    )
    assert reuse_attempt.status_code == 401
    assert reuse_attempt.json()["error"]["code"] == "INVALID_REFRESH_TOKEN"


async def test_logout_revokes_refresh_token(client):
    await _request_otp(client)
    tokens = (
        await client.post("/api/v1/auth/verify-otp", json={"phone": PHONE, "code": FIXED_CODE})
    ).json()

    logout_resp = await client.post(
        "/api/v1/auth/logout", json={"refresh_token": tokens["refresh_token"]}
    )
    assert logout_resp.status_code == 204

    refresh_resp = await client.post(
        "/api/v1/auth/refresh", json={"refresh_token": tokens["refresh_token"]}
    )
    assert refresh_resp.status_code == 401


async def test_invalid_phone_number_is_rejected(client):
    resp = await _request_otp(client, phone="abc")
    assert resp.status_code == 422


async def test_otp_request_rate_limited(client):
    settings_max = 5
    for _ in range(settings_max):
        resp = await _request_otp(client)
        assert resp.status_code == 200

    resp = await _request_otp(client)
    assert resp.status_code == 429
    assert resp.json()["error"]["code"] == "TOO_MANY_OTP_REQUESTS"


async def test_health_endpoints(client):
    live = await client.get("/health/live")
    assert live.status_code == 200

    ready = await client.get("/health/ready")
    assert ready.status_code == 200
