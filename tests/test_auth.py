"""Auth endpoint tests."""
import pytest
from httpx import AsyncClient

from app.main import app


@pytest.mark.asyncio
async def test_health():
    async with AsyncClient(app=app, base_url="http://test") as client:
        resp = await client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"


@pytest.mark.asyncio
async def test_register_and_login(async_db):
    async with AsyncClient(app=app, base_url="http://test") as client:
        # Register
        resp = await client.post("/api/v1/auth/register", json={
            "email": "test@example.com",
            "username": "testuser",
            "password": "SecurePass1",
        })
        assert resp.status_code == 201
        data = resp.json()
        assert data["email"] == "test@example.com"

        # Login
        resp = await client.post("/api/v1/auth/login", json={
            "email": "test@example.com",
            "password": "SecurePass1",
        })
        assert resp.status_code == 200
        tokens = resp.json()
        assert "access_token" in tokens
        assert "refresh_token" in tokens

        # Get /me
        resp = await client.get(
            "/api/v1/users/me",
            headers={"Authorization": f"Bearer {tokens['access_token']}"},
        )
        assert resp.status_code == 200
        assert resp.json()["username"] == "testuser"
