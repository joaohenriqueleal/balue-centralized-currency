class WalletRepositoryError(Exception):
    pass


class WalletModelToDomainError(WalletRepositoryError):
    pass

class WalletExistsByHashedSeedError(WalletRepositoryError):
    pass

class FindWalletByHashedSeedError(WalletRepositoryError):
    pass

# class UpdateWalletError(WalletModelToDomainError):
#     pass

class FindWalletByIdError(WalletRepositoryError):
    pass

class SaveWalletError(WalletRepositoryError):
    pass
