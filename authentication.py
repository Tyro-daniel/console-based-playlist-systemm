from datetime import datetime, timedelta
from typing import Optional, Tuple


class AuthenticationSystem:
    """Handle login, validation, and temporary lockout behaviour."""

    VALID_USERNAME = "user123"
    VALID_PASSWORD = "Givemetheykey123"
    MAX_FAILED_ATTEMPTS = 3
    LOCKOUT_DURATION = timedelta(minutes=5)

    def __init__(self) -> None:
        """Start with no failed attempts and no active lockout."""
        self.failed_attempts = 0
        self.locked_until: Optional[datetime] = None

    def is_locked(self, now: Optional[datetime] = None) -> bool:
        """Check lock status and clear an expired lockout.

        Args:
            now: Optional current time override, primarily useful for testing.

        Returns:
            True if the lockout is still active; otherwise False.
        """
        current_time = now or datetime.now()
        if self.locked_until is not None and current_time < self.locked_until:
            return True
        if self.locked_until is not None and current_time >= self.locked_until:
            self.locked_until = None
            self.failed_attempts = 0
        return False

    def attempt_login(self, username: str, password: str) -> Tuple[bool, str]:
        """Validate credentials and return success status with a user message.

        Failed attempts are counted; reaching the limit starts a timed lockout.
        """
        now = datetime.now()
        if self.is_locked(now):
            return False, "Account is locked. Please wait 5 minutes before trying again."

        if username == self.VALID_USERNAME and password == self.VALID_PASSWORD:
            self.failed_attempts = 0
            self.locked_until = None
            return True, "Login successful."

        self.failed_attempts += 1
        if self.failed_attempts >= self.MAX_FAILED_ATTEMPTS:
            self.locked_until = now + self.LOCKOUT_DURATION
            return (
                False,
                "Invalid username or password. You have reached 3 failed attempts "
                "and your account is now locked for 5 minutes.",
            )

        remaining = self.MAX_FAILED_ATTEMPTS - self.failed_attempts
        return False, f"Invalid username or password. {remaining} attempt(s) remaining."
