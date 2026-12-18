# Power BI DAX & Tableau Guide — IPL Analysis (2008–2026)

## Power BI DAX Measures
```dax
Total Matches = COUNT(ipl_matches[match_id])
Total Runs = SUM(ipl_matches[total_runs])
Total Sixes = SUM(ipl_matches[sixes])
Chase Win % = DIVIDE(SUM(ipl_matches[win_by_chase]), [Total Matches], 0)
Toss Win % = DIVIDE(SUM(ipl_matches[toss_match_same]), [Total Matches], 0)
Avg 1st Innings Score = AVERAGE(ipl_matches[first_innings_runs])
```
