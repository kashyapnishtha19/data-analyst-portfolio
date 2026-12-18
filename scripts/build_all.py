import json
from pathlib import Path
import sys

SCRIPT_DIR = Path(__file__).parent
sys.path.insert(0, str(SCRIPT_DIR))

from builder_core import ROOT, write_project
from specs_part1 import build_part1
from specs_part2 import build_part2


def build_hub(summaries):
    total_rows = sum(s["rows"] for s in summaries)
    total_sql = sum(s["sql_queries"] for s in summaries)
    domains = sorted(set(s["domain"] for s in summaries))

    cards_json = json.dumps(summaries, ensure_ascii=False)
    domains_html = "".join(
        f'<button class="filter-chip" data-domain="{d}">{d}</button>' for d in domains
    )

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Data Analyst Portfolio — 12 End-to-End Projects</title>
  <link rel="stylesheet" href="assets/styles.css" />
</head>
<body data-theme="dark">
  <header class="topbar">
    <div class="brand">
      <div class="brand-badge">DA</div>
      <div>
        <h1>Data Analyst Portfolio Hub</h1>
        <div class="sub">12 End-to-End Analytics Projects &bull; SQL, Excel, Power BI / DAX, Tableau &amp; Python</div>
      </div>
    </div>
    <div class="topbar-actions">
      <a class="btn" href="README.md">Portfolio README</a>
      <button class="btn" id="themeToggle" type="button">Light Mode</button>
    </div>
  </header>

  <section class="hero">
    <h2>12 Complete Portfolio Projects</h2>
    <p>
      Interactive, offline-ready dashboards built from clean synthetic sample datasets modeled on the
      <em>Data Tutorials</em> YouTube course series. Each project includes a live cross-filtering dashboard,
      formatted Excel workbook with charts, SQLite-verified SQL queries, Python EDA script, and Power BI DAX / Tableau formulas.
    </p>
    <div class="hub-stats">
      <span class="pill">Projects: <strong>{len(summaries)}</strong></span>
      <span class="pill">Total Sample Rows: <strong>{total_rows:,}</strong></span>
      <span class="pill">Verified SQL Queries: <strong>{total_sql}</strong></span>
      <span class="pill">Excel Workbooks: <strong>{len(summaries)} (.xlsx)</strong></span>
      <span class="pill">Domains: <strong>{len(domains)}</strong></span>
    </div>
  </section>

  <main class="container" style="padding-top:6px">
    <div class="hub-filters">
      <input class="search-input" id="hubSearch" type="text" placeholder="Search projects, domains, or tools..." />
      <button class="filter-chip active" data-domain="ALL">All Domains ({len(summaries)})</button>
      {domains_html}
    </div>
    <div class="hub-grid" id="hubGrid"></div>
  </main>

  <footer class="footer">
    All datasets are realistic synthetic sample data generated for portfolio demonstration &bull; Works 100% offline in any modern browser.
  </footer>

  <script src="assets/dashboard_engine.js"></script>
  <script>
    initThemeToggle('themeToggle');
    const PROJECTS = {cards_json};
    let activeDomain = 'ALL';
    let query = '';
    const grid = document.getElementById('hubGrid');

    function render() {{
      const filtered = PROJECTS.filter(p => {{
        if (activeDomain !== 'ALL' && p.domain !== activeDomain) return false;
        if (!query) return true;
        const hay = `${{p.title}} ${{p.domain}} ${{p.description}} ${{p.tools.join(' ')}}`.toLowerCase();
        return hay.includes(query);
      }});
      grid.innerHTML = '';
      if (!filtered.length) {{
        grid.innerHTML = '<div class="empty-state">No projects match your search.</div>';
        return;
      }}
      filtered.forEach(p => {{
        const card = document.createElement('article');
        card.className = 'project-card';
        card.style.setProperty('--p-accent', p.accent);
        card.innerHTML = `
          <div class="p-head">
            <span class="p-num">Project ${{String(p.num).padStart(2, '0')}}</span>
            <span class="p-domain">${{p.domain}}</span>
          </div>
          <h3>${{p.title}}</h3>
          <p>${{p.description}}</p>
          <div class="p-kpis">
            ${{p.kpis.map(k => `
              <div>
                <div class="p-kpi-lbl">${{k.label}}</div>
                <div class="p-kpi-val">${{k.formatted}}</div>
              </div>
            `).join('')}}
          </div>
          <div class="tags">${{p.tools.map(t => `<span class="tag">${{t}}</span>`).join('')}}</div>
          <div class="p-actions">
            <a class="btn btn-primary" href="projects/${{p.slug}}/dashboard.html">Open Dashboard</a>
            <a class="btn" href="projects/${{p.slug}}/workbook.xlsx">Excel</a>
            <a class="btn" href="projects/${{p.slug}}/sql/analysis_queries.sql">SQL (${{p.sql_queries}})</a>
            <a class="btn" href="projects/${{p.slug}}/README.md">README</a>
          </div>
        `;
        grid.appendChild(card);
      }});
    }}

    document.getElementById('hubSearch').addEventListener('input', e => {{
      query = e.target.value.trim().toLowerCase();
      render();
    }});
    document.querySelectorAll('.filter-chip').forEach(btn => {{
      btn.addEventListener('click', () => {{
        document.querySelectorAll('.filter-chip').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        activeDomain = btn.dataset.domain;
        render();
      }});
    }});
    render();
  </script>
