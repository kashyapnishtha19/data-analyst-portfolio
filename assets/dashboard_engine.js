(function () {
  const PALETTE = [
    '#38bdf8', '#818cf8', '#34d399', '#fbbf24', '#fb7185',
    '#a78bfa', '#2dd4bf', '#f97316', '#60a5fa', '#e879f9',
    '#facc15', '#4ade80'
  ];

  function el(tag, attrs, children) {
    const node = document.createElement(tag);
    if (attrs) {
      Object.entries(attrs).forEach(([k, v]) => {
        if (k === 'class') node.className = v;
        else if (k === 'style') node.setAttribute('style', v);
        else if (k === 'html') node.innerHTML = v;
        else if (k.startsWith('on')) node.addEventListener(k.slice(2), v);
        else node.setAttribute(k, v);
      });
    }
    if (children != null) {
      (Array.isArray(children) ? children : [children]).forEach(c => {
        if (c == null) return;
        node.appendChild(typeof c === 'string' ? document.createTextNode(c) : c);
      });
    }
    return node;
  }

  function svgEl(tag, attrs) {
    const node = document.createElementNS('http://www.w3.org/2000/svg', tag);
    if (attrs) Object.entries(attrs).forEach(([k, v]) => node.setAttribute(k, String(v)));
    return node;
  }

  function fmtNum(val, fmt, currency) {
    if (val === null || val === undefined || Number.isNaN(val)) return '—';
    const cur = currency || '$';
    const abs = Math.abs(val);
    const sign = val < 0 ? '-' : '';
    if (fmt === 'currency') {
      if (abs >= 1e9) return `${sign}${cur}${(abs / 1e9).toFixed(2)}B`;
      if (abs >= 1e6) return `${sign}${cur}${(abs / 1e6).toFixed(2)}M`;
      if (abs >= 1e3) return `${sign}${cur}${(abs / 1e3).toFixed(1)}K`;
      return `${sign}${cur}${abs.toFixed(0)}`;
    }
    if (fmt === 'currency2') {
      return `${sign}${cur}${abs.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
    }
    if (fmt === 'percent') return `${(val * 100).toFixed(1)}%`;
    if (fmt === 'percentRaw') return `${val.toFixed(1)}%`;
    if (fmt === 'decimal1') return val.toLocaleString('en-US', { maximumFractionDigits: 1 });
    if (fmt === 'decimal2') return val.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    if (fmt === 'compact') {
      if (abs >= 1e9) return `${sign}${(abs / 1e9).toFixed(2)}B`;
      if (abs >= 1e6) return `${sign}${(abs / 1e6).toFixed(2)}M`;
      if (abs >= 1e3) return `${sign}${(abs / 1e3).toFixed(1)}K`;
      return `${sign}${Math.round(abs).toLocaleString('en-US')}`;
    }
    return Math.round(val).toLocaleString('en-US');
  }

  function shortLabel(s, maxLen) {
    const str = String(s);
    return str.length > maxLen ? str.slice(0, maxLen - 1) + '…' : str;
  }

  function makeTooltip() {
    let tip = document.querySelector('.tooltip');
    if (!tip) {
      tip = el('div', { class: 'tooltip' });
      document.body.appendChild(tip);
    }
    return {
      show(evt, html) {
        tip.innerHTML = html;
        tip.style.opacity = '1';
        const pad = 14;
        const w = tip.offsetWidth || 160;
        const h = tip.offsetHeight || 50;
        let x = evt.clientX + pad;
        let y = evt.clientY + pad;
        if (x + w > window.innerWidth - 10) x = evt.clientX - w - pad;
        if (y + h > window.innerHeight - 10) y = evt.clientY - h - pad;
        tip.style.left = x + 'px';
        tip.style.top = y + 'px';
      },
      hide() {
        tip.style.opacity = '0';
      }
    };
  }

  function aggValue(rows, colIdx, agg, numIdx, denIdx) {
    if (!rows.length) return 0;
    if (agg === 'count') return rows.length;
    if (agg === 'nunique') {
      const s = new Set();
      for (const r of rows) s.add(r[colIdx]);
      return s.size;
    }
    if (agg === 'sum') {
      let s = 0;
      for (const r of rows) s += Number(r[colIdx]) || 0;
      return s;
    }
    if (agg === 'avg') {
      let s = 0, n = 0;
      for (const r of rows) {
        const v = Number(r[colIdx]);
        if (!Number.isNaN(v)) { s += v; n++; }
      }
      return n ? s / n : 0;
    }
    if (agg === 'ratio') {
      let a = 0, b = 0;
      for (const r of rows) {
        a += Number(r[numIdx]) || 0;
        b += Number(r[denIdx]) || 0;
      }
      return b ? a / b : 0;
    }
    if (agg === 'sumOverNunique') {
      let a = 0;
      const s = new Set();
      for (const r of rows) {
        a += Number(r[numIdx]) || 0;
        s.add(r[denIdx]);
      }
      return s.size ? a / s.size : 0;
    }
    if (agg === 'pctTrue') {
      let a = 0;
      for (const r of rows) if (r[colIdx] === 1 || r[colIdx] === true || r[colIdx] === 'Yes') a++;
      return a / rows.length;
    }
    return 0;
  }

  function groupAggregate(rows, cfg, colMap) {
    const gIdx = colMap[cfg.groupBy];
    const groups = new Map();
    for (const r of rows) {
      const key = r[gIdx] == null ? 'N/A' : String(r[gIdx]);
      if (!groups.has(key)) groups.set(key, []);
      groups.get(key).push(r);
    }
    const items = [];
    for (const [label, gRows] of groups.entries()) {
      const val = aggValue(
        gRows,
        cfg.metricCol ? colMap[cfg.metricCol] : -1,
        cfg.agg || 'sum',
        cfg.numCol ? colMap[cfg.numCol] : -1,
        cfg.denCol ? colMap[cfg.denCol] : -1
      );
      items.push({ label, value: val, count: gRows.length });
    }
    if (cfg.sort === 'label') {
      if (cfg.order && Array.isArray(cfg.order)) {
        const rank = new Map(cfg.order.map((k, i) => [String(k), i]));
        items.sort((a, b) => (rank.has(a.label) ? rank.get(a.label) : 999) - (rank.has(b.label) ? rank.get(b.label) : 999));
      } else {
        items.sort((a, b) => a.label.localeCompare(b.label, undefined, { numeric: true }));
      }
    } else if (cfg.sort === 'asc') {
      items.sort((a, b) => a.value - b.value);
    } else {
      items.sort((a, b) => b.value - a.value);
    }
    return cfg.limit ? items.slice(0, cfg.limit) : items;
  }

  function renderBarChart(container, items, cfg, tip, accentColors) {
    container.innerHTML = '';
    if (!items.length) { container.appendChild(el('div', { class: 'empty-state' }, 'No data matches current filters.')); return; }
    const W = 620, H = 250;
    const padL = 56, padR = 16, padT = 18, padB = 54;
    const cw = W - padL - padR, ch = H - padT - padB;
    const maxV = Math.max(...items.map(d => d.value), 0) || 1;
    const svg = svgEl('svg', { viewBox: `0 0 ${W} ${H}` });

    for (let i = 0; i <= 4; i++) {
      const y = padT + ch - (ch * i) / 4;
      svg.appendChild(svgEl('line', { x1: padL, y1: y, x2: W - padR, y2: y, stroke: 'rgba(148,163,184,0.16)', 'stroke-width': 1 }));
      const lbl = svgEl('text', { x: padL - 8, y: y + 4, 'text-anchor': 'end', fill: 'var(--muted)', 'font-size': 10.5 });
      lbl.textContent = fmtNum((maxV * i) / 4, cfg.yFormat || cfg.format, cfg.currency);
      svg.appendChild(lbl);
    }

    const gap = Math.max(4, Math.min(18, cw / (items.length * 4)));
    const bw = Math.max(6, (cw - gap * (items.length + 1)) / items.length);
    const col = cfg.color || accentColors[0];
    const rotate = items.length > 8;

    items.forEach((d, i) => {
      const h = Math.max(2, (Math.max(0, d.value) / maxV) * ch);
      const x = padL + gap + i * (bw + gap);
      const y = padT + ch - h;
      const rect = svgEl('rect', {
        x, y, width: bw, height: h, rx: Math.min(5, bw / 2),
        fill: cfg.multiColor ? accentColors[i % accentColors.length] : col,
        style: 'cursor:pointer; transition: opacity 0.12s;'
      });
      rect.addEventListener('mousemove', e => {
        rect.setAttribute('opacity', '0.82');
        tip.show(e, `<strong>${d.label}</strong><br>${cfg.valueLabel || 'Value'}: ${fmtNum(d.value, cfg.format, cfg.currency)}<br><span style="color:#94a3b8">Records: ${d.count.toLocaleString()}</span>`);
      });
      rect.addEventListener('mouseleave', () => { rect.setAttribute('opacity', '1'); tip.hide(); });
      svg.appendChild(rect);

      if (items.length <= 14 || i % Math.ceil(items.length / 12) === 0) {
        const tx = x + bw / 2;
        const ty = padT + ch + 15;
        const t = svgEl('text', {
          x: tx, y: ty, fill: 'var(--muted)', 'font-size': 10,
          'text-anchor': rotate ? 'end' : 'middle',
          transform: rotate ? `rotate(-30 ${tx} ${ty})` : ''
        });
        t.textContent = shortLabel(d.label, rotate ? 12 : 10);
        svg.appendChild(t);
      }
    });
    container.appendChild(svg);
  }

  function renderHBarChart(container, items, cfg, tip, accentColors) {
    container.innerHTML = '';
    if (!items.length) { container.appendChild(el('div', { class: 'empty-state' }, 'No data matches current filters.')); return; }
    const rowH = 26;
    const padL = 148, padR = 66, padT = 10, padB = 12;
    const W = 620, H = Math.max(210, padT + padB + items.length * rowH);
    const cw = W - padL - padR;
    const maxV = Math.max(...items.map(d => d.value), 0) || 1;
    const svg = svgEl('svg', { viewBox: `0 0 ${W} ${H}` });
    const col = cfg.color || accentColors[1];

    items.forEach((d, i) => {
      const y = padT + i * rowH;
      const bw = Math.max(3, (Math.max(0, d.value) / maxV) * cw);
      const lbl = svgEl('text', { x: padL - 10, y: y + 16, 'text-anchor': 'end', fill: 'var(--text)', 'font-size': 11 });
      lbl.textContent = shortLabel(d.label, 21);
      svg.appendChild(lbl);

      const bg = svgEl('rect', { x: padL, y: y + 5, width: cw, height: 14, rx: 4, fill: 'rgba(148,163,184,0.1)' });
      svg.appendChild(bg);

      const rect = svgEl('rect', {
        x: padL, y: y + 5, width: bw, height: 14, rx: 4,
        fill: cfg.multiColor ? accentColors[i % accentColors.length] : col,
        style: 'cursor:pointer; transition: opacity 0.12s;'
      });
      rect.addEventListener('mousemove', e => {
        rect.setAttribute('opacity', '0.82');
        tip.show(e, `<strong>${d.label}</strong><br>${cfg.valueLabel || 'Value'}: ${fmtNum(d.value, cfg.format, cfg.currency)}<br><span style="color:#94a3b8">Records: ${d.count.toLocaleString()}</span>`);
      });
      rect.addEventListener('mouseleave', () => { rect.setAttribute('opacity', '1'); tip.hide(); });
      svg.appendChild(rect);

      const val = svgEl('text', { x: padL + cw + 8, y: y + 16, 'text-anchor': 'start', fill: 'var(--muted)', 'font-size': 10.8, 'font-weight': 600 });
      val.textContent = fmtNum(d.value, cfg.format, cfg.currency);
      svg.appendChild(val);
    });
    container.appendChild(svg);
  }

  function renderLineChart(container, items, cfg, tip, accentColors) {
    container.innerHTML = '';
    if (!items.length) { container.appendChild(el('div', { class: 'empty-state' }, 'No data matches current filters.')); return; }
    const W = 680, H = 250;
    const padL = 56, padR = 20, padT = 18, padB = 46;
    const cw = W - padL - padR, ch = H - padT - padB;
    const maxV = Math.max(...items.map(d => d.value), 0) || 1;
    const minV = cfg.startZero === false ? Math.min(...items.map(d => d.value)) * 0.92 : 0;
    const span = (maxV - minV) || 1;
    const col = cfg.color || accentColors[0];
    const svg = svgEl('svg', { viewBox: `0 0 ${W} ${H}` });
    const gradId = 'grad_' + Math.random().toString(36).slice(2, 8);
    const defs = svgEl('defs');
    const lg = svgEl('linearGradient', { id: gradId, x1: '0', y1: '0', x2: '0', y2: '1' });
    lg.appendChild(svgEl('stop', { offset: '0%', 'stop-color': col, 'stop-opacity': '0.35' }));
    lg.appendChild(svgEl('stop', { offset: '100%', 'stop-color': col, 'stop-opacity': '0.02' }));
    defs.appendChild(lg);
    svg.appendChild(defs);

    for (let i = 0; i <= 4; i++) {
      const y = padT + ch - (ch * i) / 4;
      const v = minV + (span * i) / 4;
      svg.appendChild(svgEl('line', { x1: padL, y1: y, x2: W - padR, y2: y, stroke: 'rgba(148,163,184,0.16)', 'stroke-width': 1 }));
      const lbl = svgEl('text', { x: padL - 8, y: y + 4, 'text-anchor': 'end', fill: 'var(--muted)', 'font-size': 10.5 });
      lbl.textContent = fmtNum(v, cfg.yFormat || cfg.format, cfg.currency);
      svg.appendChild(lbl);
    }

    const pts = items.map((d, i) => ({
      x: padL + (items.length === 1 ? cw / 2 : (i / (items.length - 1)) * cw),
      y: padT + ch - ((d.value - minV) / span) * ch,
      d
    }));

    const linePath = pts.map((p, i) => `${i === 0 ? 'M' : 'L'}${p.x.toFixed(1)},${p.y.toFixed(1)}`).join(' ');
    const areaPath = `${linePath} L${pts[pts.length - 1].x.toFixed(1)},${(padT + ch).toFixed(1)} L${pts[0].x.toFixed(1)},${(padT + ch).toFixed(1)} Z`;
    svg.appendChild(svgEl('path', { d: areaPath, fill: `url(#${gradId})` }));
    svg.appendChild(svgEl('path', { d: linePath, fill: 'none', stroke: col, 'stroke-width': 2.5, 'stroke-linejoin': 'round' }));

    const step = Math.max(1, Math.ceil(items.length / 12));
    pts.forEach((p, i) => {
      const c = svgEl('circle', { cx: p.x, cy: p.y, r: items.length > 24 ? 3 : 4, fill: col, stroke: 'var(--card)', 'stroke-width': 1.5, style: 'cursor:pointer' });
      c.addEventListener('mousemove', e => {
        c.setAttribute('r', '6');
        tip.show(e, `<strong>${p.d.label}</strong><br>${cfg.valueLabel || 'Value'}: ${fmtNum(p.d.value, cfg.format, cfg.currency)}<br><span style="color:#94a3b8">Records: ${p.d.count.toLocaleString()}</span>`);
      });
      c.addEventListener('mouseleave', () => { c.setAttribute('r', items.length > 24 ? '3' : '4'); tip.hide(); });
      svg.appendChild(c);

      if (i % step === 0 || i === pts.length - 1) {
        const t = svgEl('text', { x: p.x, y: padT + ch + 18, 'text-anchor': 'middle', fill: 'var(--muted)', 'font-size': 10 });
        t.textContent = shortLabel(p.d.label, 10);
        svg.appendChild(t);
      }
    });
    container.appendChild(svg);
  }

  function renderDonutChart(container, items, cfg, tip, accentColors) {
    container.innerHTML = '';
    if (!items.length) { container.appendChild(el('div', { class: 'empty-state' }, 'No data matches current filters.')); return; }
    const total = items.reduce((s, d) => s + Math.max(0, d.value), 0) || 1;
    const size = 210, cx = size / 2, cy = size / 2, r = 74, sw = 28;
    const circ = 2 * Math.PI * r;
    const svg = svgEl('svg', { viewBox: `0 0 ${size} ${size}`, class: 'donut-svg' });

    let offset = 0;
    const legend = el('div', { class: 'donut-legend' });
    items.forEach((d, i) => {
      const frac = Math.max(0, d.value) / total;
      const dash = frac * circ;
      const col = accentColors[i % accentColors.length];
      const seg = svgEl('circle', {
        cx, cy, r, fill: 'none', stroke: col, 'stroke-width': sw,
        'stroke-dasharray': `${dash} ${circ - dash}`,
        'stroke-dashoffset': -offset,
        transform: `rotate(-90 ${cx} ${cy})`,
        style: 'cursor:pointer; transition: stroke-width 0.12s;'
      });
      seg.addEventListener('mousemove', e => {
        seg.setAttribute('stroke-width', String(sw + 5));
        tip.show(e, `<strong>${d.label}</strong><br>${fmtNum(d.value, cfg.format, cfg.currency)} (${(frac * 100).toFixed(1)}%)<br><span style="color:#94a3b8">Records: ${d.count.toLocaleString()}</span>`);
      });
      seg.addEventListener('mouseleave', () => { seg.setAttribute('stroke-width', String(sw)); tip.hide(); });
      svg.appendChild(seg);
      offset += dash;

      legend.appendChild(el('div', { class: 'legend-item' }, [
        el('div', { class: 'legend-left' }, [
          el('span', { class: 'legend-dot', style: `background:${col}` }),
          el('span', { class: 'legend-name', title: d.label }, d.label)
        ]),
        el('span', { class: 'legend-val' }, `${(frac * 100).toFixed(1)}%`)
      ]));
    });

    const centerVal = svgEl('text', { x: cx, y: cy + 2, 'text-anchor': 'middle', fill: 'var(--text)', 'font-size': 17, 'font-weight': 800 });
    centerVal.textContent = fmtNum(total, cfg.format, cfg.currency);
    const centerLbl = svgEl('text', { x: cx, y: cy + 19, 'text-anchor': 'middle', fill: 'var(--muted)', 'font-size': 10.5, 'font-weight': 600 });
    centerLbl.textContent = cfg.centerLabel || 'TOTAL';
    svg.appendChild(centerVal);
    svg.appendChild(centerLbl);

    container.appendChild(el('div', { class: 'donut-wrap' }, [svg, legend]));
  }

  function applyTheme(theme) {
    document.body.setAttribute('data-theme', theme);
    try { localStorage.setItem('da_portfolio_theme', theme); } catch (e) {}
  }

  window.initThemeToggle = function (btnId) {
    let saved = 'dark';
    try { saved = localStorage.getItem('da_portfolio_theme') || 'dark'; } catch (e) {}
    applyTheme(saved);
    const btn = document.getElementById(btnId);
    if (!btn) return;
    const sync = () => {
      const isLight = document.body.getAttribute('data-theme') === 'light';
      btn.textContent = isLight ? 'Dark Mode' : 'Light Mode';
    };
    sync();
    btn.addEventListener('click', () => {
      const next = document.body.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
      applyTheme(next);
      sync();
    });
  };

  window.renderDashboard = function (CONFIG, RAW) {
    const tip = makeTooltip();
    const cols = RAW.cols;
    const rows = RAW.rows;
    const colMap = Object.fromEntries(cols.map((c, i) => [c, i]));
    const accentColors = CONFIG.palette || PALETTE;
    if (CONFIG.accent) {
      document.documentElement.style.setProperty('--accent', CONFIG.accent);
    }

    const filterState = {};
    const filterHost = document.getElementById('filters');
    const resetBtn = el('button', { class: 'btn', type: 'button' }, 'Reset Filters');

    (CONFIG.filters || []).forEach(f => {
      const idx = colMap[f.col];
      const uniq = Array.from(new Set(rows.map(r => r[idx]).filter(v => v !== null && v !== undefined && v !== '')));
      if (f.order) {
        const rk = new Map(f.order.map((k, i) => [String(k), i]));
        uniq.sort((a, b) => (rk.has(String(a)) ? rk.get(String(a)) : 999) - (rk.has(String(b)) ? rk.get(String(b)) : 999));
      } else {
        uniq.sort((a, b) => String(a).localeCompare(String(b), undefined, { numeric: true }));
      }
      filterState[f.col] = 'ALL';
      const sel = el('select', { id: 'flt_' + f.col }, [
        el('option', { value: 'ALL' }, `All ${f.label}`),
        ...uniq.map(u => el('option', { value: String(u) }, String(u)))
      ]);
      sel.addEventListener('change', () => { filterState[f.col] = sel.value; update(); });
      filterHost.appendChild(el('div', { class: 'filter-group' }, [el('label', {}, f.label), sel]));
    });

    const rowCountSpan = el('span', {});
    const exportBtn = el('button', { class: 'btn', type: 'button' }, 'Export Filtered CSV');
    filterHost.appendChild(el('div', { class: 'filter-meta' }, [rowCountSpan, resetBtn, exportBtn]));

    resetBtn.addEventListener('click', () => {
      Object.keys(filterState).forEach(k => {
        filterState[k] = 'ALL';
        const s = document.getElementById('flt_' + k);
        if (s) s.value = 'ALL';
      });
      update();
    });

    let currentFiltered = rows;
    exportBtn.addEventListener('click', () => {
      const esc = v => {
        const s = v == null ? '' : String(v);
        return /[",\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
      };
      const lines = [cols.map(esc).join(','), ...currentFiltered.map(r => r.map(esc).join(','))];
      const blob = new Blob([lines.join('\n')], { type: 'text/csv;charset=utf-8;' });
      const url = URL.createObjectURL(blob);
      const a = el('a', { href: url, download: `${CONFIG.slug}_filtered.csv` });
      document.body.appendChild(a);
      a.click();
      a.remove();
      URL.revokeObjectURL(url);
    });

    // Build chart containers
    const chartsHost = document.getElementById('charts');
    const chartBodies = (CONFIG.charts || []).map((c, idx) => {
      const body = el('div', { class: 'chart-body' });
      const card = el('div', { class: `chart-card ${c.span ? 'span-' + c.span : ''}` }, [
        el('div', { class: 'chart-header' }, [
          el('h3', { class: 'chart-title' }, c.title),
          el('span', { class: 'chart-sub' }, c.subtitle || '')
        ]),
        body
      ]);
      chartsHost.appendChild(card);
      return { cfg: c, body };
    });

    // Table state
    let tableSearch = '';
    let sortCol = CONFIG.defaultSort ? colMap[CONFIG.defaultSort.col] : 0;
    let sortDir = CONFIG.defaultSort && CONFIG.defaultSort.dir === 'asc' ? 1 : -1;
    const searchEl = document.getElementById('tableSearch');
    if (searchEl) searchEl.addEventListener('input', () => { tableSearch = searchEl.value.trim().toLowerCase(); renderTable(currentFiltered); });

    const tableCols = (CONFIG.tableCols || cols).filter(c => colMap[c] !== undefined);
    const theadRow = document.getElementById('tableHead');
    const tbody = document.getElementById('tableBody');
    const tableInfo = document.getElementById('tableInfo');

    tableCols.forEach(c => {
      const th = el('th', {}, c.replace(/_/g, ' '));
      th.addEventListener('click', () => {
        const idx = colMap[c];
        if (sortCol === idx) sortDir *= -1;
        else { sortCol = idx; sortDir = 1; }
        renderTable(currentFiltered);
      });
      theadRow.appendChild(th);
    });

    function renderTable(data) {
      let view = data;
      if (tableSearch) {
        view = data.filter(r => r.some(v => String(v).toLowerCase().includes(tableSearch)));
      }
      view = view.slice().sort((a, b) => {
        const av = a[sortCol], bv = b[sortCol];
        const an = Number(av), bn = Number(bv);
        if (!Number.isNaN(an) && !Number.isNaN(bn) && av !== '' && bv !== '') return (an - bn) * sortDir;
        return String(av).localeCompare(String(bv)) * sortDir;
      });
      const shown = view.slice(0, 60);
      tbody.innerHTML = '';
      shown.forEach(r => {
        const tr = el('tr', {}, tableCols.map(c => {
          const val = r[colMap[c]];
          return el('td', {}, val == null ? '' : String(val));
        }));
        tbody.appendChild(tr);
      });
      if (tableInfo) tableInfo.textContent = `Showing ${shown.length} of ${view.length.toLocaleString()} matching rows`;
    }

    function update() {
      currentFiltered = rows.filter(r => {
        for (const [col, val] of Object.entries(filterState)) {
          if (val !== 'ALL' && String(r[colMap[col]]) !== val) return false;
        }
        return true;
      });
      rowCountSpan.textContent = `${currentFiltered.length.toLocaleString()} / ${rows.length.toLocaleString()} rows`;

      const kpiHost = document.getElementById('kpis');
      kpiHost.innerHTML = '';
      (CONFIG.kpis || []).forEach((k, i) => {
        const val = aggValue(
          currentFiltered,
          k.col ? colMap[k.col] : -1,
          k.agg,
          k.numCol ? colMap[k.numCol] : -1,
          k.denCol ? colMap[k.denCol] : -1
        );
        kpiHost.appendChild(el('div', { class: 'kpi-card', style: `--kpi-color:${k.color || accentColors[i % accentColors.length]}` }, [
          el('div', { class: 'kpi-label' }, k.label),
          el('div', { class: 'kpi-value' }, fmtNum(val, k.format, k.currency)),
          el('div', { class: 'kpi-sub' }, k.sub || '')
        ]));
      });

      chartBodies.forEach(({ cfg, body }) => {
        const items = groupAggregate(currentFiltered, cfg, colMap);
        if (cfg.type === 'bar') renderBarChart(body, items, cfg, tip, accentColors);
        else if (cfg.type === 'hbar') renderHBarChart(body, items, cfg, tip, accentColors);
        else if (cfg.type === 'line') renderLineChart(body, items, cfg, tip, accentColors);
        else if (cfg.type === 'donut') renderDonutChart(body, items, cfg, tip, accentColors);
      });

      renderTable(currentFiltered);
    }

    // Insights
    const insHost = document.getElementById('insights');
    if (insHost && CONFIG.insights && CONFIG.insights.length) {
      CONFIG.insights.forEach(txt => insHost.appendChild(el('li', {}, txt)));
    }

    update();
  };
})();
