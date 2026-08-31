#!/usr/bin/env python3
import base64
import numpy as np

def analyze_emotion(img_b64: str) -> str:
    """
    Decodes a base64 JPEG and evaluates the dominant facial emotion.
    Falls back gracefully to 'neutral' when CV/DeepFace is uninitialized.
    """
    if not img_b64:
        return "neutral"
    try:
        if "," in img_b64:
            _, encoded = img_b64.split(",", 1)
        else:
            encoded = img_b64

        import cv2
        from deepface import DeepFace

        nparr = np.frombuffer(base64.b64decode(encoded), np.uint8)
        frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        if frame is None:
            return "neutral"

        img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        res = DeepFace.analyze(
            img_rgb,
            actions=["emotion"],
            detector_backend="mtcnn",
            enforce_detection=False
        )
        if res and isinstance(res, list) and "emotion" in res[0]:
            scores = res[0]["emotion"]
            if max(scores.values()) >= 50:
                return res[0].get("dominant_emotion", "neutral")
    except Exception:
        pass
    return "neutral"
