# Power BI DAX & Tableau Guide — Pizza Sales Analysis

## Power BI DAX Measures
```dax
Total Revenue = SUM(pizza_sales[total_price])
Total Pizzas Sold = SUM(pizza_sales[quantity])
Total Orders = DISTINCTCOUNT(pizza_sales[order_id])
Avg Order Value = DIVIDE([Total Revenue], [Total Orders], 0)
Avg Pizzas Per Order = DIVIDE([Total Pizzas Sold], [Total Orders], 0)
% Sales Category = DIVIDE([Total Revenue], CALCULATE([Total Revenue], ALL(pizza_sales[pizza_category])), 0)
```

## Tableau Calculated Fields
```tableau
// Avg Order Value
SUM([total_price]) / COUNTD([order_id])

// Avg Pizzas Per Order
SUM([quantity]) / COUNTD([order_id])

// % of Total Revenue
SUM([total_price]) / TOTAL(SUM([total_price]))
```

## Recommended Dashboard Layout
- **Row 1 (KPIs):** Total Revenue | Avg Order Value | Total Pizzas Sold | Total Orders
- **Row 2:** Daily Orders Bar Chart | Hourly Trend Area/Column Chart | Sales by Category Donut
- **Row 3:** Sales by Pizza Size Donut | Top 5 / Bottom 5 Pizzas Horizontal Bar Charts
