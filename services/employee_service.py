from repository.employee_repository import EmployeeRepository
from models.employee import Employee
import re


class EmployeeService:
    def __init__(self):
        self.repo = EmployeeRepository()

    # ✅ SINGLE employee creation
    def create_employee(self, data: dict):
        if not data.get("name"):
            raise ValueError("Name is required")

        email = data.get("email")
        if not email:
            raise ValueError("Email is required")

        EMAIL_REGEX = r"^[^@]+@[^@]+\.[^@]+$"
        if not re.match(EMAIL_REGEX, email):
            raise ValueError("Invalid email format")

        if self.repo.get_by_email(email):
            raise ValueError("Email already exists")

        employee = Employee(**data)
        return self.repo.create(employee)

    # ✅ BULK employee creation
    def bulk_create_employees(self, data_list: list):
        if not isinstance(data_list, list):
            raise ValueError("Expected a list of employees")

        created = []
        for data in data_list:
            created.append(self.create_employee(data))

        return created
    def list_employees(self, filters=None):
        employees = self.repo.get_all()

        if filters:
            if "department" in filters:
                employees = [
                    e for e in employees
                    if e.department == filters["department"]
                ]

            if "role" in filters:
                employees = [
                    e for e in employees
                    if e.role == filters["role"]
                ]

        return employees

    

    def get_employee(self, emp_id: int):
        employee = self.repo.get_by_id(emp_id)
        if not employee:
            raise ValueError("Employee not found")
        return employee


    def update_employee(self, emp_id, data):
        employee = self.repo.update(emp_id, data)
        if not employee:
            raise ValueError("Employee not found")
        return employee

    def delete_employee(self, emp_id):
        if not self.repo.delete(emp_id):
            raise ValueError("Employee not found")
