from datetime import date

from domain.exceptions import InsufficientBalanceError
from domain.leave_balance import LeaveBalance
from domain.leave_request import LeaveRequest, LeaveType
from domain.policies import AnnualLeavePolicy

request = LeaveRequest(
    request_id=1,
    employee_id=1,
    leave_type=LeaveType.ANNUAL,
    start_date=date(2026, 12, 1),
    end_date=date(2026, 12, 3),
    reason="Family function",
)
policy = AnnualLeavePolicy()

enough = LeaveBalance(1, LeaveType.ANNUAL, 18)
policy.validate(request, enough, 3)
print("Test 1 passed: enough balance")

low = LeaveBalance(1, LeaveType.ANNUAL, 2)
try:
    policy.validate(request, low, 3)
except InsufficientBalanceError as error:
    print("Test 2 passed:", error)