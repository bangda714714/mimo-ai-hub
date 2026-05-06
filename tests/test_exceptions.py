"""Tests for custom exceptions."""

import pytest
from src.core.exceptions import (
    MiMoError,
    MiMoAPIError,
    MiMoAuthError,
    MiMoRateLimitError,
    MiMoTimeoutError,
    MiMoConfigError,
    MiMoStreamError,
)


class TestMiMoExceptions:
    """Test all custom exception types."""

    def test_base_exception(self):
        """Test MiMoError base class."""
        error = MiMoError("Test error", status_code=500)
        assert str(error) == "Test error"
        assert error.status_code == 500

    def test_base_exception_no_status(self):
        """Test MiMoError without status code."""
        error = MiMoError("Test error")
        assert error.status_code is None

    def test_api_error(self):
        """Test MiMoAPIError."""
        error = MiMoAPIError("API error", status_code=400, response_body='{"error":"bad request"}')
        assert error.status_code == 400
        assert error.response_body == '{"error":"bad request"}'

    def test_auth_error(self):
        """Test MiMoAuthError."""
        error = MiMoAuthError()
        assert error.status_code == 401
        assert "Authentication failed" in str(error)

    def test_auth_error_custom_message(self):
        """Test MiMoAuthError with custom message."""
        error = MiMoAuthError(message="Custom auth error")
        assert str(error) == "Custom auth error"

    def test_rate_limit_error(self):
        """Test MiMoRateLimitError."""
        error = MiMoRateLimitError(retry_after=30)
        assert error.status_code == 429
        assert error.retry_after == 30
        assert "30 seconds" in str(error)

    def test_rate_limit_error_no_retry(self):
        """Test MiMoRateLimitError without retry_after."""
        error = MiMoRateLimitError()
        assert error.retry_after is None
        assert "Rate limit exceeded" in str(error)

    def test_timeout_error(self):
        """Test MiMoTimeoutError."""
        error = MiMoTimeoutError(timeout_seconds=120.0)
        assert error.status_code is None
        assert "120.0" in str(error)

    def test_config_error(self):
        """Test MiMoConfigError."""
        error = MiMoConfigError("Invalid config")
        assert isinstance(error, MiMoError)

    def test_stream_error(self):
        """Test MiMoStreamError."""
        error = MiMoStreamError("Stream parse error")
        assert isinstance(error, MiMoError)

    def test_exception_hierarchy(self):
        """Test that all exceptions inherit from MiMoError."""
        assert issubclass(MiMoAPIError, MiMoError)
        assert issubclass(MiMoAuthError, MiMoAPIError)
        assert issubclass(MiMoRateLimitError, MiMoAPIError)
        assert issubclass(MiMoTimeoutError, MiMoError)
