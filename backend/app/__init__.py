from dotenv import load_dotenv

load_dotenv()

from flask_migrate import Migrate
from flask_cors import CORS
from flask import Flask

from app.extensions import limiter
from app.extensions import jwt
from app.extensions import db
from app.config import Config


def create_app():
    app = Flask(__name__)
    CORS(app)

    # config
    app.config.from_object(Config)
    app.json.ensure_ascii = False

    # inits
    db.init_app(app)
    migrate = Migrate()
    jwt.init_app(app=app)
    limiter.init_app(app=app)
    migrate.init_app(app=app, db=db)

    # registering blueprints
    app.register_blueprint(wallet_auth_bp)

    return app


# models
from app.models.wallet_model import WalletModel

# public routes
from app.routes.public.wallet.wallet_auth_routes import wallet_auth_bp
