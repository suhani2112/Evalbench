import time
import requests


OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"


def generate_response(
    prompt: str,
    model: str = "qwen2.5:1.5b"
) -> dict:
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }

    start_time = time.perf_counter()

    try:
        response = requests.post(
            OLLAMA_GENERATE_URL,
            json=payload,
            timeout=120
        )

        response.raise_for_status()
        data = response.json()

        latency_ms = (time.perf_counter() - start_time) * 1000

        return {
            "model": model,
            "prompt": prompt,
            "response": data.get("response", "").strip(),
            "latency_ms": round(latency_ms, 2),
            "prompt_tokens": data.get("prompt_eval_count", 0),
            "output_tokens": data.get("eval_count", 0),
            "success": True,
            "error": None
        }

    except requests.RequestException as error:
        return {
            "model": model,
            "prompt": prompt,
            "response": "",
            "latency_ms": 0,
            "prompt_tokens": 0,
            "output_tokens": 0,
            "success": False,
            "error": str(error)
        }