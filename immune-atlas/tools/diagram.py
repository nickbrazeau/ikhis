"""Render the same authored topology as scalable vector art and a navigable map.

Map coordinates are fixed, so a reader can find a region again after zooming.
The illustrated overview and the wall chart share a coordinate system.
"""
from collections import Counter
from math import hypot, atan2, degrees
from html import escape

from immune_network import BIOLOGY
import experiments
import landmarks
from map_layout import W, H, HEIGHT, WIDTH, left, positions, layout, unit

SANS = "Arial, Helvetica, sans-serif"
SERIF = "Georgia, Times New Roman, serif"
PAPER, INK, SUB = "#fbfbf8", "#172f38", "#4a626b"
RULE = "#cfdbd9"
STYLES = {
    "action": ("", "Action"),
    "restraint": ("", "Restraint"),
    "context": ("", "Structure or context"),
    "observation": ("6 5", "Study comparison"),
}


def num(x):
    return f"{x:.2f}".rstrip("0").rstrip(".") if x else "0"


def word(x, y, label, size, fill=INK, bold=False, serif=False, align="middle", **attr):
    a = " ".join(f'{k.replace("_", "-")}="{v}"' for k, v in attr.items())
    return (f'<text x="{num(x)}" y="{num(y)}" text-anchor="{align}" font-size="{size}" '
            f'font-family="{SERIF if serif else SANS}" font-weight="{700 if bold else 400}" '
            f'fill="{fill}" {a}>{escape(label)}</text>')


def box(x, y, w, h, fill, radius=0, extra=""):
    return (f'<rect x="{num(x)}" y="{num(y)}" width="{num(w)}" height="{num(h)}" '
            f'rx="{num(radius)}" fill="{fill}" {extra}/>')


def stamp(key, x, y, scale=1):
    return (f'<use xlink:href="#art-{key}" transform="translate({num(x)} {num(y)}) '
            f'scale({num(scale)}) translate(-82 -63)" pointer-events="none"/>')


def tint(color, strength):
    return "#" + "".join(f"{round(int(color[i:i+2],16)*strength + 255*(1-strength)):02x}"
                         for i in (1, 3, 5))


def start_svg(w, h, title, desc, frame=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{w}" height="{h}" viewBox="0 0 {w} {h}" {frame}>'
            f'<title>{escape(title)}</title><desc>{escape(desc)}</desc>'
            f'<defs>{landmarks.symbols()}</defs>')


def head(kind, x, y, angle, color, scale=1):
    if kind == "restraint":
        d = '<path d="M0 -7V7" stroke-width="3"/>'
    elif kind == "context":
        d = '<circle r="3.5" fill="#fff" stroke-width="1.7"/>'
    elif kind == "observation":
        d = '<rect x="-3" y="-3" width="6" height="6" rx="1" stroke-width="1.5" fill="#fff"/>'
    else:
        d = '<path d="M-9 -5L0 0L-9 5" stroke-width="2.2"/>'
    return (f'<g transform="translate({num(x)} {num(y)}) rotate({num(angle)}) scale({scale})" '
            f'fill="none" stroke="{color}" stroke-linejoin="round" stroke-linecap="round">{d}</g>')


def indexes(net):
    regions = {r["id"]: r for r in net["regions"]}
    nodes = {r["id"]: r for r in net["nodes"]}
    links = {(l["source"], l["target"]): l for l in net["links"]}
    return regions, nodes, links


