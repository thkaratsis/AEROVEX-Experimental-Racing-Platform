import csv
import math
import tempfile
import unittest
from pathlib import Path
from engineering.calculations.drivetrain import speed_kmh, ackermann_outer_deg
from engineering.mass_analysis.mass_budget import summarize


class CalculationTests(unittest.TestCase):
    def test_speed(self):
        self.assertAlmostEqual(speed_kmh(400, 70), 5.277875658, places=7)
        self.assertAlmostEqual(speed_kmh(400, 70, 2), speed_kmh(400, 70) / 2)

    def test_ackermann(self):
        outer = ackermann_outer_deg(35, 260, 190)
        self.assertLess(outer, 35)
        self.assertAlmostEqual(1 / math.tan(math.radians(outer)) - 1 / math.tan(math.radians(35)), 190 / 260)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            speed_kmh(400, 70, 0)

    def test_unknown_mass_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "mass.csv"
            path.write_text("item,quantity,unit_mass_g\nwheel,4,10\nmotor,1,\n", encoding="utf-8")
            self.assertEqual(summarize(path), (40.0, ["motor"]))


if __name__ == "__main__":
    unittest.main()
