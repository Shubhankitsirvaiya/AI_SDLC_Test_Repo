from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.order import OrderResponse
from app.services.customer import get_customer_orders
from app.dependencies import get_db

router = APIRouter(prefix="/customers", tags=["Customers"])

@router.get("/{id}/orders", response_model=list[OrderResponse])
async def read_customer_orders(id: int, db: Session = Depends(get_db)):
    orders = get_customer_orders(db, customer_id=id)
    return {"success": True, "message": "Operation completed successfully", "data": orders, "meta": {}}