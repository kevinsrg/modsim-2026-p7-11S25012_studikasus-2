from flask import Blueprint, request, jsonify
from app.services.poem_service import create_poem, get_all_poems, get_poem_by_id

poem_bp     = Blueprint("poem", __name__)
VALID_MOODS = ["bahagia", "sedih", "galau", "semangat"]


@poem_bp.route("/poems/generate", methods=["POST"])
def generate():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Body request tidak boleh kosong"}), 400

    theme        = data.get("theme", "").strip()
    mood         = data.get("mood", "").strip().lower()
    stanza_count = data.get("stanza_count")

    if not theme:
        return jsonify({"error": "Field 'theme' wajib diisi"}), 400
    if not mood:
        return jsonify({"error": "Field 'mood' wajib diisi"}), 400
    if mood not in VALID_MOODS:
        return jsonify({"error": f"Mood tidak valid. Pilihan: {', '.join(VALID_MOODS)}"}), 400
    if stanza_count is None:
        return jsonify({"error": "Field 'stanza_count' wajib diisi"}), 400
    if not isinstance(stanza_count, int) or stanza_count <= 0:
        return jsonify({"error": "stanza_count harus angka lebih dari 0"}), 400
    if stanza_count > 10:
        return jsonify({"error": "stanza_count maksimal 10 bait"}), 400

    try:
        result = create_poem(theme, mood, stanza_count)
        return jsonify(result), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@poem_bp.route("/poems", methods=["GET"])
def get_all():
    page     = request.args.get("page", default=1, type=int)
    per_page = min(request.args.get("per_page", default=10, type=int), 50)
    return jsonify(get_all_poems(page=page, per_page=per_page))


@poem_bp.route("/poems/<int:poem_id>", methods=["GET"])
def get_detail(poem_id):
    poem = get_poem_by_id(poem_id)
    if not poem:
        return jsonify({"error": f"Puisi id={poem_id} tidak ditemukan"}), 404
    return jsonify(poem)
