from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse
from fastapi import HTTPException

async def add_stock(db: AsyncSession, product_id: str, quantity: int) -> ProductResponse:
    result = await db.execute(select(Product).where(Product.id == product_id))
    product = result.scalars().first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    product.stock_level += quantity
    await db.commit()
    await db.refresh(product)
    return product

async def deduct_stock(db: AsyncSession, product_id: str, quantity: int) -> ProductResponse:
    result = await db.execute(select(Product).where(Product.id == product_id))
    product = result.scalars().first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    if product.stock_level < quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")
    product.stock_level -= quantity
    await db.commit()
    await db.refresh(product)
    return product

async def get_stock_level(db: AsyncSession, product_id: str) -> ProductResponse:
    result = await db.execute(select(Product).where(Product.id == product_id))
    product = result.scalars().first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

async def get_low_stock_alerts(db: AsyncSession, threshold: int) -> list[ProductResponse]:
    result = await db.execute(select(Product).where(Product.stock_level < threshold))
    products = result.scalars().all()
    return products

async def bulk_update_prices(db: AsyncSession, updates: list[ProductUpdate]) -> list[ProductResponse]:
    updated_products = []
    for update in updates:
        result = await db.execute(select(Product).where(Product.id == update.product_id))
        product = result.scalars().first()
        if not product:
            continue
        if update.new_price is not None:
            product.price = update.new_price
        await db.commit()
        await db.refresh(product)
        updated_products.append(product)
    return updated_products