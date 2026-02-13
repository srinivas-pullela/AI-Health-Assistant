import streamlit as st
import pandas as pd
import plotly.express as px

def show_probability_chart(proba, encoder):
    st.subheader("📊 Disease Probability")

    top_idx = proba.argsort()[-5:][::-1]
    top_diseases = encoder.inverse_transform(top_idx)
    top_probs = proba[top_idx]

    df = pd.DataFrame({
        "Disease": top_diseases,
        "Probability": top_probs
    })

    fig = px.bar(df,x="Disease",y="Probability",color="Probability")
    st.plotly_chart(fig,use_container_width=True)


def show_symptom_pie(fever,cough,fatigue,breathing):
    st.subheader("🧾 Selected Symptoms")

    values = {
        "Fever":fever,
        "Cough":cough,
        "Fatigue":fatigue,
        "Breathing":breathing
    }

    df = pd.DataFrame([(k,v) for k,v in values.items() if v=="Yes"],
                      columns=["Symptom","Status"])

    if len(df)>0:
        fig = px.pie(df,names="Symptom",hole=0.4)
        st.plotly_chart(fig)
