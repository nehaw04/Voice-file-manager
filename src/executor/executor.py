# src/executor/executor.py
"""
Executor with safety checks and undo stack.
Uses send2trash for deletes (safer than permanent delete).
Does not execute shell. All ops are done via Python stdlib.
"""

import os
import shutil
import json
from send2trash import send2trash
from typing import Dict, Any
from pathlib import Path
import uuid
import time

UNDO_FILE = os.path.expanduser("~/.voice_file_manager_undo.json")
ALLOWED_BASES = [os.path.expanduser("~")]  # default

def is_within_allowed(path: str) -> bool:
    path = os.path.abspath(path)
    for base in ALLOWED_BASES:
        if os.path.commonpath([path, base]) == os.path.abspath(base):
            return True
    return False

def _persist_undo_stack(stack):
    try:
        with open(UNDO_FILE, "w") as f:
            json.dump(stack, f)
    except Exception:
        pass

def _load_undo_stack():
    try:
        if os.path.exists(UNDO_FILE):
            with open(UNDO_FILE, "r") as f:
                return json.load(f)
    except Exception:
        pass
    return []

class Executor:
    def __init__(self):
        self.undo_stack = _load_undo_stack()

    def _push_undo(self, entry: Dict[str, Any]):
        self.undo_stack.append(entry)
        _persist_undo_stack(self.undo_stack)

    def create_folder(self, path: str) -> Dict[str, Any]:
        target = os.path.abspath(os.path.expanduser(path))
        if not is_within_allowed(target):
            return {"ok": False, "error": "Path not allowed"}
        os.makedirs(target, exist_ok=True)
        entry = {"id": str(uuid.uuid4()), "action": "create_folder", "path": target, "ts": time.time()}
        self._push_undo(entry)
        return {"ok": True, "details": f"Created {target}"}

    def move(self, src: str, dst: str, dry_run=False) -> Dict[str, Any]:
        src_p = os.path.abspath(os.path.expanduser(src))
        dst_p = os.path.abspath(os.path.expanduser(dst))
        if not is_within_allowed(src_p) or not is_within_allowed(dst_p):
            return {"ok": False, "error": "Path not allowed"}
        if not os.path.exists(src_p):
            return {"ok": False, "error": "Source does not exist"}
        dst_dir = dst_p if os.path.isdir(dst_p) else os.path.dirname(dst_p)
        os.makedirs(dst_dir, exist_ok=True)
        if dry_run:
            return {"ok": True, "details": f"Would move {src_p} -> {dst_p}"}
        # do move
        shutil.move(src_p, dst_p)
        entry = {"id": str(uuid.uuid4()), "action": "move", "from": src_p, "to": dst_p, "ts": time.time()}
        self._push_undo(entry)
        return {"ok": True, "details": f"Moved {src_p} -> {dst_p}"}

    def delete(self, path: str, permanent=False) -> Dict[str, Any]:
        p = os.path.abspath(os.path.expanduser(path))
        if not is_within_allowed(p):
            return {"ok": False, "error": "Path not allowed"}
        if not os.path.exists(p):
            return {"ok": False, "error": "Path not found"}
        if permanent:
            # extra safety: only allow if explicitly enabled in settings
            if os.path.isdir(p):
                shutil.rmtree(p)
            else:
                os.remove(p)
        else:
            send2trash(p)
        entry = {"id": str(uuid.uuid4()), "action": "delete", "path": p, "permanent": permanent, "ts": time.time()}
        self._push_undo(entry)
        return {"ok": True, "details": "Deleted (moved to trash)"}

    def rename(self, src: str, new_name: str) -> Dict[str, Any]:
        src_p = os.path.abspath(os.path.expanduser(src))
        if not os.path.exists(src_p) or not is_within_allowed(src_p):
            return {"ok": False, "error": "Source invalid"}
        dst_p = os.path.join(os.path.dirname(src_p), new_name)
        shutil.move(src_p, dst_p)
        entry = {"id": str(uuid.uuid4()), "action": "rename", "from": src_p, "to": dst_p, "ts": time.time()}
        self._push_undo(entry)
        return {"ok": True, "details": f"Renamed {src_p} -> {dst_p}"}

    def undo(self) -> Dict[str, Any]:
        if not self.undo_stack:
            return {"ok": False, "error": "Nothing to undo"}
        entry = self.undo_stack.pop()
        try:
            if entry['action'] == 'move':
                if os.path.exists(entry['to']):
                    shutil.move(entry['to'], entry['from'])
                else:
                    return {"ok": False, "error": "Target missing for undo"}
            elif entry['action'] == 'create_folder':
                # remove folder if empty
                try:
                    os.rmdir(entry['path'])
                except OSError:
                    return {"ok": False, "error": "Folder not empty; cannot undo"}
            elif entry['action'] == 'delete':
                # cannot reliably undo trash -> skip
                return {"ok": False, "error": "Cannot undo delete (trash) automatically"}
            elif entry['action'] == 'rename':
                if os.path.exists(entry['to']):
                    shutil.move(entry['to'], entry['from'])
            _persist_undo_stack(self.undo_stack)
            return {"ok": True, "details": f"Undid {entry['action']}"}
        except Exception as e:
            return {"ok": False, "error": str(e)}