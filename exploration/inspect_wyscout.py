import pandas as pd

df = pd.read_json("data/raw/wyscout_players.json")
print(df.shape)              # (players, columns)
print(df.columns.tolist())   # column names
print(df.head(3).T)          # first 3 players, flipped to read easily


df["position"] = df["role"].str["name"]   # take 'name' out of each dictionary

birth = pd.to_datetime(df["birthDate"], errors="coerce")
df["age"] = (pd.Timestamp("2018-07-01") - birth).dt.days // 365.25

print(df["position"].value_counts())
print(df["age"].describe())
print((df["foot"] == "").sum(), "players with empty foot")
print(df["foot"].isna().sum(), "players with NaN foot")

df["foot"] = df["foot"].replace("", pd.NA)
print(df["foot"].isna().sum())   # should now show 48