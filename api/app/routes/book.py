from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas.book import BookCreate, BookUpdate, BookResponse
from app.services.book import (
    get_books,
    create_book,
    get_book_by_id,
    update_book,
    delete_book
)
from app.dependencies import get_db

router = APIRouter()

@router.get("/", response_model=list[BookResponse])
async def list_books(db: Session = Depends(get_db)):
    books = get_books(db)
    return books

@router.post("/", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
async def add_book(book: BookCreate, db: Session = Depends(get_db)):
    return create_book(db, book)

@router.get("/{id}", response_model=BookResponse)
async def get_book(id: int, db: Session = Depends(get_db)):
    book = get_book_by_id(db, id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return book

@router.put("/{id}", response_model=BookResponse)
async def update_book_endpoint(id: int, book: BookUpdate, db: Session = Depends(get_db)):
    return update_book(db, id, book)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book_endpoint(id: int, db: Session = Depends(get_db)):
    delete_book(db, id)
    return {"detail": "Book deleted"}
