from pydantic import BaseModel, Field
from typing import Optional

class ProductBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    category: str
    stock_quantity: int

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    stock_quantity: Optional[int] = None

class ProductResponse(ProductBase):
    id: str
    is_active: bool
    created_at: str
    updated_at: str

    class Config:
        orm_mode = True