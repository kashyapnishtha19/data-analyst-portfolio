-- 05. India Lok Sabha 2024 Analysis Queries (SQLite compatible)
-- 1. Total Seats & Turnout
SELECT COUNT(*) AS total_seats, SUM(total_votes) AS total_votes, ROUND(AVG(turnout_pct), 2) AS avg_turnout
FROM lok_sabha_2024;

-- 2. Seats Won by Alliance
SELECT alliance, COUNT(*) AS seats_won,
       ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM lok_sabha_2024), 2) AS seat_share_pct
FROM lok_sabha_2024
GROUP BY alliance
ORDER BY seats_won DESC;

-- 3. Party Seat Tally
SELECT winning_party, alliance, COUNT(*) AS seats_won
FROM lok_sabha_2024
GROUP BY winning_party, alliance
ORDER BY seats_won DESC;

-- 4. State-wise Alliance Breakdown
SELECT state,
       SUM(CASE WHEN alliance = 'NDA' THEN 1 ELSE 0 END) AS nda_seats,
       SUM(CASE WHEN alliance = 'I.N.D.I.A' THEN 1 ELSE 0 END) AS india_seats,
       SUM(CASE WHEN alliance = 'Other' THEN 1 ELSE 0 END) AS other_seats
FROM lok_sabha_2024
GROUP BY state
ORDER BY COUNT(*) DESC;

-- 5. Closest Contests (Bottom 10 Margins)
SELECT constituency, state, winning_party, margin_votes, turnout_pct
FROM lok_sabha_2024
ORDER BY margin_votes ASC
LIMIT 10;

-- 6. Highest NOTA Vote Share Constituencies
SELECT constituency, state, nota_votes, ROUND(nota_votes * 100.0 / total_votes, 2) AS nota_pct
FROM lok_sabha_2024
ORDER BY nota_pct DESC
LIMIT 10;
