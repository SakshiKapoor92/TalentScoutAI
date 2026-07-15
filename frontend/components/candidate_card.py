import streamlit as st


def render(candidate):

    with st.container(border=True):

        left, right = st.columns([5, 1])

        with left:

            st.subheader(candidate["candidate_name"])
            st.caption(candidate["job_role"])

            st.write(f"**Experience:** {candidate['experience']} Years")
            st.write(f"**Location:** {candidate.get('location', '-')}")
            st.write(f"**Education:** {candidate.get('education', '-')}")
            st.write(f"**University:** {candidate.get('university', '-')}")
            st.write(f"**Company:** {candidate.get('current_company', '-')}")
            st.write(f"**Notice Period:** {candidate.get('notice_period', '-')}")
            st.write(f"**Certifications:** {candidate.get('certifications', '-')}")
            st.write(f"**Skills:** {candidate['skills']}")

        with right:

            st.metric(
                "⭐ Score",
                candidate["score"]
            )

            st.write(candidate["match_level"])

        st.progress(candidate["score"] / 100)

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            st.success(
                "Matched Skills\n\n"
                + ", ".join(candidate["matched_skills"])
            )

        with col2:

            if candidate["missing_skills"]:

                st.error(
                    "Missing Skills\n\n"
                    + ", ".join(candidate["missing_skills"])
                )

            else:

                st.success("No Missing Skills")

        with st.expander("View Complete Candidate Details"):

            st.subheader("Score Breakdown")

            col1, col2 = st.columns(2)

            with col1:

                st.metric("Role Score", candidate["role_score"])
                st.metric("Mandatory Skills", candidate["mandatory_skill_score"])
                st.metric("Preferred Skills", candidate["preferred_skill_score"])

            with col2:

                st.metric("Experience", candidate["experience_score"])
                st.metric("Education", candidate["education_score"])
                st.metric("Location", candidate["location_score"])

            st.divider()

            st.subheader("Resume Summary")

            st.write(candidate.get("resume_summary", "-"))

            st.divider()

            st.subheader("Compensation")

            st.write(f"Current CTC : ₹ {candidate.get('current_ctc',0):,}")
            st.write(f"Expected CTC : ₹ {candidate.get('expected_ctc',0):,}")

            st.divider()

            st.subheader("Social Profiles")

            if candidate.get("linkedin"):
                st.write(candidate["linkedin"])

            if candidate.get("github"):
                st.write(candidate["github"])

            st.divider()

            st.subheader("AI Insights")

            if candidate["strengths"]:

                st.success("\n".join(candidate["strengths"]))

            if candidate["gaps"]:

                st.warning("\n".join(candidate["gaps"]))