import pandas as pd

teams = pd.read_json("data/raw/teams.json")
print("Rows and columns:", teams.shape)
print(teams.columns.tolist())
print("Duplicate IDs:", teams["wyId"].duplicated().sum())
print(teams["type"].value_counts())
print(teams.iloc[0])

# collect every team ID used in the five leagues
used = set()
for name in ["England", "France", "Germany", "Italy", "Spain"]:
    matches = pd.read_json(f"data/raw/matches/matches_{name}.json")
    for sides in matches["teamsData"]:
        used.update(team["teamId"] for team in sides.values())

print("Teams used:", len(used))
print("Missing from teams file:", used - set(teams["wyId"]))

clubs = teams[teams["type"] == "club"]
for col in ["name", "officialName"]:
    print(col, "blank:", (clubs[col].str.strip() == "").sum())
    print(clubs.loc[clubs[col].str.contains(r"\\u", na=False), col].head())