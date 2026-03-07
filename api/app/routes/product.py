from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse
from app.services.product import add_stock, deduct_stock, get_stock_level, get_low_stock_alerts, bulk_update_prices
from app.dependencies import get_db

router = APIRouter()

@router.post("/{product_id}/add-stock", response_model=ProductResponse)
async def add_stock_route(product_id: str, quantity: int, db: AsyncSession = Depends(get_db)):
    product = await add_stock(db, product_id, quantity)
    return {"success": True, "message": "Stock added successfully", "data": product, "meta": {}}

@router.post("/{product_id}/deduct-stock", response_model=ProductResponse)
async def deduct_stock_route(product_id: str, quantity: int, db: AsyncSession = Depends(get_db)):
    product = await deduct_stock(db, product_id, quantity)
    return {"success": True, "message": "Stock deducted successfully", "data": product, "meta": {}}

@router.get("/{product_id}/stock-level", response_model=ProductResponse)
async def get_stock_level_route(product_id: str, db: AsyncSession = Depends(get_db)):
    product = await get_stock_level(db, product_id)
    return {"success": True, "message": "Stock level retrieved", "data": product, "meta": {}}

@router.get("/low-stock", response_model=list[ProductResponse])
async def get_low_stock_alerts_route(threshold: int = 10, db: AsyncSession = Depends(get_db)):
    products = await get_low_stock_alerts(db, threshold)
    return {"success": True, "message": "Low stock alerts retrieved", "data": products, "meta": {}}

@router.patch("/bulk-update-prices", response_model=list[ProductResponse])
async def bulk_update_prices_route(updates: list[ProductUpdate], db: AsyncSession = Depends(get_db)):
    products = await bulk_update_prices(db, updates)
    return {"success": True, "message": "Prices updated successfully", "data": products, "meta": {}}