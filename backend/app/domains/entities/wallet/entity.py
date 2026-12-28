# value objects
from app.domains.value_objects.hashed_seed.value_object import HashedSeed
from app.domains.value_objects.entity_id.value_object import EntityId


class Wallet:

    def __init__(self, hashed_seed: HashedSeed, wallet_id: EntityId | None = None) -> None:
        self.__hashed_seed: HashedSeed | None = hashed_seed
        self.__wallet_id: int = wallet_id

        self.__validate()

    def __validate(self) -> None:
        pass

    @property
    def hashed_seed(self) -> HashedSeed:
        return self.__hashed_seed

    @property
    def wallet_id(self) -> EntityId:
        return self.__wallet_id
