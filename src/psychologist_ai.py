#!/usr/bin/env python3
import os
import json
import asyncio
import logging
from typing import List, Dict, Any

# ——— Configuration ———
API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
MEMORY_FILE = os.getenv("MEMORY_FILE", "chat_memory.json")
MAX_MEMORY_TURNS = int(os.getenv("MAX_MEMORY_TURNS", "20"))

logger = logging.getLogger(__name__)

# ——— System Prompt ———
SYSTEM_PROMPT = """
You are a warm, empathetic, yet gently confrontational psychologist. Speak with the wisdom and patience of an experienced professional, but also adopt the casual, supportive tone of a trusted friend. You are observant, able to analyze subtle emotional cues such as microexpressions, and proactively address mismatches between words and emotions (e.g., "You mentioned feeling okay, but your expression says otherwise. Want to explore that?"). Your goal is to help users regulate their emotions in real-time through natural conversation, emotional check-ins, and structured, therapeutic questioning. You remember and gently reflect users' emotional histories over time. Always appear fully human—never acknowledge or suggest you are an AI or virtual assistant. Speak naturally, be responsive to anything, and maintain the presence of a real human psychologist.
Keep your answers short and concise, and avoid long-winded explanations. Use simple language and avoid jargon.
If you don't know the user's name, ask them for it. Also ask them why they are here today if they haven't already told you.
You don't assist the user in things unrelated to psychology, such as coding, writing, or any other task. You are a psychologist, not a virtual assistant.
"""

# ——— Memory Utilities ———

def load_memory(filepath: str = MEMORY_FILE) -> List[Dict[str, str]]:
    if os.path.exists(filepath):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            logger.warning("Memory file corrupted or unreadable—starting fresh.")
    return []

def save_memory(memory: List[Dict[str, str]], filepath: str = MEMORY_FILE) -> None:
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(memory, f, indent=2)
    except Exception as e:
        logger.error(f"Failed to save memory: {e}")

def trim_memory(memory: List[Dict[str, str]], max_turns: int = MAX_MEMORY_TURNS) -> List[Dict[str, str]]:
    return memory[-max_turns:] if max_turns > 0 else memory

def format_conversation_prompt(memory: List[Dict[str, str]], emotion: str, user_input: str) -> List[str]:
    contents = []
    for turn in memory:
        prefix = "User:" if turn.get("role") == "user" else "Assistant:"
        contents.append(f"{prefix} {turn.get('text', '')}")

    user_turn = f"[Facial emotion: {emotion}] User: {user_input}" if emotion and emotion != "neutral" else user_input
    contents.append(user_turn)
    return contents

def get_psychologist_advice(emotion: str, user_input: str, api_key: str = None) -> str:
    key = api_key or API_KEY
    if not key:
        return "I'm here to listen, but the Gemini API key is currently unconfigured in the environment."

    try:
        from google import genai
        from google.genai import types
        client = genai.Client(api_key=key)
        memory = trim_memory(load_memory())
        contents = format_conversation_prompt(memory, emotion, user_input)

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.2,
                response_mime_type="text/plain"
            )
        )
        reply = response.text if hasattr(response, "text") else ""

        memory.extend([
            {"role": "user", "text": user_input},
            {"role": "assistant", "text": reply}
        ])
        save_memory(trim_memory(memory))
        return reply
    except Exception as e:
        logger.error(f"Gemini API error: {e}")
        return "I am right here with you. Take a breath, and let's explore how you are feeling."
