from typing import Optional


class ApiException(Exception):
    status_code = 500
    message = ''

    def __init__(self, message: Optional[str] = None ) -> None:
        if message:
            self.message = message
        super().__init__(message)

class DuplicateException(ApiException):
    status_code = 409
    message="Items with id already exists"

class NotFoundException(ApiException):
    status_code = 404
    message = "Item not found"