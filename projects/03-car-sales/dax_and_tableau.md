# Power BI DAX & Tableau Guide — Car Sales Analysis

## Power BI DAX Measures
```dax
Total Sales = SUM(car_sales[price])
Total Cars Sold = COUNT(car_sales[car_id])
Average Price = AVERAGE(car_sales[price])
PY Sales = CALCULATE([Total Sales], SAMEPERIODLASTYEAR('Calendar'[Date]))
YoY Sales % = DIVIDE([Total Sales] - [PY Sales], [PY Sales], 0)
```

## Tableau Calculated Fields
```tableau
// YoY Growth (with Year parameter)
(SUM(IF [year] = 2025 THEN [price] END) - SUM(IF [year] = 2024 THEN [price] END))
/ SUM(IF [year] = 2024 THEN [price] END)
```
