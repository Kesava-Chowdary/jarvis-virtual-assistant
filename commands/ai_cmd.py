from ai.gemini import ask_ai


def handle(command, speak):

    speak("Thinking...")

    answer = ask_ai(command)

    print("\n" + "=" * 60)
    print("Jarvis:\n")
    print(answer)
    print("=" * 60 + "\n")

    speak(answer)

    return True