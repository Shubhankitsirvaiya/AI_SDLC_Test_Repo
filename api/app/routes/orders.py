from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.order import OrderResponse, OrderCreate
from app.services.order import create_order, get_order_status
from app.dependencies import get_db

router = APIRouter(prefix="/orders", tags=["Orders"])

@router.post("/", response_model=OrderResponse)
async def create_new_order(order: OrderCreate, db: Session = Depends(get_db)):
    new_order = create_order(db, order=order)
    return {"success": True, "message": "Operation completed successfully", "data": new_order, "meta": {}}

@router.get("/{id}/status", response_model=OrderResponse)
async def read_order_status(id: int, db: Session = Depends(get_db)):
    order = get_order_status(db, id=id)
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return {"success": True, "message": "Operation completed successfully", "data": order, "meta": {}}