from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.customer import CustomerCreate, CustomerUpdate, CustomerResponse
from app.services.customer import (
    get_customers,
    get_customer_by_id,
    create_customer,
    update_customer
)
from app.dependencies import get_db

router = APIRouter(prefix="/customers", tags=["Customers"])

@router.get("/", response_model=list[CustomerResponse])
def list_customers(db: Session = Depends(get_db)):
    return get_customers(db)

@router.get("/{customer_id}", response_model=CustomerResponse)
def read_customer(customer_id: str, db: Session = Depends(get_db)):
    customer = get_customer_by_id(db, customer_id)
    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer

@router.post("/", response_model=CustomerResponse)
def create_new_customer(customer: CustomerCreate, db: Session = Depends(get_db)):
    return create_customer(db, customer)

@router.patch("/{customer_id}", response_model=CustomerResponse)
def update_existing_customer(customer_id: str, customer_update: CustomerUpdate, db: Session = Depends(get_db)):
    return update_customer(db, customer_id, customer_update)