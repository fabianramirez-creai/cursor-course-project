from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Optional

from src.users.domain.entities.user import User


@dataclass
class UserDTO:
    id: Optional[int]
    email: str
    hashed_password: str
    full_name: Optional[str]
    is_active: bool
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_entity(cls, user: User) -> "UserDTO":
        return cls(
            id=user.id,
            email=user.email,
            hashed_password=user.hashed_password,
            full_name=user.full_name,
            is_active=user.is_active,
            created_at=user.created_at,
            updated_at=user.updated_at,
        )

    def to_entity(self) -> User:
        return User(
            id=self.id,
            email=self.email,
            hashed_password=self.hashed_password,
            full_name=self.full_name,
            is_active=self.is_active,
            created_at=self.created_at,
            updated_at=self.updated_at,
        )


@dataclass
class UserCreateDTO:
    email: str
    hashed_password: str
    full_name: Optional[str] = None
    is_active: bool = True

    def to_entity(self) -> User:
        return User(
            id=None,
            email=self.email,
            hashed_password=self.hashed_password,
            full_name=self.full_name,
            is_active=self.is_active,
        )


@dataclass
class UserUpdateDTO:
    user_id: int
    full_name: Optional[str] = None
    hashed_password: Optional[str] = None
    is_active: Optional[bool] = None


