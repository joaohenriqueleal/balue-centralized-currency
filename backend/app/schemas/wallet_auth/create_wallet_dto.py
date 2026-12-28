from pydantic import BaseModel


class CreateWalletDTO(BaseModel):
    seed: str
