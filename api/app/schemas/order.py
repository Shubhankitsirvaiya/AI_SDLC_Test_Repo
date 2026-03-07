from pydantic import BaseModel, Field
from uuid import UUID
from datetime import datetime

class OrderCreate(BaseModel):
    customer_id: UUID
    line_items: list[dict]
    tax_rate: float

class OrderUpdate(BaseModel):
    status: str

class OrderResponse(BaseModel):
    id: UUID
    customer_id: UUID
    status: str
    created_at: datetime
    updated_at: datetime
    is_deleted: bool
    deleted_at: datetime | None

    class Config:
        orm_mode = True