"""
MiMo CLI Demo
=============

Interactive command-line interface for interacting with
Xiaomi MiMo models.

Usage:
    export MIMO_API_KEY="your-api-key"
    python examples/cli_demo.py
"""

import sys
from src import MiMoClient
from src.modules.chat import ChatAssistant, Conversation
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel


console = Console()


def main():
    console.print(Panel.fit(
        "[bold blue]MiMo AI Hub - Interactive CLI[/bold blue]\n"
        "Powered by Xiaomi MiMo V2.5 Reasoning Model\n"
        "Type 'exit' to quit, 'clear' to reset conversation",
        border_style="blue",
    ))

    try:
        client = MiMoClient()
    except ValueError as e:
        console.print(f"[red]Error: {e}[/red]")
        console.print("[yellow]Set your API key: export MIMO_API_KEY=sk-...[/yellow]")
        sys.exit(1)

    assistant = ChatAssistant(
        client=client,
        model="mimo-v2.5-reasoning",
        system_prompt=(
            "You are a helpful, knowledgeable AI assistant "
            "powered by Xiaomi MiMo. Be concise and accurate."
        ),
    )
    conversation = Conversation()

    try:
        while True:
            try:
                user_input = console.input("\n[bold green]You:[/bold green] ")
            except (EOFError, KeyboardInterrupt):
                print("\n")
                break

            if user_input.lower() in ("exit", "quit"):
                break
            if user_input.lower() == "clear":
                conversation.clear()
                console.print("[yellow]Conversation cleared.[/yellow]")
                continue
            if not user_input.strip():
                continue

            conversation.add_user_message(user_input)

            console.print("[bold cyan]MiMo:[/bold cyan] ")
            full_response = ""
            for chunk in assistant.chat_stream(conversation):
                console.print(chunk, end="", style="cyan")
                full_response += chunk
            print()

    finally:
        client.close()


if __name__ == "__main__":
    main()
