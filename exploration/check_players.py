import json
import sys

import pandas as pd

sys.path.insert(0, "src")
from plrecruit.config import get_data_dir

path = get_data_dir() / "raw" / "wyscout_players.json"
with open(path, encoding="utf-8") as f:
    df = pd.DataFrame(json.load(f))

print("Rows and columns:", df.shape)
print("Duplicate IDs:", df["wyId"].duplicated().sum())

blank = df.isna() | df.astype(str).isin(["", "null", "0"])
print(blank.sum())

print(df["foot"].value_counts(dropna=False))
print(df["role"].apply(lambda r: r["name"]).value_counts())
print(df[["height", "weight"]].describe())

print("Min height:", df.loc[df["height"] > 0, "height"].min())
print("Min weight:", df.loc[df["weight"] > 0, "weight"].min())