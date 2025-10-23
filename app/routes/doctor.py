from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.schemas.diabetes import DiabetesRecordOut
from app.schemas.doctor import DoctorAdviceCreate, DoctorAdviceOut
from app.models.diabetes_record import DiabetesRecord
from app.models.user import User
from app.models.doctor_advice import DoctorAdvice
from app.utils.auth import get_current_user

router = APIRouter(prefix="/doctor", tags=["doctor"])

def check_doctor_role(current_user = Depends(get_current_user)):
    if current_user.role != "doctor":
        raise HTTPException(status_code=403, detail="Access denied")

@router.get("/patients", response_model=List[DiabetesRecordOut])
def get_patients(
    current_user = Depends(check_doctor_role),
    db: Session = Depends(get_db)
):
    records = db.query(DiabetesRecord).all()
    return records

@router.get("/patient/{username}", response_model=List[DiabetesRecordOut])
def get_patient_records(
    username: str,
    current_user = Depends(check_doctor_role),
    db: Session = Depends(get_db)
):
    patient = db.query(User).filter(User.username == username).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    records = db.query(DiabetesRecord).filter(DiabetesRecord.user_id == patient.id).all()
    return records

@router.post("/advice", response_model=DoctorAdviceOut)
def give_advice(
    advice_data: DoctorAdviceCreate,
    current_user = Depends(check_doctor_role),
    db: Session = Depends(get_db)
):
    patient = db.query(User).filter(User.username == advice_data.patient_username).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    new_advice = DoctorAdvice(
        patient_id=patient.id,
        doctor_id=current_user.id,
        advice=advice_data.advice
    )
    db.add(new_advice)
    db.commit()
    db.refresh(new_advice)
    return new_advice

@router.get("/advices", response_model=List[DoctorAdviceOut])
def get_my_advices(
    current_user = Depends(check_doctor_role),
    db: Session = Depends(get_db)
):
    advices = db.query(DoctorAdvice).filter(DoctorAdvice.doctor_id == current_user.id).all()
    return advices

@router.get("/patient/{username}/advices", response_model=List[DoctorAdviceOut])
def get_patient_advices(
    username: str,
    current_user = Depends(check_doctor_role),
    db: Session = Depends(get_db)
):
    patient = db.query(User).filter(User.username == username).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    advices = db.query(DoctorAdvice).filter(DoctorAdvice.patient_id == patient.id).all()
    return advices