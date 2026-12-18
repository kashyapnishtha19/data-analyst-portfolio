import json
import os
import sqlite3
from pathlib import Path
import pandas as pd
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.utils import get_column_letter

ROOT = Path(r"C:\Users\nisht\.gemini\antigravity\scratch\data-analyst-portfolio")
PROJECTS_DIR = ROOT / "projects"


def fmt_num(val, fmt="number", currency="$"):
    if val is None or pd.isna(val):
        return "—"
    v = float(val)
    sign = "-" if v < 0 else ""
    a = abs(v)
    if fmt == "currency":
        if a >= 1e9:
            return f"{sign}{currency}{a/1e9:.2f}B"
        if a >= 1e6:
            return f"{sign}{currency}{a/1e6:.2f}M"
        if a >= 1e3:
            return f"{sign}{currency}{a/1e3:.1f}K"
        return f"{sign}{currency}{a:,.0f}"
    if fmt == "currency2":
        return f"{sign}{currency}{a:,.2f}"
    if fmt == "percent":
        return f"{v*100:.1f}%"
    if fmt == "percentRaw":
        return f"{v:.1f}%"
    if fmt == "decimal1":
        return f"{v:,.1f}"
    if fmt == "decimal2":
        return f"{v:,.2f}"
    if fmt == "compact":
        if a >= 1e9:
            return f"{sign}{a/1e9:.2f}B"
        if a >= 1e6:
            return f"{sign}{a/1e6:.2f}M"
        if a >= 1e3:
            return f"{sign}{a/1e3:.1f}K"
        return f"{sign}{a:,.0f}"
    return f"{v:,.0f}"


def compute_agg(df, spec):
    agg = spec["agg"]
    if agg == "count":
        return len(df)
    if agg == "nunique":
        return int(df[spec["col"]].nunique())
    if agg == "sum":
        return float(df[spec["col"]].sum())
    if agg == "avg":
        return float(df[spec["col"]].mean())
    if agg == "ratio":
        num = float(df[spec["numCol"]].sum())
        den = float(df[spec["denCol"]].sum())
        return (num / den) if den else 0.0
    if agg == "sumOverNunique":
        num = float(df[spec["numCol"]].sum())
        den = int(df[spec["denCol"]].nunique())
        return (num / den) if den else 0.0
    if agg == "pctTrue":
        col = df[spec["col"]]
        return float(((col == 1) | (col == True) | (col == "Yes")).mean())
    return 0.0


def verify_sql(df, table_name, sql_text):
    conn = sqlite3.connect(":memory:")
    df.to_sql(table_name, conn, index=False, if_exists="replace")
    cur = conn.cursor()
    # Execute each statement ignoring empty/comment-only chunks
    stmts = [s.strip() for s in sql_text.split(";") if s.strip()]
    executed = 0
    for s in stmts:
        non_comment = "\n".join(line for line in s.splitlines() if not line.strip().startswith("--")).strip()
        if not non_comment:
            continue
        cur.execute(non_comment)
        cur.fetchall()
        executed += 1
    conn.close()
    return executed


