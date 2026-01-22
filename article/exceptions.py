from rest_framework import status
from rest_framework.exceptions import NotFound, ValidationError
from rest_framework.response import Response
from rest_framework.views import exception_handler


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if response is None:
        return Response(
            {
                "error": {
                    "code": 500,
                    "message": "Internal server error"
                }
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

    if isinstance(exc, NotFound):
        return Response(
            {
                "error": {
                    "code": 404,
                    "message": "Студент с таким id не найден"
                }
            },
            status=status.HTTP_404_NOT_FOUND,
        )

    if isinstance(exc, ValidationError):
        return Response(
            {
                "error": {
                    "code": 400,
                    "message": "Невалидные данные",
                    "details": response.data,
                }
            },
            status=status.HTTP_400_BAD_REQUEST,
        )

    return Response(
        {
            "error": {
                "code": response.status_code,
                "message": response.data,
            }
        },
        status=response.status_code,
    )
