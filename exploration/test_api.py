import os
import requests

players = []
for page in [1, 2, 3]:
    r = requests.get(
        "https://v3.football.api-sports.io/players",
        headers={"x-apisports-key": os.environ["API_FOOTBALL_KEY"]},
        params={"league": 94, "team": 211, "season": 2024, "page": page},
        timeout=30,
    )
    data = r.json()
    print("page", page, "errors:", data.get("errors"))
    players += data.get("response", [])

played = [p for p in players
          if (p["statistics"][0]["games"]["minutes"] or 0) > 0]

contradictions = [p for p in players
                  if p["statistics"][0]["games"]["minutes"] == 0
                  and p["statistics"][0]["passes"]["total"] is not None]

print("total players:", len(players))
print("with minutes:", len(played))
print("contradictions:", len(contradictions))