def build_excel(path: Path, spec: dict, df: pd.DataFrame, kpi_results: list, primary_group_col: str, primary_metric_col: str, trend_col: str = None):
    wb = openpyxl.Workbook()
    accent_hex = spec["accent"].lstrip("#").upper()
    header_fill = PatternFill("solid", fgColor=accent_hex)
    dark_fill = PatternFill("solid", fgColor="1E293B")
    alt_fill = PatternFill("solid", fgColor="F1F5F9")
    kpi_bg = PatternFill("solid", fgColor="F8FAFC")
    white_font = Font(color="FFFFFF", bold=True, size=11, name="Calibri")
    title_font = Font(color="FFFFFF", bold=True, size=15, name="Calibri")
    label_font = Font(color="475569", bold=True, size=9, name="Calibri")
    val_font = Font(color="0F172A", bold=True, size=16, name="Calibri")
    thin = Side(border_style="thin", color="CBD5E1")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    ws = wb.active
    ws.title = "Executive Summary"
    ws.views.sheetView[0].showGridLines = False

    ws.merge_cells("A1:H1")
    ws["A1"] = f"{spec['title']} — Executive Summary"
    ws["A1"].font = title_font
    ws["A1"].fill = dark_fill
    ws["A1"].alignment = Alignment(vertical="center", indent=1)
    ws.row_dimensions[1].height = 34

    ws.merge_cells("A2:H2")
    ws["A2"] = f"Domain: {spec['domain']}   |   Records: {len(df):,}   |   Source: Synthetic Portfolio Dataset (Sample Data)"
    ws["A2"].font = Font(color="64748B", italic=True, size=10, name="Calibri")
    ws["A2"].alignment = Alignment(vertical="center", indent=1)
    ws.row_dimensions[2].height = 20

    # KPI cards row
    ws.row_dimensions[4].height = 18
    ws.row_dimensions[5].height = 30
    for i, k in enumerate(kpi_results[:4]):
        c1 = i * 2 + 1
        c2 = c1 + 1
        ws.merge_cells(start_row=4, start_column=c1, end_row=4, end_column=c2)
        ws.merge_cells(start_row=5, start_column=c1, end_row=5, end_column=c2)
        lc = ws.cell(row=4, column=c1, value=k["label"].upper())
        vc = ws.cell(row=5, column=c1, value=k["formatted"])
        lc.font = label_font
        vc.font = val_font
        for r in (4, 5):
            for c in (c1, c2):
                cell = ws.cell(row=r, column=c)
                cell.fill = kpi_bg
                cell.border = border
                cell.alignment = Alignment(horizontal="center", vertical="center")

    # Primary breakdown table
    start_row = 7
    grp = df.groupby(primary_group_col, dropna=False)[primary_metric_col].sum().sort_values(ascending=False).head(12).reset_index()
    ws.cell(row=start_row, column=1, value=f"Breakdown by {primary_group_col.replace('_', ' ').title()}").font = Font(bold=True, size=12, color="0F172A")
    hdr_row = start_row + 1
    for j, h in enumerate([primary_group_col.replace("_", " ").title(), primary_metric_col.replace("_", " ").title(), "Share %"], start=1):
        cell = ws.cell(row=hdr_row, column=j, value=h)
        cell.font = white_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center")
        cell.border = border

    tot = float(grp[primary_metric_col].sum()) or 1.0
    for idx, row in grp.iterrows():
        r = hdr_row + 1 + idx
        c_lbl = ws.cell(row=r, column=1, value=str(row[primary_group_col]))
        c_val = ws.cell(row=r, column=2, value=round(float(row[primary_metric_col]), 2))
        c_pct = ws.cell(row=r, column=3, value=round(float(row[primary_metric_col]) / tot, 4))
        c_val.number_format = "#,##0.00" if abs(float(row[primary_metric_col])) < 1000 else "#,##0"
        c_pct.number_format = "0.0%"
        for c in (c_lbl, c_val, c_pct):
            c.border = border
            if idx % 2 == 1:
                c.fill = alt_fill

    # Bar chart
    bchart = BarChart()
    bchart.type = "col"
    bchart.title = f"{primary_metric_col.replace('_', ' ').title()} by {primary_group_col.replace('_', ' ').title()}"
    bchart.y_axis.title = primary_metric_col.replace("_", " ").title()
    data_ref = Reference(ws, min_col=2, min_row=hdr_row, max_row=hdr_row + len(grp))
    cats_ref = Reference(ws, min_col=1, min_row=hdr_row + 1, max_row=hdr_row + len(grp))
    bchart.add_data(data_ref, titles_from_data=True)
    bchart.set_categories(cats_ref)
    bchart.legend = None
    bchart.series[0].graphicalProperties.solidFill = accent_hex
    bchart.width = 16
    bchart.height = 8.5
    ws.add_chart(bchart, "E8")

    # Trend table & line chart if available
    if trend_col and trend_col in df.columns:
        t_start = hdr_row + len(grp) + 3
        tdf = df.groupby(trend_col, dropna=False)[primary_metric_col].sum().reset_index()
        tdf = tdf.sort_values(trend_col).head(24)
        ws.cell(row=t_start, column=1, value=f"Trend by {trend_col.replace('_', ' ').title()}").font = Font(bold=True, size=12, color="0F172A")
        thdr = t_start + 1
        for j, h in enumerate([trend_col.replace("_", " ").title(), primary_metric_col.replace("_", " ").title()], start=1):
            cell = ws.cell(row=thdr, column=j, value=h)
            cell.font = white_font
            cell.fill = dark_fill
            cell.alignment = Alignment(horizontal="center")
            cell.border = border
        for idx, row in tdf.reset_index(drop=True).iterrows():
            r = thdr + 1 + idx
            c1 = ws.cell(row=r, column=1, value=str(row[trend_col]))
            c2 = ws.cell(row=r, column=2, value=round(float(row[primary_metric_col]), 2))
            c2.number_format = "#,##0"
            c1.border = border
            c2.border = border
            if idx % 2 == 1:
                c1.fill = alt_fill
                c2.fill = alt_fill

        lchart = LineChart()
        lchart.title = f"{primary_metric_col.replace('_', ' ').title()} Trend ({trend_col.replace('_', ' ').title()})"
        dref = Reference(ws, min_col=2, min_row=thdr, max_row=thdr + len(tdf))
        cref = Reference(ws, min_col=1, min_row=thdr + 1, max_row=thdr + len(tdf))
        lchart.add_data(dref, titles_from_data=True)
        lchart.set_categories(cref)
        lchart.legend = None
        lchart.series[0].graphicalProperties.line.solidFill = accent_hex
        lchart.width = 16
        lchart.height = 8.5
        ws.add_chart(lchart, f"E{t_start}")

    # Insights block
    ins_row = hdr_row + len(grp) + (28 if trend_col else 3)
    ws.cell(row=ins_row, column=1, value="Key Insights").font = Font(bold=True, size=12, color="0F172A")
    for idx, txt in enumerate(spec.get("insights", []), start=1):
        ws.merge_cells(start_row=ins_row + idx, start_column=1, end_row=ins_row + idx, end_column=8)
        c = ws.cell(row=ins_row + idx, column=1, value=f"• {txt}")
        c.font = Font(size=10, color="1E293B")
        c.alignment = Alignment(wrap_text=True, vertical="center")
        ws.row_dimensions[ins_row + idx].height = 20

    # Column widths for Summary
    widths = [26, 18, 13, 6, 18, 18, 18, 18]
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w

    # Raw Data sheet (full dataset up to 5000 rows)
    ws_data = wb.create_sheet("Raw Data")
    ws_data.append(list(df.columns))
    for cell in ws_data[1]:
        cell.font = white_font
        cell.fill = dark_fill
        cell.alignment = Alignment(horizontal="center")
    for row in df.head(5000).itertuples(index=False, name=None):
        ws_data.append(list(row))
    ws_data.freeze_panes = "A2"
    ws_data.auto_filter.ref = f"A1:{get_column_letter(len(df.columns))}{min(len(df), 5000) + 1}"
    for i, col in enumerate(df.columns, start=1):
        max_len = max([len(str(col))] + [len(str(v)) for v in df[col].head(40)])
        ws_data.column_dimensions[get_column_letter(i)].width = min(28, max(12, max_len + 3))

    wb.save(path)


