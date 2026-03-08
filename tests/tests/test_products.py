import pytest

class TestProductEndpoints:
    def test_list_products(self, client):
        response = client.get("/api/v1/products")
        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert "data" in body
        assert isinstance(body["data"], list)

    def test_get_product_by_id(self, client, sample_product):
        # First, create a product
        response = client.post("/api/v1/products", json=sample_product)
        product_id = response.json()["data"]["id"]

        # Then, retrieve it by ID
        response = client.get(f"/api/v1/products/{product_id}")
        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert body["data"]["id"] == product_id

    def test_update_product_stock(self, client, sample_product):
        # First, create a product
        response = client.post("/api/v1/products", json=sample_product)
        product_id = response.json()["data"]["id"]

        # Then, update its stock
        response = client.patch(f"/api/v1/products/{product_id}/stock", json={"quantity": 50})
        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert body["data"]["stock_quantity"] == 50

    def test_get_product_not_found(self, client):
        response = client.get("/api/v1/products/9999")
        assert response.status_code == 404
        body = response.json()
        assert body["success"] is False

    def test_update_product_stock_not_found(self, client):
        response = client.patch("/api/v1/products/9999/stock", json={"quantity": 50})
        assert response.status_code == 404
        body = response.json()
        assert body["success"] is False
