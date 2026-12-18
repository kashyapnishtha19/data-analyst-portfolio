import numpy as np
import pandas as pd

MONTH_ORDER = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
DAY_ORDER = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def build_part2():
    projects = []

    # ============================================================
    # 07. HOSPITAL EMERGENCY ROOM ANALYSIS
    # ============================================================
    def gen_hospital():
        rng = np.random.default_rng(107)
        n = 2800
        depts = ["General Practice", "Orthopedics", "Physiotherapy", "Cardiology", "Neurology", "Renal", "Gastroenterology", "Pediatrics"]
        dept_p = [0.24, 0.14, 0.11, 0.12, 0.10, 0.08, 0.10, 0.11]
        races = ["White", "African American", "Two or More Races", "Asian", "Hispanic", "Other"]
        race_p = [0.30, 0.22, 0.14, 0.14, 0.15, 0.05]
        genders = ["Female", "Male", "Non-Binary"]
        gender_p = [0.50, 0.48, 0.02]
        age_groups = ["0-17", "18-34", "35-49", "50-64", "65+"]
        age_p = [0.16, 0.23, 0.22, 0.21, 0.18]
        dates = pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, n), unit="D")
        hours = rng.choice(list(range(24)), n, p=[
            0.025, 0.02, 0.015, 0.015, 0.015, 0.02, 0.03, 0.04,
            0.05, 0.055, 0.06, 0.06, 0.055, 0.055, 0.055, 0.055,
            0.055, 0.055, 0.05, 0.05, 0.045, 0.04, 0.04, 0.04
        ])

        rows = []
        for i in range(n):
            dept = rng.choice(depts, p=dept_p)
            wait = int(np.clip(rng.gamma(4.2, 8.5) + (10 if dept == "Cardiology" else 0), 5, 118))
            timely = 1 if wait <= 30 else 0
            sat = round(float(np.clip(9.2 - (wait / 18.0) + rng.normal(0, 1.3), 1.0, 10.0)), 1)
            admitted = 1 if rng.random() < (0.58 if dept in ("Cardiology", "Neurology", "Renal") else 0.42) else 0
            d = dates[i]
            rows.append({
                "patient_id": f"ER-{40001+i}",
                "visit_date": d.strftime("%Y-%m-%d"),
                "month": d.strftime("%b"),
                "day_name": d.strftime("%a"),
                "arrival_hour": int(hours[i]),
                "gender": rng.choice(genders, p=gender_p),
                "age_group": rng.choice(age_groups, p=age_p),
                "race": rng.choice(races, p=race_p),
                "department_referral": dept,
                "admission_status": "Admitted" if admitted else "Not Admitted",
                "is_admitted": admitted,
                "wait_time_min": wait,
                "seen_within_30m": timely,
                "satisfaction_score": sat,
            })
        return pd.DataFrame(rows)

    def hosp_insights(df):
        avg_wait = df["wait_time_min"].mean()
        timely_pct = df["seen_within_30m"].mean() * 100
        adm_pct = df["is_admitted"].mean() * 100
        top_dept = df["department_referral"].value_counts().idxmax()
        slow_dept = df.groupby("department_referral")["wait_time_min"].mean().idxmax()
        return [
            f"Average ER wait time is {avg_wait:.1f} min; {timely_pct:.1f}% of patients were seen within the 30-min SLA.",
            f"Overall admission rate is {adm_pct:.1f}% across {len(df):,} emergency room visits.",
            f"Average patient satisfaction score is {df['satisfaction_score'].mean():.2f} / 10 (inversely correlated with wait time).",
            f"{top_dept} receives the most referrals; {slow_dept} has the longest average wait time.",
        ]

    projects.append(({
        "num": 7,
        "slug": "07-hospital-emergency-room",
        "table_name": "er_visits",
        "title": "Hospital Emergency Room Analysis",
        "domain": "Healthcare",
        "badge": "07",
        "accent": "#14b8a6",
        "palette": ["#14b8a6", "#38bdf8", "#818cf8", "#fbbf24", "#fb7185", "#34d399"],
        "tools": ["Power BI", "DAX", "Excel", "SQL", "Python"],
        "description": "Healthcare operations dashboard monitoring ER patient flow, wait times, 30-minute SLA timeliness, admission rates, demographics, and satisfaction scores.",
        "filters": [
            {"col": "department_referral", "label": "Department"},
            {"col": "admission_status", "label": "Admission"},
            {"col": "age_group", "label": "Age Group"},
            {"col": "month", "label": "Month", "order": MONTH_ORDER},
        ],
        "kpis": [
            {"label": "Total ER Visits", "col": "patient_id", "agg": "count", "format": "number", "sub": "Patients recorded"},
            {"label": "Avg Wait Time (min)", "col": "wait_time_min", "agg": "avg", "format": "decimal1", "sub": "Target <= 30 min"},
            {"label": "Seen Within 30 Min", "col": "seen_within_30m", "agg": "pctTrue", "format": "percent", "sub": "SLA timeliness"},
            {"label": "Admission Rate", "col": "is_admitted", "agg": "pctTrue", "format": "percent", "sub": "Admitted patients"},
            {"label": "Avg Satisfaction", "col": "satisfaction_score", "agg": "avg", "format": "decimal2", "sub": "Scale: 1 to 10"},
        ],
        "charts": [
            {"title": "Monthly Patient Volume", "subtitle": "Visits across 2025", "type": "line", "groupBy": "month", "metricCol": "patient_id", "agg": "count", "sort": "label", "order": MONTH_ORDER, "format": "number", "valueLabel": "Visits", "span": 8},
            {"title": "Admission Breakdown", "subtitle": "Admitted vs Discharged", "type": "donut", "groupBy": "admission_status", "metricCol": "patient_id", "agg": "count", "format": "number", "centerLabel": "VISITS", "span": 4},
            {"title": "Visits by Department", "subtitle": "Referral volume", "type": "hbar", "groupBy": "department_referral", "metricCol": "patient_id", "agg": "count", "format": "number", "valueLabel": "Visits", "span": 6},
            {"title": "Avg Wait Time by Department", "subtitle": "Minutes waiting", "type": "hbar", "groupBy": "department_referral", "metricCol": "wait_time_min", "agg": "avg", "format": "decimal1", "valueLabel": "Min", "color": "#fb7185", "span": 6},
            {"title": "Patients by Age Group", "subtitle": "Demographic profile", "type": "bar", "groupBy": "age_group", "metricCol": "patient_id", "agg": "count", "sort": "label", "format": "number", "valueLabel": "Visits", "span": 5},
            {"title": "Hourly ER Arrival Pattern", "subtitle": "24-hour staffing load", "type": "line", "groupBy": "arrival_hour", "metricCol": "patient_id", "agg": "count", "sort": "label", "format": "number", "valueLabel": "Arrivals", "color": "#fbbf24", "span": 7},
        ],
        "tableCols": ["patient_id", "visit_date", "arrival_hour", "gender", "age_group", "department_referral", "admission_status", "wait_time_min", "satisfaction_score"],
        "defaultSort": {"col": "wait_time_min", "dir": "desc"},
        "excel_group_col": "department_referral",
        "excel_metric_col": "wait_time_min",
        "excel_trend_col": "month",
        "insights_fn": hosp_insights,
        "sql": """-- 07. Hospital Emergency Room Queries (SQLite compatible)
-- 1. Core ER KPIs
SELECT COUNT(patient_id) AS total_visits,
       ROUND(AVG(wait_time_min), 1) AS avg_wait_min,
       ROUND(AVG(seen_within_30m) * 100, 2) AS timely_pct,
       ROUND(AVG(is_admitted) * 100, 2) AS admission_rate_pct,
       ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction
FROM er_visits;

-- 2. Department Load & Wait Time
SELECT department_referral, COUNT(*) AS visits,
       ROUND(AVG(wait_time_min), 1) AS avg_wait_min,
       ROUND(AVG(satisfaction_score), 2) AS avg_sat,
       ROUND(AVG(is_admitted) * 100, 1) AS admit_pct
FROM er_visits
GROUP BY department_referral
ORDER BY avg_wait_min DESC;

-- 3. Age Group Breakdown
SELECT age_group, COUNT(*) AS visits, ROUND(AVG(wait_time_min), 1) AS avg_wait,
       ROUND(AVG(is_admitted) * 100, 1) AS admit_pct
FROM er_visits
GROUP BY age_group
ORDER BY age_group;

-- 4. Peak Arrival Hours
SELECT arrival_hour, COUNT(*) AS arrivals, ROUND(AVG(wait_time_min), 1) AS avg_wait
FROM er_visits
GROUP BY arrival_hour
ORDER BY arrivals DESC
LIMIT 8;

-- 5. Wait Time Band vs Satisfaction
SELECT CASE WHEN wait_time_min <= 20 THEN '0-20 min'
            WHEN wait_time_min <= 40 THEN '21-40 min'
            WHEN wait_time_min <= 60 THEN '41-60 min'
            ELSE '60+ min' END AS wait_band,
       COUNT(*) AS patients,
       ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction
FROM er_visits
GROUP BY wait_band
ORDER BY avg_satisfaction DESC;""",
        "dax_tableau": """# Power BI DAX & Tableau Guide — Hospital ER Analysis

## Power BI DAX Measures
```dax
Total Patients = COUNT(er_visits[patient_id])
Avg Wait Time = AVERAGE(er_visits[wait_time_min])
Timely Visits % = DIVIDE(SUM(er_visits[seen_within_30m]), [Total Patients], 0)
Admission Rate = DIVIDE(SUM(er_visits[is_admitted]), [Total Patients], 0)
Avg Satisfaction = AVERAGE(er_visits[satisfaction_score])
```
""",
    }, gen_hospital()))

    # ============================================================
    # 08. SPOTIFY STREAMING ANALYSIS
    # ============================================================
    def gen_spotify():
        rng = np.random.default_rng(108)
        n = 2500
        artists = [
            "Taylor Swift", "The Weeknd", "Drake", "Bad Bunny", "Arijit Singh",
            "Ed Sheeran", "Billie Eilish", "Dua Lipa", "Travis Scott", "Kendrick Lamar",
            "Shreya Ghoshal", "Coldplay", "Ariana Grande", "SZA"
        ]
        genres = ["Pop", "Hip-Hop", "R&B", "Indie", "Bollywood", "Latin", "Electronic", "Rock"]
        platforms = ["Mobile", "Desktop", "Web Player", "Smart Speaker"]
        plat_p = [0.64, 0.21, 0.09, 0.06]
        reasons_end = ["trackdone", "fwdbtn", "endplay", "backbtn", "logout"]
        end_p = [0.62, 0.19, 0.09, 0.06, 0.04]
        dates = pd.to_datetime("2024-01-01") + pd.to_timedelta(rng.integers(0, 730, n), unit="D")
        hours = rng.choice(list(range(24)), n, p=[
            0.03, 0.02, 0.015, 0.01, 0.01, 0.015, 0.025, 0.04,
            0.055, 0.06, 0.055, 0.05, 0.045, 0.05, 0.055, 0.055,
            0.06, 0.065, 0.065, 0.06, 0.055, 0.045, 0.035, 0.025
        ])

        rows = []
        for i in range(n):
            art = rng.choice(artists, p=[0.11, 0.10, 0.09, 0.08, 0.09, 0.07, 0.07, 0.06, 0.06, 0.06, 0.06, 0.05, 0.05, 0.05])
            genre = "Bollywood" if art in ("Arijit Singh", "Shreya Ghoshal") else "Latin" if art == "Bad Bunny" else rng.choice(["Pop", "Hip-Hop", "R&B", "Indie", "Electronic", "Rock"], p=[0.30, 0.24, 0.14, 0.11, 0.11, 0.10])
            end_r = rng.choice(reasons_end, p=end_p)
            skipped = 1 if end_r == "fwdbtn" else 0
            mins = round(float(rng.uniform(0.3, 1.4) if skipped else np.clip(rng.normal(3.45, 0.85), 1.8, 6.2)), 2)
            shuffle = 1 if rng.random() < 0.57 else 0
            d = dates[i]
            rows.append({
                "stream_id": i + 1,
                "played_date": d.strftime("%Y-%m-%d"),
                "year": int(d.year),
                "month": d.strftime("%b"),
                "day_name": d.strftime("%a"),
                "hour": int(hours[i]),
                "artist": art,
                "track": f"{art.split()[0]} Track #{rng.integers(1, 25):02d}",
                "genre": genre,
                "platform": rng.choice(platforms, p=plat_p),
                "shuffle_mode": "Shuffle" if shuffle else "Sequential",
                "skipped": skipped,
                "end_reason": end_r,
                "minutes_played": mins,
            })
        return pd.DataFrame(rows)

    def spot_insights(df):
        top_art = df.groupby("artist")["minutes_played"].sum().idxmax()
        top_plat = df.groupby("platform")["minutes_played"].sum().idxmax()
        skip_pct = df["skipped"].mean() * 100
        peak_hr = int(df.groupby("hour")["minutes_played"].sum().idxmax())
        total_hrs = df["minutes_played"].sum() / 60
        return [
            f"Total listening time is {total_hrs:,.1f} hours ({df['minutes_played'].sum():,.0f} minutes) across {len(df):,} streams.",
            f"Most-streamed artist by listening time is {top_art}.",
            f"{top_plat} dominates playback share; peak listening hour is {peak_hr}:00.",
            f"Overall track skip rate is {skip_pct:.1f}%.",
        ]

    projects.append(({
        "num": 8,
        "slug": "08-spotify-analysis",
        "table_name": "spotify_streams",
        "title": "Spotify Streaming Analysis",
        "domain": "Media & Entertainment",
        "badge": "08",
        "accent": "#22c55e",
        "palette": ["#22c55e", "#10b981", "#38bdf8", "#a78bfa", "#fbbf24", "#fb7185"],
        "tools": ["Power BI", "Advanced DAX", "SQL", "Python"],
        "description": "Personal & product streaming analytics covering listening minutes, top artists, genre mix, hourly/daily habits, platform split, and skip rates.",
        "filters": [
            {"col": "year", "label": "Year"},
            {"col": "platform", "label": "Platform"},
            {"col": "genre", "label": "Genre"},
            {"col": "shuffle_mode", "label": "Playback Mode"},
        ],
        "kpis": [
            {"label": "Total Minutes Played", "col": "minutes_played", "agg": "sum", "format": "compact", "sub": "Cumulative listening"},
            {"label": "Total Streams", "col": "stream_id", "agg": "count", "format": "number", "sub": "Playback events"},
            {"label": "Unique Artists", "col": "artist", "agg": "nunique", "format": "number", "sub": "Distinct artists"},
            {"label": "Skip Rate", "col": "skipped", "agg": "pctTrue", "format": "percent", "sub": "Forward-skipped tracks"},
        ],
        "charts": [
            {"title": "Monthly Listening Trend", "subtitle": "Minutes played per month", "type": "line", "groupBy": "month", "metricCol": "minutes_played", "agg": "sum", "sort": "label", "order": MONTH_ORDER, "format": "compact", "valueLabel": "Minutes", "span": 8},
            {"title": "Platform Share", "subtitle": "Listening by device", "type": "donut", "groupBy": "platform", "metricCol": "minutes_played", "agg": "sum", "format": "compact", "centerLabel": "MINUTES", "span": 4},
            {"title": "Top 10 Artists by Minutes", "subtitle": "Most played artists", "type": "hbar", "groupBy": "artist", "metricCol": "minutes_played", "agg": "sum", "limit": 10, "format": "compact", "valueLabel": "Minutes", "span": 6},
            {"title": "Listening by Genre", "subtitle": "Total minutes", "type": "bar", "groupBy": "genre", "metricCol": "minutes_played", "agg": "sum", "format": "compact", "valueLabel": "Minutes", "span": 6},
            {"title": "Listening by Hour of Day", "subtitle": "Daily rhythm", "type": "line", "groupBy": "hour", "metricCol": "minutes_played", "agg": "sum", "sort": "label", "format": "compact", "valueLabel": "Minutes", "color": "#38bdf8", "span": 7},
            {"title": "Skip Rate by Platform", "subtitle": "% skipped", "type": "bar", "groupBy": "platform", "metricCol": "skipped", "agg": "pctTrue", "format": "percent", "valueLabel": "Skip %", "color": "#fb7185", "span": 5},
        ],
        "tableCols": ["stream_id", "played_date", "hour", "artist", "track", "genre", "platform", "shuffle_mode", "skipped", "minutes_played"],
        "defaultSort": {"col": "minutes_played", "dir": "desc"},
        "excel_group_col": "artist",
        "excel_metric_col": "minutes_played",
        "excel_trend_col": "month",
        "insights_fn": spot_insights,
        "sql": """-- 08. Spotify Streaming Analysis Queries (SQLite compatible)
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
GROUP BY genre;""",
        "dax_tableau": """# Power BI DAX & Tableau Guide — Spotify Streaming

## Power BI DAX Measures
```dax
Total Minutes = SUM(spotify_streams[minutes_played])
Total Hours = DIVIDE([Total Minutes], 60, 0)
Total Streams = COUNT(spotify_streams[stream_id])
Skip Rate = DIVIDE(SUM(spotify_streams[skipped]), [Total Streams], 0)
Unique Artists = DISTINCTCOUNT(spotify_streams[artist])
```
""",
    }, gen_spotify()))

    # ============================================================
    # 09. IPL ANALYSIS (2008–2026)
    # ============================================================
    def gen_ipl():
        rng = np.random.default_rng(109)
        teams = ["MI", "CSK", "RCB", "KKR", "SRH", "RR", "DC", "PBKS", "GT", "LSG"]
        venues = ["Wankhede Stadium", "M. A. Chidambaram", "Eden Gardens", "M. Chinnaswamy", "Narendra Modi Stadium", "Rajiv Gandhi Intl", "Sawai Mansingh", "Arun Jaitley Stadium"]
        batters = ["V Kohli", "R Sharma", "S Raina", "D Warner", "AB de Villiers", "S Dhawan", "KL Rahul", "MS Dhoni", "S Gill", "S Suryakumar"]
        seasons = list(range(2008, 2027))
        rows = []
        mid = 1
        for yr in seasons:
            matches_in_yr = 74 if yr >= 2022 else 60
            avail_teams = teams if yr >= 2022 else teams[:8]
            for _ in range(matches_in_yr):
                t1, t2 = rng.choice(avail_teams, size=2, replace=False)
                toss_w = t1 if rng.random() < 0.5 else t2
                toss_dec = rng.choice(["field", "bat"], p=[0.63, 0.37])
                win_bias = 0.55 if toss_dec == "field" else 0.48
                winner = toss_w if rng.random() < win_bias else (t2 if toss_w == t1 else t1)
                first_runs = int(np.clip(rng.normal(174 + (yr - 2008) * 1.15, 25), 110, 268))
                second_runs = int(first_runs + rng.integers(1, 14)) if (
                    (toss_dec == "bat" and winner != toss_w) or (toss_dec == "field" and winner == toss_w)
                ) else int(max(95, first_runs - rng.integers(1, 45)))
                sixes = int(np.clip(rng.poisson(14 + (yr - 2008) * 0.25), 4, 34))
                fours = int(np.clip(rng.poisson(29 + (yr - 2008) * 0.12), 14, 52))
                rows.append({
                    "match_id": mid,
                    "season": yr,
                    "venue": rng.choice(venues),
                    "team_1": t1,
                    "team_2": t2,
                    "toss_winner": toss_w,
                    "toss_decision": toss_dec,
                    "winner": winner,
                    "toss_match_same": 1 if toss_w == winner else 0,
                    "win_by_chase": 1 if ((toss_dec == "bat" and winner != toss_w) or (toss_dec == "field" and winner == toss_w)) else 0,
                    "total_runs": first_runs + second_runs,
                    "first_innings_runs": first_runs,
                    "sixes": sixes,
                    "fours": fours,
                    "player_of_match": rng.choice(batters),
                })
                mid += 1
        return pd.DataFrame(rows)

    def ipl_insights(df):
        top_team = df["winner"].value_counts().idxmax()
        top_wins = int(df["winner"].value_counts().max())
        chase_pct = df["win_by_chase"].mean() * 100
        toss_pct = df["toss_match_same"].mean() * 100
        avg_1st = df["first_innings_runs"].mean()
        return [
            f"Simulated {len(df):,} IPL matches across 2008–2026 ({df['season'].nunique()} seasons) — average 1st innings score: {avg_1st:.1f}.",
            f"Most successful franchise in this dataset: {top_team} with {top_wins} wins.",
            f"Chasing teams won {chase_pct:.1f}% of matches; toss winners won the match {toss_pct:.1f}% of the time.",
            f"Boundary production totaled {df['sixes'].sum():,} sixes and {df['fours'].sum():,} fours.",
        ]

    projects.append(({
        "num": 9,
        "slug": "09-ipl-analysis",
        "table_name": "ipl_matches",
        "title": "IPL Analysis (2008–2026)",
        "domain": "Sports Analytics",
        "badge": "09",
        "accent": "#8b5cf6",
        "palette": ["#8b5cf6", "#f59e0b", "#38bdf8", "#22c55e", "#fb7185", "#14b8a6"],
        "tools": ["Power BI", "SQL", "Python", "Excel"],
        "description": "Combined 2008–2026 IPL cricket analytics covering franchise wins, season scoring trends, toss impact, chasing advantage, venues, and boundary hitters. (Synthetic match-level simulation.)",
        "filters": [
            {"col": "season", "label": "Season"},
            {"col": "winner", "label": "Winning Team"},
            {"col": "toss_decision", "label": "Toss Decision"},
            {"col": "venue", "label": "Venue"},
        ],
        "kpis": [
            {"label": "Total Matches", "col": "match_id", "agg": "count", "format": "number", "sub": "2008–2026 seasons"},
            {"label": "Total Runs", "col": "total_runs", "agg": "sum", "format": "compact", "sub": "Combined innings"},
            {"label": "Total Sixes", "col": "sixes", "agg": "sum", "format": "compact", "sub": "Maximums hit"},
            {"label": "Chase Win %", "col": "win_by_chase", "agg": "pctTrue", "format": "percent", "sub": "Batting second wins"},
            {"label": "Toss Advantage %", "col": "toss_match_same", "agg": "pctTrue", "format": "percent", "sub": "Toss & match winner"},
        ],
        "charts": [
            {"title": "Avg 1st Innings Score by Season", "subtitle": "T20 scoring evolution (2008–2026)", "type": "line", "groupBy": "season", "metricCol": "first_innings_runs", "agg": "avg", "sort": "label", "startZero": False, "format": "decimal1", "valueLabel": "Avg Score", "span": 8},
            {"title": "Toss Decision Split", "subtitle": "Bat vs Field first", "type": "donut", "groupBy": "toss_decision", "metricCol": "match_id", "agg": "count", "format": "number", "centerLabel": "MATCHES", "span": 4},
            {"title": "Total Wins by Franchise", "subtitle": "All-time wins", "type": "hbar", "groupBy": "winner", "metricCol": "match_id", "agg": "count", "format": "number", "valueLabel": "Wins", "span": 6},
            {"title": "Sixes per Season", "subtitle": "Power-hitting trend", "type": "bar", "groupBy": "season", "metricCol": "sixes", "agg": "sum", "sort": "label", "format": "number", "valueLabel": "Sixes", "color": "#f59e0b", "span": 6},
            {"title": "Avg Match Runs by Venue", "subtitle": "High-scoring grounds", "type": "hbar", "groupBy": "venue", "metricCol": "total_runs", "agg": "avg", "format": "decimal1", "valueLabel": "Avg Runs", "color": "#38bdf8", "span": 6},
            {"title": "Top Player of the Match Awards", "subtitle": "Most POTM trophies", "type": "hbar", "groupBy": "player_of_match", "metricCol": "match_id", "agg": "count", "limit": 8, "format": "number", "valueLabel": "Awards", "color": "#22c55e", "span": 6},
        ],
        "tableCols": ["match_id", "season", "venue", "team_1", "team_2", "toss_decision", "winner", "first_innings_runs", "total_runs", "sixes", "player_of_match"],
        "defaultSort": {"col": "total_runs", "dir": "desc"},
        "excel_group_col": "winner",
        "excel_metric_col": "total_runs",
        "excel_trend_col": "season",
        "insights_fn": ipl_insights,
        "sql": """-- 09. IPL Analysis (2008-2026) Queries (SQLite compatible)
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
LIMIT 10;""",
        "dax_tableau": """# Power BI DAX & Tableau Guide — IPL Analysis (2008–2026)

## Power BI DAX Measures
```dax
Total Matches = COUNT(ipl_matches[match_id])
Total Runs = SUM(ipl_matches[total_runs])
Total Sixes = SUM(ipl_matches[sixes])
Chase Win % = DIVIDE(SUM(ipl_matches[win_by_chase]), [Total Matches], 0)
Toss Win % = DIVIDE(SUM(ipl_matches[toss_match_same]), [Total Matches], 0)
Avg 1st Innings Score = AVERAGE(ipl_matches[first_innings_runs])
```
""",
    }, gen_ipl()))

    # ============================================================
    # 10. E-COMMERCE SALES ANALYSIS
    # ============================================================
    def gen_ecommerce():
        rng = np.random.default_rng(110)
        n = 3000
        channels = ["Mobile App", "Website", "Marketplace", "Social Shop"]
        ch_p = [0.40, 0.31, 0.19, 0.10]
        payments = ["UPI", "Credit Card", "Debit Card", "Net Banking", "Cash on Delivery"]
        pay_p = [0.38, 0.27, 0.15, 0.08, 0.12]
        cats = {
            "Electronics": (185, 0.16, 0.09),
            "Fashion": (62, 0.28, 0.18),
            "Home & Kitchen": (78, 0.24, 0.10),
            "Beauty & Care": (38, 0.34, 0.06),
            "Sports & Fitness": (92, 0.22, 0.11),
            "Books & Media": (26, 0.30, 0.04),
        }
        regions = ["North", "South", "East", "West", "Central"]
        statuses = ["Delivered", "Returned", "Cancelled"]
        dates = pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, n), unit="D")

        rows = []
        for i in range(n):
            cat = rng.choice(list(cats.keys()), p=[0.24, 0.26, 0.17, 0.14, 0.11, 0.08])
            base_p, margin_r, ret_r = cats[cat]
            qty = int(rng.choice([1, 2, 3, 4], p=[0.58, 0.27, 0.11, 0.04]))
            disc = float(rng.choice([0, 0.05, 0.10, 0.15, 0.25], p=[0.35, 0.18, 0.22, 0.15, 0.10]))
            rev = round(float(np.clip(rng.normal(base_p, base_p * 0.35), 12, 950)) * qty * (1 - disc), 2)
            r = rng.random()
            if r < ret_r:
                status = "Returned"
                profit = round(-rev * 0.15, 2)
            elif r < ret_r + 0.04:
                status = "Cancelled"
                profit = 0.0
            else:
                status = "Delivered"
                profit = round(rev * (margin_r - disc * 0.35), 2)
            d = dates[i]
            rows.append({
                "order_id": f"EC-{60001+i}",
                "order_date": d.strftime("%Y-%m-%d"),
                "month": d.strftime("%b"),
                "customer_id": f"C-{rng.integers(1001, 2200)}",
                "region": rng.choice(regions),
                "channel": rng.choice(channels, p=ch_p),
                "category": cat,
                "payment_method": rng.choice(payments, p=pay_p),
                "order_status": status,
                "is_returned": 1 if status == "Returned" else 0,
                "quantity": qty,
                "discount_pct": round(disc * 100, 0),
                "revenue": rev,
                "profit": profit,
                "rating": int(rng.choice([1, 2, 3, 4, 5], p=[0.04, 0.06, 0.14, 0.32, 0.44])),
            })
        return pd.DataFrame(rows)

    def ecom_insights(df):
        ret_rate = df["is_returned"].mean() * 100
        top_ch = df.groupby("channel")["revenue"].sum().idxmax()
        top_cat = df.groupby("category")["revenue"].sum().idxmax()
        worst_ret = df.groupby("category")["is_returned"].mean().idxmax()
        return [
            f"Generated ${df['revenue'].sum()/1e3:,.1f}K gross revenue across {len(df):,} orders from {df['customer_id'].nunique():,} unique shoppers.",
            f"{top_ch} drives the highest sales volume; {top_cat} leads category revenue.",
            f"Overall return rate is {ret_rate:.1f}% — {worst_ret} records the highest return rate.",
            f"Average customer rating is {df['rating'].mean():.2f} / 5 stars.",
        ]

    projects.append(({
        "num": 10,
        "slug": "10-ecommerce-sales",
        "table_name": "ecommerce_orders",
        "title": "E-commerce Sales Analysis",
        "domain": "E-commerce & D2C",
        "badge": "10",
        "accent": "#ec4899",
        "palette": ["#ec4899", "#8b5cf6", "#38bdf8", "#10b981", "#f59e0b", "#64748b"],
        "tools": ["Power BI", "SQL", "Excel", "Python"],
        "description": "Online store analytics tracking gross revenue, net profit, AOV, return rates, payment method adoption, shopping channels, and customer ratings.",
        "filters": [
            {"col": "channel", "label": "Channel"},
            {"col": "category", "label": "Category"},
            {"col": "order_status", "label": "Order Status"},
            {"col": "payment_method", "label": "Payment"},
        ],
        "kpis": [
            {"label": "Gross Revenue", "col": "revenue", "agg": "sum", "format": "currency", "sub": "Total order value"},
            {"label": "Net Profit", "col": "profit", "agg": "sum", "format": "currency", "sub": "After returns & discounts"},
            {"label": "Avg Order Value", "col": "revenue", "agg": "avg", "format": "currency2", "sub": "Revenue per order"},
            {"label": "Return Rate", "col": "is_returned", "agg": "pctTrue", "format": "percent", "sub": "Returned orders %"},
            {"label": "Avg Rating", "col": "rating", "agg": "avg", "format": "decimal2", "sub": "Out of 5.0 stars"},
        ],
        "charts": [
            {"title": "Monthly Revenue Trend", "subtitle": "E-commerce sales cycle", "type": "line", "groupBy": "month", "metricCol": "revenue", "agg": "sum", "sort": "label", "order": MONTH_ORDER, "format": "currency", "valueLabel": "Revenue", "span": 8},
            {"title": "Revenue by Channel", "subtitle": "App vs Web vs Marketplace", "type": "donut", "groupBy": "channel", "metricCol": "revenue", "agg": "sum", "format": "currency", "centerLabel": "CHANNEL", "span": 4},
            {"title": "Revenue by Category", "subtitle": "Merchandise breakdown", "type": "hbar", "groupBy": "category", "metricCol": "revenue", "agg": "sum", "format": "currency", "valueLabel": "Revenue", "span": 6},
            {"title": "Return Rate by Category", "subtitle": "Reverse-logistics hotspot", "type": "bar", "groupBy": "category", "metricCol": "is_returned", "agg": "pctTrue", "format": "percent", "valueLabel": "Return %", "color": "#f43f5e", "span": 6},
            {"title": "Payment Method Share", "subtitle": "Checkout preference", "type": "donut", "groupBy": "payment_method", "metricCol": "order_id", "agg": "count", "format": "number", "centerLabel": "ORDERS", "span": 5},
            {"title": "Revenue by Region", "subtitle": "Regional demand", "type": "bar", "groupBy": "region", "metricCol": "revenue", "agg": "sum", "format": "currency", "valueLabel": "Revenue", "color": "#8b5cf6", "span": 7},
        ],
        "tableCols": ["order_id", "order_date", "customer_id", "channel", "category", "payment_method", "order_status", "revenue", "profit", "rating"],
        "defaultSort": {"col": "revenue", "dir": "desc"},
        "excel_group_col": "category",
        "excel_metric_col": "revenue",
        "excel_trend_col": "month",
        "insights_fn": ecom_insights,
        "sql": """-- 10. E-commerce Sales Analysis Queries (SQLite compatible)
-- 1. Core KPIs
SELECT COUNT(*) AS orders, COUNT(DISTINCT customer_id) AS customers,
       ROUND(SUM(revenue), 2) AS gross_revenue, ROUND(SUM(profit), 2) AS net_profit,
       ROUND(AVG(is_returned) * 100, 2) AS return_rate_pct
FROM ecommerce_orders;

-- 2. Channel Performance
SELECT channel, COUNT(*) AS orders, ROUND(SUM(revenue), 2) AS revenue, ROUND(AVG(revenue), 2) AS aov
FROM ecommerce_orders
GROUP BY channel
ORDER BY revenue DESC;

-- 3. Category Return Rates
SELECT category, COUNT(*) AS orders, ROUND(SUM(revenue), 2) AS revenue,
       ROUND(AVG(is_returned) * 100, 2) AS return_rate_pct
FROM ecommerce_orders
GROUP BY category
ORDER BY return_rate_pct DESC;

-- 4. Repeat Customers
WITH cust AS (
    SELECT customer_id, COUNT(*) AS orders, ROUND(SUM(revenue), 2) AS total_spend
    FROM ecommerce_orders
    GROUP BY customer_id
)
SELECT customer_id, orders, total_spend
FROM cust
ORDER BY total_spend DESC
LIMIT 10;""",
        "dax_tableau": """# Power BI DAX & Tableau Guide — E-commerce Sales

## Power BI DAX Measures
```dax
Gross Revenue = SUM(ecommerce_orders[revenue])
Net Profit = SUM(ecommerce_orders[profit])
AOV = DIVIDE([Gross Revenue], COUNT(ecommerce_orders[order_id]), 0)
Return Rate = DIVIDE(SUM(ecommerce_orders[is_returned]), COUNT(ecommerce_orders[order_id]), 0)
Repeat Customers = COUNTROWS(FILTER(VALUES(ecommerce_orders[customer_id]), CALCULATE(COUNTROWS(ecommerce_orders)) > 1))
```
""",
    }, gen_ecommerce()))

    # ============================================================
    # 11. INSURANCE RISK & CLAIMS ANALYSIS
    # ============================================================
    def gen_insurance():
        rng = np.random.default_rng(111)
        n = 2500
        policy_types = ["Auto", "Health", "Home", "Life", "Travel"]
        pt_p = [0.34, 0.28, 0.18, 0.12, 0.08]
        prem_base = {"Auto": 1450, "Health": 3200, "Home": 1900, "Life": 2600, "Travel": 340}
        claim_prob = {"Auto": 0.29, "Health": 0.36, "Home": 0.18, "Life": 0.07, "Travel": 0.22}
        regions = ["Northeast", "Southeast", "Midwest", "West", "Southwest"]
        age_bands = ["18-29", "30-44", "45-59", "60+"]
        risk_tiers = ["Low", "Medium", "High"]
        dates = pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, n), unit="D")

        rows = []
        for i in range(n):
            pt = rng.choice(policy_types, p=pt_p)
            risk = rng.choice(risk_tiers, p=[0.46, 0.37, 0.17])
            risk_mult = {"Low": 0.85, "Medium": 1.08, "High": 1.48}[risk]
            prem = round(float(np.clip(rng.normal(prem_base[pt] * risk_mult, prem_base[pt] * 0.22), 180, 9500)), 2)
            has_claim = rng.random() < (claim_prob[pt] * (1.35 if risk == "High" else 0.75 if risk == "Low" else 1.0))
            if has_claim:
                claim_amt = round(float(prem * rng.uniform(0.9, 5.2) if pt != "Life" else prem * rng.uniform(2.0, 9.0)), 2)
                claim_status = rng.choice(["Approved", "Pending", "Rejected"], p=[0.74, 0.14, 0.12])
                paid = claim_amt if claim_status == "Approved" else 0.0
                fraud_flag = 1 if (claim_status == "Rejected" and rng.random() < 0.38) else 0
            else:
                claim_amt = 0.0
                paid = 0.0
                claim_status = "No Claim"
                fraud_flag = 0
            d = dates[i]
            rows.append({
                "policy_id": f"POL-{70001+i}",
                "policy_date": d.strftime("%Y-%m-%d"),
                "month": d.strftime("%b"),
                "policy_type": pt,
                "region": rng.choice(regions),
                "age_band": rng.choice(age_bands, p=[0.19, 0.31, 0.30, 0.20]),
                "risk_tier": risk,
                "claim_filed": 1 if has_claim else 0,
                "claim_status": claim_status,
                "fraud_flag": fraud_flag,
                "annual_premium": prem,
                "claim_amount": claim_amt,
                "claim_paid": paid,
            })
        return pd.DataFrame(rows)

    def ins_insights(df):
        loss_ratio = df["claim_paid"].sum() / df["annual_premium"].sum() * 100
        claim_freq = df["claim_filed"].mean() * 100
        top_loss_type = (df.groupby("policy_type")["claim_paid"].sum() / df.groupby("policy_type")["annual_premium"].sum()).idxmax()
        fraud_cnt = int(df["fraud_flag"].sum())
        return [
            f"Overall portfolio Loss Ratio is {loss_ratio:.1f}% (${df['claim_paid'].sum()/1e6:.2f}M paid vs ${df['annual_premium'].sum()/1e6:.2f}M premiums).",
            f"Claim frequency across policies is {claim_freq:.1f}%.",
            f"{top_loss_type} insurance exhibits the highest loss ratio among policy lines.",
            f"{fraud_cnt} suspicious claims were flagged for fraud investigation.",
        ]

    projects.append(({
        "num": 11,
        "slug": "11-insurance-risk-claims",
        "table_name": "insurance_claims",
        "title": "Insurance Risk & Claims Analysis",
        "domain": "Insurance & Risk",
        "badge": "11",
        "accent": "#ef4444",
        "palette": ["#ef4444", "#f59e0b", "#38bdf8", "#10b981", "#8b5cf6", "#64748b"],
        "tools": ["Power BI", "SQL", "Excel", "Python"],
        "description": "Underwriting and actuarial dashboard evaluating premiums collected, approved claim payouts, loss ratios, risk tiers, claim frequency, and fraud flags.",
        "filters": [
            {"col": "policy_type", "label": "Policy Type"},
            {"col": "risk_tier", "label": "Risk Tier"},
            {"col": "region", "label": "Region"},
            {"col": "claim_status", "label": "Claim Status"},
        ],
        "kpis": [
            {"label": "Total Policies", "col": "policy_id", "agg": "count", "format": "number", "sub": "Active policies"},
            {"label": "Total Premiums", "col": "annual_premium", "agg": "sum", "format": "currency", "sub": "Written premium"},
            {"label": "Claims Paid", "col": "claim_paid", "agg": "sum", "format": "currency", "sub": "Approved payouts"},
            {"label": "Loss Ratio", "numCol": "claim_paid", "denCol": "annual_premium", "agg": "ratio", "format": "percent", "sub": "Claims Paid / Premium"},
            {"label": "Claim Frequency", "col": "claim_filed", "agg": "pctTrue", "format": "percent", "sub": "Policies with claims"},
        ],
        "charts": [
            {"title": "Claims Paid by Month", "subtitle": "Monthly payout trend", "type": "line", "groupBy": "month", "metricCol": "claim_paid", "agg": "sum", "sort": "label", "order": MONTH_ORDER, "format": "currency", "valueLabel": "Paid", "span": 8},
            {"title": "Claim Status Distribution", "subtitle": "Portfolio status mix", "type": "donut", "groupBy": "claim_status", "metricCol": "policy_id", "agg": "count", "format": "number", "centerLabel": "POLICIES", "span": 4},
            {"title": "Loss Ratio by Policy Type", "subtitle": "Paid / Premium %", "type": "bar", "groupBy": "policy_type", "numCol": "claim_paid", "denCol": "annual_premium", "agg": "ratio", "format": "percent", "valueLabel": "Loss Ratio", "span": 6},
            {"title": "Loss Ratio by Risk Tier", "subtitle": "Low / Medium / High", "type": "bar", "groupBy": "risk_tier", "numCol": "claim_paid", "denCol": "annual_premium", "agg": "ratio", "sort": "label", "order": ["Low", "Medium", "High"], "format": "percent", "valueLabel": "Loss Ratio", "color": "#f59e0b", "span": 6},
            {"title": "Premiums by Policy Type", "subtitle": "Written premium mix", "type": "donut", "groupBy": "policy_type", "metricCol": "annual_premium", "agg": "sum", "format": "currency", "centerLabel": "PREMIUM", "span": 5},
            {"title": "Claims Paid by Region", "subtitle": "Regional severity", "type": "hbar", "groupBy": "region", "metricCol": "claim_paid", "agg": "sum", "format": "currency", "valueLabel": "Paid", "color": "#38bdf8", "span": 7},
        ],
        "tableCols": ["policy_id", "policy_date", "policy_type", "region", "age_band", "risk_tier", "claim_status", "annual_premium", "claim_amount", "claim_paid", "fraud_flag"],
        "defaultSort": {"col": "claim_paid", "dir": "desc"},
        "excel_group_col": "policy_type",
        "excel_metric_col": "claim_paid",
        "excel_trend_col": "month",
        "insights_fn": ins_insights,
        "sql": """-- 11. Insurance Risk & Claims Queries (SQLite compatible)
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
ORDER BY total_paid DESC;""",
        "dax_tableau": """# Power BI DAX & Tableau Guide — Insurance Risk & Claims

## Power BI DAX Measures
```dax
Total Premiums = SUM(insurance_claims[annual_premium])
Total Claims Paid = SUM(insurance_claims[claim_paid])
Loss Ratio = DIVIDE([Total Claims Paid], [Total Premiums], 0)
Claim Frequency = DIVIDE(SUM(insurance_claims[claim_filed]), COUNT(insurance_claims[policy_id]), 0)
Flagged Claims = SUM(insurance_claims[fraud_flag])
```
""",
    }, gen_insurance()))

    # ============================================================
    # 12. FACEBOOK & INSTAGRAM (META) AD PERFORMANCE
    # ============================================================
    def gen_meta_ads():
        rng = np.random.default_rng(112)
        n = 2200
        platforms = ["Instagram", "Facebook"]
        plat_p = [0.54, 0.46]
        formats = ["Reels", "Stories", "Feed Image", "Carousel", "Video"]
        fmt_p = [0.28, 0.22, 0.18, 0.16, 0.16]
        objectives = ["Conversions", "Traffic", "Lead Generation", "Brand Awareness"]
        obj_p = [0.35, 0.28, 0.22, 0.15]
        audiences = ["18-24", "25-34", "35-44", "45-54", "55+"]
        aud_p = [0.22, 0.34, 0.22, 0.14, 0.08]
        countries = ["United States", "India", "United Kingdom", "Canada", "Australia", "Germany"]
        dates = pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, n), unit="D")

        rows = []
        for i in range(n):
            plat = rng.choice(platforms, p=plat_p)
            fmt = rng.choice(formats, p=fmt_p)
            obj = rng.choice(objectives, p=obj_p)
            spend = round(float(np.clip(rng.gamma(2.8, 120), 40, 2200)), 2)
            cpm = float(rng.uniform(4.5, 11.5) if plat == "Facebook" else rng.uniform(5.2, 13.0))
            impressions = int(spend / cpm * 1000)
            ctr = float(np.clip(rng.normal(0.022 if fmt == "Reels" else 0.0155, 0.0045), 0.004, 0.048))
            clicks = max(1, int(impressions * ctr))
            conv_rate = float(np.clip(rng.normal(0.048 if obj == "Conversions" else 0.028, 0.012), 0.005, 0.11))
            conversions = max(0, int(clicks * conv_rate))
            aov = float(rng.uniform(38, 115))
            revenue = round(conversions * aov, 2)
            d = dates[i]
            rows.append({
                "ad_id": f"AD-{90001+i}",
                "date": d.strftime("%Y-%m-%d"),
                "month": d.strftime("%b"),
                "platform": plat,
                "ad_format": fmt,
                "objective": obj,
                "age_audience": rng.choice(audiences, p=aud_p),
                "country": rng.choice(countries, p=[0.30, 0.24, 0.14, 0.12, 0.10, 0.10]),
                "spend": spend,
                "impressions": impressions,
                "clicks": clicks,
                "conversions": conversions,
                "revenue": revenue,
            })
        return pd.DataFrame(rows)

    def meta_insights(df):
        roas = df["revenue"].sum() / df["spend"].sum()
        ctr = df["clicks"].sum() / df["impressions"].sum() * 100
        cpc = df["spend"].sum() / df["clicks"].sum()
        best_fmt = (df.groupby("ad_format")["revenue"].sum() / df.groupby("ad_format")["spend"].sum()).idxmax()
        best_plat = (df.groupby("platform")["revenue"].sum() / df.groupby("platform")["spend"].sum()).idxmax()
        return [
            f"Overall ROAS is {roas:.2f}x (${df['revenue'].sum()/1e6:.2f}M revenue on ${df['spend'].sum()/1e3:,.1f}K ad spend).",
            f"Blended CTR is {ctr:.2f}% with average CPC of ${cpc:.2f}.",
            f"{best_plat} delivers the stronger ROAS; {best_fmt} is the top-converting creative format.",
            f"Generated {df['conversions'].sum():,} conversions across {df['impressions'].sum()/1e6:.1f}M impressions.",
        ]

    projects.append(({
        "num": 12,
        "slug": "12-meta-ad-performance",
        "table_name": "meta_ads",
        "title": "Meta (Facebook & Instagram) Ad Performance",
        "domain": "Digital Marketing",
        "badge": "12",
        "accent": "#2563eb",
        "palette": ["#2563eb", "#e1306c", "#8b5cf6", "#10b981", "#f59e0b", "#38bdf8"],
        "tools": ["Power BI", "SQL", "Excel", "Python"],
        "description": "Paid social marketing dashboard tracking Meta ad spend, impressions, clicks, CTR, CPC, conversions, attributed revenue, and ROAS across Facebook and Instagram.",
        "filters": [
            {"col": "platform", "label": "Platform"},
            {"col": "ad_format", "label": "Ad Format"},
            {"col": "objective", "label": "Objective"},
            {"col": "country", "label": "Country"},
        ],
        "kpis": [
            {"label": "Total Ad Spend", "col": "spend", "agg": "sum", "format": "currency", "sub": "Media investment"},
            {"label": "Attributed Revenue", "col": "revenue", "agg": "sum", "format": "currency", "sub": "Conversion value"},
            {"label": "ROAS", "numCol": "revenue", "denCol": "spend", "agg": "ratio", "format": "decimal2", "sub": "Return on ad spend (x)"},
            {"label": "CTR", "numCol": "clicks", "denCol": "impressions", "agg": "ratio", "format": "percent", "sub": "Clicks / Impressions"},
            {"label": "Avg CPC", "numCol": "spend", "denCol": "clicks", "agg": "ratio", "format": "currency2", "sub": "Cost per click"},
        ],
        "charts": [
            {"title": "Monthly Ad Spend Trend", "subtitle": "Budget pacing", "type": "line", "groupBy": "month", "metricCol": "spend", "agg": "sum", "sort": "label", "order": MONTH_ORDER, "format": "currency", "valueLabel": "Spend", "span": 8},
            {"title": "Spend by Platform", "subtitle": "Instagram vs Facebook", "type": "donut", "groupBy": "platform", "metricCol": "spend", "agg": "sum", "format": "currency", "centerLabel": "SPEND", "span": 4},
            {"title": "ROAS by Ad Format", "subtitle": "Creative efficiency (x)", "type": "bar", "groupBy": "ad_format", "numCol": "revenue", "denCol": "spend", "agg": "ratio", "format": "decimal2", "valueLabel": "ROAS (x)", "span": 6},
            {"title": "CTR by Ad Format", "subtitle": "Engagement rate", "type": "bar", "groupBy": "ad_format", "numCol": "clicks", "denCol": "impressions", "agg": "ratio", "format": "percent", "valueLabel": "CTR", "color": "#e1306c", "span": 6},
            {"title": "Conversions by Audience Age", "subtitle": "Demographic conversion volume", "type": "bar", "groupBy": "age_audience", "metricCol": "conversions", "agg": "sum", "sort": "label", "format": "number", "valueLabel": "Conversions", "color": "#10b981", "span": 6},
            {"title": "Revenue by Country", "subtitle": "Geographic performance", "type": "hbar", "groupBy": "country", "metricCol": "revenue", "agg": "sum", "format": "currency", "valueLabel": "Revenue", "color": "#8b5cf6", "span": 6},
        ],
        "tableCols": ["ad_id", "date", "platform", "ad_format", "objective", "age_audience", "country", "spend", "impressions", "clicks", "conversions", "revenue"],
        "defaultSort": {"col": "revenue", "dir": "desc"},
        "excel_group_col": "ad_format",
        "excel_metric_col": "revenue",
        "excel_trend_col": "month",
        "insights_fn": meta_insights,
        "sql": """-- 12. Meta (Facebook & Instagram) Ad Performance Queries (SQLite compatible)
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
ORDER BY conversions DESC;""",
        "dax_tableau": """# Power BI DAX & Tableau Guide — Meta Ad Performance

## Power BI DAX Measures
```dax
Total Spend = SUM(meta_ads[spend])
Total Revenue = SUM(meta_ads[revenue])
Total Clicks = SUM(meta_ads[clicks])
Total Impressions = SUM(meta_ads[impressions])
CTR = DIVIDE([Total Clicks], [Total Impressions], 0)
CPC = DIVIDE([Total Spend], [Total Clicks], 0)
CPM = DIVIDE([Total Spend], [Total Impressions], 0) * 1000
ROAS = DIVIDE([Total Revenue], [Total Spend], 0)
CPA = DIVIDE([Total Spend], SUM(meta_ads[conversions]), 0)
```
""",
    }, gen_meta_ads()))

    return projects
