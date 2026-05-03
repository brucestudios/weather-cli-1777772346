#!/usr/bin/env python3
"""
A simple command-line tool to get weather information for a given location.
Uses wttr.in as the backend.
"""

import sys
import requests

def get_weather(location):
    """Fetch weather data for the given location from wttr.in."""
    url = f"https://wttr.in/{location}?format=3"
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.text.strip()
    except requests.RequestException as e:
        return f"Error fetching weather data: {e}"

def main():
    if len(sys.argv) < 2:
        print("Usage: weather <location>")
        sys.exit(1)
    
    location = " ".join(sys.argv[1:])
    weather = get_weather(location)
    print(weather)

if __name__ == "__main__":
    main()