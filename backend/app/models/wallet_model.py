from app.extensions import db

# constants
from app.domains.value_objects.hashed_seed.constants import MAX_HASHED_SEED_LENGTH


class WalletModel(db.Model):
    __tablename__ = "wallets"

    id = db.Column(db.Integer, primary_key=True)

    hashed_seed = db.Column(
        db.String(MAX_HASHED_SEED_LENGTH),
        nullable=False
    )
