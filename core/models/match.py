class Match:
    def __init__(self, hero: str, kills: int, deaths: int, assists: int, win: bool, duration: int):
        stats = {"kills": kills, "deaths": deaths, "assists": assists, "duration": duration}
        for field, value in stats.items():
            if type(value) is not int:
                raise TypeError(f"{field} must be an integer")
            if value < 0:
                raise ValueError(f"{field} cannot be negative")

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
