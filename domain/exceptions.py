class InsufficientBalanceError(Exception):
    """Raised when there is not enough leave balance."""


class OverlappingLeaveError(Exception):
    """Raised when leave dates clash with another request."""


class InvalidTransitionError(Exception):
    """Raised when a status change is not allowed."""


class InvalidLeaveError(Exception):
    """Raised when leave dates or half-day details are wrong."""