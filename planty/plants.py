"""Load the plant list from plants.yaml."""

from pathlib import Path

import yaml

PLANTS_FILE = Path("plants.yaml")
LOCATIONS = {"indoor", "outdoor"}
TYPES = {"thirsty", "normal", "drought_tolerant"}


def load_plants():
    """Read plants.yaml and return a list of plant dictionaries."""
    with PLANTS_FILE.open() as f:
        plants = yaml.safe_load(f)

    for plant in plants:
        plant.setdefault("type", "normal")
        check_plant(plant)
    return plants


def check_plant(plant):
    """Stop with a clear message if a plant entry has a mistake."""
    name = plant.get("name", "(unnamed plant)")

    for field in ("name", "location", "water_every_days"):
        if field not in plant:
            raise SystemExit(f"{name}: missing '{field}' in plants.yaml")

    if plant["location"] not in LOCATIONS:
        raise SystemExit(
            f"{name}: location must be indoor or outdoor, not '{plant['location']}'"
        )

    if plant["type"] not in TYPES:
        raise SystemExit(
            f"{name}: type must be thirsty, normal, or drought_tolerant, not '{plant['type']}'"
        )