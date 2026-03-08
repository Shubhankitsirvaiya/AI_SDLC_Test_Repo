from sqlalchemy.orm import Session
from app.models.product import Product


def get_products(db: Session, category: str | None = None):
    if category:
        return db.query(Product).filter(Product.category == category).all()
    return db.query(Product).all()


def get_product(db: Session, id: int):
    return db.query(Product).filter(Product.id == id).first()


def update_product_stock(db: Session, id: int, quantity: int):
    product = db.query(Product).filter(Product.id == id).first()
    if product:
        product.stock_quantity = quantity
        db.commit()
        db.refresh(product)
    return product