"""Decide what each plant needs, based on the forecast and watering history."""

from datetime import date

# --- Settings you can tune ---
LOOKAHEAD_DAYS = 3          # how many days of forecast to consider
WET_RAIN_IN = 0.25          # total rain (inches) that counts as "wet"
DRY_RAIN_IN = 0.1           # less rain than this can count as "dry"...
DRY_DRYNESS_IN = 0.15       # ...if the ground also loses more than this per day
DRY_INDOOR_HUMIDITY = 40    # outdoor humidity (%) below this dries indoor air
HEATING_AVG_F = 55          # daily average (°F) below this means the heat is on
FROST_F = 32                # lows at or below this trigger a frost warning
FROST_LOOKAHEAD_DAYS = 2    # how many days ahead to check for frost
SOON_DAYS = 2               # "water soon" if due within this many days

# How many days to shift each plant's interval, by weather and plant type
ADJUST_DAYS = {
    "dry":    {"thirsty": -2, "normal": -1, "drought_tolerant": 0},
    "normal": {"thirsty": 0,  "normal": 0,  "drought_tolerant": 0},
    "wet":    {"thirsty": 1,  "normal": 1,  "drought_tolerant": 2},
}


def average(days, field):
    """Average one forecast value (like "humidity") across several days."""
    return sum(day[field] for day in days) / len(days)


def rate_weather(forecast, location):
    """Return "dry", "normal", or "wet" for the next few days."""
    days = forecast[:LOOKAHEAD_DAYS]

    if location == "outdoor":
        total_rain = sum(day["rain_in"] for day in days)
        if total_rain >= WET_RAIN_IN:
            return "wet"
        if total_rain < DRY_RAIN_IN and average(days, "dryness_in") > DRY_DRYNESS_IN:
            return "dry"
        return "normal"

    # Indoor: the air gets dry when it's dry outside or the heat is running
    if average(days, "humidity") < DRY_INDOOR_HUMIDITY or average(days, "avg_f") < HEATING_AVG_F:
        return "dry"
    return "normal"


def days_text(n):
    """Return "1 day" or "3 days" with the right spelling."""
    return "1 day" if n == 1 else f"{n} days"


def advise(plant, forecast, last_watered, today=None):
    """Return a list of status messages (each with an emoji) for one plant."""
    today = today or date.today()
    rating = rate_weather(forecast, plant["location"])
    shift = ADJUST_DAYS[rating][plant["type"]]
    interval = max(1, plant["water_every_days"] + shift)

    messages = []

    if last_watered is None:
        messages.append("📝 No watering recorded yet")
    else:
        days_left = interval - (today - last_watered).days
        if days_left <= 0 and rating == "wet" and plant["location"] == "outdoor":
            messages.append("🌧️ Skip watering, rain expected")
        elif days_left <= 0:
            messages.append("💧 Water today")
        elif days_left <= SOON_DAYS:
            messages.append(f"⏳ Water soon (in {days_text(days_left)})")
        else:
            messages.append(f"✅ Water in {days_text(days_left)}")

    if plant["location"] == "outdoor":
        coldest = min(day["low_f"] for day in forecast[:FROST_LOOKAHEAD_DAYS])
        if coldest <= FROST_F:
            messages.append(f"🥶 Frost warning, low of {coldest:.0f}°F")

    return messages