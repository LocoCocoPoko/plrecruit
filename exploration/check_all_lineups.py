import json
from collections import Counter

with open("data/raw/wyscout_players.json", encoding="utf-8") as f:
    known = {p["wyId"] for p in json.load(f)}

red, bad_subs, starters, seen = Counter(), Counter(), Counter(), set()

for league in ["England", "France", "Germany", "Italy", "Spain"]:
    with open(f"data/raw/matches/matches_{league}.json", encoding="utf-8") as f:
        matches = json.load(f)
    for match in matches:
        for team in match["teamsData"].values():
            formation = team["formation"]
            starters[len(formation["lineup"])] += 1       # question 3

            subs = formation["substitutions"]
            if not isinstance(subs, list):                # question 2
                bad_subs[str(subs)] += 1
                subs = []

            for player in formation["lineup"] + formation["bench"]:
                red[player["redCards"]] += 1              # question 1
            seen.update(p["playerId"] for p in formation["lineup"])
            seen.update(s["playerIn"] for s in subs)

print("redCards values:", red)
print("Substitutions that aren't a list:", bad_subs)
print("Starters per team:", starters)
print("Unknown players:", len(seen - known), list(seen - known)[:10])

for league in ["England", "France", "Germany", "Italy", "Spain"]:
    with open(f"data/raw/matches/matches_{league}.json", encoding="utf-8") as f:
        matches = json.load(f)
    for match in matches:
        for team in match["teamsData"].values():
            formation = team["formation"]
            subs = formation["substitutions"]
            if not isinstance(subs, list):
                print("No subs list:", league, match["label"], team["side"])
                continue
            zeros = [s for s in subs if s["playerIn"] == 0]
            zeros += [p for p in formation["lineup"] if p["playerId"] == 0]
            if zeros:
                print("Player 0:", league, match["label"], zeros)