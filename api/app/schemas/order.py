from pydantic import BaseModel
from typing import Optional

class OrderBase(BaseModel):
    customer_id: str
    total_price: float
    status: str

class OrderCreate(BaseModel):
    customer_id: str
    product_id: str
    quantity: int

class OrderUpdate(BaseModel):
    status: Optional[str] = None

class OrderResponse(OrderBase):
    id: str
    created_at: str
    updated_at: str

    class Config:
        orm_mode = True