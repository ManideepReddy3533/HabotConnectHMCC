from functools import wraps
from flask import request
from utils.logger import setup_logger

logger = setup_logger("request")

def log_request(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        logger.info(
            f"{request.method} {request.path} | "
            f"IP: {request.remote_addr}"
        )
        return func(*args, **kwargs)
    return wrapper
