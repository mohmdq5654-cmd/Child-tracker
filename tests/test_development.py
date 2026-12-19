"""The development screen has to cover every age the app offers, and say
something usable at each one."""
import unittest

import content
import development


class TestCoverage(unittest.TestCase):
    def test_every_stage_has_an_entry(self):
        self.assertEqual(set(development.DEVELOPMENT), set(content.STAGES))

    def test_every_entry_is_complete(self):
        for key, entry in development.DEVELOPMENT.items():
            self.assertTrue(entry["physical"].strip(), key)
            self.assertTrue(entry["mental"].strip(), key)
            self.assertTrue(entry["social"].strip(), key)
            self.assertGreaterEqual(len(entry["support"]), 2, key)
            self.assertGreaterEqual(len(entry["milestones"]), 3, key)
            self.assertTrue(entry["cdc_age"], key)

    def test_unknown_stage_falls_back_instead_of_raising(self):
        self.assertEqual(development.for_stage("nope"), development.DEVELOPMENT["s0_1m"])


class TestDoctorLine(unittest.TestCase):
    def test_names_the_milestones_and_sends_them_to_a_doctor(self):
        line = development.doctor_line(development.for_stage("s7_9m"))
        self.assertIn("sits without support", line)
        self.assertIn("doctor", line)
        self.assertIn("lost", line.lower().replace("gone backwards", "lost"))

    def test_reads_as_a_sentence(self):
        for key, entry in development.DEVELOPMENT.items():
            line = development.doctor_line(entry)
            self.assertTrue(line.endswith("."), key)
            self.assertNotIn("can sits", line, key)
            self.assertNotIn("  ", line, key)


if __name__ == "__main__":
    unittest.main()
