# Product Inventory and Order Management API

## Setup Instructions
1. Clone the repository.
2. Install dependencies using `pip install -r requirements.txt`.
3. Set up the database by running `alembic upgrade head`.
4. Start the server with `uvicorn app.main:app --reload`.

## Usage
Access the API documentation at `http://localhost:8000/docs`.

## Architecture Diagram
![Architecture Diagram](architecture-diagram.png)

## Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /products | List all products |
| GET | /products?category={category} | Search products by category |
| GET | /products/{product_id} | Get single product |
| POST | /products | Create new product |
| PATCH | /products/{product_id}/stock | Update stock quantity |
| PATCH | /products/{product_id}/deactivate | Deactivate product |
| GET | /customers | List customers |
| GET | /customers/{customer_id} | Get customer by ID |
| POST | /customers | Create new customer |
| PATCH | /customers/{customer_id} | Update customer info |
| POST | /orders | Place new order |
| GET | /orders | List orders |
| GET | /orders/{order_id} | Get order details |
| PATCH | /orders/{order_id}/status | Update order status |
| GET | /dashboard | Get dashboard metrics |