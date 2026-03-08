# Product Inventory and Order Management API

## Setup
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the application: `uvicorn app.main:app --reload`

## Usage
- Access the API documentation at `http://localhost:8000/docs`
- Use the provided endpoints to manage products and orders.

## Architecture Diagram
```mermaid
graph TD;
    A[Client] -->|HTTP Request| B[API Gateway];
    B --> C{Route Requests};
    C -->|GET /api/v1/products| D[Product Service];
    C -->|GET /api/v1/products/{id}| D;
    C -->|PATCH /api/v1/products/{id}/stock| D;
    C -->|POST /api/v1/orders| E[Order Service];
    C -->|GET /api/v1/orders/{id}/status| E;
    C -->|GET /api/v1/customers/{id}/orders| F[Customer Service];
    D --> G[SQLite Database];
    E --> G;
    F --> G;
```

## Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/v1/products | List all products with optional category filtering |
| GET | /api/v1/products/{id} | Get product by ID |
| PATCH | /api/v1/products/{id}/stock | Update stock quantity |
| POST | /api/v1/orders | Create new orders |
| GET | /api/v1/customers/{id}/orders | Get customer order history |
| GET | /api/v1/orders/{id}/status | Get order status |