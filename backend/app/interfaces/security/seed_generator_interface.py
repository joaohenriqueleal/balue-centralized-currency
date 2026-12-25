from abc import ABC, abstractmethod

# value objects
from app.domains.value_objects.seed.value_object import Seed


class SeedGeneratorInterface(ABC):

    @abstractmethod
    def generate(self) -> Seed:
        pass
