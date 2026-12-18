# Power BI DAX & Tableau Guide — Coffee Shop Sales

## Power BI DAX Measures
```dax
Total Sales = SUM(coffee_sales[total_bill])
Total Orders = COUNT(coffee_sales[transaction_id])
Total Quantity = SUM(coffee_sales[transaction_qty])
Avg Ticket = DIVIDE([Total Sales], [Total Orders], 0)
MoM Sales % =
VAR PrevMonth = CALCULATE([Total Sales], DATEADD('Calendar'[Date], -1, MONTH))
RETURN DIVIDE([Total Sales] - PrevMonth, PrevMonth, 0)
```

## Tableau Calculated Fields
```tableau
// Day Type
IF DATENAME('weekday', [transaction_date]) IN ('Saturday', 'Sunday')
THEN 'Weekend' ELSE 'Weekday' END
```
