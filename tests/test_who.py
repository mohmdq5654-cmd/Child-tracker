"""Sanity tests for the WHO tables and the LMS maths.

Run with:  python -m unittest discover -s tests -v

The point of these tests is that the code reproduces WHO's own published
numbers. If the embedded tables or the formula drift, these fail.
"""

import datetime as dt
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from growth import who  # noqa: E402


class TestMedian(unittest.TestCase):
    def test_median_scores_zero(self):
        # A child exactly at the WHO median has z = 0 and sits on the 50th.
        for indicator, sex, month in [
            ("wfa", "Boy", 12),
            ("lhfa", "Girl", 30),
            ("bfa", "Boy", 48),
            ("hfa", "Girl", 120),
            ("bmi", "Boy", 200),
        ]:
            median = who.value_at_z(indicator, sex, month, 0.0)
            self.assertAlmostEqual(who.zscore(indicator, sex, month, median), 0.0, places=6)
            self.assertAlmostEqual(who.percentile(0.0), 50.0, places=6)


class TestAgainstPublishedCutoffs(unittest.TestCase):
    """Recompute WHO's printed SD columns from L, M, S and compare.

    Values below are copied from the WHO tables themselves, so this checks the
    embedded CSVs against the published files.
    """

    CASES = [
        # indicator, sex, month, WHO SD2neg, WHO SD3neg (copied from the xlsx)
        ("wfa", "Boy", 0, 2.5, 2.1),
        ("wfa", "Boy", 12, 7.7, 6.9),
        ("wfa", "Boy", 60, 14.1, 12.4),
        ("wfa", "Girl", 24, 9.0, 8.1),
        ("lhfa", "Boy", 0, 46.1, 44.2),
        ("lhfa", "Boy", 24, 81.0, 78.0),
        ("lhfa", "Girl", 60, 99.9, 95.2),
        ("hfa", "Boy", 61, 101.082, 96.49),
        ("hfa", "Girl", 120, 125.843, 119.446),
        ("bmi", "Girl", 228, 16.497, 14.724),
    ]

    def test_two_sd(self):
        for indicator, sex, month, sd2, _ in self.CASES:
            computed = who.value_at_z(indicator, sex, month, -2.0)
            self.assertAlmostEqual(computed, sd2, delta=0.06, msg=f"{indicator} {sex} {month}")

    def test_three_sd(self):
        for indicator, sex, month, _, sd3 in self.CASES:
            computed = who.value_at_z(indicator, sex, month, -3.0)
            self.assertAlmostEqual(computed, sd3, delta=0.06, msg=f"{indicator} {sex} {month}")


class TestKnownChildren(unittest.TestCase):
    def test_average_boy_at_one_year(self):
        # WHO median weight-for-age, boys, 12 months = 9.6479 kg.
        z = who.zscore("wfa", "Boy", 12, 9.6479)
        self.assertAlmostEqual(z, 0.0, places=3)

    def test_the_four_point_nine_year_old(self):
        """The case the old app got wrong.

        A boy of 4.9 years (58.8 months) who is 103 cm tall is not short: he is
        around -1.4 z, comfortably inside the normal range. The old app rounded
        his age up to 5 years and compared him with the 5-year median of 110 cm,
        which flagged him as "shorter than average".
        """
        z = who.zscore("lhfa", "Boy", 58.8, 103.0)
        self.assertGreater(z, -2.0)
        self.assertLess(z, 0.0)
        self.assertEqual(who.classify("lhfa", z), "Within the usual range")

    def test_stunting_is_detected(self):
        # 4-year-old boy at 93 cm is well below -2 z: stunted.
        z = who.zscore("lhfa", "Boy", 48, 93.0)
        self.assertLess(z, -2.0)
        self.assertEqual(who.classify("lhfa", z), "Stunted")

    def test_extreme_values_are_extrapolated_not_run_away(self):
        # Far below the 3rd SD the z-score keeps growing but stays linear.
        z = who.zscore("wfa", "Boy", 12, 4.0)
        self.assertLess(z, -3.0)
        self.assertGreater(z, -15.0)


class TestHelpers(unittest.TestCase):
    def test_bmi(self):
        self.assertAlmostEqual(who.bmi(16.0, 103.0), 15.08, places=2)

    def test_age_in_months(self):
        dob = dt.date(2020, 1, 1)
        self.assertAlmostEqual(who.age_in_months(dob, dt.date(2025, 1, 1)), 60.0, delta=0.1)

    def test_indicators_by_age(self):
        self.assertEqual(who.indicators_for(30), ["wfa", "lhfa", "bfa"])
        self.assertEqual(who.indicators_for(120), ["hfa", "bmi"])

    def test_curve_is_monotonic_in_the_middle(self):
        rows = who.curve("wfa", "Boy", 0, 24)
        self.assertEqual(len(rows), 25)
        self.assertLess(rows[0]["p50"], rows[-1]["p50"])


if __name__ == "__main__":
    unittest.main()
