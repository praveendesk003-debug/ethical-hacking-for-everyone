# Safe Security Examples: Directory

This index is organized by topic. Every example uses local input and makes no network connections.

| Topic | Example | What it demonstrates | Sample command |
| --- | --- | --- | --- |
| URLs | [inspect_url.py](safe_security/urls/inspect_url.py) | Read visible URL clues without opening the address | python -m safe_security.urls.inspect_url https://example.com/login |
| Passwords | [generate_password.py](safe_security/passwords/generate_password.py) | Generate a random password locally | python -m safe_security.passwords.generate_password |
| File integrity | [hash_file.py](safe_security/files/hash_file.py) | Calculate or compare a SHA-256 hash for a local file | python -m safe_security.files.hash_file safe_security/examples/response_headers.txt |
| Web basics | [check_headers.py](safe_security/web/check_headers.py) | Read a local text copy of common response headers | python -m safe_security.web.check_headers safe_security/examples/response_headers.txt |
| Cookies | [inspect_cookie.py](safe_security/web/inspect_cookie.py) | Review a copied Set-Cookie line | python -m safe_security.web.inspect_cookie "session=example; Path=/; SameSite=Lax" |
| Access control | [role_permissions.py](safe_security/access_control/role_permissions.py) | See simple fictional role permissions | python -m safe_security.access_control.role_permissions |
| Sign-in logs | [summarize_auth_log.py](safe_security/logs/summarize_auth_log.py) | Count failed entries in a local CSV file | python -m safe_security.logs.summarize_auth_log |

The log tool includes fictional sample data at [auth_events.csv](safe_security/examples/auth_events.csv). The header tool includes a fictional sample at [response_headers.txt](safe_security/examples/response_headers.txt).

## How to use this directory

If you are new, start with the URL example: it only reads text you provide and explains a few things to review. Then read the script comments and the short guide in [safe_security/README.md](safe_security/README.md).

Python 3.10 or newer is needed to run the examples. The main lesson page does not require Python.
