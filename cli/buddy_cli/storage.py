import keyring

SERVICE_NAME = "buddy-v2"


def save_user_token(token: str):
    keyring.set_password(
        SERVICE_NAME,
        "access_token",
        token,
    )


def get_user_token():
    return keyring.get_password(SERVICE_NAME, "access_token")


def delete_user_token():
    keyring.delete_password(
        SERVICE_NAME,
        "access_token",
    )


def store_device_credentials(device_id: str, credential: str):
    keyring.set_password(
        SERVICE_NAME,
        f"device:{device_id}",
        credential,
    )


def get_device_credentials(device_id: str):
    return keyring.get_password(
        SERVICE_NAME,
        f"device:{device_id}",
    )


def delete_device_credentials(device_id: str):
    keyring.delete_password(
        SERVICE_NAME,
        f"device:{device_id}",
    )


def store_device_id(device_id: str):
    keyring.set_password(
        SERVICE_NAME,
        "active_device_id",
        device_id,
    )


def get_device_id():
    return keyring.get_password(
        SERVICE_NAME,
        "active_device_id",
    )
