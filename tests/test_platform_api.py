
import json
import logging
import tempfile
import unittest
from pathlib import Path

from fastapi.testclient import TestClient

from apps.platform_api.config import get_settings
from apps.platform_api.logging_config import JsonFormatter
from apps.platform_api.main import create_app


class PlatformAPITests(unittest.TestCase):

    def setUp(self):
        self.settings = get_settings(
            ".env.example",
            environ={},
        )

        self.app = create_app(self.settings)

        self.client = TestClient(self.app)
        self.client.__enter__()

        self.addCleanup(
            self.client.__exit__,
            None,
            None,
            None,
        )

    def test_root_status_code(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)

    def test_root_response(self):
        response = self.client.get("/")

        self.assertEqual(
            response.json(),
            {
                "service": "platform-api",
                "version": "0.2.0",
                "message": "Mini Cloud Platform is running",
            },
        )

    def test_health_endpoint(self):
        response = self.client.get("/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {
                "status": "healthy",
                "service": "platform-api",
            },
        )

    def test_unknown_endpoint(self):
        response = self.client.get("/unknown")

        self.assertEqual(response.status_code, 404)

    def test_openapi_schema(self):
        response = self.client.get("/openapi.json")

        self.assertEqual(response.status_code, 200)

        schema = response.json()

        for path in ("/", "/health", "/live", "/ready"):
            self.assertIn(path, schema["paths"])

    def test_unsupported_http_method(self):
        response = self.client.post("/health")

        self.assertEqual(response.status_code, 405)

    def test_liveness(self):
        response = self.client.get("/live")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json()["status"],
            "alive",
        )

    def test_readiness(self):
        response = self.client.get("/ready")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json()["status"],
            "ready",
        )

    def test_not_ready(self):
        self.app.state.ready = False

        response = self.client.get("/ready")

        self.assertEqual(response.status_code, 503)
        self.assertEqual(
            response.json()["status"],
            "not_ready",
        )

        # An unready application can still be alive.
        response = self.client.get("/live")
        self.assertEqual(response.status_code, 200)

    def test_runtime_configuration(self):
        settings = get_settings(
            ".env.example",
            environ={
                "PLATFORM_ENV": "staging",
                "APP_PORT": "9000",
                "LOG_LEVEL": "INFO",
            },
        )

        with TestClient(create_app(settings)) as client:
            config = client.app.state.settings

            self.assertEqual(config.environment, "staging")
            self.assertEqual(config.port, 9000)
            self.assertEqual(config.log_level, "INFO")

    def test_invalid_runtime_configuration(self):
        with self.assertRaises(ValueError):
            get_settings(
                ".env.example",
                environ={"APP_PORT": "70000"},
            )


class LoggingTests(unittest.TestCase):

    def test_json_log_format(self):
        record = logging.LogRecord(
            name="platform-api",
            level=logging.INFO,
            pathname=__file__,
            lineno=1,
            msg="request_completed",
            args=(),
            exc_info=None,
        )

        record.method = "GET"
        record.status_code = 200

        result = json.loads(
            JsonFormatter().format(record)
        )

        self.assertEqual(result["level"], "INFO")
        self.assertEqual(result["service"], "platform-api")
        self.assertEqual(result["method"], "GET")
        self.assertEqual(result["status_code"], 200)
        self.assertIn("timestamp", result)


if __name__ == "__main__":
    unittest.main()
