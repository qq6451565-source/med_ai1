from fastapi import FastAPI
from app.database import engine, Base
from app.routes import auth, diabetes, doctor, admin

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth.router)
app.include_router(diabetes.router)
app.include_router(doctor.router)
app.include_router(admin.router)

@app.get("/")
def read_root():
    return {"message": "Diabetes Prediction API is running!"}