# src/asr/vosk_wrapper.py
"""
Simple Vosk ASR wrapper.
Requires: download a Vosk model (e.g., 'vosk-model-small-en-us-0.15') and put in models/vosk-small
See https://alphacephei.com/vosk/models
"""

import json
from vosk import Model, KaldiRecognizer

SAMPLE_RATE = 16000

class VoskASR:
    def __init__(self, model_path="models/vosk-small"):
        self.model_path = model_path
        self.model = Model(model_path)
        self.rec = KaldiRecognizer(self.model, SAMPLE_RATE)
        self.rec.SetWords(False)  # don't need word-level timing for MVP

    def transcribe(self, pcm_bytes):
        """
        Accept raw PCM bytes (16-bit 16kHz mono).
        Returns a dict {text, confidence}
        """
        # Vosk expects incremental feeding; we'll feed full chunk
        if self.rec.AcceptWaveform(pcm_bytes):
            res = json.loads(self.rec.Result())
            text = res.get("text", "").strip()
            conf = 1.0 if text else 0.0
            return {"text": text, "confidence": conf}
        else:
            # partial result fallback
            res = json.loads(self.rec.PartialResult())
            return {"text": res.get("partial", "").strip(), "confidence": 0.5}

if __name__ == "__main__":
    # quick demo requires recorded pcm file or pipeline
    print("Vosk wrapper - instantiate and call transcribe(pcm_bytes)")