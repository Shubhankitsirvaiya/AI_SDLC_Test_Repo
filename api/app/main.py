from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import book, member
from app.middleware.error_handler import add_exception_handlers

app = FastAPI(title="Library API", version="1.0.0")

# CORS settings
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(book.router, prefix="/api/v1/books", tags=["books"])
app.include_router(member.router, prefix="/api/v1/members", tags=["members"])

# Health check endpoint
@app.get("/health", tags=["health"])
async def health_check():
    return {"status": "healthy"}

# Add global exception handlers
add_exception_handlers(app)
