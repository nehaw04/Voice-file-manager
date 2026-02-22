# src/audio/capture.py
"""
Audio capture + VAD (webrtcvad). Produces 16kHz 16-bit PCM frames.
Usage:
    from audio.capture import AudioCapture
    with AudioCapture() as ac:
        for pcm in ac.iter_segments():
            # pcm is bytes of raw 16-bit PCM 16000Hz mono
"""

import queue
import threading
import time
import sounddevice as sd
import webrtcvad
from collections import deque
import struct
import sys

SAMPLE_RATE = 16000
FRAME_DURATION_MS = 30  # 10/20/30 ms frames allowed by webrtcvad
FRAME_SIZE = int(SAMPLE_RATE * FRAME_DURATION_MS / 1000)  # samples/frame

class AudioCapture:
    def __init__(self, aggressiveness=2, padding_ms=300, max_segment_s=8):
        self.vad = webrtcvad.Vad(aggressiveness)
        self.q = queue.Queue()
        self.stream = None
        self.running = False
        self.padding_ms = padding_ms
        self.max_segment_s = max_segment_s

    def __enter__(self):
        self.start_stream()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.stop_stream()

    def start_stream(self):
        self.running = True
        self.stream = sd.RawInputStream(samplerate=SAMPLE_RATE, blocksize=FRAME_SIZE, dtype='int16', channels=1, callback=self._callback)
        self.stream.start()

    def stop_stream(self):
        self.running = False
        if self.stream:
            self.stream.stop()
            self.stream.close()
            self.stream = None

    def _callback(self, indata, frames, time_info, status):
        # indata is a numpy array of shape (frames, channels) dtype int16
        self.q.put(bytes(indata))

    def _frame_generator(self):
        # yields frames of FRAME_DURATION_MS bytes
        while self.running:
            try:
                data = self.q.get(timeout=1)
            except queue.Empty:
                continue
            # data length may be multiple frames, emit per FRAME_SIZE
            buf = data
            while len(buf) >= FRAME_SIZE * 2:  # 2 bytes per sample
                frame = buf[:FRAME_SIZE*2]
                buf = buf[FRAME_SIZE*2:]
                yield frame

    def iter_segments(self):
        """
        Yield PCM segments (bytes) for each speech segment detected by VAD.
        Conservative logic: waits until speech, then collects until long silence.
        """
        ring = deque(maxlen=int(self.padding_ms / FRAME_DURATION_MS))
        triggered = False
        voiced_frames = []
        start_time = None

        for frame in self._frame_generator():
            is_speech = self.vad.is_speech(frame, SAMPLE_RATE)
            if not triggered:
                ring.append((frame, is_speech))
                n_voiced = sum(1 for f, speech in ring if speech)
                if n_voiced > 0.6 * ring.maxlen:  # trigger threshold
                    triggered = True
                    start_time = time.time()
                    for f, s in ring:
                        voiced_frames.append(f)
                    ring.clear()
            else:
                voiced_frames.append(frame)
                ring.append((frame, is_speech))
                n_unvoiced = sum(1 for f, speech in ring if not speech)
                if n_unvoiced > 0.9 * ring.maxlen or (time.time() - start_time) > self.max_segment_s:
                    # end segment
                    yield b''.join(voiced_frames)
                    voiced_frames = []
                    ring.clear()
                    triggered = False

    def record_push_to_talk(self, duration_s=5):
        """
        Simple push-to-talk helper (blocking). Records `duration_s` seconds and returns PCM bytes.
        """
        frames = []
        def cb(indata, frames_count, time_info, status):
            frames.append(bytes(indata))

        with sd.RawInputStream(samplerate=SAMPLE_RATE, blocksize=FRAME_SIZE, dtype='int16', channels=1, callback=cb):
            sd.sleep(int(duration_s * 1000))
        return b"".join(frames)

if __name__ == "__main__":
    # Quick demo
    print("Starting audio capture demo. Speak; press Ctrl+C to exit.")
    with AudioCapture() as ac:
        try:
            for seg in ac.iter_segments():
                print("Captured segment:", len(seg), "bytes")
        except KeyboardInterrupt:
            print("Exiting.")
            sys.exit(0)