import hashlib
import hmac
import secrets

from app.application.interfaces import PasswordHasher

ALGORITHM = "pbkdf2_sha256"
ITERATIONS = 240_000
SALT_BYTES = 16


class Pbkdf2PasswordHasher(PasswordHasher):
    """Хеширует пароли PBKDF2-SHA256 из stdlib - без нативных зависимостей, формат совместим с Django."""

    def hash(self, password: str) -> str:
        salt = secrets.token_hex(SALT_BYTES)
        digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), ITERATIONS)

        return f"{ALGORITHM}${ITERATIONS}${salt}${digest.hex()}"

    def verify(self, password: str, password_hash: str) -> bool:
        try:
            algorithm, iterations, salt, digest_hex = password_hash.split("$")
        except ValueError:
            return False

        if algorithm != ALGORITHM:
            return False

        digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), int(iterations))

        return hmac.compare_digest(digest.hex(), digest_hex)
