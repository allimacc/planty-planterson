"""Turn a US ZIP code into a latitude and longitude."""

import requests


def zip_to_lat_lon(zip_code):
    """Look up a US ZIP code and return (latitude, longitude)."""
    url = f"https://api.zippopotam.us/us/{zip_code}"
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = response.json()
    place = data["places"][0]
    return float(place["latitude"]), float(place["longitude"])