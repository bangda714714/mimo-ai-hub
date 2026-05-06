"""Custom exceptions for MiMo AI Hub."""


class MiMoError(Exception):
    """Base exception for all MiMo-related errors."""

    def __init__(self, message: str, status_code: int | None = None):
        self.status_code = status_code
        super().__init__(message)


class MiMoConfigError(MiMoError):
    """Raised when there is a configuration error."""
    pass


class MiMoAPIError(MiMoError):
    """Raised when the MiMo API returns an error response."""

    def __init__(self, message: str, status_code: int, response_body: str | None = None):
        self.response_body = response_body
        super().__init__(message, status_code)


class MiMoAuthError(MiMoAPIError):
    """Raised when authentication fails (401)."""

    def __init__(self, message: str = "Authentication failed. Check your API key.", response_body: str | None = None):
        super().__init__(message, status_code=401, response_body=response_body)


class MiMoRateLimitError(MiMoAPIError):
    """Raised when API rate limit is exceeded (429)."""

    def __init__(self, retry_after: int | None = None, response_body: str | None = None):
        self.retry_after = retry_after
        message = "Rate limit exceeded."
        if retry_after:
            message += f" Retry after {retry_after} seconds."
        super().__init__(message, status_code=429, response_body=response_body)


class MiMoTimeoutError(MiMoError):
    """Raised when a request to the MiMo API times out."""

    def __init__(self, timeout_seconds: float):
        self.timeout_seconds = timeout_seconds
        super().__init__(
            f"Request timed out after {timeout_seconds} seconds.",
            status_code=None,
        )


class MiMoModelError(MiMoError):
    """Raised when there is an issue with model selection or availability."""
    pass


class MiMoStreamError(MiMoError):
    """Raised during streaming response errors."""
    pass
