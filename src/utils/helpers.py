"""Utility functions for MiMo AI Hub."""

import math
import textwrap
from datetime import datetime
from pathlib import Path


def count_tokens(text: str, model: str = "mimo-v2.5") -> int:
    """
    Roughly estimate the number of tokens in a text string.
    
    This is an approximation. For accurate token counts, use the API response.
    Chinese characters are roughly 1.5-2 tokens each, English ~0.75 tokens per word.
    """
    # Simple heuristic: ~1.3 tokens per character for mixed text
    return max(1, int(len(text) * 1.3))


def format_timestamp(timestamp: int | None = None) -> str:
    """Format a Unix timestamp to a human-readable string."""
    if timestamp is None:
        timestamp = int(datetime.now().timestamp())
    return datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d %H:%M:%S")


def chunk_text(text: str, max_chunk_size: int = 2000, overlap: int = 100) -> list[str]:
    """
    Split text into overlapping chunks for processing long documents.
    
    Args:
        text: Text to split.
        max_chunk_size: Maximum characters per chunk.
        overlap: Number of characters to overlap between chunks.
        
    Returns:
        List of text chunks.
    """
    if len(text) <= max_chunk_size:
        return [text]

    chunks = []
    start = 0
    while start < len(text):
        end = min(start + max_chunk_size, len(text))
        # Try to break at a sentence boundary
        if end < len(text):
            # Look for sentence end
            for sep in ["\n\n", "\n", ". ", "。", "！", "？"]:
                last_sep = text.rfind(sep, start, end)
                if last_sep > start:
                    end = last_sep + len(sep)
                    break

        chunks.append(text[start:end])
        start = max(start + 1, end - overlap)

    return chunks


def estimate_cost(
    input_tokens: int,
    output_tokens: int,
    input_rate: float = 0.002,
    output_rate: float = 0.008,
) -> float:
    """
    Estimate API call cost based on token usage.
    
    Args:
        input_tokens: Number of input (prompt) tokens.
        output_tokens: Number of output (completion) tokens.
        input_rate: Cost per 1K input tokens (default MiMo rate).
        output_rate: Cost per 1K output tokens (default MiMo rate).
        
    Returns:
        Estimated cost in USD.
    """
    input_cost = (input_tokens / 1000) * input_rate
    output_cost = (output_tokens / 1000) * output_rate
    return round(input_cost + output_cost, 6)


def read_file_as_text(path: str) -> str:
    """Read a file and return its contents as text."""
    return Path(path).read_text(encoding="utf-8")


def truncate_text(text: str, max_length: int = 100) -> str:
    """Truncate text to max_length with ellipsis."""
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."


def wrap_text(text: str, width: int = 80) -> str:
    """Wrap text to a specified width."""
    return textwrap.fill(text, width=width)
