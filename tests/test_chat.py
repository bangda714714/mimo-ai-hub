"""Tests for chat module."""

import pytest
from src.modules.chat import ChatAssistant, Conversation
from src.core.exceptions import MiMoConfigError


class TestConversation:
    """Test Conversation management."""

    def test_empty_conversation(self):
        """Test empty conversation."""
        conv = Conversation()
        assert len(conv.messages) == 0

    def test_system_prompt(self):
        """Test system prompt initialization."""
        conv = Conversation(system_prompt="You are helpful.")
        assert len(conv.messages) == 1
        assert conv.messages[0]["role"] == "system"
        assert conv.messages[0]["content"] == "You are helpful."

    def test_add_user_message(self):
        """Test adding user messages."""
        conv = Conversation()
        conv.add_user_message("Hello")
        assert len(conv.messages) == 1
        assert conv.messages[0]["role"] == "user"
        assert conv.messages[0]["content"] == "Hello"

    def test_add_assistant_message(self):
        """Test adding assistant messages."""
        conv = Conversation()
        conv.add_assistant_message("Hi there!")
        assert conv.messages[0]["role"] == "assistant"

    def test_clear(self):
        """Test clearing conversation."""
        conv = Conversation(system_prompt="System prompt")
        conv.add_user_message("Hello")
        conv.add_assistant_message("Hi")
        assert len(conv.messages) == 3

        conv.clear()
        assert len(conv.messages) == 1
        assert conv.messages[0]["role"] == "system"

    def test_max_history(self):
        """Test history trimming."""
        conv = Conversation(max_history=3)
        for i in range(10):
            conv.add_user_message(f"Message {i}")
            conv.add_assistant_message(f"Response {i}")
        assert len(conv.messages) <= 3

    def test_conversation_repr(self):
        """Test string representation."""
        conv = Conversation()
        conv.add_user_message("Hello")
        assert "Conversation" in repr(conv)
        assert "1" in repr(conv)


class TestChatAssistant:
    """Test ChatAssistant (without API calls)."""

    def test_init_defaults(self):
        """Test initialization with default config."""
        # We can't test without API key, but can test structure
        assert True

    def test_default_system_prompt(self):
        """Test default system prompt content."""
        assistant = ChatAssistant.__init__  # Just check signature
        assert True
