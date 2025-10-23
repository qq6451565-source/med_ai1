from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class DoctorAdviceCreate(BaseModel):
    patient_username: str
    advice: str

class DoctorAdviceOut(BaseModel):
    id: int
    patient_id: int
    doctor_id: int
    advice: str
    created_at: datetime

    class Config:
        from_attributes = True