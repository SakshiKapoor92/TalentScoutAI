import os
import json
import re

from dotenv import load_dotenv
from google import genai


# ==========================================================
# Load Environment Variables
# ==========================================================

load_dotenv()


class GeminiRequirementParser:

    def __init__(self):

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:

            raise ValueError(
                "GEMINI_API_KEY not found in .env file"
            )

        print("\n" + "=" * 80)
        print("INITIALIZING GEMINI")
        print("=" * 80)
        print(f"API Key Loaded : {api_key[:10]}********")

        self.client = genai.Client(
            api_key=api_key
        )

    # ==========================================================
    # Parse Requirement
    # ==========================================================

    def parse(self, prompt: str):

        system_prompt = f"""
You are an expert Recruitment Requirement Parser.

Extract recruiter requirements and return ONLY valid JSON.

Required format:

{{
    "job_title":"",
    "mandatory_skills":[],
    "preferred_skills":[],
    "experience":0,
    "education":"",
    "location":""
}}

Rules:

1. Return JSON only.
2. No explanations.
3. mandatory_skills must be list.
4. preferred_skills must be list.
5. experience must be integer.
6. Missing values:
   ""
   []
   0

Recruiter Requirement:

{prompt}
"""

        try:

            print("\n" + "=" * 80)
            print("CALLING GEMINI")
            print("=" * 80)

            response = self.client.models.generate_content(

                model="gemini-2.5-flash",

                contents=system_prompt

            )

            print("\nGemini Response Received")

            # ==================================================
            # DEBUG RESPONSE
            # ==================================================

            try:

                print("\nResponse Text:")
                print(response.text)

            except Exception as e:

                print("\nUnable to read response.text")
                print(e)

            # ==================================================
            # CLEAN RESPONSE
            # ==================================================

            text = response.text.strip()

            text = re.sub(
                r"```json",
                "",
                text
            )

            text = re.sub(
                r"```",
                "",
                text
            )

            text = text.strip()

            print("\nParsed JSON String:")
            print(text)

            result = json.loads(text)

            print("\nGemini Parsing Successful")

            return result

        except Exception as e:

            print("\n" + "=" * 80)
            print("GEMINI PARSER ERROR")
            print("=" * 80)

            print(type(e).__name__)
            print(str(e))

            print("=" * 80)

            return {

                "job_title": "",

                "mandatory_skills": [],

                "preferred_skills": [],

                "experience": 0,

                "education": "",

                "location": ""

            }