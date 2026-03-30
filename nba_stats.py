import time
import unicodedata
from basketball_reference_web_scraper import client


def normalize(name): 
    return unicodedata.normalize("NFD", name).encode("ascii", "ignore").decode("utf-8").lower() #remove special characters (luka doncic)

def get_season_stats(player_name, year):
    totals = client.players_season_totals(season_end_year=year) #per-game stats for a player in a season

    for row in totals: #stat calculator (total of stat / games played)
        if normalize(player_name) in normalize(row["name"]):
            gp = row["games_played"]
            if gp == 0:
                continue
            return {
                "year": year,
                "ppg": round(row["points"] / gp, 1),
                "apg": round(row["assists"] / gp, 1),
                "rpg": round((row["offensive_rebounds"] + row["defensive_rebounds"]) / gp, 1),
                "spg": round(row["steals"] / gp, 1),
                "bpg": round(row["blocks"] / gp, 1),
            }
    return None


def get_career_stats(player_name): #loop through every season the player appears in
    seasons = range(2000, 2025)
    career = []

    for year in seasons:
        try:
            season = get_season_stats(player_name, year)
            if season:
                career.append(season)
        except Exception as e:
            print(f"Error on {year}: {e}")
        time.sleep(1.5)

    return career


def get_stat_extremes(career, stat): #career highs and lows
    best = max(career, key=lambda x: x[stat])
    worst = min(career, key=lambda x: x[stat])
    return {
        "high": best[stat],
        "high_year": best["year"],
        "low": worst[stat],
        "low_year": worst["year"],
    }


def summarize(player_name): #print stats
    print(f"\nFetching career stats for {player_name.title()}...")
    career = get_career_stats(player_name)

    if not career:
        print(f"No stats found for '{player_name}'. Check the spelling and try again.")
        return

    print(f"\n{'='*45}")
    print(f"  {player_name.title()} — Career Stat Highs & Lows")
    print(f"{'='*45}")

    for stat in ["ppg", "apg", "rpg", "spg", "bpg"]:
        e = get_stat_extremes(career, stat)
        print(f"\n  {stat.upper()}")
        print(f"    High : {e['high']}  ({e['high_year']})")
        print(f"    Low  : {e['low']}  ({e['low_year']})")

    print(f"\n{'='*45}\n")


def main():
    print("NBA Player Stats Lookup")
    print("Type a player's name to search. Type 'quit' to exit.\n")

    while True:
        name = input("Enter player name: ").strip()
        if name.lower() == "quit":
            print("Goodbye!")
            break
        if name:
            summarize(name)


if __name__ == "__main__":
    main()