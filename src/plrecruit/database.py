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

MATCHES_TABLE = """
CREATE TABLE IF NOT EXISTS matches (
    match_id       INTEGER PRIMARY KEY,
    competition_id INTEGER NOT NULL REFERENCES competitions (competition_id),
    gameweek       INTEGER NOT NULL CHECK (gameweek BETWEEN 1 AND 38),
    match_date     TEXT NOT NULL,
    home_team_id   INTEGER NOT NULL REFERENCES teams (team_id),
    away_team_id   INTEGER NOT NULL REFERENCES teams (team_id),
    home_score     INTEGER NOT NULL CHECK (home_score >= 0),
    away_score     INTEGER NOT NULL CHECK (away_score >= 0),
    CHECK (home_team_id != away_team_id)
)
"""

PLAYER_MATCH_TABLE = """
CREATE TABLE IF NOT EXISTS player_match (
    match_id       INTEGER NOT NULL REFERENCES matches (match_id),
    player_id      INTEGER NOT NULL REFERENCES players (player_id),
    team_id        INTEGER NOT NULL REFERENCES teams (team_id),
    started        INTEGER NOT NULL CHECK (started IN (0, 1)),
    minutes_played INTEGER NOT NULL CHECK (minutes_played BETWEEN 1 AND 90),
    PRIMARY KEY (match_id, player_id)
)
"""

connection = sqlite3.connect(get_data_dir() / "plrecruit.db")
connection.execute(PLAYERS_TABLE)
connection.execute(TEAMS_TABLE)
connection.execute(COMPETITIONS_TABLE)
connection.execute(MATCHES_TABLE)
connection.execute(PLAYER_MATCH_TABLE)
connection.commit()

for table in ["players", "teams","competitions","matches","player_match"]:
    print("---", table, "---")
    for column in connection.execute(f"PRAGMA table_info({table})"):
        print(column[1], column[2])

connection.close()