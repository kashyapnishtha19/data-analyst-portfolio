-- 02. Bank Loan Analysis Queries (SQLite compatible)
-- 1. Core Portfolio KPIs
SELECT
    COUNT(loan_id) AS total_applications,
    SUM(loan_amount) AS total_funded_amount,
    ROUND(SUM(total_payment), 2) AS total_amount_received,
    ROUND(AVG(int_rate), 2) AS avg_interest_rate,
    ROUND(AVG(dti), 2) AS avg_dti
FROM bank_loan;

-- 2. Good Loan vs Bad Loan Breakdown
SELECT
    loan_quality,
    COUNT(loan_id) AS applications,
    ROUND(COUNT(loan_id) * 100.0 / (SELECT COUNT(*) FROM bank_loan), 2) AS pct_applications,
    SUM(loan_amount) AS funded_amount,
    ROUND(SUM(total_payment), 2) AS received_amount
FROM bank_loan
GROUP BY loan_quality;

-- 3. Loan Status Summary
SELECT
    loan_status,
    COUNT(loan_id) AS loan_count,
    SUM(loan_amount) AS funded,
    ROUND(SUM(total_payment), 2) AS received,
    ROUND(AVG(int_rate), 2) AS avg_rate,
    ROUND(AVG(dti), 2) AS avg_dti
FROM bank_loan
GROUP BY loan_status;

-- 4. Monthly Lending Trend
SELECT month, COUNT(loan_id) AS apps, SUM(loan_amount) AS funded, ROUND(SUM(total_payment), 2) AS received
FROM bank_loan
GROUP BY month
ORDER BY funded DESC;

-- 5. Top Borrowing Purposes
SELECT purpose, COUNT(loan_id) AS apps, SUM(loan_amount) AS funded
FROM bank_loan
GROUP BY purpose
ORDER BY funded DESC;

-- 6. Risk Analysis by Credit Grade
SELECT
    grade,
    COUNT(loan_id) AS apps,
    ROUND(AVG(int_rate), 2) AS avg_int_rate,
    ROUND(AVG(CASE WHEN loan_quality = 'Bad Loan' THEN 100.0 ELSE 0.0 END), 2) AS charge_off_pct
FROM bank_loan
GROUP BY grade
ORDER BY grade;

-- 7. State Ranking by Funded Volume
SELECT state, COUNT(loan_id) AS apps, SUM(loan_amount) AS funded,
       RANK() OVER (ORDER BY SUM(loan_amount) DESC) AS state_rank
FROM bank_loan
GROUP BY state;
