graph TD;
    A[Client] -->|HTTP Request| B[FastAPI Application];
    B -->|Route Handling| C[API Endpoints];
    C -->|Database Access| D[SQLAlchemy ORM];
    D -->|Query Execution| E[SQLite/PostgreSQL];
    C -->|Response| F[Client];