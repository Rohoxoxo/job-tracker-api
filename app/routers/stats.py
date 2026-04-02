from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import JobApplication

router = APIRouter()

@router.get("/stats")
def get_stats(db: Session = Depends(get_db)):
    applications = db.query(JobApplication).all()
    stats = {"total": len(applications)}
    for app in applications:
        stats[app.status] = stats.get(app.status, 0) + 1
    return stats
