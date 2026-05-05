from __future__ import annotations


class BaseCustomException(Exception):
    status_code = 400
    error_type = "base_error"

    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


class CustomExceptionA(BaseCustomException):
    status_code = 409
    error_type = "custom_exception_a"


class CustomExceptionB(BaseCustomException):
    status_code = 404
    error_type = "custom_exception_b"
