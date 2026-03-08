import pytest
from sqlalchemy.orm import Session
from conftest import Member

# Inline service functions

def create_member(db: Session, name: str, email: str):
    member = Member(name=name, email=email)
    db.add(member)
    db.commit()
    db.refresh(member)
    return member

def get_member(db: Session, member_id: int):
    return db.query(Member).filter(Member.id == member_id).first()

def test_create_member(db_session):
    member = create_member(db_session, "John Doe", "john.doe@example.com")
    assert member.id is not None
    assert member.name == "John Doe"
    assert member.email == "john.doe@example.com"

def test_get_member(db_session):
    member = create_member(db_session, "Jane Doe", "jane.doe@example.com")
    fetched_member = get_member(db_session, member.id)
    assert fetched_member is not None
    assert fetched_member.name == "Jane Doe"
