import unittest
from validators import validate_track_number


class TestTrackNumber(unittest.TestCase):

    def test_valid_number(self):
        self.assertTrue(validate_track_number("497-021869561"))

    def test_empty_number(self):
        self.assertFalse(validate_track_number(""))

    def test_letters(self):
        self.assertFalse(validate_track_number("abcdef"))

    def test_special_symbols(self):
        self.assertFalse(validate_track_number("123@456"))


if __name__ == "__main__":
    unittest.main()