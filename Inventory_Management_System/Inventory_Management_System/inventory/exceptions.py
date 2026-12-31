from rest_framework.views import exception_handler


def custom_exception_handler(exc, context):

    response = exception_handler(exc, context)

    if response is not None:

        errors = response.data

        messages = {
            400: "Validation failed.",
            401: "Authentication required.",
            403: "Permission denied.",
            404: "Requested resource not found.",
            405: "Method not allowed.",
            415: "Unsupported media type.",
            429: "Too many requests."
        }

        response.data = {
            "status": "error",
            "status_code": response.status_code,
            "message": messages.get(
                response.status_code,
                "Request failed."
            ),
            "errors": errors
        }

    return response