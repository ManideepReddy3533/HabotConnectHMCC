
from functools import wraps
from flask import jsonify
from werkzeug.exceptions import BadRequest
from utils.logger import setup_logger

logger = setup_logger("exception")

def handle_exceptions(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)

        except BadRequest:
            return jsonify({"error": "Invalid JSON payload"}), 400

        except ValueError as e:
            message = str(e).lower()

            if "not found" in message:
                return jsonify({"error": str(e)}), 404

            return jsonify({"error": str(e)}), 400

        except Exception as e:
            logger.exception(e)
            return jsonify({"error": "Internal Server Error"}), 500

    return wrapper
