import streamlit as st


def render():

    with st.sidebar:

        st.title("TalentScout AI")

        st.divider()

        st.header("Filters")

        st.selectbox(

            "Experience",

            [

                "All",

                "0-2 Years",

                "3-5 Years",

                "5+ Years"

            ]

        )

        st.selectbox(

            "Recommendation",

            [

                "All",

                "Highly Recommended",

                "Recommended",

                "Consider",

                "Not Recommended"

            ]

        )

        st.slider(

            "Minimum Score",

            0,

            100,

            70

        )