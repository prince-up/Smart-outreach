from fastapi import HTTPException, status
import logging

logger = logging.getLogger(__name__)

class APIException(HTTPException):
    """Base API exception"""
    def __init__(self, status_code: int, message: str, detail: str = None):
        super().__init__(status_code=status_code, detail=detail or message)
        self.message = message
        logger.error(f"API Error ({status_code}): {message}")


class NotFoundError(APIException):
    def __init__(self, message: str = "Resource not found"):
        super().__init__(status.HTTP_404_NOT_FOUND, message)


class UnauthorizedError(APIException):
    def __init__(self, message: str = "Unauthorized access"):
        super().__init__(status.HTTP_401_UNAUTHORIZED, message)


class BadRequestError(APIException):
    def __init__(self, message: str = "Bad request"):
        super().__init__(status.HTTP_400_BAD_REQUEST, message)


class ConflictError(APIException):
    def __init__(self, message: str = "Resource already exists"):
        super().__init__(status.HTTP_409_CONFLICT, message)


class ServerError(APIException):
    def __init__(self, message: str = "Internal server error"):
        super().__init__(status.HTTP_500_INTERNAL_SERVER_ERROR, message)


def handle_database_error(error: Exception) -> APIException:
    """Convert database errors to API exceptions"""
    error_str = str(error).lower()
    
    if "duplicate" in error_str:
        return ConflictError("This resource already exists")
    elif "not found" in error_str:
        return NotFoundError()
    else:
        return ServerError(f"Database error: {str(error)}")
