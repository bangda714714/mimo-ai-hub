"""Tests for configuration module."""

import os
from pathlib import Path
import pytest
from src.core.config import MiMoConfig


class TestMiMoConfig:
    """Test MiMoConfig loading and validation."""

    def test_default_values(self):
        """Test that default values are set correctly."""
        config = MiMoConfig()
        assert config.base_url == "https://platform.xiaomimimo.com/api/v1"
        assert config.default_model == "mimo-v2.5-reasoning"
        assert config.default_max_tokens == 4096
        assert config.timeout_seconds == 120
        assert config.max_retries == 3

    def test_env_prefix(self):
        """Test that env prefix is MIMO_."""
        assert MiMoConfig.model_config["env_prefix"] == "MIMO_"

    def test_validate_api_key_empty(self):
        """Test that empty API key raises ValueError."""
        config = MiMoConfig(api_key="")
        with pytest.raises(ValueError, match="MiMo API key is not configured"):
            config.validate_api_key()

    def test_validate_api_key_valid(self):
        """Test that valid API key passes validation."""
        config = MiMoConfig(api_key="sk-test-key-12345")
        config.validate_api_key()  # Should not raise

    def test_api_base_url_property(self):
        """Test api_base_url removes trailing slash."""
        config = MiMoConfig(base_url="https://platform.xiaomimimo.com/api/v1/")
        assert not config.api_base_url.endswith("/")

    def test_output_path_creation(self, tmp_path):
        """Test output directory creation."""
        config = MiMoConfig(output_dir=str(tmp_path / "test_output"))
        path = config.output_path
        assert path.exists()
        assert path.is_dir()


class TestMiMoConfigEnvOverride:
    """Test environment variable overrides."""

    def test_env_override_api_key(self, monkeypatch):
        """Test that MIMO_API_KEY env var overrides default."""
        monkeypatch.setenv("MIMO_API_KEY", "env-test-key")
        config = MiMoConfig()
        assert config.api_key == "env-test-key"

    def test_env_override_model(self, monkeypatch):
        """Test that MIMO_DEFAULT_MODEL env var works."""
        monkeypatch.setenv("MIMO_DEFAULT_MODEL", "mimo-v2.5-vision")
        config = MiMoConfig()
        assert config.default_model == "mimo-v2.5-vision"
