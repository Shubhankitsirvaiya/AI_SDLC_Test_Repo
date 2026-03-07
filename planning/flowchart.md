graph TD;
    A[Client] -->|HTTP Request| B[FastAPI]
    B -->|JWT Auth| C[Authentication Middleware]
    C -->|Authorized| D[API Endpoints]
    D -->|DB Operations| E[SQLAlchemy ORM]
    E -->|Query| F[SQLite/PostgreSQL]
    D -->|Response| G[Client]