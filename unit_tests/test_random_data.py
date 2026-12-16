import unittest
from utils.random_data import generate_random_email, generate_random_password

class RegistrationDataTests(unittest.TestCase):
    def test_email_uses_reserved_domain_and_is_unique(self):
        emails = {generate_random_email() for _ in range(30)}
        self.assertEqual(len(emails), 30)
        self.assertTrue(all(email.endswith("@example.com") for email in emails))
    def test_password_meets_complexity(self):
        for _ in range(30):
            value = generate_random_password()
            self.assertEqual(len(value), 19)
            for check in (str.islower, str.isupper, str.isdigit):
                self.assertTrue(any(check(ch) for ch in value))
            self.assertTrue(any(ch in "!@#$" for ch in value))
