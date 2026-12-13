import os
from dataclasses import dataclass

from scripts.validate_config import load_config


@dataclass(frozen=True)
class Settings:
    environment: str
    port: int
    log_level: str


def get_settings(
    config_file=".env.example",
    environ=None,
):
    if environ is None:
        environ = os.environ

    config = load_config(config_file, environ)

    return Settings(
        environment=config["PLATFORM_ENV"],
        port=int(config["APP_PORT"]),
        log_level=config["LOG_LEVEL"],
    )