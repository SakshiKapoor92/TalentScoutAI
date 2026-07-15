import streamlit as st


def render(total_candidates):

    st.markdown("## 📊 Search Summary")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Candidates",
            total_candidates
        )

    with col2:
        st.metric(
            "Excellent",
            "-"
        )

    with col3:
        st.metric(
            "Strong",
            "-"
        )

    with col4:
        st.metric(
            "Average Score",
            "-"
        )