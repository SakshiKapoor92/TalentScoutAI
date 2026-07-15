import streamlit as st
import requests

st.set_page_config(
    page_title="TalentScout AI Analytics",
    layout="wide"
)

st.title("📊 TalentScout AI Analytics Dashboard")

API = "http://127.0.0.1:8000/api/v1/dashboard/analytics"

data = requests.get(API).json()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Searches",
        data["total_requests"]
    )

with col2:
    st.metric(
        "Cache Hit Rate",
        f'{data["cache_hit_rate"]}%'
    )

with col3:
    st.metric(
        "Average Confidence",
        data["average_confidence"]
    )

st.divider()

st.subheader("Parser Statistics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Local Parser",
        data["local_parser"]
    )

with col2:
    st.metric(
        "Gemini Parser",
        data["gemini_parser"]
    )

with col3:
    st.metric(
        "Cache Used",
        data["cache_parser"]
    )

st.divider()

st.subheader("Semantic Search")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Semantic Candidates",
        data["avg_semantic_candidates"]
    )

with col2:
    st.metric(
        "Final Ranked Candidates",
        data["avg_final_candidates"]
    )