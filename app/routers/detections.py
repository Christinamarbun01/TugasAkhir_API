from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine, Base
from app.models.detection_model import Detection
from app.schemas import detection_schema as schemas

# Buat tabel otomatis
Base.metadata.create_all(bind=engine)

router = APIRouter(prefix="/detections", tags=["Detections"])

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=list[schemas.Detection])
def get_detections(db: Session = Depends(get_db)):
    return db.query(Detection).all()


@router.get("/{detection_id}", response_model=schemas.Detection)
def get_detection(detection_id: int, db: Session = Depends(get_db)):
    detection = db.query(Detection).filter(Detection.id == detection_id).first()
    if not detection:
        raise HTTPException(status_code=404, detail="Data deteksi tidak ditemukan")
    return detection


@router.post("/", response_model=schemas.Detection)
def create_detection(detection: schemas.DetectionCreate, db: Session = Depends(get_db)):
    new_detection = Detection(**detection.model_dump())
    db.add(new_detection)
    db.commit()
    db.refresh(new_detection)
    return new_detection
