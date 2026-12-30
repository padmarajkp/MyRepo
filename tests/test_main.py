import unittest

from src.main import greet


class GreetTests(unittest.TestCase):
    def test_greet_includes_name(self):
        self.assertEqual(greet("Ada"), "Hello, Ada!")


if __name__ == "__main__":
    unittest.main()
