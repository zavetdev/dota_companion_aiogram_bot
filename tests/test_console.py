from unittest.mock import patch

from core.main import main
from core.models.match import Match


def run_menu(answers, capsys):
    pudge = Match("Pudge", 8, 5, 2, True, 3200)
    ember = Match("Ember Spirit", 15, 3, 9, False, 2400)

    with patch("core.main.load_matches", return_value=[pudge, ember]):
        with patch("builtins.input", side_effect=answers):
            main()

    return capsys.readouterr().out


def test_statistics(capsys):
    output = run_menu(["1", "0"], capsys)

    assert "Total matches: 2 | Wins: 1 | Losses: 1" in output
    assert "Win rate: 50.00%" in output
    assert "Average KDA: 5.00" in output
    assert "Average duration: 46.67 min" in output


def test_history(capsys):
    output = run_menu(["2", "0"], capsys)

    assert "8/5/2" in output
    assert "53:20" in output
    assert "15/3/9" in output
    assert "40:00" in output


def test_search_by_hero(capsys):
    output = run_menu(["3", "  ember spirit  ", "0"], capsys)

    assert "15/3/9" in output
    assert "8/5/2" not in output


def test_unknown_hero(capsys):
    output = run_menu(["3", "Tiny", "0"], capsys)

    assert "No matches found" in output


def test_show_wins(capsys):
    output = run_menu(["4", "1", "0"], capsys)

    assert "WIN" in output
    assert "LOSS" not in output


def test_show_losses(capsys):
    output = run_menu(["4", "2", "0"], capsys)

    assert "LOSS" in output
    assert "WIN" not in output


def test_sort_by_kda(capsys):
    descending = run_menu(["5", "", "0"], capsys)
    ascending = run_menu(["5", "2", "0"], capsys)

    assert descending.index("Ember Spirit") < descending.index("Pudge")
    assert ascending.index("Pudge") < ascending.index("Ember Spirit")


def test_sort_by_duration(capsys):
    descending = run_menu(["6", "", "0"], capsys)
    ascending = run_menu(["6", "2", "0"], capsys)

    assert descending.index("Pudge") < descending.index("Ember Spirit")
    assert ascending.index("Ember Spirit") < ascending.index("Pudge")


def test_invalid_choice_returns_to_menu(capsys):
    output = run_menu(["x", "1", "0"], capsys)

    assert "Invalid choice" in output
    assert "Win rate: 50.00%" in output


def test_invalid_result(capsys):
    output = run_menu(["4", "x", "0"], capsys)

    assert "Invalid result" in output


def test_invalid_order(capsys):
    output = run_menu(["5", "x", "0"], capsys)

    assert "Invalid order" in output
