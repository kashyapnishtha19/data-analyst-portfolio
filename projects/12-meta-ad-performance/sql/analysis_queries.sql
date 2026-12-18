-- 12. Meta (Facebook & Instagram) Ad Performance Queries (SQLite compatible)
-- 1. Core Marketing Funnel KPIs
SELECT ROUND(SUM(spend), 2) AS total_spend, SUM(impressions) AS impressions, SUM(clicks) AS clicks,
       SUM(conversions) AS conversions, ROUND(SUM(revenue), 2) AS total_revenue,
       ROUND(SUM(clicks) * 100.0 / SUM(impressions), 2) AS ctr_pct,
       ROUND(SUM(spend) * 1.0 / SUM(clicks), 2) AS cpc,
       ROUND(SUM(revenue) * 1.0 / SUM(spend), 2) AS roas
FROM meta_ads;

-- 2. Platform Comparison (Facebook vs Instagram)
SELECT platform, ROUND(SUM(spend), 2) AS spend, SUM(conversions) AS conversions,
       ROUND(SUM(revenue), 2) AS revenue, ROUND(SUM(revenue) / SUM(spend), 2) AS roas,
       ROUND(SUM(clicks) * 100.0 / SUM(impressions), 2) AS ctr_pct
FROM meta_ads
GROUP BY platform;

-- 3. Creative Format Efficiency
SELECT ad_format, ROUND(SUM(spend), 2) AS spend, ROUND(SUM(revenue), 2) AS revenue,
       ROUND(SUM(revenue) / SUM(spend), 2) AS roas,
       ROUND(SUM(clicks) * 100.0 / SUM(impressions), 2) AS ctr_pct
FROM meta_ads
GROUP BY ad_format
ORDER BY roas DESC;

-- 4. Best Audience Segments by Conversions
SELECT age_audience, SUM(conversions) AS conversions, ROUND(SUM(revenue) / SUM(spend), 2) AS roas
FROM meta_ads
GROUP BY age_audience
ORDER BY conversions DESC;
