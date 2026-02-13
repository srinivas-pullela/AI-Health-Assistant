import streamlit as st

def get_inputs():

    # ---------- CUSTOM STYLES ----------
    st.markdown("""
    <style>

    /* Section headers */
    .section-title {
        font-size:22px;
        font-weight:600;
        color:#2E86C1;
        margin-bottom:5px;
    }

    /* Card glow */
    div[data-testid="stContainer"] {
        border-radius:15px;
        padding:15px;
        background: #f9fbfd;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.05);
    }

    /* Checkbox scale */
    input[type="checkbox"] {
        transform: scale(1.2);
    }

    </style>
    """, unsafe_allow_html=True)

    # ---------- TITLE ----------
    st.markdown('<div class="section-title">🧑 Patient Information</div>', unsafe_allow_html=True)
    st.caption("Provide details for better AI prediction")

    progress = st.progress(20)

    # ---------- CARD 1 ----------
    with st.container(border=True):

        col1, col2 = st.columns(2)

        with col1:
            age = st.slider(
                "🎂 Age",
                1, 100, 25,
                help="Patient age in years"
            )

            gender = st.radio(
                "👤 Gender",
                ["Male", "Female"],
                horizontal=True
            )

        with col2:
            bp = st.selectbox(
                "🩸 Blood Pressure",
                ["Low","Normal","High"]
            )

            chol = st.selectbox(
                "🧪 Cholesterol",
                ["Low","Normal","High"]
            )

    progress.progress(50)

    st.write("")

    # ---------- SYMPTOMS ----------
    st.markdown('<div class="section-title">🤒 Symptoms Check</div>', unsafe_allow_html=True)
    st.caption("Select symptoms you feel")

    with st.container(border=True):

        col3, col4 = st.columns(2)

        with col3:
            fever = st.toggle("🌡 Fever")
            cough = st.toggle("😷 Cough")

        with col4:
            fatigue = st.toggle("😴 Fatigue")
            breathing = st.toggle("🫁 Difficulty Breathing")

    progress.progress(80)

    # ---------- SMART FEEDBACK ----------
    selected = sum([fever, cough, fatigue, breathing])

    if selected == 0:
        st.info("ℹ️ No symptoms selected")
    elif selected <= 2:
        st.success("🙂 Mild symptoms recorded")
    else:
        st.warning("⚠️ Multiple symptoms detected")

    # ---------- LIVE METRIC ----------
    st.metric("Symptoms Selected", selected)

    # ---------- AI TIP ----------
    st.markdown(
        "> 💡 **AI Tip:** Accurate symptom selection improves prediction."
    )

    progress.progress(100)

    # Convert to Yes/No
    fever = "Yes" if fever else "No"
    cough = "Yes" if cough else "No"
    fatigue = "Yes" if fatigue else "No"
    breathing = "Yes" if breathing else "No"

    return age, gender, bp, chol, fever, cough, fatigue, breathing
