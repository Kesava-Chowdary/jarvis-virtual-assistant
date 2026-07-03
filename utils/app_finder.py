import os
from rapidfuzz import process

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

IGNORE = [
    "uninstall",
    "manual",
    "documentation",
    "release notes",
    "website",
    "help",
    "resources",
    "what is new",
]

def find_app(app_name):
    app_name = app_name.lower().strip()

    # Replace alias with actual application name
    app_name = ALIASES.get(app_name, app_name)

    all_apps = {}

    # Scan ALL Start Menu locations first
    for start_menu in START_MENU_PATHS:

        if not os.path.exists(start_menu):
            continue

        for root, dirs, files in os.walk(start_menu):

            for file in files:

                if file.endswith(".lnk"):
                    name = file[:-4].lower()

                    if any(word in name for word in IGNORE):
                        continue
                    all_apps[name] = os.path.join(root, file)

    if not all_apps:
        return None

    match = process.extractOne(
        app_name,
        all_apps.keys(),
        score_cutoff=60
    )

    # print(match)   # Debug

    if match:
        return all_apps[match[0]]

    return None