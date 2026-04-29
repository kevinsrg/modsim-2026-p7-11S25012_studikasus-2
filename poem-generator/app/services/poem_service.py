from app.extensions import SessionLocal
from app.models.poem import Poem
from app.models.poem_request import PoemRequest
from app.services.llm_service import generate_from_llm
from app.utils.parser import parse_llm_response


def create_poem(theme: str, mood: str, stanza_count: int):
    session = SessionLocal()
    try:
        prompt = (
            f"Buatkan sebuah puisi dalam Bahasa Indonesia dengan ketentuan berikut:\n"
            f"- Tema         : {theme}\n"
            f"- Suasana hati : {mood}\n"
            f"- Jumlah bait  : {stanza_count} bait (setiap bait 4 baris)\n"
            f"- Gunakan bahasa puitis yang sesuai suasana.\n\n"
            f"Balas HANYA dengan JSON berikut, tanpa teks lain:\n"
            f'{{"title": "Judul Puisi", "content": "Baris 1\\nBaris 2\\nBaris 3\\nBaris 4\\n\\nBaris 5\\n..."}}'
        )

        raw     = generate_from_llm(prompt)
        title, content = parse_llm_response(raw)

        # Simpan log request
        req_log = PoemRequest(theme=theme, mood=mood, stanza_count=stanza_count)
        session.add(req_log)
        session.commit()

        # Simpan puisi
        poem = Poem(title=title, content=content, request_id=req_log.id)
        session.add(poem)
        session.commit()

        return {
            "id"         : poem.id,
            "title"      : poem.title,
            "content"    : poem.content,
            "request_id" : req_log.id,
            "created_at" : poem.created_at.isoformat(),
            "request": {
                "theme"        : theme,
                "mood"         : mood,
                "stanza_count" : stanza_count
            }
        }

    except Exception as e:
        session.rollback()
        raise e
    finally:
        session.close()


def get_all_poems(page: int = 1, per_page: int = 10):
    session = SessionLocal()
    try:
        query = session.query(Poem)
        total = query.count()
        data  = (
            query
            .order_by(Poem.id.desc())
            .offset((page - 1) * per_page)
            .limit(per_page)
            .all()
        )
        result = [
            {
                "id"         : p.id,
                "title"      : p.title,
                "content"    : p.content,
                "request_id" : p.request_id,
                "created_at" : p.created_at.isoformat()
            }
            for p in data
        ]
        return {
            "page"        : page,
            "per_page"    : per_page,
            "total"       : total,
            "total_pages" : (total + per_page - 1) // per_page if total > 0 else 0,
            "data"        : result
        }
    finally:
        session.close()


def get_poem_by_id(poem_id: int):
    session = SessionLocal()
    try:
        poem = session.query(Poem).filter(Poem.id == poem_id).first()
        if not poem:
            return None

        req = session.query(PoemRequest).filter(PoemRequest.id == poem.request_id).first()

        return {
            "id"         : poem.id,
            "title"      : poem.title,
            "content"    : poem.content,
            "request_id" : poem.request_id,
            "created_at" : poem.created_at.isoformat(),
            "request": {
                "theme"        : req.theme if req else None,
                "mood"         : req.mood if req else None,
                "stanza_count" : req.stanza_count if req else None
            }
        }
    finally:
        session.close()
