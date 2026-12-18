-- 08. Spotify Streaming Analysis Queries (SQLite compatible)
-- 1. Core Listening Summary
SELECT COUNT(*) AS total_streams, ROUND(SUM(minutes_played), 1) AS total_minutes,
       ROUND(SUM(minutes_played) / 60.0, 1) AS total_hours,
       ROUND(AVG(skipped) * 100, 2) AS skip_rate_pct
FROM spotify_streams;

-- 2. Top 10 Artists
SELECT artist, COUNT(*) AS streams, ROUND(SUM(minutes_played), 1) AS minutes,
       ROUND(AVG(skipped) * 100, 1) AS skip_pct
FROM spotify_streams
GROUP BY artist
ORDER BY minutes DESC
LIMIT 10;

-- 3. Platform Usage & Completion Rate
SELECT platform, COUNT(*) AS streams, ROUND(SUM(minutes_played), 1) AS minutes,
       ROUND((1 - AVG(skipped)) * 100, 1) AS completion_pct
FROM spotify_streams
GROUP BY platform
ORDER BY minutes DESC;

-- 4. Peak Listening Hours
SELECT hour, ROUND(SUM(minutes_played), 1) AS minutes
FROM spotify_streams
GROUP BY hour
ORDER BY minutes DESC
LIMIT 6;

-- 5. Genre Ranking by Listening Hours
SELECT genre, ROUND(SUM(minutes_played) / 60.0, 1) AS hours,
       RANK() OVER (ORDER BY SUM(minutes_played) DESC) AS genre_rank
FROM spotify_streams
GROUP BY genre;
