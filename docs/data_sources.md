# Data source audit

| Source | One row is | Verdict | Why |
|---|---|---|---|
| FPL Core Insights | varies by file | Use for PL squad analysis | Lacks age, value and non-PL league players |
| Kaggle EPL Match Data | one match | Not used for now | No player data; 120 matches missing |

| transfermarkt-datasets | varies by table | Use for player profiles | Age, position, value; no passing or tackling stats; stops 06-07-2026; check usage terms |

| API-Football | one player's season stats by team and league | Leading choice for playing-style stats | Has passes and tackles; free plan: 2022-2024, 3 pages, 100 requests/day; some contradictions; terms not checked |

