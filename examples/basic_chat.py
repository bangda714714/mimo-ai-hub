"""
Basic Chat Example
==================

Demonstrates the core chat completion functionality
using Xiaomi MiMo V2.5 reasoning model.

Usage:
    export MIMO_API_KEY="your-api-key"
    python examples/basic_chat.py
"""

from src import MiMoClient
from src.modules.chat import ChatAssistant, Conversation


def main():
    # Initialize the MiMo client
    client = MiMoClient()
    assistant = ChatAssistant(
        client=client,
        model="mimo-v2.5-reasoning",
        system_prompt="You are an expert AI assistant powered by Xiaomi MiMo.",
    )

    # ---- Single-turn Q&A ----
    print("=== Single-turn Q&A ===")
    answer = assistant.ask("What is Xiaomi MiMo and what can it do?")
    print(f"Answer: {answer}\n")

    # ---- Multi-turn conversation ----
    print("=== Multi-turn Conversation ===")
    conversation = Conversation(
        system_prompt="You are a helpful coding assistant."
    )

    conversation.add_user_message("Write a Python function to merge two sorted lists.")
    response = assistant.chat(conversation)
    print(f"Q1: {response.text}\n")

    conversation.add_user_message("Can you also write a test for that function?")
    response = assistant.chat(conversation)
    print(f"Q2: {response.text}\n")

    # ---- Streaming response ----
    print("=== Streaming Response ===")
    full_text = ""
    conversation.add_user_message("Explain machine learning in 3 bullet points.")
    for chunk in assistant.chat_stream(conversation):
        print(chunk, end="", flush=True)
        full_text += chunk
    print("\n")

    client.close()


if __name__ == "__main__":
    main()
