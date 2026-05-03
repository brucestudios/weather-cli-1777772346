# Weather CLI

A simple command-line tool to get current weather information for any location using the wttr.in service.

## Features

- Get current weather for a specified location
- Support for IP-based location detection (if no location provided)
- Customizable output format
- Lightweight and dependency-free (uses only standard library and requests)

## Installation

```bash
pip install weather-cli
```

Or clone and install locally:

```bash
git clone https://github.com/yourusername/weather-cli.git
cd weather-cli
pip install -e .
```

## Usage

```bash
weather [location]
```

Examples:

```bash
weather
# Shows weather for your current location (based on IP)

weather London
# Shows weather for London

weather "New York"
# Shows weather for New York

weather -u
# Shows weather in Unicode format
```

## Options

- `-h, --help`: Show help message
- `-u, --unicode`: Use Unicode symbols in output
- `-m, --metric`: Use metric units (default)
- `-i, --imperial`: Use imperial units
- `-f FORMAT, --format FORMAT`: Custom output format (see wttr.in format options)

## Examples

Get weather for Paris:
```bash
weather Paris
```

Get weather for Tokyo in imperial units:
```bash
weather Tokyo --imperial
```

Get weather with custom format:
```bash
weather "San Francisco" -f "%C+%t"
```

## How it works

This tool uses the [wttr.in](https://wttr.in/) service to fetch weather data. wttr.in is a console-oriented weather forecast service that supports various output formats.

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Author

Created by brucestudios