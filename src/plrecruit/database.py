import sqlite3

from config import get_data_dir

PLAYERS_TABLE = """
CREATE TABLE IF NOT EXISTS players (
    player_id        INTEGER PRIMARY KEY,
    short_name       TEXT NOT NULL,
    first_name       TEXT NOT NULL,
    last_name        TEXT NOT NULL,
    birth_date       TEXT NOT NULL,
    role             TEXT NOT NULL
        CHECK (role IN ('Goalkeeper', 'Defender', 'Midfielder', 'Forward')),
    foot             TEXT CHECK (foot IN ('left', 'right', 'both')),
    height_cm        INTEGER CHECK (height_cm BETWEEN 150 AND 220),
    weight_kg        INTEGER CHECK (weight_kg BETWEEN 45 AND 120),
    passport_country TEXT
)
"""

TEAMS_TABLE = """
CREATE TABLE IF NOT EXISTS teams (
    team_id       INTEGER PRIMARY KEY,
    name          TEXT NOT NULL CHECK (name <> ''),
    official_name TEXT NOT NULL CHECK (official_name <> '')
)
"""

COMPETITIONS_TABLE = """
CREATE TABLE IF NOT EXISTS competitions (
    competition_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE CHECK (name <> '')
)
"""

connection = sqlite3.connect(get_data_dir() / "plrecruit.db")
connection.execute(PLAYERS_TABLE)
connection.execute(TEAMS_TABLE)
connection.execute(COMPETITIONS_TABLE)
connection.commit()

for table in ["players", "teams","competitions"]:
    print("---", table, "---")
    for column in connection.execute(f"PRAGMA table_info({table})"):
        print(column[1], column[2])

connection.close()