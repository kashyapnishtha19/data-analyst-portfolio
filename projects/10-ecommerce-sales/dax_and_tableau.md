# Power BI DAX & Tableau Guide — E-commerce Sales

## Power BI DAX Measures
```dax
Gross Revenue = SUM(ecommerce_orders[revenue])
Net Profit = SUM(ecommerce_orders[profit])
AOV = DIVIDE([Gross Revenue], COUNT(ecommerce_orders[order_id]), 0)
Return Rate = DIVIDE(SUM(ecommerce_orders[is_returned]), COUNT(ecommerce_orders[order_id]), 0)
Repeat Customers = COUNTROWS(FILTER(VALUES(ecommerce_orders[customer_id]), CALCULATE(COUNTROWS(ecommerce_orders)) > 1))
```
