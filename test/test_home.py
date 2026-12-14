import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient


class HomePageTest(unittest.TestCase):
    def test_home_page_renders(self):
        with patch("app.observability.initialize"):
            from app.main import app

        with TestClient(app) as client:
            response = client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn("text/html", response.headers["content-type"])


if __name__ == "__main__":
    unittest.main()
