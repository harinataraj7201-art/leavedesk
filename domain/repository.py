class InMemoryLeaveRepository:
    def __init__(self):
        self.employees = {}
        self.requests = {}
        self.balances = {}

    def add_employee(self, employee):
        self.employees[employee.employee_id] = employee

    def get_employee(self, employee_id):
        return self.employees[employee_id]

    def add_request(self, request):
        self.requests[request.request_id] = request

    def get_request(self, request_id):
        return self.requests[request_id]

    def requests_for(self, employee_id):
        return [r for r in self.requests.values() if r.employee_id == employee_id]

    def add_balance(self, balance):
        self.balances[(balance.employee_id, balance.leave_type)] = balance

    def get_balance(self, employee_id, leave_type):
        return self.balances[(employee_id, leave_type)]