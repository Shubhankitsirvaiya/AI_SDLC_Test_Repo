from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import product
from app.middleware.error_handler import add_exception_handlers

app = FastAPI()

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(product.router, prefix="/api/v1/products", tags=["products"])

# Add global exception handlers
add_exception_handlers(app)

@app.get("/health", tags=["health"])
async def health_check():
    return {"success": True, "message": "Service is healthy", "data": {}, "meta": {}}