import subprocess

APPS = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "paint": "mspaint.exe",
    "command prompt": "cmd.exe",
    "explorer": "explorer.exe",
}


def handle(command, speak):
    if not command.startswith("open"):
        return False

    app_name = command.replace("open", "").strip()  # Strips out the word "open" from the command and trims whitespace, leaving just the app name.

    if app_name in APPS:
        try:
            subprocess.Popen(APPS[app_name])
            speak(f"Opening {app_name}")
        except Exception:
            speak(f"Sorry, I couldn't open {app_name}.")
        return True

    return False

#  Checks if the extracted name matches one of the known apps.
# If yes:

# subprocess.Popen(...) launches the app asynchronously (doesn't wait for it to close, just starts it and moves on).
# On success, calls speak() to confirm.
# If launching fails (e.g., the exe isn't found), it catches the exception and speaks an error message instead of crashing.
# Returns True either way, since the command was recognized and handled (even if execution failed).


# If the app name isn't recognized, returns False — letting the caller know this handler couldn't process the command.