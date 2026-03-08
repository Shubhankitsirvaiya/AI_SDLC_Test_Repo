import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models.member import Member
from app.schemas.member import MemberCreate
from app.services.member import create_member
from app.database import Base

# Setup test database
engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base.metadata.create_all(bind=engine)

@pytest.fixture(scope="module")
def db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

def test_create_member(db):
    member_data = MemberCreate(name="John Doe", email="john.doe@example.com")
    member = create_member(db, member_data)
    assert member.id is not None
    assert member.name == "John Doe"
    assert member.email == "john.doe@example.com"
