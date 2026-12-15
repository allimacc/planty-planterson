"""Tests for the watering rules."""

from datetime import date
from planty.rules import days_text, rate_weather, advise

TODAY = date(2026, 6, 15)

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

def make_plant(location="indoor", plant_type="normal"):
    """Build a pretend plant that needs water every 7 days."""
    return {
        "name": "test plant",
        "location": location,
        "water_every_days": 7,
        "type": plant_type,
    }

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

def test_no_watering_recorded():
    messages = advise(make_plant(), make_forecast(), None, TODAY)
    assert messages == ["📝 No watering recorded yet"]


def test_water_today_when_due():
    messages = advise(make_plant(), make_forecast(), date(2026, 6, 8), TODAY)
    assert messages == ["💧 Water today"]


def test_water_soon():
    messages = advise(make_plant(), make_forecast(), date(2026, 6, 10), TODAY)
    assert messages == ["⏳ Water soon (in 2 days)"]


def test_water_later():
    messages = advise(make_plant(), make_forecast(), date(2026, 6, 14), TODAY)
    assert messages == ["✅ Water in 6 days"]

def test_skip_watering_when_rain_expected():
    plant = make_plant(location="outdoor")
    messages = advise(plant, make_forecast(rain_in=0.1), date(2026, 6, 1), TODAY)
    assert messages == ["🌧️ Skip watering, rain expected"]


def test_frost_warning_outdoors():
    plant = make_plant(location="outdoor")
    messages = advise(plant, make_forecast(low_f=28), date(2026, 6, 14), TODAY)
    assert messages == ["✅ Water in 6 days", "🥶 Frost warning, low of 28°F"]


def test_no_frost_warning_indoors():
    messages = advise(make_plant(), make_forecast(low_f=28), date(2026, 6, 14), TODAY)
    assert messages == ["✅ Water in 6 days"]


def test_thirsty_plant_needs_water_sooner_when_dry():
    plant = make_plant(location="outdoor", plant_type="thirsty")
    messages = advise(plant, make_forecast(dryness_in=0.2), date(2026, 6, 10), TODAY)
    assert messages == ["💧 Water today"]


def test_drought_tolerant_plant_ignores_dry_weather():
    plant = make_plant(location="outdoor", plant_type="drought_tolerant")
    messages = advise(plant, make_forecast(dryness_in=0.2), date(2026, 6, 10), TODAY)
    assert messages == ["⏳ Water soon (in 2 days)"]