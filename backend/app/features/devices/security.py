import hashlib
import hmac
import secrets

from app.features.auth.security import decode_access_token
import uuid


def generate_device_credential() -> str:
    return secrets.token_urlsafe(32)


def hash_device_credential(credential: str) -> str:
    return hashlib.sha256(credential.encode()).hexdigest()


def verify_device_credential(credential, credential_hash: str) -> bool:
    generated_hash = hash_device_credential(credential)
    return hmac.compare_digest(generated_hash, credential_hash)


def decode_device_token(token: str) -> tuple[uuid.UUID, uuid.UUID]:
    payload = decode_access_token(token)

    if payload.get("type") != "device":
        raise ValueError("Invalid token type.")

    try:
        device_id = uuid.UUID(payload["sub"])
        user_id = uuid.UUID(payload["user_id"])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError("Invalid device token payload.") from exc

    return device_id, user_id
