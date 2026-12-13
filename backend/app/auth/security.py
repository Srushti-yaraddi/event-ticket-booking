
import os
import jwt

from datetime import datetime, timedelta, timezone
from pwdlib import PasswordHash


# Password hashing
password_hash = PasswordHash.recommended()

# Use an environment variable for production.
SECRET_KEY = os.getenv(
    "SECRET_KEY",
    "development-only-change-this-secret-before-deployment"
)

ALGORITHM = "HS256"


def hash_password(password: str) -> str:
    return password_hash.hash(password)


def verify_password(password: str, hashed_password: str) -> bool:
    return password_hash.verify(password, hashed_password)


def create_access_token(user_id: int, role: str) -> str:
    expiration = datetime.now(timezone.utc) + timedelta(minutes=30)

    payload = {
        "sub": str(user_id),
        "role": role,
        "exp": expiration
    }

    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