def overview(net):
    """Summarize inter-region biology using only links that have detailed counterparts."""
    regions, nodes, links = indexes(net)
    centers = {k: (left(r)/4 + W/8, H/4 * r["row"] + H/8-20) for k, r in regions.items()}
    items = []
    for e in net["overview"]:
        a, b = e["source"], e["target"]
        data = links[a, b]
        ra, rb = nodes[a]["family"], nodes[b]["family"]
        x, y = centers[ra]
        u, v = centers[rb]
        dx, dy = (u-x) / (W/4), (v-y) / (H/4)
        color = "#" + regions[ra]["color"]
        if not dy:
            sx, sy, tx, ty = x + dx*87, y+4, u - dx*87, v+4
            lx, ly, angle = (sx+tx)/2, sy-11, 0 if dx > 0 else 180
            d = f"M{sx},{sy}H{tx}"
        elif not dx:
            sx, sy = x, y+(111 if dy > 0 else -68)
            tx, ty = u, v+(-68 if dy > 0 else 111)
            lx, ly, angle = sx, (sy + ty) / 2 + 5, 90 * dy
            d = f"M{sx},{sy}V{ty}"
        else:
            # Start below the upper caption, end above the lower illustration.
            # Offset paired diagonals where two routes share an illustration.
            side = 1 if dx > 0 else -1
            sx, sy = x + side*43, y+(111 if dy > 0 else -62)
            tx, ty = u - side*43, v+(-62 if dy > 0 else 111)
            lx, ly = (sx+tx)/2, (sy+ty)/2 + 5
            angle = degrees(atan2(ty-sy, tx-sx))
            d = f"M{sx},{sy}L{tx},{ty}"
        width = text_width(e["label"], 15, True) + 21
        link = (f'<path class="track" d="{d}" stroke="{color}" stroke-width="1.9" fill="none"/>'
                + head(data["kind"], tx, ty, angle, color))
        if dy:
            link += box(lx-width/2, ly-16, width, 23, PAPER, 7)
        link += word(lx, ly, e["label"], 15, color, True)
        items.append(f'<g data-link="{a}~{b}" class="m-arc">'
                     f'<title>{escape(data["explanation"])}</title>'
                     f'<path d="{d}" stroke="transparent" stroke-width="28" fill="none"/>'
                     f'{link}</g>')
    for k, r in regions.items():
        x, y = centers[k]
        color = "#" + r["color"]
        graphic = (box(x-102, y-62, 204, 166, "transparent", 24)
                   + stamp(k, x, y, 1.03)
                   + word(x, y+79, r["title"], 22 if len(r["title"]) > 21 else 24, INK, True, True)
                   + word(x, y+100, r["examples"], 15.5, SUB))
        items.append(f'<g data-region="{k}" class="m-area">{graphic}</g>')
    return '<g class="overview" transform="scale(4)">' + "".join(items) + '</g>'


