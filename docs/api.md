
# Employee Management API – Detailed API & Class Mapping

Base URL:
http://127.0.0.1:5000

This document describes:
- All available API endpoints
- Classes and objects involved in handling each API
- Functions executed per request
- End-to-end request flow

All endpoints (except authentication) require JWT authentication.

---

## Authentication API

### Endpoint
POST /api/auth/login



### Controller
**Blueprint:** auth_bp  
**Controller Function:** login()

### Classes & Objects Involved
- **AuthService** (service layer)
- **auth_service** object (instance of AuthService)

```python
auth_service = AuthService()
Flow
Client sends username in request body

Controller extracts username

Controller calls AuthService.login(username)

JWT token is generated

Token is returned to client

Service Class
Class: AuthService
Function:

login(username) → returns JWT token

Response
Status	Description
200	JWT token generated


{
  "token": "<JWT_TOKEN>"
}

### Employee APIs
All employee APIs are handled by the EmployeeController, EmployeeService, EmployeeRepository, and Employee model.

📦 Core Classes Used
### Employee (Model)
Purpose: Represents an employee entity

Class: Employee
Variables:

id

name

email

department

role

date_joined

Functions:

to_dict() → Converts object to JSON response

### EmployeeRepository (Data Layer)
Purpose: Stores and manages employee data (in-memory)

Class: EmployeeRepository
Variables:

_employees (dictionary)

_id_counter

Functions:

create(employee)

get_all()

get_by_id(emp_id)

get_by_email(email)

update(emp_id, data)

delete(emp_id)

### EmployeeService (Business Logic Layer)
Purpose: Validates data and applies business rules

Class: EmployeeService
Object Created:


service = EmployeeService()
Functions:

create_employee(data)

bulk_create_employees(data_list)

list_employees(filters)

get_employee(emp_id)

update_employee(emp_id, data)

delete_employee(emp_id)

###Create Employee
bash
Copy code
POST /api/employees/
Controller Function
create_employee()

Flow
JWT validated

Request logged

Controller calls EmployeeService.create_employee()

Service validates name & email

Repository stores employee

Employee object returned

Response returned with HTTP 201

Response
Status	Description
201	    Employee created
400	    Validation error
401	    Unauthorized

### Bulk Create Employees

POST /api/employees/bulk
Controller Function
bulk_create_employees()

Flow
Request JSON must be a list

Each item passed to create_employee()

Multiple Employee objects created

Response
Status	Description
201	Employees created
400	Invalid input
401	Unauthorized

### List Employees

GET /api/employees/
Controller Function
list_employees()

Objects Used
paginate() utility

EmployeeService.list_employees()

Flow
Filters extracted from query params

Service retrieves all employees

Filtering applied (department, role)

Pagination applied

List returned

Response
Status	Description
200	    Employee list
401	    Unauthorized

### Get Employee by ID

GET /api/employees/{id}/
Controller Function
get_employee(emp_id)

Flow
Employee ID passed from URL

Service retrieves employee

If not found → error

Employee returned as JSON

Response
Status	Description
200	Employee found
404	Employee not found
401	Unauthorized

### Update Employee

PUT /api/employees/{id}/
Controller Function
update_employee(emp_id)

Flow
Service calls repository update

Fields updated dynamically

Updated object returned

Response
Status	Description
200	    Employee updated
404	    Employee not found
401	    Unauthorized

### Delete Employee

DELETE /api/employees/{id}/
Controller Function
delete_employee(emp_id)

Flow
Repository deletes employee

If not found → error

No content returned

Response
Status	 Description
204	     Employee deleted
404	     Employee not found
401	     Unauthorized

Complete Request Lifecycle Summary

Client
  ↓
Controller (Blueprint)
  ↓
Service (Validation & Logic)
  ↓
Repository (Data Access)
  ↓
Model (Employee Object)
  ↓
JSON Response