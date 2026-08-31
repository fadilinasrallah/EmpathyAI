#!/usr/bin/env python3
import os
import uuid
import asyncio
from flask import Flask, render_template, send_from_directory
from flask_socketio import SocketIO, emit
from src.psychologist_ai import get_psychologist_advice
from src.emotion_module import analyze_emotion

app = Flask(__name__, static_folder="../static", template_folder="../templates")
socketio = SocketIO(app, cors_allowed_origins="*")

AUDIO_DIR = os.path.join(app.static_folder, "audio")
os.makedirs(AUDIO_DIR, exist_ok=True)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/static/audio/<path:fname>")
def audio(fname):
    return send_from_directory(AUDIO_DIR, fname)

@socketio.on("user_input")
def on_user(data):
    text = data.get("text", "").strip()
    frame = data.get("frame", "")
    if not text:
        return

    # 1. Analyze Facial Emotion
    emotion = analyze_emotion(frame)

    # 2. Get Therapeutic Guidance
    advice = get_psychologist_advice(emotion, text)

    # 3. Emit Response
    emit("bot_reply", {
        "advice": advice,
        "emotion": emotion
    })

if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    socketio.run(app, host="0.0.0.0", port=port, debug=False)
