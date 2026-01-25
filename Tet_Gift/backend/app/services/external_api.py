import requests

def get_random_joke():
    url = "https://official-joke-api.appspot.com/random_joke"

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()

        # Format lại cho frontend / user
        return {
            "type": data.get("type"),
            "question": data.get("setup"),
            "answer": data.get("punchline"),
            "id": data.get("id")
        }

    except requests.exceptions.RequestException as e:
        return {
            "error": "Cannot fetch joke",
            "detail": str(e)
        }
