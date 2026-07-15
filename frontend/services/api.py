import requests

API_URL = "http://127.0.0.1:8000/api/v1/recruitment/search"


def search_candidates(prompt):

    payload = {
        "prompt": prompt
    }

    print("Sending Request:")
    print(payload)

    response = requests.post(
        API_URL,
        json=payload,
        timeout=60
    )

    print("Status Code:", response.status_code)
    print("Response Text:")
    print(response.text)

    response.raise_for_status()

    return response.json()