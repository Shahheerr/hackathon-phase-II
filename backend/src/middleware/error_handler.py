"""
Error handling middleware for consistent error responses in the application.
"""
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from typing import Union
import logging
import traceback


class ErrorHandlerMiddleware:
    """
    Middleware class for handling errors and providing consistent error responses.
    """

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)

        request = Request(scope)
        response = None

        try:
            response = await self.app(scope, receive, send)
        except RequestValidationError as e:
            response = self.validation_error_handler(request, e)
        except StarletteHTTPException as e:
            response = self.http_exception_handler(request, e)
        except Exception as e:
            response = self.general_exception_handler(request, e)

        return response

    def validation_error_handler(self, request: Request, exc: RequestValidationError):
        """
        Handle request validation errors.

        Args:
            request: FastAPI request object
            exc: RequestValidationError object

        Returns:
            JSONResponse with validation error details
        """
        logging.error(f"Validation error: {exc}")

        error_details = []
        for error in exc.errors():
            error_details.append({
                "loc": error["loc"],
                "msg": error["msg"],
                "type": error["type"]
            })

        return JSONResponse(
            status_code=422,
            content={
                "error": {
                    "type": "validation_error",
                    "message": "Validation failed",
                    "details": error_details
                }
            }
        )

    def http_exception_handler(self, request: Request, exc: StarletteHTTPException):
        """
        Handle HTTP exceptions.

        Args:
            request: FastAPI request object
            exc: HTTPException object

        Returns:
            JSONResponse with HTTP error details
        """
        logging.error(f"HTTP exception: {exc.status_code} - {exc.detail}")

        return JSONResponse(
            status_code=exc.status_code,
            content={
                "error": {
                    "type": "http_error",
                    "status_code": exc.status_code,
                    "message": exc.detail
                }
            }
        )

    def general_exception_handler(self, request: Request, exc: Exception):
        """
        Handle general exceptions.

        Args:
            request: FastAPI request object
            exc: Exception object

        Returns:
            JSONResponse with general error details
        """
        logging.error(f"General exception: {str(exc)}")
        logging.error(traceback.format_exc())

        # In production, you might want to hide the actual error message
        return JSONResponse(
            status_code=500,
            content={
                "error": {
                    "type": "internal_error",
                    "message": "An internal server error occurred"
                }
            }
        )


def add_error_handlers(app):
    """
    Add error handlers to the FastAPI application.

    Args:
        app: FastAPI application instance
    """
    # Add the middleware to the application
    app.middleware("http")(ErrorHandlerMiddleware(app).__call__)

    # Add exception handlers for specific error types
    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        return JSONResponse(
            status_code=422,
            content={
                "error": {
                    "type": "validation_error",
                    "message": "Validation failed",
                    "details": exc.errors()
                }
            }
        )

    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(request: Request, exc: StarletteHTTPException):
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "error": {
                    "type": "http_error",
                    "status_code": exc.status_code,
                    "message": exc.detail
                }
            }
        )

    @app.exception_handler(Exception)
    async def general_exception_handler(request: Request, exc: Exception):
        logging.error(f"Unhandled exception: {str(exc)}")
        logging.error(traceback.format_exc())

        return JSONResponse(
            status_code=500,
            content={
                "error": {
                    "type": "internal_error",
                    "message": "An internal server error occurred"
                }
            }
        )

    return app