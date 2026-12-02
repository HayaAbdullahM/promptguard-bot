import unittest
from guard import inspect

class GuardTests(unittest.TestCase):
    def test_email(self):
        self.assertEqual(inspect('Contact demo@example.com'), ('Contact [EMAIL REDACTED]', [('email', 1)]))
    def test_secret(self):
        self.assertEqual(inspect('token=example123')[0], '[SECRET REDACTED]')
    def test_clean(self):
        self.assertEqual(inspect('Explain Python'), ('Explain Python', []))
    def test_key(self):
        self.assertEqual(inspect('-----BEGIN PRIVATE KEY-----\nexample\n-----END PRIVATE KEY-----')[0], '[PRIVATE_KEY REDACTED]')
