from sqlalchemy.orm import Session
from uuid import UUID
from app.models.order import Order
from app.schemas.order import OrderCreate, OrderUpdate

# Service functions

def place_order(db: Session, order: OrderCreate):
    # Business logic for placing an order
    # Calculate total price, check stock, etc.
    db_order = Order(**order.dict())
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order

def get_all_orders(db: Session):
    return db.query(Order).all()

def get_order_by_id(db: Session, order_id: UUID):
    return db.query(Order).filter(Order.id == order_id).first()

def update_order_status(db: Session, order_id: UUID, order: OrderUpdate):
    db_order = get_order_by_id(db, order_id)
    if db_order:
        db_order.status = order.status
        db.commit()
        db.refresh(db_order)
    return db_order