# exceptions
from app.domains.value_objects.hashed_seed.exceptions import HashedSeedTooLongError
from app.domains.value_objects.hashed_seed.exceptions import HashedSeedEmptyError

# constants
from app.domains.value_objects.hashed_seed.constants import MAX_HASHED_SEED_LENGTH


class HashedSeed:

    def __init__(self, hashed_seed: str) -> None:
        self.__hashed_seed: str = self.__validate(hashed_seed)

    @staticmethod
    def sanitize_hashed_seed(hashed_seed: str) -> str:
        return hashed_seed.strip()

    def __validate(self, hashed_seed: str) -> str:
        sanitized_hashed_seed: str = self.sanitize_hashed_seed(hashed_seed)

        if not sanitized_hashed_seed:
            raise HashedSeedEmptyError("hashed_seed_cannot_be_empty")

        if len(sanitized_hashed_seed) != MAX_HASHED_SEED_LENGTH:
            raise HashedSeedTooLongError("hashed_seed_too_long")

        return sanitized_hashed_seed

    @property
    def value(self) -> str:
        return self.__hashed_seed
