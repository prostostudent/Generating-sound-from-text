from flask import Flask, render_template, request, send_file
import edge_tts
import asyncio
import os
import uuid

app = Flask(__name__)

# Мапінг мов і голосів
voices = {
    "uk": {
        "female": "uk-UA-PolinaNeural",
        "male": "uk-UA-OstapNeural"
    },
    "en": {
        "female": "en-US-JennyNeural",
        "male": "en-US-GuyNeural"
    },
    "pl": {
        "female": "pl-PL-ZofiaNeural",
        "male": "pl-PL-MarekNeural"
    },
    "de": {
        "female": "de-DE-KatjaNeural",
        "male": "de-DE-ConradNeural"
    }
}

async def generate_tts(text, voice, filename):
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(filename)

@app.route("/", methods=["GET", "POST"])
def index():
    audio_file = None

    if request.method == "POST":
        text = request.form["text"]
        lang = request.form["language"]
        gender = request.form["gender"]

        voice = voices[lang][gender]

        filename = f"static/audio/{uuid.uuid4()}.mp3"

        asyncio.run(generate_tts(text, voice, filename))

        audio_file = filename

    return render_template("index.html", audio_file=audio_file)


@app.route("/download/<path:filename>")
def download(filename):
    return send_file(filename, as_attachment=True)


if __name__ == "__main__":
    os.makedirs("static/audio", exist_ok=True)
    app.run(debug=True)