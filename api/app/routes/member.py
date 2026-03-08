from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app import schemas, models
from app.dependencies import get_db
from app.services import member as member_service

router = APIRouter()

@router.get("/", response_model=List[schemas.MemberResponse])
async def list_members(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return member_service.get_members(db, skip=skip, limit=limit)

@router.post("/", response_model=schemas.MemberResponse, status_code=201)
async def create_member(member: schemas.MemberCreate, db: Session = Depends(get_db)):
    return member_service.create_member(db, member)
