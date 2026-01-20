----
```
### Project folder structuring

HMDCC_Project/   
│
├── app.py
├── config.py
├── requirements.txt
├── readme.md
│
├── controller/
├── services/
├── repository/
├── models/
├── decorators/
├── utils/
│
├── tests/
│   ├── unit/
│   └── integration/
│
└── docs/
    ├── api.md
    ├── architecture.md
    ├── auth.md
    └── setup.md

---


```
### High level structure

Client
  ↓
Controller
  ↓
Decorators (logging / exception)
  ↓
Services
  ↓
Repository
  ↓
Models
  ↓
Response

---

Each Layer Purpose:

---
''
### app.py — Application Entry Point

Scope: Application lifecycle

Creates Flask app

Loads configuration

Registers controllers

Starts the server

---

### config.py — Configuration Layer

Scope: Centralized configuration access

Reads environment variables

Stores app-level constants

Used across services and utils

---

###Controller Layer (controller/)

Scope: HTTP request & response handling 

Files

auth_controller.py (authentication only – documented elsewhere)

employee_controller.py

Responsibilities

Define API endpoints

Parse request data

Call appropriate service methods

Return HTTP responses

----
### Service Layer (services/)

Scope: Core business logic

Files

auth_service.py (excluded from architecture logic)

employee_service.py

Responsibilities

Implements business rules

Coordinates between controller and repository

Handles validations and transformations


----

### Repository Layer (repository/)

Scope: Data access abstraction

Files

employee_repository.py

Responsibilities

Handles data persistence

Abstracts database or storage logic

Prevents services from accessing data source directly

----

### Model Layer (models/)

Scope: Data representation

Files

employee.py

Responsibilities

Defines data structures

Represents domain entities

Acts as data contracts between layers

---

### Decorators Layer (decorators/)

Scope: Cross-cutting concerns

Files

exception_handler.py

request_logger.py

jwt_required.py (auth-specific, not detailed here)

Responsibilities

Centralized exception handling

Request/response logging

Reusable logic applied across controllers

----

### Utility Layer (utils/)

Scope: Stateless helper functions

Files

jwt_utils.py (auth-specific, excluded)

logger.py

pagination.py

Responsibilities

Common reusable utilities

Logging configuration

Pagination helpers

No dependency on business logic
----

### Testing Layer (tests/)

Scope: Application validation

Structure
tests/
├── unit/
│   ├── test_auth_service.py
│   └── test_employee_service.py
│
└── integration/
    └── test_employee_auth.py

Responsibilities

Unit tests validate services in isolation

Integration tests validate request flow

Ensures regression-free development

----
'''
### Documentation (docs/)

Scope: Developer & API documentation

Files

api.md → API endpoint documentation

architecture.md → Project architecture

auth.md → Authentication flow

setup.md → Installation & run instructions


---


