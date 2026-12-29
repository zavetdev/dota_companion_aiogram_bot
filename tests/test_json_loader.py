import json

import pytest

from core.models.match import Match
from core.services.json_loader import load_matches


def test_load_matches(tmp_path):
    path = tmp_path / "matches.json"
    path.write_text("""
    [
        {"hero": "Pudge", "kills": 8, "deaths": 5, "assists": 2, "win": true, "duration": 2400},
        {"hero": "Lina", "kills": 0, "deaths": 0, "assists": 3, "win": false, "duration": 900}
    ]
    """, encoding="utf-8")

    matches = load_matches(str(path))

    assert len(matches) == 2
    assert isinstance(matches[0], Match)
    assert matches[0].hero == "Pudge"
    assert matches[0].get_kda() == 2.0
    assert matches[0].win is True
    assert matches[0].duration == 2400
    assert matches[1].hero == "Lina"
    assert matches[1].get_kda() == 3.0
    assert matches[1].win is False
    assert matches[1].duration == 900


def test_empty_history(tmp_path):
    path = tmp_path / "matches.json"
    path.write_text("[]", encoding="utf-8")

    assert load_matches(str(path)) == []


def test_missing_file(tmp_path):
    path = tmp_path / "missing.json"

    with pytest.raises(FileNotFoundError):
        load_matches(str(path))


def test_broken_json(tmp_path):
    path = tmp_path / "matches.json"
    path.write_text("[{", encoding="utf-8")

    with pytest.raises(json.JSONDecodeError):
        load_matches(str(path))


@pytest.mark.parametrize("content", ['[{"hero": "Pudge"}]', "[null]", "null"])
def test_invalid_match_data(tmp_path, content):
    path = tmp_path / "matches.json"
    path.write_text(content, encoding="utf-8")

    with pytest.raises(TypeError):
        load_matches(str(path))
