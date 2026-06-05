import streamlit as st


def show_ats_score(score):

    st.metric(
        label="ATS Score",
        value=score
    )