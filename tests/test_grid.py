import pathlib, unittest
from collections import Counter

ROOT = pathlib.Path(__file__).parent.parent
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"

class TestGrid(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = (ROOT / "data/grid.txt").read_text().splitlines()
        cls.flat = "".join(cls.rows)

    def test_shape_alternation(self):
        self.assertEqual(len(self.rows), 21)
        for row in self.rows:
            self.assertEqual(len(row), 50)
        for i, ch in enumerate(self.flat):
            self.assertEqual(ch.isalpha(), i % 2 == 0, (i, ch))

    def test_letter_cycle_contiguous(self):
        letters = self.flat[0::2]
        self.assertEqual(len(letters), 525)
        expected = "".join(CYCLE[i % 26] for i in range(525))
        self.assertEqual(letters, expected)
        counts = Counter(letters)
        for ch in "TUVWY":
            self.assertEqual(counts[ch], 21)
        for ch in CYCLE:
            if ch not in "TUVWY":
                self.assertEqual(counts[ch], 20)

    def test_digit_census_and_no_close_repeat(self):
        digits = self.flat[1::2]
        self.assertEqual(len(digits), 525)
        self.assertEqual(Counter(digits), Counter(
            {"0": 52, "1": 51, "2": 61, "3": 58, "4": 54,
             "5": 53, "6": 55, "7": 53, "8": 45, "9": 43}))
        # Batch-01 finding (agents 004/005): no equal digits at lag 1..3
        for lag in (1, 2, 3):
            self.assertEqual(
                sum(1 for i in range(len(digits) - lag)
                    if digits[i] == digits[i + lag]), 0, lag)

if __name__ == "__main__":
    unittest.main()
