import sqlite3

from config import get_data_dir

connection = sqlite3.connect(get_data_dir() / "plrecruit.db")

print("Total starters:", connection.execute(
    "SELECT COUNT(*) FROM player_match WHERE started = 1"
).fetchone()[0])

# count starters for each team in each match, and keep any that aren't 11
wrong = connection.execute("""
    SELECT match_id, team_id, COUNT(*)
    FROM player_match
    WHERE started = 1
    GROUP BY match_id, team_id
    HAVING COUNT(*) <> 11
""").fetchall()
print("Teams without 11 starters:", len(wrong))

# players recorded for a team that wasn't in that match
print("Wrong team:", connection.execute("""
    SELECT COUNT(*)
    FROM player_match AS pm
    JOIN matches AS m ON m.match_id = pm.match_id
    WHERE pm.team_id NOT IN (m.home_team_id, m.away_team_id)
""").fetchone()[0])

# broken links between tables
print("Broken foreign keys:", len(connection.execute("PRAGMA foreign_key_check").fetchall()))

# smallest and largest total minutes for one team in one match
print("Team minutes (min, max):", connection.execute("""
    SELECT MIN(total), MAX(total)
    FROM (SELECT SUM(minutes_played) AS total
          FROM player_match
          GROUP BY match_id, team_id)
""").fetchone())

connection.close()