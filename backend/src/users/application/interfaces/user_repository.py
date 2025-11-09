from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Optional

from src.users.application.dto.user_dto import UserCreateDTO, UserDTO, UserUpdateDTO


class UserRepository(ABC):
    """Repository port for access to persisted users."""

    @abstractmethod
    def create_user(self, data: UserCreateDTO) -> UserDTO:
        raise NotImplementedError

    @abstractmethod
    def get_user_by_email(self, email: str) -> Optional[UserDTO]:
        raise NotImplementedError

    @abstractmethod
    def update_user(self, data: UserUpdateDTO) -> UserDTO:
        raise NotImplementedError


