import speech_recognition as sr
import pyttsx3

from commands import execute

recognizer = sr.Recognizer()

engine = pyttsx3.init()


def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()


speak("Initializing Jarvis")


while True:

    try:

        with sr.Microphone() as source:

            recognizer.adjust_for_ambient_noise(source)

            print("Listening for wake word...")

            audio = recognizer.listen(source)

        word = recognizer.recognize_google(audio).lower()

        print(word)

        if word == "jarvis":

            speak("Yes Sir")

            with sr.Microphone() as source:

                recognizer.adjust_for_ambient_noise(source)

                print("Listening command...")

                audio = recognizer.listen(source)

            command = recognizer.recognize_google(audio)

            print(command)

            status = execute(command, speak)

            if not status:
                break

    except Exception as e:
        print(e)