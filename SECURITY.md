# Safe execution

Use an isolated, authorized Juice Shop instance. The default is localhost; set JUICE_SHOP_BASE_URL for another authorized instance. The registration test creates data; never execute it against a shared or production system without permission.

The purchase test is explicitly skipped until it has meaningful assertions. Pull requests run syntax checks only, not live browser tests. Fixed waits, dependency locking, generated files already tracked in Git and browser setup remain follow-ups. Never commit test accounts, screenshots containing credentials or .env files.
