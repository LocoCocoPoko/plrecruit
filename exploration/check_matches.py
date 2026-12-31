import pandas as pd

leagues = ["England", "France", "Germany", "Italy", "Spain"]
df = pd.concat(
    [pd.read_json(f"data/raw/matches/matches_{name}.json") for name in leagues],
    ignore_index=True,
)

print("Rows and columns:", df.shape)
print(df.columns.tolist())
print("Duplicate IDs:", df["wyId"].duplicated().sum())
print(df["status"].value_counts())
print(df["duration"].value_counts())

# one match, leaving out the long line-up data
print(df.drop(columns="teamsData").iloc[0])

for team in df.iloc[0]["teamsData"].values():
    print(team["teamId"], team["side"], team["score"])
    
for name in leagues:
    one = pd.read_json(f"data/raw/matches/matches_{name}.json")
    print(name, one["competitionId"].unique())