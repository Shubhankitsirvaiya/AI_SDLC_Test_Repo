import pytest
from fastapi.testclient import TestClient
from app.main import app
from uuid import uuid4

client = TestClient(app)

# Happy path test for creating an order
@pytest.mark.asyncio
def test_create_order(client, db_session):
    response = client.post(
        "/api/v1/orders",
        json={
            "customer_id": str(uuid4()),
            "line_items": [{"product_id": str(uuid4()), "quantity": 1}],
            "tax_rate": 0.1
        },
        headers={"Authorization": "Bearer testtoken"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "Order created successfully" in data["message"]
    assert "data" in data

# Error path test for creating an order with invalid data
@pytest.mark.asyncio
def test_create_order_invalid_data(client):
    response = client.post(
        "/api/v1/orders",
        json={},
        headers={"Authorization": "Bearer testtoken"}
    )
    assert response.status_code == 400
    data = response.json()
    assert data["success"] is False
    assert "message" in data

# Happy path test for updating order status
@pytest.mark.asyncio
def test_update_order_status(client, sample_order):
    response = client.patch(
        f"/api/v1/orders/{sample_order.id}/status",
        json={"status": "shipped"},
        headers={"Authorization": "Bearer testtoken"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "Order status updated successfully" in data["message"]
    assert "data" in data

# Error path test for updating order status with invalid order ID
@pytest.mark.asyncio
def test_update_order_status_invalid_id(client):
    response = client.patch(
        f"/api/v1/orders/{uuid4()}/status",
        json={"status": "shipped"},
        headers={"Authorization": "Bearer testtoken"}
    )
    assert response.status_code == 400
    data = response.json()
    assert data["success"] is False
    assert "message" in data

# Auth test for creating an order without token
@pytest.mark.asyncio
def test_create_order_no_auth(client):
    response = client.post(
        "/api/v1/orders",
        json={
            "customer_id": str(uuid4()),
            "line_items": [{"product_id": str(uuid4()), "quantity": 1}],
            "tax_rate": 0.1
        }
    )
    assert response.status_code == 401
    data = response.json()
    assert data["success"] is False
    assert "message" in data