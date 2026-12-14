
import argparse

import uvicorn

from apps.platform_api.config import get_settings
from apps.platform_api.main import create_app


def main():
    parser = argparse.ArgumentParser(
        description="Start the Platform API"
    )

    parser.add_argument(
        "--file",
        default=".env.example",
        help="Path to the platform configuration file",
    )

    parser.add_argument(
        "--host",
        default="127.0.0.1",
        help="Network interface to bind to",
    )

    args = parser.parse_args()

    try:
        settings = get_settings(args.file)
    except (OSError, ValueError) as error:
        parser.exit(
            1,
            f"Configuration validation failed: {error}\n",
        )

    uvicorn.run(
        create_app(settings),
        host=args.host,
        port=settings.port,
        log_level=settings.log_level.lower(),
        access_log=False,
    )


if __name__ == "__main__":
    main()
