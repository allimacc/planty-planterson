"""Load personal settings from settings.local.toml."""

import tomllib
from pathlib import Path

SETTINGS_FILE = Path("settings.local.toml")


def load_settings():
    """Read settings.local.toml and return its contents as a dictionary."""
    if not SETTINGS_FILE.exists():
        raise SystemExit(
            "Missing settings.local.toml. "
            "Copy settings.example.toml to settings.local.toml and add your ZIP code."
        )

    with SETTINGS_FILE.open("rb") as f:
        return tomllib.load(f)