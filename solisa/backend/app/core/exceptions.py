from fastapi import Request
from fastapi.responses import JSONResponse


class AppError(Exception):
    code: str = "INTERNAL_ERROR"
    status_code: int = 500
    message: str = "Une erreur interne est survenue."

    def __init__(self, message: str | None = None, details: dict | None = None) -> None:
        self.message = message or self.message
        self.details = details
        super().__init__(self.message)


class InvalidPhoneNumber(AppError):
    code = "INVALID_PHONE_NUMBER"
    status_code = 400
    message = "Le numéro de téléphone est invalide."


class TooManyOtpRequests(AppError):
    code = "TOO_MANY_OTP_REQUESTS"
    status_code = 429
    message = "Trop de demandes de code. Réessayez plus tard."


class InvalidOtp(AppError):
    code = "INVALID_OTP"
    status_code = 400
    message = "Le code saisi est invalide."


class OtpExpired(AppError):
    code = "OTP_EXPIRED"
    status_code = 400
    message = "Le code a expiré. Demandez un nouveau code."


class UserBlocked(AppError):
    code = "USER_BLOCKED"
    status_code = 403
    message = "Ce compte est bloqué."


class InvalidRefreshToken(AppError):
    code = "INVALID_REFRESH_TOKEN"
    status_code = 401
    message = "La session a expiré, veuillez vous reconnecter."


class NotAuthenticated(AppError):
    code = "NOT_AUTHENTICATED"
    status_code = 401
    message = "Authentification requise."


class Forbidden(AppError):
    code = "FORBIDDEN"
    status_code = 403
    message = "Action non autorisée."


def _error_body(request: Request, error: AppError) -> dict:
    request_id = getattr(request.state, "request_id", None)
    return {
        "error": {
            "code": error.code,
            "message": error.message,
            "details": error.details,
            "request_id": request_id,
        }
    }


async def app_error_handler(request: Request, exc: AppError) -> JSONResponse:
    return JSONResponse(status_code=exc.status_code, content=_error_body(request, exc))
