import webbrowser
import os
from datetime import datetime


def execute_command(command):
    command = command.lower()

    if "youtube" in command:
        webbrowser.open("https://youtube.com")
        return "Abrindo YouTube"

    if "spotify" in command:
        webbrowser.open("https://spotify.com")
        return "Abrindo Spotify"

    if "hora" in command:
        now = datetime.now().strftime("%H:%M")
        return f"Agora são {now}"

    if "vscode" in command:
        os.system("code")
        return "Abrindo Visual Studio Code"

    return None