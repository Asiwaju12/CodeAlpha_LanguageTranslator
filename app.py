import io
import os

from flask import Flask, jsonify, render_template, request, send_file
from gtts import gTTS

from translator import LANGUAGES, translate

app = Flask(__name__)
LANGUAGE_CODES = set(LANGUAGES.values())


@app.route("/")
@app.route("/api/index")
def home():
    return render_template("index.html", languages=LANGUAGES)


@app.route("/translate", methods=["POST"])
@app.route("/api/index/translate", methods=["POST"])
def translate_text():
    if not request.is_json:
        return jsonify({"error": "Please send the request as JSON."}), 400

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Invalid request data."}), 400

    text = data.get("text")
    source = data.get("source")
    target = data.get("target")

    if not isinstance(text, str) or not text.strip():
        return jsonify({"error": "Please enter some text."}), 400
    if len(text) > 5000:
        return jsonify({"error": "Text is too long (max 5000 characters)."}), 400
    if not isinstance(source, str) or (source != "auto" and source not in LANGUAGE_CODES):
        return jsonify({"error": "Please choose a valid source language."}), 400
    if not isinstance(target, str) or target not in LANGUAGE_CODES:
        return jsonify({"error": "Please choose a valid target language."}), 400

    try:
        result = translate(text.strip(), source, target)
        return jsonify({"translation": result})
    except Exception:
        app.logger.exception("Translation request failed")
        return jsonify({"error": "Translation failed. Please try again."}), 502


@app.route("/speak")
@app.route("/api/index/speak")
def speak():
    text = request.args.get("text", "").strip()
    lang = request.args.get("lang", "en")

    if not text:
        return jsonify({"error": "There is no text to read."}), 400
    if len(text) > 5000:
        return jsonify({"error": "Text is too long to read."}), 400
    if lang == "auto":
        lang = "en"
    if lang not in LANGUAGE_CODES:
        return jsonify({"error": "Please choose a valid language."}), 400

    try:
        mp3 = io.BytesIO()
        gTTS(text=text, lang=lang).write_to_fp(mp3)
        mp3.seek(0)
        return send_file(mp3, mimetype="audio/mpeg")
    except Exception:
        app.logger.exception("Text-to-speech request failed")
        return jsonify({"error": "Text-to-speech is unavailable right now."}), 502


if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG") == "1")
