"""Simple student gradebook utility (Python 3.9+ stdlib)."""

import math
from typing import Dict, List, Optional, Union

Number = Union[int, float]


class Gradebook:
    """In-memory store mapping student names to numeric grade lists."""

    def __init__(self) -> None:
        self.students: Dict[str, List[float]] = {}

    def add_student(self, name: str) -> bool:
        """Register a new student. Returns True if added, False if already present."""
        cleaned = name.strip() if isinstance(name, str) else ""
        if not cleaned:
            raise ValueError("Student name must be a non-empty string.")
        if cleaned not in self.students:
            self.students[cleaned] = []
            return True
        print(f"Student {cleaned} already exists.")
        return False

    def add_grade(self, name: str, grade: Number) -> bool:
        """Append a finite numeric grade for an existing student."""
        if isinstance(grade, bool) or not isinstance(grade, (int, float)) or not math.isfinite(grade):
            raise ValueError(f"Grade must be a finite number, got {grade!r}.")
        if name in self.students:
            self.students[name].append(float(grade))
            return True
        print(f"Student {name} does not exist.")
        return False

    def get_average(self, name: str) -> Optional[float]:
        """Return the arithmetic mean of a student's grades, or None if unavailable."""
        grades = self.students.get(name)
        if grades:
            return sum(grades) / len(grades)
        print(f"No grades available for student {name}.")
        return None

    def get_class_average(self) -> Optional[float]:
        """Return the arithmetic mean across all recorded grades, or None if empty."""
        all_grades = [g for grades in self.students.values() for g in grades]
        if not all_grades:
            return None
        return sum(all_grades) / len(all_grades)

    def get_all_students(self) -> List[str]:
        """Return all registered student names in insertion order."""
        return list(self.students.keys())
