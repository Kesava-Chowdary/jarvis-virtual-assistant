import os
import subprocess

from utils.app_finder import find_app


def handle(command, speak):

    if not command.startswith("open"):
        return False

    app_name = command.replace("open", "").strip()

    shortcut = find_app(app_name)

    if shortcut:

        try:
            os.startfile(shortcut)
            speak(f"Opening {app_name}")
        except Exception:
            speak("I found the application but couldn't open it.")

        return True

    return False