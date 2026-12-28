from flask_jwt_extended import create_access_token, create_refresh_token
from datetime import timedelta


def generate_access_token(principal_id: int):
    return create_access_token(
        expires_delta=timedelta(minutes=15),
        identity=str(principal_id),
    )

def generate_refresh_token(principal_id: int):
    return create_refresh_token(
        expires_delta=timedelta(days=7),
        identity=str(principal_id),
    )
