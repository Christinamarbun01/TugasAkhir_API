from pydantic import BaseModel
from datetime import datetime

class DetectionBase(BaseModel):
    image_name: str
    fruit_type: str
    maturity_level: str
    confidence: float

class DetectionCreate(DetectionBase):
    pass

class Detection(DetectionBase):
    id: int
    detected_at: datetime

    class Config:
        orm_mode = True
