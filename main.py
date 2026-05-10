from rich.console import Console
from rich.panel import Panel

from voice.stt import listen
from voice.tts import speak
from core.brain import ask_jarvis
from core.commands import execute_command

console = Console()


console.print(
    Panel.fit(
        "[bold cyan]JARVIS BETA ONLINE[/bold cyan]",
        border_style="cyan"
    )
)

speak("Sistema inicializado")


while True:
    user_input = listen()

    if not user_input:
        continue

    if user_input.lower() in ["encerrar", "desligar", "sair"]:
        speak("Encerrando sistema")
        break

    command_response = execute_command(user_input)

    if command_response:
        speak(command_response)
        continue

    response = ask_jarvis(user_input)

    console.print(f"[bold magenta]JARVIS:[/bold magenta] {response}")

    speak(response)