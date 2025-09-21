import unittest
from app import add_numbers

class TestApp(unittest.TestCase):

    def test_add_numbers_success(self):
        """Test that the function adds numbers correctly."""
        self.assertEqual(add_numbers(5, 10), 15)
        self.assertEqual(add_numbers(-1, 1), 0)

    def test_add_numbers_type_error(self):
        """Test that the function raises a TypeError for non-numeric input."""
        with self.assertRaises(TypeError):
            add_numbers('a', 5)