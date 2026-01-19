import pytest
from services.employee_service import EmployeeService

@pytest.fixture
def service():
    return EmployeeService()

def test_create_employee_success(service):
    data = {
        "name": "Test User",
        "email": "test.user@corp.com",
        "department": "Engineering",
        "role": "Developer"
    }

    employee = service.create_employee(data)

    assert employee.id == 1
    assert employee.name == "Test User"
    assert employee.email == "test.user@corp.com"

def test_create_employee_missing_name(service):
    data = {
        "email": "noname@corp.com"
    }

    with pytest.raises(ValueError, match="Name is required"):
        service.create_employee(data)

def test_create_employee_invalid_email(service):
    data = {
        "name": "Bad Email",
        "email": "invalidemail"
    }

    with pytest.raises(ValueError, match="Invalid email format"):
        service.create_employee(data)

def test_create_employee_duplicate_email(service):
    data = {
        "name": "User One",
        "email": "dup@corp.com"
    }

    service.create_employee(data)

    with pytest.raises(ValueError, match="Email already exists"):
        service.create_employee(data)

def test_get_employee_invalid_id(service):
    with pytest.raises(ValueError, match="Employee not found"):
        service.get_employee(999)
