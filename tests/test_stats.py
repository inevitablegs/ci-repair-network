from stats import mean, spread


def test_mean():
    assert mean([10, 20, 30]) == 20


def test_spread():
    assert spread([3, 9, 4]) == 6
