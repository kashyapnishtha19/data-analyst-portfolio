# Data Analyst Portfolio — 12 End-to-End Projects

A complete, runnable portfolio inspired by the **Data Analyst Portfolio Projects Course** playlist (*Data Tutorials* on YouTube), covering **12 distinct projects**, **28,953 sample rows**, **65 SQLite-verified SQL queries**, **12 formatted Excel workbooks**, **12 offline interactive HTML dashboards**, **Python EDA scripts**, and **Power BI DAX / Tableau formulas**.

> **Important Note:** All datasets are realistic **synthetic sample datasets** generated deterministically in Python (`scripts/specs_part1.py` & `scripts/specs_part2.py`). Native Power BI (`.pbix`) and Tableau (`.twbx`) desktop binary files cannot be generated directly outside those desktop apps; instead, each project includes a `dax_and_tableau.md` blueprint plus a live interactive `dashboard.html` and `workbook.xlsx`.

## Open the Portfolio Hub
Open [`index.html`](index.html) directly in any browser — no server or internet connection required.

## Projects Summary
| # | Project | Domain | Rows | Headline KPI | Quick Links |
|---|---|---|---|---|---|
| 01 | [Pizza Sales Analysis](projects/01-pizza-sales/README.md) | Retail & F&B | 2,800 | Total Revenue: `$67.6K` | [Dashboard](projects/01-pizza-sales/dashboard.html) · [Excel](projects/01-pizza-sales/workbook.xlsx) · [SQL](projects/01-pizza-sales/sql/analysis_queries.sql) |
| 02 | [Bank Loan Analysis](projects/02-bank-loan/README.md) | Finance & Banking | 3,000 | Total Applications: `3,000` | [Dashboard](projects/02-bank-loan/dashboard.html) · [Excel](projects/02-bank-loan/workbook.xlsx) · [SQL](projects/02-bank-loan/sql/analysis_queries.sql) |
| 03 | [Car Sales Analysis](projects/03-car-sales/README.md) | Automotive & Retail | 2,600 | Total Sales: `$94.87M` | [Dashboard](projects/03-car-sales/dashboard.html) · [Excel](projects/03-car-sales/workbook.xlsx) · [SQL](projects/03-car-sales/sql/analysis_queries.sql) |
| 04 | [Coffee Shop Sales Analysis](projects/04-coffee-shop-sales/README.md) | Retail & F&B | 3,000 | Total Sales: `$18.3K` | [Dashboard](projects/04-coffee-shop-sales/dashboard.html) · [Excel](projects/04-coffee-shop-sales/workbook.xlsx) · [SQL](projects/04-coffee-shop-sales/sql/analysis_queries.sql) |
| 05 | [India Lok Sabha Result Analysis 2024](projects/05-india-lok-sabha-2024/README.md) | Public Sector & Politics | 543 | Total Seats: `543` | [Dashboard](projects/05-india-lok-sabha-2024/dashboard.html) · [Excel](projects/05-india-lok-sabha-2024/workbook.xlsx) · [SQL](projects/05-india-lok-sabha-2024/sql/analysis_queries.sql) |
| 06 | [Sales Overview Dashboard](projects/06-sales-overview/README.md) | Executive Retail BI | 2,800 | Total Sales: `$1.92M` | [Dashboard](projects/06-sales-overview/dashboard.html) · [Excel](projects/06-sales-overview/workbook.xlsx) · [SQL](projects/06-sales-overview/sql/analysis_queries.sql) |
| 07 | [Hospital Emergency Room Analysis](projects/07-hospital-emergency-room/README.md) | Healthcare | 2,800 | Total ER Visits: `2,800` | [Dashboard](projects/07-hospital-emergency-room/dashboard.html) · [Excel](projects/07-hospital-emergency-room/workbook.xlsx) · [SQL](projects/07-hospital-emergency-room/sql/analysis_queries.sql) |
| 08 | [Spotify Streaming Analysis](projects/08-spotify-analysis/README.md) | Media & Entertainment | 2,500 | Total Minutes Played: `7.3K` | [Dashboard](projects/08-spotify-analysis/dashboard.html) · [Excel](projects/08-spotify-analysis/workbook.xlsx) · [SQL](projects/08-spotify-analysis/sql/analysis_queries.sql) |
| 09 | [IPL Analysis (2008–2026)](projects/09-ipl-analysis/README.md) | Sports Analytics | 1,210 | Total Matches: `1,210` | [Dashboard](projects/09-ipl-analysis/dashboard.html) · [Excel](projects/09-ipl-analysis/workbook.xlsx) · [SQL](projects/09-ipl-analysis/sql/analysis_queries.sql) |
| 10 | [E-commerce Sales Analysis](projects/10-ecommerce-sales/README.md) | E-commerce & D2C | 3,000 | Gross Revenue: `$411.8K` | [Dashboard](projects/10-ecommerce-sales/dashboard.html) · [Excel](projects/10-ecommerce-sales/workbook.xlsx) · [SQL](projects/10-ecommerce-sales/sql/analysis_queries.sql) |
| 11 | [Insurance Risk & Claims Analysis](projects/11-insurance-risk-claims/README.md) | Insurance & Risk | 2,500 | Total Policies: `2,500` | [Dashboard](projects/11-insurance-risk-claims/dashboard.html) · [Excel](projects/11-insurance-risk-claims/workbook.xlsx) · [SQL](projects/11-insurance-risk-claims/sql/analysis_queries.sql) |
| 12 | [Meta (Facebook & Instagram) Ad Performance](projects/12-meta-ad-performance/README.md) | Digital Marketing | 2,200 | Total Ad Spend: `$742.5K` | [Dashboard](projects/12-meta-ad-performance/dashboard.html) · [Excel](projects/12-meta-ad-performance/workbook.xlsx) · [SQL](projects/12-meta-ad-performance/sql/analysis_queries.sql) |

## Regenerate Everything
```bash
python scripts/build_all.py
```
