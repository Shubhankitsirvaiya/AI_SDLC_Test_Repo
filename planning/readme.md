# Library API

## Setup
1. Clone the repository
2. Navigate to the project directory
3. Install dependencies: `pip install -r requirements.txt`
4. Run the application: `uvicorn app.main:app --reload`

## Usage
- Access the API documentation at `http://localhost:8000/docs`
- Use the endpoints to manage books and members

## Architecture Diagram
```mermaid
graph TD;
    A[Client] -->|HTTP Request| B[FastAPI Application];
    B -->|Route Handling| C[API Endpoints];
    C -->|Database Access| D[SQLAlchemy ORM];
    D -->|Query Execution| E[SQLite/PostgreSQL];
    C -->|Response| F[Client];
```

## Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/v1/books | List all books |
| POST | /api/v1/books | Add a new book |
| GET | /api/v1/books/{id} | Get book by ID |
| PUT | /api/v1/books/{id} | Update a book |
| DELETE | /api/v1/books/{id} | Delete a book |
| GET | /api/v1/members | List all members |
| POST | /api/v1/members | Register a new member |