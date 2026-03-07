from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID

class ProductCreate(BaseModel):
    name: str
    stock_level: int
    price: float

class ProductUpdate(BaseModel):
    product_id: UUID
    new_price: Optional[float] = None
    stock_level: Optional[int] = None

class ProductResponse(BaseModel):
    id: UUID
    name: str
    stock_level: int
    price: float
    is_deleted: bool
    created_at: str
    updated_at: str

    class Config:
        orm_mode = True