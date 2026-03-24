import pyttsx3


class TTSEngine:
    def __init__(self, rate: int = 180, volume: float = 1.0):
        self.rate = rate
        self.volume = volume

    def speak(self, text: str) -> None:
        if not text or not text.strip():
            return

        print(f"Assistant: {text}")

        engine = pyttsx3.init()
        engine.setProperty("rate", self.rate)
        engine.setProperty("volume", self.volume)
        engine.say(text)
        engine.runAndWait()
        engine.stop()