from pydantic import BaseModel

class OrderBase(BaseModel):
    customer_id: int
    product_id: int
    quantity: int
    total_price: float
    status: str

class OrderCreate(OrderBase):
    pass

class OrderUpdate(OrderBase):
    pass

class OrderResponse(OrderBase):
    id: int

    class Config:
        orm_mode = True