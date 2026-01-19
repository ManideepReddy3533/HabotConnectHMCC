# Employee Management REST API

A RESTful backend application built with Flask to manage employees.  
The project implements CRUD operations, JWT authentication, validation, filtering, pagination, and full test coverage.

---

## Features
- Employee CRUD APIs  (Create, Read, Update, Delete)
- JWT-based authentication
- Input validation and proper HTTP status codes
- Filtering by department and role
- Pagination support
- Unit and integration tests using pytest

---

## Tech Stack
- Python 3.12
- Flask
- JWT (PyJWT)
- Pytest

---

## Project Structure
controller/ # API routes
services/ # Business logic
repository/ # Data access layer
models/ # Domain models
decorators/ # Auth, logging, exception handling
utils/ # Utilities (JWT, pagination, logging)
tests/ # Unit & integration tests
docs/ # Detailed documentation
app.py # Application entry point
config.py # Application configuration
requirements.txt # Python dependencies
.env # Environment variables (ignored in git)

## Documentation
- Setup: `docs/setup.md`
- Authentication: `docs/auth.md`
- API Reference: `docs/api.md`
- Architecture: `docs/architecture.md`

---

## Configuration
Application configuration is handled via:
- `config.py`
- Environment variables defined in `.env`

Sensitive files like `.env` are excluded using `.gitignore`.

---

## Running the Project  
```bash
python3 app.py


---
```
## server starts at

   - http://127.0.0.1:5000

'''


---
## Running Tests
  - pytest -v






