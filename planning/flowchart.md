graph TD;
    A[Client] -->|Request| B[API Gateway]
    B -->|Route| C[Authentication Service]
    B -->|Route| D[Product Service]
    B -->|Route| E[Customer Service]
    B -->|Route| F[Order Service]
    B -->|Route| G[Dashboard Service]
    C -->|JWT| A
    D -->|CRUD Operations| H[(SQLite Database)]
    E -->|CRUD Operations| H
    F -->|CRUD Operations| H
    G -->|Metrics| H