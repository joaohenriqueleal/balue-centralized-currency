from dataclasses import dataclass

# value object
from app.domains.value_objects.seed.value_object import Seed


@dataclass
class WalletValueObjects:
    seed: Seed
