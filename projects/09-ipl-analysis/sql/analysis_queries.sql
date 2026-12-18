-- 09. IPL Analysis (2008-2026) Queries (SQLite compatible)
-- 1. All-Time Franchise Wins
SELECT winner, COUNT(*) AS wins,
       RANK() OVER (ORDER BY COUNT(*) DESC) AS win_rank
FROM ipl_matches
GROUP BY winner;

-- 2. Scoring Trend by Season
SELECT season, COUNT(*) AS matches, ROUND(AVG(first_innings_runs), 1) AS avg_1st_innings,
       SUM(sixes) AS total_sixes, SUM(fours) AS total_fours
FROM ipl_matches
GROUP BY season
ORDER BY season;

-- 3. Toss Decision Impact
SELECT toss_decision, COUNT(*) AS matches,
       ROUND(AVG(toss_match_same) * 100, 1) AS toss_winner_win_pct
FROM ipl_matches
GROUP BY toss_decision;

-- 4. Highest Scoring Venues
SELECT venue, COUNT(*) AS matches, ROUND(AVG(total_runs), 1) AS avg_match_runs
FROM ipl_matches
GROUP BY venue
ORDER BY avg_match_runs DESC;

-- 5. Most Player of the Match Awards
SELECT player_of_match, COUNT(*) AS awards
FROM ipl_matches
GROUP BY player_of_match
ORDER BY awards DESC
LIMIT 10;
