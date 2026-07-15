import os
from dotenv import load_dotenv
from google import genai

load_dotenv()


class CandidateSummarizer:

    def __init__(self):

        self.client = genai.Client(
            api_key=os.getenv("GOOGLE_API_KEY")
        )

    def summarize(
        self,
        candidate,
        requirement
    ):

        prompt = f"""
You are an expert Technical Recruiter.

Analyze the candidate profile against the recruiter requirement.

Recruiter Requirement

Job Role:
{requirement.get("job_title", "")}

Mandatory Skills:
{", ".join(requirement.get("mandatory_skills", []))}

Preferred Skills:
{", ".join(requirement.get("preferred_skills", []))}

Experience:
{requirement.get("experience", 0)} years


Candidate Profile

Name:
{candidate.candidate_name}

Current Role:
{candidate.job_role}

Experience:
{candidate.experience} years

Skills:
{candidate.skills}

Education:
{candidate.education}

Location:
{candidate.location}

Current Company:
{candidate.current_company}

Resume Summary:
{candidate.resume_summary}


Return ONLY the following sections.

Overall Assessment

Strengths

Potential Gaps

Hiring Recommendation

Overall Match Percentage

Keep the response under 180 words.

Do NOT use markdown.
"""

        try:

            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            return response.text.strip()

        except Exception as e:

            print("\nCandidate Summary Error")
            print(e)

            return "Unable to generate AI summary."