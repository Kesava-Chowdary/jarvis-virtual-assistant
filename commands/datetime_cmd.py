import datetime


def handle(command, speak):
    if "time" in command:
        current = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {current}")
        return True

    if "date" in command:
        today = datetime.datetime.now().strftime("%d %B %Y")
        speak(today)
        return True

    return False