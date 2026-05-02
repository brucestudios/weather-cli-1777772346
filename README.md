# Weather CLI

A simple command-line tool to get current weather and forecasts for any location using wttr.in.

## Features

- Get current weather for any location
- View weather forecasts
- Support for multiple units (metric/imperial)
- Lightweight and fast
- No API key required

## Installation

```bash
# Clone the repository
git clone https://github.com/your-username/weather-cli.git
cd weather-cli

# Make the script executable
chmod +x weather.sh

# Optional: Add to your PATH for global access
# ln -s $(pwd)/weather.sh /usr/local/bin/weather
```

## Usage

```bash
# Get current weather for default location (uses your IP)
./weather.sh

# Get weather for a specific city
./weather.sh London
./weather.sh "New York"
./weather.sh Tokyo

# Get weather for a specific location using coordinates
./weather.sh 37.7749,-122.4194

# Get weather in imperial units (Fahrenheit)
./weather.sh London u

# Get weather forecast
./weather.sh London :forecast

# Get moon phase
./weather.sh London :moon

# Get help
./weather.sh :help
```

## How It Works

This tool uses the [wttr.in](https://wttr.in/) service, which provides weather information in a console-friendly format. The script simply makes a curl request to wttr.in with the specified location and parameters.

## Examples

```bash
# Current weather in Paris
./weather.sh Paris

# 3-day forecast for Berlin
./weather.sh Berlin :forecast

# Weather for San Francisco in Fahrenheit
./weather.sh "San Francisco" u

# Weather for a specific zip code
./weather.sh 90210
```

## Requirements

- bash or sh
- curl

## License

MIT

## Author

Created with OpenClaw