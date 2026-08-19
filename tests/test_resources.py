from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

# Helper function để lấy token
def get_token(username, password):
    res = client.post("/api/auth/login", data={"username": username, "password": password})
    return res.json()["access_token"]

def test_admin_can_create_assignment():
    token = get_token("admin1", "123456")
    headers = {"Authorization": f"Bearer {token}"}
    data = {"title": "Test Title", "description": "Test Desc", "due_date": "2026-10-10"}
    
    response = client.post("/api/assignments/", json=data, headers=headers)
    assert response.status_code == 200

def test_user_cannot_create_assignment():
    # Role checker chặn user truy cập endpoint của admin (Lỗi 403)
    token = get_token("student1", "123456")
    headers = {"Authorization": f"Bearer {token}"}
    data = {"title": "Test", "description": "Test", "due_date": "2026-10-10"}
    
    response = client.post("/api/assignments/", json=data, headers=headers)
    assert response.status_code == 403