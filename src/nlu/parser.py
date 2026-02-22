# src/nlu/parser.py
"""
Rule-based NLU parser: maps transcripts to intents + slots.
Intents supported (MVP): list, open, create_folder, delete, move, copy, rename, search, undo
"""

import re
from typing import Dict, Any

# Patterns are intentionally simple and prioritized.
_PATTERNS = [
    (re.compile(r'^(open|show) (?P<target>.+)$'), 'open'),
    (re.compile(r'^(list|ls|show files in|show) (?P<target>.+)$'), 'list'),
    (re.compile(r'^(create|make) (folder|directory) (called )?(?P<name>.+)$'), 'create_folder'),
    (re.compile(r'^(delete|remove|trash) (?P<target>.+)$'), 'delete'),
    (re.compile(r'^(move|move file|move folder) (?P<src>.+) (to|into) (?P<dst>.+)$'), 'move'),
    (re.compile(r'^(copy) (?P<src>.+) (to|into) (?P<dst>.+)$'), 'copy'),
    (re.compile(r'^(rename) (?P<src>.+) (to|as) (?P<dst>.+)$'), 'rename'),
    (re.compile(r'^(search|find) (?P<query>.+)$'), 'search'),
    (re.compile(r'^(undo|revert last action)$'), 'undo'),
]

def _normalize_spoken_path(s: str) -> str:
    # Basic normalization: spoken forms -> punctuation
    s = s.strip()
    s = s.replace(" dot ", ".")
    s = s.replace(" underscore ", "_")
    s = s.replace(" slash ", "/")
    s = s.replace(" backslash ", "\\")
    s = s.replace(" space ", " ")
    # remove filler words at ends
    s = re.sub(r'^(the |a )', '', s)
    s = re.sub(r'( please| now)$', '', s)
    return s.strip()

def parse(transcript: str) -> Dict[str, Any]:
    text = transcript.lower().strip()
    for pat, intent in _PATTERNS:
        m = pat.match(text)
        if m:
            slots = {k: _normalize_spoken_path(v) for k, v in (m.groupdict().items()) if v}
            return {"intent": intent, "slots": slots, "source": transcript}
    # fallback heuristics
    # try 'move X to Y' variants with 'to' token
    if ' to ' in text and text.startswith('move '):
        parts = text.split(' to ', 1)
        return {"intent": "move", "slots": {"src": _normalize_spoken_path(parts[0].replace('move ', '')), "dst": _normalize_spoken_path(parts[1])}, "source": transcript}

    return {"intent": "unknown", "slots": {}, "source": transcript}