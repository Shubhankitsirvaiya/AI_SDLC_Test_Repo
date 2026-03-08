# Library API

## Setup
1. Clone the repository
2. Navigate to the project directory
3. Install dependencies: `pip install -r requirements.txt`
4. Run the application: `uvicorn app.main:app --reload`

## Usage
- Access the API documentation at `http://localhost:8000/docs`

## Architecture Diagram
```mermaid
graph TD
    A[Client] -->|HTTP Request| B[FastAPI Server]
    B -->|Route Request| C[API Router]
    C -->|CRUD Operation| D[Service Layer]
    D -->|DB Session| E[SQLAlchemy ORM]
    E -->|Execute Query| F[SQLite Database]
    F -->|Return Data| E
    E -->|Return Result| D
    D -->|Return Response| C
    C -->|Return Response| B
    B -->|HTTP Response| A
```

## Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/v1/books | List all books |
| POST | /api/v1/books | Add a new book |
| GET | /api/v1/books/{id} | Get book by id |
| PUT | /api/v1/books/{id} | Update a book |
| DELETE | /api/v1/books/{id} | Delete a book |
| GET | /api/v1/members | List all members |
| POST | /api/v1/members | Register a new member |