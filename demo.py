import asyncio
import logging
from datetime import date, timedelta

from .domain.employee import Employee
from .domain.exceptions import (
    InsufficientBalanceError,
    InvalidLeaveError,
    OverlappingLeaveError,
)
from .domain.leave_balance import LeaveBalance
from .domain.leave_request import LeaveRequest, LeaveType
from .domain.notifier import EmailNotifier, InAppNotifier
from .domain.policies import AnnualLeavePolicy, SickLeavePolicy
from .domain.repository import InMemoryLeaveRepository
from .domain.services import LeaveService

today = date.today()
MONDAY = today + timedelta(days=7 - today.weekday())  # next Monday


def make(request_id, leave_type, first, last, half_day=False):
    return LeaveRequest(
        request_id=request_id,
        employee_id=1,
        leave_type=leave_type,
        start_date=MONDAY + timedelta(days=first),
        end_date=MONDAY + timedelta(days=last),
        half_day=half_day,
        reason="Family function",
    )


async def expect_error(label, error_type, action):
    try:
        await action()
    except error_type as error:
        print(f"PASS {label}: {error_type.__name__}: {error}")
    else:
        print(f"FAIL {label}: no error was raised")


async def main():
    employee = Employee(employee_id=1, name="Govardhan", email="govardhan@test.com")
    manager = Employee(employee_id=2, name="Manager", email="manager@test.com")

    repo = InMemoryLeaveRepository()
    repo.add_employee(employee)
    starting = {LeaveType.ANNUAL: 18, LeaveType.SICK: 12, LeaveType.CASUAL: 6}
    for leave_type, days in starting.items():
        repo.add_balance(LeaveBalance(1, leave_type, days))

    policies = {
        LeaveType.ANNUAL: AnnualLeavePolicy(),
        LeaveType.SICK: SickLeavePolicy(),
        LeaveType.CASUAL: AnnualLeavePolicy(),
    }
    service = LeaveService(repo, policies, [EmailNotifier(), InAppNotifier()], manager)

    print("\n=== Successful flow ===")
    await service.apply_leave(make(1, LeaveType.ANNUAL, 4, 7))
    await service.approve_leave(1)
    await service.apply_leave(make(2, LeaveType.SICK, 9, 9, half_day=True))
    await service.approve_leave(2)
    await service.apply_leave(make(3, LeaveType.CASUAL, 11, 11))
    await service.reject_leave(3)
    await service.apply_leave(make(4, LeaveType.ANNUAL, 15, 15))
    await service.cancel_leave(4)

    print("\n=== Edge cases ===")
    await expect_error(
        "1 end before start",
        InvalidLeaveError,
        lambda: service.apply_leave(make(5, LeaveType.ANNUAL, 22, 21)),
    )
    await expect_error(
        "2 weekend only",
        InvalidLeaveError,
        lambda: service.apply_leave(make(6, LeaveType.ANNUAL, 12, 13)),
    )
    await expect_error(
        "3 overlap",
        OverlappingLeaveError,
        lambda: service.apply_leave(make(7, LeaveType.ANNUAL, 7, 8)),
    )
    await expect_error(
        "4 low balance",
        InsufficientBalanceError,
        lambda: service.apply_leave(make(8, LeaveType.CASUAL, 28, 39)),
    )
    await expect_error(
        "5 wrong half-day",
        InvalidLeaveError,
        lambda: service.apply_leave(make(9, LeaveType.ANNUAL, 22, 23, half_day=True)),
    )

    print("\n=== Final balances ===")
    for leave_type in starting:
        print(leave_type.value, repo.get_balance(1, leave_type).remaining)


logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")
asyncio.run(main())