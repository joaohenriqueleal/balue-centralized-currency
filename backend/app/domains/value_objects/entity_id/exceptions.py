class EntityIdError(Exception):
    pass


class EntityIdTooSmallError(EntityIdError):
    pass

class EntityIdEmptyError(EntityIdError):
    pass
