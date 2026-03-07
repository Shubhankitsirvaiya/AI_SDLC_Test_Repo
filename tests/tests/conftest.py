import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from app.database import get_db, Base
from app.main import app
from app.config import settings
from app.models.product import Product

# Create a new database session for testing
@pytest.fixture(scope="function")
async def db_session():
    engine = create_async_engine(settings.DATABASE_URL, echo=True, future=True)
    async_session = sessionmaker(
        bind=engine,
        class_=AsyncSession,
        expire_on_commit=False
    )
    async with async_session() as session:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        yield session
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.drop_all)

# Override the get_db dependency
app.dependency_overrides[get_db] = db_session

@pytest.fixture(scope="function")
async def client():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac

@pytest.fixture(scope="function")
async def sample_product(db_session):
    product = Product(name="Sample Product", stock_level=100, price=10.99)
    db_session.add(product)
    await db_session.commit()
    await db_session.refresh(product)
    return product