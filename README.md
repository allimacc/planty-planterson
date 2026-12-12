# 🪴 planty-planterson

A command-line tool that tells you what your plants need based on your local weather forecast.

## Setup

Requires Python 3.11 or newer.

1. Clone the repo and move into it:
   ```
   git clone https://github.com/allimacc/planty-planterson.git
   cd planty-planterson
   ```
2. Create and activate a virtual environment, then install packages:
   ```
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

## Personalize your location

The app uses your US ZIP code to look up the local forecast.

1. Copy the settings template:
   ```
   cp settings.example.toml settings.local.toml
   ```
2. Open `settings.local.toml` and replace `00000` with your ZIP code. Keep the quotes:
   ```toml
   zip_code = "12345"
   ```

`settings.local.toml` is listed in `.gitignore`, so your ZIP code is never committed.

## Your plants

List your plants in `plants.yaml` (the repo includes the author's plants as an example). Each plant looks like this:

```yaml
- name: pothos
  location: indoor          # indoor or outdoor
  water_every_days: 7       # how often it normally needs water
  type: normal              # thirsty, normal, or drought_tolerant (optional)
```

The weather adjusts each plant's schedule:
- **Outdoor plants** need water sooner in hot, dry weather and later when rain is coming.
- **Indoor plants** need water a little sooner when the air is dry (low outdoor humidity, or cold enough that the heat is on).
- **Thirsty** plants are affected the most, **drought-tolerant** plants the least.

## Usage

Run these from the project folder with the virtual environment active.

**See what your plants need today:**
```
python -m planty
```

**Record that you watered a plant:**
```
python -m planty watered pothos
python -m planty watered african violet --date 2026-12-01
```
Use `--date` (YYYY-MM-DD) if you watered on an earlier day. Watering history is saved in `watering_log.json`, which is not committed.

**List all your plants:**
```
python -m planty list
```

### What the report means

| | Meaning |
|---|---|
| 💧 | Water today |
| ⏳ | Water soon (in 1–2 days) |
| ✅ | Water in 3 or more days |
| 🌧️ | Due, but skip it: rain is expected |
| 📝 | No watering recorded yet |
| 🥶 | Frost warning for outdoor plants |

Happy growing! 🌷