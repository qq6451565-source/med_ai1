from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.schemas.user import UserOut
from app.schemas.diabetes import DiabetesRecordOut
from app.models.user import User
from app.models.diabetes_record import DiabetesRecord
from app.utils.auth import get_current_user

router = APIRouter(prefix="/admin", tags=["admin"])

def check_admin_role(current_user = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Access denied")

# === Foydalanuvchini username orqali ko'rish ===
@router.get("/user/username/{username}", response_model=UserOut)
def get_user_by_username(
    username: str,
    current_user = Depends(check_admin_role),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# === Foydalanuvchini username orqali o'zgartirish ===
@router.put("/user/username/{username}/update")
def update_user_by_username(
    username: str,
    new_username: str = None,
    new_email: str = None,
    current_user = Depends(check_admin_role),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if new_username:
        user.username = new_username
    if new_email:
        user.email = new_email

    db.commit()
    return {"detail": "User updated"}

# === Foydalanuvchi rolini username orqali o'zgartirish ===
@router.put("/user/username/{username}/role")
def update_user_role_by_username(
    username: str,
    role: str,
    current_user = Depends(check_admin_role),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.role = role
    db.commit()
    return {"detail": f"User role updated to {role}"}

# === Foydalanuvchini username orqali o'chirish ===
@router.delete("/user/username/{username}/delete")
def delete_user_by_username(
    username: str,
    current_user = Depends(check_admin_role),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    db.delete(user)
    db.commit()
    return {"detail": "User deleted"}

# === Barcha foydalanuvchilarni ko'rish ===
@router.get("/users", response_model=List[UserOut])
def get_all_users(
    current_user = Depends(check_admin_role),
    db: Session = Depends(get_db)
):
    users = db.query(User).all()
    return users

# === Username orqali bemorning bashoratlarini ko'rish ===
@router.get("/user/username/{username}/records", response_model=List[DiabetesRecordOut])
def get_user_records_by_username(
    username: str,
    current_user = Depends(check_admin_role),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    records = db.query(DiabetesRecord).filter(DiabetesRecord.user_id == user.id).all()
    return records

# === Barcha bashoratlar tarixini ko'rish ===
@router.get("/records", response_model=List[DiabetesRecordOut])
def get_all_records(
    current_user = Depends(check_admin_role),
    db: Session = Depends(get_db)
):
    records = db.query(DiabetesRecord).all()
    return records

# === Bashoratni username va record_id orqali o'chirish ===
@router.delete("/user/username/{username}/record/{record_id}/delete")
def delete_record_by_username_and_id(
    username: str,
    record_id: int,
    current_user = Depends(check_admin_role),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    record = db.query(DiabetesRecord).filter(
        DiabetesRecord.id == record_id,
        DiabetesRecord.user_id == user.id
    ).first()

    if not record:
        raise HTTPException(status_code=404, detail="Record not found")

    db.delete(record)
    db.commit()
    return {"detail": "Record deleted"}

# === Umumiy statistika ===
@router.get("/stats")
def get_stats(
    current_user = Depends(check_admin_role),
    db: Session = Depends(get_db)
):
    total_users = db.query(User).count()
    total_predictions = db.query(DiabetesRecord).count()
    positive_cases = db.query(DiabetesRecord).filter(DiabetesRecord.result == 1.0).count()

    return {
        "total_users": total_users,
        "total_predictions": total_predictions,
        "positive_cases": positive_cases,
        "negative_cases": total_predictions - positive_cases
    }