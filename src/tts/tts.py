# src/tts/tts.py
"""
Simple TTS wrapper using pyttsx3 (offline).
"""

import pyttsx3
import threading

class TTS:
    def __init__(self):
        self.engine = pyttsx3.init()
        # optional: tune voice, rate, volume
        self.engine.setProperty('rate', 160)

        # run the engine in a background thread to avoid blocking main loop
        self._lock = threading.Lock()

    def speak(self, text: str):
        def _s():
            with self._lock:
                self.engine.say(text)
                self.engine.runAndWait()
        t = threading.Thread(target=_s, daemon=True)
        t.start()