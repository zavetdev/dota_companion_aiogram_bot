from core.models.match import Match


class MatchAnalyzer:
    def __init__(self, matches: list[Match]):
        self.matches = matches

    def win_rate(self) -> float:
        if not self.matches:
            return 0.0
        wins = 0
        for match in self.matches:
            if match.win:
                wins += 1
        return (wins / len(self.matches)) * 100

    def average_kda(self) -> float:
        if not self.matches:
            return 0.0
        total_kda = 0
        for match in self.matches:
            total_kda += match.get_kda()
        return total_kda / len(self.matches)

    def average_duration(self) -> float:
        if not self.matches:
            return 0.0
        total_duration = 0
        for match in self.matches:
            total_duration += match.duration
        return total_duration / len(self.matches)

    def filter_by_hero(self, hero: str) -> list[Match]:
        return [match for match in self.matches if match.hero == hero]

    def filter_by_win(self, win: bool) -> list[Match]:
        return [match for match in self.matches if match.win == win]

    def sort_by_kda(self, reverse: bool = True) -> list[Match]:
        return sorted(self.matches, key=lambda match: match.get_kda(), reverse=reverse)

    def sort_by_duration(self, reverse: bool = True) -> list[Match]:
        return sorted(self.matches, key=lambda match: match.duration, reverse=reverse)