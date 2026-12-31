import pandas as pd

df = pd.read_csv("data/raw/epl_final.csv")
print(df.shape)              # (rows, columns)
print(df.columns.tolist())   # column names
print(df.head(3))            # first 3 rows
print(df["MatchDate"].max())                  # latest match
print(df["Season"].value_counts().sort_index())  # matches per season