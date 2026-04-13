import streamlit as st
import pandas as pd
from prediction import make_prediction
from eda import show_eda_page

st.set_page_config(
    page_title="Student Burnout Prediction",
    page_icon="🧠",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main-title {
        font-size:40px !important;
        font-weight:700;
        text-align:center;
        margin-bottom:20px;
    }
    .subtitle {
        text-align:center;
        font-size:18px;
        color:gray;
        margin-bottom:30px;
    }
    .result-card {
        padding:20px;
        border-radius:10px;
        background-color:#f0f2f6;
        text-align:center;
        font-size:22px;
        font-weight:600;
        color:#000000;
    }
    footer {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("📌 Navigation")
page = st.sidebar.radio("Select Page", ["EDA", "Prediction"])

# -------------------------
# EDA PAGE
# -------------------------
if page == "EDA":
    show_eda_page()

# -------------------------
# PREDICTION PAGE
# -------------------------
elif page == "Prediction":

    st.markdown('<div class="main-title">🧠 Student Burnout Prediction</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Predict burnout level based on academic and lifestyle factors</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Academic & Lifestyle")

        age = st.number_input("Age", 17, 30, 20)
        daily_study_hours = st.number_input("Daily Study Hours", 0.0, 15.0, 5.0)
        daily_sleep_hours = st.number_input("Daily Sleep Hours", 0.0, 12.0, 6.0)
        screen_time_hours = st.number_input("Screen Time Hours", 0.0, 15.0, 5.0)

        attendance_percentage = st.number_input("Attendance Percentage", 0.0, 100.0, 75.0)
        cgpa = st.number_input("CGPA", 0.0, 10.0, 7.0)
        physical_activity_hours = st.number_input("Physical Activity Hours", 0.0, 5.0, 1.0)

    with col2:
        st.subheader("Psychological & Profile")

        anxiety_score = st.slider("Anxiety Score", 1, 10, 5)
        depression_score = st.slider("Depression Score", 1, 10, 5)
        academic_pressure_score = st.slider("Academic Pressure Score", 1, 10, 5)
        financial_stress_score = st.slider("Financial Stress Score", 1, 10, 5)
        social_support_score = st.slider("Social Support Score", 1, 10, 5)

        gender = st.selectbox("Gender", ["Male", "Female"])
        course = st.selectbox("Course", ["Engineering", "Business", "Science", "Arts"])
        year = st.selectbox("Year", ["1st", "2nd", "3rd", "4th"])
        stress_level = st.selectbox("Stress Level", ["Low", "Medium", "High"])
        sleep_quality = st.selectbox("Sleep Quality", ["Poor", "Average", "Good"])
        internet_quality = st.selectbox("Internet Quality", ["Poor", "Good", "Excellent"])

    st.markdown("---")

    if st.button("🔍 Predict Burnout Level", use_container_width=True):

        input_df = pd.DataFrame([{
            "age": age,
            "daily_study_hours": daily_study_hours,
            "daily_sleep_hours": daily_sleep_hours,
            "screen_time_hours": screen_time_hours,
            "anxiety_score": anxiety_score,
            "depression_score": depression_score,
            "academic_pressure_score": academic_pressure_score,
            "financial_stress_score": financial_stress_score,
            "social_support_score": social_support_score,
            "physical_activity_hours": physical_activity_hours,
            "attendance_percentage": attendance_percentage,
            "cgpa": cgpa,
            "gender": gender,
            "course": course,
            "year": year,
            "stress_level": stress_level,
            "sleep_quality": sleep_quality,
            "internet_quality": internet_quality
        }])

        result = make_prediction(input_df)

        st.markdown(
            f'<div class="result-card">Predicted Burnout Level: {result}</div>',
            unsafe_allow_html=True
        )

st.markdown("---")
st.caption("Built with Streamlit | Machine Learning Project - Student Burnout Analysis")