import requests


def ask_llm(prompt: str):
    try:
        res = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "gemma:2b",
                "prompt": prompt,
                "stream": False,
                # "options": {"num_predict": 100},
            },
        )
        return res.json()["response"]
    except:
        return "Ollama not running"
