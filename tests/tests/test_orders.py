import pytest

class TestOrderEndpoints:
    def test_create_order(self, client, sample_order):
        response = client.post("/api/v1/orders", json=sample_order)
        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert "data" in body

    def test_get_order_status(self, client, sample_order):
        # First, create an order
        response = client.post("/api/v1/orders", json=sample_order)
        order_id = response.json()["data"]["id"]

        # Then, retrieve its status
        response = client.get(f"/api/v1/orders/{order_id}/status")
        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert body["data"]["id"] == order_id

    def test_get_order_status_not_found(self, client):
        response = client.get("/api/v1/orders/9999/status")
        assert response.status_code == 404
        body = response.json()
        assert body["success"] is False
