-- 03. Car Sales Analysis Queries (SQLite compatible)
-- 1. Executive KPIs
SELECT COUNT(car_id) AS cars_sold, SUM(price) AS total_sales, ROUND(AVG(price), 2) AS avg_price
FROM car_sales;

-- 2. Year-over-Year Comparison
SELECT year, COUNT(car_id) AS units, SUM(price) AS revenue, ROUND(AVG(price), 2) AS avg_price
FROM car_sales
GROUP BY year
ORDER BY year;

-- 3. Brand Performance
SELECT company, COUNT(car_id) AS units, SUM(price) AS revenue, ROUND(AVG(price), 2) AS avg_price
FROM car_sales
GROUP BY company
ORDER BY revenue DESC;

-- 4. Dealer Region Ranking
SELECT dealer_region, COUNT(car_id) AS units, SUM(price) AS revenue,
       RANK() OVER (ORDER BY SUM(price) DESC) AS region_rank
FROM car_sales
GROUP BY dealer_region;

-- 5. Body Style Mix
SELECT body_style, COUNT(car_id) AS units,
       ROUND(SUM(price) * 100.0 / (SELECT SUM(price) FROM car_sales), 2) AS rev_share_pct
FROM car_sales
GROUP BY body_style
ORDER BY rev_share_pct DESC;

-- 6. Top 5 Models by Revenue
SELECT company, model, COUNT(car_id) AS units, SUM(price) AS revenue
FROM car_sales
GROUP BY company, model
ORDER BY revenue DESC
LIMIT 5;
