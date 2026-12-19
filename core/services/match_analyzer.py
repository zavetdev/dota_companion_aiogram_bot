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