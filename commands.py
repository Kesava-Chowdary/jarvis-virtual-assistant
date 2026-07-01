import webbrowser
import datetime
from musicLibrary import music
from news import get_news
from weather import get_weather
from ai import ask_ai



def execute(command, speak):

    command = command.lower()

    if "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "open github" in command:
        speak("Opening GitHub")
        webbrowser.open("https://github.com")

    elif "open linkedin" in command:
        speak("Opening LinkedIn")
        webbrowser.open("https://linkedin.com")

    elif "time" in command:
        current = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {current}")

    elif "date" in command:
        today = datetime.datetime.now().strftime("%d %B %Y")
        speak(today)

    elif command.startswith("play"):

        song = command.replace("play", "").strip()

        if song in music:
            speak(f"Playing {song}")
            webbrowser.open(music[song])
        else:
            speak("Song not found.")

    elif "weather" in command:
        city = "Hyderabad"   # Default city.
        temperature,description = get_weather(city)
        if temperature is not None:
            speak(
            f"The temperature in {city} is {temperature} degree Celsius "
            f"with {description}."
        )
        else:
            speak("Sorry, I couldn't fetch the weather.")

    elif "exit" in command or "stop" in command:
        speak("Goodbye")
        return False

    elif "news" in command:
        speak("Here are today's headlines.")
        headlines = get_news()
        for i, headline in enumerate(headlines,1):
            print(i,headline)
            speak(headline)

    else:
        speak("Thinking...")

        answer = ask_ai(command)

        print("\n" + "=" * 60)
        print("Jarvis:\n")
        print(answer)
        print("=" * 60 + "\n")

        speak(answer)
    return True