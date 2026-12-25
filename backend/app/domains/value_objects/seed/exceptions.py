class SeedError(Exception):
    pass


class SeedTooShortError(SeedError):
    pass

class SeedTooLongError(SeedError):
    pass

class SeedInvalidError(SeedError):
    pass

class SeedEmptyError(SeedError):
    pass
