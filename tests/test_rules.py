"""Tests for the watering rules."""

from planty.rules import days_text, rate_weather

def make_forecast(rain_in=0.0, dryness_in=0.05, humidity=60, avg_f=65, low_f=50):
    """Build a pretend 7-day forecast where every day is the same."""
    day = {
        "rain_in": rain_in,
        "dryness_in": dryness_in,
        "humidity": humidity,
        "avg_f": avg_f,
        "low_f": low_f,
    }
    return [day] * 7

def test_days_text_one_day():
    assert days_text(1) == "1 day"


def test_days_text_several_days():
    assert days_text(3) == "3 days"

def test_outdoor_mild_weather_is_normal():
    assert rate_weather(make_forecast(), "outdoor") == "normal"


def test_outdoor_rain_is_wet():
    assert rate_weather(make_forecast(rain_in=0.1), "outdoor") == "wet"


def test_outdoor_fast_drying_is_dry():
    assert rate_weather(make_forecast(dryness_in=0.2), "outdoor") == "dry"

def test_indoor_mild_weather_is_normal():
    assert rate_weather(make_forecast(), "indoor") == "normal"


def test_indoor_low_humidity_is_dry():
    assert rate_weather(make_forecast(humidity=30), "indoor") == "dry"


def test_indoor_heating_on_is_dry():
    assert rate_weather(make_forecast(avg_f=50), "indoor") == "dry"


def test_indoor_ignores_rain():
    assert rate_weather(make_forecast(rain_in=1.0), "indoor") == "normal"