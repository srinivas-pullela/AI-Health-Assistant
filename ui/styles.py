import streamlit as st

def apply_styles():

    st.markdown("""
    <style>

    header {visibility:hidden;}

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1100px;
    }

    /* 🌗 Light–Dark Background */
    .stApp {
        background: linear-gradient(
            135deg,
            #e3f2fd,
            #bbdefb,
            #64b5f6,
            #1976d2
        );
    }

    /* Global text */
    html, body {
        color: #111111 !important;
    }

    /* White readable cards */
    div[data-testid="stContainer"] {
        background:white;
        padding:22px;
        border-radius:14px;
        box-shadow:0 6px 18px rgba(0,0,0,0.15);
        margin-bottom:18px;
        color:black !important;
    }

    /* Titles */
    h1 {
        color:#0d47a1 !important;
        font-weight:900;
        text-align:center;
    }

    h2, h3, p, label, span {
        color:#111111 !important;
    }

    /* Buttons */
    .stButton>button {
        background:#1565c0;
        color:white !important;
        border:none;
        border-radius:10px;
        height:3em;
        font-size:16px;
        font-weight:600;
    }

    .stButton>button:hover {
        background:#0d47a1;
    }

    /* Inputs */
    input, .stSelectbox div[data-baseweb="select"] {
        background:white !important;
        color:black !important;
        border-radius:8px;
    }

    /* Metric box */
    div[data-testid="metric-container"] {
        background:white;
        padding:12px;
        border-radius:12px;
        border-left:6px solid #1565c0;
        color:black !important;
    }

    /* 👉 SIDEBAR WHITE + BLUE MIX */
section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #ffffff,
        #e3f2fd,
        #bbdefb
    ) !important;
}

/* Sidebar text readable */
section[data-testid="stSidebar"] * {
    color: #0d1b2a !important;
}



    </style>
    """, unsafe_allow_html=True)
