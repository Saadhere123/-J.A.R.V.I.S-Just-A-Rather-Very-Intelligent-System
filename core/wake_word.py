"""
Wake Word Detection - "Hey Jarvis" activation
Uses speech_recognition for microphone input
"""

import threading
import time
import queue
from typing import Callable, Optional


class WakeWordDetector:
    def __init__(self, 
                 wake_word: str = "hello jarvis",
                 on_wake: None = None,
                 on_command: None = None):
        self.wake_word = wake_word.lower()
        self.on_wake = on_wake
        self.on_command = on_command
        self.is_listening = False
        self.is_active = False
        self._thread = None
        self._sr_available = self._check_sr()

    def _check_sr(self):
        try:
            import speech_recognition as sr
            return True
        except ImportError:
            return False

    def start(self):
        if not self._sr_available:
            return False, "speech_recognition not installed."
        if self.is_listening:
            return False, "Already listening, Sir."
        self.is_listening = True
        self._thread = threading.Thread(target=self._listen_loop, daemon=True)
        self._thread.start()
        return True, f'Wake word detection active. Say "{self.wake_word.title()}" to activate.'

    def stop(self):
        self.is_listening = False
        self.is_active = False

    def _listen_loop(self):
        import speech_recognition as sr
        recognizer = sr.Recognizer()
        recognizer.energy_threshold = 4000
        recognizer.dynamic_energy_threshold = False
        recognizer.pause_threshold = 0.8
        while self.is_listening:
            try:
                with sr.Microphone() as source:
                    try:
                        audio = recognizer.listen(source, timeout=4, phrase_time_limit=6)
                        threading.Thread(
                            target=self._process_audio,
                            args=(recognizer, audio),
                            daemon=True
                        ).start()
                    except sr.WaitTimeoutError:
                        pass
            except OSError:
                time.sleep(1)
            except Exception:
                time.sleep(0.5)

    def _process_audio(self, recognizer, audio):
        import speech_recognition as sr
        try:
            text = recognizer.recognize_google(audio).lower()
            print(f"[Voice] Heard: {text}")
            if self.wake_word in text:
                command = text.replace(self.wake_word, "").strip()
                if self.on_wake:
                    self.on_wake()
                if command and self.on_command:
                    time.sleep(0.3)
                    self.on_command(command)
                else:
                    self.is_active = True
                    threading.Timer(10.0, self._auto_deactivate).start()
            elif self.is_active:
                self.is_active = False
                if self.on_command:
                    self.on_command(text)
        except sr.UnknownValueError:
            pass
        except Exception:
            pass

    def _auto_deactivate(self):
        if self.is_active:
            self.is_active = False

    def listen_once(self):
        if not self._sr_available:
            return None
        import speech_recognition as sr
        recognizer = sr.Recognizer()
        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = recognizer.listen(source, timeout=10, phrase_time_limit=10)
                return recognizer.recognize_google(audio)
        except Exception:
            return None


class VoiceOutput:
    def __init__(self):
        self._available = self._check_tts()

    def _check_tts(self):
        try:
            import pyttsx3
            return True
        except ImportError:
            return False

    def speak(self, text: str, rate: int = 175, volume: float = 0.9):
        if not self._available:
            return False
        def _speak():
            try:
                import pyttsx3
                engine = pyttsx3.init()
                engine.setProperty('rate', rate)
                engine.setProperty('volume', volume)
                voices = engine.getProperty('voices')
                for voice in voices:
                    if 'english' in voice.name.lower():
                        engine.setProperty('voice', voice.id)
                        break
                engine.say(text)
                engine.runAndWait()
                engine.stop()
            except Exception:
                pass
        threading.Thread(target=_speak, daemon=True).start()
        return True

    def speak_async(self, text: str):
        return self.speak(text)