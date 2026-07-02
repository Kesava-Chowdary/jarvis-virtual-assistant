from speech.listen import listen
from speech.speak import speak
from commands import execute

speak("Initializing Jarvis")

while True:
    try:
        print("Listening for wake word...")
        word = listen().lower()

        if word == "jarvis":
            speak("Yes Sir")

            print("Listening for command...")
            command = listen()

            status = execute(command, speak)

            if not status:
                break

    except Exception as e:
        print(e)