import pytest
from grade_calculator import calculate_grade


@pytest.mark.parametrize("score, expected", [
    (95, "A"),
    (85, "B"),
    (75, "C"),
    (65, "D"),
    (50, "F"),
])
def test_calculate_grade(score, expected):
    assert calculate_grade(score) == expected


@pytest.mark.parametrize("score, expected", [
    (90, "A"),
    (89, "B"),
    (0, "F"),
    (100, "A"),
])
def test_grade_boundaries(score, expected):
    assert calculate_grade(score) == expected

@pytest.mark.parametrize("score", [
    85.5,
    "90",
    None,
])
def test_invalid_type(score):
    with pytest.raises(ValueError):
        calculate_grade(score)

@pytest.mark.parametrize("score", [
    -1,
    101,
])
def test_score_out_of_range(score):
    with pytest.raises(ValueError):
        calculate_grade(score)
