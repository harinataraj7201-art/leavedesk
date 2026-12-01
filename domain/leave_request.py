from datetime import date
from enum import Enum

from pydantic import BaseModel, Field, model_validator

from .exceptions import InvalidLeaveError


class LeaveType(str, Enum):
    ANNUAL = "Annual"
    SICK = "Sick"
    CASUAL = "Casual"


class LeaveStatus(str, Enum):
    PENDING = "Pending"
    APPROVED = "Approved"
    REJECTED = "Rejected"
    CANCELLED = "Cancelled"


class LeaveRequest(BaseModel):
    request_id: int
    employee_id: int
    leave_type: LeaveType
    start_date: date
    end_date: date
    half_day: bool = False
    reason: str = Field(min_length=5, max_length=200)
    status: LeaveStatus = LeaveStatus.PENDING

    @model_validator(mode="after")
    def check_dates(self):
        if self.end_date < self.start_date:
            raise InvalidLeaveError("End date cannot be before start date")
        if self.half_day and self.start_date != self.end_date:
            raise InvalidLeaveError("Half-day leave must start and end on the same day")
        return self