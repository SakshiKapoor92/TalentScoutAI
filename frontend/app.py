import streamlit as st

from services.api import search_candidates

from components.search_box import render as render_search
from components.metrics import render as render_metrics
from components.sidebar import render as render_sidebar
from components.candidate_card import render as render_candidate


# ---------------------------------------------------
# Page Configuration
# ---------------------------------------------------

st.set_page_config(
    page_title="TalentScout AI",
    page_icon="🤖",
    layout="wide"
)

# ---------------------------------------------------
# Sidebar
# ---------------------------------------------------

render_sidebar()

# ---------------------------------------------------
# Header
# ---------------------------------------------------

st.title("🤖 TalentScout AI")
st.caption("AI Powered Recruitment Platform")

st.divider()

# ---------------------------------------------------
# Search Section
# ---------------------------------------------------

prompt, search_clicked = render_search()

# ---------------------------------------------------
# Search Action
# ---------------------------------------------------

if search_clicked:

    if prompt.strip() == "":

        st.warning("Please enter a recruiter requirement.")

        st.stop()

    try:

        with st.spinner("🤖 AI is searching candidates..."):

            result = search_candidates(prompt)

        candidates = result["candidates"]

        st.divider()

        render_metrics(len(candidates))

        st.divider()

        if len(candidates) == 0:

            st.info(
                "No matching candidates were found for this requirement.\n\n"
                "Try broadening your search or using different skills or job titles."
            )

        else:

            st.subheader("🏆 Top Ranked Candidates")

            for candidate in candidates:

                render_candidate(candidate)

    except Exception as e:

        st.error("❌ Requirement could not be processed.")

        st.warning(str(e))

        st.info(
            """
### 💡 Try entering more specific requirements.

Example searches:

• Need a Java Developer with Spring Boot and AWS having 5 years experience

• Looking for a Data Scientist skilled in Python, Machine Learning and SQL

• Need a React Developer with JavaScript and TypeScript
"""
        )