def build_dashboard_html(spec: dict, df: pd.DataFrame, out_path: Path):
    # Compact JSON encoding: replace NaN with None
    clean_df = df.where(pd.notnull(df), None)
    # Round floats to 2 decimals for clean JSON size
    for col in clean_df.select_dtypes(include=["float64", "float32"]).columns:
        clean_df[col] = clean_df[col].round(2)

    raw_payload = {
        "cols": list(clean_df.columns),
        "rows": clean_df.values.tolist(),
    }
    dash_config = {
        "slug": spec["slug"],
        "accent": spec["accent"],
        "palette": spec.get("palette"),
        "filters": spec["filters"],
        "kpis": spec["kpis"],
        "charts": spec["charts"],
        "tableCols": spec.get("tableCols", list(clean_df.columns)),
        "defaultSort": spec.get("defaultSort"),
        "insights": spec.get("insights", []),
    }

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{spec['title']} — Interactive Dashboard</title>
  <link rel="stylesheet" href="../../assets/styles.css" />
  <style>:root {{ --accent: {spec['accent']}; }}</style>
</head>
<body data-theme="dark">
  <header class="topbar">
    <div class="brand">
      <div class="brand-badge">{spec['badge']}</div>
      <div>
        <h1>{spec['title']}</h1>
        <div class="sub">{spec['domain']} &bull; {len(df):,} records &bull; Interactive Portfolio Dashboard</div>
      </div>
    </div>
    <div class="topbar-actions">
      <a class="btn" href="../../index.html">&larr; Portfolio Hub</a>
      <a class="btn" href="workbook.xlsx">Excel (.xlsx)</a>
      <a class="btn" href="sql/analysis_queries.sql">SQL</a>
      <a class="btn" href="dax_and_tableau.md">DAX / Tableau</a>
      <button class="btn" id="themeToggle" type="button">Light Mode</button>
    </div>
  </header>

  <main class="container">
    <div class="synthetic-banner">
      <span><strong>Portfolio Demo Data:</strong> Generated realistic synthetic dataset matching the schema and KPIs of <em>{spec['title']}</em>. Every KPI, chart, and table dynamically cross-filters in real time.</span>
      <a href="data/{spec['table_name']}.csv">Download Raw CSV ({len(df):,} rows)</a>
    </div>

    <section class="filters-bar" id="filters"></section>
    <section class="kpi-grid" id="kpis"></section>
    <section class="charts-grid" id="charts"></section>

    <section class="insights-box">
      <h3>Key Analytical Insights</h3>
      <ul class="insights-list" id="insights"></ul>
    </section>

    <section class="table-card">
      <div class="table-controls">
        <div>
          <strong style="font-size:14.5px">Data Explorer</strong>
          <span id="tableInfo" style="margin-left:10px;font-size:12px;color:var(--muted)"></span>
        </div>
        <input class="search-input" id="tableSearch" type="text" placeholder="Search any column..." style="max-width:260px" />
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr id="tableHead"></tr></thead>
          <tbody id="tableBody"></tbody>
        </table>
      </div>
    </section>
  </main>

  <footer class="footer">
    Project {spec['num']:02d} of 12 &bull; Data Analyst Portfolio &bull; 100% offline interactive SVG dashboard
  </footer>

  <script src="../../assets/dashboard_engine.js"></script>
  <script>
    initThemeToggle('themeToggle');
    const CONFIG = {json.dumps(dash_config, ensure_ascii=False)};
    const RAW = {json.dumps(raw_payload, ensure_ascii=False, separators=(',', ':'))};
    renderDashboard(CONFIG, RAW);
  </script>
