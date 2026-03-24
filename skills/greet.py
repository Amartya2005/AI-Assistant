from datetime import datetime


def greet_user(user_name: str = "User") -> str:
    hour = datetime.now().hour

    if hour < 12:
        greeting = "Good morning"
    elif hour < 17:
        greeting = "Good afternoon"
    else:
        greeting = "Good evening"

    return f"{greeting}, {user_name}."