-- 04. Coffee Shop Sales Queries (SQLite compatible)
-- 1. Core KPI Summary
SELECT COUNT(transaction_id) AS orders, SUM(transaction_qty) AS total_qty,
       ROUND(SUM(total_bill), 2) AS total_sales, ROUND(AVG(total_bill), 2) AS avg_ticket
FROM coffee_sales;

-- 2. Store Location Performance
SELECT store_location, COUNT(*) AS orders, ROUND(SUM(total_bill), 2) AS sales
FROM coffee_sales
GROUP BY store_location
ORDER BY sales DESC;

-- 3. Peak Hours
SELECT hour, COUNT(*) AS orders, ROUND(SUM(total_bill), 2) AS sales
FROM coffee_sales
GROUP BY hour
ORDER BY orders DESC;

-- 4. Weekday vs Weekend Sales
SELECT CASE WHEN day_name IN ('Sat','Sun') THEN 'Weekend' ELSE 'Weekday' END AS day_type,
       COUNT(*) AS orders, ROUND(SUM(total_bill), 2) AS sales
FROM coffee_sales
GROUP BY day_type;

-- 5. Category Mix
SELECT product_category, SUM(transaction_qty) AS qty, ROUND(SUM(total_bill), 2) AS sales
FROM coffee_sales
GROUP BY product_category
ORDER BY sales DESC;

-- 6. Top 5 Products
SELECT product_type, SUM(transaction_qty) AS qty, ROUND(SUM(total_bill), 2) AS sales
FROM coffee_sales
GROUP BY product_type
ORDER BY sales DESC
LIMIT 5;
