import pandas as pd

df = pd.read_csv("data/raw/players.csv.gz")
print(df.shape)

cols = ["date_of_birth", "sub_position",
        "market_value_in_eur", "contract_expiration_date"]
print(df[cols].isna().mean())   # share of blanks in each

print(df["last_season"].value_counts().sort_index().tail(5))

recent = df[df["last_season"] == df["last_season"].max()]
print(df["last_season"].max())
print(recent.shape)
print(recent[cols].isna().mean())