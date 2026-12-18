# Power BI DAX & Tableau Guide — Spotify Streaming

## Power BI DAX Measures
```dax
Total Minutes = SUM(spotify_streams[minutes_played])
Total Hours = DIVIDE([Total Minutes], 60, 0)
Total Streams = COUNT(spotify_streams[stream_id])
Skip Rate = DIVIDE(SUM(spotify_streams[skipped]), [Total Streams], 0)
Unique Artists = DISTINCTCOUNT(spotify_streams[artist])
```
