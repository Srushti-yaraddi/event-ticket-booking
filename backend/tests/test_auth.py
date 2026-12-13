
from fastapi.testclient import TestClient
from app.main import app
from uuid import uuid4

client = TestClient(app)


def test_user_registration():
    email = f"user_{uuid4().hex[:10]}@gmail.com"

    response = client.post(
        "/api/auth/register",
        json={
            "name": "Test User",
            "email": email,
            "password": "Test@12345"
        }
    )

    assert response.status_code == 201
    assert response.json()["email"] == email


def test_duplicate_email_registration():
    email = f"duplicate_{uuid4().hex[:10]}@gmail.com"

    user_data = {
        "name": "Test User",
        "email": email,
        "password": "Test@12345"
    }

    client.post("/api/auth/register", json=user_data)

    response = client.post(
        "/api/auth/register",
        json=user_data
    )

    assert response.status_code == 409


def test_user_login():
    email = f"login_{uuid4().hex[:10]}@gmail.com"

    client.post(
        "/api/auth/register",
        json={
            "name": "Login User",
            "email": email,
            "password": "Test@12345"
        }
    )

    response = client.post(
        "/api/auth/login",
        data={
            "username": email,
            "password": "Test@12345"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_login_with_wrong_password():
    email = f"wrong_{uuid4().hex[:10]}@gmail.com"

    client.post(
        "/api/auth/register",
        json={
            "name": "Test User",
            "email": email,
            "password": "Test@12345"
        }
    )

    response = client.post(
        "/api/auth/login",
        data={
            "username": email,
            "password": "WrongPassword123"
        }
    )

    assert response.status_code == 401
