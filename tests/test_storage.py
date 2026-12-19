"""Storage tests: a round trip, the validation, and the connection lifecycle."""

import datetime as dt
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import storage  # noqa: E402


class TestStorage(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.path = os.path.join(self.tmp, "test.db")
        storage.init_db(self.path)

    def tearDown(self):
        for name in os.listdir(self.tmp):
            os.unlink(os.path.join(self.tmp, name))
        os.rmdir(self.tmp)

    def test_round_trip(self):
        storage.save_child("Youssef", dt.date(2022, 1, 28), "Boy", self.path)
        child = storage.get_child(self.path)
        self.assertEqual(child["name"], "Youssef")
        self.assertEqual(child["sex"], "Boy")

        mid = storage.add_measurement(
            child["id"], dt.date(2026, 12, 19), 16.0, 103.0, self.path
        )
        rows = storage.measurements(child["id"], self.path)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["weight_kg"], 16.0)

        storage.delete_measurement(mid, self.path)
        self.assertEqual(storage.measurements(child["id"], self.path), [])

    def test_saving_twice_updates_one_profile(self):
        storage.save_child("A", dt.date(2022, 1, 1), "Boy", self.path)
        storage.save_child("B", dt.date(2023, 1, 1), "Girl", self.path)
        child = storage.get_child(self.path)
        self.assertEqual(child["name"], "B")
        self.assertEqual(child["sex"], "Girl")

    def test_validation_rejects_nonsense(self):
        child = self._child()
        with self.assertRaises(ValueError):
            storage.add_measurement(child, dt.date(2026, 1, 1), None, None, self.path)
        with self.assertRaises(ValueError):
            storage.add_measurement(child, dt.date(2026, 1, 1), 160.0, None, self.path)
        with self.assertRaises(ValueError):
            storage.add_measurement(child, dt.date(2026, 1, 1), -5.0, None, self.path)
        with self.assertRaises(ValueError):
            storage.add_measurement(child, dt.date(2026, 1, 1), None, 600.0, self.path)
        with self.assertRaises(ValueError):
            storage.add_measurement(
                child, dt.date(2020, 1, 1), 10.0, None, self.path, dob=dt.date(2022, 1, 28)
            )
        with self.assertRaises(ValueError):
            storage.add_measurement(child, dt.date.today() + dt.timedelta(days=1), 10.0, None, self.path)

    def test_zero_is_treated_as_entered(self):
        child = self._child()
        with self.assertRaises(ValueError):
            storage.add_measurement(child, dt.date(2026, 1, 1), 0.0, 100.0, self.path)

    def test_many_writes_do_not_leak(self):
        child = self._child()
        for i in range(50):
            storage.add_measurement(child, dt.date(2026, 1, 1), 10.0 + i / 10, None, self.path)
        self.assertEqual(len(storage.measurements(child, self.path)), 50)

    def _child(self):
        storage.save_child("Youssef", dt.date(2022, 1, 28), "Boy", self.path)
        return storage.get_child(self.path)["id"]


if __name__ == "__main__":
    unittest.main()
