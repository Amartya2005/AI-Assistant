from app_config import ENV, SETTINGS
from voice.tts_engine import TTSEngine
from skills.greet import greet_user
from skills.time_date import get_current_time, get_current_date
from skills.joke import get_random_joke


def main():
    print("MAIN FILE STARTED")

    tts = TTSEngine(
        rate=SETTINGS["voice"]["rate"],
        volume=SETTINGS["voice"]["volume"]
    )

    if SETTINGS["assistant"]["greet_user"]:
        greeting = greet_user(ENV["DEFAULT_USER"])
        print("Generated Greeting:", greeting)
        tts.speak(greeting)

    while True:
        print("\n===== AI ASSISTANT MENU =====")
        print("1. Greet Me")
        print("2. Tell Time")
        print("3. Tell Date")
        print("4. Tell a Joke")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            response = greet_user(ENV["DEFAULT_USER"])
            print("Response:", response)
            tts.speak(response)

        elif choice == "2":
            response = get_current_time(SETTINGS["time"]["format_24hr"])
            print("Response:", response)
            tts.speak(response)

        elif choice == "3":
            response = get_current_date()
            print("Response:", response)
            tts.speak(response)

        elif choice == "4":
            response = get_random_joke()
            print("Response:", response)
            tts.speak(response)

        elif choice == "5":
            response = "Goodbye."
            print("Response:", response)
            tts.speak(response)
            break

        else:
            response = "Invalid choice. Please try again."
            print("Response:", response)
            tts.speak(response)

    print("MAIN FILE FINISHED")


if __name__ == "__main__":
    main()