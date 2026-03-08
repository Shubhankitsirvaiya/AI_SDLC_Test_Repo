from pydantic import BaseModel
from typing import Optional

class CustomerBase(BaseModel):
    first_name: str
    last_name: str
    email: str
    phone: Optional[str] = None

class CustomerCreate(CustomerBase):
    pass

class CustomerUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None

class CustomerResponse(CustomerBase):
    id: str
    created_at: str
    updated_at: str

    class Config:
        orm_mode = True