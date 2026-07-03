import os

START_MENU_PATHS = [
    os.path.join(os.environ["PROGRAMDATA"], r"Microsoft\Windows\Start Menu\Programs"),
    os.path.join(os.environ["APPDATA"], r"Microsoft\Windows\Start Menu\Programs"),
]

# Application aliases
ALIASES = {
    "vs code": "visual studio code",
    "vscode": "visual studio code",
    "code": "visual studio code",

    "chrome": "google chrome",

    "edge": "microsoft edge",

    "cmd": "command prompt",

    "terminal": "command prompt",

    "explorer": "file explorer",
}


def find_app(app_name):
    app_name = app_name.lower().strip()

    # Replace alias with actual application name
    app_name = ALIASES.get(app_name, app_name)

    for start_menu in START_MENU_PATHS:

        if not os.path.exists(start_menu):
            continue

        for root, dirs, files in os.walk(start_menu):

            for file in files:

                if file.endswith(".lnk"):

                    # Remove this debug print later if you don't need it
                    # print(file)

                    if app_name in file.lower():
                        return os.path.join(root, file)

    return None