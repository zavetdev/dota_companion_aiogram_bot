from core.models.match import Match


class Player:
    def __init__(self, nickname: str):
        self.nickname = nickname
        self.matches: list[Match] = []

    def add_match(self, match: Match) -> None:
        self.matches.append(match)