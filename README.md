# 🌤️ Weather CLI App

A command-line weather app built with Python that fetches real-time weather data using the OpenWeatherMap API.

## Features

- Current weather — temperature, humidity, wind, visibility, pressure
- Sunrise & sunset times (local timezone)
- 5-day forecast with one reading per day
- Clean, readable terminal output with emojis
- Wind direction in compass format (N, NE, SW, etc.)

## Demo

```
═════════════════════════════════════════════════
  ☀️  Weather in Pune, IN
═════════════════════════════════════════════════
  Condition   : Clear Sky
  Temperature : 32.4°C  (feels like 34.1°C)
  Range       : 28.0°C – 35.2°C
─────────────────────────────────────────────────
  Humidity    : 58%
  Wind        : 3.2 m/s  SW
  Visibility  : 6.0 km
  Pressure    : 1008 hPa
─────────────────────────────────────────────────
  Sunrise     : 06:02   Sunset : 19:14
═════════════════════════════════════════════════
```

## Setup

### 1. Get a free API key
Sign up at [openweathermap.org](https://openweathermap.org/api) → go to **API Keys** tab → copy your key.  
The free tier is sufficient for this project.

### 2. Install dependencies

```bash
pip install requests
```

### 3. Add your API key

**Option A** — edit the script directly:
```python
API_KEY = "your_api_key_here"
```

**Option B** — set an environment variable (recommended):
```bash
# Linux / macOS
export OPENWEATHER_API_KEY=your_api_key_here

# Windows
set OPENWEATHER_API_KEY=your_api_key_here
```

## Usage

```bash
# Shows a prompt to enter city
python weather_cli.py

# Pass city directly
python weather_cli.py "Pune"
python weather_cli.py "New York"

# Include 5-day forecast
python weather_cli.py "Mumbai" --forecast
```

## Tech Stack

- Python 3.x
- `requests` — HTTP calls to the OpenWeatherMap API
- `datetime` — timezone-aware time formatting
- OpenWeatherMap Free API

## What I Learned

- Making API calls with `requests` and handling HTTP errors
- Parsing JSON responses
- Working with Unix timestamps and timezone offsets
- Building a clean CLI interface in Python
