# 08. Spotify Streaming Analysis

**Domain:** Media & Entertainment &nbsp;|&nbsp; **Tools:** Power BI, Advanced DAX, SQL, Python &nbsp;|&nbsp; **Records:** 2,500

> **Note on Data:** This project uses a realistic **synthetic sample dataset** (`data/spotify_streams.csv`) modeled after the business problem and KPIs covered in the *Data Tutorials* portfolio project series.

## Business Problem
Personal & product streaming analytics covering listening minutes, top artists, genre mix, hourly/daily habits, platform split, and skip rates.

## Verified KPIs (Computed from CSV)
- **Total Minutes Played:** `7.3K` (Cumulative listening)
- **Total Streams:** `2,500` (Playback events)
- **Unique Artists:** `14` (Distinct artists)
- **Skip Rate:** `20.2%` (Forward-skipped tracks)

## Key Analytical Insights
- Total listening time is 122.1 hours (7,323 minutes) across 2,500 streams.
- Most-streamed artist by listening time is Taylor Swift.
- Mobile dominates playback share; peak listening hour is 17:00.
- Overall track skip rate is 20.2%.

## Deliverables
- [`dashboard.html`](dashboard.html) — Interactive offline BI dashboard (cross-filtering, hover tooltips, sortable table, CSV export)
- [`workbook.xlsx`](workbook.xlsx) — Formatted Excel workbook with Executive Summary, KPI cards, native Excel charts, and Raw Data tab
- [`sql/analysis_queries.sql`](sql/analysis_queries.sql) — 5 SQLite-verified SQL analysis queries (KPIs, CTEs, window functions, rankings)
- [`analysis.py`](analysis.py) — Standalone Python EDA script
- [`dax_and_tableau.md`](dax_and_tableau.md) — Copy-paste Power BI DAX measures, Tableau calculated fields, and visual layout guide
- [`data/spotify_streams.csv`](data/spotify_streams.csv) — Full clean dataset (2,500 rows)

## Dataset Schema
| Column | Type | Sample Value |
|---|---|---|
| `stream_id` | `int64` | `1` |
| `played_date` | `str` | `2024-01-04` |
| `year` | `int64` | `2024` |
| `month` | `str` | `Jan` |
| `day_name` | `str` | `Thu` |
| `hour` | `int64` | `15` |
| `artist` | `str` | `Arijit Singh` |
| `track` | `str` | `Arijit Track #02` |
| `genre` | `str` | `Bollywood` |
| `platform` | `str` | `Desktop` |
| `shuffle_mode` | `str` | `Sequential` |
| `skipped` | `int64` | `0` |
| `end_reason` | `str` | `endplay` |
| `minutes_played` | `float64` | `3.95` |

## Quick Start
1. Open `dashboard.html` directly in any browser (no server required).
2. Open `workbook.xlsx` in Excel or LibreOffice.
3. Run `python analysis.py` for quick terminal EDA.
4. Load `data/spotify_streams.csv` into Power BI Desktop / Tableau Desktop and paste measures from `dax_and_tableau.md`.
