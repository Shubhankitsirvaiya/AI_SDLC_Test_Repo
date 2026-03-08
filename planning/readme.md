# Library API

## Setup Instructions
1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run the application: `uvicorn app.main:app --reload`

## Usage
- Access the API documentation at `http://localhost:8000/docs`

## Architecture Diagram
```mermaid
graph TD;
    A[Client] -->|HTTP Request| B[FastAPI Application];
    B -->|Route Handling| C[API Endpoints];
    C -->|Database Session| D[SQLAlchemy ORM];
    D -->|SQL Queries| E[SQLite/PostgreSQL];
    E -->|Query Results| D;
    D -->|Response Data| C;
    C -->|HTTP Response| A;
```

## Endpoints
| Method | Endpoint               | Description              |
|--------|------------------------|--------------------------|
| GET    | /api/v1/books          | List all books           |
| POST   | /api/v1/books          | Add a new book           |
| GET    | /api/v1/books/{id}     | Get book by ID           |
| PUT    | /api/v1/books/{id}     | Update a book            |
| DELETE | /api/v1/books/{id}     | Delete a book            |
| GET    | /api/v1/members        | List all members         |
| POST   | /api/v1/members        | Register a new member    |