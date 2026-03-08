from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.services.dashboard import get_dashboard_metrics
from app.dependencies import get_db

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/", response_model=dict)
def dashboard_metrics(db: Session = Depends(get_db)):
    return get_dashboard_metrics(db)