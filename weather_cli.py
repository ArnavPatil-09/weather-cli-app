"""
Weather CLI App — OpenWeatherMap API
=====================================
Usage:
    python weather_cli.py                  # prompts for city
    python weather_cli.py "Pune"           # direct city input
    python weather_cli.py "Pune" --forecast  # 5-day forecast

Setup:
    1. Get a free API key at https://openweathermap.org/api
    2. Replace YOUR_API_KEY below with your actual key
       OR set an environment variable:  OPENWEATHER_API_KEY=your_key
"""

import sys
import os
import requests
from datetime import datetime

# ── CONFIG ──────────────────────────────────────────────────────────────────
API_KEY = os.environ.get("5475abbe659511ae1e3443a4cdea6a39", "YOUR_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5"
UNITS = "metric"   # "metric" = Celsius | "imperial" = Fahrenheit
# ────────────────────────────────────────────────────────────────────────────


# ── HELPERS ──────────────────────────────────────────────────────────────────
def get_weather_emoji(condition: str) -> str:
    """Return a simple emoji based on weather condition."""
    condition = condition.lower()
    if "clear" in condition:
        return "☀️"
    elif "cloud" in condition:
        return "☁️"
    elif "rain" in condition or "drizzle" in condition:
        return "🌧️"
    elif "thunder" in condition or "storm" in condition:
        return "⛈️"
    elif "snow" in condition:
        return "❄️"
    elif "mist" in condition or "fog" in condition or "haze" in condition:
        return "🌫️"
    else:
        return "🌡️"


def get_wind_direction(degrees: float) -> str:
    """Convert wind degrees to compass direction."""
    dirs = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
    idx = round(degrees / 45) % 8
    return dirs[idx]


def format_time(unix_time: int, timezone_offset: int) -> str:
    """Convert Unix timestamp + UTC offset to local HH:MM."""
    local_ts = unix_time + timezone_offset
    return datetime.utcfromtimestamp(local_ts).strftime("%H:%M")


def separator(char="─", length=45):
    print(char * length)


# ── CURRENT WEATHER ──────────────────────────────────────────────────────────
def fetch_current_weather(city: str) -> dict:
    """Fetch current weather data from OpenWeatherMap."""
    url = f"{BASE_URL}/weather"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": UNITS,
    }
    response = requests.get(url, params=params, timeout=10)

    if response.status_code == 401:
        print("\n❌ Invalid API key. Please check your key at openweathermap.org")
        sys.exit(1)
    elif response.status_code == 404:
        print(f"\n❌ City '{city}' not found. Please check the spelling.")
        sys.exit(1)
    elif response.status_code != 200:
        print(f"\n❌ API error {response.status_code}: {response.json().get('message', 'Unknown error')}")
        sys.exit(1)

    return response.json()


def display_current_weather(data: dict):
    """Pretty-print current weather data."""
    city        = data["name"]
    country     = data["sys"]["country"]
    condition   = data["weather"][0]["description"].title()
    emoji       = get_weather_emoji(condition)
    temp        = data["main"]["temp"]
    feels_like  = data["main"]["feels_like"]
    temp_min    = data["main"]["temp_min"]
    temp_max    = data["main"]["temp_max"]
    humidity    = data["main"]["humidity"]
    wind_speed  = data["wind"]["speed"]
    wind_deg    = data["wind"].get("deg", 0)
    wind_dir    = get_wind_direction(wind_deg)
    visibility  = data.get("visibility", 0) / 1000   # convert m → km
    pressure    = data["main"]["pressure"]
    tz_offset   = data["timezone"]
    sunrise     = format_time(data["sys"]["sunrise"], tz_offset)
    sunset      = format_time(data["sys"]["sunset"],  tz_offset)
    unit_symbol = "°C" if UNITS == "metric" else "°F"
    speed_unit  = "m/s" if UNITS == "metric" else "mph"

    separator("═")
    print(f"  {emoji}  Weather in {city}, {country}")
    separator("═")
    print(f"  Condition   : {condition}")
    print(f"  Temperature : {temp:.1f}{unit_symbol}  (feels like {feels_like:.1f}{unit_symbol})")
    print(f"  Range       : {temp_min:.1f}{unit_symbol} – {temp_max:.1f}{unit_symbol}")
    separator()
    print(f"  Humidity    : {humidity}%")
    print(f"  Wind        : {wind_speed} {speed_unit}  {wind_dir}")
    print(f"  Visibility  : {visibility:.1f} km")
    print(f"  Pressure    : {pressure} hPa")
    separator()
    print(f"  Sunrise     : {sunrise}   Sunset : {sunset}")
    separator("═")


# ── 5-DAY FORECAST ───────────────────────────────────────────────────────────
def fetch_forecast(city: str) -> dict:
    """Fetch 5-day / 3-hour forecast from OpenWeatherMap."""
    url = f"{BASE_URL}/forecast"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": UNITS,
    }
    response = requests.get(url, params=params, timeout=10)

    if response.status_code != 200:
        print(f"\n❌ Could not fetch forecast: {response.json().get('message', 'Unknown error')}")
        sys.exit(1)

    return response.json()


def display_forecast(data: dict):
    """Show one entry per day (noon reading) from the 5-day forecast."""
    city    = data["city"]["name"]
    country = data["city"]["country"]
    unit_symbol = "°C" if UNITS == "metric" else "°F"

    # Group by day — pick the reading closest to 12:00 each day
    days = {}
    for entry in data["list"]:
        date = entry["dt_txt"].split(" ")[0]
        hour = int(entry["dt_txt"].split(" ")[1].split(":")[0])
        if date not in days or abs(hour - 12) < abs(int(days[date]["dt_txt"].split(" ")[1][:2]) - 12):
            days[date] = entry

    separator("═")
    print(f"  📅  5-Day Forecast — {city}, {country}")
    separator("═")

    for date_str, entry in list(days.items())[:5]:
        dt          = datetime.strptime(date_str, "%Y-%m-%d")
        day_name    = dt.strftime("%a %d %b")
        condition   = entry["weather"][0]["description"].title()
        emoji       = get_weather_emoji(condition)
        temp_max    = entry["main"]["temp_max"]
        temp_min    = entry["main"]["temp_min"]
        humidity    = entry["main"]["humidity"]

        print(f"  {day_name:<12} {emoji} {condition:<20} "
              f"{temp_min:.0f}–{temp_max:.0f}{unit_symbol}  💧{humidity}%")

    separator("═")


# ── MAIN ─────────────────────────────────────────────────────────────────────
def main():
    # Check for API key
    if API_KEY == "5475abbe659511ae1e3443a4cdea6a39":
        print("\n⚠️  No API key found!")
        print("  1. Get a free key at: https://openweathermap.org/api")
        print("  2. Replace YOUR_API_KEY in the script, OR")
        print("  3. Set environment variable: OPENWEATHER_API_KEY=your_key\n")
        sys.exit(1)

    # Parse arguments
    args = sys.argv[1:]
    show_forecast = "--forecast" in args
    args = [a for a in args if a != "--forecast"]

    # Get city name
    if args:
        city = " ".join(args)
    else:
        city = input("\n🌍 Enter city name: ").strip()
        if not city:
            print("❌ City name cannot be empty.")
            sys.exit(1)

    print(f"\n⏳ Fetching weather data for '{city}'...\n")

    # Always show current weather
    current_data = fetch_current_weather(city)
    display_current_weather(current_data)

    # Optionally show forecast
    if show_forecast:
        print()
        forecast_data = fetch_forecast(city)
        display_forecast(forecast_data)

    print()


if __name__ == "__main__":
    main()
