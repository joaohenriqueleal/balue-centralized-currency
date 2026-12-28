import secrets


def generate_jwt_secret_key() -> str:
    return secrets.token_urlsafe(64)


print(generate_jwt_secret_key())
