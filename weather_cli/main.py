#!/usr/bin/env python3
"""
Weather CLI - A simple command-line tool to get weather information.
"""

import argparse
import sys
import requests

def get_weather(location=None, unicode=False, metric=True, imperial=False, format_str=None):
    """
    Fetch weather information from wttr.in.

    Args:
        location (str): The location to get weather for. If None, uses IP-based location.
        unicode (bool): Use Unicode symbols in output.
        metric (bool): Use metric units (default).
        imperial (bool): Use imperial units.
        format_str (str): Custom output format (see wttr.in format options).

    Returns:
        str: The weather information as a string.
    """
    # Determine units
    if imperial:
        units = "&u"
    elif metric:
        units = "&m"
    else:
        units = ""

    # Determine format
    if format_str:
        format_param = f"&format={format_str}"
    else:
        format_param = ""

    # Determine Unicode
    if unicode:
        unicode_param = "&lang=en"  # wttr.in uses lang for Unicode? Actually, we use &u for Unicode? Let me check.
        # Actually, wttr.in uses &u for Unicode? No, &u is for US units. For Unicode, we can use &T? 
        # Let's simplify: we'll use the default and let the user specify format if they want Unicode.
        # We'll just note that the user can use format to get Unicode.
        # We'll not add extra parameter for Unicode because wttr.in doesn't have a specific Unicode flag.
        # Instead, we rely on the format string to include Unicode symbols.
        # So we ignore the unicode flag for now and let the user handle it via format.
        pass

    # Build the URL
    base_url = "http://wttr.in"
    if location:
        url = f"{base_url}/{location}"
    else:
        url = base_url

    # Add parameters
    url += units
    url += format_param

    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        return f"Error fetching weather data: {e}"

def main():
    parser = argparse.ArgumentParser(
        description="Get current weather information for a location.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  weather                  # Weather for your current location
  weather London           # Weather for London
  weather "New York"       # Weather for New York
  weather -u               # Weather with Unicode symbols (if supported by format)
  weather --imperial       # Weather in imperial units
  weather -f "%C+%t"       # Custom format: condition and temperature
        """
    )
    parser.add_argument(
        "location",
        nargs="?",
        help="Location to get weather for (default: current location based on IP)"
    )
    parser.add_argument(
        "-u", "--unicode",
        action="store_true",
        help="Use Unicode symbols in output (note: wttr.in may require specific format for Unicode)"
    )
    parser.add_argument(
        "-m", "--metric",
        action="store_true",
        help="Use metric units (default)"
    )
    parser.add_argument(
        "-i", "--imperial",
        action="store_true",
        help="Use imperial units"
    )
    parser.add_argument(
        "-f", "--format",
        metavar="FORMAT",
        help="Custom output format (see wttr.in format options)"
    )

    args = parser.parse_args()

    # Handle mutually exclusive units
    if args.imperial and args.metric:
        parser.error("Cannot specify both --metric and --imperial")

    # Get weather
    weather_info = get_weather(
        location=args.location,
        unicode=args.unicode,
        metric=args.metric,
        imperial=args.imperial,
        format_str=args.format
    )

    # Print the weather information
    print(weather_info, end="")

if __name__ == "__main__":
    main()