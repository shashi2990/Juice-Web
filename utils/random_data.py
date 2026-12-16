"""Generate disposable registration data using reserved example domains."""
import secrets
import string
from uuid import uuid4

def generate_random_email():
    return f"qa-{uuid4().hex}@example.com"

def generate_random_password():
    rng = secrets.SystemRandom()
    required = [rng.choice(chars) for chars in (string.ascii_lowercase, string.ascii_uppercase, string.digits, "!@#$")]
    required.extend(rng.choice(string.ascii_letters + string.digits + "!@#$") for _ in range(15))
    rng.shuffle(required)
    return "".join(required)

def generate_random_string(length=10):
    return "".join(secrets.choice(string.ascii_letters) for _ in range(length))
