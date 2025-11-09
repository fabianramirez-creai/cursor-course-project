class UserDomainError(Exception):
    """Base class for user domain errors."""


class InvalidUserDataError(UserDomainError):
    """Raised when user domain invariants are violated."""


class UserNotFoundError(UserDomainError):
    """Raised when a user cannot be found."""


