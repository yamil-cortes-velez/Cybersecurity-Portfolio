# Security Review: Personal Home Server

A review of my own Flask app (`app.py`), done the way I'd review a system at work: find the weaknesses, rate them, map them to a control, and track the fix.

**Scope:** `app.py`, `config.example.py`, `templates/`
**Control references:** NIST SP 800-53 Rev. 5
**Context:** The server runs on my home network and is reached remotely through Tailscale, not through open ports. That lowers the exposure, but anyone on the network or the tailnet could still reach every route below.

## Findings

| # | Finding | Severity | Control | Status |
|---|---|---|---|---|
| 1 | `/download/<filename>` and `/stream/<filename>` skip the `is_unlocked()` check, so any file can be pulled without the PIN | High | AC-3 Access Enforcement | Open |
| 2 | Flask runs with `debug=True` on `0.0.0.0`. The Werkzeug debugger allows code execution if it can be reached | High | CM-7 Least Functionality | Open |
| 3 | Uploaded files are saved using the client-supplied `file.filename` with no `secure_filename()`, which allows path traversal | High | SI-10 Information Input Validation | Open |
| 4 | Four-digit PIN with no rate limiting or lockout. It can be brute forced in at most 10,000 tries | Medium | AC-7 Unsuccessful Logon Attempts, IA-5 Authenticator Management | Open |
| 5 | The PIN is hardcoded in `config.py` and duplicated in `main.py` | Medium | IA-5 Authenticator Management | Open |
| 6 | Files are deleted with a GET request (`/delete/<filename>`), so any link or image the browser loads can trigger a delete (CSRF) | Medium | SC-23 Session Authenticity | Open |
| 7 | No limit on upload size, so a large upload can fill the disk | Low | SC-5 Denial-of-Service Protection | Open |
| 8 | The session cookie is not set to `Secure`, and there is no session timeout | Low | AC-12 Session Termination | Open |
| 9 | No logging of unlock attempts, uploads, downloads, or deletes | Low | AU-2 Event Logging | Open |

## Planned fixes

1. Add the `is_unlocked()` check to `/download` and `/stream`.
2. Turn off debug mode and load settings from environment variables.
3. Pass every upload through `werkzeug.utils.secure_filename()` and allow only expected file types.
4. Lock the keypad for a set time after repeated wrong PINs, and move to a longer PIN or passphrase.
5. Change delete to a POST request with a CSRF token.
6. Set `MAX_CONTENT_LENGTH` for uploads.
7. Set `SESSION_COOKIE_SECURE`, `SESSION_COOKIE_HTTPONLY`, and a session lifetime.
8. Log authentication and file events to a file.

I'll update the Status column as each fix lands.
