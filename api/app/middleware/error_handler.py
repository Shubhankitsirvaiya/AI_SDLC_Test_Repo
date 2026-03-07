from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse

async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "message": exc.detail,
            "errors": []
        },
    )

def add_exception_handlers(app: FastAPI):
    app.add_exception_handler(HTTPException, http_exception_handler)