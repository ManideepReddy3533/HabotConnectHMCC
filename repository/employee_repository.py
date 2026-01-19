class EmployeeRepository:
    def __init__(self):
        self._employees = {}
        self._id_counter = 1

    def create(self, employee):
        employee.id = self._id_counter
        self._employees[self._id_counter] = employee
        self._id_counter += 1
        return employee

    def get_all(self):
        return list(self._employees.values())

    def get_by_id(self, emp_id):
        return self._employees.get(emp_id)

    def get_by_email(self, email):
        return next((e for e in self._employees.values() if e.email == email), None)

    def update(self, emp_id, data):
        employee = self.get_by_id(emp_id)
        if not employee:
            return None

        for key, value in data.items():
            setattr(employee, key, value)
        return employee

    def delete(self, emp_id):
        return self._employees.pop(emp_id, None)
