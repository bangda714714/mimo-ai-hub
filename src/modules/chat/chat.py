"""High-level chat assistant with conversation management."""

from typing import Iterator

from loguru import logger

from src.core.client import MiMoClient, MiMoCompletionResponse


class Conversation:
    """
    Manages a conversation history with system prompt and message exchange.
    
    Usage:
        >>> conv = Conversation(system_prompt="You are a helpful AI assistant.")
        >>> conv.add_user_message("What is MiMo?")
        >>> response = assistant.chat(conv)
        >>> print(response.text)
    """

    def __init__(self, system_prompt: str | None = None, max_history: int = 50):
        self.messages: list[dict] = []
        self.max_history = max_history
        if system_prompt:
            self.messages.append({"role": "system", "content": system_prompt})

    def add_message(self, role: str, content: str) -> None:
        """Add a message to the conversation history."""
        self.messages.append({"role": role, "content": content})
        # Trim history if needed
        if len(self.messages) > self.max_history:
            # Keep system prompt if present, remove oldest non-system messages
            system_msgs = [m for m in self.messages if m["role"] == "system"]
            other_msgs = [m for m in self.messages if m["role"] != "system"]
            self.messages = system_msgs + other_msgs[-self.max_history:]

    def add_user_message(self, content: str) -> None:
        """Add a user message."""
        self.add_message("user", content)

    def add_assistant_message(self, content: str) -> None:
        """Add an assistant message."""
        self.add_message("assistant", content)

    def clear(self) -> None:
        """Clear conversation history except system prompt."""
        self.messages = [m for m in self.messages if m["role"] == "system"]

    def __len__(self) -> int:
        return len(self.messages)

    def __repr__(self) -> str:
        return f"Conversation(messages={len(self.messages)})"


class ChatAssistant:
    """
    High-level chat assistant powered by MiMo models.
    
    Provides conversation management, streaming, and multi-turn dialogue.
    """

    def __init__(
        self,
        client: MiMoClient,
        model: str = "mimo-v2.5-reasoning",
        system_prompt: str | None = None,
    ):
        self.client = client
        self.model = model
        self.system_prompt = system_prompt or (
            "You are a helpful, thoughtful, and precise AI assistant "
            "powered by Xiaomi MiMo. Respond in the user's language."
        )

    def chat(self, conversation: Conversation, **kwargs) -> MiMoCompletionResponse:
        """Send a conversation to MiMo and get a response."""
        response = self.client.chat.complete(
            messages=conversation.messages,
            model=self.model,
            **kwargs,
        )
        # Automatically store assistant response
        conversation.add_assistant_message(response.text)
        return response

    def chat_stream(self, conversation: Conversation, **kwargs) -> Iterator[str]:
        """Stream a response from MiMo."""
        full_response = ""
        for chunk in self.client.chat.stream(
            messages=conversation.messages,
            model=self.model,
            **kwargs,
        ):
            full_response += chunk
            yield chunk
        # Store complete response after streaming
        conversation.add_assistant_message(full_response)

    def ask(self, question: str, **kwargs) -> str:
        """Single-turn Q&A - quick usage without managing conversation."""
        conversation = Conversation(system_prompt=self.system_prompt)
        conversation.add_user_message(question)
        response = self.chat(conversation, **kwargs)
        return response.text
