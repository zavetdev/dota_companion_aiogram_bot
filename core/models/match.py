class Match:
    def __init__(self, hero: str, kills: int, deaths: int, assists: int, win: bool, duration: int):
        self.hero = hero
        self.kills = kills
        self.deaths = deaths
        self.assists = assists
        self.win = win
        self.duration = duration

    def get_kda(self) -> float:
        if self.deaths == 0:
            return float(self.kills + self.assists)
        return (self.kills + self.assists) / self.deaths
