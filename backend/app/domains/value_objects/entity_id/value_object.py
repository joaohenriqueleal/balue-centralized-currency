# constants
from app.domains.value_objects.entity_id.constants import MIN_ID

# exceptions
from app.domains.value_objects.entity_id.exceptions import EntityIdTooSmallError
from app.domains.value_objects.entity_id.exceptions import EntityIdEmptyError


class EntityId:

    def __init__(self,  entity_id: int) -> None:
        self.__validate(entity_id)

        self.__entity_id: int = entity_id

    def __validate(self, entity_id: int) -> None:
        if entity_id is None:
            raise EntityIdEmptyError("entity_id_cannot_be_empty")

        if entity_id < MIN_ID:
            raise EntityIdTooSmallError("entity_id_too_small")

    @property
    def value(self) -> int:
        return self.__entity_id
