from .web import handle as web_handle
from .datetime_cmd import handle as datetime_handle
from .media import handle as media_handle
from .weather_cmd import handle as weather_handle
from .news_cmd import handle as news_handle
from .ai_cmd import handle as ai_handle
from .apps import handle as apps_handle

handlers = [
    web_handle,
    datetime_handle,
    media_handle,
    weather_handle,
    news_handle,
    apps_handle
]


def execute(command, speak):

    command = command.lower()

    if "exit" in command or "stop" in command:
        speak("Goodbye")
        return False

    for handler in handlers:

        if handler(command, speak):
            return True

    return ai_handle(command, speak)