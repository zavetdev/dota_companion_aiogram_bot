import pytest

from core.models.match import Match


@pytest.mark.parametrize(
    "kills, deaths, assists, expected",
    [
        (8, 5, 2, 2.0),
        (10, 0, 5, 15.0),
        (0, 0, 0, 0.0),
        (0, 5, 10, 2.0),
        (10, 2, 0, 5.0),
        (5, 2, 2, 3.5),
    ]
)
def test_get_kda(kills, deaths, assists, expected):
    match = Match(
        hero="Pudge",
        kills=kills,
        deaths=deaths,
        assists=assists,
        win=True,
        duration=2400
    )

    assert match.get_kda() == expected