</body>
</html>
"""
    out_path.write_text(html, encoding="utf-8")


def write_project(spec: dict, df: pd.DataFrame):
    pdir = PROJECTS_DIR / spec["slug"]
    (pdir / "data").mkdir(parents=True, exist_ok=True)
    (pdir / "sql").mkdir(parents=True, exist_ok=True)

    # 1. Save CSV
    csv_path = pdir / "data" / f"{spec['table_name']}.csv"
    df.to_csv(csv_path, index=False)

    # 2. Compute KPIs & metrics JSON
    kpi_results = []
    for k in spec["kpis"]:
        raw_val = compute_agg(df, k)
        kpi_results.append({
            "label": k["label"],
            "raw": round(float(raw_val), 4),
            "formatted": fmt_num(raw_val, k.get("format", "number"), k.get("currency", "$")),
            "sub": k.get("sub", ""),
        })

    # Compute dynamic insights from actual DataFrame
    insights = spec["insights_fn"](df) if callable(spec.get("insights_fn")) else spec.get("insights", [])
    spec = {**spec, "insights": insights}

    metrics_path = pdir / "data" / "metrics.json"
    metrics_path.write_text(json.dumps({
        "project": spec["title"],
        "rows": len(df),
        "columns": list(df.columns),
        "kpis": kpi_results,
        "insights": insights,
    }, indent=2, ensure_ascii=False), encoding="utf-8")

    # 3. Write & verify SQL against SQLite
    sql_path = pdir / "sql" / "analysis_queries.sql"
    sql_path.write_text(spec["sql"].strip() + "\n", encoding="utf-8")
    sql_count = verify_sql(df, spec["table_name"], spec["sql"])

    # 4. Standalone Python EDA script
    py_script = f"""\"\"\"Reproducible EDA script for {spec['title']}.\"\"\"
