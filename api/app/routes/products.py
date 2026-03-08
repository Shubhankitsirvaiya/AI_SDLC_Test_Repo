from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.product import ProductResponse, ProductCreate, ProductUpdate
from app.services.product import get_products, get_product, update_product_stock
from app.dependencies import get_db

router = APIRouter(prefix="/products", tags=["Products"])

@router.get("/", response_model=list[ProductResponse])
async def list_products(category: str | None = None, db: Session = Depends(get_db)):
    products = get_products(db, category=category)
    return {"success": True, "message": "Operation completed successfully", "data": products, "meta": {}}

@router.get("/{id}", response_model=ProductResponse)
async def read_product(id: int, db: Session = Depends(get_db)):
    product = get_product(db, id=id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"success": True, "message": "Operation completed successfully", "data": product, "meta": {}}

@router.patch("/{id}/stock", response_model=ProductResponse)
async def update_stock(id: int, quantity: int, db: Session = Depends(get_db)):
    product = update_product_stock(db, id=id, quantity=quantity)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"success": True, "message": "Operation completed successfully", "data": product, "meta": {}}