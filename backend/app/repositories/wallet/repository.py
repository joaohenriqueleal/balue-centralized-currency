from app.extensions import db

# interfaces
from app.interfaces.repositories.wallet_reposiotry_interface import WalletRepositoryInterface

# values obejcts
from app.domains.value_objects.hashed_seed.value_object import HashedSeed
from app.domains.value_objects.entity_id.value_object import EntityId

# repository exceptions
from app.repositories.wallet.exceptions import *

# entities and models
from app.domains.entities.wallet.entity import Wallet
from app.models.wallet_model import WalletModel


class WalletRepository(WalletRepositoryInterface):

    def _model_to_domain(self, model: WalletModel) -> Wallet:
        try:
            return Wallet(
                hashed_seed=HashedSeed(model.hashed_seed),
                wallet_id=EntityId(model.id),
            )
        except Exception as e:
            raise WalletModelToDomainError(str(e)) from e

    def find_by_id(self, wallet_id: int) -> Wallet | None:
        try:
            model = db.session.get(WalletModel, wallet_id)
            if model is None:
                return None

            return self._model_to_domain(model)
        except Exception as e:
            raise FindWalletByIdError(str(e)) from e

    def find_by_hashed_seed(self, hashed_seed: HashedSeed) -> Wallet | None:
        try:
            model = WalletModel.query.filter_by(hashed_seed=hashed_seed.value).first()
            if model is None:
                return None

            return self._model_to_domain(model)
        except Exception as e:
            raise FindWalletByHashedSeedError(str(e)) from e

    def exists_by_hashed_seed(self, hashed_seed: HashedSeed) -> bool:
        try:
            return WalletModel.query.filter_by(hashed_seed=hashed_seed.value).first() is not None
        except Exception as e:
            raise WalletExistsByHashedSeedError(str(e))

    # def update(self, wallet: Wallet) -> Wallet:
    #     pass

    def save(self, wallet: Wallet) -> Wallet:
        try:
            model = WalletModel(
                hashed_seed=wallet.hashed_seed.value
            )

            db.session.add(model)
            db.session.flush()
            db.session.commit()

            return self._model_to_domain(model)
        except Exception as e:
            db.session.rollback()
            raise SaveWalletError(str(e)) from e
