import streamlit as st


def render():

    st.markdown("## 🔍 Recruiter Requirement")

    prompt = st.text_area(

        "",

        height=140,

        placeholder="""
Example:

Need Senior Python Developer

Mandatory Skills:
Python
SQL
Machine Learning

Preferred Skills:
AWS
Docker

Experience: 3 Years
Location: Bangalore
"""
    )

    search_clicked = st.button(

        "🔍 Search Candidates",

        use_container_width=True

    )

    return prompt, search_clicked