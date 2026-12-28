import secrets

# value objects
from app.domains.value_objects.hashed_seed.value_object import HashedSeed
from app.domains.value_objects.seed.value_object import Seed

# contants
from app.domains.value_objects.seed.constants import MAX_SEED_LENGTH


class SeedGenerator:
    CHARACTERS = Seed.ALLOWED_CHARACTERS

    def generate(self) -> HashedSeed:
        seed = ''.join(secrets.choice(self.CHARACTERS) for _ in range(MAX_SEED_LENGTH))
        return HashedSeed(seed)
