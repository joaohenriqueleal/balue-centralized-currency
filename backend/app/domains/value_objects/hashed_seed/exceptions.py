class HashedSeedError(Exception):
    pass


class HashedSeedTooLongError(HashedSeedError):
    pass

class HashedSeedEmptyError(HashedSeedError):
    pass
