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




class TestBoundaries(unittest.TestCase):
    """The edges that were wrong or untested before."""

    def test_the_five_year_switch(self):
        # 60 months uses the 2006 standards, 60.5 the 2007 reference.
        self.assertEqual(who.indicator_at("height", 60), "lhfa")
        self.assertEqual(who.indicator_at("height", 60.5), "hfa")
        self.assertEqual(who.indicator_at("bmi", 60), "bfa")
        self.assertEqual(who.indicator_at("bmi", 60.5), "bmi")
        self.assertIsNone(who.indicator_at("weight", 61))

        # Both sides score, and the step across the switch is small enough that
        # it does not invent a problem on its own.
        z_before = who.zscore("lhfa", "Boy", 60, 109.0)
        z_after = who.zscore("hfa", "Boy", 60.5, 109.0)
        self.assertLess(abs(z_before - z_after), 0.5)

    def test_age_outside_the_table_is_an_error_not_a_clamp(self):
        with self.assertRaises(ValueError):
            who.zscore("wfa", "Boy", 70, 10.0)
        with self.assertRaises(ValueError):
            who.zscore("hfa", "Boy", 30, 90.0)

    def test_nan_and_infinite_are_rejected(self):
        for bad in (float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                who.zscore("bfa", "Boy", 24, bad)

    def test_extrapolation_below_three_sd(self):
        # At exactly -3 SD the extrapolation is continuous with the LMS curve.
        sd3 = who.value_at_z("wfa", "Boy", 12, -3.0)
        self.assertAlmostEqual(who.zscore("wfa", "Boy", 12, sd3), -3.0, places=6)
        # Below it, the slope is 1/(sd2 - sd3): doubling the distance below SD3
        # doubles the distance below -3 z.
        sd2 = who.value_at_z("wfa", "Boy", 12, -2.0)
        step = sd2 - sd3
        z_a = who.zscore("wfa", "Boy", 12, sd3 - step)
        z_b = who.zscore("wfa", "Boy", 12, sd3 - 2 * step)
        self.assertAlmostEqual(z_a, -4.0, places=6)
        self.assertAlmostEqual(z_b, -5.0, places=6)

    def test_classification_boundaries(self):
        # WHO states cut-offs as strict inequalities: exactly -2 is not stunting.
        self.assertEqual(who.classify("lhfa", -2.0), "Within the usual range")
        self.assertEqual(who.classify("lhfa", -2.01), "Stunted")
        self.assertEqual(who.classify("wfa", -2.0), "Within the usual range")
        self.assertEqual(who.classify("bfa", 1.0), "Within the usual range")
        self.assertEqual(who.classify("bfa", 2.0), "Possible risk of overweight")
        self.assertEqual(who.classify("bfa", 3.01), "Obese")
        self.assertEqual(who.classify("hfa", 3.0), "Within the usual range")
        self.assertEqual(who.classify("hfa", 3.01), "Very tall for age")

    def test_the_5_to_19_labels_are_not_the_under_5_ones(self):
        # A 14-year-old at +1.5 z is overweight under the 2007 reference; the
        # under-5 thresholds would have called that normal.
        self.assertEqual(who.classify("bmi", 1.5), "Overweight")
        self.assertEqual(who.classify("bmi", 2.5), "Obese")
        self.assertEqual(who.classify("bmi", -2.5), "Thinness")
        self.assertEqual(who.classify("bfa", 1.5), "Possible risk of overweight")

    def test_ordinals(self):
        self.assertEqual(who._ordinal(1), "1st")
        self.assertEqual(who._ordinal(2), "2nd")
        self.assertEqual(who._ordinal(3), "3rd")
        self.assertEqual(who._ordinal(11), "11th")
        self.assertEqual(who._ordinal(21), "21st")
        self.assertEqual(who._ordinal(50), "50th")

    def test_spanning_curve_crosses_five_years(self):
        rows = who.curve_spanning("height", "Boy", 48, 72)
        self.assertEqual(rows[0]["month"], 48)
        self.assertEqual(rows[-1]["month"], 72)
        self.assertEqual(len(rows), 25)


class TestTolerances(unittest.TestCase):
    """The 2007 tables print three decimals; the 2006 ones print one."""

    def test_2007_tables_match_to_a_thousandth(self):
        for indicator, sex, month, sd2 in [
            ("hfa", "Boy", 61, 101.082),
            ("hfa", "Girl", 120, 125.843),
            ("bmi", "Girl", 228, 16.497),
        ]:
            self.assertAlmostEqual(
                who.value_at_z(indicator, sex, month, -2.0), sd2, delta=0.001
            )


if __name__ == "__main__":
    unittest.main()
