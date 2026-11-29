import unittest
from datetime import datetime
from booking import validate_interval, overlaps

def at(value):
    return datetime.fromisoformat("2026-12-01T" + value)

class BookingTests(unittest.TestCase):
    def test_interval_boundaries(self):
        cases = [
            ("09:00", "10:00", True), ("17:00", "21:00", True),
            ("10:00", "10:59", False), ("10:00", "14:01", False),
            ("08:59", "10:00", False), ("20:00", "21:01", False),
            ("12:00", "12:00", False), ("13:00", "12:00", False),
        ]
        for start, end, expected in cases:
            with self.subTest(start=start, end=end):
                self.assertEqual(validate_interval(at(start), at(end))[0], expected)

    def test_cross_day_rejected(self):
        self.assertFalse(validate_interval(at("20:00"), datetime(2026, 12, 2, 0, 0))[0])

    def test_overlap_cases(self):
        cases = [
            ("10:00", "12:00", "11:00", "13:00", True),
            ("10:00", "11:00", "11:00", "12:00", False),
            ("11:00", "12:00", "10:00", "11:00", False),
            ("10:00", "14:00", "11:00", "12:00", True),
            ("10:00", "12:00", "10:00", "12:00", True),
            ("09:00", "10:00", "15:00", "16:00", False),
        ]
        for a, b, c, d, expected in cases:
            with self.subTest(intervals=(a,b,c,d)):
                self.assertEqual(overlaps(at(a), at(b), at(c), at(d)), expected)

if __name__ == "__main__":
    unittest.main()
