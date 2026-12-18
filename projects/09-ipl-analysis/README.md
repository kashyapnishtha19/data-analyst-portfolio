# 09. IPL Analysis (2008–2026)

**Domain:** Sports Analytics &nbsp;|&nbsp; **Tools:** Power BI, SQL, Python, Excel &nbsp;|&nbsp; **Records:** 1,210

> **Note on Data:** This project uses a realistic **synthetic sample dataset** (`data/ipl_matches.csv`) modeled after the business problem and KPIs covered in the *Data Tutorials* portfolio project series.

## Business Problem
Combined 2008–2026 IPL cricket analytics covering franchise wins, season scoring trends, toss impact, chasing advantage, venues, and boundary hitters. (Synthetic match-level simulation.)

## Verified KPIs (Computed from CSV)
- **Total Matches:** `1,210` (2008–2026 seasons)
- **Total Runs:** `440.7K` (Combined innings)
- **Total Sixes:** `19.9K` (Maximums hit)
- **Chase Win %:** `52.7%` (Batting second wins)
- **Toss Advantage %:** `54.4%` (Toss & match winner)

## Key Analytical Insights
- Simulated 1,210 IPL matches across 2008–2026 (19 seasons) — average 1st innings score: 185.5.
- Most successful franchise in this dataset: RCB with 158 wins.
- Chasing teams won 52.7% of matches; toss winners won the match 54.4% of the time.
- Boundary production totaled 19,902 sixes and 36,164 fours.

## Deliverables
- [`dashboard.html`](dashboard.html) — Interactive offline BI dashboard (cross-filtering, hover tooltips, sortable table, CSV export)
- [`workbook.xlsx`](workbook.xlsx) — Formatted Excel workbook with Executive Summary, KPI cards, native Excel charts, and Raw Data tab
- [`sql/analysis_queries.sql`](sql/analysis_queries.sql) — 5 SQLite-verified SQL analysis queries (KPIs, CTEs, window functions, rankings)
- [`analysis.py`](analysis.py) — Standalone Python EDA script
- [`dax_and_tableau.md`](dax_and_tableau.md) — Copy-paste Power BI DAX measures, Tableau calculated fields, and visual layout guide
- [`data/ipl_matches.csv`](data/ipl_matches.csv) — Full clean dataset (1,210 rows)

## Dataset Schema
| Column | Type | Sample Value |
|---|---|---|
| `match_id` | `int64` | `1` |
| `season` | `int64` | `2008` |
| `venue` | `str` | `M. Chinnaswamy` |
| `team_1` | `str` | `SRH` |
| `team_2` | `str` | `KKR` |
| `toss_winner` | `str` | `KKR` |
| `toss_decision` | `str` | `field` |
| `winner` | `str` | `SRH` |
| `toss_match_same` | `int64` | `0` |
| `win_by_chase` | `int64` | `0` |
| `total_runs` | `int64` | `328` |
| `first_innings_runs` | `int64` | `183` |
| `sixes` | `int64` | `9` |
| `fours` | `int64` | `32` |
| `player_of_match` | `str` | `MS Dhoni` |

## Quick Start
1. Open `dashboard.html` directly in any browser (no server required).
2. Open `workbook.xlsx` in Excel or LibreOffice.
3. Run `python analysis.py` for quick terminal EDA.
4. Load `data/ipl_matches.csv` into Power BI Desktop / Tableau Desktop and paste measures from `dax_and_tableau.md`.
