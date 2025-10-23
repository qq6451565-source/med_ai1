import joblib
import numpy as np
import pandas as pd
from app.schemas.diabetes import DiabetesRecordCreate

MODEL_PATH = "app/ai_model/model.pkl"

def load_model():
    try:
        model = joblib.load(MODEL_PATH)
        return model
    except FileNotFoundError:
        raise Exception("Model file not found. Please train and save the model first.")

def predict_diabetes(data: DiabetesRecordCreate) -> float:
    model = load_model()
    input_data = pd.DataFrame([[
        data.pregnancies,
        data.glucose,
        data.blood_pressure,
        data.skin_thickness,
        data.insulin,
        data.bmi,
        data.diabetes_pedigree_function,
        data.age
    ]], columns=['Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age'])

    result = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]
    return float(probability)