</body>
</html>
"""
    (ROOT / "index.html").write_text(html, encoding="utf-8")

    # Root README
    table_rows = "\n".join(
        f"| {s['num']:02d} | [{s['title']}](projects/{s['slug']}/README.md) | {s['domain']} | {s['rows']:,} | {s['kpis'][0]['label']}: `{s['kpis'][0]['formatted']}` | [Dashboard](projects/{s['slug']}/dashboard.html) · [Excel](projects/{s['slug']}/workbook.xlsx) · [SQL](projects/{s['slug']}/sql/analysis_queries.sql) |"
        for s in summaries
    )
    readme = f"""# Data Analyst Portfolio — 12 End-to-End Projects

A complete, runnable portfolio inspired by the **Data Analyst Portfolio Projects Course** playlist (*Data Tutorials* on YouTube), covering **{len(summaries)} distinct projects**, **{total_rows:,} sample rows**, **{total_sql} SQLite-verified SQL queries**, **12 formatted Excel workbooks**, **12 offline interactive HTML dashboards**, **Python EDA scripts**, and **Power BI DAX / Tableau formulas**.

> **Important Note:** All datasets are realistic **synthetic sample datasets** generated deterministically in Python (`scripts/specs_part1.py` & `scripts/specs_part2.py`). Native Power BI (`.pbix`) and Tableau (`.twbx`) desktop binary files cannot be generated directly outside those desktop apps; instead, each project includes a `dax_and_tableau.md` blueprint plus a live interactive `dashboard.html` and `workbook.xlsx`.

## Open the Portfolio Hub
Open [`index.html`](index.html) directly in any browser — no server or internet connection required.

## Projects Summary
| # | Project | Domain | Rows | Headline KPI | Quick Links |
|---|---|---|---|---|---|
{table_rows}

## Regenerate Everything
```bash
python scripts/build_all.py
```
"""
    (ROOT / "README.md").write_text(readme, encoding="utf-8")


def main():
    all_specs = build_part1() + build_part2()
    summaries = []
    for spec, df in all_specs:
        summary = write_project(spec, df)
        summaries.append(summary)
        print(f"[OK] {summary['num']:02d} {summary['title']} | {summary['rows']:,} rows | {summary['sql_queries']} SQL queries verified")
    build_hub(summaries)
    print(f"\nDONE! Built {len(summaries)} projects + Master Hub at {ROOT / 'index.html'}")


if __name__ == "__main__":
    main()
