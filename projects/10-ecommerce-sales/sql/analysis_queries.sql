-- 10. E-commerce Sales Analysis Queries (SQLite compatible)
-- 1. Core KPIs
SELECT COUNT(*) AS orders, COUNT(DISTINCT customer_id) AS customers,
       ROUND(SUM(revenue), 2) AS gross_revenue, ROUND(SUM(profit), 2) AS net_profit,
       ROUND(AVG(is_returned) * 100, 2) AS return_rate_pct
FROM ecommerce_orders;

-- 2. Channel Performance
SELECT channel, COUNT(*) AS orders, ROUND(SUM(revenue), 2) AS revenue, ROUND(AVG(revenue), 2) AS aov
FROM ecommerce_orders
GROUP BY channel
ORDER BY revenue DESC;

-- 3. Category Return Rates
SELECT category, COUNT(*) AS orders, ROUND(SUM(revenue), 2) AS revenue,
       ROUND(AVG(is_returned) * 100, 2) AS return_rate_pct
FROM ecommerce_orders
GROUP BY category
ORDER BY return_rate_pct DESC;

-- 4. Repeat Customers
WITH cust AS (
    SELECT customer_id, COUNT(*) AS orders, ROUND(SUM(revenue), 2) AS total_spend
    FROM ecommerce_orders
    GROUP BY customer_id
)
SELECT customer_id, orders, total_spend
FROM cust
ORDER BY total_spend DESC
LIMIT 10;
