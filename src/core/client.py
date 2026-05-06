"""Core MiMo API client implementation."""

import time
import json
from typing import Any, AsyncIterator, Iterator
from dataclasses import dataclass, field

import httpx
from loguru import logger

from src.core.config import MiMoConfig, default_config
from src.core.exceptions import (
    MiMoAPIError,
    MiMoAuthError,
    MiMoRateLimitError,
    MiMoTimeoutError,
    MiMoStreamError,
)


# ---------------------------------------------------------------------------
# Data models
# ---------------------------------------------------------------------------

@dataclass
class MiMoMessage:
    """A message in a chat conversation."""
    role: str  # "user", "assistant", "system"
    content: str

    def to_dict(self) -> dict:
        return {"role": self.role, "content": self.content}


@dataclass
class MiMoCompletionResponse:
    """Response from a chat completion request."""
    id: str
    model: str
    choices: list[dict]
    usage: dict | None = None
    created: int | None = None

    @property
    def text(self) -> str:
        """Extract the text content from the first choice."""
        if self.choices:
            return self.choices[0].get("message", {}).get("content", "")
        return ""

    @property
    def total_tokens(self) -> int:
        """Get total token usage."""
        if self.usage:
            return self.usage.get("total_tokens", 0)
        return 0


# ---------------------------------------------------------------------------
# Synchronous client
# ---------------------------------------------------------------------------

class ChatModule:
    """Chat completion module."""

    def __init__(self, client: "MiMoClient"):
        self._client = client

    def complete(
        self,
        messages: list[dict],
        model: str | None = None,
        max_tokens: int | None = None,
        temperature: float | None = None,
        stream: bool = False,
        **kwargs,
    ) -> MiMoCompletionResponse:
        """Send a chat completion request."""
        cfg = self._client.config
        payload = {
            "model": model or cfg.default_model,
            "messages": messages,
            "max_tokens": max_tokens or cfg.default_max_tokens,
            "temperature": temperature if temperature is not None else cfg.default_temperature,
            "stream": stream,
            **kwargs,
        }
        data = self._client._request("POST", "/chat/completions", json=payload)
        return MiMoCompletionResponse(**data)

    def stream(
        self,
        messages: list[dict],
        model: str | None = None,
        max_tokens: int | None = None,
        temperature: float | None = None,
        **kwargs,
    ) -> Iterator[str]:
        """Stream a chat completion response."""
        cfg = self._client.config
        payload = {
            "model": model or cfg.default_model,
            "messages": messages,
            "max_tokens": max_tokens or cfg.default_max_tokens,
            "temperature": temperature if temperature is not None else cfg.default_temperature,
            "stream": True,
            **kwargs,
        }
        yield from self._client._stream_request("POST", "/chat/completions", json=payload)


class MultimodalModule:
    """Multimodal (image understanding/generation) module."""

    def __init__(self, client: "MiMoClient"):
        self._client = client

    def analyze_image(
        self,
        image_url: str,
        prompt: str = "Describe this image in detail.",
        model: str | None = None,
    ) -> MiMoCompletionResponse:
        """Analyze an image using MiMo multimodal capabilities."""
        messages = [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {"url": image_url}},
                ],
            }
        ]
        return self._client.chat.complete(messages=messages, model=model or "mimo-v2.5-vision")

    def generate_image(
        self,
        prompt: str,
        size: str = "1024x1024",
        model: str | None = None,
    ) -> dict:
        """Generate an image from a text prompt."""
        payload = {
            "model": model or "mimo-v2.5-image",
            "prompt": prompt,
            "size": size,
        }
        return self._client._request("POST", "/images/generations", json=payload)


class VoiceModule:
    """Voice synthesis and recognition module."""

    def __init__(self, client: "MiMoClient"):
        self._client = client

    def text_to_speech(
        self,
        text: str,
        voice: str = "default",
        speed: float = 1.0,
        model: str | None = None,
    ) -> bytes:
        """Convert text to speech audio bytes."""
        payload = {
            "model": model or "mimo-v2.5-tts",
            "input": text,
            "voice": voice,
            "speed": speed,
        }
        return self._client._request_raw("POST", "/audio/speech", json=payload)

    def speech_to_text(
        self,
        audio_file_path: str,
        model: str | None = None,
    ) -> str:
        """Transcribe audio to text."""
        with open(audio_file_path, "rb") as f:
            files = {"file": (audio_file_path, f, "audio/wav")}
            data = {"model": model or "mimo-v2.5-whisper"}
            result = self._client._request_multipart("POST", "/audio/transcriptions", data=data, files=files)
        return result.get("text", "")


