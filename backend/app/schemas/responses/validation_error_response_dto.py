from typing import Any

from app.schemas.responses.error_response_dto import ErrorResponseDTO


class ValidationErrorResponseDTO(ErrorResponseDTO):
    details: list[dict[str, Any]]
