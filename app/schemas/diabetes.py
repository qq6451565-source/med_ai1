from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class DiabetesRecordCreate(BaseModel):
    pregnancies: int
    glucose: float
    blood_pressure: float
    skin_thickness: float
    insulin: float
    bmi: float
    diabetes_pedigree_function: float
    age: int

class DiabetesRecordOut(BaseModel):
    id: int
    user_id: int
    pregnancies: int
    glucose: float
    blood_pressure: float
    skin_thickness: float
    insulin: float
    bmi: float
    diabetes_pedigree_function: float
    age: int
    result: float
    created_at: datetime

    class Config:
        from_attributes = True