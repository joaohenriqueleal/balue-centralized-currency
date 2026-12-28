from abc import ABC, abstractmethod

# value objects
from app.domains.value_objects.hashed_seed.value_object import HashedSeed
from app.domains.value_objects.seed.value_object import Seed


class SeedHasherInterface(ABC):

    @abstractmethod
    def verify(self, seed: Seed, hashed_seed: HashedSeed) -> bool:
        pass

    @abstractmethod
    def hash(self, seed: Seed) -> HashedSeed:
        pass
