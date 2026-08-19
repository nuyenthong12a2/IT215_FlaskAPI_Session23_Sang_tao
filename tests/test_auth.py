from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_login_success():
    response = client.post("/api/auth/login", data={"username": "admin1", "password": "123456"})
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_login_fail():
    response = client.post("/api/auth/login", data={"username": "admin1", "password": "wrongpassword"})
    assert response.status_code == 401

def test_login_banned_user():
    response = client.post("/api/auth/login", data={"username": "student_banned", "password": "123456"})
    assert response.status_code == 403