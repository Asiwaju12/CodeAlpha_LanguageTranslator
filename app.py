import io

from flask import Flask, jsonify, render_template, request, send_file
from gtts import gTTS

from translator import LANGUAGES, translate

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html", languages=LANGUAGES)


@app.route("/translate", methods=["POST"])
def translate_text():
    data = request.json
    text = data.get("text", "").strip()
    if not text:
        return jsonify({"error": "Please enter some text"}), 400
    if len(text) > 5000:
        return jsonify({"error": "Text is too long (max 5000 characters)"}), 400

    try:
        result = translate(text, data["source"], data["target"])
    except Exception as e:
        return jsonify({"error": "Translation failed: " + str(e)}), 500
    return jsonify({"translation": result})


# text to speech, returns an mp3
@app.route("/speak")
def speak():
    text = request.args.get("text", "")
    lang = request.args.get("lang", "en")
    try:
        mp3 = io.BytesIO()
        gTTS(text=text, lang=lang).write_to_fp(mp3)
        mp3.seek(0)
        return send_file(mp3, mimetype="audio/mpeg")
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
