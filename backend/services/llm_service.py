import os
import json

import google.generativeai as genai

from dotenv import load_dotenv


# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)


class LLMService:

    def __init__(self):

        self.model = genai.GenerativeModel(
            "gemini-2.5-flash"
        )

    def generate(self, prompt: str):

        response = self.model.generate_content(prompt)

        return response.text

    def generate_json(self, prompt: str):

        response = self.model.generate_content(prompt)

        text = response.text.strip()

        # Remove markdown code fences if Gemini returns them
        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

        return json.loads(text)