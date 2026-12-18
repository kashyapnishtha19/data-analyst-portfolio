# 05. India Lok Sabha Result Analysis 2024

**Domain:** Public Sector & Politics &nbsp;|&nbsp; **Tools:** SQL, PostgreSQL, Excel, Python &nbsp;|&nbsp; **Records:** 543

> **Note on Data:** This project uses a realistic **synthetic sample dataset** (`data/lok_sabha_2024.csv`) modeled after the business problem and KPIs covered in the *Data Tutorials* portfolio project series.

## Business Problem
Constituency-level election analytics across 543 seats analyzing alliance totals, party seat share, winning margins, turnout, and state-wise outcomes. (Note: seat totals reflect 2024 results; vote/turnout figures are synthetic demo data.)

## Verified KPIs (Computed from CSV)
- **Total Seats:** `543` (Constituencies analyzed)
- **Total Votes Polled:** `633.34M` (Simulated valid votes)
- **Avg Turnout %:** `65.8%` (Voter participation)
- **Avg Winning Margin:** `109.8K` (Votes over runner-up)

## Key Analytical Insights
- All 543 constituencies modeled: NDA 293 seats, I.N.D.I.A 234 seats, Others 16 seats (synthetic vote-level stats).
- Single largest party is BJP with 240 seats.
- Simulated average voter turnout across constituencies is 65.8%.
- 63 constituencies were decided by a narrow margin under 15,000 votes.

## Deliverables
- [`dashboard.html`](dashboard.html) — Interactive offline BI dashboard (cross-filtering, hover tooltips, sortable table, CSV export)
- [`workbook.xlsx`](workbook.xlsx) — Formatted Excel workbook with Executive Summary, KPI cards, native Excel charts, and Raw Data tab
- [`sql/analysis_queries.sql`](sql/analysis_queries.sql) — 6 SQLite-verified SQL analysis queries (KPIs, CTEs, window functions, rankings)
- [`analysis.py`](analysis.py) — Standalone Python EDA script
- [`dax_and_tableau.md`](dax_and_tableau.md) — Copy-paste Power BI DAX measures, Tableau calculated fields, and visual layout guide
- [`data/lok_sabha_2024.csv`](data/lok_sabha_2024.csv) — Full clean dataset (543 rows)

## Dataset Schema
| Column | Type | Sample Value |
|---|---|---|
| `constituency_no` | `int64` | `1` |
| `constituency` | `str` | `UTT-Seat-001` |
| `state` | `str` | `Uttar Pradesh` |
| `winning_party` | `str` | `INC` |
| `alliance` | `str` | `I.N.D.I.A` |
| `total_electors` | `int64` | `1814479` |
| `total_votes` | `int64` | `1451583` |
| `turnout_pct` | `float64` | `80.0` |
| `winner_votes` | `int64` | `697319` |
| `runner_up_votes` | `int64` | `363090` |
| `margin_votes` | `int64` | `334229` |
| `nota_votes` | `int64` | `21401` |
| `win_flag` | `int64` | `1` |

## Quick Start
1. Open `dashboard.html` directly in any browser (no server required).
2. Open `workbook.xlsx` in Excel or LibreOffice.
3. Run `python analysis.py` for quick terminal EDA.
4. Load `data/lok_sabha_2024.csv` into Power BI Desktop / Tableau Desktop and paste measures from `dax_and_tableau.md`.
