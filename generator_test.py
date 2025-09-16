import unittest
from password_generator import generating_password
from unittest.mock import patch

class PasswordTestCase(unittest.TestCase):
    @patch("secrets.choice", lambda _: "x")
    def test_positive_number(self):
        result = generating_password("abc", 5)
        self.assertEqual(result, "platform: abc, password: xxxxx")

    def test_negative_number(self):
        result = generating_password("abc", -5)
        self.assertEqual(result, "Length of password can`t be a negative number")

    def test_letter(self):
        result = generating_password("abc", "5")
        self.assertEqual(result, "Print a number")

if __name__ == "__main__":
    unittest.main()