"""RSA key generation shared by unit and integration tests."""

from cryptography.hazmat.primitives.asymmetric import rsa

DEFAULT_RSA_KEY_SIZE_BITS = 3072


def generate_rsa_private_key(
    key_size: int = DEFAULT_RSA_KEY_SIZE_BITS,
) -> rsa.RSAPrivateKey:
    """Generate a fresh test key; override the size for compatibility tests."""
    return rsa.generate_private_key(public_exponent=65537, key_size=key_size)
