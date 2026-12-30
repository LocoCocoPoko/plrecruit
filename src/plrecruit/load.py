import sqlite3

from config import get_data_dir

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

connection.close()