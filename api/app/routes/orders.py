from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.order import OrderCreate, OrderResponse, OrderUpdate
from app.services.orders import create_order, update_order_status
from app.dependencies import get_db
from uuid import UUID

router = APIRouter()

@router.post("/orders", response_model=OrderResponse)
async def create_order_endpoint(order: OrderCreate, db: AsyncSession = Depends(get_db)):
    try:
        new_order = await create_order(db, order)
        return {"success": True, "message": "Order created successfully", "data": new_order}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.patch("/orders/{order_id}/status", response_model=OrderResponse)
async def update_order_status_endpoint(order_id: UUID, order_update: OrderUpdate, db: AsyncSession = Depends(get_db)):
    try:
        updated_order = await update_order_status(db, order_id, order_update)
        return {"success": True, "message": "Order status updated successfully", "data": updated_order}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))