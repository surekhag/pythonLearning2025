from fastapi.testclient import TestClient
from main import app
import pytest
import respx
from httpx import Response

client = TestClient(app)

@respx.mock
def test_create_order_success():
    respx.get("http://localhost:8001/users/1").mock(return_value=Response(200, json={"id": 1, "name": "Alice"}))
    respx.get("http://localhost:8002/products/1").mock(return_value=Response(200, json={"id": 1, "name": "Laptop"}))
    response = client.post("/orders/?user_id=1&product_id=1")
    assert response.status_code == 200
    assert response.json()["user"]["name"] == "Alice"
    assert response.json()["product"]["name"] == "Laptop"

@respx.mock
def test_create_order_user_not_found():
    respx.get("http://localhost:8001/users/999").mock(return_value=Response(200, json={"error": "User not found"}))
    respx.get("http://localhost:8002/products/1").mock(return_value=Response(200, json={"id": 1, "name": "Laptop"}))
    response = client.post("/orders/?user_id=999&product_id=1")
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"

@respx.mock
def test_create_order_product_not_found():
    respx.get("http://localhost:8001/users/1").mock(return_value=Response(200, json={"id": 1, "name": "Alice"}))
    respx.get("http://localhost:8002/products/999").mock(return_value=Response(200, json={"error": "Product not found"}))
    response = client.post("/orders/?user_id=1&product_id=999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Product not found"
