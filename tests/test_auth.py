import pytest
from fastapi.testclient import TestClient
from app.schemas.user import UserCreate


def test_register_user(client: TestClient, test_user_data):
    """Test user registration."""
    response = client.post("/api/v1/auth/register", json=test_user_data)
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == test_user_data["username"]
    assert data["email"] == test_user_data["email"]
    assert "id" in data
    assert "hashed_password" not in data


def test_register_duplicate_email(client: TestClient, test_user_data):
    """Test registration with duplicate email."""
    # Register first user
    client.post("/api/v1/auth/register", json=test_user_data)
    
    # Try to register with same email
    duplicate_data = test_user_data.copy()
    duplicate_data["username"] = "different_username"
    response = client.post("/api/v1/auth/register", json=duplicate_data)
    assert response.status_code == 400
    assert "Email already registered" in response.json()["detail"]


def test_register_duplicate_username(client: TestClient, test_user_data):
    """Test registration with duplicate username."""
    # Register first user
    client.post("/api/v1/auth/register", json=test_user_data)
    
    # Try to register with same username
    duplicate_data = test_user_data.copy()
    duplicate_data["email"] = "different@example.com"
    response = client.post("/api/v1/auth/register", json=duplicate_data)
    assert response.status_code == 400
    assert "Username already taken" in response.json()["detail"]


def test_login_user(client: TestClient, test_user_data):
    """Test user login."""
    # Register user first
    client.post("/api/v1/auth/register", json=test_user_data)
    
    # Login
    login_data = {
        "username": test_user_data["username"],
        "password": test_user_data["password"]
    }
    response = client.post("/api/v1/auth/login", data=login_data)
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_invalid_credentials(client: TestClient, test_user_data):
    """Test login with invalid credentials."""
    # Register user first
    client.post("/api/v1/auth/register", json=test_user_data)
    
    # Try to login with wrong password
    login_data = {
        "username": test_user_data["username"],
        "password": "wrongpassword"
    }
    response = client.post("/api/v1/auth/login", data=login_data)
    assert response.status_code == 401
    assert "Incorrect username or password" in response.json()["detail"]


def test_get_current_user(client: TestClient, test_user_data):
    """Test getting current user information."""
    # Register user
    client.post("/api/v1/auth/register", json=test_user_data)
    
    # Login to get token
    login_data = {
        "username": test_user_data["username"],
        "password": test_user_data["password"]
    }
    login_response = client.post("/api/v1/auth/login", data=login_data)
    token = login_response.json()["access_token"]
    
    # Get current user
    headers = {"Authorization": f"Bearer {token}"}
    response = client.get("/api/v1/auth/me", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == test_user_data["username"]
    assert data["email"] == test_user_data["email"]
