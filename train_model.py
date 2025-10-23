import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib

# Fiktiv ma'lumotlar bilan dataset yaratamiz
data = {
    "Pregnancies": [0, 1, 2, 3, 4, 5, 0, 1, 2, 3],
    "Glucose": [148, 85, 183, 89, 137, 116, 78, 197, 125, 110],
    "BloodPressure": [72, 66, 64, 66, 40, 74, 50, 70, 96, 92],
    "SkinThickness": [35, 29, 0, 23, 35, 0, 32, 45, 0, 37],
    "Insulin": [0, 0, 0, 94, 168, 0, 88, 543, 0, 132],
    "BMI": [33.6, 26.6, 23.3, 28.1, 43.1, 25.6, 31.0, 30.5, 32.3, 34.6],
    "DiabetesPedigreeFunction": [0.627, 0.351, 0.672, 0.167, 2.288, 0.201, 0.248, 0.158, 0.191, 0.627],
    "Age": [50, 31, 32, 21, 33, 30, 26, 53, 54, 29],
    "Outcome": [1, 0, 1, 0, 1, 0, 1, 1, 1, 0]
}

df = pd.DataFrame(data)

# 0 qiymatlarni o'rtacha bilan to'ldiramiz
columns_to_fill = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']
for col in columns_to_fill:
    df[col] = df[col].replace(0, df[col].mean())

X = df[['Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age']]
y = df['Outcome']

# Modelni o'qitish
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LogisticRegression()
model.fit(X_train, y_train)

# Aniqlikni tekshirish
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Model aniqligi: {accuracy:.2f}")

# Modelni saqlash
joblib.dump(model, 'app/ai_model/model.pkl')
print("Model saqlandi: app/ai_model/model.pkl")