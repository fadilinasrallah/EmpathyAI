# Security Policy

## Scope & API Key Protection

- **No Hardcoded Credentials:** Gemini API credentials must be passed via environment variable `GEMINI_API_KEY`.
- **Local Vision Processing:** Facial landmark and emotion classification execute locally in-memory without uploading raw video streams to third-party servers.
- **Session Privacy:** Conversation memory is persisted in isolated local storage (`chat_memory.json`).
