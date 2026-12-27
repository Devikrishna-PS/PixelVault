
import os
import base64

from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes


def generate_key(password, salt):

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=600000
    )

    key = base64.urlsafe_b64encode(
        kdf.derive(password.encode("utf-8"))
    )

    return key


def encrypt_message(message, password):

    salt = os.urandom(16)

    key = generate_key(password, salt)

    encrypted = Fernet(key).encrypt(
        message.encode("utf-8")
    )

    # Store salt and encrypted data together
    result = salt.hex() + "." + encrypted.decode("ascii")

    return result


def decrypt_message(encrypted_data, password):

    try:
        salt_hex, token = encrypted_data.split(".", 1)

        salt = bytes.fromhex(salt_hex)

        if len(salt) != 16:
            raise ValueError("Invalid encrypted data")

        key = generate_key(password, salt)

        decrypted = Fernet(key).decrypt(
            token.encode("ascii")
        )

        return decrypted.decode("utf-8")

    except (InvalidToken, ValueError, TypeError):
        raise ValueError(
            "Incorrect password or invalid encrypted message!"
        )
