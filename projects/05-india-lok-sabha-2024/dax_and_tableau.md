# Power BI DAX & Tableau Guide — India Lok Sabha 2024

## Power BI DAX Measures
```dax
Total Seats = COUNT(lok_sabha_2024[constituency_no])
NDA Seats = CALCULATE([Total Seats], lok_sabha_2024[alliance] = "NDA")
INDIA Seats = CALCULATE([Total Seats], lok_sabha_2024[alliance] = "I.N.D.I.A")
Seat Share % = DIVIDE([Total Seats], CALCULATE([Total Seats], ALL(lok_sabha_2024)), 0)
Avg Margin = AVERAGE(lok_sabha_2024[margin_votes])
Avg Turnout % = AVERAGE(lok_sabha_2024[turnout_pct])
```

## Tableau Calculated Fields
```tableau
// Majority Threshold Check
IF [Seats] >= 272 THEN "Majority" ELSE "Below Majority" END
```
