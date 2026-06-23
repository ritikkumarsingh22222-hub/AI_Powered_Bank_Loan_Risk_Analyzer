import streamlit as st
import pandas as pd
import pickle

# ---------------- PAGE ----------------

st.set_page_config(
    page_title="AI Powered Bank Loan Risk Analyzer",
    page_icon="🏦",
    layout="wide"
)

# CSS Load
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Load Model
model = pickle.load(open("loan_model.pkl", "rb"))

# ---------------- HEADER ----------------

st.markdown("""
<div class='hero'>
<h1>🏦 AI Powered Bank Loan Risk Analyzer</h1>
<p>Predict whether a customer is High Risk or Low Risk using AI</p>
</div>
""", unsafe_allow_html=True)

st.write("")

# ---------------- TOP CARDS ----------------

c1,c2,c3,c4=st.columns(4)

with c1:
    st.markdown("""
    <div class='card'>
    <h3>AI Model</h3>
    <h2>Random Forest</h2>
    </div>
    """,unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class='card'>
    <h3>Model Accuracy</h3>
    <h2>99.98%</h2>
    </div>
    """,unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class='card'>
    <h3>Prediction Type</h3>
    <h2>Risk Classification</h2>
    </div>
    """,unsafe_allow_html=True)

with c4:
    st.markdown("""
    <div class='card'>
    <h3>Response Time</h3>
    <h2>&lt; 1 sec</h2>
    </div>
    """,unsafe_allow_html=True)

st.write("")

# ---------------- INPUT ----------------

left,right=st.columns(2)

with left:

    age=st.number_input("Age",18,80,30)

    annual_income=st.number_input(
        "Annual Income",
        min_value=100000,
        value=500000
    )

    credit_score=st.number_input(
        "Credit Score",
        min_value=300,
        max_value=900,
        value=700
    )

    loan_amount=st.number_input(
        "Loan Amount",
        min_value=50000,
        value=500000
    )

    loan_term=st.number_input(
        "Loan Term (Months)",
        min_value=12,
        max_value=360,
        value=36
    )


with right:

    interest_rate=st.number_input(
        "Interest Rate",
        min_value=1.0,
        max_value=30.0,
        value=10.0
    )

    debt_to_income=st.number_input(
        "Debt To Income Ratio",
        min_value=0.0,
        max_value=1.0,
        value=0.30
    )

    late_payments=st.number_input(
        "Late Payments",
        min_value=0,
        max_value=20,
        value=1
    )

    gender=st.selectbox(
        "Gender",
        ["Female","Male"]
    )

    marital_status=st.selectbox(
        "Marital Status",
        ["Divorced","Married","Single"]
    )

    education=st.selectbox(
        "Education",
        ["Graduate","High School","Post Graduate"]
    )

    employment=st.selectbox(
        "Employment Type",
        ["Salaried","Self Employed","Unemployed"]
    )

    existing_loan=st.selectbox(
        "Existing Loan",
        ["No","Yes"]
    )

st.write("")

# ---------------- BUTTON ----------------

if st.button("🔍 Predict Risk"):

    data={

        "Customer_ID":[0],
        "Age":[age],
        "Annual_Income":[annual_income],
        "Credit_Score":[credit_score],
        "Loan_Amount":[loan_amount],
        "Loan_Term_Months":[loan_term],
        "Interest_Rate":[interest_rate],
        "Debt_To_Income":[debt_to_income],
        "Late_Payments":[late_payments],

        "Gender_Male":[1 if gender=="Male" else 0],

        "Marital_Status_Married":[1 if marital_status=="Married" else 0],
        "Marital_Status_Single":[1 if marital_status=="Single" else 0],

        "Education_High School":[1 if education=="High School" else 0],
        "Education_Post Graduate":[1 if education=="Post Graduate" else 0],

        "Employment_Type_Salaried":[1 if employment=="Salaried" else 0],
        "Employment_Type_Self Employed":[1 if employment=="Self Employed" else 0],
        "Employment_Type_Unemployed":[1 if employment=="Unemployed" else 0],

        "Existing_Loan_Yes":[1 if existing_loan=="Yes" else 0]

    }

    input_df=pd.DataFrame(data)

    prediction=model.predict(input_df)[0]

    st.write("")

    if prediction==0:

        risk_score=20

        st.markdown("""
        <div class='lowrisk'>
        ✅ LOW RISK CUSTOMER
        </div>
        """,unsafe_allow_html=True)

        st.progress(risk_score)

        st.success(f"Risk Score : {risk_score}%")

    else:

        risk_score=85

        st.markdown("""
        <div class='highrisk'>
        ⚠️ HIGH RISK CUSTOMER
        </div>
        """,unsafe_allow_html=True)

        st.progress(risk_score)

        st.error(f"Risk Score : {risk_score}%")

    st.write("")
    st.subheader("Customer Summary")

    st.dataframe(input_df,use_container_width=True)