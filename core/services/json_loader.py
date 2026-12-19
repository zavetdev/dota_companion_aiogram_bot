import json

from core.models.match import Match


def load_matches(file_path: str) -> list[Match]:
    with open(file_path, 'r', encoding="utf-8") as file:
        data = json.load(file)
        return [Match(**match) for match in data]