import streamlit as st

def show_header():

    st.markdown("""
    <style>

    .header-box {
        background: linear-gradient(90deg,#e3f2fd,#bbdefb);
        padding: 25px;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        margin-bottom: 20px;
    }

    .header-title {
        font-size: 42px;
        font-weight: 800;
        background: linear-gradient(90deg,#1e88e5,#1565c0,#0d47a1);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 5px;
    }

    .header-sub {
        font-size: 18px;
        color: #333;
        letter-spacing: 1px;
    }

    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="header-box">
        <div class="header-title">🩺 AI Health Assistant</div>
        <div class="header-sub">Smart Disease Prediction System</div>
    </div>
    """, unsafe_allow_html=True)
