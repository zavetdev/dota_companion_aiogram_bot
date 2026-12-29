from core.models.match import Match
from core.services.match_analyzer import MatchAnalyzer


def test_empty_history():
    analyzer = MatchAnalyzer([])

    assert analyzer.win_rate() == 0.0
    assert analyzer.average_kda() == 0.0
    assert analyzer.average_duration() == 0.0
    assert analyzer.filter_by_hero("Pudge") == []
    assert analyzer.filter_by_win(False) == []
    assert analyzer.sort_by_kda() == []
    assert analyzer.sort_by_duration() == []


def test_single_match():
    match = Match("Invoker", 15, 3, 9, False, 2400)
    analyzer = MatchAnalyzer([match])

    assert analyzer.win_rate() == 0.0
    assert analyzer.average_kda() == 8.0
    assert analyzer.average_duration() == 2400


def test_mixed_history():
    pudge = Match("Pudge", 8, 5, 2, True, 3200)
    lina = Match("Lina", 3, 0, 1, False, 2400)
    analyzer = MatchAnalyzer([pudge, lina])

    assert analyzer.win_rate() == 50.0
    assert analyzer.average_kda() == 3.0
    assert analyzer.average_duration() == 2800


def test_all_wins():
    pudge = Match("Pudge", 8, 5, 2, True, 3200)
    lina = Match("Lina", 3, 0, 1, True, 2400)
    analyzer = MatchAnalyzer([pudge, lina])

    assert analyzer.win_rate() == 100.0


def test_all_losses():
    pudge = Match("Pudge", 8, 5, 2, False, 3200)
    lina = Match("Lina", 3, 0, 1, False, 2400)
    analyzer = MatchAnalyzer([pudge, lina])

    assert analyzer.win_rate() == 0.0


def test_filter_by_hero():
    pudge1 = Match("Pudge", 8, 5, 2, True, 3200)
    lina = Match("Lina", 3, 0, 1, False, 2400)
    pudge2 = Match("Pudge", 6, 2, 4, False, 2100)
    analyzer = MatchAnalyzer([pudge1, lina, pudge2])

    assert analyzer.filter_by_hero("Pudge") == [pudge1, pudge2]
    assert analyzer.filter_by_hero("Axe") == []
    assert analyzer.matches == [pudge1, lina, pudge2]


def test_filter_by_result():
    pudge = Match("Pudge", 8, 5, 2, True, 3200)
    lina = Match("Lina", 3, 0, 1, False, 2400)
    analyzer = MatchAnalyzer([pudge, lina])

    assert analyzer.filter_by_win(True) == [pudge]
    assert analyzer.filter_by_win(False) == [lina]
    assert analyzer.matches == [pudge, lina]


def test_sort_by_kda():
    pudge = Match("Pudge", 8, 5, 2, True, 3200)
    lina = Match("Lina", 3, 0, 1, False, 2400)
    analyzer = MatchAnalyzer([pudge, lina])

    assert analyzer.sort_by_kda() == [lina, pudge]
    assert analyzer.sort_by_kda(reverse=False) == [pudge, lina]
    assert analyzer.matches == [pudge, lina]


def test_sort_by_duration():
    pudge = Match("Pudge", 8, 5, 2, True, 3200)
    lina = Match("Lina", 3, 0, 1, False, 2400)
    analyzer = MatchAnalyzer([lina, pudge])

    assert analyzer.sort_by_duration() == [pudge, lina]
    assert analyzer.sort_by_duration(reverse=False) == [lina, pudge]
    assert analyzer.matches == [lina, pudge]


def test_equal_values_keep_original_order():
    axe = Match("Axe", 4, 2, 0, True, 1800)
    lina = Match("Lina", 1, 1, 1, False, 1800)
    analyzer = MatchAnalyzer([axe, lina])

    assert analyzer.sort_by_kda() == [axe, lina]
    assert analyzer.sort_by_duration() == [axe, lina]
