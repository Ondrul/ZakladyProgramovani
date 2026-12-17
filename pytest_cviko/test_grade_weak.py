import pytest
from grade_calculator_bad import calculate_grade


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

def test_boundary_90():
    assert calculate_grade(90) == "A"

def test_boundary_89():
    assert calculate_grade(89) == "B"

def test_boundary_80():
    assert calculate_grade(80) == "B"

def test_boundary_70():
    assert calculate_grade(70) == "C"

def test_boundary_60():
    assert calculate_grade(60) == "D"

# Testování neplatných hodnot
import pytest

def test_negative_score():
    with pytest.raises(ValueError):
        calculate_grade(-1)

def test_score_above_100():
    with pytest.raises(ValueError):
        calculate_grade(101)

def test_string_input():
    with pytest.raises(ValueError):
        calculate_grade("90")

def test_float_input():
    with pytest.raises(ValueError):
        calculate_grade(90.5)
