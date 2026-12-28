# interfaces
from app.interfaces.repositories.wallet_reposiotry_interface import WalletRepositoryInterface
from app.interfaces.security.seed_hasher_interface import SeedHasherInterface

# jwt handlers
from app.infrastructure.auth.jwt_handler import generate_refresh_token
from app.infrastructure.auth.jwt_handler import generate_access_token

# value objects
from app.domains.value_objects.hashed_seed.value_object import HashedSeed
from app.domains.value_objects.seed.value_object import Seed

# internal schemas
from app.services.wallet_auth.schemas import WalletValueObjects

# entities
from app.domains.entities.wallet.entity import Wallet

# dtos
from app.schemas.wallet_auth.login_wallet_response_dto import LoginWalletResponseDTO
from app.schemas.wallet_auth.create_wallet_dto import CreateWalletDTO
from app.schemas.wallet.wallet_response_dto import WalletResponseDTO
from app.schemas.wallet_auth.login_wallet_dto import LoginWalletDTO

# value objects exceptions
from app.domains.value_objects.seed.exceptions import SeedError

# repositories exceptions
from app.repositories.wallet.exceptions import WalletRepositoryError

# services exceptions
from app.services.wallet_auth.exceptions import *


class WalletAuthService:

    def __init__(self, wallet_repository: WalletRepositoryInterface, seed_hasher: SeedHasherInterface) -> None:
        self.wallet_repository: WalletRepositoryInterface = wallet_repository
        self.seed_hasher: SeedHasherInterface = seed_hasher

    def _build_wallet_value_objects(self, dto: CreateWalletDTO | LoginWalletDTO) -> WalletValueObjects:
        try:
            seed: Seed = Seed(dto.seed)
        except (SeedError) as e:
            raise WalletAuthUnprocessibleDatas(str(e)) from e

        return WalletValueObjects(
            seed=seed
        )

    def _find_wallet_by_hashed_seed(self, hashed_seed: HashedSeed) -> Wallet:
        try:
            wallet = self.wallet_repository.find_by_hashed_seed(hashed_seed)
        except WalletRepositoryError as e:
            raise WalletAuthInternalError(str(e)) from e

        if wallet is None:
            raise WalletNotFoundError("wallet_not_found")

        return wallet

    def _wallet_exists_by_hashed_seed(self, hashed_seed: HashedSeed) -> bool:
        try:
            return self.wallet_repository.exists_by_hashed_seed(hashed_seed)
        except WalletRepositoryError as e:
            raise WalletAuthInternalError(str(e)) from e

    def _build_login_response(self, wallet: Wallet) -> LoginWalletResponseDTO:
        return LoginWalletResponseDTO(
            refresh_token=generate_refresh_token(wallet.wallet_id.value),
            access_token=generate_access_token(wallet.wallet_id.value),
            wallet=WalletResponseDTO(
                wallet_id=wallet.wallet_id.value
            )
        )

    def create_wallet(self, dto: CreateWalletDTO) -> LoginWalletResponseDTO:
        value_objects: WalletValueObjects = self._build_wallet_value_objects(dto)
        hashed_seed = self.seed_hasher.hash(value_objects.seed)

        if self._wallet_exists_by_hashed_seed(hashed_seed):
            raise WalletAlreadyExistsError("wallet_already_exists")

        wallet: Wallet = self.wallet_repository.save(Wallet(
            hashed_seed=hashed_seed
        ))

        return self._build_login_response(wallet)

    def login_wallet(self, dto: LoginWalletDTO) -> LoginWalletResponseDTO:
        value_objects: WalletValueObjects = self._build_wallet_value_objects(dto)
        hashed_seed = self.seed_hasher.hash(value_objects.seed)

        wallet: Wallet = self._find_wallet_by_hashed_seed(hashed_seed)
        if not self.seed_hasher.verify(value_objects.seed, wallet.hashed_seed):
            raise WalletAuthUnauthorizedError("unauthorized")

        return self._build_login_response(wallet)
