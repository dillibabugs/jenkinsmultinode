#!/usr/bin/env python3
"""Standard-library unittest suite (requires zero external pip packages)."""

import unittest
from app.service import get_runtime_info, validate_config


class TestService(unittest.TestCase):
    def test_allowed_environments(self):
        for env in ["sandbox", "dev", "stage", "prod1", "prod2"]:
            self.assertTrue(validate_config(env))

    def test_invalid_environment_raises_error(self):
        with self.assertRaises(ValueError):
            validate_config("unknown-env")

    def test_runtime_info_payload(self):
        payload = get_runtime_info(env_name="prod1", region="us-east")
        self.assertEqual(payload["environment"], "prod1")
        self.assertEqual(payload["region"], "us-east")
        self.assertEqual(payload["status"], "HEALTHY")
        self.assertIn("hostname", payload)
        self.assertIn("timestamp_utc", payload)


if __name__ == "__main__":
    unittest.main(verbosity=2)
