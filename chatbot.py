import requests

def get_response(message):
    try:
        r = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3:latest",
                "prompt": message,
                "stream": False
            },
            timeout=60
        )

        data = r.json()

        # güvenli okuma
        if "response" in data:
            return data["response"]
        else:
            return str(data)

    except Exception as e:
        return f"Hata: {str(e)}"