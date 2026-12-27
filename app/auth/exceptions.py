from app.core.exceptions import UnauthorizedException


class InvalidCredentials(UnauthorizedException):
    code = "invalid_credentials"
    message = "Wrong email or password"


class InvalidToken(UnauthorizedException):
    code = "invalid_token"
    message = "Your session is invalid or has expired, please log in again"
