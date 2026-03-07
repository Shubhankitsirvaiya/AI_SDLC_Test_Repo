# Inventory Management API

## Setup
1. Clone the repository
2. Create a virtual environment and activate it
3. Install dependencies: `pip install -r requirements.txt`
4. Set up the database: `alembic upgrade head`
5. Run the application: `uvicorn app.main:app --reload`

## Usage
- Access the API documentation at `http://localhost:8000/docs`
- Use the provided endpoints for managing inventory

## Architecture Diagram
```mermaid
graph TD;
    A[Client] -->|HTTP Request| B[FastAPI]
    B -->|JWT Auth| C[Authentication Middleware]
    C -->|Authorized| D[API Endpoints]
    D -->|DB Operations| E[SQLAlchemy ORM]
    E -->|Query| F[SQLite/PostgreSQL]
    D -->|Response| G[Client]
```

## Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/products/{product_id}/add-stock` | Add stock to a product |
| POST | `/products/{product_id}/deduct-stock` | Deduct stock on purchase |
| GET | `/products/{product_id}/stock-level` | Get current stock levels |
| GET | `/products/low-stock` | Get low-stock alerts |
| PATCH | `/products/bulk-update-prices` | Bulk-update prices |