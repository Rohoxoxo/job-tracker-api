from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import JobApplication
from app import schemas
from app.websocket_manager import manager

router = APIRouter()

@router.get("/applications", response_model=list[schemas.JobApplicationResponse])
def get_applications(db: Session = Depends(get_db)):
    return db.query(JobApplication).all()

@router.get("/applications/{application_id}", response_model=schemas.JobApplicationResponse)
def get_application(application_id: int, db: Session = Depends(get_db)):
    application = db.query(JobApplication).filter(JobApplication.id == application_id).first()
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    return application

@router.post("/applications", response_model=schemas.JobApplicationResponse, status_code=201)
async def create_application(application: schemas.JobApplicationCreate, db: Session = Depends(get_db)):
    new_application = JobApplication(**application.model_dump())
    db.add(new_application)
    db.commit()
    db.refresh(new_application)
    await manager.broadcast(f"New application added: {new_application.company} - {new_application.role}")
    return new_application

@router.put("/applications/{application_id}", response_model=schemas.JobApplicationResponse)
async def update_application(application_id: int, updated: schemas.JobApplicationUpdate, db: Session = Depends(get_db)):
    application = db.query(JobApplication).filter(JobApplication.id == application_id).first()
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    for key, value in updated.model_dump(exclude_unset=True).items():
        setattr(application, key, value)
    db.commit()
    db.refresh(application)
    await manager.broadcast(f"Application updated: {application.company} - {application.role} (Status: {application.status})")
    return application


@router.delete("/applications/{application_id}")
async def delete_application(application_id: int, db: Session = Depends(get_db)):
    application = db.query(JobApplication).filter(JobApplication.id == application_id).first()
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    db.delete(application)
    db.commit()
    await manager.broadcast(f"Application deleted: {application.company} - {application.role}")
    return {"message": "Application deleted"}
