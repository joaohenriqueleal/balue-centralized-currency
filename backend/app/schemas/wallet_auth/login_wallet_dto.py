from pydantic import BaseModel


class LoginWalletDTO(BaseModel):
    seed: str
