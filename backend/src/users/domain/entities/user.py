from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

from src.users.domain.exceptions import InvalidUserDataError


@dataclass(slots=True)
class User:
    """
    Domain entity modelling an application user.
    """

    id: Optional[int]
    email: str
    hashed_password: str
    full_name: Optional[str] = None
    is_active: bool = True
    created_at: Optional[datetime] = field(default=None)
    updated_at: Optional[datetime] = field(default=None)

    def __post_init__(self) -> None:
        self._validate_email()
        self._validate_password()
        self._sanitize_full_name()

    def change_password(self, hashed_password: str) -> None:
        if not hashed_password or len(hashed_password) < 20:
            raise InvalidUserDataError("Hashed password must be provided")
        self.hashed_password = hashed_password
        self.touch()

    def update_profile(self, *, full_name: Optional[str] = None, is_active: Optional[bool] = None) -> None:
        if full_name is not None:
            self.full_name = full_name.strip() or None
        if is_active is not None:
            self.is_active = is_active
        self.touch()

    def touch(self) -> None:
        self.updated_at = datetime.utcnow()

    def _validate_email(self) -> None:
        if not self.email or "@" not in self.email:
            raise InvalidUserDataError("Valid email address is required")
        self.email = self.email.strip().lower()

    def _validate_password(self) -> None:
        if not self.hashed_password or len(self.hashed_password) < 20:
            raise InvalidUserDataError("Hashed password is required")

    def _sanitize_full_name(self) -> None:
        if self.full_name:
            cleaned = self.full_name.strip()
            self.full_name = cleaned if cleaned else None


