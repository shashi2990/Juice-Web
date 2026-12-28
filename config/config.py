"""Target configuration for authorized OWASP Juice Shop testing."""
import ipaddress
import os
from urllib.parse import urlsplit


def resolve_base_url(env=None):
    env = os.environ if env is None else env
    url = env.get("JUICE_SHOP_BASE_URL", "http://127.0.0.1:3000/").strip()
    allow_external = env.get("JUICE_SHOP_ALLOW_EXTERNAL_TARGET", "false").strip().lower()
    if allow_external not in ("true", "false"):
        raise ValueError("JUICE_SHOP_ALLOW_EXTERNAL_TARGET must be true or false")
    try:
        parsed = urlsplit(url)
        # Validate port as well as host; never echo a possibly sensitive URL.
        parsed.port
        if (parsed.scheme not in ("http", "https") or not parsed.hostname
                or parsed.username is not None or parsed.password is not None
                or parsed.query or parsed.fragment or "?" in url or "#" in url
                or "\\" in url or any(char.isspace() or ord(char) < 32 for char in url)):
            raise ValueError
    except ValueError:
        raise ValueError("JUICE_SHOP_BASE_URL must be an HTTP(S) base URL without credentials, query or fragment") from None

    host = parsed.hostname
    try:
        is_loopback = ipaddress.ip_address(host).is_loopback
    except ValueError:
        is_loopback = host == "localhost"
    if not is_loopback and allow_external != "true":
        raise ValueError("A non-loopback target requires explicit JUICE_SHOP_ALLOW_EXTERNAL_TARGET=true and authorization")
    return url.rstrip("/") + "/"


BASE_URL = resolve_base_url()
IMPLICIT_WAIT = 10
PAGE_LOAD_TIMEOUT = 20
