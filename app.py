#!/usr/bin/env python3
import os
from src.controller import app, socketio

if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    print(f"EmpathyAI Therapist Server running at http://localhost:{port}")
    socketio.run(app, host="0.0.0.0", port=port, debug=False)
