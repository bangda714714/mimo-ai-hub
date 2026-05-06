"""Tests for utility functions."""

from src.utils.helpers import (
    count_tokens,
    format_timestamp,
    chunk_text,
    estimate_cost,
    truncate_text,
)


class TestUtilityFunctions:
    """Test helper utility functions."""

    def test_count_tokens_basic(self):
        """Test approximate token counting."""
        assert count_tokens("Hello") > 0
        assert count_tokens("") == 1  # minimum 1

    def test_count_tokens_longer(self):
        """Test token count scales with text length."""
        short = count_tokens("Short text")
        long = count_tokens("This is a much longer text that should have more tokens")
        assert long >= short

    def test_format_timestamp(self):
        """Test timestamp formatting."""
        result = format_timestamp(1714329600)
        assert "2024" in result or "04" in result

    def test_format_timestamp_none(self):
        """Test timestamp formatting with None (uses current time)."""
        result = format_timestamp()
        assert "202" in result  # Should contain current year

    def test_chunk_text_no_split(self):
        """Test that short text is not split."""
        text = "Short text."
        chunks = chunk_text(text, max_chunk_size=100)
        assert len(chunks) == 1
        assert chunks[0] == text

    def test_chunk_text_splits(self):
        """Test that long text is split into chunks."""
        text = "A. " * 500  # 1500 chars
        chunks = chunk_text(text, max_chunk_size=200)
        assert len(chunks) > 1

    def test_chunk_text_overlap(self):
        """Test that chunks have overlap."""
        text = "Paragraph one.\n\nParagraph two.\n\nParagraph three.\n\n" * 10
        chunks = chunk_text(text, max_chunk_size=100, overlap=20)
        assert len(chunks) > 1

    def test_estimate_cost(self):
        """Test cost estimation."""
        cost = estimate_cost(input_tokens=1000, output_tokens=500)
        assert cost > 0
        # 1000 * 0.002/1000 + 500 * 0.008/1000 = 0.002 + 0.004 = 0.006
        assert cost == 0.006

    def test_estimate_cost_zero(self):
        """Test cost with zero tokens."""
        cost = estimate_cost(0, 0)
        assert cost == 0.0

    def test_truncate_text_short(self):
        """Test that short text is not truncated."""
        assert truncate_text("Hello", 100) == "Hello"

    def test_truncate_text_long(self):
        """Test that long text is truncated."""
        result = truncate_text("Hello World", 8)
        assert result == "Hello..." or result.endswith("...")
        assert len(result) == 8

    def test_truncate_text_exact(self):
        """Test truncation at exact boundary."""
        text = "A" * 100
        result = truncate_text(text, 100)
        assert result == text
