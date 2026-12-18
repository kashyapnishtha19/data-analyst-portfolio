# Power BI DAX & Tableau Guide — Sales Overview

## Power BI DAX Measures
```dax
Total Sales = SUM(sales_overview[sales])
Total Profit = SUM(sales_overview[profit])
Profit Margin = DIVIDE([Total Profit], [Total Sales], 0)
Avg Discount = AVERAGE(sales_overview[discount])
Total Units = SUM(sales_overview[quantity])
```

## Tableau Calculated Fields
```tableau
// Profit Ratio
SUM([profit]) / SUM([sales])

// Discount Bucket
IF [discount] = 0 THEN "No Discount"
ELSEIF [discount] <= 0.2 THEN "Moderate (<=20%)"
ELSE "High (>20%)" END
```
