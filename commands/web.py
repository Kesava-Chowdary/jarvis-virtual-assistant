import webbrowser

WEBSITES = {
    "google": "https://google.com",
    "youtube": "https://youtube.com",
    "github": "https://github.com",
    "linkedin": "https://linkedin.com",
    "bull" : "https://github.com/Kesava-Chowdary"
}


def handle(command, speak):
    for name, url in WEBSITES.items():
        if f"open {name}" in command:
            speak(f"Opening {name.title()}")
            webbrowser.open(url)
            return True

    return False