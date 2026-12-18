import hashlib
import hmac
import secrets


def generate_device_credential() -> str:
    return secrets.token_urlsafe(32)


def hash_device_credential(credential: str) -> str:
    return hashlib.sha256(credential.encode()).hexdigest()


def verify_device_credential(credential, credential_hash: str) -> bool:
    generated_hash = hash_device_credential(credential)
    return hmac.compare_digest(generated_hash, credential_hash)
