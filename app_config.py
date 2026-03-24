import os
import yaml
from dotenv import load_dotenv

load_dotenv()

def load_settings(path: str = "settings.yaml") -> dict:
    with open(path, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)

ENV = {
    "APP_NAME": os.getenv("APP_NAME", "Jarvis"),
    "DEFAULT_USER": os.getenv("DEFAULT_USER", "User"),
    "DEBUG": os.getenv("DEBUG", "False").lower() == "true",
    "DEFAULT_TTS_ENGINE": os.getenv("DEFAULT_TTS_ENGINE", "pyttsx3"),
}

SETTINGS = load_settings()