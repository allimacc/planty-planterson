"""Decide what each plant needs, based on the forecast and watering history."""

# --- Settings you can tune ---
LOOKAHEAD_DAYS = 3          # how many days of forecast to consider
WET_RAIN_IN = 0.25          # total rain (inches) that counts as "wet"
DRY_RAIN_IN = 0.1           # less rain than this can count as "dry"...
DRY_DRYNESS_IN = 0.15       # ...if the ground also loses more than this per day
DRY_INDOOR_HUMIDITY = 40    # outdoor humidity (%) below this dries indoor air
HEATING_AVG_F = 55          # daily average (°F) below this means the heat is on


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