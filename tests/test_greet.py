import unittest
from src.greet import farewell, greet


class Greet(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("Ada"), "Hello, Ada!")


class Farewell(unittest.TestCase):
    def test_farewell(self):
        self.assertEqual(farewell("Ada"), "Goodbye, Ada!")

    def test_farewell_rejects_empty_name(self):
        with self.assertRaises(ValueError):
            farewell("")


if __name__ == "__main__":
    unittest.main()
