<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:2c5364&height=210&section=header&text=Talk2Files&fontSize=62&fontColor=ffffff&fontAlignY=38&desc=Voice-Controlled%20Intelligent%20File%20Manager&descAlignY=60&descSize=20&descColor=7dd3fc" />

<br/>

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Offline](https://img.shields.io/badge/Works-100%25%20Offline-22c55e?style=for-the-badge&logo=shield&logoColor=white)
![AI Powered](https://img.shields.io/badge/AI-Powered-8b5cf6?style=for-the-badge&logo=openai&logoColor=white)
![TTS](https://img.shields.io/badge/Voice-Two--Way%20TTS-f97316?style=for-the-badge&logo=soundcloud&logoColor=white)
![Status](https://img.shields.io/badge/Status-Feasibility%20Prototype-0ea5e9?style=for-the-badge)
![VIT](https://img.shields.io/badge/VIT-Vellore%20Institute%20of%20Technology-003366?style=for-the-badge)

<br/>

> **🎤 You speak. It listens. It acts. It talks back.**
>
> *A fully offline, privacy-first voice assistant for your file system — built at VIT.*

<br/>

> 🔬 **Feasibility Prototype.** This project was partially prototyped to confirm the concept is technically achievable. It is submitted as an idea — the prototype exists solely to validate that offline voice-controlled file management is buildable, not as a finished product.

<br/>

</div>

---

## 📌 Table of Contents

- [🧩 Overview](#-overview)
- [⚠️ Problem Statement](#️-problem-statement)
- [💡 Proposed Solution](#-proposed-solution)
- [🗣️ Two-Way Voice Interaction](#️-two-way-voice-interaction)
- [⚙️ Architecture](#️-architecture)
- [🔄 How It Works](#-how-it-works)
- [✨ Key Features](#-key-features)
- [📁 Project Structure](#-project-structure)
- [🛠️ Tech Stack](#️-tech-stack)
- [👥 Target Users](#-target-users)
- [📦 Deliverables](#-deliverables)
- [📈 Expected Impact](#-expected-impact)
- [🔭 Future Scope](#-future-scope)
- [📝 Conclusion](#-conclusion)

---

## 🧩 Overview

```
Institution  ──▶  Vellore Institute of Technology (VIT)
Track        ──▶  Artificial Intelligence & Machine Learning
Theme        ──▶  Voice-Controlled File Manager
Stage        ──▶  🔬 Feasibility Prototype
```

**Talk2Files** is a secure, privacy-first desktop utility that lets users manage their local file system entirely through **natural voice commands** — with the assistant **talking back** after every action via Text-to-Speech (TTS). Everything runs locally. No cloud. No internet. No data leaves your machine.

---

## ⚠️ Problem Statement

Managing files still depends entirely on **manual interaction** — keyboard, mouse, and GUI navigation. This creates real barriers:

| User Group | Challenge |
|---|---|
| 👁️ Visually Impaired | Cannot navigate complex file GUIs |
| 🧓 Elderly Users | Overwhelmed by traditional file systems |
| 💼 Professionals | Time lost to repetitive manual tasks |
| ♿ Physically Impaired | Accessibility challenges with standard input |
| 🔄 Multitaskers | Need hands-free operation during work |

**Problems Identified:**
- Manual file operations are time-consuming
- Accessibility challenges for physically impaired users
- Risk of human error during repetitive file management tasks

> Cloud assistants like **Google Assistant** and **Amazon Alexa** are not designed for secure, offline, local file system operations — raising serious **privacy concerns**.

---

## 💡 Proposed Solution

A fully **offline**, intelligent voice file manager that:
- Understands **natural language** commands
- Executes file operations **safely and securely**
- **Talks back** to the user with spoken confirmations via TTS
- Logs every action with **full undo support**

```
  🎤 Speak  ──▶  🧠 Understand  ──▶  ⚙️ Execute  ──▶  🔊 Respond
```

### Supported Commands

```bash
"Create a folder named Projects"
"Move resume to Documents"
"Rename budget to budget_2025"
"Delete old_notes"
"Search for invoice"
"Undo last action"
```

---

## 🗣️ Two-Way Voice Interaction

Talk2Files is not a silent tool — it **speaks back** to you after every operation using an offline TTS engine (`tts/tts.py`). It's a real conversation with your file system.

```
┌──────────────────────────────────────────────────────────────┐
│                  LIVE VOICE CONVERSATION                     │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  You : "Move resume to Documents"                            │
│  Bot : "Done. resume.pdf has been moved to Documents."       │
│                                                              │
│  You : "Delete old_notes"                                    │
│  Bot : "old_notes has been safely sent to the Recycle Bin."  │
│                                                              │
│  You : "Undo last action"                                    │
│  Bot : "Got it. I've reversed the last operation."           │
│                                                              │
│  You : "Search for invoice"                                  │
│  Bot : "Found 3 matches. Showing results now."               │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

> Powered by **pyttsx3** — a fully offline Text-to-Speech engine. Zero API calls. Zero latency from the cloud.

---

## ⚙️ Architecture

Three-stage pipeline with a feedback loop back to the user:

```
╔══════════════════════════════════════════════════════════════════╗
║                          INPUT STAGE                            ║
║                                                                  ║
║   🎙️ User Voice  ──▶  Audio Capture  ──▶  Speech-to-Text Engine ║
╚═════════════════════════════════╦════════════════════════════════╝
                                  │
                                  ▼
╔══════════════════════════════════════════════════════════════════╗
║                        PROCESSING STAGE                         ║
║                                                                  ║
║   Intent & Slot Parser  ──▶  Fuzzy File Resolver                ║
║          ──▶  Secure Execution Engine  ──▶  Undo Manager        ║
╚══════════════════════════╦═══════════════════════════════════════╝
                           │
              ┌────────────┴─────────────┐
              ▼                          ▼
╔══════════════════════════╗  ╔════════════════════════════════╗
║      OUTPUT STAGE        ║  ║         LOGGING STAGE          ║
║                          ║  ║                                ║
║  🔊 TTS Voice Feedback   ║  ║  Log Operation + Undo Stack    ║
║  💻 UI Tray Application  ║  ║                                ║
╚══════════════════════════╝  ╚════════════════════════════════╝
              │
              └──── 🔁 Feedback Loop ────▶ Back to User
```

---

## 🔄 How It Works

```
  START
    │
    ▼
🎙️  User speaks into microphone
    │
    ▼
🎵  Audio captured                         [audio/capture.py]
    │
    ▼
🔤  Speech transcribed to text             [asr/vosk_wrapper.py]
    │
    ▼
🧠  Intent & Slot Parser identifies:       [nlu/parser.py]
    ├── Action  → CREATE / DELETE / MOVE / RENAME / SEARCH
    ├── Target  → file or folder name
    └── Dest    → destination path (if applicable)
    │
    ▼
🔎  Fuzzy Resolver locates the file        [resolver/fuzzy_resolver.py]
    │
    ▼
⚙️  Secure Executor runs the operation     [executor/executor.py]
    │
    ├─────────────────────────────┐
    ▼                             ▼
🔊  TTS speaks confirmation       📋 Log + update undo stack
    [tts/tts.py]                  [executor/executor.py]
    │
    ▼
  END
```

---

## ✨ Key Features

| Feature | Module | Description |
|---|---|---|
| 🎤 **Real-time Voice Input** | `audio/capture.py` | Captures mic audio live |
| 🔤 **Offline Speech-to-Text** | `asr/vosk_wrapper.py` | Local Vosk STT — no internet |
| 🧠 **Intent Detection** | `nlu/parser.py` | Parses action, file, destination |
| 🔎 **Fuzzy File Matching** | `resolver/fuzzy_resolver.py` | Finds files despite pronunciation errors |
| ⚙️ **Safe Execution** | `executor/executor.py` | File ops with system-level safeguards |
| ♻️ **Undo Support** | `executor/executor.py` | Full undo stack for last operation |
| 🗑️ **Safe Delete** | `executor/executor.py` | Recycle Bin — not permanent deletion |
| 🔊 **Voice Talkback (TTS)** | `tts/tts.py` | Assistant speaks every result aloud |
| 💻 **System Tray UI** | `ui/tray_app.py` | Lightweight tray-based interface |

---

## 📁 Project Structure

```
Talk2Files/
│
├── src/
│   ├── asr/
│   │   ├── __init__.py
│   │   └── vosk_wrapper.py        # Offline Speech-to-Text (Vosk)
│   │
│   ├── audio/
│   │   ├── __init__.py
│   │   └── capture.py             # Microphone audio capture
│   │
│   ├── executor/
│   │   ├── __init__.py
│   │   └── executor.py            # File ops runner + undo stack
│   │
│   ├── nlu/
│   │   ├── __init__.py
│   │   └── parser.py              # NLP intent & slot parser
│   │
│   ├── resolver/
│   │   ├── __init__.py
│   │   └── fuzzy_resolver.py      # Fuzzy file name matching
│   │
│   ├── tts/
│   │   ├── __init__.py
│   │   └── tts.py                 # Offline Text-to-Speech (pyttsx3)
│   │
│   └── ui/
│       ├── __init__.py
│       ├── tray_app.py            # System tray UI
│       └── main.py                # Application entry point
│
├── models/                        # Local Vosk speech models
├── tests/
│   └── test_basic.py              # Unit tests
│
├── .gitignore
├── README.md
├── requirements.txt
└── setup.py
```

---

## 🛠️ Tech Stack

| Layer | Technology | Module |
|---|---|---|
| Language | Python 3.10+ | — |
| Speech-to-Text | **Vosk** (offline model) | `asr/vosk_wrapper.py` |
| Audio Capture | **PyAudio** | `audio/capture.py` |
| NLP / Intent | Custom rule-based parser | `nlu/parser.py` |
| Fuzzy Matching | **RapidFuzz** | `resolver/fuzzy_resolver.py` |
| File Operations | `os`, `shutil`, `send2trash` | `executor/executor.py` |
| Text-to-Speech | **pyttsx3** (offline) | `tts/tts.py` |
| UI | **pystray** (system tray) | `ui/tray_app.py` |

> ✅ Every single component runs **100% offline** — no API keys, no subscriptions, no internet dependency.

---

## 👥 Target Users

```
 ┌────────────────────────────────────────────────────────────┐
 │                       TARGET USERS                         │
 │                                                            │
 │   👁️  Visually Impaired Individuals                        │
 │   🧓  Elderly Users Unfamiliar with File Systems           │
 │   💼  Office Professionals with High File Volumes          │
 │   ⚡  Developers & Power Users                             │
 │   ♿  Accessibility-Focused Environments                   │
 └────────────────────────────────────────────────────────────┘
```

---

## 📦 Deliverables

| # | Deliverable | Status |
|---|---|---|
| 1 | Fully functional offline voice-controlled file manager | 🔬 Prototyped |
| 2 | Graphical tray interface for testing and feedback | 🔬 Prototyped |
| 3 | Undo-enabled, safe file operation system | 🔬 Prototyped |
| 4 | Detailed user manual & offline setup instructions | 🔬 Prototyped |
| 5 | Demonstration with sample file operations | 🔬 Prototyped |

---

## 📈 Expected Impact

```
  Accessibility  ──────────────────────────── ████████████  HIGH
  Productivity   ──────────────────────────── ███████████   HIGH
  Privacy        ──────────────────────────── ████████████  HIGH
  Ease of Use    ──────────────────────────── ██████████    HIGH
  Resource Usage ──────────────────────────── ████          LOW
```

- 🌍 Makes computing **inclusive** for users with disabilities
- ⚡ Eliminates repetitive manual effort in file-heavy workflows
- 🔐 Sets a benchmark for **privacy-first** AI desktop tools
- 🧑‍💻 Demonstrates a real-world, practical AI application built in Python

---

## 🔭 Future Scope

- 🌐 **Multilingual Voice Support** — Commands in multiple languages
- 🤖 **ML-Based Intent Classification** — Replace rule engine with a trained model
- ☁️ **Cloud Storage Integration** — Google Drive, OneDrive support
- 🎓 **Personalized Command Training** — Learn user-specific vocabulary & accents
- 📱 **Mobile Version** — Extend to Android & iOS platforms

---

## 📝 Conclusion

> **Talk2Files** bridges the gap between artificial intelligence and everyday desktop usage.

By enabling **secure, hands-free, offline** file operations with **real two-way voice interaction**, this project:

- 🔓 Removes accessibility barriers for millions of users
- ⚡ Accelerates productivity through natural language interaction
- 🔐 Proves that powerful AI can exist **without sacrificing privacy**

It is a practical, inclusive, and impactful demonstration of Human-Centered AI — still growing, still evolving, and built for the people who need it most.

---

<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:2c5364,50:203a43,100:0f2027&height=120&section=footer" />

**🔬 Feasibility Prototype &nbsp;|&nbsp; 🎤 Voice In &nbsp;·&nbsp; 🔊 Voice Out &nbsp;|&nbsp; Built at VIT**

</div>
