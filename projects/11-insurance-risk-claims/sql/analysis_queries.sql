-- 11. Insurance Risk & Claims Queries (SQLite compatible)
-- 1. Portfolio Underwriting KPIs
SELECT COUNT(*) AS policies, ROUND(SUM(annual_premium), 2) AS total_premium,
       ROUND(SUM(claim_paid), 2) AS total_paid,
       ROUND(SUM(claim_paid) * 100.0 / SUM(annual_premium), 2) AS loss_ratio_pct,
       SUM(fraud_flag) AS flagged_fraud_claims
FROM insurance_claims;

-- 2. Loss Ratio by Policy Line
SELECT policy_type, COUNT(*) AS policies, ROUND(SUM(annual_premium), 2) AS premiums,
       ROUND(SUM(claim_paid), 2) AS paid,
       ROUND(SUM(claim_paid) * 100.0 / SUM(annual_premium), 2) AS loss_ratio_pct
FROM insurance_claims
GROUP BY policy_type
ORDER BY loss_ratio_pct DESC;

-- 3. Risk Tier Severity
SELECT risk_tier, COUNT(*) AS policies, ROUND(AVG(claim_filed) * 100, 1) AS claim_freq_pct,
       ROUND(SUM(claim_paid) * 100.0 / SUM(annual_premium), 2) AS loss_ratio_pct
FROM insurance_claims
GROUP BY risk_tier;

-- 4. Regional Payouts
SELECT region, SUM(claim_filed) AS claims, ROUND(SUM(claim_paid), 2) AS total_paid
FROM insurance_claims
GROUP BY region
ORDER BY total_paid DESC;
