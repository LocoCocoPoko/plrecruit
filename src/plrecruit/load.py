import sqlite3
import json
import re

from config import get_data_dir

def fix_name(text):
    # turn codes like \u00e9 back into the real letter
    return re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1), 16)), text)
COMPETITIONS = [
    (364, "England"),
    (412, "France"),
    (426, "Germany"),
    (524, "Italy"),
    (795, "Spain"),
]

connection = sqlite3.connect(get_data_dir() / "plrecruit.db")
connection.execute("PRAGMA foreign_keys = ON")

connection.executemany(
    """
    INSERT INTO competitions (competition_id, name)
    VALUES (?, ?)
    ON CONFLICT (competition_id) DO NOTHING
    """,
    COMPETITIONS,
)
connection.commit()

for row in connection.execute("SELECT * FROM competitions"):
    print(row)

with open(get_data_dir() / "raw" / "teams.json", encoding="utf-8") as f:
    all_teams = json.load(f)

clubs = [
    (t["wyId"], fix_name(t["name"]), fix_name(t["officialName"]))
    for t in all_teams
    if t["type"] == "club"
]

connection.executemany(
    "INSERT INTO teams VALUES (?, ?, ?) ON CONFLICT (team_id) DO NOTHING",
    clubs,
)
connection.commit()

print("Teams:", connection.execute("SELECT COUNT(*) FROM teams").fetchone()[0])
for row in connection.execute("SELECT name FROM teams WHERE name LIKE 'Deportivo%'"):
    print(row[0])

with open(get_data_dir() / "raw" / "wyscout_players.json", encoding="utf-8") as f:
    all_players = json.load(f)

players = []
for p in all_players:
    foot = p["foot"] if p["foot"] in ("left", "right", "both") else None
    height = p["height"] or None          # 0 becomes None
    weight = p["weight"] or None          # 0 becomes None
    players.append((
        p["wyId"],
        fix_name(p["shortName"]),
        fix_name(p["firstName"]),
        fix_name(p["lastName"]),
        p["birthDate"],
        p["role"]["name"],
        foot,
        height,
        weight,
        fix_name(p["passportArea"]["name"]),
    ))

connection.executemany(
    "INSERT INTO players VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?) "
    "ON CONFLICT (player_id) DO NOTHING",
    players,
)
connection.commit()

print("Players:", connection.execute("SELECT COUNT(*) FROM players").fetchone()[0])
print("No foot:", connection.execute("SELECT COUNT(*) FROM players WHERE foot IS NULL").fetchone()[0])

matches = []
for league in ["England", "France", "Germany", "Italy", "Spain"]:
    with open(get_data_dir() / "raw" / "matches" / f"matches_{league}.json", encoding="utf-8") as f:
        for m in json.load(f):
            # label the two teams "home" and "away"
            sides = {t["side"]: t for t in m["teamsData"].values()}
            if set(sides) != {"home", "away"}:
                raise ValueError(f"Bad sides in match {m['wyId']}")

            matches.append((
                m["wyId"],
                m["competitionId"],
                m["gameweek"],
                m["dateutc"],
                sides["home"]["teamId"],
                sides["away"]["teamId"],
                sides["home"]["score"],
                sides["away"]["score"],
            ))

connection.executemany(
    "INSERT INTO matches VALUES (?, ?, ?, ?, ?, ?, ?, ?) "
    "ON CONFLICT (match_id) DO NOTHING",
    matches,
)
connection.commit()

print("Matches:", connection.execute("SELECT COUNT(*) FROM matches").fetchone()[0])
print("PL clubs:", connection.execute(
    "SELECT COUNT(DISTINCT home_team_id) FROM matches WHERE competition_id = 364"
).fetchone()[0])

rows = []
for league in ["England", "France", "Germany", "Italy", "Spain"]:
    with open(get_data_dir() / "raw" / "matches" / f"matches_{league}.json", encoding="utf-8") as f:
        for m in json.load(f):
            for team in m["teamsData"].values():
                formation = team["formation"]
                subs = formation["substitutions"]
                if not isinstance(subs, list):      # 'null' means no substitutions
                    subs = []

                starters = [p["playerId"] for p in formation["lineup"]]
                came_on = {s["playerIn"]: s["minute"] for s in subs if s["playerIn"] != 0}
                went_off = {s["playerOut"]: s["minute"] for s in subs}
                red = {p["playerId"]: int(p["redCards"])
                       for p in formation["lineup"] + formation["bench"]}

                for player_id in starters + list(came_on):
                    started = 1 if player_id in starters else 0
                    start = 0 if started else min(came_on[player_id], 90)
                    end = min(went_off.get(player_id, 90), 90)
                    if red.get(player_id, 0) > 0:
                        end = min(end, red[player_id])
                    minutes = max(1, end - start)
                    rows.append((m["wyId"], player_id, team["teamId"], started, minutes))

connection.executemany(
    "INSERT INTO player_match VALUES (?, ?, ?, ?, ?) "
    "ON CONFLICT (match_id, player_id) DO NOTHING",
    rows,
)
connection.commit()

print("Rows built:", len(rows))
print("Rows stored:", connection.execute("SELECT COUNT(*) FROM player_match").fetchone()[0])

for row in connection.execute(
    "SELECT player_id, minutes_played FROM player_match "
    "WHERE match_id = 2500089 AND player_id IN (9206, 9127, 9179, 532949)"
):
    print(row)
    
connection.close()