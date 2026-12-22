import unittest
from src.greet import farewell, greet, shout, whisper


class Greet(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("Ada"), "Hello, Ada!")


class Farewell(unittest.TestCase):
    def test_farewell(self):
        self.assertEqual(farewell("Ada"), "Goodbye, Ada!")

    def test_farewell_rejects_empty_name(self):
        with self.assertRaises(ValueError):
            farewell("")


class Shout(unittest.TestCase):
    def test_shout_returns_uppercase_greeting(self):
        self.assertEqual(shout("Ada"), "HELLO, ADA!")

    def test_shout_rejects_empty_name(self):
        with self.assertRaises(ValueError):
            shout("")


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