class MiMoClient:
    """
    Synchronous client for the Xiaomi MiMo API.

    Usage:
        >>> client = MiMoClient(api_key="sk-...")
        >>> response = client.chat.complete([
        ...     {"role": "user", "content": "Hello, MiMo!"}
        ... ])
        >>> print(response.text)
    """

    def __init__(
        self,
        api_key: str | None = None,
        config: MiMoConfig | None = None,
    ):
        self.config = config or MiMoConfig()
        if api_key:
            self.config.api_key = api_key
        self.config.validate_api_key()

        self._client = httpx.Client(
            base_url=self.config.api_base_url,
            timeout=self.config.timeout_seconds,
            headers=self._build_headers(),
        )

        # Mount modules
        self.chat = ChatModule(self)
        self.multimodal = MultimodalModule(self)
        self.voice = VoiceModule(self)

        logger.info(f"MiMoClient initialized (model={self.config.default_model})")

    def _build_headers(self) -> dict:
        return {
            "Authorization": f"Bearer {self.config.api_key}",
            "Content-Type": "application/json",
            "User-Agent": "MiMoAIHub/1.0",
        }

    def _request(self, method: str, path: str, **kwargs) -> dict:
        """Make an HTTP request and return parsed JSON."""
        url = f"{self.config.api_base_url}{path}"
        for attempt in range(self.config.max_retries):
            try:
                response = self._client.request(method, url, **kwargs)
                self._handle_errors(response)
                return response.json()
            except (httpx.TimeoutException, httpx.ConnectError) as e:
                if attempt == self.config.max_retries - 1:
                    raise MiMoTimeoutError(self.config.timeout_seconds) from e
                wait = 2 ** attempt
                logger.warning(f"Request failed (attempt {attempt + 1}), retrying in {wait}s...")
                time.sleep(wait)

    def _stream_request(self, method: str, path: str, **kwargs) -> Iterator[str]:
        """Stream a response from the API."""
        url = f"{self.config.api_base_url}{path}"
        with self._client.stream(method, url, **kwargs) as response:
            self._handle_errors(response)
            for line in response.iter_lines():
                if line:
                    if line.startswith("data: "):
                        data_str = line[6:].strip()
                        if data_str == "[DONE]":
                            return
                        try:
                            chunk = json.loads(data_str)
                            delta = chunk.get("choices", [{}])[0].get("delta", {}).get("content", "")
                            if delta:
                                yield delta
                        except json.JSONDecodeError as e:
                            raise MiMoStreamError(f"Failed to parse stream data: {e}") from e

    def _request_raw(self, method: str, path: str, **kwargs) -> bytes:
        """Make an HTTP request and return raw bytes."""
        url = f"{self.config.api_base_url}{path}"
        response = self._client.request(method, url, **kwargs)
        self._handle_errors(response)
        return response.content

    def _request_multipart(self, method: str, path: str, data: dict, files: dict) -> dict:
        """Make a multipart HTTP request."""
        url = f"{self.config.api_base_url}{path}"
        response = self._client.request(method, url, data=data, files=files)
        self._handle_errors(response)
        return response.json()

    @staticmethod
    def _handle_errors(response: httpx.Response) -> None:
        """Check for API errors and raise appropriate exceptions."""
        if response.status_code == 401:
            raise MiMoAuthError(response_body=response.text)
        elif response.status_code == 429:
            retry_after = int(response.headers.get("Retry-After", 0))
            raise MiMoRateLimitError(retry_after=retry_after, response_body=response.text)
        elif response.status_code >= 400:
            raise MiMoAPIError(
                message=f"API error: {response.status_code}",
                status_code=response.status_code,
                response_body=response.text,
            )

    def close(self) -> None:
        """Close the underlying HTTP client."""
        self._client.close()
        logger.debug("MiMoClient closed.")

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()


# ---------------------------------------------------------------------------
# Async client
# ---------------------------------------------------------------------------

class AsyncChatModule:
    """Async chat completion module."""

    def __init__(self, client: "AsyncMiMoClient"):
        self._client = client

    async def complete(
        self,
        messages: list[dict],
        model: str | None = None,
        max_tokens: int | None = None,
        temperature: float | None = None,
        **kwargs,
    ) -> MiMoCompletionResponse:
        cfg = self._client.config
        payload = {
            "model": model or cfg.default_model,
            "messages": messages,
            "max_tokens": max_tokens or cfg.default_max_tokens,
            "temperature": temperature if temperature is not None else cfg.default_temperature,
            **kwargs,
        }
        data = await self._client._request("POST", "/chat/completions", json=payload)
        return MiMoCompletionResponse(**data)

    async def stream(
        self,
        messages: list[dict],
        model: str | None = None,
        max_tokens: int | None = None,
        temperature: float | None = None,
        **kwargs,
    ) -> AsyncIterator[str]:
        cfg = self._client.config
        payload = {
            "model": model or cfg.default_model,
            "messages": messages,
            "max_tokens": max_tokens or cfg.default_max_tokens,
            "temperature": temperature if temperature is not None else cfg.default_temperature,
            "stream": True,
            **kwargs,
        }
        async for chunk in self._client._stream_request("POST", "/chat/completions", json=payload):
            yield chunk