def overview_sheet(data):
    """A portable, readable first view for the repository and small displays."""
    return (start_svg(WIDTH//4, HEIGHT//4, "Families of human immunity",
                      "Selected links across the regions of the human immune network.")
            + box(0, 0, WIDTH//4, HEIGHT//4, PAPER)
            + '<g transform="scale(.25)">' + overview(data["network"]) + '</g></svg>\n')


def text_width(s, size, bold=False):
    """Conservative, platform-independent text bounds for label placement."""
    w = 0
    for c in s:
        if c in ".,:;'|! liIj": w += .30
        elif c in "MW@%": w += .94
        elif c in "mw&": w += .84
        elif c in "rfst-/()": w += .42
        elif c.isupper(): w += .73
        else: w += .595
    return w * size * (1.04 if bold else 1)


def caption_width(row, marker):
    return text_width(row["verb"], 14) + (15 if marker in ("Input varied", "Response measured") else 0)


def badge(marker, x, y, scale=1):
    # Shape as well as color distinguishes the two roles in a monochrome print.
    if marker == "Input varied":
        content = '<path d="M0 -6L6 0 0 6 -6 0Z" fill="#036860"/>'
    elif marker == "Response measured":
        content = '<circle r="4.5" fill="#fff" stroke="#13645f" stroke-width="2"/>'
    else:
        return ""
    return f'<g transform="translate({num(x)} {num(y)}) scale({num(scale)})">{content}</g>'


# Keep the vertical lanes outside each heading open for cross-family
# connections. The full-width heading and its hit area share one inset.
HEADER_INSET = 540


def geometry(net):
    regions, nodes, links = indexes(net)
    centers = positions(regions, nodes)
    headers = [(left(r)+HEADER_INSET, r["row"]*H+37, left(r)+W-HEADER_INSET, r["row"]*H+135)
               for r in regions.values()]
    markers = experiments.markers(net)
    pairs = tuple((k, round(caption_width(row, markers.get(k)))) for k, row in links.items())
    return centers, layout(tuple(centers.items()), tuple(headers), pairs)


def shaft(points):
    """Keep the horizontal text lanes while rounding bends in long connections."""
    d = f"M{points[0][0]} {points[0][1]}"
    for i in range(1, len(points)-1):
        a, p, b = points[i-1:i+2]
        x, y = p
        r = min(16, hypot(x-a[0], y-a[1])*.44, hypot(b[0]-x, b[1]-y)*.44)
        ax, ay = unit(p, a)
        bx, by = unit(p, b)
        d += f"L{num(x+r*ax)} {num(y+r*ay)}Q{x} {y} {num(x+r*bx)} {num(y+r*by)}"
    return d + f"L{points[-1][0]} {points[-1][1]}"


def symbol(kind, x, y, color, scale=1):
    p = landmarks.path
    d = landmarks.dot
    if kind == "cell":
        s = (d(0, 0, 10, tint(color,.13), color, 1.75)
             + d(-2, 1, 4.5, color) + d(4, -4, 1.4, color))
    elif kind == "site":
        s = p("M-11 -5L0 -11L11 -5L0 1Z", tint(color,.22), color, 1.65)
        s += p("M-11 0L0 6L11 0M-11 5L0 11L11 5", "none", color, 1.75)
    elif kind == "function":
        s = box(-12, -9, 24, 18, color, 4)
        s += p("M-6 -5L-1 0L-6 5M0 -5L5 0L0 5", "none", "#fff", 1.8)
    else:
        s = p("M-6 6L0 -7L7 5", "none", color, 2)
        s += d(0, -7, 4, color) + d(-7, 6, 3.7, color) + d(7, 5, 3.7, tint(color,.23), color)
    return f'<g transform="translate({num(x)} {num(y)}) scale({scale})" stroke-linejoin="round" stroke-linecap="round">{s}</g>'


def wrap(label, width, size):
    if text_width(label, size, True) <= width:
        return [label]
    choices = []
    for i, ch in enumerate(label):
        if ch in "- ":
            a, b = label[:i+1].rstrip(), label[i+1:]
            choices.append((max(text_width(v, size, True) for v in [a, b]), a, b))
    if not choices:
        return [label]
    _, a, b = min(choices)
    return [a, b]


def shape(n, x, y, kind, color, title):
    """The icon marks the type, the ink color identifies the region."""
    activity = kind == "function"
    size = 16
    lines = wrap(n["name"], 119, size)
    width = max(text_width(s, size, True) for s in lines)
    size = round(min(size, size*120/width), 2)
    start = x-42
    if not activity:
        start = x - min(120, width)/2 + 15
    txt = "".join(word(start, y+5+(j-.5*(len(lines)-1))*18, line, size,
                       "#ffffff" if activity else INK, True, align="start")
                  for j, line in enumerate(lines))
    plate = box(x-78, y-27, 156, 54, color if activity else "#ffffff", 12,
                'class="tile" stroke="' + (color if activity else tint(color,.35)) + '" stroke-width="1.45"')
    mark = (landmarks.path(f"M{x-66} {y-5}l5 5l-5 5M{x-60} {y-5}l5 5l-5 5",
                           "none", "#fff", 1.8) if activity else symbol(kind, start-17, y, color))
    return (f'<g data-concept="{n["id"]}" class="m-node" stroke-linejoin="round">'
            + f'<title>{escape(title)}</title>' + plate + mark + txt + '</g>')


def detail(data):
    net = data["network"]
    regions, nodes, links = indexes(net)
    terms = {t["id"]: t for t in data["terms"]}
    centers, routes = geometry(net)
    matches = experiments.by_link(net)
    markers = experiments.markers(net)
    selections = Counter(x["family"] for x in net["experiments"])
    counts = Counter(e["family"] for e in data["entries"])
    groups, lines, captions, symbols = [], [], [], []
    for k, r in regions.items():
        x, y = left(r), r["row"]*H
        color = "#"+r["color"]
        desc = next(f["capability"] for f in data["families"] if f["id"] == k)
        h = box(x+HEADER_INSET, y+43, W-2*HEADER_INSET, 88, "transparent", 16)
        h += stamp(k, x+HEADER_INSET+60, y+86, .82)
        h += word(x+HEADER_INSET+126, y+86, r["title"], 39, color, True, True, "start")
        h += word(x+HEADER_INSET+127, y+118, desc, min(21, 701*21/text_width(desc, 21)), SUB, align="start")
        h += word(x+W-HEADER_INSET-40, y+82, f'{k}   /   {selections[k]} EXPERIMENTS   /   {counts[k]} QUESTIONS', 16,
                  color, True, align="end", letter_spacing=1)
        h += word(x+W-HEADER_INSET-40, y+113, r["examples"], 19, SUB, align="end")
        groups.append(f'<g data-region="{k}" class="m-header">{h}</g>')
    for (a, b), row in links.items():
        source, target = nodes[a]["family"], nodes[b]["family"]
        cross, kind = source != target, row["kind"]
        color = "#"+regions[source]["color"]
        stroke = color if cross or kind in ("restraint","action") else "#71888e"
        width = 2.35 if cross else 1.85 if kind in ("action", "restraint") else 1.4
        points, (x, y) = routes[a, b]
        d = shaft(points)
        u, v = points[-1]
        angle = degrees(atan2(v-points[-2][1], u-points[-2][0]))
        dash = f' stroke-dasharray="{STYLES[kind][0]}"' if STYLES[kind][0] else ""
        key = f'data-link="{a}~{b}"'
        marker = markers.get((a, b))
        support = "".join(f'\n{bnd["fit"]} · {x["title"]} — {bnd["scope"]}'
                          for x, bnd in matches.get((a, b), []))
        if marker:
            key += f' data-evidence="{marker}"'
        tooltip = '<title>' + escape(nodes[a]["name"] + " · " + row["verb"] + " · " +
                                       nodes[b]["name"] + " — " + row["explanation"] + support) + '</title>'
        casing = f'<path d="{d}" stroke="{PAPER}" stroke-width="{width+5.2}" fill="none"/>'
        lines.append(f'<g {key} class="m-edge{" between" if cross else ""}">'
                     + tooltip + casing + f'<path d="{d}" stroke="transparent" stroke-width="17" fill="none"/>'
                     + f'<path d="{d}" class="track" stroke="{stroke}" stroke-width="{width}" fill="none"{dash}/>'
                     + head(kind, u, v, angle, stroke) + '</g>')
        w = caption_width(row, marker) + 10
        stamp_svg = badge(marker, x-w/2+9, y)
        captions.append(f'<g {key} class="m-caption">' + tooltip
                        + box(x-w/2, y-10, w, 20, "#e7f3ef" if stamp_svg else PAPER, 5)
                        + stamp_svg
                        + word(x+(7.5 if stamp_svg else 0), y+5, row["verb"], 14,
                               color if cross or kind == "restraint" else SUB)
                        + '</g>')
    for k, n in nodes.items():
        color = "#"+regions[n["family"]]["color"]
        term = terms[k]
        symbols.append(shape(n, *centers[k], BIOLOGY[term["type"]], color,
                             term["label"] + " · " + term["definition"]))
    return (f'<g class="detailed" data-region-width="{W}" data-region-height="{H}" '
            f'data-width="{WIDTH}" data-height="{HEIGHT}">'
            + "\n".join(groups+lines+captions+symbols) + '</g>')


def poster(data):
    """Print a single sheet, including a visual key and evidence boundaries."""
    net = data["network"]
    top, bottom = 227, 128
    height = HEIGHT+top+bottom
    title = "The human immune network"
    out = [start_svg(WIDTH, height, title,
                     "Regions of human immunity with individually labeled relationships. "
                     "A context link does not establish an effect. Refer to the offline map for evidence."),
           box(0, 0, WIDTH, height, PAPER),
           word(106, 64, "IKHIS     /     HUMAN IMMUNE ATLAS", 20, "#076960", True,
                align="start", letter_spacing=3),
           word(102, 149, title, 78, INK, True, True, "start"),
           word(107, 194, f'{len(net["nodes"])} concepts    ·    {len(net["links"])} relationships'
                f'    ·    {len(net["regions"])} families', 26, SUB, align="start")]
    x = 2060
    out.append(word(x, 65, "CONCEPTS", 19, SUB, True, align="start", letter_spacing=2))
    for label, kind, step in [("Cell or state", "cell", 369), ("Molecule or complex", "molecule", 505),
                              ("Tissue or site", "site", 370), ("Function", "function", 330)]:
        out.append(symbol(kind, x+19, 124, "#176b69", 1.9))
        out.append(word(x+60, 133, label, 30, INK, True, align="start"))
        x += step
    out.append(word(2060, 186, "Color identifies each concept’s home region. A function may contribute in several regions.",
                    23, SUB, align="start"))
    x = 4115
    out.append(word(x, 65, "RELATIONSHIPS", 19, SUB, True, align="start", letter_spacing=2))
    for kind, step in zip(STYLES, (340, 395, 553, 580)):
        dash, label = STYLES[kind]
        dash = 'stroke-dasharray="12 9"' if dash else ""
        out.append(f'<path d="M{x} 124h83" stroke="{INK}" stroke-width="3.6" {dash}/>')
        out.append(head(kind, x+83, 124, 0, INK, 2.0))
        out.append(word(x+106, 133, label, 30, INK, True, align="start"))
        x += step
    # Keep the original screen and the wider atlas visibly distinct on the sheet.
    sc = data["cytokines"]
    profiles = {v["stimulus"]: v for v in sc["profiles"]}
    out.extend([word(6360, 65, "HUMAN CYTOKINE DICTIONARY", 19, SUB, True, align="start", letter_spacing=2),
                word(6360, 133, "90 stimuli × 12 blood-cell populations", 30, INK, True, align="start"),
                word(6360, 186, "Filled dots meet the authors’ RNA criterion at 24 h versus PBS. Open dots fall below it.",
                     23, SUB, align="start")])
    x = 8120
    for j, cell in enumerate(sc["cells"]):
        out.append(word(x+190+105*j, 54, cell["short"], 20, SUB, True))
    for n, (k, title) in enumerate([("mol.il4", "IL-4"), ("mol.il13", "IL-13"),
                                     ("mol.il23", "IL-23"), ("mol.il22", "IL-22")]):
        y = 88 + n*35
        row = profiles[k]
        out.append(word(x, y+8, title, 24, INK, True, align="start"))
        for j, value in enumerate(row["values"]):
            color = "#076960" if value["strong"] else PAPER
            out.append(f'<circle cx="{x+190+105*j}" cy="{y}" r="10" fill="{color}" stroke="#076960" stroke-width="2.4"/>')
        out.append(word(x+1450, y+8, str(row["count"]) + " / 12", 22, INK, True))
    out.extend([word(10010, 65, "HOW TO READ THE SCREEN", 19, SUB, True, align="start", letter_spacing=2),
                word(10010, 133, "An open dot can still include changes in individual genes.", 30, INK, True, align="start"),
                word(10010, 186, "Oesinghaus et al. 2025, bioRxiv v1   ·   Table 4   ·   CC BY-NC 4.0", 23, SUB, align="start"),
                word(11720, 65, "OTHER HUMAN STUDIES", 19, SUB, True, align="start", letter_spacing=2),
                word(11720, 133, "Start with the cell, tissue and time point.", 30, INK, True, align="start"),
                word(11720, 186, "The molecule index separates RNA, protein and cell responses.", 23, SUB, align="start"),
                word(4115, 186, "Read each label separately. A series of arrows does not establish a clinical effect.",
                     23, SUB, align="start"),
                box(100, top-1, WIDTH-200, 2, RULE),
                f'<g transform="translate(0 {top})">', detail(data), '</g>',
                box(100, height-bottom+10, WIDTH-200, 2, RULE),
                word(105, height-44, "IKHIS", 37, INK, True, True, "start"),
                badge("Input varied", 336, height-55, 2.2),
                word(366, height-46, "Input varied", 26, INK, True, align="start"),
                badge("Response measured", 638, height-55, 2.2),
                word(670, height-46, "Response measured", 26, INK, True, align="start"),
                word(1040, height-46, f'Open Experiments in the reader for {len(net["experiments"])} human comparisons. '
                     'Markers describe what was studied. No marker is assigned for related measurements alone.',
                     24, SUB, align="start"),
                word(WIDTH-105, height-46, f'Selected relationships    ·    Evidence edition {data["edition"]["version"]}'
                     f'    ·    {data["edition"]["date"]}', 24, SUB, align="end"), '</svg>'])
    return "\n".join(out)+"\n"


def templates(data, sheet):
    return ('<template id="network-sheet">' + sheet + '</template>'
            '<template id="network-overview"><svg xmlns="http://www.w3.org/2000/svg" '
            'xmlns:xlink="http://www.w3.org/1999/xlink">' + overview(data["network"])
            + '</svg></template>')
