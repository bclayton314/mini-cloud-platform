
import unittest

from fastapi.testclient import TestClient

from apps.platform_api.main import app


class PlatformAPITests(unittest.TestCase):

    def setUp(self):
        self.client = TestClient(app)
        self.addCleanup(self.client.close)

    def test_root_status_code(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)

    def test_root_response(self):
        response = self.client.get("/")

        self.assertEqual(
            response.json(),
            {
                "service": "platform-api",
                "version": "0.1.0",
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

        self.assertIn("/", schema["paths"])
        self.assertIn("/health", schema["paths"])

    def test_unsupported_http_method(self):
        response = self.client.post("/health")

        self.assertEqual(response.status_code, 405)


if __name__ == "__main__":
    unittest.main()
