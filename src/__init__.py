"""
MiMo AI Hub
~~~~~~~~~~~

A comprehensive AI integration hub for Xiaomi MiMo API.

Xiaomi MiMo (小米 MiMo) is Xiaomi's proprietary large language model,
featuring V2.5 series with reasoning, multimodal, and voice capabilities.

This hub provides a clean, type-safe, async-first Python client for
interacting with the MiMo API platform.

Basic usage:

    >>> from src import MiMoClient
    >>> client = MiMoClient(api_key="your-api-key")
    >>> response = client.chat.complete(
    ...     messages=[{"role": "user", "content": "Hello!"}]
    ... )
"""

__version__ = "1.0.0"
__author__ = "MiMo AI Hub Contributors"

from src.core.client import MiMoClient, AsyncMiMoClient
from src.core.config import MiMoConfig
from src.core.exceptions import (
    MiMoError,
    MiMoAPIError,
    MiMoAuthError,
    MiMoRateLimitError,
    MiMoTimeoutError,
)

__all__ = [
    "MiMoClient",
    "AsyncMiMoClient",
    "MiMoConfig",
    "MiMoError",
    "MiMoAPIError",
    "MiMoAuthError",
    "MiMoRateLimitError",
    "MiMoTimeoutError",
]
