from abc import ABC, abstractmethod

# values obejcts, entities and models
from app.domains.value_objects.seed.value_object import Seed
from app.domains.entities.wallet.entity import Wallet
from app.models.wallet_model import WalletModel


class WalletRepositoryInterface(ABC):

    @abstractmethod
    def __model_to_domain(self, model: WalletModel) -> Wallet:
        pass

    @abstractmethod
    def find_by_id(self, wallet_id: int) -> Wallet | None:
        pass

    @abstractmethod
    def find_by_seed(self, seed: Seed) -> Wallet | None:
        pass

    @abstractmethod
    def exists_by_seed(self, seed: Seed) -> bool:
        pass

    # @abstractmethod
    # def update(self, wallet: Wallet) -> Wallet:
    #     pass

    @abstractmethod
    def save(self, wallet: Wallet) -> Wallet:
        pass
