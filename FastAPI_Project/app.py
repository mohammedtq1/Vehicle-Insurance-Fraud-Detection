from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import pandas as pd

app = FastAPI()

with open("fraud_model.pkl", "rb") as f:
    model = pickle.load(f)
with open("scaler.pkl", "rb") as f:
    scaler = pickle.load(f)
with open("encoders.pkl", "rb") as f:
    le_dict = pickle.load(f)

class ClaimData(BaseModel):
    policy_state: str
    policy_deductible: float
    policy_annual_premium: float
    insured_age: int
    insured_sex: str
    insured_education_level: str
    insured_occupation: str
    insured_hobbies: str
    incident_type: str
    collision_type: str
    incident_severity: str
    authorities_contacted: str
    incident_state: str
    incident_city: str
    incident_hour_of_the_day: int
    number_of_vehicles_involved: int
    bodily_injuries: int
    witnesses: int
    police_report_available: str
    claim_amount: float
    total_claim_amount: float

@app.post("/predict")
def predict_fraud(data: ClaimData):
    df = pd.DataFrame([data.dict()])
    
    # تحويل النصوص باستخدام Encoders
    for col, le in le_dict.items():
        if col in df.columns:
            try:
                df[col] = le.transform(df[col].astype(str))
            except ValueError:
                df[col] = le.transform([le.classes_[0]])[0] 
                
    input_scaled = scaler.transform(df)
    prediction = model.predict(input_scaled)
    probability = model.predict_proba(input_scaled)[0][1]
    
    return {"Fraud_Prediction": int(prediction[0]), "Probability": float(probability)}