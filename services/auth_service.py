from utils.jwt_utils import generate_token

class AuthService:
    def login(self, username):
        return generate_token({"user": username})
