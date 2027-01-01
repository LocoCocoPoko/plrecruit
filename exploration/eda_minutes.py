import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("data/plrecruit.db")
df = pd.read_sql_query("SELECT player_id, minutes_played FROM player_match", conn)
conn.close()

totals = df.groupby("player_id")["minutes_played"].sum()

print(totals.describe())
print("Median:", totals.median())

plt.hist(totals, bins=30, edgecolor="black")
plt.xlabel("Total minutes, 2017/18")
plt.ylabel("Number of players")
plt.title("How much did each player play?")
plt.show()

for cutoff in [450, 900, 1800]:
    players_left = (totals >= cutoff).sum()
    print(cutoff, "minutes:", players_left, "players")