class AsyncMultimodalModule:
    """Async multimodal module."""

    def __init__(self, client: "AsyncMiMoClient"):
        self._client = client

    async def analyze_image(self, image_url: str, prompt: str = "Describe this image in detail.", model: str | None = None) -> MiMoCompletionResponse:
        messages = [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {"url": image_url}},
                ],
            }
        ]
        return await self._client.chat.complete(messages=messages, model=model or "mimo-v2.5-vision")

    async def generate_image(self, prompt: str, size: str = "1024x1024", model: str | None = None) -> dict:
        payload = {"model": model or "mimo-v2.5-image", "prompt": prompt, "size": size}
        return await self._client._request("POST", "/images/generations", json=payload)


class AsyncVoiceModule:
    """Async voice module."""

    def __init__(self, client: "AsyncMiMoClient"):
        self._client = client

    async def text_to_speech(self, text: str, voice: str = "default", speed: float = 1.0, model: str | None = None) -> bytes:
        payload = {"model": model or "mimo-v2.5-tts", "input": text, "voice": voice, "speed": speed}
        return await self._client._request_raw("POST", "/audio/speech", json=payload)

    async def speech_to_text(self, audio_file_path: str, model: str | None = None) -> str:
        import aiofiles
        async with aiofiles.open(audio_file_path, "rb") as f:
            file_data = await f.read()
        files = {"file": (audio_file_path, file_data, "audio/wav")}
        data = {"model": model or "mimo-v2.5-whisper"}
        result = await self._client._request_multipart("POST", "/audio/transcriptions", data=data, files=files)
        return result.get("text", "")


class AsyncMiMoClient:
    """
    Async client for the Xiaomi MiMo API.

    Usage:
        >>> async with AsyncMiMoClient(api_key="sk-...") as client:
        ...     response = await client.chat.complete([
        ...         {"role": "user", "content": "Hello!"}
        ...     ])
    """

    def __init__(self, api_key: str | None = None, config: MiMoConfig | None = None):
        self.config = config or MiMoConfig()
        if api_key:
            self.config.api_key = api_key
        self.config.validate_api_key()

        self._client = httpx.AsyncClient(
            base_url=self.config.api_base_url,
            timeout=self.config.timeout_seconds,
            headers=self._build_headers(),
        )
        self.chat = AsyncChatModule(self)
        self.multimodal = AsyncMultimodalModule(self)
        self.voice = AsyncVoiceModule(self)
        logger.info(f"AsyncMiMoClient initialized (model={self.config.default_model})")

    def _build_headers(self) -> dict:
        return {
            "Authorization": f"Bearer {self.config.api_key}",
            "Content-Type": "application/json",
            "User-Agent": "MiMoAIHub/1.0",
        }

    async def _request(self, method: str, path: str, **kwargs) -> dict:
        url = f"{self.config.api_base_url}{path}"
        for attempt in range(self.config.max_retries):
            try:
                response = await self._client.request(method, url, **kwargs)
                self._handle_errors(response)
                return response.json()
            except (httpx.TimeoutException, httpx.ConnectError) as e:
                if attempt == self.config.max_retries - 1:
                    raise MiMoTimeoutError(self.config.timeout_seconds) from e
                wait = 2 ** attempt
                logger.warning(f"Request failed (attempt {attempt + 1}), retrying in {wait}s...")
                import asyncio
                await asyncio.sleep(wait)

    async def _stream_request(self, method: str, path: str, **kwargs) -> AsyncIterator[str]:
        url = f"{self.config.api_base_url}{path}"
        async with self._client.stream(method, url, **kwargs) as response:
            self._handle_errors(response)
            async for line in response.aiter_lines():
                if line:
                    if line.startswith("data: "):
                        data_str = line[6:].strip()
                        if data_str == "[DONE]":
                            return
                        try:
                            chunk = json.loads(data_str)
                            delta = chunk.get("choices", [{}])[0].get("delta", {}).get("content", "")
                            if delta:
                                yield delta
                        except json.JSONDecodeError as e:
                            raise MiMoStreamError(f"Failed to parse stream data: {e}") from e

    async def _request_raw(self, method: str, path: str, **kwargs) -> bytes:
        url = f"{self.config.api_base_url}{path}"
        response = await self._client.request(method, url, **kwargs)
        self._handle_errors(response)
        return response.content

    async def _request_multipart(self, method: str, path: str, data: dict, files: dict) -> dict:
        url = f"{self.config.api_base_url}{path}"
        response = await self._client.request(method, url, data=data, files=files)
        self._handle_errors(response)
        return response.json()

    @staticmethod
    def _handle_errors(response: httpx.Response) -> None:
        if response.status_code == 401:
            raise MiMoAuthError(response_body=response.text)
        elif response.status_code == 429:
            retry_after = int(response.headers.get("Retry-After", 0))
            raise MiMoRateLimitError(retry_after=retry_after, response_body=response.text)
        elif response.status_code >= 400:
            raise MiMoAPIError(
                message=f"API error: {response.status_code}",
                status_code=response.status_code,
                response_body=response.text,
            )

    async def close(self) -> None:
        await self._client.aclose()
        logger.debug("AsyncMiMoClient closed.")

    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        await self.close()
