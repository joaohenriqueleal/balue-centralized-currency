import hashlib
import hmac

# value objects
from app.domains.value_objects.hashed_seed.value_object import HashedSeed
from app.domains.value_objects.seed.value_object import Seed

# interfaces
from app.interfaces.security.seed_hasher_interface import SeedHasherInterface


class HMACSeedHasher(SeedHasherInterface):

    def __init__(self, secret_key: bytes) -> None:
        self.__secret_key = secret_key

    def hash(self, seed: Seed) -> HashedSeed:
        hashed_seed = hmac.new(
            self.__secret_key,
            seed.value.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()

        return HashedSeed(hashed_seed)

    def verify(self, seed: Seed, hashed_seed: HashedSeed) -> bool:
        generated_hash = self.hash(seed)

        return hmac.compare_digest(
            generated_hash.value,
            hashed_seed.value
        )
