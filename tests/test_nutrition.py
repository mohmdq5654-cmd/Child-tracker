"""The nutrition figures have to be traceable and internally consistent."""
import unittest

import content
import nutrition


class TestEnergy(unittest.TestCase):
    def test_schofield_worked_example(self):
        # 4.5 year old boy, 17 kg: 22.706 * 17 + 504.3 = 890.3 kcal BMR,
        # x 1.5 and x 1.7 for the 4-9 activity band.
        low, high = nutrition.energy_from_weight("boy", 4.5, 17.0)
        self.assertEqual((low, high), (1335, 1514))

    def test_activity_band_rises_with_age(self):
        self.assertEqual(nutrition.pal_range(2.0), (1.4, 1.5))
        self.assertEqual(nutrition.pal_range(6.0), (1.5, 1.7))
        self.assertEqual(nutrition.pal_range(14.0), (1.6, 1.8))

    def test_estimate_brackets_the_fao_table(self):
        # FAO/WHO/UNU 2004 Table 4.2: a 4-5 year old boy at 17.7 kg needs
        # 1,360 kcal at average activity. The computed range must contain it.
        low, high = nutrition.energy_from_weight("boy", 4.5, 17.7)
        self.assertLessEqual(low, 1360)
        self.assertGreaterEqual(high, 1360)

    def test_schofield_bands_change_at_three_and_ten(self):
        under3 = nutrition.bmr("girl", 2.0, 12.0)
        over3 = nutrition.bmr("girl", 4.0, 12.0)
        self.assertAlmostEqual(under3, 58.317 * 12 - 31.1, places=1)
        self.assertAlmostEqual(over3, 20.315 * 12 + 485.9, places=1)

    def test_stored_profile_sex_spelling_is_handled(self):
        # storage.py stores 'Boy'/'Girl'; the equations must not care about case
        self.assertEqual(nutrition.bmr("Boy", 4.0, 16.0),
                         nutrition.bmr("boy", 4.0, 16.0))
        self.assertNotEqual(nutrition.bmr("Boy", 4.0, 16.0),
                            nutrition.bmr("Girl", 4.0, 16.0))
        boy = nutrition.targets("s12_16y", "Boy")
        girl = nutrition.targets("s12_16y", "Girl")
        self.assertEqual(boy["iron_mg"], 19)
        self.assertEqual(girl["iron_mg"], 31)

    def test_no_weight_means_no_computed_energy(self):
        self.assertIsNone(nutrition.energy_from_weight("boy", 5.0, None))
        self.assertIsNone(nutrition.energy_from_weight("boy", 5.0, 0))


class TestTargets(unittest.TestCase):
    def test_measured_weight_is_used_and_labelled(self):
        day = nutrition.targets("s3_5y", "boy", 4.5, 17.0)
        self.assertEqual(day["energy_source"], "measured")
        self.assertEqual(day["kcal"], (1335, 1514))

    def test_without_a_measurement_the_band_is_used(self):
        day = nutrition.targets("s3_5y", "boy", 4.5, None)
        self.assertEqual(day["energy_source"], "band")
        self.assertEqual(day["kcal"], (1155, 1360))

    def test_newborn_has_no_calorie_target(self):
        day = nutrition.targets("s0_1m", "girl", 0.1, 4.0)
        self.assertIsNone(day["kcal"])
        self.assertEqual(day["energy_source"], "none")

    def test_infants_under_one_use_the_band_not_the_equation(self):
        day = nutrition.targets("s7_9m", "boy", 0.75, 9.0)
        self.assertEqual(day["energy_source"], "band")
        self.assertEqual(day["kcal"], (700, 900))

    def test_sex_specific_needs_resolve(self):
        boy = nutrition.targets("s12_16y", "boy")
        girl = nutrition.targets("s12_16y", "girl")
        # after puberty girls need more iron than boys, for menstrual losses
        self.assertGreater(girl["iron_mg"], boy["iron_mg"])
        self.assertEqual(boy["calcium_mg"], girl["calcium_mg"])


class TestFoods(unittest.TestCase):
    def test_every_row_carries_its_table_number(self):
        for name, row in nutrition.FOODS.items():
            self.assertIn("table_row", row, name)
            self.assertIn("table_name", row, name)
            self.assertIsInstance(row["kcal"], (int, float), name)

    def test_every_mapped_food_exists_in_the_app(self):
        names = {f["name"] for s in content.STAGES.values() for f in s["foods"]}
        unknown = set(nutrition.FOODS) - names
        self.assertEqual(unknown, set(), f"mapped but not shown: {sorted(unknown)}")

    def test_unmapped_food_gets_nothing_rather_than_a_guess(self):
        self.assertIsNone(nutrition.food("No juice, no honey"))
        self.assertIsNone(nutrition.kcal_of("No juice, no honey"))
        day = nutrition.targets("s2_3y", "boy")
        self.assertEqual(nutrition.good_sources("No juice, no honey", day), [])

    def test_good_source_threshold_is_fifteen_percent(self):
        day = nutrition.targets("s5_8y", "boy")  # iron need 9 mg
        tags = nutrition.good_sources("Koshari", day)  # 1.4 mg per 100 g
        self.assertIn("iron", tags)
        tags = nutrition.good_sources("Banana", day)  # 0.6 mg per 100 g
        self.assertNotIn("iron", tags)


if __name__ == "__main__":
    unittest.main()
