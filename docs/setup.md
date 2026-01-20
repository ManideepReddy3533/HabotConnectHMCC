# Project Setup & Execution Guide

This document explains how to set up and run the Employee Management API locally.

---

## Prerequisites

Ensure the following are installed on your system:

- Python 3.12 or higher
- pip (Python package manager)
- Git

---

## Step 1: Clone the Repository

Clone the project from GitHub and navigate into the project directory.

```bash
git clone <repository-url>
cd HMDCC_Project
Step 2: Create and Activate Virtual Environment
It is recommended to use a virtual environment to isolate dependencies.

Create virtual environment

python -m venv HMDCC
Activate virtual environment
Linux / macOS:


source HMDCC/bin/activate




HMDCC\Scripts\activate
Step 3: Install Dependencies
All required dependencies are listed in requirements.txt.


pip install -r requirements.txt
Step 4: Environment Configuration
Create a .env file in the project root directory.

Example .env file:


APP_ENV=development
SECRET_KEY=supersecretkey
JWT_SECRET=jwtsecretkey
TOKEN_EXPIRE_MINUTES=60
These environment variables are loaded by the application during startup.

Note: The .env file is ignored by Git to prevent exposing sensitive data.

Step 5: Run the Application
Start the Flask application using:


python app.py
The server will start at:


http://127.0.0.1:5000
Step 6: Verify Application Health
Once the server is running, you can verify functionality by:

Generating a JWT token

Accessing protected endpoints using Postman or curl

Step 7: Running Tests
The project includes unit and integration tests using pytest.

Run all tests using:


pytest -v
All tests should pass successfully.

Setup Summary
Virtual environment isolates dependencies

Configuration is managed via .env

Application is started using app.py

Tests ensure correctness and stability



---









