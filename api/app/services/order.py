from sqlalchemy.orm import Session
from app.models.order import Order
from app.schemas.order import OrderCreate


def create_order(db: Session, order: OrderCreate):
    new_order = Order(**order.dict())
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return new_order


def get_order_status(db: Session, id: int):
    return db.query(Order).filter(Order.id == id).first()