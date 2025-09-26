from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_product_success():
    response = client.get("/products/1")
    assert response.status_code == 200
    assert response.json()["name"] == "Laptop"

def test_get_product_not_found():
    response = client.get("/products/999")
    assert response.status_code == 200
    assert "error" in response.json()
