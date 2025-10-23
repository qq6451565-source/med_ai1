from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class DiabetesRecord(Base):
    __tablename__ = "diabetes_records"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    pregnancies = Column(Integer)
    glucose = Column(Float)
    blood_pressure = Column(Float)
    skin_thickness = Column(Float)
    insulin = Column(Float)
    bmi = Column(Float)
    diabetes_pedigree_function = Column(Float)
    age = Column(Integer)
    result = Column(Float)  # 0 yoki 1 (bashorat natijasi)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="diabetes_records")