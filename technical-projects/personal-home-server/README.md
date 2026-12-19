# Personal Home Server

A home file server running on a Raspberry Pi 4, built partly for the infrastructure itself and partly as a sandbox for testing security configurations. Tailscale handles remote access, so no ports are opened to the internet.

**Security review:** [SECURITY-REVIEW.md](./SECURITY-REVIEW.md) covers the weaknesses I found in my own code, their severity, the NIST SP 800-53 control each one maps to, and the planned fixes.

## Components

| File | What it does |
|---|---|
| `app.py` | Flask backend: PIN unlock, file/photo/video upload and download, and sending file links to registered devices over Telegram |
| `database.py` | SQLAlchemy model for registered devices |
| `main.py` | Pygame touchscreen UI for the Pi's 800x480 display |
| `templates/` | Web UI pages |
| `assets/` | Pixel-art sprites for the touchscreen UI |
| `transfer_animation_prototype.py` | Early prototype of the upload/download animation, built before the Pi arrived |
| `config.example.py` | Settings template |

## Running it

```bash
pip install flask flask-sqlalchemy python-telegram-bot pygame requests
cp config.example.py config.py   # then fill in your own values
python app.py                    # web backend on port 5000
python main.py                   # touchscreen UI
```

## Status

Work in progress. Known gaps:

- `main.py` calls `/storage`, `/api/files`, `/api/photos`, and `/api/devices`, which are not in `app.py` yet
- `files.html` posts to `/send_selected`, which is not in `app.py` yet
- `main.py` loads `House.png`, which is not in `assets/` yet
- The storage bar in `index.html` shows a placeholder value
- Security findings are listed in [SECURITY-REVIEW.md](./SECURITY-REVIEW.md)

**Tech:** Python, Flask, Flask-SQLAlchemy, Pygame, Telegram Bot API, Raspberry Pi OS, Tailscale
