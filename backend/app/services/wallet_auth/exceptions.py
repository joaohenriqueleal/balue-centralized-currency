class WalletAuthServiceError(Exception):
    pass


class WalletAuthUnprocessibleDatas(WalletAuthServiceError):
    pass

class WalletAuthUnauthorizedError(WalletAuthServiceError):
    pass

class WalletAlreadyExistsError(WalletAuthServiceError):
    pass

class WalletAuthInternalError(WalletAuthServiceError):
    pass

class WalletNotFoundError(WalletAuthServiceError):
    pass
