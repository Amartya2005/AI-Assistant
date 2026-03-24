import requests
import pyjokes


def get_random_joke() -> str:
    url = "https://v2.jokeapi.dev/joke/Any"
    params = {
        "type": "single"
    }

    try:
        response = requests.get(url, params=params, timeout=5)
        response.raise_for_status()
        data = response.json()

        if data.get("error"):
            return pyjokes.get_joke()

        if data.get("type") == "single":
            return data.get("joke", "I couldn't find a joke right now.")

        if data.get("type") == "twopart":
            return f"{data.get('setup', '')} ... {data.get('delivery', '')}"

        return "I couldn't find a joke right now."

    except Exception:
        return pyjokes.get_joke()