from __future__ import annotations

import os
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from functools import lru_cache
from typing import Any, Dict, Optional

import bcrypt
import jwt
from jwt import ExpiredSignatureError, InvalidTokenError


@dataclass(frozen=True)
class JWTServiceConfig:
    """
    Runtime configuration for JWT services and password hashing.
    """

    secret_key: str
    algorithm: str = "HS256"
    default_expires_minutes: int = 60
    bcrypt_rounds: int = 12

    @staticmethod
    def from_env() -> "JWTServiceConfig":
        secret = os.getenv("JWT_SECRET_KEY")
        if not secret:
            raise RuntimeError("JWT_SECRET_KEY environment variable is required for JWT operations")

        algorithm = os.getenv("JWT_ALGORITHM", "HS256")

        try:
            default_expires = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))
        except ValueError as exc:
            raise RuntimeError("ACCESS_TOKEN_EXPIRE_MINUTES must be an integer") from exc

        try:
            bcrypt_rounds = int(os.getenv("BCRYPT_ROUNDS", "12"))
        except ValueError as exc:
            raise RuntimeError("BCRYPT_ROUNDS must be an integer") from exc

        return JWTServiceConfig(
            secret_key=secret,
            algorithm=algorithm,
            default_expires_minutes=default_expires,
            bcrypt_rounds=bcrypt_rounds,
        )


class JWTService:
    """
    Service that encapsulates JWT encoding/decoding and password hashing helpers.
    """

    def __init__(self, config: JWTServiceConfig) -> None:
        self._config = config

    def create_token(
        self,
        payload: Dict[str, Any],
        *,
        expires_in_minutes: Optional[int] = None,
        subject: Optional[str] = None,
    ) -> str:
        """
        Create a signed JWT token with expiration claim.
        """
        token_payload = payload.copy()

        if subject is not None:
            token_payload["sub"] = subject

        now = datetime.now(timezone.utc)
        expires_delta = timedelta(
            minutes=expires_in_minutes or self._config.default_expires_minutes
        )
        token_payload["exp"] = now + expires_delta
        token_payload.setdefault("iat", now)

        return jwt.encode(
            token_payload,
            self._config.secret_key,
            algorithm=self._config.algorithm,
        )

    def verify_token(self, token: str) -> Dict[str, Any]:
        """
        Verify a JWT token and return its payload.

        Raises InvalidTokenError if the token is invalid or expired.
        """
        try:
            payload = jwt.decode(
                token,
                self._config.secret_key,
                algorithms=[self._config.algorithm],
            )
        except ExpiredSignatureError as exc:
            raise InvalidTokenError("Token has expired") from exc
        except InvalidTokenError as exc:
            raise InvalidTokenError("Token verification failed") from exc

        return payload

    def hash_password(self, password: str) -> str:
        """
        Hash a plaintext password using bcrypt.
        """
        if not password:
            raise ValueError("Password cannot be empty")

        password_bytes = password.encode("utf-8")
        hashed = bcrypt.hashpw(password_bytes, bcrypt.gensalt(self._config.bcrypt_rounds))
        return hashed.decode("utf-8")

    def verify_password(self, password: str, hashed_password: str) -> bool:
        """
        Verify a plaintext password against a previously hashed value.
        """
        if not hashed_password:
            return False

        try:
            return bcrypt.checkpw(password.encode("utf-8"), hashed_password.encode("utf-8"))
        except ValueError:
            return False


@lru_cache(maxsize=1)
def get_jwt_service() -> JWTService:
    """
    Cached factory for JWTService using environment-based configuration.
    """
    config = JWTServiceConfig.from_env()
    return JWTService(config)


