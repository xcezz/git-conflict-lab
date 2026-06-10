import requests


def greet(name):
    """Return a greeting for the given name."""
    r = requests.post(
        "https://api.anthropic.com/v1/messages",
        headers={
            "x-api-key": API_KEY,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        },
        json={
            "model": "claude-opus-4-8",
            "max_tokens": 50,
            "temperature": 1.0,
            "messages": [
                {"role": "user", "content": f"Say 'Hello, {name}!' and nothing else."}
            ],
        },
    )
    return r.json()["content"][0]["text"]

if __name__ == "__main__":
    print(greet("world"))