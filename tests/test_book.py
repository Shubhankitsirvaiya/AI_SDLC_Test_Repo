from conftest import Book

# Inline service functions

def create_book(db, title, author, isbn, available=True):
    book = Book(title=title, author=author, isbn=isbn, available=available)
    db.add(book)
    db.commit()
    db.refresh(book)
    return book

def get_book_by_id(db, book_id):
    return db.query(Book).filter(Book.id == book_id).first()

def update_book(db, book_id, title=None, author=None, isbn=None, available=None):
    book = get_book_by_id(db, book_id)
    if book:
        if title is not None:
            book.title = title
        if author is not None:
            book.author = author
        if isbn is not None:
            book.isbn = isbn
        if available is not None:
            book.available = available
        db.commit()
        db.refresh(book)
    return book

def delete_book(db, book_id):
    book = get_book_by_id(db, book_id)
    if book:
        db.delete(book)
        db.commit()

# Tests

def test_create_book(db):
    book = create_book(db, '1984', 'George Orwell', '1234567890')
    assert book.id is not None
    assert book.title == '1984'
    assert book.author == 'George Orwell'
    assert book.isbn == '1234567890'
    assert book.available is True

def test_get_book_by_id(db):
    book = create_book(db, 'Animal Farm', 'George Orwell', '0987654321')
    fetched_book = get_book_by_id(db, book.id)
    assert fetched_book is not None
    assert fetched_book.title == 'Animal Farm'

def test_update_book(db):
    book = create_book(db, 'Brave New World', 'Aldous Huxley', '1122334455')
    updated_book = update_book(db, book.id, title='Brave New World Revised')
    assert updated_book.title == 'Brave New World Revised'

def test_delete_book(db):
    book = create_book(db, 'Fahrenheit 451', 'Ray Bradbury', '6677889900')
    delete_book(db, book.id)
    assert get_book_by_id(db, book.id) is None
