
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"

# Load trained model and features
model = joblib.load(OUTPUT_DIR / "churn_model.pkl")
features = joblib.load(OUTPUT_DIR / "model_features.pkl")

# Page configuration
st.set_page_config(
    page_title="Customer Churn Intelligence",
    page_icon="📊",
    layout="centered"
)

st.title("📊 Customer Churn Intelligence")
st.write("Predict whether a telecom customer is likely to leave the company.")

# Customer input form
with st.form("customer_form"):

    st.subheader("Customer Information")

    col1, col2 = st.columns(2)

    with col1:
        tenure = st.number_input("Tenure (months)", 0, 72, 12)
        monthly = st.number_input("Monthly Charges", 0.0, 200.0, 70.0)
        total = st.number_input("Total Charges", 0.0, 10000.0, 840.0)
        senior = st.selectbox("Senior Citizen", [0, 1])
        contract = st.selectbox(
            "Contract",
            ["Month-to-month", "One year", "Two year"]
        )

    with col2:
        internet = st.selectbox(
            "Internet Service",
            ["DSL", "Fiber optic", "No"]
        )
        tech = st.selectbox(
            "Tech Support",
            ["Yes", "No", "No internet service"]
        )
        security = st.selectbox(
            "Online Security",
            ["Yes", "No", "No internet service"]
        )
        payment = st.selectbox(
            "Payment Method",
            [
                "Electronic check",
                "Mailed check",
                "Bank transfer (automatic)",
                "Credit card (automatic)"
            ]
        )
        paperless = st.selectbox(
            "Paperless Billing",
            ["Yes", "No"]
        )

    submitted = st.form_submit_button("Predict Churn")

# Prediction
if submitted:

    customer = pd.DataFrame([{
        "tenure": tenure,
        "MonthlyCharges": monthly,
        "TotalCharges": total,
        "Contract": contract,
        "InternetService": internet,
        "TechSupport": tech,
        "OnlineSecurity": security,
        "PaymentMethod": payment,
        "PaperlessBilling": paperless,
        "SeniorCitizen": senior
    }])

    customer = customer[features]

    probability = model.predict_proba(customer)[0][1]
    prediction = int(probability >= 0.5)

    st.subheader("Prediction Result")

    st.metric("Churn Probability", f"{probability:.1%}")

    if prediction == 1:
        st.error("Customer is predicted to churn.")
        st.write("Recommendation: Contact the customer and consider a retention offer.")
    else:
        st.success("Customer is predicted to stay.")
        st.write("Recommendation: Continue regular customer engagement.")
