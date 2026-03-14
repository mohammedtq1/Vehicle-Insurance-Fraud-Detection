import streamlit as st
import requests

st.set_page_config(page_title="Fraud Detection API", layout="wide")
st.title("🚗 Insurance Fraud Detection")

col1, col2, col3 = st.columns(3)

with col1:
    policy_state = st.text_input("Policy State (e.g., OH, IL)", "OH")
    policy_deductible = st.number_input("Policy Deductible", value=500.0)
    policy_annual_premium = st.number_input("Annual Premium", value=1400.0)
    insured_age = st.number_input("Insured Age", value=34)
    insured_sex = st.text_input("Insured Sex (MALE/FEMALE)", "MALE")
    insured_education_level = st.text_input("Education (e.g., MD, PhD)", "MD")
    insured_occupation = st.text_input("Occupation (e.g., sales)", "sales")

with col2:
    insured_hobbies = st.text_input("Hobbies (e.g., sleeping)", "sleeping")
    incident_type = st.text_input("Incident Type", "Single Vehicle Collision")
    collision_type = st.text_input("Collision Type", "Side Collision")
    incident_severity = st.text_input("Severity (e.g., Major Damage)", "Major Damage")
    authorities_contacted = st.text_input("Authorities (e.g., Police)", "Police")
    incident_state = st.text_input("Incident State (e.g., SC)", "SC")
    incident_city = st.text_input("Incident City", "Columbus")

with col3:
    incident_hour_of_the_day = st.number_input("Incident Hour (0-23)", min_value=0, max_value=23, value=5)
    number_of_vehicles_involved = st.number_input("Vehicles Involved", value=1)
    bodily_injuries = st.number_input("Bodily Injuries", value=1)
    witnesses = st.number_input("Witnesses", value=0)
    police_report_available = st.text_input("Police Report (YES/NO)", "YES")
    claim_amount = st.number_input("Claim Amount ($)", value=71600.0)
    total_claim_amount = st.number_input("Total Claim Amount ($)", value=71600.0)

if st.button("Predict Fraud"):
    payload = {
        "policy_state": policy_state, "policy_deductible": policy_deductible,
        "policy_annual_premium": policy_annual_premium, "insured_age": insured_age,
        "insured_sex": insured_sex, "insured_education_level": insured_education_level,
        "insured_occupation": insured_occupation, "insured_hobbies": insured_hobbies,
        "incident_type": incident_type, "collision_type": collision_type,
        "incident_severity": incident_severity, "authorities_contacted": authorities_contacted,
        "incident_state": incident_state, "incident_city": incident_city,
        "incident_hour_of_the_day": incident_hour_of_the_day,
        "number_of_vehicles_involved": number_of_vehicles_involved,
        "bodily_injuries": bodily_injuries, "witnesses": witnesses,
        "police_report_available": police_report_available,
        "claim_amount": claim_amount, "total_claim_amount": total_claim_amount
    }
    
    try:
        res = requests.post("http://127.0.0.1:8000/predict", json=payload)
        if res.status_code == 200:
            result = res.json()
            if result["Fraud_Prediction"] == 1:
                st.error(f"🚨 ALERT: Fraudulent Claim Detected! (Confidence: {result['Probability']:.2%})")
            else:
                st.success(f"✅ Legitimate Claim. (Fraud Probability: {result['Probability']:.2%})")
        else:
            st.warning("API returned an error.")
    except Exception as e:
        st.error(f"Connection error: {e}")