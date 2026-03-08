import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import Base, get_db

# Create a new database session for testing
@pytest.fixture(scope="module")
def client():
    # Use an in-memory SQLite database for testing
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

    # Create tables
    Base.metadata.create_all(bind=engine)

    # Dependency override
    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as client:
        yield client

@pytest.fixture
def sample_product():
    return {
        "name": "Test Product",
        "description": "A product for testing",
        "price": 29.99,
        "category": "Test Category",
        "stock_quantity": 100
    }

@pytest.fixture
def sample_customer():
    return {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john.doe@example.com",
        "phone": "1234567890"
    }

@pytest.fixture
def sample_order(sample_customer, sample_product):
    return {
        "customer_id": 1,
        "product_id": 1,
        "quantity": 2,
        "total_price": 59.98,
        "status": "pending"
    }