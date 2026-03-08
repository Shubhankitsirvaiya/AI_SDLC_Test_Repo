graph TD;
    A[Client] -->|HTTP Request| B[FastAPI Application];
    B -->|Route Handling| C[API Endpoints];
    C -->|Database Session| D[SQLAlchemy ORM];
    D -->|SQL Queries| E[SQLite/PostgreSQL];
    E -->|Query Results| D;
    D -->|Response Data| C;
    C -->|HTTP Response| A;