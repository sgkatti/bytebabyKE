from __future__ import annotations


class BKEError(Exception):
    """Base exception type for BKE runtime errors."""


class ValidationError(BKEError):
    """Raised when canonical object validation fails."""
