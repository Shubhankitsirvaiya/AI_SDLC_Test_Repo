from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app import schemas, models
from app.dependencies import get_db
from app.services import book as book_service

router = APIRouter()

@router.get("/", response_model=List[schemas.BookResponse])
async def list_books(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return book_service.get_books(db, skip=skip, limit=limit)

@router.post("/", response_model=schemas.BookResponse, status_code=201)
async def create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    return book_service.create_book(db, book)

@router.get("/{book_id}", response_model=schemas.BookResponse)
async def get_book(book_id: int, db: Session = Depends(get_db)):
    db_book = book_service.get_book(db, book_id)
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return db_book

@router.put("/{book_id}", response_model=schemas.BookResponse)
async def update_book(book_id: int, book: schemas.BookUpdate, db: Session = Depends(get_db)):
    return book_service.update_book(db, book_id, book)

@router.delete("/{book_id}", status_code=204)
async def delete_book(book_id: int, db: Session = Depends(get_db)):
    book_service.delete_book(db, book_id)
    return
