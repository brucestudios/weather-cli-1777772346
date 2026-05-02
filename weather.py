#!/usr/bin/env python3
import sys
import requests

def get_weather(city):
    """Fetch weather for a given city using wttr.in."""
    url = f"https://wttr.in/{city}?format=3"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text.strip()
    except requests.RequestException as e:
        return f"Error fetching weather: {e}"

def main():
    if len(sys.argv) < 2:
        print("Usage: python weather.py <city>")
        sys.exit(1)
    city = " ".join(sys.argv[1:])
    weather = get_weather(city)
    print(weather)

if __name__ == "__main__":
    main()