from pydantic import BaseModel


class WalletResponseDTO(BaseModel):
    wallet_id: int
