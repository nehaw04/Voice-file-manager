# setup.py
from setuptools import setup, find_packages

setup(
    name="voice-file-manager",
    version="0.1",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "sounddevice",
        "vosk",
        "pyttsx3",
        "PySimpleGUI",
        "rapidfuzz",
        "send2trash",
        "webrtcvad",
        "pydub"
    ],
    entry_points={
        "console_scripts": [
            "vfm=main:run_loop"
        ]
    }
)