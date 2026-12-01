import asyncio
import logging
from datetime import date

from domain.employee import Employee
from domain.exceptions import InvalidTransitionError
from domain.leave_balance import LeaveBalance
from domain.leave_request import LeaveRequest, LeaveType
from domain.notifier import EmailNotifier
from domain.policies import AnnualLeavePolicy
from domain.repository import InMemoryLeaveRepository
from domain.services import LeaveService

logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")


async def main():
    employee = Employee(employee_id=1, name="Govardhan", email="govardhan@test.com")
    manager = Employee(employee_id=2, name="Manager", email="manager@test.com")

    repo = InMemoryLeaveRepository()
    repo.add_employee(employee)
    balance = LeaveBalance(1, LeaveType.ANNUAL, 18)
    repo.add_balance(balance)

    service = LeaveService(
        repo, {LeaveType.ANNUAL: AnnualLeavePolicy()}, [EmailNotifier()], manager
    )

    request = LeaveRequest(
        request_id=1,
        employee_id=1,
        leave_type=LeaveType.ANNUAL,
        start_date=date(2026, 12, 4),
        end_date=date(2026, 12, 7),
        reason="Family function",
    )
    await service.apply_leave(request)
    print("Status:", request.status.value)

    await service.approve_leave(1)
    print("Status:", request.status.value)
    print("Balance:", balance.remaining)

    try:
        await service.approve_leave(1)
    except InvalidTransitionError as error:
        print("Blocked:", error)


asyncio.run(main())