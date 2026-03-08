import pytest

class TestCustomerEndpoints:
    def test_get_customer_orders(self, client, sample_customer, sample_order):
        # First, create a customer
        response = client.post("/api/v1/customers", json=sample_customer)
        customer_id = response.json()["data"]["id"]

        # Create an order for the customer
        sample_order["customer_id"] = customer_id
        client.post("/api/v1/orders", json=sample_order)

        # Then, retrieve the customer's orders
        response = client.get(f"/api/v1/customers/{customer_id}/orders")
        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert isinstance(body["data"], list)

    def test_get_customer_orders_not_found(self, client):
        response = client.get("/api/v1/customers/9999/orders")
        assert response.status_code == 404
        body = response.json()
        assert body["success"] is False
