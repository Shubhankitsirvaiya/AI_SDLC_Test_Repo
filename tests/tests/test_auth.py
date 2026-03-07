import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

# Happy path test for user registration
@pytest.mark.asyncio
def test_register_user(client):
    response = client.post("/api/v1/auth/register")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "User registered successfully" in data["message"]

# Happy path test for user login
@pytest.mark.asyncio
def test_login_user(client):
    response = client.post("/api/v1/auth/login")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "User logged in successfully" in data["message"]

# Happy path test for refreshing token
@pytest.mark.asyncio
def test_refresh_token(client):
    response = client.post("/api/v1/auth/refresh")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "Token refreshed successfully" in data["message"]

# Happy path test for user logout
@pytest.mark.asyncio
def test_logout_user(client):
    response = client.post("/api/v1/auth/logout")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "User logged out successfully" in data["message"]