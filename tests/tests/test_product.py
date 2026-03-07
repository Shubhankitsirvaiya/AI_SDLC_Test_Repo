import pytest
from httpx import AsyncClient
from app.models.product import Product

@pytest.mark.asyncio
async def test_add_stock(client: AsyncClient, sample_product: Product):
    response = await client.post(f"/api/v1/products/{sample_product.id}/add-stock", json={"quantity": 10})
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["message"] == "Stock added successfully"
    assert data["data"]["stock_level"] == sample_product.stock_level + 10

@pytest.mark.asyncio
async def test_deduct_stock(client: AsyncClient, sample_product: Product):
    response = await client.post(f"/api/v1/products/{sample_product.id}/deduct-stock", json={"quantity": 10})
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["message"] == "Stock deducted successfully"
    assert data["data"]["stock_level"] == sample_product.stock_level - 10

@pytest.mark.asyncio
async def test_get_stock_level(client: AsyncClient, sample_product: Product):
    response = await client.get(f"/api/v1/products/{sample_product.id}/stock-level")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["message"] == "Stock level retrieved"
    assert data["data"]["stock_level"] == sample_product.stock_level

@pytest.mark.asyncio
async def test_get_low_stock_alerts(client: AsyncClient, sample_product: Product):
    response = await client.get("/api/v1/products/low-stock?threshold=150")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["message"] == "Low stock alerts retrieved"
    assert len(data["data"]) == 1
    assert data["data"][0]["id"] == str(sample_product.id)

@pytest.mark.asyncio
async def test_bulk_update_prices(client: AsyncClient, sample_product: Product):
    updates = [{"product_id": str(sample_product.id), "new_price": 15.99}]
    response = await client.patch("/api/v1/products/bulk-update-prices", json={"updates": updates})
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["message"] == "Prices updated successfully"
    assert data["data"][0]["price"] == 15.99

@pytest.mark.asyncio
async def test_add_stock_product_not_found(client: AsyncClient):
    response = await client.post("/api/v1/products/non-existent-id/add-stock", json={"quantity": 10})
    assert response.status_code == 404
    data = response.json()
    assert data["success"] is False
    assert data["message"] == "Product not found"

@pytest.mark.asyncio
async def test_deduct_stock_insufficient(client: AsyncClient, sample_product: Product):
    response = await client.post(f"/api/v1/products/{sample_product.id}/deduct-stock", json={"quantity": 200})
    assert response.status_code == 400
    data = response.json()
    assert data["success"] is False
    assert data["message"] == "Insufficient stock"

@pytest.mark.asyncio
async def test_auth_required(client: AsyncClient):
    response = await client.post("/api/v1/products/non-existent-id/add-stock", json={"quantity": 10})
    assert response.status_code == 401
    data = response.json()
    assert data["success"] is False
    assert data["message"] == "Could not validate credentials"
