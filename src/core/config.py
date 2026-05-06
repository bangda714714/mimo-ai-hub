"""Configuration management for MiMo AI Hub."""

import os
from pathlib import Path
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class MiMoConfig(BaseSettings):
    """
    Configuration for MiMo API client.
    
    Loads from environment variables or .env file with prefix MIMO_.
    
    Attributes:
        api_key: MiMo API platform authentication key.
        base_url: MiMo API base URL.
        default_model: Default model to use for completions.
        default_max_tokens: Default maximum tokens for responses.
        default_temperature: Default temperature for generation.
        timeout_seconds: Request timeout in seconds.
        max_retries: Maximum number of retry attempts.
        log_level: Logging level.
    """

    model_config = SettingsConfigDict(
        env_prefix="MIMO_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # API credentials
    api_key: str = ""

    # API endpoints
    base_url: str = "https://platform.xiaomimimo.com/api/v1"

    # Model defaults
    default_model: str = "mimo-v2.5-reasoning"
    default_max_tokens: int = 4096
    default_temperature: float = 0.7

    # Request settings
    timeout_seconds: int = 120
    max_retries: int = 3

    # Logging
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"

    # Storage
    output_dir: str = "./output"

    @property
    def api_base_url(self) -> str:
        """Get the fully qualified API base URL."""
        return self.base_url.rstrip("/")

    @property
    def output_path(self) -> Path:
        """Get the output directory as a Path object."""
        path = Path(self.output_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path

    def validate_api_key(self) -> None:
        """Validate that an API key is configured."""
        if not self.api_key:
            raise ValueError(
                "MiMo API key is not configured. "
                "Set MIMO_API_KEY environment variable or create a .env file "
                "with MIMO_API_KEY=your-key-here."
            )


# Global singleton-like default config
default_config = MiMoConfig()
