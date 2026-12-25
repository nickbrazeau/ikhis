#!/usr/bin/env python3
"""Build a self-contained HTML figure of the pilot's link table.

Usage: python3 -I make_links_chart.py PILOT_DIR OUT_HTML

Reads PILOT_DIR/data/observations.csv, PILOT_DIR/data/links.csv (written by tools/pilot_summary.R from the entries'
link tables) and the id/title lines of each entry's front matter. Writes one HTML
file with no external resources: a tile matrix (one tile per link, placed by entry
and finding, labelled with the kind of evidence, shaded by certainty), a hover and
focus tooltip, and a table view of the same counts.

Colours come from the viewer's theme variables (--background, --foreground,
--muted-foreground, --chart-1, --popover, --ring) when the page is shown inside an
app that sets them. Opened on its own in a browser, the page falls back to a light
and a dark set of the same values and shows its title as a heading. Add --probe to
log the resolved colours to the console, or --standalone to force the fallback.
"""
import csv
import glob
import html as htmllib
import json
import os
import sys

FINDING_COLUMNS = [
    ("supports", "Supports"),
    ("inconclusive", "Inconclusive"),
    ("against", "Against"),
    ("never", "No result"),
]
KIND_ORDER = ["L4r", "L4m", "L3", "L2", "L1"]


def front_matter(path):
    out = {}
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    if not lines or lines[0].strip() != "---":
        return out
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" in line:
            key, value = line.split(":", 1)
            out[key.strip()] = value.strip()
    return out


