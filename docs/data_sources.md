# PLRecruit: Data Source Audit

## Decision
The public app uses **Wyscout open data, 2017/18**. It is a historical demo:
"Who should a Premier League club have signed in summer 2018?"

## Chosen source: Wyscout soccer match event dataset
- Licence: CC BY 4.0 (credit the authors, link the licence, state changes)
- Leagues: England, Spain, Italy, Germany, France
- Players file: 3,603 rows, 14 columns (includes national-team competitions)
- Position: four broad roles only
- Events: one row per action (England: 643,150)

**Quality issues found**
- 48 players have an empty string for preferred foot
- Some names contain encoded characters (e.g. `Mati\u0107`)

**Gaps**
- Old season
- No Portugal, Netherlands or Championship
- No market values (budget filter unresolved)
- Minutes played: derived from line-ups, substitutions and red cards (capped at 90; checked for England only)

## Sources not used in the public app

| Source | One row is | Findings | Reason not used |
|---|---|---|---|
| FPL Core Insights | varies by file | Detailed current PL data; no age or market value; some empty columns | PL players only; publishing rights unsettled |
| Kaggle EPL Match Data | one match | 2000/01 to 2024/25; 120 matches missing | No player data |
| transfermarkt-datasets | varies by table | Age, position, value; data to 06-07-2026; no passing or tackling stats | Publishing rights unsettled |
| API-Football | player season stats | Passes and tackles; free plan 2022-2024, max 3 pages, 100 requests/day; some contradictions | No licence to publish |

## Not inspected
- Kaggle EPL Player Statistics 2025/26
- Kaggle Fantasy Premier League 2025/26
- Understat