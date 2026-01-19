import jwt
from datetime import datetime, timedelta
from config import Config

def generate_token(payload: dict):
    payload["exp"] = datetime.utcnow() + timedelta(
        minutes=Config.TOKEN_EXPIRE_MINUTES
    )
    return jwt.encode(payload, Config.JWT_SECRET, algorithm="HS256")

def decode_token(token: str):
    return jwt.decode(token, Config.JWT_SECRET, algorithms=["HS256"])
