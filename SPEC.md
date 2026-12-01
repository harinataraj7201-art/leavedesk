# LeaveDesk Specification (Day 1)

## 1. Entities
- Employee: id, name, email
- Manager: an employee who approves or rejects leave
- LeaveType: Annual, Sick, Casual
- LeaveRequest: id, employee id, leave type, start date, end date, half-day flag, reason, status
- LeaveBalance: employee id, leave type, remaining days
- Notification: recipient, event, message, read flag

Statuses: Pending, Approved, Rejected, Cancelled.
Starting balances: Annual 18, Sick 12, Casual 6.

## 2. Notification rule
On submit, approve, reject and cancel, both the employee and the manager are notified.

## 3. Functional requirements

FR1 Apply for leave
- Given an employee with enough balance
- When they apply for valid dates
- Then a Pending request is created

FR2 Approve leave
- Given a Pending request
- When the manager approves it
- Then it becomes Approved and the balance is reduced

FR3 Reject leave
- Given a Pending request
- When the manager rejects it
- Then it becomes Rejected and the balance is unchanged

FR4 Cancel leave
- Given a Pending request
- When the employee cancels it
- Then it becomes Cancelled

FR5 Count working days
- Given a range from Friday 4 Dec 2026 to Monday 7 Dec 2026
- When days are counted
- Then the result is 2

FR6 Send notifications
- Given a request
- When it is submitted, approved, rejected or cancelled
- Then all recipients are notified concurrently

FR7 Block invalid status changes
- Given a request that is not Pending
- When someone approves, rejects or cancels it
- Then InvalidTransitionError is raised

## 4. Edge cases and validation rules
| Case | Rule | Error |
|---|---|---|
| End date before start date | Not allowed | InvalidLeaveError |
| Weekends inside a range | Not counted; a weekend-only request is not allowed | InvalidLeaveError |
| Overlaps a Pending or Approved request | Not allowed | OverlappingLeaveError |
| Not enough balance | Not allowed | InsufficientBalanceError |
| Half-day leave | Counts 0.5; start and end must be the same day | InvalidLeaveError |

Reason must be 5 to 200 characters.
Annual and Casual leave cannot start in the past. Sick leave can.

## 5. Task breakdown
| Requirement | Code |
|---|---|
| Entities and validation | domain/employee.py, domain/leave_request.py |
| Balances | domain/leave_balance.py |
| Leave rules | domain/policies.py |
| FR1 to FR4, FR7 | domain/services.py |
| FR5 | domain/services.py |
| FR6 | domain/notifier.py |
| Errors | domain/exceptions.py |
| Demo of all cases | demo.py |