from abc import ABC, abstractmethod
from datetime import date

from .exceptions import InsufficientBalanceError, InvalidLeaveError


class LeavePolicy(ABC):
    def validate(self, request, balance, days):
        self.check_start_date(request)
        if days > balance.remaining:
            raise InsufficientBalanceError(
                f"Need {days} days, only {balance.remaining} left"
            )

    @abstractmethod
    def check_start_date(self, request):
        pass


class AnnualLeavePolicy(LeavePolicy):
    def check_start_date(self, request):
        if request.start_date < date.today():
            raise InvalidLeaveError("This leave cannot start in the past")


class SickLeavePolicy(LeavePolicy):
    def check_start_date(self, request):
        pass