from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse
from app.services.product import (
    get_products,
    get_product_by_id,
    create_product,
    update_product_stock,
    deactivate_product
)
from app.dependencies import get_db

router = APIRouter(prefix="/products", tags=["Products"])

@router.get("/", response_model=list[ProductResponse])
def list_products(db: Session = Depends(get_db)):
    return get_products(db)

@router.get("/{product_id}", response_model=ProductResponse)
def read_product(product_id: str, db: Session = Depends(get_db)):
    product = get_product_by_id(db, product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.post("/", response_model=ProductResponse)
def create_new_product(product: ProductCreate, db: Session = Depends(get_db)):
    return create_product(db, product)

@router.patch("/{product_id}/stock", response_model=ProductResponse)
def update_stock(product_id: str, product_update: ProductUpdate, db: Session = Depends(get_db)):
    return update_product_stock(db, product_id, product_update)

@router.patch("/{product_id}/deactivate", response_model=ProductResponse)
def deactivate_existing_product(product_id: str, db: Session = Depends(get_db)):
    return deactivate_product(db, product_id)