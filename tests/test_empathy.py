import unittest
import os
import json
from src import psychologist_ai, emotion_module

class TestEmpathyAILogic(unittest.TestCase):
    def setUp(self):
        self.test_memory_file = "test_memory.json"

    def tearDown(self):
        if os.path.exists(self.test_memory_file):
            os.remove(self.test_memory_file)

    def test_memory_save_and_load(self):
        memory = [
            {"role": "user", "text": "Hello, I feel overwhelmed today."},
            {"role": "assistant", "text": "I hear you. Let's take it one step at a time."}
        ]
        psychologist_ai.save_memory(memory, filepath=self.test_memory_file)
        loaded = psychologist_ai.load_memory(filepath=self.test_memory_file)
        self.assertEqual(len(loaded), 2)
        self.assertEqual(loaded[0]["role"], "user")

    def test_memory_trimming(self):
        long_memory = [{"role": "user", "text": f"Msg {i}"} for i in range(30)]
        trimmed = psychologist_ai.trim_memory(long_memory, max_turns=10)
        self.assertEqual(len(trimmed), 10)
        self.assertEqual(trimmed[-1]["text"], "Msg 29")

    def test_conversation_prompt_formatting_with_emotion(self):
        memory = [{"role": "user", "text": "I am okay."}, {"role": "assistant", "text": "Glad to hear."}]
        contents = psychologist_ai.format_conversation_prompt(memory, emotion="sad", user_input="Just tired.")
        self.assertEqual(len(contents), 3)
        self.assertIn("[Facial emotion: sad]", contents[-1])

    def test_emotion_module_empty_frame_neutral_fallback(self):
        emotion = emotion_module.analyze_emotion("")
        self.assertEqual(emotion, "neutral")

    def test_emotion_module_corrupted_frame_neutral_fallback(self):
        emotion = emotion_module.analyze_emotion("invalid_base64_payload")
        self.assertEqual(emotion, "neutral")

if __name__ == '__main__':
    unittest.main()
