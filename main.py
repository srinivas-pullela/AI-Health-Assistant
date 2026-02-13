import streamlit as st
import time

from ui.header import show_header
from ui.styles import apply_styles
from ui.inputs import get_inputs
from ui.charts import show_probability_chart, show_symptom_pie

from app.chatbot import predict_disease_with_proba, encoder
from app.utils import encode_inputs

st.set_page_config(page_title="AI Health Assistant",layout="wide")

apply_styles()
show_header()

age, gender, bp, chol, fever, cough, fatigue, breathing = get_inputs()

predict_btn = st.sidebar.button("🔍 Predict Disease")

if predict_btn:

    with st.spinner("Analyzing..."):
        time.sleep(1)

    data = encode_inputs(fever,cough,fatigue,breathing,
                         age,gender,bp,chol)

    disease, proba = predict_disease_with_proba(data)

    st.success(f"Predicted Disease: {disease}")

    show_probability_chart(proba, encoder)
    show_symptom_pie(fever,cough,fatigue,breathing)

# ---------- SIDEBAR INFO PANEL ----------
with st.sidebar:

    st.title("🩺 AI Health Assistant")

    st.markdown("---")

    st.subheader("ℹ️ About")
    st.write("""
    This AI tool predicts possible diseases  
    based on symptoms and patient data.
    
    ⚠️ Not a medical diagnosis.
    """)

    st.markdown("---")

    st.subheader("📋 How to Use")
    st.write("""
    1. Enter patient details  
    2. Select symptoms  
    3. Click Predict  
    4. View results
    """)

    st.markdown("---")

    st.subheader("💡 Health Tips")
    st.write("""
    ✅ Drink water  
    ✅ Sleep well  
    ✅ Exercise daily  
    ✅ Eat healthy
    """)

    st.markdown("---")

    st.subheader("🚑 Emergency")
    st.error("""
    Chest pain?  
    Breathing issues?  
    
    ➜ Visit doctor immediately
    """)

    st.markdown("---")

    st.caption("Made with ❤️ using AI")

