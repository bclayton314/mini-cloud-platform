
import tempfile
import unittest
from pathlib import Path

from scripts.validate_config import load_config


VALID = (
    "PLATFORM_ENV=development\n"
    "APP_PORT=8000\n"
    "LOG_LEVEL=DEBUG\n"
)


class ConfigTests(unittest.TestCase):

    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)

        self.path = Path(directory.name) / ".env"
        self.path.write_text(VALID)

    def test_valid_config(self):
        self.assertEqual(
            load_config(self.path, {})["APP_PORT"],
            "8000",
        )

    def test_environment_override(self):
        self.assertEqual(
            load_config(
                self.path, {"LOG_LEVEL": "INFO"}
            )["LOG_LEVEL"],
            "INFO",
        )

    def test_invalid_port(self):
        with self.assertRaises(ValueError):
            load_config(
                self.path, {"APP_PORT": "70000"}
            )

    def test_missing_setting(self):
        self.path.write_text("APP_PORT=8000\n")

        with self.assertRaises(ValueError):
            load_config(self.path, {})

    def test_duplicate_setting(self):
        self.path.write_text(
            VALID + "APP_PORT=9000\n"
        )

        with self.assertRaises(ValueError):
            load_config(self.path, {})

    def test_unknown_setting(self):
        self.path.write_text(
            VALID + "UNKNOWN=value\n"
        )

        with self.assertRaises(ValueError):
            load_config(self.path, {})


if __name__ == "__main__":
    unittest.main()
