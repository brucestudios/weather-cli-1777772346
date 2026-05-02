#!/usr/bin/env bash
# Weather CLI - Simple wrapper for wttr.in

# Default location (empty means use IP-based detection)
LOCATION="${1:-}"
# Default units (metric)
UNITS="m"
# If the second argument is 'u' or 'imperial', use imperial units
if [[ "$2" == "u" || "$2" == "imperial" ]]; then
    UNITS="u"
fi

# If the first argument contains a colon, it might be a special wttr.in parameter
# We'll handle common cases: :help, :forecast, :moon, etc.
if [[ "$LOCATION" == *:* ]]; then
    # Split into location and parameter
    PARAM="${LOCATION#*:}"
    LOCATION="${LOCATION%:*}"
    # If location is empty after splitting, it means we only have a parameter (like :help)
    if [[ -z "$LOCATION" ]]; then
        LOCATION=""
    fi
else
    PARAM=""
fi

# Build the wttr.in URL
WTTR_URL="wttr.in"
if [[ -n "$LOCATION" ]]; then
    WTTR_URL="${WTTR_URL}/${LOCATION}"
fi
if [[ -n "$PARAM" ]]; then
    WTTR_URL="${WTTR_URL}/${PARAM}"
fi
WTTR_URL="${WTTR_URL}?${UNITS}"

# Use curl to fetch and display the weather
curl -s "$WTTR_URL"