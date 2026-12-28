from pydantic import BaseModel

from app.schemas.wallet.wallet_response_dto import WalletResponseDTO


class LoginWalletResponseDTO(BaseModel):
    wallet: WalletResponseDTO
    refresh_token: str
    access_token: str
