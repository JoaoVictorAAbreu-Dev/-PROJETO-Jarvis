import speech_recognition as sr
from rich.console import Console

console = Console()

recognizer = sr.Recognizer()


def listen():
    with sr.Microphone() as source:
        console.print("[cyan]🎤 Ouvindo...[/cyan]")

        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio, language="pt-BR")

        console.print(f"[green]Você:[/green] {text}")

        return text

    except Exception:
        return None