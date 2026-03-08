import pytest
from sqlalchemy.orm import Session
from conftest import Book

# Inline service functions

def create_book(db: Session, title: str, author: str, isbn: str, available: bool = True):
    book = Book(title=title, author=author, isbn=isbn, available=available)
    db.add(book)
    db.commit()
    db.refresh(book)
    return book

def get_book(db: Session, book_id: int):
    return db.query(Book).filter(Book.id == book_id).first()

def update_book(db: Session, book_id: int, title: str, author: str, isbn: str, available: bool):
    book = get_book(db, book_id)
    if book:
        book.title = title
        book.author = author
        book.isbn = isbn
        book.available = available
        db.commit()
        db.refresh(book)
    return book

def delete_book(db: Session, book_id: int):
    book = get_book(db, book_id)
    if book:
        db.delete(book)
        db.commit()

# Tests

def test_create_book(db_session):
    book = create_book(db_session, "1984", "George Orwell", "1234567890")
    assert book.id is not None
    assert book.title == "1984"
    assert book.author == "George Orwell"
    assert book.isbn == "1234567890"
    assert book.available is True

def test_get_book(db_session):
    book = create_book(db_session, "Animal Farm", "George Orwell", "0987654321")
    fetched_book = get_book(db_session, book.id)
    assert fetched_book is not None
    assert fetched_book.title == "Animal Farm"

def test_update_book(db_session):
    book = create_book(db_session, "Brave New World", "Aldous Huxley", "1122334455")
    updated_book = update_book(db_session, book.id, "Brave New World", "Aldous Huxley", "1122334455", False)
    assert updated_book.available is False

def test_delete_book(db_session):
    book = create_book(db_session, "Fahrenheit 451", "Ray Bradbury", "6677889900")
    delete_book(db_session, book.id)
    assert get_book(db_session, book.id) is None
