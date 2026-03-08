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