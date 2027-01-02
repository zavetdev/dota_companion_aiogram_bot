from core.models.match import Match


def is_win(player_slot: int, radiant_win: bool) -> bool:
    is_radiant = player_slot < 128
    return is_radiant == radiant_win

def build_heroes_dict(heroes_data: list[dict]) -> dict[int, str]:
    heroes = {}
    for hero in heroes_data:
        hero_id = hero["id"]
        localized_name = hero["localized_name"]
        heroes[hero_id] = localized_name
    return heroes



def map_match(data: dict, heroes: dict[int, str]) -> Match:
    hero_id = data["hero_id"]
    hero_name = heroes.get(hero_id, "Unknown")

    player_slot = data["player_slot"]
    radiant_win = data["radiant_win"]

    win = is_win(player_slot, radiant_win)

    return Match(
        hero=hero_name,
        kills=data["kills"],
        deaths=data["deaths"],
        assists=data["assists"],
        win=win,
        duration=data["duration"],

    )