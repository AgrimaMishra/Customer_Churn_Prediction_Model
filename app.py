import streamlit as st
import pandas as pd
import joblib

model = joblib.load("models/final_churn_model.pkl")

st.title("📊 Customer Churn Prediction")

st.write("Enter customer details below. Remaining values are auto-filled.")


gender = st.selectbox("Gender", ["Male", "Female"])
SeniorCitizen = st.selectbox("Senior Citizen", [0, 1])
Partner = st.selectbox("Has Partner?", ["Yes", "No"])
Dependents = st.selectbox("Has Dependents?", ["Yes", "No"])
tenure = st.slider("Tenure (months)", 0, 72, 12)

Contract = st.selectbox(
    "Contract Type",
    ["Month-to-month", "One year", "Two year"]
)

MonthlyCharges = st.number_input("Monthly Charges", min_value=0.0, value=70.0)
TotalCharges = st.number_input("Total Charges", min_value=0.0, value=tenure * MonthlyCharges)


default_features = {
    "PhoneService": "Yes",
    "MultipleLines": "No",
    "InternetService": "Fiber optic",
    "OnlineSecurity": "No",
    "OnlineBackup": "No",
    "DeviceProtection": "No",
    "TechSupport": "No",
    "StreamingTV": "No",
    "StreamingMovies": "No",
    "PaperlessBilling": "Yes",
    "PaymentMethod": "Electronic check"
}


input_data = pd.DataFrame([{
    "gender": gender,
    "SeniorCitizen": SeniorCitizen,
    "Partner": Partner,
    "Dependents": Dependents,
    "tenure": tenure,
    "PhoneService": default_features["PhoneService"],
    "MultipleLines": default_features["MultipleLines"],
    "InternetService": default_features["InternetService"],
    "OnlineSecurity": default_features["OnlineSecurity"],
    "OnlineBackup": default_features["OnlineBackup"],
    "DeviceProtection": default_features["DeviceProtection"],
    "TechSupport": default_features["TechSupport"],
    "StreamingTV": default_features["StreamingTV"],
    "StreamingMovies": default_features["StreamingMovies"],
    "Contract": Contract,
    "PaperlessBilling": default_features["PaperlessBilling"],
    "PaymentMethod": default_features["PaymentMethod"],
    "MonthlyCharges": MonthlyCharges,
    "TotalCharges": TotalCharges
}])


if st.button("Predict Churn"):
    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]  # Churn probability

    if prediction == 1:
        st.error("⚠️ Customer is likely to churn")
    else:
        st.success("✅ Customer is likely to stay")

    st.markdown(
        f"""
        ### 📊 Churn Probability
        **{probability * 100:.2f}%**
        """
    )
