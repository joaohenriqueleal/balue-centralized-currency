class WalletRepositoryError(Exception):
    pass


class WalletModelToDomainError(WalletRepositoryError):
    pass

class WalletExistsBySeedError(WalletRepositoryError):
    pass

class FindWalletBySeedError(WalletRepositoryError):
    pass

# class UpdateWalletError(WalletModelToDomainError):
#     pass

class FindWalletByIdError(WalletRepositoryError):
    pass

class SaveWalletError(WalletRepositoryError):
    pass
