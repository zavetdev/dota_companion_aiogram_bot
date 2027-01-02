from collections import Counter
from pathlib import Path

from core.models.match import Match
from core.models.player import Player
from core.services.json_loader import load_matches
from core.services.match_analyzer import MatchAnalyzer


def show_menu() -> None:
    print(
        "\n========== DOTA COMPANION ==========\n"
        "1. Show statistics\n"
        "2. Show all matches\n"
        "3. Filter by hero\n"
        "4. Filter by result\n"
        "5. Sort by KDA\n"
        "6. Sort by duration\n"
        "0. Exit"
    )


def show_stats(player: Player, analyzer: MatchAnalyzer) -> None:
    total = len(player.matches)
    wins = len(analyzer.filter_by_win(True))
    print(
        f"\n========== {player.nickname} ==========\n"
        f"Total matches: {total} | Wins: {wins} | Losses: {total - wins}\n"
        f"Win rate: {analyzer.win_rate():.2f}%\n"
        f"Average KDA: {analyzer.average_kda():.2f}\n"
        f"Average duration: {analyzer.average_duration() / 60:.2f} min"
    )
    heroes = Counter(match.hero for match in player.matches)
    if heroes:
        print("\nMost played heroes:")
        for hero, count in heroes.most_common(5):
            print(f"  {hero}: {count}")


def show_matches(matches: list[Match]) -> None:
    if not matches:
        print("No matches found.")
        return

    print(f"\n========== MATCH HISTORY ({len(matches)}) ==========")
    width = max(len(match.hero) for match in matches)
    for index, match in enumerate(matches, start=1):
        result = "WIN" if match.win else "LOSS"
        score = f"{match.kills}/{match.deaths}/{match.assists}"
        minutes, seconds = divmod(match.duration, 60)
        print(
            f"{index:>2}. {match.hero:<{width}} | {score:<8} | "
            f"KDA: {match.get_kda():>5.2f} | {result:<4} | {minutes:02}:{seconds:02}"
        )

def run_menu(player: Player) -> None:
    analyzer = MatchAnalyzer(player.matches)
    heroes = {match.hero.casefold(): match.hero for match in player.matches}

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        match choice:
            case "1":
                show_stats(player, analyzer)
            case "2":
                show_matches(player.matches)
            case "3":
                print("Heroes:", ", ".join(sorted(heroes.values())))
                name = input("Hero name: ").strip().casefold()
                show_matches(analyzer.filter_by_hero(heroes.get(name, name)))
            case "4":
                result = input("1. Wins  2. Losses: ").strip()
                if result in ("1", "2"):
                    show_matches(analyzer.filter_by_win(result == "1"))
                else:
                    print("Invalid result. Choose 1 or 2.")
            case "5" | "6":
                order = input("1. Descending  2. Ascending [1]: ").strip() or "1"
                if order not in ("1", "2"):
                    print("Invalid order. Choose 1 or 2.")
                    continue
                reverse = order == "1"
                if choice == "5":
                    show_matches(analyzer.sort_by_kda(reverse))
                else:
                    show_matches(analyzer.sort_by_duration(reverse))
            case "0":
                break
            case _:
                print("Invalid choice. Enter a number from 0 to 6.")

def main() -> None:
    player = Player("draxc")
    data_path = Path(__file__).resolve().parents[1] / "data" / "matches.json"
    for match in load_matches(str(data_path)):
        player.add_match(match)
    run_menu(player)






if __name__ == "__main__":
    main()
