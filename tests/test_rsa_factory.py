"""Contract tests for the shared RSA test-key factory."""

import pytest
from _rsa import DEFAULT_RSA_KEY_SIZE_BITS, generate_rsa_private_key

pytestmark = pytest.mark.unit


def test_default_key_size():
    rsa_key = generate_rsa_private_key()
    assert rsa_key.key_size == DEFAULT_RSA_KEY_SIZE_BITS
    assert rsa_key.public_key().public_numbers().e == 65537


def test_explicit_key_size():
    # Deliberately undersized to exercise the factory's override mechanism.
    assert generate_rsa_private_key(key_size=1024).key_size == 1024


def test_each_call_creates_a_distinct_key():
    rsa_key = generate_rsa_private_key()
    other = generate_rsa_private_key()
    assert other.public_key().public_numbers() != rsa_key.public_key().public_numbers()
