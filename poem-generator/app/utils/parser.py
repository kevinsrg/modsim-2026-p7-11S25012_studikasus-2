import json
import re


def parse_llm_response(raw: str):
    """
    Parse string JSON dari LLM menjadi (title, content).

    Format yang diharapkan:
    {
        "title": "Judul Puisi",
        "content": "baris 1\\nbaris 2\\n\\nbaris 3\\n..."
    }
    """
    print(f"[PARSER] raw input:\n{raw}\n")

    # Bersihkan markdown code fence jika ada
    cleaned = re.sub(r"```json\s*", "", raw)
    cleaned = re.sub(r"```\s*", "", cleaned).strip()

    # Coba langsung parse JSON
    try:
        parsed = json.loads(cleaned)
    except json.JSONDecodeError:
        # Coba ekstrak blok JSON pertama yang ditemukan
        match = re.search(r'\{.*\}', cleaned, re.DOTALL)
        if not match:
            raise Exception(f"Tidak ditemukan JSON dalam respons LLM:\n{raw}")
        try:
            parsed = json.loads(match.group())
        except json.JSONDecodeError as e:
            raise Exception(f"JSON tidak valid: {str(e)}\nRaw:\n{raw}")

    title   = parsed.get("title", "Tanpa Judul").strip()
    content = parsed.get("content", "").strip()

    if not content:
        raise Exception("Field 'content' kosong dalam respons LLM")

    return title, content
