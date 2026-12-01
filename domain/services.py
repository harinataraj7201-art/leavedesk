import asyncio
from datetime import timedelta

from .exceptions import (
    InsufficientBalanceError,
    InvalidLeaveError,
    InvalidTransitionError,
    OverlappingLeaveError,
)
from .leave_request import LeaveStatus
from .notifier import Notification
from .utils import audit, timer


def working_days(request):
    days = 0
    current = request.start_date
    while current <= request.end_date:
        if current.weekday() < 5:  # 0 to 4 means Monday to Friday
            days += 1
        current += timedelta(days=1)
    if days == 0:
        raise InvalidLeaveError("Leave cannot be only on a weekend")
    return 0.5 if request.half_day else days


class LeaveService:
    def __init__(self, repository, policies, notifiers, manager):
        self.repository = repository
        self.policies = policies
        self.notifiers = notifiers
        self.manager = manager

    @audit
    async def apply_leave(self, request):
        days = working_days(request)
        self._check_overlap(request)
        balance = self.repository.get_balance(request.employee_id, request.leave_type)
        self.policies[request.leave_type].validate(request, balance, days)
        request.status = LeaveStatus.PENDING
        self.repository.add_request(request)
        await self._notify(request, "submitted")
        return request

    @audit
    async def approve_leave(self, request_id):
        request = self._get_pending(request_id)
        days = working_days(request)
        balance = self.repository.get_balance(request.employee_id, request.leave_type)
        if days > balance.remaining:
            raise InsufficientBalanceError(
                f"Need {days} days, only {balance.remaining} left"
            )
        balance.deduct(days)
        request.status = LeaveStatus.APPROVED
        await self._notify(request, "approved")
        return request

    @audit
    async def reject_leave(self, request_id):
        request = self._get_pending(request_id)
        request.status = LeaveStatus.REJECTED
        await self._notify(request, "rejected")
        return request

    @audit
    async def cancel_leave(self, request_id):
        request = self._get_pending(request_id)
        request.status = LeaveStatus.CANCELLED
        await self._notify(request, "cancelled")
        return request

    def _get_pending(self, request_id):
        request = self.repository.get_request(request_id)
        if request.status != LeaveStatus.PENDING:
            raise InvalidTransitionError("Only Pending requests can be changed")
        return request

    def _check_overlap(self, new):
        active = (LeaveStatus.PENDING, LeaveStatus.APPROVED)
        for old in self.repository.requests_for(new.employee_id):
            if (
                old.status in active
                and new.start_date <= old.end_date
                and old.start_date <= new.end_date
            ):
                raise OverlappingLeaveError("Dates overlap an existing request")

    async def _notify(self, request, event):
        employee = self.repository.get_employee(request.employee_id)
        message = f"Leave request {request.request_id} {event}"
        sends = []
        for person in (employee, self.manager):
            note = Notification(person.email, event, message)
            for notifier in self.notifiers:
                sends.append(notifier.send(note))
        with timer("Notifications"):
            await asyncio.gather(*sends)