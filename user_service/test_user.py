from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_user_success():
    response = client.get("/users/1")
    assert response.status_code == 200
    assert response.json()["name"] == "Alice"

def test_get_user_not_found():
    response = client.get("/users/999")
    assert response.status_code == 200
    assert "error" in response.json()
