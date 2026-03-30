from basketball_reference_web_scraper import client
import unicodedata

def normalize(name):
    return unicodedata.normalize("NFD", name).encode("ascii", "ignore").decode("utf-8").lower()

stats = client.players_season_totals(season_end_year=2024)

for player in stats:
    if "luka" in player["name"].lower():
        print(repr(player["name"]))

print(normalize("Luka Dončić"))
print(normalize("Luka Doncic"))
print(normalize("Luka Dončić") == normalize("Luka Doncic"))