from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).parent / "data" / "{spec['table_name']}.csv"

def main():
    df = pd.read_csv(DATA_PATH)
    print(f"=== {spec['title']} ===")
    print(f"Rows: {{len(df):,}} | Columns: {{len(df.columns)}}")
    print("\\nColumns & dtypes:")
    print(df.dtypes)
    print("\\nMissing values:")
    print(df.isna().sum())
    print("\\nNumeric summary:")
    print(df.describe().round(2))
    print("\\nKey Insights:")
"""
    for ins in insights:
        py_script += f"    print(\" - {ins.replace(chr(34), chr(39))}\")\n"
    py_script += "\nif __name__ == '__main__':\n    main()\n"
    (pdir / "analysis.py").write_text(py_script, encoding="utf-8")

    # 5. DAX & Tableau guide
    (pdir / "dax_and_tableau.md").write_text(spec["dax_tableau"].strip() + "\n", encoding="utf-8")

    # 6. Excel workbook
    build_excel(
        pdir / "workbook.xlsx",
        spec,
        df,
        kpi_results,
        spec["excel_group_col"],
        spec["excel_metric_col"],
        spec.get("excel_trend_col"),
    )

    # 7. Interactive HTML Dashboard
    build_dashboard_html(spec, df, pdir / "dashboard.html")

    # 8. README.md
    schema_lines = "\n".join(f"| `{c}` | `{str(df[c].dtype)}` | `{df[c].iloc[0]}` |" for c in df.columns)
    kpi_lines = "\n".join(f"- **{k['label']}:** `{k['formatted']}`" + (f" ({k['sub']})" if k['sub'] else "") for k in kpi_results)
    ins_lines = "\n".join(f"- {i}" for i in insights)
    readme = f"""# {spec['num']:02d}. {spec['title']}

**Domain:** {spec['domain']} &nbsp;|&nbsp; **Tools:** {', '.join(spec['tools'])} &nbsp;|&nbsp; **Records:** {len(df):,}

> **Note on Data:** This project uses a realistic **synthetic sample dataset** (`data/{spec['table_name']}.csv`) modeled after the business problem and KPIs covered in the *Data Tutorials* portfolio project series.

## Business Problem
{spec['description']}

## Verified KPIs (Computed from CSV)
{kpi_lines}

## Key Analytical Insights
{ins_lines}

## Deliverables
- [`dashboard.html`](dashboard.html) — Interactive offline BI dashboard (cross-filtering, hover tooltips, sortable table, CSV export)
- [`workbook.xlsx`](workbook.xlsx) — Formatted Excel workbook with Executive Summary, KPI cards, native Excel charts, and Raw Data tab
- [`sql/analysis_queries.sql`](sql/analysis_queries.sql) — {sql_count} SQLite-verified SQL analysis queries (KPIs, CTEs, window functions, rankings)
- [`analysis.py`](analysis.py) — Standalone Python EDA script
- [`dax_and_tableau.md`](dax_and_tableau.md) — Copy-paste Power BI DAX measures, Tableau calculated fields, and visual layout guide
- [`data/{spec['table_name']}.csv`](data/{spec['table_name']}.csv) — Full clean dataset ({len(df):,} rows)

## Dataset Schema
| Column | Type | Sample Value |
|---|---|---|
{schema_lines}

## Quick Start
1. Open `dashboard.html` directly in any browser (no server required).
2. Open `workbook.xlsx` in Excel or LibreOffice.
3. Run `python analysis.py` for quick terminal EDA.
4. Load `data/{spec['table_name']}.csv` into Power BI Desktop / Tableau Desktop and paste measures from `dax_and_tableau.md`.
"""
    (pdir / "README.md").write_text(readme, encoding="utf-8")

    return {
        "num": spec["num"],
        "slug": spec["slug"],
        "title": spec["title"],
        "domain": spec["domain"],
        "badge": spec["badge"],
        "accent": spec["accent"],
        "tools": spec["tools"],
        "description": spec["description"],
        "rows": len(df),
        "sql_queries": sql_count,
        "kpis": kpi_results[:2],
        "all_kpis": kpi_results,
    }
