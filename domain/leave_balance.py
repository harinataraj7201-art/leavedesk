from dataclasses import dataclass

from .leave_request import LeaveType


@dataclass
class LeaveBalance:
    employee_id: int
    leave_type: LeaveType
    remaining: float

    def deduct(self, days):
        self.remaining -= days