"""Unit tests for Gradebook."""

import math
import unittest

from gradebook import Gradebook


class TestGradebook(unittest.TestCase):
    def setUp(self) -> None:
        self.gb = Gradebook()

    def test_add_student_and_duplicate_handling(self) -> None:
        self.assertTrue(self.gb.add_student("Alice"))
        self.assertFalse(self.gb.add_student("Alice"))
        self.assertEqual(self.gb.get_all_students(), ["Alice"])

    def test_rejects_empty_student_name(self) -> None:
        with self.assertRaises(ValueError):
            self.gb.add_student("   ")

    def test_add_grade_and_get_average(self) -> None:
        self.gb.add_student("Alice")
        self.assertTrue(self.gb.add_grade("Alice", 90))
        self.assertTrue(self.gb.add_grade("Alice", 85.5))
        self.assertAlmostEqual(self.gb.get_average("Alice"), 87.75)

    def test_missing_student_and_empty_grades(self) -> None:
        self.assertFalse(self.gb.add_grade("Ghost", 100))
        self.assertIsNone(self.gb.get_average("Ghost"))
        self.gb.add_student("Bob")
        self.assertIsNone(self.gb.get_average("Bob"))

    def test_rejects_invalid_grades(self) -> None:
        self.gb.add_student("Alice")
        for bad in (True, False, "95", math.nan, math.inf, -math.inf):
            with self.assertRaises(ValueError):
                self.gb.add_grade("Alice", bad)  # type: ignore[arg-type]

    def test_class_average_and_student_order(self) -> None:
        self.assertIsNone(self.gb.get_class_average())
        self.gb.add_student("Alice")
        self.gb.add_student("Bob")
        self.gb.add_grade("Alice", 100)
        self.gb.add_grade("Bob", 80)
        self.assertEqual(self.gb.get_all_students(), ["Alice", "Bob"])
        self.assertAlmostEqual(self.gb.get_class_average(), 90.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
