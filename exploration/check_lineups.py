import json
from pprint import pprint

with open("data/raw/matches/matches_England.json", encoding="utf-8") as f:
    matches = json.load(f)

# the home/away data for one team in the first match
team = list(matches[0]["teamsData"].values())[0]
formation = team["formation"]

print(team.keys())
print(formation.keys())
print("Starters:", len(formation["lineup"]), "Bench:", len(formation["bench"]))
pprint(formation["lineup"][0])
pprint(formation["substitutions"])