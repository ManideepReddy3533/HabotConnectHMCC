from flask import Blueprint, request, jsonify
from services.employee_service import EmployeeService
from decorators.jwt_required import jwt_required
from decorators.exception_handler import handle_exceptions
from decorators.request_logger import log_request
from utils.pagination import paginate

employee_bp = Blueprint("employees", __name__)
service = EmployeeService()


@employee_bp.route("/api/employees/bulk", methods=["POST"])
@jwt_required
@log_request
@handle_exceptions
def bulk_create_employees():
    employees = service.bulk_create_employees(request.json)
    return jsonify([e.to_dict() for e in employees]), 201

@employee_bp.route("/api/employees/", methods=["POST"])
@jwt_required
@log_request
@handle_exceptions
def create_employee():
    emp = service.create_employee(request.json)
    return jsonify(emp.to_dict()), 201



@employee_bp.route("/api/employees/", methods=["GET"])
@jwt_required
def list_employees():
    filters = request.args.to_dict()
    page = int(filters.pop("page", 1))
    employees = service.list_employees(filters)
    paginated = paginate(employees, page)
    return jsonify([e.to_dict() for e in paginated])

@employee_bp.route("/api/employees/<int:emp_id>/", methods=["GET"])
@jwt_required
@log_request
@handle_exceptions
def get_employee(emp_id):
    emp = service.get_employee(emp_id)
    return jsonify(emp.to_dict())

@employee_bp.route("/api/employees/<int:emp_id>/", methods=["PUT"])
@jwt_required
@log_request
@handle_exceptions
def update_employee(emp_id):
    emp = service.update_employee(emp_id, request.json)
    return jsonify(emp.to_dict())

@employee_bp.route("/api/employees/<int:emp_id>/", methods=["DELETE"])
@jwt_required
@log_request
@handle_exceptions
def delete_employee(emp_id):
    service.delete_employee(emp_id)
    return "", 204
