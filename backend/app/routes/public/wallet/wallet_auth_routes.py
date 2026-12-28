from flask import Blueprint, jsonify, request
from pydantic import ValidationError

# jwt
from app.infrastructure.auth.jwt_handler import generate_access_token
from flask_jwt_extended import get_jwt_identity
from flask_jwt_extended import jwt_required

# context, config and extensions
from app.container import Container
from app.extensions import limiter

# repositories
from app.repositories.wallet.repository import WalletRepository

# services
from app.services.wallet_auth.service import WalletAuthService

# services exceptions
from app.services.wallet_auth.exceptions import *

# dtos
from app.schemas.responses.validation_error_response_dto import ValidationErrorResponseDTO
from app.schemas.responses.refresh_routes_response_dto import RefreshRoutesResponseDTO
from app.schemas.responses.error_response_dto import ErrorResponseDTO
from app.schemas.wallet_auth.create_wallet_dto import CreateWalletDTO
from app.schemas.wallet_auth.login_wallet_dto import LoginWalletDTO


# blueprint
wallet_auth_bp = Blueprint("wallet-auth", __name__, url_prefix="/wallet-auth")

# dependencies
wallet_repository = WalletRepository()
wallet_auth_service: WalletAuthService = WalletAuthService(
    wallet_repository=wallet_repository,
    seed_hasher=Container.seed_hasher()
)


@wallet_auth_bp.post("/create/")
@limiter.limit("10 per day")
def create():
    data = request.get_json(silent=True) or {}

    try:
        dto = CreateWalletDTO(**data)
    except ValidationError as error:
        return jsonify(
            ValidationErrorResponseDTO(
                error="validation_error",
                details=error.errors()
            ).model_dump()
        ), 422

    try:
        response_dto = wallet_auth_service.create_wallet(dto=dto)
    except WalletAlreadyExistsError as e:
        return jsonify(
            ErrorResponseDTO(
                error=str(e)
            ).model_dump()
        ), 409

    except WalletNotFoundError as e:
        return jsonify(
            ErrorResponseDTO(
                error=str(e)
            ).model_dump()
        ), 404

    except WalletAuthUnprocessibleDatas as error:
        return jsonify(
            ErrorResponseDTO(
                error=str(error)
            ).model_dump()
        ), 422

    except WalletAuthServiceError:
        return jsonify(
            ErrorResponseDTO(
                error="internal_server_error"
            ).model_dump()
        ), 500

    return jsonify(response_dto.model_dump(mode="json")), 201

@wallet_auth_bp.post("/login/")
@limiter.limit("10 per minute")
def login():
    data = request.get_json(silent=True) or {}

    try:
        dto = LoginWalletDTO(**data)
    except ValidationError as error:
        return jsonify(
            ValidationErrorResponseDTO(
                error="validation_error",
                details=error.errors()
            ).model_dump()
        ), 422

    try:
        response_dto = wallet_auth_service.login_wallet(dto=dto)
    except WalletAuthUnauthorizedError as e:
        return jsonify(
            ErrorResponseDTO(
                error=str(e)
            ).model_dump()
        ), 401

    except WalletAuthServiceError:
        return jsonify(
            ErrorResponseDTO(
                error="internal_server_error"
            ).model_dump()
        ), 500

    return jsonify(response_dto.model_dump(mode="json")), 200

@wallet_auth_bp.post("/refresh/")
@jwt_required(refresh=True)
@limiter.limit("3 per minute")
def refresh():
    user_id = int(get_jwt_identity())

    access_token = generate_access_token(
        principal_id=user_id,
    )

    return RefreshRoutesResponseDTO(
        access_token=access_token
    ).model_dump(mode="json"), 200
