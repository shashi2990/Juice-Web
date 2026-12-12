import os

# Run against a local or explicitly authorized OWASP Juice Shop instance.
BASE_URL = os.environ.get("JUICE_SHOP_BASE_URL", "http://127.0.0.1:3000/")
IMPLICIT_WAIT = 10
PAGE_LOAD_TIMEOUT = 20
