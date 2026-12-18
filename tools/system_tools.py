
import subprocess
import os


def open_application(application):

    allowed_apps = {
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "explorer": "explorer.exe",
        "file explorer": "explorer.exe",
        "cmd": "cmd.exe",
        "command prompt": "cmd.exe",
        "paint": "mspaint.exe",
    }

    application = application.lower().strip()

    if application in ["chrome", "google chrome"]:
        chrome_paths = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"
        ]

        for path in chrome_paths:
            if os.path.exists(path):
                subprocess.Popen([path])
                return "Opening Chrome."

        return "Chrome was not found."

    if application in ["vscode", "vs code", "visual studio code"]:
        try:
            subprocess.Popen(["code"])
            return "Opening Visual Studio Code."
        except FileNotFoundError:
            return "VS Code command was not found. Check PATH."

    if application not in allowed_apps:
        return "This application is not approved."

    try:
        subprocess.Popen([allowed_apps[application]])
        return f"Opening {application}."

    except Exception as error:
        return f"Could not open application: {error}"

