from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.schemas.diabetes import DiabetesRecordCreate, DiabetesRecordOut
from app.models.diabetes_record import DiabetesRecord
from app.utils.auth import get_current_user
from app.ai_model.predict import predict_diabetes

router = APIRouter(prefix="/diabetes", tags=["diabetes"])

@router.post("/predict", response_model=DiabetesRecordOut)
def predict(
    record: DiabetesRecordCreate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    result = predict_diabetes(record)

    db_record = DiabetesRecord(
        user_id=current_user.id,
        pregnancies=record.pregnancies,
        glucose=record.glucose,
        blood_pressure=record.blood_pressure,
        skin_thickness=record.skin_thickness,
        insulin=record.insulin,
        bmi=record.bmi,
        diabetes_pedigree_function=record.diabetes_pedigree_function,
        age=record.age,
        result=result
    )
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record

@router.get("/history", response_model=List[DiabetesRecordOut])
def get_history(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    records = db.query(DiabetesRecord).filter(DiabetesRecord.user_id == current_user.id).all()
    return records