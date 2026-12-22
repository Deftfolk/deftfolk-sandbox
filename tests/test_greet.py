import unittest
from src.greet import greet, whisper


class Greet(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("Ada"), "Hello, Ada!")


class Whisper(unittest.TestCase):
    def test_whisper_returns_lowercase_greeting_with_ellipsis(self):
        self.assertEqual(whisper("Ada"), "hello, ada...")

    def test_whisper_rejects_empty_name(self):
        with self.assertRaises(ValueError):
            whisper("")

    def test_whisper_rejects_whitespace_only_name(self):
        with self.assertRaises(ValueError):
            whisper("   \t\n")


if __name__ == "__main__":
    unittest.main()
