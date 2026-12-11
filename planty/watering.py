"""Remember when each plant was last watered."""

import json
from datetime import date
from pathlib import Path

LOG_FILE = Path("watering_log.json")


def load_log():
    """Return a dictionary of plant name -> date it was last watered."""
    if not LOG_FILE.exists():
        return {}

    with LOG_FILE.open() as f:
        saved = json.load(f)
    return {name: date.fromisoformat(day) for name, day in saved.items()}


def record_watering(plant_name, day=None):
    """Save that a plant was watered (today, unless another day is given)."""
    log = load_log()
    log[plant_name] = day or date.today()

    with LOG_FILE.open("w") as f:
        json.dump({name: d.isoformat() for name, d in log.items()}, f, indent=2)