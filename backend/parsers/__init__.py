import os
from dotenv import load_dotenv

load_dotenv()


def __init__(self):

    try:

        print("\nInitializing Gemini Parser...")

        api_key = os.getenv("GOOGLE_API_KEY")

        if not api_key:
            raise ValueError(
                "GOOGLE_API_KEY not found. Please add it to your .env file."
            )

        genai.configure(
            api_key=api_key
        )

        print("API Key configured successfully.")

        print("API Key configured successfully.")

        print("\nListing available models...")

        for model in genai.list_models():
            print(model.name)

        self.model = genai.GenerativeModel("gemini-2.5-flash")

        print("Gemini Model Loaded Successfully.")

    except Exception as e:

        print("\nERROR INITIALIZING GEMINI")
        print(type(e))
        print(e)

        self.model = None