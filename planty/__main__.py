"""Command-line entry point: python -m planty"""

import argparse
from datetime import date

from planty.location import zip_to_lat_lon
from planty.plants import load_plants
from planty.rules import advise
from planty.settings import load_settings
from planty.watering import load_log, record_watering
from planty.weather import get_forecast


def show_report():
    """Print today's advice for every plant."""
    lat, lon = zip_to_lat_lon(load_settings()["zip_code"])
    forecast = get_forecast(lat, lon)
    log = load_log()

    print(f"🪴 Plant report for {date.today():%A, %B %d}\n")
    for plant in load_plants():
        print(f"{plant['name']} ({plant['location']})")
        for message in advise(plant, forecast, log.get(plant["name"])):
            print(f"   {message}")


def mark_watered(name_words, day):
    """Record that a plant was watered."""
    name = " ".join(name_words)
    plant_names = [plant["name"] for plant in load_plants()]
    if name not in plant_names:
        raise SystemExit(f"No plant named '{name}'. Your plants: {', '.join(plant_names)}")

    record_watering(name, day)
    print(f"💧 Recorded: {name} watered on {day or date.today()}")

def list_plants():
    """Print every plant with its details and last watering date."""
    log = load_log()
    for plant in load_plants():
        every = f"every {plant['water_every_days']} days"
        last = log.get(plant["name"], "never")
        print(f"{plant['name']:<20} {plant['location']:<8} {every:<14} {plant['type']:<17} last watered {last}")

def main():
    parser = argparse.ArgumentParser(prog="planty", description="What do my plants need today?")
    commands = parser.add_subparsers(dest="command")

    watered = commands.add_parser("watered", help="record that you watered a plant")
    watered.add_argument("name", nargs="+", help="plant name, e.g. african violet")
    watered.add_argument("--date", type=date.fromisoformat,
                         help="date you watered, as YYYY-MM-DD (default: today)")
    commands.add_parser("list", help="show all your plants")
    
    args = parser.parse_args()
    if args.command == "watered":
        mark_watered(args.name, args.date)
    elif args.command == "list":          
        list_plants()            
    else:
        show_report()


if __name__ == "__main__":
    main()