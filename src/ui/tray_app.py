# src/ui/tray_app.py
"""
Minimal PySimpleGUI-based UI: shows live transcript, candidate files, and last action.
Provides buttons for confirm/cancel/undo for disambiguation and destructive ops.
"""

import PySimpleGUI as sg
import threading
import queue

def create_window():
    layout = [
        [sg.Text("Voice File Manager", font=("Helvetica", 14))],
        [sg.Text("Transcript:"), sg.Text("", key="-TRANSCRIPT-", size=(60,1))],
        [sg.Text("Candidates:")],
        [sg.Listbox(values=[], size=(80,6), key="-CANDIDATES-")],
        [sg.Button("Confirm", key="-CONFIRM-"), sg.Button("Cancel", key="-CANCEL-"), sg.Button("Undo", key="-UNDO-"), sg.Button("Exit")],
        [sg.Text("Last action:"), sg.Text("", key="-LAST-", size=(60,1))]
    ]
    return sg.Window("Voice File Manager", layout, finalize=True)

class UI:
    def __init__(self):
        self.window = create_window()
        self.events = queue.Queue()

    def update_transcript(self, text):
        self.window["-TRANSCRIPT-"].update(text)

    def update_candidates(self, candidates):
        self.window["-CANDIDATES-"].update(candidates)

    def update_last(self, text):
        self.window["-LAST-"].update(text)

    def read_events(self, timeout=100):
        event, values = self.window.read(timeout=timeout)
        if event in (None, "Exit"):
            return ("exit", None)
        if event == "-CONFIRM-":
            return ("confirm", None)
        if event == "-CANCEL-":
            return ("cancel", None)
        if event == "-UNDO-":
            return ("undo", None)
        return (None, None)

    def close(self):
        self.window.close()