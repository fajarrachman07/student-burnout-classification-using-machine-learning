import streamlit as st

def show_eda_page():
    st.title("Exploratory Data Analysis")

    st.image("https://images.unsplash.com/photo-1522202176988-66273c2fd55f", 
             caption="Student Academic Environment", use_container_width=True)

    st.write("""
    This project analyzes student burnout level 
    based on academic, psychological, and lifestyle factors.
    """)

    st.subheader("Key Features Used in Modeling")

    st.markdown("""
    - Academic Performance (CGPA, Attendance)
    - Study & Sleep Patterns
    - Psychological Scores (Anxiety, Depression)
    - Lifestyle Factors
    """)

    st.info("Model trained using Random Forest classifier.")