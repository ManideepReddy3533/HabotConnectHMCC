from services.auth_service import AuthService

def test_login_returns_token():
    service = AuthService()
    token = service.login("testuser")

    assert token is not None
    assert isinstance(token, str)
