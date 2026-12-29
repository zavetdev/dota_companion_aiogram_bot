from core.models.player import Player
from core.models.match import Match


def test_create_player():
    player = Player("draxc")

    assert player.nickname == "draxc"

def test_empty_match_history():
    player = Player("draxc")

    assert player.matches == []

def test_add_match():
    player = Player("draxc")
    match = Match("Pudge", 8, 5, 2, True, 2400)

    player.add_match(match)

    assert player.matches == [match]

def test_add_multiple_matches():
    player = Player("draxc")
    match1 = Match("Pudge", 8, 5, 2, True, 2400)
    match2 = Match("Earthshaker", 10, 6, 3, False, 2600)

    player.add_match(match1)
    player.add_match(match2)

    assert player.matches == [match1, match2]

def test_independent_match_history():
    player1 = Player("draxc")
    player2 = Player("zavet")

    match = Match("Pudge", 8, 5, 2, True, 2400)

    player1.add_match(match)

    assert player1.matches == [match]
    assert player2.matches == []