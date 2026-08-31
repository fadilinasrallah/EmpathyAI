# EmpathyAI

I built EmpathyAI as an interactive multimodal AI psychologist and emotional support assistant. The platform combines real-time facial expression analysis, cognitive-behavioral conversational therapy with Google Gemini, neural voice synthesis, and an interactive 2D avatar rendered via WebGL.

I worked on this project in **April 2025**.

## Application interface

![EmpathyAI multimodal interface](assets/app-preview.png)
*Interactive therapy session with real-time facial microexpression analysis, Live2D avatar lip-sync, and cognitive reasoning.*

## What I built

- **Multimodal Emotion Detection:** Real-time webcam frame processing using OpenCV and MTCNN facial landmark detection to classify dominant emotional states (Happy, Sad, Angry, Fearful, Surprised, Neutral).
- **Affective Dissonance Detection:** Therapeutic Gemini persona that cross-examines spoken sentiment against visual facial expressions to gently address emotional mismatches (e.g. verbalizing "I'm fine" while exhibiting facial sadness).
- **Interactive Live2D Avatar:** 60 FPS WebGL avatar engine ("Haru") featuring real-time eye-tracking, breathing animations, and dynamic audio-reactive lip-syncing.
- **Neural Speech Synthesis:** Streaming voice generation powered by Microsoft Edge Neural TTS (`en-US-AriaNeural`) with low-latency audio delivery.
- **Persistent Conversation Memory:** Multi-turn session context tracking with JSON persistence and automated history trimming.
- **Full Duplex WebSocket Engine:** Bidirectional event coordination via Flask-SocketIO managing parallel video frame streaming, LLM inference, and audio playback synchronization.

## System design

I designed the architecture around a parallel multimodal pipeline coordinating computer vision, LLM reasoning, and neural speech synthesis:

![EmpathyAI system architecture](assets/system-architecture.svg)

### 1. Visual emotion tracking pipeline

1. The browser client captures video frames from the user's webcam at regular intervals and transmits them as base64 JPEG buffers over WebSocket.
2. The server decodes the image array via OpenCV and runs MTCNN facial landmark extraction.
3. DeepFace evaluates facial activation units and extracts dominant emotional probabilities (confidence threshold $\ge 50\%$).

### 2. Conversational therapy & cognitive reasoning

1. The user's speech/text input is augmented with the detected emotional context tag.
2. Google Gemini 2.0 Flash evaluates the multi-turn conversation history alongside the affective state.
3. The system prompt directs the model into a warm, grounded cognitive therapy persona focused on emotional regulation and validating user experiences.

### 3. Neural speech synthesis & avatar synchronization

1. The generated therapeutic response is streamed into Microsoft Edge TTS (`en-US-AriaNeural`).
2. Synthesized audio is exported and served to the browser audio player.
3. The Web Audio API `AnalyserNode` extracts real-time frequency data to drive the Live2D avatar's mouth-opening parameters for lip-sync accuracy.

## Running the application

The repository includes the complete, fully functional full-stack application:

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Configure your Gemini API key:
   ```bash
   cp .env.example .env
   # Edit .env and set GEMINI_API_KEY="your_api_key"
   ```
3. Start the server:
   ```bash
   python app.py
   ```
4. Open `http://localhost:5000` in Chrome or Edge, grant camera and microphone access, and begin the session.

## Testing

Run the deterministic test suite:

```bash
python -m unittest discover tests
```

## Technology stack

| Component | Role |
| --- | --- |
| Python 3 + Flask-SocketIO | Full duplex WebSocket server and event coordination |
| Google Gemini 2.0 Flash | Conversational therapy, system persona, and context reasoning |
| OpenCV + MTCNN + DeepFace | Facial detection, landmark extraction, and emotion classification |
| Microsoft Edge TTS | Neural speech synthesis with natural inflection (`en-US-AriaNeural`) |
| Live2D + WebGL | 60 FPS interactive animated avatar with lip-sync morphing |
| HTML5 Web Audio API | Frequency analysis and real-time audio visualizer |

## Repository scope

This repository contains the complete full-stack web application, Live2D avatar assets, prompt configurations, and deterministic test suites.

See [Notice](NOTICE.md) and [Security](SECURITY.md).
