# Safe Security Examples

This folder contains small Python examples for learning defensive security ideas. They use only the Python standard library.

## Examples

| Example | What it teaches | Does it contact a website? |
| --- | --- | --- |
| URL clue checker | Read an address carefully and notice a few review clues | No |
| Password generator | Generate a random password on your own computer | No |
| File hash | Check whether a local file matches a known SHA-256 value | No |
| Header review | Understand common protective web response headers from a saved text file | No |
| Cookie review | Review common attributes in copied cookie text | No |
| Access-control example | See how fictional roles get different permissions | No |
| Sign-in log summary | Count failed sign-ins in a local CSV file | No |

## Requirements

Python 3.10 or newer. From the repository folder, run a script with Python's module format. On Windows, use py instead of python if that is how Python was installed.

~~~sh
python -m safe_security.urls.inspect_url https://example.com/login
python -m safe_security.passwords.generate_password
python -m safe_security.web.check_headers safe_security/examples/response_headers.txt
python -m safe_security.web.inspect_cookie "session=example; Path=/; SameSite=Lax"
python -m safe_security.access_control.role_permissions
python -m safe_security.logs.summarize_auth_log
python -m safe_security.files.hash_file safe_security/examples/response_headers.txt
~~~

For file hash comparison, add an expected digest:

~~~sh
python -m safe_security.files.hash_file path/to/file --expect 64-character-sha256-value
~~~

The log tool uses fictional example data unless you provide a local CSV with columns timestamp, user, result, and source.

## Safety and privacy

These are learning examples, not attack tools. The URL and header examples do not make network requests. The log reader only reads the file path you provide. The password generator prints a new password locally; save it directly in a password manager and do not paste it into chat or a public issue.

Only test systems you own or have clear permission to assess. This collection does not scan, exploit, or probe real websites.
