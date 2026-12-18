import numpy as np
import pandas as pd

MONTH_ORDER = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
DAY_ORDER = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def build_part1():
    projects = []

    # ============================================================
    # 01. PIZZA SALES ANALYSIS
    # ============================================================
    def gen_pizza():
        rng = np.random.default_rng(101)
        n = 2800
        menu = [
            ("Thai Chicken Pizza", "Chicken", 12.75, 16.75, 20.75),
            ("Barbecue Chicken Pizza", "Chicken", 12.75, 16.75, 20.75),
            ("California Chicken Pizza", "Chicken", 12.75, 16.75, 20.75),
            ("Classic Deluxe Pizza", "Classic", 12.00, 16.00, 20.50),
            ("Pepperoni Pizza", "Classic", 9.75, 12.50, 15.25),
            ("Hawaiian Pizza", "Classic", 10.50, 13.25, 16.50),
            ("Spicy Italian Pizza", "Supreme", 12.50, 16.50, 20.75),
            ("Meat Lovers Supreme", "Supreme", 12.50, 16.50, 20.75),
            ("Sicilian Pizza", "Supreme", 12.25, 16.25, 20.25),
            ("Four Cheese Pizza", "Veggie", 11.75, 14.75, 17.95),
            ("Spinach & Feta Pizza", "Veggie", 12.00, 16.00, 20.25),
            ("Garden Veggie Pizza", "Veggie", 11.25, 14.50, 17.75),
        ]
        sizes = ["S", "M", "L", "XL"]
        size_p = [0.22, 0.33, 0.40, 0.05]
        size_mult = {"S": 0, "M": 1, "L": 2, "XL": 2}
        dates = pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, n), unit="D")
        hours = rng.choice(list(range(11, 23)), n, p=[0.04, 0.14, 0.15, 0.08, 0.05, 0.06, 0.11, 0.14, 0.12, 0.06, 0.03, 0.02])
        m_idx = rng.integers(0, len(menu), n)
        s_arr = rng.choice(sizes, n, p=size_p)
        qty = rng.choice([1, 2, 3, 4], n, p=[0.66, 0.24, 0.07, 0.03])
        order_ids = np.sort(rng.integers(10001, 11450, n))

        rows = []
        for i in range(n):
            name, cat, ps, pm, pl = menu[m_idx[i]]
            sz = s_arr[i]
            base = [ps, pm, pl][size_mult[sz]]
            price = round(base * (1.12 if sz == "XL" else 1.0), 2)
            total = round(price * qty[i], 2)
            d = dates[i]
            rows.append({
                "pizza_id": i + 1,
                "order_id": int(order_ids[i]),
                "order_date": d.strftime("%Y-%m-%d"),
                "month": d.strftime("%b"),
                "day_name": d.strftime("%a"),
                "order_hour": int(hours[i]),
                "pizza_name": name,
                "pizza_category": cat,
                "pizza_size": sz,
                "quantity": int(qty[i]),
                "unit_price": price,
                "total_price": total,
            })
        return pd.DataFrame(rows)

    def pizza_insights(df):
        top_cat = df.groupby("pizza_category")["total_price"].sum().idxmax()
        top_cat_pct = df.groupby("pizza_category")["total_price"].sum().max() / df["total_price"].sum() * 100
        top_sz = df.groupby("pizza_size")["total_price"].sum().idxmax()
        top_piz = df.groupby("pizza_name")["total_price"].sum().idxmax()
        peak_hr = int(df.groupby("order_hour")["order_id"].nunique().idxmax())
        peak_day = df.groupby("day_name")["order_id"].nunique().idxmax()
        aov = df["total_price"].sum() / df["order_id"].nunique()
        return [
            f"Average Order Value (AOV) is ${aov:.2f} across {df['order_id'].nunique():,} unique orders.",
            f"{top_cat} leads revenue at {top_cat_pct:.1f}% of total sales.",
            f"Size '{top_sz}' generates the largest share of pizza revenue.",
            f"Best-selling menu item by revenue is {top_piz}.",
            f"Peak ordering hour is {peak_hr}:00; busiest weekday is {peak_day}.",
        ]

    projects.append(({
        "num": 1,
        "slug": "01-pizza-sales",
        "table_name": "pizza_sales",
        "title": "Pizza Sales Analysis",
        "domain": "Retail & F&B",
        "badge": "01",
        "accent": "#f97316",
        "palette": ["#f97316", "#fbbf24", "#38bdf8", "#34d399", "#fb7185", "#a78bfa"],
        "tools": ["SQL", "Excel", "Power BI", "Tableau", "Python"],
        "description": "End-to-end restaurant sales analysis covering KPI tracking, peak-hour demand, category and size revenue mix, and best/worst-selling pizzas.",
        "filters": [
            {"col": "pizza_category", "label": "Category"},
            {"col": "pizza_size", "label": "Size", "order": ["S", "M", "L", "XL"]},
            {"col": "month", "label": "Month", "order": MONTH_ORDER},
            {"col": "day_name", "label": "Day", "order": DAY_ORDER},
        ],
        "kpis": [
            {"label": "Total Revenue", "col": "total_price", "agg": "sum", "format": "currency", "sub": "Gross pizza sales"},
            {"label": "Average Order Value", "numCol": "total_price", "denCol": "order_id", "agg": "sumOverNunique", "format": "currency2", "sub": "Revenue per distinct order"},
            {"label": "Total Pizzas Sold", "col": "quantity", "agg": "sum", "format": "number", "sub": "Sum of unit quantities"},
            {"label": "Total Orders", "col": "order_id", "agg": "nunique", "format": "number", "sub": "Distinct order IDs"},
        ],
        "charts": [
            {"title": "Monthly Revenue Trend", "subtitle": "Seasonality across the year", "type": "line", "groupBy": "month", "metricCol": "total_price", "agg": "sum", "sort": "label", "order": MONTH_ORDER, "format": "currency", "valueLabel": "Revenue", "span": 8},
            {"title": "Sales by Category", "subtitle": "Share of revenue", "type": "donut", "groupBy": "pizza_category", "metricCol": "total_price", "agg": "sum", "format": "currency", "centerLabel": "REVENUE", "span": 4},
            {"title": "Orders by Weekday", "subtitle": "Distinct orders per day", "type": "bar", "groupBy": "day_name", "metricCol": "order_id", "agg": "nunique", "sort": "label", "order": DAY_ORDER, "format": "number", "valueLabel": "Orders", "span": 6},
            {"title": "Sales by Pizza Size", "subtitle": "Revenue contribution", "type": "donut", "groupBy": "pizza_size", "metricCol": "total_price", "agg": "sum", "format": "currency", "centerLabel": "SIZES", "span": 6},
            {"title": "Orders by Hour of Day", "subtitle": "Lunch & dinner peaks", "type": "bar", "groupBy": "order_hour", "metricCol": "order_id", "agg": "nunique", "sort": "label", "format": "number", "valueLabel": "Orders", "color": "#fbbf24", "span": 6},
            {"title": "Top 8 Pizzas by Revenue", "subtitle": "Best-performing items", "type": "hbar", "groupBy": "pizza_name", "metricCol": "total_price", "agg": "sum", "limit": 8, "format": "currency", "valueLabel": "Revenue", "span": 6},
        ],
        "tableCols": ["order_id", "order_date", "day_name", "order_hour", "pizza_name", "pizza_category", "pizza_size", "quantity", "total_price"],
        "defaultSort": {"col": "total_price", "dir": "desc"},
        "excel_group_col": "pizza_category",
        "excel_metric_col": "total_price",
        "excel_trend_col": "month",
        "insights_fn": pizza_insights,
        "sql": """-- 01. Pizza Sales Analysis Queries (SQLite compatible)
-- 1. Core KPI Summary
SELECT
    ROUND(SUM(total_price), 2) AS total_revenue,
    SUM(quantity) AS total_pizzas_sold,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(total_price) * 1.0 / COUNT(DISTINCT order_id), 2) AS avg_order_value,
    ROUND(SUM(quantity) * 1.0 / COUNT(DISTINCT order_id), 2) AS avg_pizzas_per_order
FROM pizza_sales;

-- 2. Daily Order Trend
SELECT day_name, COUNT(DISTINCT order_id) AS total_orders, ROUND(SUM(total_price), 2) AS revenue
FROM pizza_sales
GROUP BY day_name
ORDER BY total_orders DESC;

-- 3. Monthly Revenue Trend
SELECT month, COUNT(DISTINCT order_id) AS orders, ROUND(SUM(total_price), 2) AS revenue
FROM pizza_sales
GROUP BY month
ORDER BY revenue DESC;

-- 4. % of Sales by Pizza Category
SELECT
    pizza_category,
    ROUND(SUM(total_price), 2) AS revenue,
    ROUND(SUM(total_price) * 100.0 / (SELECT SUM(total_price) FROM pizza_sales), 2) AS pct_of_sales
FROM pizza_sales
GROUP BY pizza_category
ORDER BY revenue DESC;

-- 5. % of Sales by Pizza Size
SELECT
    pizza_size,
    ROUND(SUM(total_price), 2) AS revenue,
    ROUND(SUM(total_price) * 100.0 / (SELECT SUM(total_price) FROM pizza_sales), 2) AS pct_of_sales
FROM pizza_sales
GROUP BY pizza_size
ORDER BY revenue DESC;

-- 6. Peak Ordering Hours
SELECT order_hour, COUNT(DISTINCT order_id) AS orders, SUM(quantity) AS pizzas
FROM pizza_sales
GROUP BY order_hour
ORDER BY orders DESC;

-- 7. Top 5 Best-Selling Pizzas by Revenue (with Window Rank)
WITH ranked AS (
    SELECT
        pizza_name,
        ROUND(SUM(total_price), 2) AS revenue,
        SUM(quantity) AS qty_sold,
        RANK() OVER (ORDER BY SUM(total_price) DESC) AS rev_rank
    FROM pizza_sales
    GROUP BY pizza_name
)
SELECT * FROM ranked WHERE rev_rank <= 5;

-- 8. Bottom 5 Pizzas by Revenue
SELECT pizza_name, ROUND(SUM(total_price), 2) AS revenue, SUM(quantity) AS qty_sold
FROM pizza_sales
GROUP BY pizza_name
ORDER BY revenue ASC
LIMIT 5;""",
        "dax_tableau": """# Power BI DAX & Tableau Guide — Pizza Sales Analysis

## Power BI DAX Measures
```dax
Total Revenue = SUM(pizza_sales[total_price])
Total Pizzas Sold = SUM(pizza_sales[quantity])
Total Orders = DISTINCTCOUNT(pizza_sales[order_id])
Avg Order Value = DIVIDE([Total Revenue], [Total Orders], 0)
Avg Pizzas Per Order = DIVIDE([Total Pizzas Sold], [Total Orders], 0)
% Sales Category = DIVIDE([Total Revenue], CALCULATE([Total Revenue], ALL(pizza_sales[pizza_category])), 0)
```

## Tableau Calculated Fields
```tableau
// Avg Order Value
SUM([total_price]) / COUNTD([order_id])

// Avg Pizzas Per Order
SUM([quantity]) / COUNTD([order_id])

// % of Total Revenue
SUM([total_price]) / TOTAL(SUM([total_price]))
```

## Recommended Dashboard Layout
- **Row 1 (KPIs):** Total Revenue | Avg Order Value | Total Pizzas Sold | Total Orders
- **Row 2:** Daily Orders Bar Chart | Hourly Trend Area/Column Chart | Sales by Category Donut
- **Row 3:** Sales by Pizza Size Donut | Top 5 / Bottom 5 Pizzas Horizontal Bar Charts
""",
    }, gen_pizza()))

    # ============================================================
    # 02. BANK LOAN ANALYSIS (FINANCE DOMAIN)
    # ============================================================
    def gen_bank_loan():
        rng = np.random.default_rng(102)
        n = 3000
        states = ["CA", "NY", "TX", "FL", "IL", "NJ", "PA", "OH", "GA", "VA", "WA", "AZ"]
        state_p = [0.16, 0.11, 0.11, 0.09, 0.07, 0.07, 0.07, 0.06, 0.07, 0.06, 0.07, 0.06]
        purposes = ["Debt Consolidation", "Credit Card", "Home Improvement", "Major Purchase", "Small Business", "Car", "Medical", "Wedding"]
        purp_p = [0.42, 0.14, 0.10, 0.08, 0.08, 0.07, 0.06, 0.05]
        homes = ["MORTGAGE", "RENT", "OWN"]
        home_p = [0.46, 0.44, 0.10]
        terms = ["36 months", "60 months"]
        term_p = [0.73, 0.27]
        grades = ["A", "B", "C", "D", "E", "F", "G"]
        grade_p = [0.22, 0.29, 0.21, 0.14, 0.08, 0.04, 0.02]
        grade_rate = {"A": 7.6, "B": 10.9, "C": 13.5, "D": 15.8, "E": 17.9, "F": 19.8, "G": 21.6}
        grade_bad = {"A": 0.05, "B": 0.09, "C": 0.14, "D": 0.19, "E": 0.24, "F": 0.29, "G": 0.34}
        emp_lens = ["< 1 year", "1-3 years", "4-6 years", "7-9 years", "10+ years"]
        dates = pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, n), unit="D")

        rows = []
        for i in range(n):
            g = rng.choice(grades, p=grade_p)
            term = rng.choice(terms, p=term_p)
            loan_amt = int(np.clip(rng.normal(12800, 6200), 1500, 35000) // 100 * 100)
            int_rate = round(float(np.clip(rng.normal(grade_rate[g], 1.1), 5.4, 24.5)), 2)
            dti = round(float(np.clip(rng.normal(13.4, 6.2), 1.2, 29.8)), 2)
            is_bad = rng.random() < grade_bad[g]
            if is_bad:
                status = "Charged Off"
                quality = "Bad Loan"
                total_payment = round(loan_amt * rng.uniform(0.28, 0.72), 2)
            else:
                status = rng.choice(["Fully Paid", "Current"], p=[0.88, 0.12])
                quality = "Good Loan"
                mult = 1 + (int_rate / 100) * (1.8 if term == "36 months" else 2.7) * rng.uniform(0.55, 0.92)
                total_payment = round(loan_amt * mult, 2)
            d = dates[i]
            rows.append({
                "loan_id": 500001 + i,
                "issue_date": d.strftime("%Y-%m-%d"),
                "month": d.strftime("%b"),
                "state": rng.choice(states, p=state_p),
                "purpose": rng.choice(purposes, p=purp_p),
                "home_ownership": rng.choice(homes, p=home_p),
                "term": term,
                "grade": g,
                "emp_length": rng.choice(emp_lens),
                "loan_status": status,
                "loan_quality": quality,
                "is_good_loan": 1 if quality == "Good Loan" else 0,
                "loan_amount": loan_amt,
                "total_payment": total_payment,
                "int_rate": int_rate,
                "dti": dti,
                "annual_income": int(np.clip(rng.normal(69000, 28000), 22000, 240000)),
            })
        return pd.DataFrame(rows)

    def bank_insights(df):
        good_pct = df["is_good_loan"].mean() * 100
        bad_pct = 100 - good_pct
        top_purp = df.groupby("purpose")["loan_amount"].sum().idxmax()
        top_st = df.groupby("state")["loan_amount"].sum().idxmax()
        bad_g = df.groupby("grade")["is_good_loan"].apply(lambda s: (1 - s.mean()) * 100).idxmax()
        bad_g_v = df.groupby("grade")["is_good_loan"].apply(lambda s: (1 - s.mean()) * 100).max()
        return [
            f"Good loans account for {good_pct:.1f}% of applications; bad (charged-off) loans represent {bad_pct:.1f}%.",
            f"Total funded amount is ${df['loan_amount'].sum()/1e6:.2f}M vs. ${df['total_payment'].sum()/1e6:.2f}M received back.",
            f"'{top_purp}' is the top borrowing purpose, and {top_st} leads funded volume by state.",
            f"Credit Grade {bad_g} carries the highest charge-off rate at {bad_g_v:.1f}%.",
            f"Portfolio average interest rate is {df['int_rate'].mean():.2f}% with average DTI of {df['dti'].mean():.2f}%.",
        ]

    projects.append(({
        "num": 2,
        "slug": "02-bank-loan",
        "table_name": "bank_loan",
        "title": "Bank Loan Analysis",
        "domain": "Finance & Banking",
        "badge": "02",
        "accent": "#10b981",
        "palette": ["#10b981", "#38bdf8", "#f59e0b", "#f43f5e", "#818cf8", "#14b8a6"],
        "tools": ["SQL", "Excel", "Power BI", "Tableau", "Python"],
        "description": "Financial lending portfolio dashboard monitoring loan applications, funded vs. received capital, Good vs. Bad loan health, DTI, and interest rates.",
        "filters": [
            {"col": "loan_quality", "label": "Loan Quality"},
            {"col": "term", "label": "Term"},
            {"col": "grade", "label": "Grade"},
            {"col": "home_ownership", "label": "Home Ownership"},
        ],
        "kpis": [
            {"label": "Total Applications", "col": "loan_id", "agg": "count", "format": "number", "sub": "Loan records"},
            {"label": "Total Funded Amount", "col": "loan_amount", "agg": "sum", "format": "currency", "sub": "Capital disbursed"},
            {"label": "Total Amount Received", "col": "total_payment", "agg": "sum", "format": "currency", "sub": "Repayments collected"},
            {"label": "Good Loan Rate", "col": "is_good_loan", "agg": "pctTrue", "format": "percent", "sub": "Fully Paid + Current"},
            {"label": "Avg Interest Rate", "col": "int_rate", "agg": "avg", "format": "percentRaw", "sub": "Across filtered loans"},
            {"label": "Avg DTI", "col": "dti", "agg": "avg", "format": "percentRaw", "sub": "Debt-to-income ratio"},
        ],
        "charts": [
            {"title": "Monthly Funded Amount", "subtitle": "Lending volume trend", "type": "line", "groupBy": "month", "metricCol": "loan_amount", "agg": "sum", "sort": "label", "order": MONTH_ORDER, "format": "currency", "valueLabel": "Funded", "span": 8},
            {"title": "Good vs. Bad Loans", "subtitle": "Share of portfolio", "type": "donut", "groupBy": "loan_quality", "metricCol": "loan_amount", "agg": "sum", "format": "currency", "centerLabel": "FUNDED", "span": 4},
            {"title": "Funded Amount by Purpose", "subtitle": "Top borrowing reasons", "type": "hbar", "groupBy": "purpose", "metricCol": "loan_amount", "agg": "sum", "format": "currency", "valueLabel": "Funded", "span": 6},
            {"title": "Funded Amount by State", "subtitle": "Geographic distribution", "type": "bar", "groupBy": "state", "metricCol": "loan_amount", "agg": "sum", "format": "currency", "valueLabel": "Funded", "span": 6},
            {"title": "Loan Term Mix", "subtitle": "36 vs 60 months", "type": "donut", "groupBy": "term", "metricCol": "loan_amount", "agg": "sum", "format": "currency", "centerLabel": "TERM", "span": 4},
            {"title": "Avg Interest Rate by Grade", "subtitle": "Risk-based pricing", "type": "bar", "groupBy": "grade", "metricCol": "int_rate", "agg": "avg", "sort": "label", "format": "percentRaw", "valueLabel": "Avg Rate", "color": "#f59e0b", "span": 8},
        ],
        "tableCols": ["loan_id", "issue_date", "state", "purpose", "term", "grade", "loan_status", "loan_amount", "total_payment", "int_rate", "dti"],
        "defaultSort": {"col": "loan_amount", "dir": "desc"},
        "excel_group_col": "purpose",
        "excel_metric_col": "loan_amount",
        "excel_trend_col": "month",
        "insights_fn": bank_insights,
        "sql": """-- 02. Bank Loan Analysis Queries (SQLite compatible)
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
GROUP BY state;""",
        "dax_tableau": """# Power BI DAX & Tableau Guide — Bank Loan Analysis

## Power BI DAX Measures
```dax
Total Loan Applications = COUNT(bank_loan[loan_id])
Total Funded Amount = SUM(bank_loan[loan_amount])
Total Amount Received = SUM(bank_loan[total_payment])
Avg Interest Rate = AVERAGE(bank_loan[int_rate])
Avg DTI = AVERAGE(bank_loan[dti])

Good Loan % =
DIVIDE(
    CALCULATE([Total Loan Applications], bank_loan[loan_quality] = "Good Loan"),
    [Total Loan Applications],
    0
)
Bad Loan % = 1 - [Good Loan %]
Good Loan Funded = CALCULATE([Total Funded Amount], bank_loan[loan_quality] = "Good Loan")
Bad Loan Funded = CALCULATE([Total Funded Amount], bank_loan[loan_quality] = "Bad Loan")
```

## Tableau Calculated Fields
```tableau
// Good Loan %
SUM(IF [loan_quality] = "Good Loan" THEN 1 ELSE 0 END) / COUNT([loan_id])

// Recovery Ratio
SUM([total_payment]) / SUM([loan_amount])
```
""",
    }, gen_bank_loan()))

    # ============================================================
    # 03. CAR SALES ANALYSIS
    # ============================================================
    def gen_car_sales():
        rng = np.random.default_rng(103)
        n = 2600
        companies = {
            "Toyota": (["Camry", "RAV4", "Corolla", "Highlander"], 31000),
            "Ford": (["F-150", "Explorer", "Mustang", "Escape"], 35000),
            "Honda": (["Civic", "CR-V", "Accord", "Pilot"], 29500),
            "BMW": (["3 Series", "X5", "X3", "5 Series"], 49000),
            "Mercedes-Benz": (["C-Class", "GLE", "E-Class", "GLC"], 52000),
            "Chevrolet": (["Silverado", "Equinox", "Malibu", "Tahoe"], 34000),
            "Hyundai": (["Elantra", "Tucson", "Santa Fe", "Sonata"], 26500),
            "Volkswagen": (["Jetta", "Tiguan", "Atlas", "Passat"], 28500),
        }
        regions = ["Northeast", "Southeast", "Midwest", "West", "Southwest"]
        bodies = ["SUV", "Sedan", "Hatchback", "Truck", "Hardtop"]
        body_p = [0.34, 0.28, 0.14, 0.16, 0.08]
        colors = ["Black", "White", "Silver", "Blue", "Red", "Gray"]
        trans = ["Auto", "Manual"]
        comp_names = list(companies.keys())
        dates = pd.to_datetime("2024-01-01") + pd.to_timedelta(rng.integers(0, 730, n), unit="D")

        rows = []
        for i in range(n):
            comp = rng.choice(comp_names, p=[0.17, 0.16, 0.14, 0.10, 0.08, 0.14, 0.12, 0.09])
            models, base_p = companies[comp]
            model = rng.choice(models)
            body = "Truck" if model in ("F-150", "Silverado") else rng.choice(bodies, p=body_p)
            price = int(np.clip(rng.normal(base_p * (1.12 if body in ("SUV", "Truck") else 1.0), base_p * 0.18), 14500, 92000) // 100 * 100)
            d = dates[i]
            rows.append({
                "car_id": f"CAR-{10001+i}",
                "sale_date": d.strftime("%Y-%m-%d"),
                "year": int(d.year),
                "month": d.strftime("%b"),
                "dealer_region": rng.choice(regions),
                "company": comp,
                "model": model,
                "body_style": body,
                "transmission": rng.choice(trans, p=[0.74, 0.26]),
                "color": rng.choice(colors, p=[0.24, 0.25, 0.18, 0.12, 0.10, 0.11]),
                "customer_income": int(np.clip(rng.normal(76000, 32000), 25000, 260000)),
                "price": price,
            })
        return pd.DataFrame(rows)

    def car_insights(df):
        top_co = df.groupby("company")["price"].sum().idxmax()
        top_body = df.groupby("body_style")["price"].sum().idxmax()
        top_reg = df.groupby("dealer_region")["price"].sum().idxmax()
        auto_pct = (df["transmission"] == "Auto").mean() * 100
        return [
            f"Total automotive sales reached ${df['price'].sum()/1e6:.2f}M across {len(df):,} vehicles sold.",
            f"Average selling price is ${df['price'].mean():,.0f} per unit.",
            f"{top_co} leads brand revenue; {top_body} is the highest-grossing body style.",
            f"{top_reg} is the strongest dealer region by total sales value.",
            f"Automatic transmission represents {auto_pct:.1f}% of all vehicle deliveries.",
        ]

    projects.append(({
        "num": 3,
        "slug": "03-car-sales",
        "table_name": "car_sales",
        "title": "Car Sales Analysis",
        "domain": "Automotive & Retail",
        "badge": "03",
        "accent": "#38bdf8",
        "palette": ["#38bdf8", "#818cf8", "#34d399", "#fbbf24", "#fb7185", "#2dd4bf"],
        "tools": ["Power BI", "DAX", "SQL", "Excel", "Python"],
        "description": "Dealership sales performance dashboard tracking total revenue, average car price, units sold, body-style mix, dealer regions, and YoY monthly trends.",
        "filters": [
            {"col": "year", "label": "Year"},
            {"col": "dealer_region", "label": "Region"},
            {"col": "body_style", "label": "Body Style"},
            {"col": "transmission", "label": "Transmission"},
        ],
        "kpis": [
            {"label": "Total Sales", "col": "price", "agg": "sum", "format": "currency", "sub": "Gross vehicle revenue"},
            {"label": "Cars Sold", "col": "car_id", "agg": "count", "format": "number", "sub": "Total units delivered"},
            {"label": "Average Price", "col": "price", "agg": "avg", "format": "currency", "sub": "Per vehicle sold"},
            {"label": "Avg Buyer Income", "col": "customer_income", "agg": "avg", "format": "currency", "sub": "Customer profile"},
        ],
        "charts": [
            {"title": "Monthly Sales Trend", "subtitle": "Revenue by month", "type": "line", "groupBy": "month", "metricCol": "price", "agg": "sum", "sort": "label", "order": MONTH_ORDER, "format": "currency", "valueLabel": "Sales", "span": 8},
            {"title": "Sales by Body Style", "subtitle": "Revenue share", "type": "donut", "groupBy": "body_style", "metricCol": "price", "agg": "sum", "format": "currency", "centerLabel": "BODY", "span": 4},
            {"title": "Sales by Brand", "subtitle": "Total dealership revenue", "type": "hbar", "groupBy": "company", "metricCol": "price", "agg": "sum", "format": "currency", "valueLabel": "Sales", "span": 6},
            {"title": "Sales by Dealer Region", "subtitle": "Regional performance", "type": "bar", "groupBy": "dealer_region", "metricCol": "price", "agg": "sum", "format": "currency", "valueLabel": "Sales", "span": 6},
            {"title": "Sales by Transmission", "subtitle": "Auto vs Manual", "type": "donut", "groupBy": "transmission", "metricCol": "price", "agg": "sum", "format": "currency", "centerLabel": "TRANS", "span": 5},
            {"title": "Units Sold by Color", "subtitle": "Buyer preference", "type": "bar", "groupBy": "color", "metricCol": "car_id", "agg": "count", "format": "number", "valueLabel": "Units", "color": "#818cf8", "span": 7},
        ],
        "tableCols": ["car_id", "sale_date", "dealer_region", "company", "model", "body_style", "transmission", "color", "price"],
        "defaultSort": {"col": "price", "dir": "desc"},
        "excel_group_col": "company",
        "excel_metric_col": "price",
        "excel_trend_col": "month",
        "insights_fn": car_insights,
        "sql": """-- 03. Car Sales Analysis Queries (SQLite compatible)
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
LIMIT 5;""",
        "dax_tableau": """# Power BI DAX & Tableau Guide — Car Sales Analysis

## Power BI DAX Measures
```dax
Total Sales = SUM(car_sales[price])
Total Cars Sold = COUNT(car_sales[car_id])
Average Price = AVERAGE(car_sales[price])
PY Sales = CALCULATE([Total Sales], SAMEPERIODLASTYEAR('Calendar'[Date]))
YoY Sales % = DIVIDE([Total Sales] - [PY Sales], [PY Sales], 0)
```

## Tableau Calculated Fields
```tableau
// YoY Growth (with Year parameter)
(SUM(IF [year] = 2025 THEN [price] END) - SUM(IF [year] = 2024 THEN [price] END))
/ SUM(IF [year] = 2024 THEN [price] END)
```
""",
    }, gen_car_sales()))

    # ============================================================
    # 04. COFFEE SHOP SALES ANALYSIS
    # ============================================================
    def gen_coffee():
        rng = np.random.default_rng(104)
        n = 3000
        stores = ["Lower Manhattan", "Hell's Kitchen", "Astoria"]
        store_p = [0.38, 0.34, 0.28]
        catalog = [
            ("Coffee", "Brewed Chai Tea", 3.50),
            ("Coffee", "Gourmet Brewed Coffee", 3.25),
            ("Coffee", "Barista Espresso", 4.50),
            ("Coffee", "Drip Coffee", 2.75),
            ("Tea", "Herbal Tea", 3.00),
            ("Tea", "Green Tea Latte", 4.75),
            ("Bakery", "Croissant", 3.75),
            ("Bakery", "Scone", 3.50),
            ("Bakery", "Muffin", 3.25),
            ("Drinking Chocolate", "Hot Chocolate", 4.25),
            ("Coffee Beans", "Organic Roast Beans", 16.50),
            ("Flavours", "Vanilla Syrup Shot", 1.50),
        ]
        dates = pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0, 181, n), unit="D")
        hours = rng.choice(list(range(6, 21)), n, p=[0.04, 0.11, 0.15, 0.14, 0.11, 0.08, 0.06, 0.06, 0.06, 0.05, 0.05, 0.04, 0.02, 0.02, 0.01])

        rows = []
        for i in range(n):
            cat, prod, up = catalog[rng.integers(0, len(catalog))]
            qty = int(rng.choice([1, 2, 3], p=[0.68, 0.26, 0.06]))
            d = dates[i]
            rows.append({
                "transaction_id": 80001 + i,
                "transaction_date": d.strftime("%Y-%m-%d"),
                "month": d.strftime("%b"),
                "day_name": d.strftime("%a"),
                "hour": int(hours[i]),
                "store_location": rng.choice(stores, p=store_p),
                "product_category": cat,
                "product_type": prod,
                "unit_price": up,
                "transaction_qty": qty,
                "total_bill": round(up * qty, 2),
            })
        return pd.DataFrame(rows)

    def coffee_insights(df):
        top_store = df.groupby("store_location")["total_bill"].sum().idxmax()
        peak_hr = int(df.groupby("hour")["transaction_id"].count().idxmax())
        top_cat = df.groupby("product_category")["total_bill"].sum().idxmax()
        peak_day = df.groupby("day_name")["total_bill"].sum().idxmax()
        return [
            f"Generated ${df['total_bill'].sum():,.2f} across {len(df):,} transactions ({df['transaction_qty'].sum():,} items sold).",
            f"{top_store} is the top-performing store location.",
            f"Morning rush peaks at {peak_hr}:00; busiest weekday by revenue is {peak_day}.",
            f"{top_cat} drives the largest revenue share among product categories.",
        ]

    projects.append(({
        "num": 4,
        "slug": "04-coffee-shop-sales",
        "table_name": "coffee_sales",
        "title": "Coffee Shop Sales Analysis",
        "domain": "Retail & F&B",
        "badge": "04",
        "accent": "#d97706",
        "palette": ["#d97706", "#f59e0b", "#38bdf8", "#34d399", "#fb7185", "#a78bfa"],
        "tools": ["MySQL", "Power BI", "Excel", "Python"],
        "description": "Multi-store cafe analytics covering peak rush hours, weekday patterns, store location revenue, and product category performance (H1 2025).",
        "filters": [
            {"col": "store_location", "label": "Store"},
            {"col": "product_category", "label": "Category"},
            {"col": "month", "label": "Month", "order": MONTH_ORDER[:6]},
            {"col": "day_name", "label": "Day", "order": DAY_ORDER},
        ],
        "kpis": [
            {"label": "Total Sales", "col": "total_bill", "agg": "sum", "format": "currency", "sub": "Gross cafe revenue"},
            {"label": "Total Orders", "col": "transaction_id", "agg": "count", "format": "number", "sub": "Receipts processed"},
            {"label": "Total Quantity", "col": "transaction_qty", "agg": "sum", "format": "number", "sub": "Units sold"},
            {"label": "Avg Ticket Size", "col": "total_bill", "agg": "avg", "format": "currency2", "sub": "Spend per receipt"},
        ],
        "charts": [
            {"title": "Sales by Store Location", "subtitle": "NYC cafe comparison", "type": "bar", "groupBy": "store_location", "metricCol": "total_bill", "agg": "sum", "format": "currency", "valueLabel": "Sales", "span": 6},
            {"title": "Category Revenue Mix", "subtitle": "Share of total bill", "type": "donut", "groupBy": "product_category", "metricCol": "total_bill", "agg": "sum", "format": "currency", "centerLabel": "SALES", "span": 6},
            {"title": "Hourly Traffic & Rush", "subtitle": "Transactions by hour", "type": "line", "groupBy": "hour", "metricCol": "transaction_id", "agg": "count", "sort": "label", "format": "number", "valueLabel": "Orders", "span": 8},
            {"title": "Sales by Weekday", "subtitle": "Mon–Sun revenue", "type": "bar", "groupBy": "day_name", "metricCol": "total_bill", "agg": "sum", "sort": "label", "order": DAY_ORDER, "format": "currency", "valueLabel": "Sales", "color": "#f59e0b", "span": 4},
            {"title": "Monthly Revenue Trend", "subtitle": "Jan–Jun performance", "type": "bar", "groupBy": "month", "metricCol": "total_bill", "agg": "sum", "sort": "label", "order": MONTH_ORDER[:6], "format": "currency", "valueLabel": "Sales", "span": 6},
            {"title": "Top Products by Revenue", "subtitle": "Best-selling SKUs", "type": "hbar", "groupBy": "product_type", "metricCol": "total_bill", "agg": "sum", "limit": 8, "format": "currency", "valueLabel": "Sales", "span": 6},
        ],
        "tableCols": ["transaction_id", "transaction_date", "hour", "store_location", "product_category", "product_type", "transaction_qty", "total_bill"],
        "defaultSort": {"col": "total_bill", "dir": "desc"},
        "excel_group_col": "product_category",
        "excel_metric_col": "total_bill",
        "excel_trend_col": "month",
        "insights_fn": coffee_insights,
        "sql": """-- 04. Coffee Shop Sales Queries (SQLite compatible)
-- 1. Core KPI Summary
SELECT COUNT(transaction_id) AS orders, SUM(transaction_qty) AS total_qty,
       ROUND(SUM(total_bill), 2) AS total_sales, ROUND(AVG(total_bill), 2) AS avg_ticket
FROM coffee_sales;

-- 2. Store Location Performance
SELECT store_location, COUNT(*) AS orders, ROUND(SUM(total_bill), 2) AS sales
FROM coffee_sales
GROUP BY store_location
ORDER BY sales DESC;

-- 3. Peak Hours
SELECT hour, COUNT(*) AS orders, ROUND(SUM(total_bill), 2) AS sales
FROM coffee_sales
GROUP BY hour
ORDER BY orders DESC;

-- 4. Weekday vs Weekend Sales
SELECT CASE WHEN day_name IN ('Sat','Sun') THEN 'Weekend' ELSE 'Weekday' END AS day_type,
       COUNT(*) AS orders, ROUND(SUM(total_bill), 2) AS sales
FROM coffee_sales
GROUP BY day_type;

-- 5. Category Mix
SELECT product_category, SUM(transaction_qty) AS qty, ROUND(SUM(total_bill), 2) AS sales
FROM coffee_sales
GROUP BY product_category
ORDER BY sales DESC;

-- 6. Top 5 Products
SELECT product_type, SUM(transaction_qty) AS qty, ROUND(SUM(total_bill), 2) AS sales
FROM coffee_sales
GROUP BY product_type
ORDER BY sales DESC
LIMIT 5;""",
        "dax_tableau": """# Power BI DAX & Tableau Guide — Coffee Shop Sales

## Power BI DAX Measures
```dax
Total Sales = SUM(coffee_sales[total_bill])
Total Orders = COUNT(coffee_sales[transaction_id])
Total Quantity = SUM(coffee_sales[transaction_qty])
Avg Ticket = DIVIDE([Total Sales], [Total Orders], 0)
MoM Sales % =
VAR PrevMonth = CALCULATE([Total Sales], DATEADD('Calendar'[Date], -1, MONTH))
RETURN DIVIDE([Total Sales] - PrevMonth, PrevMonth, 0)
```

## Tableau Calculated Fields
```tableau
// Day Type
IF DATENAME('weekday', [transaction_date]) IN ('Saturday', 'Sunday')
THEN 'Weekend' ELSE 'Weekday' END
```
""",
    }, gen_coffee()))

    # ============================================================
    # 05. INDIA LOK SABHA RESULT ANALYSIS 2024
    # ============================================================
    def gen_lok_sabha():
        rng = np.random.default_rng(105)
        state_seats = {
            "Uttar Pradesh": 80, "Maharashtra": 48, "West Bengal": 42, "Bihar": 40,
            "Tamil Nadu": 39, "Madhya Pradesh": 29, "Karnataka": 28, "Gujarat": 26,
            "Andhra Pradesh": 25, "Rajasthan": 25, "Odisha": 21, "Kerala": 20,
            "Telangana": 17, "Assam": 14, "Jharkhand": 14, "Punjab": 13,
            "Chhattisgarh": 11, "Haryana": 10, "Delhi": 7, "Jammu & Kashmir": 5,
            "Uttarakhand": 5, "Himachal Pradesh": 4, "Other States/UTs": 20,
        }
        # Exact 543 constituencies simulated with realistic alliance proportions
        party_info = [
            ("BJP", "NDA", 240), ("TDP", "NDA", 16), ("JD(U)", "NDA", 12),
            ("SHS", "NDA", 7), ("LJP(RV)", "NDA", 5), ("Other NDA", "NDA", 13),
            ("INC", "I.N.D.I.A", 99), ("SP", "I.N.D.I.A", 37), ("AITC", "I.N.D.I.A", 29),
            ("DMK", "I.N.D.I.A", 22), ("SS(UBT)", "I.N.D.I.A", 9), ("NCP(SP)", "I.N.D.I.A", 8),
            ("Other INDIA", "I.N.D.I.A", 30), ("Others", "Other", 16),
        ]
        # Build flat pools
        party_pool = []
        for p, a, cnt in party_info:
            party_pool.extend([(p, a)] * cnt)
        rng.shuffle(party_pool)

        state_pool = []
        for st, cnt in state_seats.items():
            state_pool.extend([st] * cnt)
        total_seats = len(state_pool)  # 543

        rows = []
        for i in range(total_seats):
            st = state_pool[i]
            party, alliance = party_pool[i]
            turnout = round(float(np.clip(rng.normal(65.8, 8.2), 42.0, 86.0)), 2)
            electors = int(np.clip(rng.normal(1780000, 260000), 900000, 2900000))
            total_votes = int(electors * turnout / 100)
            winner_share = float(np.clip(rng.normal(46.5, 6.8), 30.0, 68.0))
            winner_votes = int(total_votes * winner_share / 100)
            margin_pct = float(np.clip(rng.exponential(9.0), 0.2, 34.0))
            margin_votes = int(total_votes * margin_pct / 100)
            runner_votes = max(1000, winner_votes - margin_votes)
            rows.append({
                "constituency_no": i + 1,
                "constituency": f"{st[:3].upper()}-Seat-{i+1:03d}",
                "state": st,
                "winning_party": party,
                "alliance": alliance,
                "total_electors": electors,
                "total_votes": total_votes,
                "turnout_pct": turnout,
                "winner_votes": winner_votes,
                "runner_up_votes": runner_votes,
                "margin_votes": margin_votes,
                "nota_votes": int(total_votes * rng.uniform(0.005, 0.018)),
                "win_flag": 1,
            })
        return pd.DataFrame(rows)

    def ls_insights(df):
        nda = int((df["alliance"] == "NDA").sum())
        ind = int((df["alliance"] == "I.N.D.I.A").sum())
        oth = int((df["alliance"] == "Other").sum())
        top_party = df["winning_party"].value_counts().idxmax()
        top_party_seats = int(df["winning_party"].value_counts().max())
        close_seats = int((df["margin_votes"] < 15000).sum())
        return [
            f"All 543 constituencies modeled: NDA {nda} seats, I.N.D.I.A {ind} seats, Others {oth} seats (synthetic vote-level stats).",
            f"Single largest party is {top_party} with {top_party_seats} seats.",
            f"Simulated average voter turnout across constituencies is {df['turnout_pct'].mean():.1f}%.",
            f"{close_seats} constituencies were decided by a narrow margin under 15,000 votes.",
        ]

    projects.append(({
        "num": 5,
        "slug": "05-india-lok-sabha-2024",
        "table_name": "lok_sabha_2024",
        "title": "India Lok Sabha Result Analysis 2024",
        "domain": "Public Sector & Politics",
        "badge": "05",
        "accent": "#6366f1",
        "palette": ["#f97316", "#38bdf8", "#94a3b8", "#34d399", "#fbbf24", "#a78bfa"],
        "tools": ["SQL", "PostgreSQL", "Excel", "Python"],
        "description": "Constituency-level election analytics across 543 seats analyzing alliance totals, party seat share, winning margins, turnout, and state-wise outcomes. (Note: seat totals reflect 2024 results; vote/turnout figures are synthetic demo data.)",
        "filters": [
            {"col": "alliance", "label": "Alliance"},
            {"col": "winning_party", "label": "Party"},
            {"col": "state", "label": "State"},
        ],
        "kpis": [
            {"label": "Total Seats", "col": "constituency_no", "agg": "count", "format": "number", "sub": "Constituencies analyzed"},
            {"label": "Total Votes Polled", "col": "total_votes", "agg": "sum", "format": "compact", "sub": "Simulated valid votes"},
            {"label": "Avg Turnout %", "col": "turnout_pct", "agg": "avg", "format": "percentRaw", "sub": "Voter participation"},
            {"label": "Avg Winning Margin", "col": "margin_votes", "agg": "avg", "format": "compact", "sub": "Votes over runner-up"},
        ],
        "charts": [
            {"title": "Seats by Alliance", "subtitle": "543-seat breakdown", "type": "donut", "groupBy": "alliance", "metricCol": "win_flag", "agg": "sum", "format": "number", "centerLabel": "SEATS", "span": 4},
            {"title": "Top Parties by Seats Won", "subtitle": "Leading parties", "type": "hbar", "groupBy": "winning_party", "metricCol": "win_flag", "agg": "sum", "limit": 10, "format": "number", "valueLabel": "Seats", "span": 8},
            {"title": "Top 12 States by Seats", "subtitle": "Constituency count", "type": "bar", "groupBy": "state", "metricCol": "win_flag", "agg": "sum", "limit": 12, "format": "number", "valueLabel": "Seats", "span": 7},
            {"title": "Avg Turnout by Alliance", "subtitle": "Participation rate", "type": "bar", "groupBy": "alliance", "metricCol": "turnout_pct", "agg": "avg", "format": "percentRaw", "valueLabel": "Turnout %", "color": "#34d399", "span": 5},
            {"title": "Votes Polled by Top Parties", "subtitle": "Simulated winning votes", "type": "hbar", "groupBy": "winning_party", "metricCol": "winner_votes", "agg": "sum", "limit": 8, "format": "compact", "valueLabel": "Votes", "span": 6},
            {"title": "Highest Avg Winning Margin (States)", "subtitle": "Margin in votes", "type": "hbar", "groupBy": "state", "metricCol": "margin_votes", "agg": "avg", "limit": 8, "format": "compact", "valueLabel": "Avg Margin", "color": "#fbbf24", "span": 6},
        ],
        "tableCols": ["constituency_no", "constituency", "state", "winning_party", "alliance", "turnout_pct", "winner_votes", "margin_votes", "nota_votes"],
        "defaultSort": {"col": "margin_votes", "dir": "desc"},
        "excel_group_col": "winning_party",
        "excel_metric_col": "win_flag",
        "excel_trend_col": "alliance",
        "insights_fn": ls_insights,
        "sql": """-- 05. India Lok Sabha 2024 Analysis Queries (SQLite compatible)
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
LIMIT 10;""",
        "dax_tableau": """# Power BI DAX & Tableau Guide — India Lok Sabha 2024

## Power BI DAX Measures
```dax
Total Seats = COUNT(lok_sabha_2024[constituency_no])
NDA Seats = CALCULATE([Total Seats], lok_sabha_2024[alliance] = "NDA")
INDIA Seats = CALCULATE([Total Seats], lok_sabha_2024[alliance] = "I.N.D.I.A")
Seat Share % = DIVIDE([Total Seats], CALCULATE([Total Seats], ALL(lok_sabha_2024)), 0)
Avg Margin = AVERAGE(lok_sabha_2024[margin_votes])
Avg Turnout % = AVERAGE(lok_sabha_2024[turnout_pct])
```

## Tableau Calculated Fields
```tableau
// Majority Threshold Check
IF [Seats] >= 272 THEN "Majority" ELSE "Below Majority" END
```
""",
    }, gen_lok_sabha()))

    # ============================================================
    # 06. SALES OVERVIEW DASHBOARD
    # ============================================================
    def gen_sales_overview():
        rng = np.random.default_rng(106)
        n = 2800
        regions = ["West", "East", "Central", "South"]
        reg_p = [0.32, 0.28, 0.23, 0.17]
        states_by_reg = {
            "West": ["California", "Washington", "Oregon", "Arizona", "Colorado"],
            "East": ["New York", "Pennsylvania", "Ohio", "Massachusetts", "Virginia"],
            "Central": ["Texas", "Illinois", "Michigan", "Minnesota", "Indiana"],
            "South": ["Florida", "Georgia", "North Carolina", "Tennessee", "Alabama"],
        }
        segments = ["Consumer", "Corporate", "Home Office"]
        seg_p = [0.51, 0.30, 0.19]
        ship_modes = ["Standard Class", "Second Class", "First Class", "Same Day"]
        ship_p = [0.59, 0.20, 0.15, 0.06]
        cats = {
            "Technology": (["Phones", "Laptops", "Accessories", "Monitors"], 420, 0.19),
            "Furniture": (["Chairs", "Tables", "Bookcases", "Furnishings"], 340, 0.09),
            "Office Supplies": (["Binders", "Paper", "Storage", "Art"], 110, 0.17),
        }
        dates = pd.to_datetime("2024-01-01") + pd.to_timedelta(rng.integers(0, 730, n), unit="D")

        rows = []
        for i in range(n):
            reg = rng.choice(regions, p=reg_p)
            st = rng.choice(states_by_reg[reg])
            cat = rng.choice(list(cats.keys()), p=[0.30, 0.26, 0.44])
            subcats, avg_p, base_m = cats[cat]
            subcat = rng.choice(subcats)
            qty = int(rng.choice([1, 2, 3, 4, 5, 6], p=[0.20, 0.28, 0.22, 0.14, 0.10, 0.06]))
            disc = float(rng.choice([0.0, 0.0, 0.1, 0.15, 0.2, 0.3, 0.4], p=[0.42, 0.10, 0.14, 0.10, 0.12, 0.07, 0.05]))
            sales = round(float(np.clip(rng.normal(avg_p, avg_p * 0.45), 18, 2800)) * qty * (1 - disc * 0.5), 2)
            margin = base_m - (disc * 0.65) + rng.normal(0, 0.06)
            profit = round(sales * margin, 2)
            d = dates[i]
            rows.append({
                "order_id": f"SO-{20001+i}",
                "order_date": d.strftime("%Y-%m-%d"),
                "year": int(d.year),
                "month": d.strftime("%b"),
                "region": reg,
                "state": st,
                "segment": rng.choice(segments, p=seg_p),
                "ship_mode": rng.choice(ship_modes, p=ship_p),
                "category": cat,
                "sub_category": subcat,
                "quantity": qty,
                "discount": round(disc, 2),
                "sales": sales,
                "profit": profit,
            })
        return pd.DataFrame(rows)

    def sales_insights(df):
        top_reg = df.groupby("region")["sales"].sum().idxmax()
        top_cat = df.groupby("category")["profit"].sum().idxmax()
        pm = df["profit"].sum() / df["sales"].sum() * 100
        loss_orders = int((df["profit"] < 0).sum())
        return [
            f"Total revenue is ${df['sales'].sum()/1e6:.2f}M with ${df['profit'].sum()/1e3:,.1f}K net profit ({pm:.1f}% margin).",
            f"{top_reg} leads regional sales; {top_cat} delivers the highest absolute profit.",
            f"{loss_orders:,} discounted orders ({loss_orders/len(df)*100:.1f}%) resulted in negative profit margins.",
            f"Average order discount is {df['discount'].mean()*100:.1f}%.",
        ]

    projects.append(({
        "num": 6,
        "slug": "06-sales-overview",
        "table_name": "sales_overview",
        "title": "Sales Overview Dashboard",
        "domain": "Executive Retail BI",
        "badge": "06",
        "accent": "#0ea5e9",
        "palette": ["#0ea5e9", "#6366f1", "#10b981", "#f59e0b", "#ef4444", "#8b5cf6"],
        "tools": ["Power BI", "SQL", "Excel", "Tableau", "Python"],
        "description": "Executive US regional sales & profitability dashboard tracking revenue, profit margin, discounts, customer segments, shipping modes, and category mix.",
        "filters": [
            {"col": "year", "label": "Year"},
            {"col": "region", "label": "Region"},
            {"col": "segment", "label": "Segment"},
            {"col": "category", "label": "Category"},
        ],
        "kpis": [
            {"label": "Total Sales", "col": "sales", "agg": "sum", "format": "currency", "sub": "Gross revenue"},
            {"label": "Total Profit", "col": "profit", "agg": "sum", "format": "currency", "sub": "Net contribution"},
            {"label": "Profit Margin", "numCol": "profit", "denCol": "sales", "agg": "ratio", "format": "percent", "sub": "Profit / Sales"},
            {"label": "Units Sold", "col": "quantity", "agg": "sum", "format": "number", "sub": "Items shipped"},
        ],
        "charts": [
            {"title": "Monthly Sales Trend", "subtitle": "Revenue over calendar months", "type": "line", "groupBy": "month", "metricCol": "sales", "agg": "sum", "sort": "label", "order": MONTH_ORDER, "format": "currency", "valueLabel": "Sales", "span": 8},
            {"title": "Sales by Segment", "subtitle": "Customer mix", "type": "donut", "groupBy": "segment", "metricCol": "sales", "agg": "sum", "format": "currency", "centerLabel": "SEGMENT", "span": 4},
            {"title": "Profit by Sub-Category", "subtitle": "Top earning lines", "type": "hbar", "groupBy": "sub_category", "metricCol": "profit", "agg": "sum", "limit": 10, "format": "currency", "valueLabel": "Profit", "span": 6},
            {"title": "Sales by Region", "subtitle": "US territories", "type": "bar", "groupBy": "region", "metricCol": "sales", "agg": "sum", "format": "currency", "valueLabel": "Sales", "span": 6},
            {"title": "Category Revenue Share", "subtitle": "Product division mix", "type": "donut", "groupBy": "category", "metricCol": "sales", "agg": "sum", "format": "currency", "centerLabel": "CATEGORY", "span": 5},
            {"title": "Orders by Shipping Mode", "subtitle": "Fulfillment speed", "type": "bar", "groupBy": "ship_mode", "metricCol": "order_id", "agg": "count", "format": "number", "valueLabel": "Orders", "color": "#10b981", "span": 7},
        ],
        "tableCols": ["order_id", "order_date", "region", "state", "segment", "category", "sub_category", "discount", "sales", "profit"],
        "defaultSort": {"col": "sales", "dir": "desc"},
        "excel_group_col": "sub_category",
        "excel_metric_col": "sales",
        "excel_trend_col": "month",
        "insights_fn": sales_insights,
        "sql": """-- 06. Sales Overview Analysis Queries (SQLite compatible)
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
ORDER BY profit DESC;""",
        "dax_tableau": """# Power BI DAX & Tableau Guide — Sales Overview

## Power BI DAX Measures
```dax
Total Sales = SUM(sales_overview[sales])
Total Profit = SUM(sales_overview[profit])
Profit Margin = DIVIDE([Total Profit], [Total Sales], 0)
Avg Discount = AVERAGE(sales_overview[discount])
Total Units = SUM(sales_overview[quantity])
```

## Tableau Calculated Fields
```tableau
// Profit Ratio
SUM([profit]) / SUM([sales])

// Discount Bucket
IF [discount] = 0 THEN "No Discount"
ELSEIF [discount] <= 0.2 THEN "Moderate (<=20%)"
ELSE "High (>20%)" END
```
""",
    }, gen_sales_overview()))

    return projects
