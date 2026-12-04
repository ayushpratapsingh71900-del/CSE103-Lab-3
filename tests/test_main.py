"""Basic tests for src/main.py."""

import unittest

from src.main import greet


class TestGreet(unittest.TestCase):
    def test_greet_with_name(self):
        self.assertEqual(greet("Ayush"), "Hello, Ayush!")

    def test_greet_default_name(self):
        self.assertEqual(greet(), "Hello, Student!")


if __name__ == "__main__":
    unittest.main()
