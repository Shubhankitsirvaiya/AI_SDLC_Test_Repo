from sqlalchemy.orm import Session
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate
from uuid import uuid4

# Service functions

def get_products(db: Session):
    return db.query(Product).filter(Product.is_active == True).all()

def get_product_by_id(db: Session, product_id: str):
    return db.query(Product).filter(Product.id == product_id, Product.is_active == True).first()

def create_product(db: Session, product: ProductCreate):
    db_product = Product(id=uuid4(), **product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def update_product_stock(db: Session, product_id: str, product_update: ProductUpdate):
    db_product = get_product_by_id(db, product_id)
    if db_product:
        for key, value in product_update.dict(exclude_unset=True).items():
            setattr(db_product, key, value)
        db.commit()
        db.refresh(db_product)
    return db_product

def deactivate_product(db: Session, product_id: str):
    db_product = get_product_by_id(db, product_id)
    if db_product:
        db_product.is_active = False
        db.commit()
        db.refresh(db_product)
    return db_product