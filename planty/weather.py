"""Fetch the daily weather forecast from Open-Meteo."""

import requests

FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

DAILY_FIELDS = [
    "temperature_2m_max",
    "temperature_2m_min",
    "temperature_2m_mean",
    "precipitation_sum",
    "precipitation_probability_max",
    "relative_humidity_2m_mean",
    "et0_fao_evapotranspiration",
]


def get_forecast(lat, lon, days=7):
    """Return a list of daily forecasts, one dictionary per day."""
    params = {
        "latitude": lat,
        "longitude": lon,
        "daily": ",".join(DAILY_FIELDS),
        "temperature_unit": "fahrenheit",
        "precipitation_unit": "inch",
        "timezone": "auto",
        "forecast_days": days,
    }
    response = requests.get(FORECAST_URL, params=params, timeout=10)
    response.raise_for_status()
    daily = response.json()["daily"]

    forecast = []
    for i, date in enumerate(daily["time"]):
        forecast.append({
            "date": date,
            "high_f": daily["temperature_2m_max"][i],
            "low_f": daily["temperature_2m_min"][i],
            "avg_f": daily["temperature_2m_mean"][i],
            "rain_in": daily["precipitation_sum"][i],
            "rain_chance": daily["precipitation_probability_max"][i],
            "humidity": daily["relative_humidity_2m_mean"][i],
            "dryness_in": daily["et0_fao_evapotranspiration"][i],
        })
    return forecast