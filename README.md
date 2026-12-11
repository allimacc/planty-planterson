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

## Usage

Coming soon.

Happy growing! 🌷