def main():
    pilot, out_path = sys.argv[1], sys.argv[2]
    titles = {}
    for path in sorted(glob.glob(os.path.join(pilot, "entries", "P*.md"))):
        fm = front_matter(path)
        if fm.get("id"):
            titles[fm["id"]] = fm.get("title", "")
    with open(os.path.join(pilot, "data", "links.csv"), encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    with open(os.path.join(pilot, "data", "observations.csv"), encoding="utf-8") as fh:
        arms = {r["obs_id"]: r["arm"] for r in csv.DictReader(fh)}
    groups = {("HOST", "PATHOGEN"): "Both arms", ("HOST",): "HOST only",
              ("PATHOGEN",): "PATHOGEN only", (): "Neither arm"}
    links = []
    for r in rows:
        cited = {arms[k.strip()] for k in r["Records"].split(";") if k.strip()}
        group = groups[tuple(sorted(cited - {"CONTEXT"}))]
        finding = r["Finding"].strip().lower()
        column = finding if finding in ("supports", "inconclusive", "against") else "never"
        if finding not in ("supports", "inconclusive", "against", "not reported", "not tested"):
            raise SystemExit("unexpected finding: " + r["Finding"])
        kind = r["Kind"].strip()
        if kind not in KIND_ORDER:
            raise SystemExit("unexpected kind: " + kind)
        certainty = r["Certainty"].strip().split()[0].lower().rstrip(".,;")
        if certainty not in ("high", "moderate", "low"):
            raise SystemExit("unexpected certainty: " + r["Certainty"])
        links.append({
            "entry": r["Entry"].strip(),
            "link": r["Link"].strip(),
            "kind": kind,
            "finding": finding,
            "column": column,
            "certainty": certainty,
            "host": r["Host measurement"].strip(),
            "event": r["Clinical event"].strip(),
            "family": r["Study family"].strip(),
            "records": r["Records"].strip(),
            "group": group,
            "review": r["Review"].strip(),
        })
    entries = sorted({l["entry"] for l in links})
    data = {
        "entries": [{"id": e, "title": titles.get(e, "")} for e in entries],
        "columns": [{"key": k, "label": lab} for k, lab in FINDING_COLUMNS],
        "kindOrder": KIND_ORDER,
        "groups": list(groups.values()),
        "links": links,
    }
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    probe = "--probe" in sys.argv[3:]
    n = len(links)
    by = {k: sum(1 for l in links if l["column"] == k) for k, _ in FINDING_COLUMNS}
    title = "Machine review found support for %d of %d proposed links" % (by["supports"], n)
    html = (TEMPLATE.replace("__DATA__", payload)
            .replace("__NENTRY__", str(len(entries)))
            .replace("__PROBE__", "true" if probe else "false")
            .replace("__FORCE_STANDALONE__", "true" if "--standalone" in sys.argv[3:] else "false")
            .replace("__TITLE__", htmllib.escape(title))
            .replace("__LOWMIX_LIGHT__", "24")
            .replace("__LOWMIX_DARK__", "36"))
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(html)
    print("links:", n, by)
    print("title:", title)
    print("wrote", out_path)


TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>IKHIS pilot: links between host measurements and clinical events</title>
<style>
  /* Opened on its own (no theme variables from a host app), the page supplies them. */
  html.standalone {
    --background: #fcfcfc; --foreground: #27272a; --muted-foreground: #585862; --chart-1: #1b4ed8;
    --popover: #ffffff; --popover-foreground: #27272a; --primary-foreground: #ffffff; --ring: #1b4ed8;
    background: var(--background);
  }
  @media (prefers-color-scheme: dark) {
    html.standalone {
      --background: #0a0a0a; --foreground: #f5f5f5; --muted-foreground: #b3b3be; --chart-1: #346bf1;
      --popover: #111111; --popover-foreground: #f5f5f5; --ring: #346bf1;
    }
  }
  html.standalone body { max-width: 760px; margin: 28px auto; padding: 0 16px; font-family: system-ui, -apple-system, "Segoe UI", sans-serif; }
  h1.title { font-size: 18px; line-height: 1.3; font-weight: 600; margin: 0 0 6px; }
  /* Chrome and ink come from the viewer's theme variables. The tile ramp is one hue
     (the theme's first chart colour) stepped against the theme background, so the
     more certain tile stands further from the surface in light and in dark mode. */
  .viz {
    --ink: var(--foreground);
    --ink-2: color-mix(in oklab, var(--muted-foreground) 78%, var(--foreground));
    --line: color-mix(in oklab, var(--foreground) 12%, var(--background));
    --line-strong: color-mix(in oklab, var(--foreground) 28%, var(--background));
    --low-mix: __LOWMIX_LIGHT__%;
    --tile-low: color-mix(in oklab, var(--chart-1) var(--low-mix), var(--background));
    --tile-low-ink: var(--foreground);
    --tile-mod: color-mix(in oklab, var(--chart-1) 48%, var(--foreground));
    --tile-mod-ink: var(--background);
    --tile-high: color-mix(in oklab, var(--chart-1) 62%, var(--foreground));
    --tile-high-ink: var(--background);
    --tile-none-ink: var(--foreground);
    position: relative;
    color: var(--ink);
    font-size: 14px;
    line-height: 1.4;
  }
  /* Keep low-certainty labels legible on dark surfaces. */
  @media (prefers-color-scheme: dark) { .viz { --low-mix: __LOWMIX_DARK__%; } }
  .sub { color: var(--ink-2); margin: 0; font-size: 13px; }
  .filters { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin: 10px 0 0; }
  .filters label, .filters output { color: var(--ink-2); font-size: 12px; }
  .filters button { margin-left: auto; }
  .filters select { background: var(--background); }
  button.toggle, select.toggle {
    font: inherit; font-size: 12px; color: var(--ink);
    background: transparent; border: 1px solid var(--line-strong); border-radius: 6px;
    padding: 4px 10px; cursor: pointer; white-space: nowrap;
  }
  .toggle:focus-visible, .tile:focus-visible { outline: 2px solid var(--ring); outline-offset: 2px; }
  .legend { display: flex; flex-wrap: wrap; gap: 6px 18px; margin: 12px 0 4px; font-size: 12px; color: var(--ink-2); }
  .legend span.key { display: inline-flex; align-items: center; gap: 6px; }
  .swatch { box-sizing: border-box; width: 14px; height: 14px; border-radius: 3px; display: inline-block; forced-color-adjust: none; }
  .scroll { overflow-x: auto; }
  .matrix { display: grid; grid-template-columns: minmax(150px, 1.3fr) repeat(4, minmax(122px, 1fr)); column-gap: 12px; margin-top: 6px; min-width: 690px; }
  .matrix > div { padding: 9px 0; border-top: 1px solid var(--line); min-width: 0; }
  .matrix > div.colhead { border-top: 0; padding: 4px 0 7px; font-size: 12px; color: var(--ink-2); }
  .colhead b { color: var(--ink); font-weight: 600; }
  .colhead .n { font-variant-numeric: tabular-nums; }
  .rowhead .id { font-weight: 600; }
  .rowhead .t { display: block; color: var(--ink-2); font-size: 12px; }
  .cell { display: flex; flex-wrap: wrap; gap: 2px; align-content: flex-start; }
  .tile {
    box-sizing: border-box; width: 38px; height: 24px; border-radius: 4px; border: 0;
    display: inline-flex; align-items: center; justify-content: center;
    font: inherit; font-size: 11.5px; font-weight: 600; letter-spacing: 0.01em; cursor: default; padding: 0;
    forced-color-adjust: none;
  }
  .tile.low, .swatch.low { background: var(--tile-low); color: var(--tile-low-ink); }
  .tile.moderate, .swatch.moderate { background: var(--tile-mod); color: var(--tile-mod-ink); font-weight: 800; }
  .tile.high, .swatch.high { background: var(--tile-high); color: var(--tile-high-ink); }
  /* A link nobody analysed is a hollow tile: the difference from a filled tile does not rest on colour. */
  .tile.none, .swatch.none { background: transparent; color: var(--tile-none-ink); border: 1.5px dashed var(--ink-2); }
  .tile:hover, .tile:focus { box-shadow: 0 0 0 2px var(--background), 0 0 0 3.5px var(--ink); }
  .empty { color: var(--ink-2); font-size: 12px; line-height: 24px; }
  .kinds { margin: 12px 0 0; padding-top: 10px; border-top: 1px solid var(--line); color: var(--ink-2); font-size: 12px; }
  .kinds b { color: var(--ink); font-weight: 600; }
  .note { margin: 6px 0 0; color: var(--ink-2); font-size: 12px; }
  .tip {
    position: absolute; z-index: 5; max-width: 330px; pointer-events: none;
    background: var(--popover); color: var(--popover-foreground);
    border: 1px solid var(--line-strong); border-radius: 6px; padding: 8px 10px; font-size: 12px;
    box-shadow: 0 4px 14px rgba(0,0,0,0.16); display: none;
  }
  .tip .v { font-weight: 600; display: block; margin-bottom: 3px; }
  .tip .review { display: block; border-top: 1px solid var(--line); padding-top: 5px; margin-top: 6px; }
  .tip .s { color: var(--ink-2); display: block; margin-top: 3px; }
  .tip { box-sizing: border-box; max-width: min(340px, 100%); overflow-wrap: anywhere; }
  @media (max-width: 725px) {
    .matrix { min-width: 0; grid-template-columns: repeat(4, minmax(0, 1fr)); column-gap: 6px; }
    .matrix > .rowhead { grid-column: 1 / -1; display: flex; gap: 8px; align-items: baseline; padding-bottom: 4px; }
    .matrix > .cell { border-top: 0; padding-top: 4px; }
    .matrix > .colhead:first-child { display: none; }
    .matrix > .colhead { font-size: 11px; overflow-wrap: anywhere; }
    .colhead .n { display: block; }
    .tile { width: calc(50% - 2px); max-width: 42px; min-height: 28px; }
    .filters output { order: 1; flex-basis: 100%; }
  }
  table.view { border-collapse: collapse; width: 100%; min-width: 620px; margin-top: 10px; font-size: 13px; }
  table.view th, table.view td { border-top: 1px solid var(--line); padding: 6px 8px; text-align: right; font-variant-numeric: tabular-nums; }
  table.view th:first-child, table.view td:first-child { text-align: left; }
  table.view thead th { border-top: 0; color: var(--ink-2); font-weight: 600; }
  table.view tfoot td { font-weight: 600; border-top: 1px solid var(--line-strong); }
  [hidden] { display: none !important; }
</style>
</head>
<body>
<div class="viz" id="fig">
  <h1 class="title" id="title" aria-live="polite">__TITLE__</h1>
  <p class="sub">__NENTRY__ reviewed entries. Each tile links a host measurement to a clinical event. Select a tile for sources and review questions.</p>
  <div class="filters">
    <label for="scope">Citations</label>
    <select id="scope" class="toggle"><option value="">All links</option></select>
    <output for="scope" id="counts" aria-live="polite"></output>
    <button class="toggle" id="toggle" type="button" aria-pressed="false">Show as table</button>
  </div>
  <div id="chart">
    <div class="legend" id="legend"></div>
    <div class="scroll"><div class="matrix" id="matrix" role="group" aria-label="Links by entry and finding"></div></div>
    <p class="kinds"><b>L1</b> separate populations · <b>L2</b> one study family, group level · <b>L3</b> same people, measurement before the event · <b>L4m</b> mediation or correlate model · <b>L4r</b> an intervention that restores or removes the function</p>
  </div>
  <div id="tableview" class="scroll" hidden></div>
  <p class="note"><span id="missing"></span> Citations refer to the records listed for a link. They do not establish shared participants or causation. Ratings await human review. P06 was assessed separately.</p>
  <div class="tip" id="tip" role="status"></div>
</div>
<script>
(function () {
  var DATA = __DATA__;
  var PROBE = __PROBE__;
  // Supply fallback colours outside a host app.
  if (__FORCE_STANDALONE__ || !getComputedStyle(document.getElementById('fig')).getPropertyValue('--background').trim()) {
    document.documentElement.classList.add('standalone');
  }
  var cols = DATA.columns, entries = DATA.entries;
  var scope = document.getElementById('scope');
  var tv = document.getElementById('tableview'), matrix = document.getElementById('matrix');
  var tip = document.getElementById('tip'), fig = document.getElementById('fig');
  var legend = document.getElementById('legend');
  function hideTip() { tip.style.display = 'none'; }
  var kindRank = {}; DATA.kindOrder.forEach(function (k, i) { kindRank[k] = i; });
  var certRank = { high: 0, moderate: 1, low: 2 };
  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined) n.textContent = text;
    return n;
  }
  DATA.groups.forEach(function (group) {
    var num = DATA.links.filter(function (l) { return l.group === group; }).length;
    if (num) scope.add(new Option(group + ' (' + num + ')', group));
  });
  function render() {
    hideTip();
    [tv, legend, matrix].forEach(function (node) { node.replaceChildren(); });
    var links = DATA.links.filter(function (l) { return !scope.value || l.group === scope.value; });
    function count(pred) { return links.filter(pred).length; }
    var total = links.length;
    var supported = count(function (l) { return l.column === 'supports'; });
    var both = count(function (l) { return l.group === 'Both arms' && l.column === 'supports'; });
    document.getElementById('title').textContent = scope.value ?
      scope.value + ' · ' + supported + ' of ' + total + ' links rated as supported' : '__TITLE__';
    document.getElementById('counts').textContent = scope.value ?
      'Showing ' + total + ' of ' + DATA.links.length + ' links' :
      both + ' of ' + supported + ' supported links cite both arms';
    var nr = count(function (l) { return l.finding === 'not reported'; });
    var nt = count(function (l) { return l.finding === 'not tested'; });
    document.getElementById('missing').textContent = nr + nt ?
      'No result includes ' + nr + ' marked “not reported” and ' + nt + ' marked “not tested”.' : '';

    // Legend for the selected records.
    var present = {}; links.forEach(function (l) { if (l.column !== 'never') present[l.certainty] = true; });
    [['low', 'Low certainty'], ['moderate', 'Moderate certainty'], ['high', 'High certainty']].forEach(function (p) {
      if (!present[p[0]]) return;
      var k = el('span', 'key'); k.appendChild(el('span', 'swatch ' + p[0])); k.appendChild(el('span', null, p[1])); legend.appendChild(k);
    });
    if (nr + nt) {
      var k = el('span', 'key'); k.appendChild(el('span', 'swatch none')); k.appendChild(el('span', null, 'Unreported or untested')); legend.appendChild(k);
    }

    // Matrix.
    matrix.appendChild(el('div', 'colhead', ''));
    cols.forEach(function (c) {
      var h = el('div', 'colhead');
      h.appendChild(el('b', null, c.label));
      h.appendChild(el('span', 'n', ' · ' + count(function (l) { return l.column === c.key; })));
      matrix.appendChild(h);
    });
    function showTip(target, l) {
      tip.textContent = '';
      tip.appendChild(el('span', 'v', l.entry + ' link ' + l.link + ' · ' + l.kind + ' · ' + l.finding +
        (l.column === 'never' ? '' : ' · ' + l.certainty + ' certainty')));
      tip.appendChild(el('span', null, l.host + ' → ' + l.event));
      tip.appendChild(el('span', 's', l.family === 'None' ? 'No study identified' : l.family));
      tip.appendChild(el('span', 's', l.group + ' · ' + (l.records || 'No observation cited')));
      if (l.review) tip.appendChild(el('span', 'review', l.review));
      tip.style.display = 'block';
      var fr = fig.getBoundingClientRect(), tr = target.getBoundingClientRect();
      var left = tr.left - fr.left, top = tr.bottom - fr.top + 6;
      var maxLeft = fr.width - tip.offsetWidth - 4;
      if (left > maxLeft) left = Math.max(0, maxLeft);
      if (left < 0) left = 0;
      if (top + tip.offsetHeight > fr.height - 2) top = tr.top - fr.top - tip.offsetHeight - 6;
      if (top < 0) top = 0;
      tip.style.left = left + 'px'; tip.style.top = top + 'px';
    }
    entries.forEach(function (e) {
      var rh = el('div', 'rowhead');
      rh.appendChild(el('span', 'id', e.id));
      rh.appendChild(el('span', 't', e.title));
      matrix.appendChild(rh);
      cols.forEach(function (c) {
        var cell = el('div', 'cell');
        var here = links.filter(function (l) { return l.entry === e.id && l.column === c.key; });
        here.sort(function (a, b) {
          return (kindRank[a.kind] - kindRank[b.kind]) || (certRank[a.certainty] - certRank[b.certainty]) || (Number(a.link) - Number(b.link));
        });
        if (!here.length) cell.appendChild(el('span', 'empty', 'none'));
        here.forEach(function (l) {
          var t = el('button', 'tile ' + (c.key === 'never' ? 'none' : l.certainty), l.kind);
          t.type = 'button';
          t.setAttribute('aria-label', e.id + ' link ' + l.link + ', ' + l.kind + ', ' + l.finding +
            (c.key === 'never' ? '' : ', ' + l.certainty + ' certainty') + ', ' + l.host + ' to ' + l.event + ', ' + l.group + ', ' + l.family + ', ' + (l.records || 'no citations') + '. ' + l.review);
          t.addEventListener('pointerenter', function () { showTip(t, l); });
          t.addEventListener('click', function () { t.focus(); showTip(t, l); });
          t.addEventListener('keydown', function (e) { if (e.key === 'Escape') hideTip(); });
          t.addEventListener('pointerleave', hideTip);
          t.addEventListener('focus', function () { showTip(t, l); });
          t.addEventListener('blur', hideTip);
          cell.appendChild(t);
        });
        matrix.appendChild(cell);
      });
    });

    // Table view: the same counts as plain numbers.
    var table = el('table', 'view'), thead = el('thead'), tbody = el('tbody'), tfoot = el('tfoot');
    var hr = el('tr'); hr.appendChild(el('th', null, 'Entry'));
    cols.forEach(function (c) { hr.appendChild(el('th', null, c.label)); });
    hr.appendChild(el('th', null, 'Links')); hr.appendChild(el('th', null, 'Highest kind supported'));
    thead.appendChild(hr);
    entries.forEach(function (e) {
      var tr = el('tr'); tr.appendChild(el('td', null, e.id + ' · ' + e.title));
      cols.forEach(function (c) { tr.appendChild(el('td', null, String(count(function (l) { return l.entry === e.id && l.column === c.key; })))); });
      tr.appendChild(el('td', null, String(count(function (l) { return l.entry === e.id; }))));
      var sup = links.filter(function (l) { return l.entry === e.id && l.column === 'supports'; });
      sup.sort(function (a, b) { return (kindRank[a.kind] - kindRank[b.kind]) || (certRank[a.certainty] - certRank[b.certainty]); });
      tr.appendChild(el('td', null, sup.length ? sup[0].kind + ', ' + sup[0].certainty : 'none'));
      tbody.appendChild(tr);
    });
    var fr = el('tr'); fr.appendChild(el('td', null, 'All'));
    cols.forEach(function (c) { fr.appendChild(el('td', null, String(count(function (l) { return l.column === c.key; })))); });
    fr.appendChild(el('td', null, String(total))); fr.appendChild(el('td', null, ''));
    tfoot.appendChild(fr);
    table.appendChild(thead); table.appendChild(tbody); table.appendChild(tfoot); tv.appendChild(table);

  }
  scope.addEventListener('change', render);
  render();
  var toggle = document.getElementById('toggle'), chart = document.getElementById('chart');
  toggle.addEventListener('click', function () {
    var showTable = tv.hidden;
    tv.hidden = !showTable; chart.hidden = showTable;
    toggle.textContent = showTable ? 'Show as chart' : 'Show as table';
    toggle.setAttribute('aria-pressed', String(showTable));
    hideTip();
  });

  if (PROBE) {
    // Report the colours the theme resolves to, as hex, so the ramp can be validated.
    var cv = document.createElement('canvas'); cv.width = cv.height = 1;
    var ctx = cv.getContext('2d', { willReadFrequently: true });
    function hex(cssColor) {
      ctx.clearRect(0, 0, 1, 1); ctx.fillStyle = '#000'; ctx.fillStyle = cssColor; ctx.fillRect(0, 0, 1, 1);
      var d = ctx.getImageData(0, 0, 1, 1).data;
      return '#' + [d[0], d[1], d[2]].map(function (v) { return ('0' + v.toString(16)).slice(-2); }).join('');
    }
    var out = {};
    ['low', 'moderate', 'high', 'none'].forEach(function (k) {
      var s = el('span', 'tile ' + k, 'x'); fig.appendChild(s);
      var g = getComputedStyle(s);
      out[k] = (k === 'none' ? 'outline ' + hex(g.borderTopColor) : hex(g.backgroundColor)) + ' ink ' + hex(g.color);
      fig.removeChild(s);
    });
    var g2 = getComputedStyle(fig);
    out.ink = hex(g2.color);
    var b = el('span'); b.style.color = 'var(--background)'; fig.appendChild(b); out.background = hex(getComputedStyle(b).color); fig.removeChild(b);
    var m = el('span'); m.style.color = 'var(--ink-2)'; fig.appendChild(m); out.ink2 = hex(getComputedStyle(m).color); fig.removeChild(m);
    var ln = el('span'); ln.style.color = 'var(--line)'; fig.appendChild(ln); out.line = hex(getComputedStyle(ln).color); fig.removeChild(ln);
    console.log('PROBE ' + JSON.stringify(out));
  }
})();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
