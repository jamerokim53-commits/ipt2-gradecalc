# test_grades.py - Activity 2
# Run:   python -m pytest -v
#        python -m pytest --cov=grades --cov-report=term-missing
import pytest

from grades import compute_final_grade, remark


# Arrange - Act - Assert
def test_typical_scores():
    prelim, midterm, finals = 80, 85, 90
    result = compute_final_grade(prelim, midterm, finals)
    assert result == pytest.approx(85.5)  # 24 + 25.5 + 36


# Expected values worked out by hand:
#   70,80,90   -> 21 + 24 + 36      = 81.0
#   75,75,75   -> 22.5 + 22.5 + 30  = 75.0
#   60,70,80   -> 18 + 21 + 32      = 71.0
#   90,95,100  -> 27 + 28.5 + 40    = 95.5
@pytest.mark.parametrize(
    "prelim, midterm, finals, expected",
    [
        (70, 80, 90, 81.0),
        (75, 75, 75, 75.0),
        (60, 70, 80, 71.0),
        (90, 95, 100, 95.5),
    ],
)
def test_normal_values(prelim, midterm, finals, expected):
    assert compute_final_grade(prelim, midterm, finals) == pytest.approx(expected)


def test_all_zero_scores():
    assert compute_final_grade(0, 0, 0) == pytest.approx(0.0)


def test_all_perfect_scores():
    assert compute_final_grade(100, 100, 100) == pytest.approx(100.0)