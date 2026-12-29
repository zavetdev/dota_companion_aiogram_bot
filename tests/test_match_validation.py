import pytest

from core.models.match import Match


@pytest.mark.parametrize(
    "kills, deaths, assists, duration",
    [
        (-1, 5, 2, 2400),
        (8, -1, 2, 2400),
        (8, 5, -1, 2400),
        (8, 5, 2, -1),
    ],
)
def test_negative_values(kills, deaths, assists, duration):
    with pytest.raises(ValueError):
        Match("Pudge", kills, deaths, assists, True, duration)


@pytest.mark.parametrize(
    "kills, deaths, assists, duration",
    [
        ("8", 5, 2, 2400),
        (8, None, 2, 2400),
        (8, 5, 2.5, 2400),
        (8, 5, 2, True),
    ],
)
def test_wrong_types(kills, deaths, assists, duration):
    with pytest.raises(TypeError):
        Match("Pudge", kills, deaths, assists, True, duration)
