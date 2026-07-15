import requests

BASE_URL = "http://127.0.0.1:8000/api/v1/recruitment"


def search_candidates(prompt):

    response = requests.post(

        f"{BASE_URL}/search",

        json={
            "prompt": prompt
        }

    )

    if response.status_code == 200:

        return response.json()

    try:

        error = response.json()["detail"]

    except Exception:

        error = "Unknown server error."

    raise Exception(error)