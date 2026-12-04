import unittest

from app import message


class TestMessage(unittest.TestCase):
    def test_message_has_version(self):
        self.assertEqual(message("v2"), "Hello from do-cicd-demo (v2)")


if __name__ == "__main__":
    unittest.main()
