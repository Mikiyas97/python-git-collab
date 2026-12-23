from subtraction import subtract


def test_subtract_positive_numbers():
    assert subtract(10, 4) == 6


def test_subtract_negative_and_zero():
    assert subtract(0, 5) == -5
    assert subtract(-3, -7) == 4
