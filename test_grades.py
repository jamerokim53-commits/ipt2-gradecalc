# test_grades.py - Activity 2
# Run:   python -m pytest -v
#        python -m pytest --cov=grades --cov-report=term-missing
import pytest

from grades import compute_final_grade, remark


# Arrange - Act - Assert
def test_typical_scores():
    prelim, midterm, finals = 80, 85, 90
    result = compute_final_grade(prelim, midterm, finals)
    assert result == pytest.approx(85.6)  # 24 + 25.5 + 36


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

    

# 74.99 is just below the passing mark, 75 is exactly on it
@pytest.mark.parametrize(
    "grade, expected",
    [
        (74.99, "FAILED"),
        (75, "PASSED"),
        (75.01, "PASSED"),
        (0, "FAILED"),
        (100, "PASSED"),
    ],
)
def test_remark_boundary(grade, expected):
    assert remark(grade) == expected


# Invalid scores must raise ValueError in every position
@pytest.mark.parametrize(
    "prelim, midterm, finals",
    [
        (-1, 80, 80),
        (101, 80, 80),
        (80, -1, 80),
        (80, 101, 80),
        (80, 80, -1),
        (80, 80, 101),
    ],
)
def test_invalid_scores_raise_value_error(prelim, midterm, finals):
    with pytest.raises(ValueError):
        compute_final_grade(prelim, midterm, finals)


def test_invalid_score_message():
    with pytest.raises(ValueError, match="0-100"):
        compute_final_grade(-5, 50, 50)


# 77.77*0.3 + 88.88*0.3 + 99.99*0.4 = 89.991 -> rounded to 89.99
def test_result_is_rounded_to_two_decimals():
    assert compute_final_grade(77.77, 88.88, 99.99) == 89.99