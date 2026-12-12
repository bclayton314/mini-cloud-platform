
import argparse
import os
from pathlib import Path

KEYS = {"PLATFORM_ENV", "APP_PORT", "LOG_LEVEL"}


def load_config(path, environ):
    config = {}

    for number, raw in enumerate(
        Path(path).read_text().splitlines(), 1
    ):
        line = raw.strip()

        if not line or line.startswith("#"):
            continue

        key, separator, value = line.partition("=")
        key, value = key.strip(), value.strip()

        if not separator or key not in KEYS or key in config:
            raise ValueError(
                f"Invalid or duplicate setting on line {number}"
            )

        config[key] = value

    # Environment variables take precedence over file values.
    for key in KEYS:
        if key in environ:
            config[key] = environ[key]

    missing = KEYS - config.keys()

    if missing:
        raise ValueError(
            f"Missing settings: {', '.join(sorted(missing))}"
        )

    if config["PLATFORM_ENV"] not in {
        "development", "staging", "production"
    }:
        raise ValueError("Invalid PLATFORM_ENV")

    if (
        not config["APP_PORT"].isascii()
        or not config["APP_PORT"].isdigit()
    ):
        raise ValueError(
            "APP_PORT must be an integer from 1 to 65535"
        )

    if not 1 <= int(config["APP_PORT"]) <= 65535:
        raise ValueError(
            "APP_PORT must be an integer from 1 to 65535"
        )

    if config["LOG_LEVEL"] not in {
        "DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"
    }:
        raise ValueError("Invalid LOG_LEVEL")

    return config


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", default=".env.example")
    args = parser.parse_args()

    try:
        config = load_config(args.file, os.environ)
    except (OSError, ValueError) as error:
        parser.exit(
            1, f"Configuration validation failed: {error}\n"
        )

    print(f"Configuration valid: {config['PLATFORM_ENV']}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
