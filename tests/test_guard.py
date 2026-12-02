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

    def test_saudi_mobile(self):
        self.assertEqual(inspect('Call +966 50 123 4567')[0], 'Call [SAUDI_MOBILE REDACTED]')

    def test_arabic_secret(self):
        self.assertEqual(inspect('كلمة المرور: example123')[0], '[ARABIC_SECRET REDACTED]')

    def test_quoted_secret(self):
        self.assertEqual(inspect('password="two words"')[0], '[SECRET REDACTED]')

    def test_secret_with_email(self):
        self.assertEqual(inspect('password="demo@example.com"')[0], '[SECRET REDACTED]')
