# src/main.py
"""
Orchestrates capture -> asr -> nlu -> resolver -> executor -> tts -> ui
This is a simple loop intended for experimentation and local testing.
"""

from src.audio.capture import AudioCapture
from src.asr.vosk_wrapper import VoskASR
from src.nlu.parser import parse
from src.resolver.fuzzy_resolver import resolve
from src.executor.executor import Executor
from src.tts.tts import TTS
from src.ui.tray_app import UI

def run_loop():
    asr = VoskASR()
    execu = Executor()
    tts = TTS()
    ui = UI()

    with AudioCapture() as ac:
        print("Listening (press Ctrl+C to exit)...")
        try:
            for pcm in ac.iter_segments():
                # 1) ASR
                res = asr.transcribe(pcm)
                text = res.get("text", "")
                confidence = res.get("confidence", 0.0)
                if not text:
                    continue
                print("ASR:", text, "conf:", confidence)
                ui.update_transcript(text)

                # 2) NLU parse
                cmd = parse(text)
                intent = cmd["intent"]
                slots = cmd["slots"]
                print("Parsed:", intent, slots)

                # handle intents
                if intent == "unknown":
                    tts.speak("Sorry, I didn't understand. Please repeat.")
                    continue

                # simple flows: move / delete / create / open / list
                if intent == "move":
                    src_q = slots.get("src")
                    dst_q = slots.get("dst")
                    if not src_q or not dst_q:
                        tts.speak("Please say source and destination.")
                        continue
                    # resolve src:
                    src_candidates = resolve(src_q)[:5]
                    dst_candidates = resolve(dst_q)[:5] if dst_q else []
                    ui.update_candidates([p for p,s in src_candidates])
                    # if top candidate very good, pick it
                    if src_candidates and src_candidates[0][1] >= 92 and dst_candidates and dst_candidates[0][1] >= 92:
                        src_path = src_candidates[0][0]
                        dst_path = dst_candidates[0][0]
                        result = execu.move(src_path, dst_path, dry_run=False)
                        ui.update_last(result.get("details") or result.get("error"))
                        tts.speak(result.get("details") or result.get("error"))
                    else:
                        # ask for confirmation via TTS + UI (simple)
                        tts.speak("I found multiple matches. Please confirm.")
                        # wait for user in UI loop
                        while True:
                            ev, _ = ui.read_events(timeout=100)
                            if ev == "confirm":
                                if not src_candidates:
                                    tts.speak("No source candidate found.")
                                    break
                                src_path = src_candidates[0][0]
                                dst_path = dst_candidates[0][0] if dst_candidates else dst_q
                                result = execu.move(src_path, dst_path, dry_run=False)
                                ui.update_last(result.get("details") or result.get("error"))
                                tts.speak(result.get("details") or result.get("error"))
                                break
                            if ev == "cancel":
                                tts.speak("Cancelled.")
                                break

                elif intent == "create_folder":
                    name = slots.get("name")
                    if not name:
                        tts.speak("Please say folder name.")
                        continue
                    # create in home by default
                    home = "~"
                    target = f"{home}/{name}"
                    result = execu.create_folder(target)
                    ui.update_last(result.get("details") or result.get("error"))
                    tts.speak(result.get("details") or result.get("error"))

                elif intent == "delete":
                    targ = slots.get("target")
                    if not targ:
                        tts.speak("Which file should I delete?")
                        continue
                    candidates = resolve(targ)[:5]
                    ui.update_candidates([p for p,s in candidates])
                    tts.speak("Are you sure you want to delete the top match? Confirm or cancel.")
                    while True:
                        ev, _ = ui.read_events(timeout=100)
                        if ev == "confirm":
                            if not candidates:
                                tts.speak("No file to delete.")
                                break
                            result = execu.delete(candidates[0][0], permanent=False)
                            ui.update_last(result.get("details") or result.get("error"))
                            tts.speak(result.get("details") or result.get("error"))
                            break
                        if ev == "cancel":
                            tts.speak("Cancelled.")
                            break

                elif intent == "undo":
                    resu = execu.undo()
                    ui.update_last(resu.get("details") or resu.get("error"))
                    tts.speak(resu.get("details") or resu.get("error"))

                else:
                    tts.speak(f"Intent {intent} is not yet implemented in MVP.")
        except KeyboardInterrupt:
            print("Shutting down.")
        finally:
            ui.close()


if __name__ == "__main__":
    run_loop()