import secrets


def generate_seed_hash_secret_key() -> str:
    return secrets.token_hex(32)


print(generate_seed_hash_secret_key())
