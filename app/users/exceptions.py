from app.core.exceptions import ConflictException, NotFoundException


class EmailAlreadyExists(ConflictException):
    code = "email_already_exists"
    message = "This email is already registered"


class PhoneNumberAlreadyExists(ConflictException):
    code = "phone_number_already_exists"
    message = "This phone number is already registered"


class UserNotFound(NotFoundException):
    code = "user_not_found"
    message = "User not found"
