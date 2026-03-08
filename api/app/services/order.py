from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from app.models.order import Order
from app.models.customer import Customer
from app.models.product import Product
from app.schemas.order import OrderCreate, OrderUpdate
from uuid import uuid4

# Service functions

def get_orders(db: Session):
    return db.query(Order).all()

def get_order_by_id(db: Session, order_id: str):
    return db.query(Order).filter(Order.id == order_id).first()

def create_order(db: Session, order: OrderCreate):
    # Validate customer exists
    customer = db.query(Customer).filter(Customer.id == order.customer_id).first()
    if not customer:
        raise HTTPException(status_code=400, detail="Customer does not exist")
    # Validate product exists and has sufficient stock
    product = db.query(Product).filter(Product.id == order.product_id, Product.is_active == True).first()
    if not product:
        raise HTTPException(status_code=400, detail="Product does not exist or is inactive")
    if product.stock_quantity < order.quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock for the product")
    # Calculate total price
    total_price = product.price * order.quantity
    # Create order
    db_order = Order(id=uuid4(), customer_id=order.customer_id, total_price=total_price, status="pending")
    db.add(db_order)
    # Deduct stock
    product.stock_quantity -= order.quantity
    db.commit()
    db.refresh(db_order)
    return db_order

def update_order_status(db: Session, order_id: str, order_update: OrderUpdate):
    db_order = get_order_by_id(db, order_id)
    if db_order:
        for key, value in order_update.dict(exclude_unset=True).items():
            setattr(db_order, key, value)
        db.commit()
        db.refresh(db_order)
    return db_order