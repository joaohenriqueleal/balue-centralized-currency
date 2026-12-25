import os

# interfaces
from app.interfaces.security.seed_generator_interface import SeedGeneratorInterface
from app.interfaces.security.seed_hasher_interface import SeedHasherInterface

# infrastructure
from app.infrastructure.security.hmac_seed_hasher import HMACSeedHasher
from app.infrastructure.security.seed_generator import SeedGenerator


class Container:

    @staticmethod
    def seed_generator() -> SeedGeneratorInterface:
        return SeedGenerator()

    @staticmethod
    def seed_hasher() -> SeedHasherInterface:
        secret_key = os.environ["SEED_HASH_SECRET_KEY"].encode("utf-8")
        return HMACSeedHasher(secret_key)
