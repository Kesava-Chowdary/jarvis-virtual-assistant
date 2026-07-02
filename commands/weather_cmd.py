from weather import get_weather


def handle(command, speak):
    if "weather" in command:

        city = "Hyderabad"   # Default city

        temperature, description = get_weather(city)

        if temperature is not None:
            speak(
                f"The temperature in {city} is {temperature} degree Celsius "
                f"with {description}."
            )
        else:
            speak("Sorry, I couldn't fetch the weather.")

        return True

    return False