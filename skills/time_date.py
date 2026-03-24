from datetime import datetime


def get_current_time(format_24hr: bool = False) -> str:
    if format_24hr:
        current_time = datetime.now().strftime("%H:%M")
    else:
        current_time = datetime.now().strftime("%I:%M %p")
    return f"It is {current_time}."


def get_current_date() -> str:
    current_date = datetime.now().strftime("%A, %d %B %Y")
    return f"Today is {current_date}."


def get_time_and_date(format_24hr: bool = False) -> str:
    return f"{get_current_time(format_24hr)} {get_current_date()}"