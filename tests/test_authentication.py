import contextlib
import io
import unittest
from unittest.mock import patch

from authentication import Authentication


class TestAuthentication(unittest.TestCase):

    def setUp(self):
        self.auth = Authentication()

    def test_three_failed_attempts_start_five_minute_lockout(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertFalse(self.auth.authenticate("wrong", "wrong"))
            self.assertFalse(self.auth.authenticate("wrong", "wrong"))
            with patch("authentication.time.monotonic", return_value=100):
                self.assertFalse(self.auth.authenticate("wrong", "wrong"))

        self.assertEqual(self.auth.failed_attempts, 3)
        self.assertEqual(self.auth.locked_until, 400)

    def test_attempt_during_lockout_is_rejected(self):
        self.auth.failed_attempts = self.auth.max_attempts
        self.auth.locked_until = 400

        with patch("authentication.time.monotonic", side_effect=[101, 101]):
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertFalse(
                    self.auth.authenticate(self.auth.username, self.auth.password)
                )

        self.assertEqual(self.auth.locked_until, 400)

    def test_lockout_expiry_resets_attempts_and_allows_login(self):
        self.auth.failed_attempts = self.auth.max_attempts
        self.auth.locked_until = 400

        with patch("authentication.time.monotonic", return_value=400):
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertTrue(
                    self.auth.authenticate(self.auth.username, self.auth.password)
                )

        self.assertIsNone(self.auth.locked_until)
        self.assertEqual(self.auth.failed_attempts, 0)


if __name__ == "__main__":
    unittest.main()
