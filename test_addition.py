from addition import add


def test_add_positive_numbers():
    assert add(2, 3) == 5


def test_add_negative_and_zero():
    assert add(-4, 4) == 0
    assert add(0, 0) == 0
