from sqlalchemy.ext.asyncio import AsyncSession
from app.models.order import Order
from app.schemas.order import OrderCreate, OrderUpdate
from uuid import UUID

async def create_order(db: AsyncSession, order: OrderCreate) -> Order:
    # Business logic to create an order
    new_order = Order(
        customer_id=order.customer_id,
        status='pending'
    )
    db.add(new_order)
    await db.commit()
    await db.refresh(new_order)
    return new_order

async def update_order_status(db: AsyncSession, order_id: UUID, order_update: OrderUpdate) -> Order:
    # Business logic to update order status
    order = await db.get(Order, order_id)
    if not order:
        raise Exception("Order not found")
    order.status = order_update.status
    await db.commit()
    await db.refresh(order)
    return order