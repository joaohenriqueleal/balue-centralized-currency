from pydantic import BaseModel


class RefreshRoutesResponseDTO(BaseModel):
    access_token: str
