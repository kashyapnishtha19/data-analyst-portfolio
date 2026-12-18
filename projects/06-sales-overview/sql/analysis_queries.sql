-- 06. Sales Overview Analysis Queries (SQLite compatible)
-- 1. Executive KPIs
SELECT ROUND(SUM(sales), 2) AS total_sales, ROUND(SUM(profit), 2) AS total_profit,
       ROUND(SUM(profit) * 100.0 / SUM(sales), 2) AS profit_margin_pct, SUM(quantity) AS total_qty
FROM sales_overview;

-- 2. Region & Segment Matrix
SELECT region, segment, ROUND(SUM(sales), 2) AS sales, ROUND(SUM(profit), 2) AS profit
FROM sales_overview
GROUP BY region, segment
ORDER BY sales DESC;

-- 3. Discount Impact on Margin
SELECT CASE WHEN discount = 0 THEN 'No Discount'
            WHEN discount <= 0.15 THEN 'Low (1-15%)'
            WHEN discount <= 0.25 THEN 'Medium (16-25%)'
            ELSE 'High (>25%)' END AS discount_band,
       COUNT(*) AS orders,
       ROUND(SUM(profit) * 100.0 / SUM(sales), 2) AS margin_pct
FROM sales_overview
GROUP BY discount_band
ORDER BY margin_pct DESC;

-- 4. Top 10 States by Sales
SELECT state, ROUND(SUM(sales), 2) AS sales, ROUND(SUM(profit), 2) AS profit
FROM sales_overview
GROUP BY state
ORDER BY sales DESC
LIMIT 10;

-- 5. Sub-category Profitability Ranking
SELECT category, sub_category, ROUND(SUM(sales), 2) AS sales, ROUND(SUM(profit), 2) AS profit
FROM sales_overview
GROUP BY category, sub_category
ORDER BY profit DESC;
