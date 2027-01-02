import asyncio

from core.api.opendota_client import OpenDotaClient
from core.models.player import Player
from core.services.match_mapper import build_heroes_dict, map_match
from core.main import run_menu


async def load_player(account_id: int) -> Player | None:
    client = OpenDotaClient()
    matches = await client.get_recent_matches(account_id)
    heroes_data = await client.get_heroes()
    heroes = build_heroes_dict(heroes_data)
    player = Player("draxc")
    for data in matches:
        result = map_match(data, heroes)
        player.add_match(result)
    return player
    

def ask_account_id() -> int | None:
    while True:
        value = input("Dota 2 Account ID (0 to exit): ").strip()
        if value == "0":
            return None
        if value.isdecimal() and len(value) <= 10 and 0 < int(value) < 2**32:
            return int(value)
        print("Enter a numeric Dota 2 Account ID, not a Steam profile URL or SteamID64.")


async def main() -> None:
    print("\n========== DOTA COMPANION | OpenDota ==========")
    account_id = ask_account_id()
    if account_id is None:
        return

    print("Loading matches...")
    player = await load_player(account_id)
    if player is None:
        print("Could not load player data.")
    elif not player.matches:
        print("No public matches found for this account.")
    else:
        run_menu(player)


if __name__ == "__main__":
    asyncio.run(main())
