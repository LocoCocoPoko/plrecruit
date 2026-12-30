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
    
connection.close()