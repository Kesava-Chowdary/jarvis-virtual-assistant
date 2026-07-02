from news import get_news


def handle(command, speak):
    if "news" in command:

        speak("Here are today's headlines.")

        headlines = get_news()

        for i, headline in enumerate(headlines, 1):
            print(i, headline)
            speak(headline)

        return True

    return False