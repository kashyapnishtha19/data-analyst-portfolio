-- 01. Pizza Sales Analysis Queries (SQLite compatible)
-- 1. Core KPI Summary
SELECT
    ROUND(SUM(total_price), 2) AS total_revenue,
    SUM(quantity) AS total_pizzas_sold,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(total_price) * 1.0 / COUNT(DISTINCT order_id), 2) AS avg_order_value,
    ROUND(SUM(quantity) * 1.0 / COUNT(DISTINCT order_id), 2) AS avg_pizzas_per_order
FROM pizza_sales;

-- 2. Daily Order Trend
SELECT day_name, COUNT(DISTINCT order_id) AS total_orders, ROUND(SUM(total_price), 2) AS revenue
FROM pizza_sales
GROUP BY day_name
ORDER BY total_orders DESC;

-- 3. Monthly Revenue Trend
SELECT month, COUNT(DISTINCT order_id) AS orders, ROUND(SUM(total_price), 2) AS revenue
FROM pizza_sales
GROUP BY month
ORDER BY revenue DESC;

-- 4. % of Sales by Pizza Category
SELECT
    pizza_category,
    ROUND(SUM(total_price), 2) AS revenue,
    ROUND(SUM(total_price) * 100.0 / (SELECT SUM(total_price) FROM pizza_sales), 2) AS pct_of_sales
FROM pizza_sales
GROUP BY pizza_category
ORDER BY revenue DESC;

-- 5. % of Sales by Pizza Size
SELECT
    pizza_size,
    ROUND(SUM(total_price), 2) AS revenue,
    ROUND(SUM(total_price) * 100.0 / (SELECT SUM(total_price) FROM pizza_sales), 2) AS pct_of_sales
FROM pizza_sales
GROUP BY pizza_size
ORDER BY revenue DESC;

-- 6. Peak Ordering Hours
SELECT order_hour, COUNT(DISTINCT order_id) AS orders, SUM(quantity) AS pizzas
FROM pizza_sales
GROUP BY order_hour
ORDER BY orders DESC;

-- 7. Top 5 Best-Selling Pizzas by Revenue (with Window Rank)
WITH ranked AS (
    SELECT
        pizza_name,
        ROUND(SUM(total_price), 2) AS revenue,
        SUM(quantity) AS qty_sold,
        RANK() OVER (ORDER BY SUM(total_price) DESC) AS rev_rank
    FROM pizza_sales
    GROUP BY pizza_name
)
SELECT * FROM ranked WHERE rev_rank <= 5;

-- 8. Bottom 5 Pizzas by Revenue
SELECT pizza_name, ROUND(SUM(total_price), 2) AS revenue, SUM(quantity) AS qty_sold
FROM pizza_sales
GROUP BY pizza_name
ORDER BY revenue ASC
LIMIT 5;
