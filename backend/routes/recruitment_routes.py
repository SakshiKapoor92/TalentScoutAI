from fastapi import APIRouter, HTTPException

from backend.schemas.search_schema import (
    SearchRequest,
    SearchResponse,
    CandidateResult,
)

from backend.agents.recruiter_agent import RecruiterAgent


router = APIRouter(
    prefix="/api/v1/recruitment",
    tags=["Recruitment"],
)


@router.post(
    "/search",
    response_model=SearchResponse,
)
def search_candidates(request: SearchRequest):

    # ---------------------------------------
    # Create Agent
    # ---------------------------------------

    agent = RecruiterAgent()

    # ---------------------------------------
    # Run Search
    # ---------------------------------------

    ranked_candidates = agent.think(
        request.prompt
    )

    # ---------------------------------------
    # Validation Error
    # ---------------------------------------

    if isinstance(ranked_candidates, dict):

        if "error" in ranked_candidates:

            raise HTTPException(

                status_code=400,

                detail=ranked_candidates["error"]

            )

    # ---------------------------------------
    # Build Response
    # ---------------------------------------

    response = []

    for rank, item in enumerate(

        ranked_candidates,

        start=1

    ):

        candidate = item["candidate"]

        response.append(

            CandidateResult(

                # Ranking

                rank=rank,

                score=item["score"],

                match_level=item["match_level"],

                recommendation=item["recommendation"],

                # Candidate

                candidate_name=candidate.candidate_name,

                job_role=candidate.job_role,

                experience=candidate.experience,

                skills=candidate.skills,

                # Education

                education=candidate.education,

                university=candidate.university,

                graduation_year=candidate.graduation_year,

                # Location

                location=candidate.location,

                # Company

                current_company=candidate.current_company,

                # Salary

                current_ctc=candidate.current_ctc,

                expected_ctc=candidate.expected_ctc,

                # Hiring

                notice_period=candidate.notice_period,

                # Certifications

                certifications=candidate.certifications,

                # Social

                linkedin=candidate.linkedin,

                github=candidate.github,

                # Resume

                resume_summary=candidate.resume_summary,

                # Score Breakdown

                role_score=item["role_score"],

                mandatory_skill_score=item["mandatory_skill_score"],

                preferred_skill_score=item["preferred_skill_score"],

                experience_score=item["experience_score"],

                education_score=item["education_score"],

                location_score=item["location_score"],

                # AI Analysis

                matched_skills=item["matched_skills"],

                missing_skills=item["missing_skills"],

                strengths=item["strengths"],

                gaps=item["gaps"],

            )

        )

    return SearchResponse(

        candidates=response

    )