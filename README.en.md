# Energa Awarie — Home Assistant

Monitors **planned shutdowns** and **active outage** alerts from Energa Operator (Poland) for a configured county / municipality / optional city and street.

Development fork: [Flower7C3/energa_awarie](https://github.com/Flower7C3/energa_awarie) (based on [chauek/energa_awarie](https://github.com/chauek/energa_awarie)).

## Entities

**1.3+:** optional integration `calendar`, calendar **Options** (no full reconfigure), extra notification blueprints.

**1.2+:**

- **`binary_sensor`** — active / ongoing planned outage.
- **`sensor`** — days until next planned shutdown.

Reconfigure for location; Options for calendar mode only (built-in / external / off).

See [README.md](README.md) (Polish) and [docs/BLUEPRINTS.md](docs/BLUEPRINTS.md).

## Install

HACS custom repository → Integration → restart Home Assistant.

## License

MIT