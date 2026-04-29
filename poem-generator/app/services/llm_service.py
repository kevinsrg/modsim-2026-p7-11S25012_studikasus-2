import requests
from app.config import Config


def generate_from_llm(prompt: str) -> str:
    """
    Kirim prompt ke OpenRouter dan kembalikan teks respons (string mentah).
    """
    headers = {
        "Authorization": f"Bearer {Config.OPENROUTER_TOKEN}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost:5000",
        "X-Title": "Puisi Generator"
    }

    payload = {
        "model": Config.OPENROUTER_MODEL,
        "messages": [
            {
                "role": "system",
                "content": (
                    "Kamu adalah penyair berbahasa Indonesia. "
                    "Selalu balas HANYA dengan JSON valid, tanpa teks tambahan, "
                    "tanpa markdown code fence."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.9
    }

    response = requests.post(
        f"{Config.OPENROUTER_BASE_URL}/chat/completions",
        headers=headers,
        json=payload,
        timeout=60
    )

    print(f"[LLM] status  : {response.status_code}")
    print(f"[LLM] response: {response.text[:500]}")

    if response.status_code != 200:
        raise Exception(f"LLM request failed ({response.status_code}): {response.text}")

    data = response.json()

    # Ambil teks dari choices[0].message.content
    try:
        return data["choices"][0]["message"]["content"]
    except (KeyError, IndexError) as e:
        raise Exception(f"Format respons OpenRouter tidak dikenal: {str(e)}\n{data}")
