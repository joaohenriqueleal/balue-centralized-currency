import string

# exceptions
from app.domains.value_objects.seed.exceptions import SeedTooShortError
from app.domains.value_objects.seed.exceptions import SeedTooLongError
from app.domains.value_objects.seed.exceptions import SeedInvalidError
from app.domains.value_objects.seed.exceptions import SeedEmptyError

# constants
from app.domains.value_objects.seed.constants import MAX_SEED_LENGTH
from app.domains.value_objects.seed.constants import MIN_SEED_LENGTH


class Seed:
    ALLOWED_CHARACTERS = string.ascii_lowercase + string.digits

    def __init__(self, seed: str) -> None:
        self.__seed: str = self.__validate(seed)

    @staticmethod
    def sanitize_seed(seed: str) -> str:
        return seed.replace(' ', '').lower()

    @staticmethod
    def is_seed_format_valid(seed: str) -> bool:
        return all(char in Seed.ALLOWED_CHARACTERS for char in seed)

    def __validate(self, seed: str) -> str:
        sanitized_seed: str = self.sanitize_seed(seed)
        if not sanitized_seed:
            raise SeedEmptyError("seed_cannot_be_empty")

        if len(sanitized_seed) < MIN_SEED_LENGTH:
            raise SeedTooShortError("seed_too_short")

        if len(sanitized_seed) > MAX_SEED_LENGTH:
            raise SeedTooLongError("seed_too_long")

        if not self.is_seed_format_valid(seed):
            raise SeedInvalidError("seed_invalid")

        return sanitized_seed

    @property
    def value(self) -> str:
        return self.__seed
