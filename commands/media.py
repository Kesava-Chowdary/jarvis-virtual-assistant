import webbrowser
from musicLibrary import music


def handle(command, speak):
    if command.startswith("play"):

        song = command.replace("play", "").strip()

        if song in music:
            speak(f"Playing {song}")
            webbrowser.open(music[song])
        else:
            speak("Song not found.")

        return True

    return False