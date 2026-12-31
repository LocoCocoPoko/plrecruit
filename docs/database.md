# PLRecruit database

SQLite file: `data/plrecruit.db` (not in Git). Source: Wyscout 2017/18, five leagues.

## Rebuild
1. `python src/plrecruit/database.py`
2. `python src/plrecruit/load.py`

If a table or cleaning rule changes, delete the database first.
Re-running does not update existing rows.

## Tables
| Table | One row is | Rows |
|---|---|---|
| competitions | a league | 5 |
| teams | a club | 98 |
| players | a player | 3,603 |
| matches | a match | 1,826 |
| player_match | a player in a match | 50,587 |

## Cleaning rules
- Escaped letters in names are decoded.
- Blank or "null" foot, and height or weight of 0, become NULL.
- National teams are not loaded.

## Minutes
- Matches are capped at 90.
- Late substitutes get at least 1 minute.
- A red card ends a player's time.
- A missing substitution list is treated as no substitutions.
- Unrecorded substitutes (player ID 0) get no row.

## Validation
- 40,172 starters; every team has 11 per match.
- No player is listed for a team outside the match.
- No broken foreign keys.
- Team minutes per match range from 903 to 992.