"""Typeset the print edition. Requires ReportLab and DejaVu Sans / Serif TTFs."""

import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from functools import lru_cache
from io import BytesIO
from pathlib import Path
from urllib.parse import quote, urlsplit

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402

OUTPUT = build.ROOT.parents[0] / "output/pdf/IKHIS-human-immune-atlas.pdf"
W, H = letter
LEFT, TOP, LOW = 46, 54, 739
WIDTH, BODY = W - 2 * LEFT, LOW - TOP
INK, SUB, LIGHT = "#173337", "#465F65", "#D0DBD6"
GREEN, PALE, ORANGE, CREAM = "#03675E", "#E6F2EB", "#9C4026", "#FBF5EB"
SLATE, WHITE = "#4B527D", "#FFFFFF"
ARM_COLOR = {"HOST": GREEN, "PATHOGEN": ORANGE, "CONTEXT": SLATE}
ARM_SHORT = {"HOST": "H", "PATHOGEN": "P", "CONTEXT": "C"}
SANS, BOLD, SERIF, HEAVY = "AtlasSans", "AtlasBold", "AtlasSerif", "AtlasHeavy"
FACES = {SANS: "DejaVuSans", BOLD: "DejaVuSans-Bold", SERIF: "DejaVuSerif", HEAVY: "DejaVuSerif-Bold"}


def fonts(directory):
    """Resolve one consistent set. Never replace missing scientific symbols."""
    paths = [Path("/usr/share/fonts/truetype/dejavu"), Path.home() / "Library/Fonts",
             Path("/Library/Fonts"), Path("/usr/local/share/fonts/dejavu")]
    for base in (Path(sys.prefix), Path("/opt/homebrew/Caskroom/miniconda/base")):
        paths.extend(base.glob("lib/python*/site-packages/matplotlib/mpl-data/fonts/ttf"))
    if directory:
        paths = [directory]
    for root in paths:
        if all((root / (name + ".ttf")).is_file() for name in FACES.values()):
            for face, name in FACES.items():
                pdfmetrics.registerFont(TTFont(face, str(root / (name + ".ttf"))))
            return
    raise SystemExit("Supply --font-dir with DejaVuSans and DejaVuSerif regular and bold TTFs.")


@lru_cache(maxsize=100000)
def width(s, face, size):
    return pdfmetrics.stringWidth(s, face, size)


def wrap(s, face, points, span):
    """Wrap true font widths. Split unusually long identifiers without adding hyphens."""
    parts, line = [], ""
    for word in s.split():
        candidate = (line + " " + word).lstrip()
        if line and width(candidate, face, points) > span:
            parts.append(line)
            line = ""
        while width(word, face, points) > span:
            end = len(word) - 1
            while end and width(word[:end], face, points) > span:
                end -= 1
            if not end:
                raise ValueError(f"Too little room for {word!r}")
            parts.append(word[:end])
            word = word[end:]
        line = (line + " " + word).lstrip()
    return parts + ([line] if line else [])


def ordered(values):
    return list(dict.fromkeys(values))


def idx(records):
    return {r["id"]: r for r in records}


class Panel:
    """Positioned text and rules in points from the top left, before pagination."""

    def __init__(self, span=WIDTH):
        self.span = span
        self.h = 0
        self.ops = []

    def gap(self, space):
        self.h += space

    def rule(self, color=LIGHT, weight=.6, pad=6):
        self.rect(0, self.h + pad, self.span, weight, color)
        self.gap(2 * pad + weight)

    def rect(self, x, y, w, h, color):
        self.ops.append(("rect", x, y, w, h, color))

    def mark(self, key, label=None, depth=1):
        self.ops.append(("mark", 0, self.h, key, label, depth))

    def at(self, x, y, s, face=SANS, size=10, color=INK, link=None):
        if not s:
            return
        self.ops.append(("text", x, y, s, face, size, color, link))

    def ref(self, x, y, key, size=8, color=GREEN):
        self.ops.append(("ref", x, y, key, size, color))

    def para(self, s, face=SANS, size=10, color=INK, *, leading=None, x=0,
             span=None, link=None, after=0):
        step = leading or size * 1.37
        for line in wrap(s, face, size, span or (self.span - x)):
            self.at(x, self.h, line, face, size, color, link)
            self.gap(step)
        self.gap(after)

    def tag(self, s, color=GREEN, after=5):
        self.para(s.upper(), BOLD, 8.3, color, after=after)

    def pair(self, label, value, *, col=81, size=9.1, color=INK, after=3.7, link=None):
        if not value:
            return
        self.at(0, self.h + .5, label, BOLD, size - .85, SUB)
        self.para(value, SANS, size, color, x=col, after=after, link=link)

    def line(self, key, label, face=SANS, size=10.1, color=INK, *, after=4):
        """Linked label and right-aligned destination page for use on paper."""
        self.ref(self.span, self.h + .9, key, min(size, 9))
        self.para(label, face, size, color, span=self.span - 31, link=key, after=after)

    def tokens(self, items, size=8.2, pad=4, after=2):
        """Flow short clickable labels. Keep a single label on one line where possible."""
        x, line = 0, size * 1.48 + pad
        for name, key, color in items:
            span = width(name, BOLD, size)
            if x and x + span + 2 * pad > self.span:
                self.gap(line)
                x = 0
            if span + 2 * pad > self.span:
                self.para(name, BOLD, size, color, link=key, after=pad)
                continue
            if x:
                self.rect(x - pad + .2, self.h + size * .25, .55, size * .75, LIGHT)
            self.at(x, self.h, name, BOLD, size, color, key)
            x += span + 2 * pad
        if x:
            self.gap(line)
        self.gap(after)

    def put(self, block, x=0, y=None, *, advance=True):
        top = self.h if y is None else y
        for kind, dx, dy, *values in block.ops:
            self.ops.append((kind, x + dx, top + dy, *values))
        if advance:
            self.h = max(self.h, top + block.h)

    def shade(self, inner, color=PALE, padding=12):
        self.rect(0, self.h, self.span, inner.h + 2 * padding, color)
        self.gap(padding)
        self.put(inner, padding)
        self.gap(padding)

    def distribute(self, parts, stop=BODY, minimum=0, maximum=50, *, edge=False):
        available = stop - self.h - sum(part.h for part in parts)
        gaps = max(0, len(parts) - 1)
        distance = max(minimum, min(available / max(1, gaps + 2 * edge), maximum))
        # Pagination reserves separation between entries. Only spare space
        # may be used for the optional margins above and below a group.
        if edge:
            self.gap(max(0, min(distance, (available - gaps * distance) / 2)))
        for pos, part in enumerate(parts):
            if pos:
                self.gap(distance)
            self.put(part)


class Page(Panel):
    def __init__(self, section, title):
        super().__init__()
        self.section = section
        self.title = title

    def heading(self, label, title, intro=None, size=24):
        self.tag(label)
        self.para(title, SERIF, size, leading=1.16 * size, after=9)
        if intro:
            self.para(intro, SANS, 10.6, SUB, after=9)


@lru_cache(maxsize=48)
def ink(color):
    return HexColor(color)


def cover(pdf, book):
    """Original conceptual drawing of a mucosal surface. There are no study data here."""
    def paint(fill, stroke=None, weight=1):
        pdf.setFillColor(ink(fill))
        pdf.setStrokeColor(ink(stroke or fill))
        pdf.setLineWidth(weight)

    def paint_text(x, y, label, face, size, color=INK):
        paint(color)
        pdf.setFont(face, size)
        pdf.drawString(x, y, label)

    def cell(x, y, radius, fill, body, rotation):
        pdf.saveState()
        pdf.translate(x, y)
        pdf.rotate(rotation)
        paint(fill, body, .8)
        pdf.circle(0, 0, radius, fill=1)
        pdf.scale(radius / 30, radius / 30)
        paint(body)
        p = pdf.beginPath()
        p.moveTo(-16, 5)
        p.curveTo(-22, 16, -2, 23, 6, 11)
        p.curveTo(12, 4, 20, 4, 17, -8)
        p.curveTo(14, -20, -6, -21, -4, -10)
        p.curveTo(0, 6, -10, -4, -16, 5)
        pdf.drawPath(p, fill=1, stroke=0)
        for px, py in ((-20, -6), (6, 21), (14, 12), (22, -2), (-11, -18),
                       (-13, -9), (20, -10), (1, -20)):
            pdf.circle(px, py, 1.3, fill=1, stroke=0)
        pdf.restoreState()

    pdf.saveState()
    paint("#F9F8F0")
    pdf.rect(0, 0, W, H, fill=1, stroke=0)
    paint(GREEN)
    pdf.rect(0, H - 11, W, 11, fill=1, stroke=0)
    paint_text(47, 725, "I K H I S", BOLD, 17, GREEN)
    paint_text(452, 728, "RESEARCH  DRAFT", BOLD, 10, ORANGE)
    paint_text(44, 627, "Human immune", SERIF, 56)
    paint_text(44, 565, "atlas", SERIF, 60)
    paint_text(46, 521, "Experiments, clinical observations and a dictionary of immune function",
               SANS, 13.1, SUB)
    pdf.setLineCap(1)
    paint(PALE, "#B3D8CE", 4.5)
    pdf.bezier(-12, 435, 141, 376, 310, 475, 639, 433)
    paint(PALE, "#9CC2B6", 1.4)
    pdf.bezier(-12, 293, 147, 242, 396, 339, 626, 280)
    import math
    for i in range(18):
        x = -20 + i * 38.5
        y = 292 - 13 * math.sin(x / 94 + .6)
        pdf.saveState()
        pdf.translate(x, y)
        pdf.rotate(-7 * math.cos(x / 94 + .6))
        paint(("#CAE6D9", "#DCEDE2", "#B6DCCD")[i % 3], "#4B9481", .9)
        p = pdf.beginPath()
        p.moveTo(-15, 4)
        p.curveTo(-21, 8, -17, 53, -18, 64)
        p.curveTo(-20, 80, 13, 81, 17, 71)
        p.curveTo(21, 58, 14, 20, 16, 5)
        p.curveTo(12, -1, -12, -1, -15, 4)
        pdf.drawPath(p, fill=1, stroke=1)
        paint("#589988")
        pdf.ellipse(-10, 12 + i % 5, 10, 42 + i % 5, fill=1, stroke=0)
        paint("#317867")
        pdf.circle(-3, 29 + i % 5, 3, fill=1, stroke=0)
        paint(WHITE, "#377E71", 1.35)
        for j in range(7):
            a = -15 + 4.6 * j
            pdf.bezier(a, 76, a - 2, 87, a + 5, 86, a + 6, 94 + 2 * math.sin(j))
        pdf.restoreState()
    for x, y, angle in ((74, 457, -27), (221, 415, 153), (352, 467, 23), (512, 420, -15),
                        (138, 214, 61), (379, 238, 143), (437, 177, -36), (545, 248, 35)):
        pdf.saveState()
        pdf.translate(x, y)
        pdf.rotate(angle)
        paint(ORANGE, "#BC663E", 4.4)
        pdf.line(0, -9, 0, 4)
        pdf.line(-9, 15, 0, 4)
        pdf.line(0, 4, 9, 15)
        pdf.restoreState()
    cell(49, 233, 24, "#EBDBC7", "#AE6540", -40)
    cell(223, 188, 39, "#C7E5D9", "#388477", -13)
    cell(296, 244, 23, "#D4D7E7", "#777D9E", 51)
    cell(480, 226, 33, "#F4D2BE", "#AC5636", 28)
    cell(573, 156, 17, "#D1DEDF", "#426D77", -28)
    paint(LIGHT, LIGHT, 1)
    pdf.line(47, 108, 565, 108)
    paint_text(47, 121, "Airway surface   /   schematic", SANS, 8.2, SUB)
    paint_text(47, 74, "Edition " + book.info["version"] + "   /   " + book.info["date"], BOLD, 10, GREEN)
    paint_text(47, 50, f"{len(book.F)} families     {len(book.Q)} questions     "
               f"{len(book.O)} observations     {len(book.T)} terms", SANS, 10, SUB)
    paint_text(456, 51, "CONTENTS   \u2192", BOLD, 10.5, GREEN)
    pdf.linkRect("", "contents", (447, 41, 567, 70), relative=0, thickness=0)
    pdf.restoreState()


class Book:
    def __init__(self, data):
        self.data = data
        self.info = data["edition"]
        self.F, self.Q, self.O, self.S, self.T, self.C, self.R = [
            idx(data[name]) for name in ("families", "entries", "observations", "studies",
                                         "terms", "chapters", "registrations")]
        self.oq, self.to, self.tq, _ = build.linked(data)
        self.experiments = idx(data["network"]["experiments"])
        self.map_names = {n["id"]: n["name"] for n in data["network"]["nodes"]}
        self.experiment_for = {r["observation"]: x for x in self.experiments.values() for r in x["results"]}
        self.profiles = idx(data["settings"])
        self.topics = idx(data["topics"])
        self.topic_obs, self.topic_terms = build.topic_index(data)
        self.disorders = idx(data["disorders"])
        self.interventions = idx(data["interventions"])
        self.disorder_terms = build.disorder_terms(data)
        self.profile_obs, self.profile_terms = build.setting_index(data)
        self.followups = idx(data["followup"])
        self.synthesis = idx(data["synthesis"])
        self.traces, _ = build.followup_index(data)
        self.so, _, self.rs = build.source_index(data, self.O, self.S)
        self.family_questions = {k: [q for q in self.Q if self.Q[q]["family"] == k] for k in self.F}
        self.question_codes = {k: f"Q{i:03}" for i, k in enumerate(self.Q, 1)}
        order = ordered(i for q in self.Q.values() for arm in build.ARMS
                        for i in q["observations"] if self.O[i]["arm"] == arm)
        # Separate experiments keep their own records without assigning them
        # to the population of a featured question. Preserve earlier E codes.
        order.extend(k for k in self.experiment_for if not self.oq[k])
        self.obs_codes = {k: f"E{i:03}" for i, k in enumerate(order, 1)}
        self.source_order = sorted(self.S, key=lambda k: (self.S[k]["author"].casefold(),
                                                          self.S[k]["year"], k))
        self.sources = {k: f"S{i:03}" for i, k in enumerate(self.source_order, 1)}
        self.pages = [None]
        self.pointers = {"cover": 1}
        self.charsets = defaultdict(set)
        self.digest = hashlib.sha256(json.dumps(data, sort_keys=True,
                                                ensure_ascii=False).encode("utf-8")).hexdigest()

    def store(self, page):
        if page.h > BODY + .01:
            raise ValueError(f"{page.section} {page.title} exceeds page by {page.h - BODY:.1f} pt")
        self.pages.append(page)

    def resolve(self):
        for num, page in enumerate(self.pages[1:], 2):
            for cmd, x, y, *args in page.ops:
                if cmd == "mark":
                    key = args[0]
                    if key in self.pointers:
                        raise ValueError("Duplicate destination " + key)
                    self.pointers[key] = num
        expected = {prefix + k for prefix, rows in (
            ("q.", self.Q), ("o.", self.O), ("t.", self.T), ("x.", self.experiments),
            ("s.", self.S), ("r.", self.R), ("f.", self.F), ("case.", idx(self.data["clinical"])),
            ("seq.", self.followups), ("setting.", self.profiles), ("dx.", self.disorders),
            ("tx.", self.interventions), ("event.", self.topics)) for k in rows}
        if expected - self.pointers.keys():
            raise ValueError(f"Missing destinations {expected - self.pointers.keys()}")

    def decorate(self, page, num, pdf):
        nav = Panel()
        nav.at(0, 23, "IKHIS", BOLD, 9, GREEN, "cover")
        nav.at(43, 23, page.section, SANS, 8.5, SUB)
        nav.at(WIDTH - width(page.title, BOLD, 8.4), 23, page.title, BOLD, 8.4, GREEN)
        nav.rect(0, 39, WIDTH, .65, LIGHT)
        nav.rect(0, 752, WIDTH, .65, LIGHT)
        x = 0
        for key, title in (("contents", "Contents"), ("families", "Families"), ("experiments", "Experiments"),
                           ("clinical", "Clinical"), ("questions", "Questions"),
                           ("evidence", "Evidence"), ("dictionary", "Dictionary"),
                           ("sources", "Sources"), ("credits", "Credits")):
            nav.at(x, 763, title, BOLD, 7.8, GREEN, key)
            x += width(title, BOLD, 7.8) + 10
        folio = str(num) + "   /   " + str(len(self.pages))
        nav.at(WIDTH - width(folio, BOLD, 8.4), 763, folio, BOLD, 8.4)
        self.emit(pdf, nav, 0, num)

    def emit(self, pdf, panel, top, num):
        text_boxes = []
        for kind, x, y, *args in panel.ops:
            left, up = LEFT + x, H - top - y
            if kind == "mark":
                key, title, level = args
                pdf.bookmarkPage(key, fit="XYZ", left=0, top=min(H, up + 24), zoom=0)
                if title:
                    pdf.addOutlineEntry(title, key, level=level, closed=True)
                continue
            if kind == "rect":
                w, h, color = args
                pdf.setFillColor(ink(color))
                pdf.rect(left, up - h, w, h, fill=1, stroke=0)
                continue
            if kind == "ref":
                target, size, color = args
                txt = str(self.pointers[target])
                face = BOLD
                left -= width(txt, face, size)
            else:
                txt, face, size, color, target = args
            right = left + width(txt, face, size)
            base = up - size * .89
            if left < LEFT - .02 or right > W - LEFT + .02 or base < 10 or base > H - 10:
                raise ValueError(f"Out of bounds, p. {num}: {txt} ({left:.1f}, {right:.1f}, {base:.1f})")
            if top and (base < H - LOW - 2 or up > H - TOP + .1):
                raise ValueError(f"Outside live area p. {num}: {txt}")
            for lft, rgt, high, low, other in text_boxes:
                if (min(right, rgt) - max(left, lft) > .1
                        and min(up, high) - max(up-size, low) > .1):
                    raise ValueError(f"Overlapping labels on p. {num}: {txt!r} and {other!r}")
            text_boxes.append((left, right, up, up-size, txt))
            self.charsets[face].update(txt)
            pdf.setFillColor(ink(color))
            pdf.setFont(face, size)
            pdf.drawString(left, base, txt)
            if target:
                box = (left - .5, base - size * .25, right + .5, up + .5)
                if target.startswith("https://"):
                    if not urlsplit(target).hostname or any(c.isspace() for c in target):
                        raise ValueError(f"Invalid external link {target!r}")
                    pdf.linkURL(target, box, relative=0, thickness=0)
                else:
                    if target not in self.pointers:
                        raise ValueError(f"Unknown target {target} in {txt}")
                    pdf.linkRect("", target, box, relative=0, thickness=0)

    def render(self, dest):
        self.resolve()
        pdf = canvas.Canvas(str(dest) if isinstance(dest, Path) else dest, pagesize=letter, invariant=1, pageCompression=1,
                            initialFontName=SANS, initialFontSize=10)
        pdf.setTitle("IKHIS · Human immune atlas · " + self.info["version"])
        pdf.setAuthor("IKHIS")
        pdf.setCreator("IKHIS print_atlas.py")
        pdf.setSubject("Paired human measurements and clinical evidence. Research draft. "
                       "Catalog SHA-256 " + self.digest)
        pdf.bookmarkPage("cover")
        cover(pdf, self)
        pdf.showPage()
        for num, page in enumerate(self.pages[1:], 2):
            self.decorate(page, num, pdf)
            self.emit(pdf, page, TOP, num)
            pdf.showPage()
        self.resolve_glyphs()
        pdf.save()

    def resolve_glyphs(self):
        for face, chars in self.charsets.items():
            missing = [c for c in chars if not pdfmetrics.getFont(face).face.charToGlyph.get(ord(c))]
            if missing:
                raise ValueError(f"Missing glyphs {face} {missing!r}")

    def start(self):
        counts = Counter(o["arm"] for o in self.O.values())
        links = Counter(q["link"] for q in self.Q.values())
        page = Page("Reader’s guide", "Edition " + self.info["version"])
        page.mark("contents", "Contents", 0)
        page.heading("Reader’s guide", "Contents",
                     "Choose a linked title or follow the page number in print.")
        page.gap(4)
        sections = (
            ("use", "How to read the atlas", "A worked example with linked measurements"),
            ("linkage", "What connects two studies?", "Participants, comparison groups and follow-up"),
            ("families", f"The {len(self.F)} families", "Anatomy, physiology and a worked comparison in each chapter"),
            ("cell-guide", "Cells and functions", "Explore measured links, controls, remaining gaps and replication"),
            ("experiments", "Human experiments", f"{len(self.experiments)} HOST comparisons and the map links they inform"),
            ("cytokines", "Cytokine responses", "A grid of 90 stimuli across twelve human blood-cell populations"),
            ("clinical", "Clinical readings", f"{len(self.data['clinical'])} ways to trace an event back to a measurement"),
            ("events", "Infections and outcomes", f"{len(self.topics)} clinical topics and their roles in the studies"),
            ("settings", "Clinical settings", f"{len(self.profiles)} profiles of study populations and their comparators"),
            ("disorders", "Immune disorders", f"{len(self.disorder_terms)} selected conditions across 11 IUIS tables"),
            ("interventions", "Treatments and probes", f"{len(self.interventions)} interventions and the comparisons they support"),
            ("followup", "Measurement and follow-up", f"{len(self.followups)} comparisons tracing timing, participants and outcome definitions"),
            ("questions", "Questions", f"{len(self.Q)} entries with a reading of each arm and its limits"),
            ("evidence", "Evidence", f"{counts['HOST']} HOST · {counts['PATHOGEN']} PATHOGEN · {counts['CONTEXT']} supporting observations"),
            ("dictionary", "Dictionary", f"{len(self.T)} terms with definitions, distinctions and selected external references"),
            ("sources", "Source register", f"{len(self.S)} reports, including posted trial results"),
            ("trials", "Trial registrations", f"{len(self.R)} registrations cross-referenced to reports"),
            ("notes", "Scope and credits", "Evidence review, withheld reports, terminology and how to cite this edition"),
        )
        for key, title, detail in sections:
            page.line(key, title, SERIF, 12, after=0)
            page.para(detail, SANS, 9.2, SUB, leading=12)
            page.rule(pad=.4)
        page.gap(7)
        page.para("This is a research draft for education and review. It summarizes selected public "
                  "human studies. Clinical and methods review remain pending. It offers no treatment "
                  "recommendations or individual risk estimates.", SERIF, 11, SUB)
        self.store(page)
        self.worked_example()
        page = Page("Reader’s guide", "Connections between observations")
        page.mark("linkage", "What connects two studies?", 1)
        page.heading("Reading the evidence", "What connects two studies?",
                     "Each question has one principal relationship. Additional observations can involve "
                     "other people or other outcomes. Check the study label, the denominator and the "
                     "timing before combining interpretations.")
        page.gap(9)
        for label in ("Individual follow-up", "Shared trial", "Shared cohort", "Overlapping trials",
                      "Separate studies", "Related observations", "HOST only", "Clinical only"):
            if links[label]:
                page.para(f"{label}   /   {links[label]} questions", BOLD, 10.7, GREEN, after=3)
                page.para(self.info["links"][label], SANS, 10.1)
                page.rule(pad=7)
        page.gap(11)
        n = sum(o["access"] == "Abstract" for o in self.O.values())
        a = sum(s["access"] == "Abstract" for s in self.S.values())
        page.para(f"Of {len(self.Q)} questions, {len(self.Q)-links['HOST only']-links['Clinical only']} "
                  "include evidence from both arms. These relationships describe study design. "
                  "They do not grade certainty, verify mediation or establish causation.", SERIF, 10.7, after=8)
        limited = sum(any(self.O[k]["access"] == "Abstract" for k in q["observations"])
                      for q in self.Q.values())
        selected = sum(bool(q["focus"]["abstract_arms"]) for q in self.Q.values())
        page.para(f"Abstracts alone support {n} observations across {limited} questions. "
                  f"Those results appear in {selected} of the {len(self.Q)} highlighted pairs. We read "
                  f"{a} of {len(self.S)} sources only in abstract. Individual results can have "
                  "a different reading depth from their source.", SANS, 9.9, SUB)
        self.store(page)
        self.family_index()
        self.function_guide()
        self.cell_guide()
        self.cell_links()
        self.cell_reviews()

    def citation_tokens(self, oids, long=False):
        for oid in oids:
            o = self.O[oid]
            key = self.obs_codes[oid]
            s = self.S[o["source"]]
            text = key + "   " + (s["author"] + " " + s["year"] if s["year"] else s["id"])
            if long:
                text += "   /   " + ARM_SHORT[o["arm"]]
            yield text, "o." + oid, ARM_COLOR[o["arm"]]

    def chart(self, key, span, scale=1):
        value = self.data["plots"][key]
        color = ARM_COLOR[self.O[key]["arm"]]
        p = Panel(span)
        numbers = [float(v.replace(",", "")) for v in value["values"]]
        top = 100 if "%" in value["label"] else max(numbers)
        if not 0 < top or min(numbers) < 0 or top < max(numbers):
            raise ValueError(f"Invalid chart scale in {key}")
        p.para(value["label"], BOLD, 8.6 * scale, after=4 * scale)
        labels = value["groups"]
        size = 8.5 * scale
        start = max(width(t, SANS, size) for t in labels) + 9 * scale
        track = span - start - max(width(t, BOLD, size) for t in value["values"]) - 12 * scale
        if track < 23:
            raise ValueError(f"Narrow chart for {key}")
        for name, label, number in zip(labels, value["values"], numbers):
            p.at(0, p.h, name, SANS, size)
            p.rect(start, p.h + size * .27, track, size * .55, LIGHT)
            if number:
                p.rect(start, p.h + size * .27, track * number / top, size * .55, color)
            p.at(span - width(label, BOLD, size), p.h, label, BOLD, size, color)
            p.gap(size * 1.64)
        return p

    def experiment_guide(self):
        """Index by contrast. Reading a map link never changes the clinical comparison."""
        net = self.data["network"]
        names = {node["id"]: node["name"] for node in net["nodes"]}
        verbs = {(v["source"], v["target"]): v["verb"] for v in net["links"]}
        section = "Part I   /   Human experiments"
        overview = Page(section, "Experiments by family")
        overview.mark("experiments", "Human experiments", 0)
        overview.heading("Reading the network", "Human experiments",
                         "An experiment can address one step of a pathway. Start with what changed, "
                         "then check the reference and the exact measurement. Follow an E number to "
                         "the participants or samples, time, uncertainty and primary source.")
        overview.gap(8)
        for role, explanation in build.experiments.FITS.items():
            overview.pair(role, explanation, col=107, size=9.8, after=9)
        overview.gap(10)
        panel = Panel(WIDTH-24)
        panel.para("Controls and time points", BOLD, 10.2, GREEN, after=4)
        panel.para("Controlled comparisons use parallel groups or paired controls. Check assignment before "
                   "assuming randomization. An estimate from a single trial arm can use its own baseline. "
                   "A second cell population or a shuffled reference answers a different question. "
                   "A difference that is unclear does not establish equivalence.", SANS, 9.8)
        overview.shade(panel)
        overview.gap(10)
        for fid, f in self.F.items():
            xs = [x for x in self.experiments.values() if x["family"] == fid]
            n = sum(len(x["results"]) for x in xs)
            overview.line("experiment-family." + fid,
                          f"{fid}    {f['name']}   ·   {len(xs)} comparisons   /   {n} results",
                          SANS, 10.2, GREEN, after=0)
            overview.rule(pad=1.35)
        overview.gap(10)
        reports = {self.O[k]["source"] for k in self.experiment_for}
        overview.para(f"{len(self.experiments)} selected comparisons cover {len(self.experiment_for)} results "
                      f"from {len(reports)} source records. Multiple results can come from the same people. "
                      "A study reference can be reused across related links.", SANS, 9.65, SUB, after=8)
        overview.line("path-examples", "Explore two results on each reading path", BOLD, 9.6, GREEN)
        overview.line("cytokines", "Compare the 90 blood-cell stimuli by recipient population", BOLD, 9.6, GREEN)
        overview.line("outside-screen", "Find cytokine comparisons from other human studies", BOLD, 9.6, GREEN)
        overview.line("experimental-review", "Review newly mapped functions and limits on the arrows", BOLD, 9.6, GREEN)
        self.store(overview)
        self.cytokine_grid(section, names)
        self.cytokine_index(section, names)
        self.experimental_review(section, names, verbs)
        self.path_examples(section, net, names, verbs)
        for fid, f in self.F.items():
            items = []
            for x in self.experiments.values():
                if x["family"] != fid:
                    continue
                p = Panel()
                p.rule(GREEN, 1, 2)
                p.gap(4)
                p.tag("   /   ".join((fid, x["system"], x["group"], x["design"])), after=3)
                p.para(x["title"], SERIF, 14.2, after=7)
                side = (WIDTH-12)/2
                shaded = []
                for title, field, shade in (("Condition", "change", PALE), ("Reference", "reference", "#EDF1F4")):
                    inside = Panel(side-18)
                    inside.para(title, BOLD, 8.3, GREEN if field == "change" else SUB, after=3)
                    inside.para(x[field], SANS, 9.45)
                    shaded.append((inside, shade))
                top, height = p.h, max(part.h for part, _ in shaded) + 18
                for i, (part, shade) in enumerate(shaded):
                    offset = i*(side+12)
                    p.rect(offset, top, side, height, shade)
                    p.put(part, offset+9, top+9, advance=False)
                p.gap(height+8)
                # Print a common denominator and window once. A different
                # subset or time point keeps its own caption beside each result.
                samples = {(self.O[r["observation"]]["denominator"], self.O[r["observation"]]["window"])
                           for r in x["results"]}
                shared = len(x["results"]) > 1 and len(samples) == 1
                if shared:
                    p.pair("Sample", "   ·   ".join(next(iter(samples))), col=55, size=8.9, after=6)
                header, results = p, []
                for r in x["results"]:
                    p = Panel()
                    k = r["observation"]
                    o = self.O[k]
                    p.line("o." + k, f"{self.obs_codes[k]}    {r['direction']}   /   {o['outcome']}",
                           BOLD, 9.45, GREEN, after=2)
                    p.para(o["estimate"] + " " + o["uncertainty"], SANS, 9.4, after=2)
                    if not shared:
                        p.pair("Sample", o["denominator"] + "   ·   " + o["window"], col=55, size=8.9, after=1)
                    p.pair("Limit", o["qualification"], col=55, size=8.9, after=5)
                    results.append(p)
                connections = Panel()
                for b in x["links"]:
                    a, z = b["source"], b["target"]
                    ids = ", ".join(self.obs_codes[i] for i in b["observations"])
                    subject = f"{names[a]}  ·  {verbs[a, z]}  ·  {names[z]}"
                    connections.para(f"{b['fit']}   /   {subject}   /   {ids}", BOLD, 8.5, SUB, after=2.4)
                    connections.para(b["scope"], SANS, 9.2, after=4.5)
                src = self.S[self.O[x["results"][0]["observation"]]["source"]]
                note = "   ·   See source note" if src.get("notice") or src.get("catalog_note") else ""
                who = "   ·   ".join(filter(None, (src["author"], src["year"])))
                citation = Panel()
                citation.line("s." + src["id"], f"{who}   /   {src['journal']}   /   "
                              f"{src['id']}   ·   {src['access']}{note}", BOLD, 8.65, GREEN, after=0)
                # Keep each estimate with its own denominator and limits. Repeat
                # the contrast on every page of a long comparison. Reserve space
                # for the rule and a single continuation link above the citation.
                room = BODY - header.h - citation.h - 25
                first = room - (0 if items else 33)
                for start, end in self.divide([r.h for r in results], first, room, 0):
                    p = Panel()
                    key = "x." + x["id"]
                    p.mark(key if not start else f"{key}.{start}")
                    p.put(header)
                    for part in results[start:end]:
                        p.put(part)
                    if end < len(results):
                        p.rule(pad=3)
                        p.line(f"{key}.{end}", "Continue this comparison", BOLD, 9.5, GREEN)
                        p.put(citation)
                        items.append((x["id"], p))
                p.rule(pad=3)
                # Keep a long set of link-specific limits together on a linked
                # continuation page. The family heading uses 33 pt on page one.
                if p.h + connections.h + citation.h > BODY - (0 if items else 33):
                    destination = "connections." + x["id"]
                    p.line(destination, "Read the limits on the map links", BOLD, 9.5, GREEN)
                    p.put(citation)
                    items.append((x["id"], p))
                    p = Panel()
                    p.mark(destination)
                    p.rule(GREEN, 1, 2)
                    p.tag("Map links   /   " + fid)
                    p.line("x." + x["id"], x["title"], SERIF, 13.5, GREEN, after=9)
                p.put(connections)
                p.put(citation)
                items.append((x["id"], p))

            def heading(page):
                page.mark("experiment-family." + fid, fid + "  " + f["name"], 1)
                page.para(f["name"], SERIF, 21, leading=24, after=9)

            self.pack(section, items, heading, lambda a, b: fid + "   /   " + f["name"],
                      separation=18, max_gap=55)

    def cytokine_grid(self, section, names):
        """Link each stimulus to its original HOST contrast, including those below the criterion."""
        screen = self.data["cytokines"]
        parts = [screen["profiles"][i:i+30] for i in range(0, len(screen["profiles"]), 30)]
        foot = [
            ("How wide was the response?",
             "IL-4 and IL-13 produced similar RNA patterns in CD14 monocytes. Their breadth differed. "
             "IL-4 met the criterion in twelve populations and IL-13 in four.",
             "hcd-type2-similarity"),
            ("Which tissues were outside the assay?",
             "IL-22 fell below the criterion across the blood populations. A separate human colon model "
             "measured signaling and barrier permeability. * " + build.cytokines.DISPUTE,
             "colon-signal-flux"),
            ("Why keep two levels of measurement?",
             "A stimulus can change selected transcripts even in a population below the overall criterion. "
             "The offline reader gives all 3,162 reported RNA rows. Changes in RNA do not establish release.",
             "hcd-il5")]
        for part, rows in enumerate(parts):
            p = Page(section, f"Cytokine responses   /   {part+1} of {len(parts)}")
            p.mark("cytokines" if not part else f"cytokines-{part+1}",
                   "Cytokine responses" if not part else None, 1)
            p.heading("Human Cytokine Dictionary   /   HOST",
                      "Which blood cells showed a strong RNA response?",
                      "One screen in mixed blood cells from 12 donors. Filled squares meet the authors’ "
                      "criterion at 24 hours versus PBS. Open squares fall below it. Totals count populations. "
                      "Select a stimulus to open its comparison.", size=20)
            p.gap(3)
            p.at(4, p.h, "Stimulus", BOLD, 8.4, SUB)
            for i, c in enumerate(screen["cells"]):
                p.at(108+i*30-width(c["short"], BOLD, 7.7)/2, p.h, c["short"], BOLD, 7.7, SUB, "t."+c["term"])
            p.at(456, p.h, "Of 12", BOLD, 7.7, SUB)
            p.at(WIDTH-25, p.h, "Page", BOLD, 7.7, SUB)
            p.gap(14)
            for j, row in enumerate(rows):
                stim, target = row["stimulus"], "x."+row["experiment"]
                if j % 2 == 0:
                    p.rect(0, p.h, WIDTH, 15, "#F1F5F2")
                p.at(4, p.h+2.7, names[stim]+(" *" if row["note"] else ""), BOLD, 9, GREEN, target)
                for i, v in enumerate(row["values"]):
                    pos = 108+i*30
                    if v["strong"]:
                        p.rect(pos-4, p.h+3.5, 8, 8, GREEN)
                    else:
                        p.rect(pos-3, p.h+4.5, 6, 6, "#91A6A2")
                        p.rect(pos-2, p.h+5.5, 4, 4, "#FFFFFF")
                p.at(467-width(str(row["count"]), BOLD, 9)/2, p.h+2.7, str(row["count"]), BOLD, 9)
                p.ref(WIDTH-3, p.h+3, target, 8.5)
                p.gap(15)
            title, note, key = foot[part]
            p.gap(9)
            p.line("x."+key, title, BOLD, 10, GREEN, after=3)
            p.para(note, SANS, 9.3, after=6)
            p.line("s."+screen["source"], "Oesinghaus et al.   /   bioRxiv v1 (2025)   /   Supplementary Table 4",
                   SANS, 8.6, GREEN, after=2)
            p.para("Grid derived from the reported classifications. Dataset terms   ·   CC BY-NC 4.0",
                   SANS, 8.3, SUB, link=screen["license"])
            self.store(p)

    def cytokine_index(self, section, names):
        """Point to individual human experiments, outside the blood screen."""
        sc = self.data["cytokines"]
        tested = {v["stimulus"] for v in sc["profiles"]} | {v["target"] for v in sc["rna"]}
        listed = [v for v in sc["terms"] if v["term"] not in tested]
        groups = [listed[i:i+25] for i in range(0, len(listed), 25)]
        for part, batch in enumerate(groups):
            p = Page(section, "Reference list   /   " + str(part+1))
            p.mark("outside-screen" if not part else "more-signals",
                   "Other human cytokine studies" if not part else None, 1)
            p.heading("Cytokine Dictionary   /   Table 6",
                      "Which signals were tested elsewhere?",
                      "These 49 names have no separate input or RNA output in the blood screen. "
                      "Select a signal for its definition or a study for a human comparison. A shared "
                      "study or control can appear in several rows. Page numbers point to the first comparison.", size=20)
            p.gap(4)
            for x, text in [(4, "Signal"), (107, "Gene"), (196, "Study   /   number of comparisons"), (490, "Page")]:
                p.at(x, p.h, text, BOLD, 8.4, SUB)
            p.gap(16)
            for j, t in enumerate(batch):
                k = t["term"]
                xs = sc["comparisons"][k]
                if j % 2 == 0:
                    p.rect(0, p.h, WIDTH, 18, "#F1F5F2")
                p.at(4, p.h+3, names[k], BOLD, 9.3, GREEN, "t."+k)
                p.at(107, p.h+3, t["genes"], SANS, 9.3)
                if xs:
                    sources = [self.S[self.O[self.experiments[x]["results"][0]["observation"]]["source"]]
                               for x in xs]
                    labels = list(dict.fromkeys(s["author"]+" "+s["year"] for s in sources))
                    p.at(196, p.h+3, " and ".join(labels)+"   /   "+str(len(xs)), SANS, 9.3, GREEN, "x."+xs[0])
                    p.ref(WIDTH-3, p.h+3, "x."+xs[0], 9)
                else:
                    p.at(196, p.h+3, "No separate gene-specific comparison", SANS, 9.3, ORANGE, "t."+k)
                p.gap(18)
            p.gap(9)
            p.para("IFNA13 and CCL3L3 share mature protein products with other genes. Their results remain "
                   "unresolved. The CCL4L1 donor comparison measured RNA fractions by splice group.",
                   SANS, 9.4, SUB, after=7)
            p.line("extra-signals", "Signals and historical names outside the study tables", BOLD, 9.5, GREEN)
            self.store(p)
        p = Page(section, "Cytokines   /   Other names")
        p.mark("extra-signals", "Signals outside the study tables", 1)
        p.heading("Other human literature", "Beyond the reference list",
                  "These names come from other sources. Follow a name to its definition and a page number "
                  "to the first human comparison. The historical name leads to the dictionary.", size=20)
        for t in sc["other"]:
            k = t["term"]
            xs = sc["comparisons"][k]
            target = "x."+xs[0] if xs else "t."+k
            p.rule(pad=4)
            p.at(0, p.h, names[k], BOLD, 10, GREEN, "t."+k)
            p.at(148, p.h, t["genes"].replace(",", ", "), SANS, 9.7)
            p.at(323, p.h, "Human comparison" if xs else "Historical name", BOLD, 9, GREEN, target)
            p.ref(WIDTH, p.h, target)
            p.gap(15)
            p.para(t["scope"], SANS, 9.7, SUB, after=5)
        self.store(p)

    def experimental_review(self, section, names, verbs):
        review = self.data["experimental_review"]
        arrows = {k: v for k, v in review["links"].items() if v["arrow"]} | review["introduced"]
        counts = Counter(r["now"] for r in arrows.values())
        limited = {k: r for k, r in arrows.items() if r["limited"]}
        items = []
        for k in review["functions"]:
            t = self.T[k]
            note = t["measurement"]
            x = self.experiments[note["experiment"]]
            p = Panel()
            p.rule(GREEN, 1, 3)
            p.gap(3)
            p.line("t." + k, t["parent"] + "   /   " + t["label"], SERIF, 13, GREEN, after=4)
            p.line("x." + x["id"], x["design"] + "   /   " + x["title"], BOLD, 9.4, GREEN)
            p.para(note["reason"], SANS, 9.55, after=1)
            items.append((t["parent"], p))

        def heading(page):
            page.mark("experimental-review", "Experiments and their limits", 1)
            page.heading("Comparing editions", "New measurements on the map",
                         "These functions had no comparison on a connected link in v" + review["edition"] +
                         ". Select a function for its definition or a question for the comparison. "
                         "A measurement can explain just one part of the function.")
            if counts["other design"]:
                page.line("arrow-limits", "Which arrows still lack a controlled input or response?", BOLD, 9.8, GREEN)
            if limited:
                page.line("access-limits", "Which arrows have limited source access?", BOLD, 9.8, GREEN)

        self.pack(section, items, heading, lambda a, b: "New measurements   /   " + a + " to " + b)

        def link_panel(key, row):
            a, b = key.split("~")
            x = self.experiments[row["example"]]
            match = next(v for v in x["links"] if (v["source"], v["target"]) == (a, b))
            p = Panel()
            p.rule(GREEN, 1, 3)
            p.gap(3)
            p.line("x." + x["id"], f"{names[a]}   ·   {verbs[a, b]}   ·   {names[b]}", BOLD, 10.5, GREEN)
            p.para(x["design"] + "   /   " + match["scope"], SANS, 9.45, after=2)
            if row["open_question"]:
                p.para(row["open_question"], BOLD, 9.45, after=3)
            for result in match["observations"]:
                p.line("o." + result, self.obs_codes[result] + "   /   " + self.O[result]["outcome"] +
                       "   /   " + self.O[result]["access"],
                       SANS, 9.2, GREEN, after=1)
            return p

        def numbered(rows):
            return [(str(i), link_panel(k, r)) for i, (k, r) in enumerate(rows, 1)]

        items = numbered((k, r) for k, r in arrows.items() if r["now"] == "other design")

        def limits(page):
            page.mark("arrow-limits", "Arrows with other designs", 1)
            page.heading("Limits of the comparisons", "What other designs tell us",
                         f"Among {len(arrows)} action and restraint arrows, controlled comparisons varied the "
                         f"input on {counts['controlled input']} and measured a response on "
                         f"{counts['controlled response']} more. These {len(items)} rely on other designs. "
                         "Select the link for an example or the E number for the result and source.")

        if items:
            self.pack(section, items, limits, lambda a, b: f"Other designs   /   {a} to {b}", separation=10)

        def access(page):
            page.mark("access-limits", "Arrows with limited source access", 1)
            page.heading("Checking the sources", "Where access was limited",
                         "Every result supporting the current category relies on an abstract, excerpt "
                         "or supporting account. Other designs may have full reports. "
                         "Select an E number for the study location and limits of one example.")

        if limited:
            self.pack(section, numbered(limited.items()), access,
                      lambda a, b: f"Limited access   /   {a} to {b}", separation=10)

    def path_examples(self, section, net, names, verbs):
        items = []
        for row in build.experiments.path_readings(net):
            p = Panel()
            p.rule(GREEN, 1, 2)
            p.gap(4)
            a, b = row["source"], row["target"]
            p.tag(f"{row['id']}   /   Step {row['step']}   /   {names[a]}  ·  {verbs[a, b]}  ·  {names[b]}")
            p.para(row["question"], SERIF, 13.8, after=4)
            p.para(row["reading"], SANS, 9.65, after=6)
            for k, fit in row["results"]:
                p.line("o." + k, f"{self.obs_codes[k]}    {fit}   /   {self.O[k]['outcome']}",
                       SANS, 9.3, GREEN, after=2)
            items.append((row["id"], p))

        def heading(page):
            page.mark("path-examples", "Two results on each path", 1)
            roles = build.experiments.path_roles(net)
            page.heading("Reading paths", "Compare two results on a link",
                         f"Controlled comparisons varied an input or measured a response on "
                         f"{sum(map(bool, roles.values()))} of {len(roles)} distinct steps. These examples "
                         "include related measurements that leave the step untested. Follow each E number "
                         "to check the groups and the uncertainty.")

        self.pack(section, items, heading, lambda a, b: f"Reading paths   /   {a} to {b}", separation=12)

    def worked_example(self):
        p = Page("Reader’s guide", "How to read a question")
        p.mark("use", "How to read a question", 1)
        q = self.Q["neutrophil-supply"]
        p.heading("A worked example", q["question"],
                  "The same trial can answer two useful questions. One concerns what changed in the "
                  "body, the other what happened during follow-up.")
        p.gap(11)
        for k, arm, field in (("P01-H2", "HOST", "host"), ("P01-P1", "PATHOGEN", "clinical")):
            color = ARM_COLOR[arm]
            b = Panel(WIDTH - 28)
            b.tag(arm + "   /   " + self.O[k]["outcome"], color)
            b.para(q[field], SERIF, 10.5, after=9)
            b.put(self.chart(k, 303))
            b.gap(4)
            b.pair("Denominator", self.O[k]["denominator"])
            b.pair("Uncertainty", self.O[k]["uncertainty"])
            b.line("o." + k, self.obs_codes[k] + "  ·  Full observation and study limitations", BOLD, 8.8,
                   color, after=0)
            p.shade(b, PALE if field == "host" else CREAM, 14)
            p.gap(14)
        p.para("What the trial can establish", SERIF, 16, after=5)
        p.para(q["reading"] + " " + q["boundary"], SANS, 10.2, after=11)
        p.para("Read bars within a single chart. Percentage scales run from 0 to 100. Other scales "
               "start at zero and end at the larger value. The groups had different observation "
               "periods. The ratio of two medians is not an individual risk ratio.", SANS, 9.4, SUB, after=12)
        p.line("q." + q["id"], "Read the complete question", BOLD, 10.5, GREEN)
        self.store(p)

    def family_index(self):
        p = Page("Part I   /   Functions", "Family index")
        p.mark("families", f"I. The {len(self.F)} families", 0)
        p.heading("Part I   /   Functions", f"The {len(self.F)} families",
                  "H and P count distinct HOST and PATHOGEN observations within each family.")
        p.line("function-guide", "How the functions fit together", BOLD, 9.6, GREEN, after=7)
        cols = [(0, "Family"), (367, "Questions"), (436, "H"), (463, "P"), (494, "Page")]
        for x, text in cols:
            p.at(x, p.h, text, BOLD, 8, SUB)
        p.gap(15)
        for k, f in self.F.items():
            p.rule(pad=3.1)
            qs = self.family_questions[k]
            arms = Counter(self.O[i]["arm"] for i in build.family_results(k, self.data))
            p.at(0, p.h + 1.6, k, BOLD, 8.7, GREEN, "f." + k)
            p.at(31, p.h, f["name"], SERIF, 13, INK, "f." + k)
            for x, value in zip((384, 433, 461), (len(qs), arms["HOST"], arms["PATHOGEN"])):
                p.at(x, p.h + 1, str(value), SANS, 9.4)
            p.ref(WIDTH, p.h + 1, "f." + k, 9.4)
            p.gap(17)
            p.para(build.tissue_section(self.C[k])["anatomy"]["place"], SANS, 9.35, SUB, x=31)
        p.rule(pad=6)
        p.para("Families can share observations. Follow an E number to a single result or select a "
               "chapter for its tissue guide and worked comparison.", SANS, 10, SUB)
        self.store(p)

    def cell_guide(self):
        groups = defaultdict(list)
        index = self.data["cell_index"]
        for k, row in index.items():
            if k.startswith("cell."):
                groups[row["group"]].append(k)
        items = []
        for number, (group, keys) in enumerate(groups.items(), 1):
            p = Panel()
            p.rule(GREEN, 1, 2)
            p.gap(3)
            p.para(group, SERIF, 12.6, after=4)
            for x, label in [(0, "Cell or state"), (181, "Example function"), (324, "Comparison"),
                             (436, "Result"), (494, "Page")]:
                p.at(x, p.h, label, BOLD, 8, SUB)
            p.gap(13)
            for k in keys:
                row = index[k]
                target, oid = row["partner"], row["observation"]
                xid = row["experiment"]
                p.mark("cell-guide." + k)
                p.at(0, p.h, self.map_names[k], BOLD, 9, GREEN, "t." + k)
                p.at(181, p.h, self.map_names[target], SANS, 9.2, GREEN, "t." + target)
                design = "RNA screen only" if row["screen_only"] else self.experiments[xid]["group"]
                p.at(324, p.h, design, SANS, 8.6, ORANGE if row["screen_only"] else GREEN, "x." + xid)
                p.at(436, p.h, self.obs_codes[oid], BOLD, 8.8, GREEN, "o." + oid)
                p.ref(WIDTH, p.h, "o." + oid, 8.8)
                p.gap(15.5)
            items.append((str(number), p))

        def heading(page):
            page.mark("cell-guide", "Cells and functions", 1)
            page.heading("Reading the network", "Cells and functions",
                         "Choose a cell or function for its definition, the design for the comparison or the "
                         "E number for the exact result. Each row is one example. A cell can be a source, "
                         "responder or target. Groups can overlap. RNA alone does not establish a cell’s activity.")
            page.line("cell-links", "Controls on individual links", BOLD, 9, GREEN)
            page.line("cell-gaps", "Which gaps have gained a control?", BOLD, 9, GREEN)
            page.line("cell-replication", "Do the controlled reports agree?", BOLD, 9, GREEN)
        self.pack("Part I   /   Functions", items, heading,
                  lambda a, b: f"Cells and functions   /   Groups {a}–{b}", separation=12)

    def cell_links(self):
        """Index each measured pair once by its function's family."""
        audit = self.data["cell_evidence"]
        counts = build.cells.counts(self.data)
        groups = defaultdict(list)
        for pair, row in audit["links"].items():
            groups[self.T[row["function"]]["parent"]].append((pair, row))
        items = []
        for fid, rows in sorted(groups.items()):
            p = Panel()
            p.rule(GREEN, 1, 2)
            p.gap(3)
            p.para(fid + "   /   " + self.F[fid]["name"], SERIF, 12.6, after=4)
            for x, label in [(0, "Cell or state"), (153, "Function"), (267, "Control"),
                             (354, "All"), (385, "Controlled"), (443, "Result"), (494, "Page")]:
                p.at(x, p.h, label, BOLD, 8, SUB)
            p.gap(14)
            for pair, r in sorted(rows, key=lambda item: (self.map_names[item[1]["function"]],
                                                         self.map_names[item[1]["cell"]])):
                p.mark("cell-link." + pair)
                oid = r["example"]
                role = {"Input varied": "Input", "Response measured": "Response", "": "None"}[r["role"]]
                if r["role"] and r["prior"] and not r["prior"]["role"]:
                    role += "  +"
                for x, k in [(0, r["cell"]), (153, r["function"])]:
                    p.at(x, p.h, self.map_names[k], SANS, 8.8, GREEN, "t." + k)
                p.at(267, p.h, role, BOLD, 8.4, GREEN if r["role"] else ORANGE,
                     "x." + self.experiment_for[oid]["id"])
                p.at(354, p.h, f"{len(r['reports'])} / {len(r['studies'])}", SANS, 8.6)
                p.at(391, p.h, f"{len(r['controlled'])} / {len(r['controlled_studies'])}", SANS, 8.6)
                p.at(443, p.h, self.obs_codes[oid], BOLD, 8.5, GREEN, "o." + oid)
                p.ref(WIDTH, p.h, "o." + oid, 8.5)
                p.gap(15)
            items.append((fid, p))

        def heading(page):
            page.mark("cell-links", "Controls on cell and function links", 1)
            page.heading("Reading the network", "Controls on individual links",
                         f"{counts['controlled']} of {counts['total']} measured links have a controlled comparison. "
                         f"A plus marks the {counts['new']} that gained one since v{audit['edition']}. "
                         "Input means investigators varied the named input. Response means they measured the "
                         "response while varying a condition. None means no control is mapped. The two count "
                         "columns show reports / study IDs for all measurements and for controlled ones. "
                         "Different studies can share donors. Follow the E number to the example result.")
        def label(a, b):
            span = a if a == b else f"{a}–{b}"
            return f"Cell links   /   {span}   /   Counts show reports and study IDs"
        self.pack("Part I   /   Functions", items, heading, label, separation=12)

    def cell_reviews(self):
        """Distinguish new controls from replication and retain every result denominator."""
        audit = self.data["cell_evidence"]
        counts = build.cells.counts(self.data)
        version = audit["review"]["edition"]
        section = "Part I   /   Functions"

        def link_name(row):
            return self.map_names[row["cell"]] + "   /   " + self.map_names[row["function"]]

        def result(p, label, oid):
            o = self.O[oid]
            s = self.S[o["source"]]
            name = f"{label}   ·   {self.obs_codes[oid]}   ·   {s['author']} {s['year']}   ·   {o['outcome']}"
            p.line("o." + oid, name, SANS, 8.8, GREEN, after=1.5)

        def heading(page):
            page.mark("cell-gaps", "Review of gaps on cell and function links", 1)
            page.heading("Reading the network", "Which gaps gained a control?",
                         f"Of the {counts['gaps']} links without a controlled comparison in v{version}, "
                         f"{counts['gained']} now have a controlled response. The first {counts['open']} remain open. "
                         "An uncontrolled measurement or a related readout can help explain why. Follow the "
                         "cell and function for all report counts, or either E number for the exact result.")

        items = []
        for pair, r in sorted(audit["links"].items(), key=lambda item: (bool(item[1]["role"]), link_name(item[1]))):
            if not (gap := r["gap"]):
                continue
            p = Panel()
            p.rule(GREEN if r["role"] else ORANGE, 1, 2)
            p.gap(3)
            label = "Control added" if r["role"] else "Still open"
            p.line("cell-link." + pair, label + "   ·   " + link_name(r), BOLD, 10, after=3)
            p.para(gap["note"], SANS, 9.5, after=4)
            result(p, "Earlier example", gap["example"])
            result(p, "Controlled result" if r["role"] else
                   ("Related readout" if gap["fit"] == "Related readout" else "Uncontrolled result"), gap["focus"])
            items.append((len(items) + 1, p))
        self.pack(section, items, heading, lambda a, b: f"Review of gaps   /   Links {a}–{b}")

        def comparisons_heading(page):
            page.mark("cell-replication", "Comparing controlled reports", 1)
            page.heading("Reading the network", "Do the controlled reports agree?",
                         f"We compared each pair of controlled reports on {counts['multiple']} links using "
                         "one result per report for each comparison. "
                         f"The {counts['reviews']} comparisons use {counts['distinct']} distinct result pairs. "
                         "A pair can inform two links and different pairs can reuse participants. "
                         "Agreement here concerns the direction of the stated outcome. Effect sizes can differ.")

        items = []
        # Use a separate label for context without assigning it a numbered review.
        groups = build.cells.review_pairs(self.data)
        for group in groups + [[item] for item in build.cells.related_pairs(self.data)]:
            c = group[0][1]
            p = Panel()
            p.rule(GREEN, 1, 2)
            p.gap(3)
            nearby = c["assessment"] == "Related outcome"
            label = c["assessment"] + ("   /   Outside the measured link counts" if nearby else "")
            p.tag(label, ORANGE if nearby else GREEN, after=2)
            for pair, _ in group:
                p.line("cell-link." + pair, link_name(audit["links"][pair]), BOLD, 10, after=2)
            p.para(" ".join(dict.fromkeys(item["note"] for _, item in group)), SANS, 9.5, after=3)
            p.pair("Participants", c["sampling"], color=SUB, size=9, col=68)
            result(p, "First", c["first"])
            result(p, "Second", c["second"])
            items.append(("Context" if nearby else len(items) + 1, p))
        self.pack(section, items, comparisons_heading,
                  lambda a, b: f"Comparing reports   /   Result pairs {a}–{b}" if b != "Context"
                  else "Comparing reports   /   Related outcomes and limits")

    def function_guide(self):
        counts = self.data["function_coverage"]
        names = {n["id"]: n["name"] for n in self.data["network"]["nodes"]}
        items = []
        for k, f in self.F.items():
            panel = Panel()
            panel.mark("branches." + k)
            panel.rule(GREEN, 1, 2)
            panel.gap(4)
            panel.line("f." + k, k + "   /   " + f["name"], HEAVY, 12.3, GREEN, after=7)
            for b in f["branches"]:
                panel.para(b["title"], BOLD, 9.7, after=2)
                panel.para(b["reading"], SANS, 9.5, after=3)
                panel.tokens(((names[key], "t." + key, GREEN) for key in b["functions"]), 8.6, after=4)
            items.append((k, panel))

        def heading(page):
            page.mark("function-guide", "How the functions fit together", 1)
            touched = sum(bool(r["varied"] or r["response"]) for r in counts.values())
            page.heading("Reading the network", "How the functions fit together",
                         f"Select a family for its chapter or a function for its definition. "
                         f"{touched} of {len(counts)} functions touch a link with a varied input or measured "
                         "response in a controlled comparison. The measurement can concern the other endpoint. "
                         "Each dictionary entry shows the coverage of its own links.")
        self.pack("Part I   /   Functions", items, heading,
                  lambda a, b: f"Functions   /   {a} to {b}", separation=11)

    def chapter(self, k):
        f, ch = self.F[k], self.C[k]
        label = k + "   /   " + f["name"]
        p = Page("Part I   /   Functions", label)
        p.mark("f." + k, k + "  " + f["name"])
        p.heading(label, ch["title"])
        p.para(ch["lead"], SERIF, 12.1, leading=17.3, after=18)
        section = build.tissue_section(ch)
        info = section["anatomy"]
        b = Panel(WIDTH - 30)
        b.tag("Tissue guide   /   " + info["place"], after=7)
        b.para(section["heading"], SERIF, 15, after=5)
        b.para(section["text"], SANS, 10.25, after=6)
        b.para(info["limit"], SANS, 9.7, SUB, after=9)
        if section["source_limit"]:
            b.para(section["source_limit"], BOLD, 8.9, ORANGE, after=6)
        b.tokens(self.citation_tokens(section["observations"]), 8.2, after=0)
        p.shade(b, PALE, 15)
        p.gap(9)
        p.line("branches." + k, "Functions in this family", BOLD, 9, GREEN, after=12)
        p.at(0, p.h, "QUESTIONS IN THIS CHAPTER", BOLD, 8.3, GREEN)
        jump = "Read the evidence overview   →"
        p.at(WIDTH - width(jump, BOLD, 8.3), p.h, jump, BOLD, 8.3, GREEN, "summary." + k)
        p.gap(20.4)
        qs = self.family_questions[k]
        # The question names can wrap. Split on the rendered heights, then
        # fit the inter-row gaps to the space left above the chapter footer.
        rows = []
        for q in qs:
            row = Panel((WIDTH - 18) / 2)
            row.at(0, .5, self.question_codes[q], BOLD, 7.7, GREEN, "q." + q)
            row.ref(row.span, .5, "q." + q)
            row.para(self.Q[q]["name"], SANS, 8.8, x=30, span=row.span - 53,
                     link="q." + q, after=0)
            rows.append(row)
        b = Panel()
        b.rule(pad=9)
        b.tag("Open question", ORANGE)
        b.para(ch["open"], SERIF, 12.5, after=11)
        b.line("worked." + k, "Worked comparison   /   " + self.synthesis[k]["title"],
               BOLD, 9.1, GREEN)
        b.line("q." + ch["across"], "Across families   /   " + self.Q[ch["across"]]["name"],
               BOLD, 9.1, GREEN)
        space = BODY - p.h - b.h - 4
        while rows:
            # Keep reading order by filling down, then across.
            # Prefer normal spacing and a balanced pair when all rows fit.
            def height(group, gap):
                return sum(row.h for row in group) + max(0, len(group) - 1) * gap

            def best_split(group, gap):
                def score(n):
                    left, right = height(group[:n], gap), height(group[n:], gap)
                    return max(left, right), abs(left - right), -n
                split = min(range(1, len(group) + 1), key=score)
                return score(split)[0], split

            take = len(rows)
            for gap in (5, 4, 3, 2):
                tallest, split = best_split(rows, gap)
                if tallest <= space:
                    break
            while tallest > space and take > 1:
                take -= 1
                tallest, split = best_split(rows[:take], gap)
            if tallest > space:
                raise ValueError(f"{k} question reference does not fit above the footer")
            for x, group in ((0, rows[:split]), (rows[0].span + 18, rows[split:take])):
                col = Panel(rows[0].span)
                for index, row in enumerate(group):
                    if index:
                        col.gap(gap)
                    col.put(row)
                p.put(col, x, advance=False)
            p.gap(tallest)
            rows = rows[take:]
            if rows:
                self.store(p)
                p = Page(p.section, label + "   /   Questions continued")
                p.heading(label, "Questions continued")
                space = BODY - p.h - b.h - 4
        p.gap(max(4, BODY - p.h - b.h))
        p.put(b)
        self.store(p)
        p = Page("Part I   /   Functions", label)
        p.mark("summary." + k, "Evidence overview", 2)
        p.heading(k + "   /   Reading the evidence", f["capability"], size=21)
        p.para("Keep distinct — " + f["distinction"] + ".",
               SANS, 10.1, SUB, after=9)
        # Keep a section and its linked sources together. Prefer a single overview,
        # then break between sections if it would require smaller body text.
        for size, leading, pad, after in [(10, 13.5, 3, 5), (9.55, 12.3, 2, 3.5),
                                          (9.25, 11.6, 1.5, 2.5)]:
            parts = []
            for item in ch["sections"]:
                if item is section:
                    continue
                row = Panel()
                row.rule(pad=pad)
                row.gap(pad + 1)
                row.para(item["heading"], HEAVY, size + 1.6, after=pad + 1)
                row.para(item["text"], SANS, size, leading=leading, after=after)
                if item["source_limit"]:
                    row.para(item["source_limit"], BOLD, 8.7, ORANGE, after=4)
                row.tokens(self.citation_tokens(item["observations"], long=True), 7.7)
                parts.append(row)
            if p.h + sum(x.h for x in parts) + (len(parts) - 1) * 2 <= BODY:
                break
        for start, end in self.divide([x.h for x in parts], BODY - p.h, BODY, 2):
            page = p if start == 0 else Page(p.section, label + "   /   Evidence continued")
            page.distribute(parts[start:end], minimum=2)
            self.store(page)

    def worked_comparison(self, k):
        r = self.synthesis[k]
        label = k + "   /   " + self.F[k]["name"]
        for size in (10.75, 10.5, 10.25, 10, 9.75):
            p = Page("Part I   /   Worked comparison", label)
            p.mark("worked." + k, r["title"], 2)
            p.heading(k + "   /   Worked comparison", r["title"], size=22.5)
            p.para(r["question"], SERIF, 12.3, leading=16.4, after=10)
            b = Panel(WIDTH - 22)
            b.para(r["answer"], BOLD, size, GREEN)
            p.shade(b, PALE, 11)
            p.gap(10)
            parts = []
            for key, title, color in (("host", "HOST   /   Measurement", GREEN),
                                      ("clinical", "PATHOGEN   /   Clinical outcome", ORANGE),
                                      ("comparison", r["judgment"], INK),
                                      ("bias", "Other explanations", SLATE),
                                      ("without", "What survives removal?", SLATE),
                                      ("change", "What would change the reading?", SLATE)):
                block = Panel()
                block.tag(title, color, after=3)
                block.para(r[key], SANS, size, leading=1.33 * size)
                parts.append(block)
            notes = Panel()
            notes.rule(pad=3)
            notes.gap(4)
            notes.tokens(self.citation_tokens(r["observations"], long=True), 7.85, after=5)
            for i in r["followup"]:
                notes.line("seq." + i, "Follow-up   /   " + self.followups[i]["name"], SANS, 9, after=2)
            key = r["entry"]
            notes.line("q." + key, self.question_codes[key] + "   /   " + self.Q[key]["name"],
                       BOLD, 9.2, GREEN, after=1)
            parts.append(notes)
            if p.h + sum(row.h for row in parts) + (len(parts) - 1) * 6 <= BODY:
                break
        p.distribute(parts, minimum=6)
        self.store(p)

    def observation_line(self, p, k, size=9.25):
        o = self.O[k]
        arm = o["arm"]
        p.at(0, p.h, self.obs_codes[k] + "   " + ARM_SHORT[arm],
             BOLD, size - .45, ARM_COLOR[arm], "o." + k)
        p.ref(WIDTH, p.h, "o." + k, size - .4)
        p.para(o["outcome"], SANS, size, x=49, span=WIDTH - 79, link="o." + k, after=size * .42)

    def clinical(self):
        items = self.data["clinical"]
        section = "Part II   /   Clinical readings"
        p = Page(section, "Clinical index")
        p.mark("clinical", "II. Clinical readings", 0)
        p.heading("Part II   /   From event to measurement", "Clinical readings",
                  "Choose an observation that a clinician or participant might report. Each reading "
                  "identifies what was measured, who contributed to it and which comparison needs care. "
                  "These are study readings, without individual patient histories.")
        p.gap(8)
        rows = []
        for i, c in enumerate(items, 1):
            row = Panel()
            row.rule(pad=1.35)
            row.gap(2)
            row.at(0, row.h, f"{i:02}", BOLD, 9, GREEN)
            row.ref(WIDTH, row.h, "case." + c["id"], 9.2)
            row.para(c["name"], SANS, 10.2, x=27, span=WIDTH-55, link="case." + c["id"])
            rows.append(row)
        for start, end in self.divide([row.h for row in rows], BODY - p.h, BODY, 0):
            page = p if start == 0 else Page(section, "Clinical index   /   continued")
            page.distribute(rows[start:end], maximum=6)
            self.store(page)
        for i in range(0, len(items), 2):
            stop = min(i+2, len(items))
            for scale in (1, .96, .92, .88):
                p = Page(section, f"Readings   /   {i+1:02}–{stop:02}")
                rows = []
                for j, c in enumerate(items[i:stop], i+1):
                    row = Panel()
                    row.mark("case." + c["id"], c["name"])
                    key = c["entry"]
                    q = self.Q[key]
                    row.tag(f"{j:02}   /   {self.F[q['family']]['name']}   /   {q['link']}")
                    row.para(c["name"], SERIF, 18 * scale, leading=21.6 * scale, after=6)
                    row.para(c["start"], SANS, 10.8 * scale, after=6)
                    row.para(c["reading"], SANS, 10.25 * scale, SUB, after=8)
                    row.rule(pad=4)
                    for oid in c["observations"]:
                        self.observation_line(row, oid, 9.25 * scale)
                    row.gap(5)
                    row.line("q." + key, self.question_codes[key] + "   /   " + q["question"],
                             BOLD, 9.6 * scale, GREEN, after=0)
                    rows.append(row)
                if sum(r.h for r in rows) + 24 <= BODY:
                    break
            p.distribute(rows, minimum=8, maximum=67, edge=True)
            self.store(p)

    def event_guide(self):
        section = "Part II   /   Infections and outcomes"
        p = Page(section, "Index of outcomes")
        p.mark("events", "Infections and outcomes", 1)
        p.heading("Part II   /   Start with a clinical outcome", "Infections and outcomes",
                  "Choose a topic to see its role in each report. A diagnosis can define the study "
                  "population, contribute to a combined measure or be an outcome in its own right. "
                  "The same clinical observation may appear under several topics.")
        p.gap(4)
        groups = defaultdict(list)
        for t in self.topics.values():
            groups[t["group"]].append(t)
        lines = []
        for group, topics in groups.items():
            for j, t in enumerate(topics):
                row = Panel()
                if j == 0:
                    row.gap(10)
                    row.tag(group)
                n = sum(map(len, t["uses"].values()))
                row.line("event." + t["id"], t["name"] + "   ·   " + str(n), SANS, 10)
                lines.append(row)
        for lo, hi in self.divide([b.h for b in lines], BODY-p.h, BODY, 0):
            page = p if not lo else Page(section, "Index of outcomes   /   continued")
            page.distribute(lines[lo:hi], maximum=9)
            self.store(page)
        for j, (k, t) in enumerate(self.topics.items(), 1):
            rows = [(role, i) for role, ids in t["uses"].items() for i in ids]
            label = f"Topic {j:02}   /   {len(rows)} " + ("observations" if len(rows) != 1 else "observation")
            first = Page(section, label)
            first.mark("event." + k, t["name"], 2)
            first.heading(t["group"], t["name"], t["reading"], size=21)
            first.gap(5)
            first.tokens(((self.T[x]["label"], "t." + x, GREEN) for x in t["terms"]), 8.5)
            first.pair("Related", "Follow a title for a different definition or perspective.", color=SUB)
            first.tokens(((self.topics[x]["name"], "event." + x, SLATE) for x in t["related"]), 8)
            first.gap(7)
            def continued():
                page = Page(section, label)
                page.line("event." + k, t["name"] + "   /   continued", SERIF, 15, GREEN, after=12)
                return page
            panels = []
            for role, oid in rows:
                o = self.O[oid]
                row = Panel()
                row.rule(pad=3)
                row.para(role + "   ·   " + o["study"], BOLD, 8.3, GREEN, after=2)
                self.observation_line(row, oid, 9.7)
                matched = "   ·   ".join(self.T[x]["label"] for x in t["terms"] if x in o["terms"])
                row.para(matched + "   /   " + o["context"]["ascertainment"], SANS, 8.35, SUB, after=2)
                if len(rows) <= 3:
                    row.para(o["denominator"], SANS, 9.3, after=3)
                    row.para(o["qualification"], SANS, 9.3, SUB, after=3)
                row.tokens(((self.question_codes[q] + "   " + self.Q[q]["name"], "q." + q, GREEN)
                            for q in self.oq[oid]), 7.9, after=0)
                panels.append(row)
            for lo, hi in self.divide([b.h for b in panels], BODY - first.h, BODY - continued().h, 2):
                page = first if not lo else continued()
                page.distribute(panels[lo:hi], minimum=2, maximum=19)
                self.store(page)

    def settings(self):
        section = "Part II   /   Clinical settings"
        p = Page(section, "Index of study populations")
        p.mark("settings", "Clinical settings", 1)
        p.heading("Part II   /   Start with a population", "Clinical settings",
                  "Each PATHOGEN observation has one primary location here. A study can appear more "
                  "than once, and participants can have several conditions. Totals count observations. "
                  "The Q links lead to questions that also include a host measurement.")
        p.gap(6)
        parts = []
        for group, profiles in build.setting_groups(self.data).items():
            for n, r in enumerate(profiles):
                row = Panel()
                if not n:
                    row.gap(9)
                    row.tag(group, after=5)
                row.line("setting." + r["id"], r["name"], SANS, 10, after=3)
                parts.append(row)
        for start, end in self.divide([item.h for item in parts], BODY - p.h, BODY, 0):
            page = p if start == 0 else Page(section, "Index of study populations   /   continued")
            page.distribute(parts[start:end], maximum=6)
            self.store(page)
        panels = []
        for i, r in enumerate(self.profiles.values(), 1):
            b = Panel()
            b.mark("setting." + r["id"], r["name"], 2)
            b.rule(pad=4)
            b.tag(f"{i:02}   /   {r['group']}")
            b.para(r["name"], SERIF, 16, after=6)
            b.para(r["who"], SANS, 10.15, after=5)
            b.para(r["comparison"], SANS, 10.15, after=5)
            b.para(r["limit"], SANS, 9.8, SUB, after=8)
            qs = ordered(q for k in r["observations"] for q in self.oq[k])
            b.tokens(((self.question_codes[q], "q." + q, GREEN) for q in qs), 8.2)
            b.tokens(self.citation_tokens(r["observations"]), 7.8)
            b.tokens(((self.T[t]["label"], "t." + t, SLATE) for t in r["terms"]), 7.8)
            panels.append(b)
        for start, end in self.divide([r.h for r in panels], BODY, BODY, 10):
            page = Page(section, f"Populations   /   {start+1:02}–{end:02}")
            page.distribute(panels[start:end], minimum=10, maximum=48, edge=True)
            self.store(page)

    def treatment_guide(self):
        section = "Part II   /   Treatments and probes"
        scope = self.info["agents"]
        count = len(build.agent_matches(self.data))
        by_group = {}
        for k, item in self.interventions.items():
            by_group.setdefault(item["group"], []).append(k)
        n = sum("host" in r and "clinical" in r for r in self.interventions.values())
        p = Page(section, "What was compared?")
        p.mark("interventions", "Treatments and probes", 1)
        p.heading("Part II   /   Start with an intervention", "Treatments and probes",
                  f"Of {len(self.interventions)} interventions, {n} have observations from both arms. "
                  "Each reading highlights one result per available arm. Follow the intervention name "
                  "to its dictionary entry, or either outcome to the full study comparison.")
        for role, note in scope["roles"].items():
            p.para(role + "   /   " + note, SANS, 9.9, SUB, after=4)
        p.gap(8)
        p.para(f"{count} of {scope['count']} agent names match the IDSA reference list. "
               "Routes count once per ingredient. A name match supplies no risk grade or clinical "
               "recommendation. This guide includes treatments outside the IDSA list.", SANS, 10.1, after=6)
        p.para("IDSA 2026   /   Supplementary Table 2 (XLSX)", BOLD, 9.65, GREEN, link=scope["url"])
        p.para("IDSA guidance   /   Agent-specific assessments", BOLD, 9.65, GREEN, link=self.info["guidance"])
        p.gap(9)
        groups = []
        for i, (name, keys) in enumerate(by_group.items(), 1):
            b = Panel()
            b.rule(pad=2.4)
            b.line(f"txgroup.{i}", f"{i:02}   {name}   ·   {len(keys)}", SERIF, 11.7, after=2)
            groups.append(b)
        p.distribute(groups, maximum=11)
        self.store(p)
        panels = []
        for i, (name, keys) in enumerate(by_group.items(), 1):
            for k in keys:
                r = self.interventions[k]
                b = Panel()
                if k == keys[0]:
                    b.mark(f"txgroup.{i}", name, 2)
                b.mark("tx." + k)
                b.rule(pad=4)
                b.tag(f"{i:02}   /   {name}")
                b.line("t." + k, self.T[k]["label"], SERIF, 14.1, after=5)
                b.para(r["note"], SANS, 10.1, after=7)
                for key, arm in (("host", "HOST"), ("clinical", "PATHOGEN")):
                    if key not in r:
                        b.para(f"{arm}   /   No directly indexed result in this edition.", SANS, 9.25, SUB, after=5)
                        continue
                    oid = r[key]
                    row = self.O[oid]
                    b.line("o." + oid, f"{arm}   {self.obs_codes[oid]}   /   {row['outcome']}",
                           BOLD, 9.2, ARM_COLOR[arm], after=2)
                    b.para(r[key + "_role"] + "   /   " + row["contrast"], SANS, 9.2, SUB, after=6)
                if "clinical" in r:
                    profile = self.profile_obs[r["clinical"]]
                    b.line("setting." + profile, "Population   /   " + self.profiles[profile]["name"],
                           SANS, 9.1, GREEN, after=3)
                if "reference_row" in r:
                    b.para(f"Ingredient name   /   IDSA Table 2, row {r['reference_row']}",
                           SANS, 8.6, SUB, link=scope["url"])
                panels.append(b)
        for start, end in self.divide([p.h for p in panels], BODY, BODY, 10):
            page = Page(section, f"Interventions   /   {start+1:03}–{end:03}")
            page.distribute(panels[start:end], minimum=10, maximum=48, edge=True)
            self.store(page)

    def conditions(self):
        section = "Part II   /   Immune disorders"
        p = Page(section, "2026 classification")
        p.mark("disorders", "Immune disorders", 1)
        p.heading("Part II   /   Start with a condition", "Immune disorders",
                  f"These {len(self.disorder_terms)} topics follow the 11 tables of the IUIS 2026 update. "
                  "Each reading links a human measurement to a clinical observation. The people and "
                  "study designs can differ. Open the term to find more evidence.")
        p.para("IUIS classification   /   24 December 2026   /   doi:10.70962/jhi.20260225",
               BOLD, 9.4, GREEN, link=idx(self.info["references"])["iuis-2026"]["url"])
        p.gap(4)
        for name, text in build.DISORDER_SCOPE.items():
            p.para(name + "   /   " + text, SANS, 9.65, SUB, after=4)
        p.gap(5)
        rows = []
        for group in self.disorders.values():
            b = Panel()
            b.line("dx." + group["id"], f"{group['table']:02}   {group['name']}", SERIF, 11.8, after=2)
            b.para("   ·   ".join(self.T[r["term"]]["label"] for r in group["topics"]),
                   SANS, 8.7, SUB, after=3)
            rows.append(b)
        p.distribute(rows, maximum=12)
        self.store(p)

        for group in self.disorders.values():
            n = len(group["topics"])
            p = Page(section, f"IUIS 2026   /   Table {group['table']}")
            p.mark("dx." + group["id"], group["name"], 2)
            p.heading(f"IUIS   /   Table {group['table']:02}", group["name"], group["reading"], size=22)
            rows = []
            for topic in group["topics"]:
                t = topic["term"]
                b = Panel()
                b.rule(pad=3)
                b.line("t." + t, self.T[t]["label"], SERIF, 12.4 if n > 4 else 15.3, after=3)
                b.para(topic["relation"] + "   /   " + topic["note"], SANS,
                       9.1 if n > 4 else 10.25, SUB, after=5)
                for key in ("host", "clinical"):
                    oid = topic[key]
                    row = self.O[oid]
                    arm = row["arm"]
                    b.line("o." + oid, f"{arm}   {self.obs_codes[oid]}   /   {row['outcome']}",
                           BOLD, 8.3 if n > 4 else 9.5, ARM_COLOR[arm], after=2)
                    if n == 1:
                        b.para(row["population"] + "   /   " + row["window"], SANS, 9.65, SUB, after=4)
                    if n <= 2:
                        b.para(row["denominator"] + "   /   " + row["estimate"], SANS, 9.6, after=4)
                    if n == 1:
                        b.para(row["uncertainty"] + "   " + row["qualification"], SANS, 9.3, SUB, after=8)
                if n < 5:
                    pid = self.profile_obs[topic["clinical"]]
                    b.line("setting." + pid, "Study population   /   " + self.profiles[pid]["name"],
                           SANS, 9, SLATE, after=3)
                if n == 1:
                    qs = ordered(q for k in (topic["host"], topic["clinical"]) for q in self.oq[k])
                    b.gap(4)
                    for q in qs:
                        b.line("q." + q, self.question_codes[q] + "   /   " + self.Q[q]["question"],
                               SANS, 9.5, GREEN, after=4)
                rows.append(b)
            for start, end in self.divide([r.h for r in rows], BODY - p.h, BODY - 48, 7):
                if start:
                    p = Page(section, f"IUIS 2026   /   Table {group['table']}   /   continued")
                    p.heading("Immune disorders   /   continued", group["name"], size=19)
                p.distribute(rows[start:end], minimum=7, maximum=38, edge=True)
                self.store(p)

    def followup(self):
        rows = list(self.followups.values())
        section = "Part II   /   Measurement and follow-up"
        p = Page(section, "Comparison index")
        p.mark("followup", "Measurement and follow-up", 1)
        p.heading("Part II   /   Reading a sequence", "Measurement and follow-up",
                  self.info["timing_summary"] + " One study can contribute several comparisons. "
                  "The record marked Association describes the link between the two results.")
        p.gap(7)
        parts = []
        for timing, description in self.info["timing"].items():
            group = [r for r in rows if r["timing"] == timing]
            for n, r in enumerate(group):
                row = Panel()
                if not n:
                    row.gap(7)
                    row.tag(f"{timing}   /   {len(group)}", after=3)
                    row.para(description, SANS, 9.8, SUB, after=6)
                row.line("seq." + r["id"], r["name"], SANS, 10, after=3)
                parts.append(row)
        for start, end in self.divide([item.h for item in parts], BODY - p.h, BODY, 0):
            page = p if start == 0 else Page(section, "Comparison index   /   continued")
            page.distribute(parts[start:end], maximum=5)
            self.store(page)
        panels = []
        for i, item in enumerate(rows, 1):
            block = Panel()
            block.mark("seq." + item["id"], item["name"], 2)
            block.rule(pad=4)
            block.tag(f"{i:02}   /   {item['timing']}")
            block.para(item["name"], SERIF, 16.5, after=6)
            block.para(item["sequence"], SANS, 10.15, after=5)
            block.para(item["finding"], SANS, 10.15, after=5)
            block.para(item["limit"], SANS, 9.8, SUB, after=8)
            for key in (item["measurement"], item["clinical"]):
                obs = self.O[key]
                label = "Association" if key == item["association"] else ARM_SHORT[obs["arm"]]
                entry = self.obs_codes[key] + "   /   " + label + "   /   " + obs["outcome"]
                block.line("o." + key, entry, SANS, 9, ARM_COLOR[obs["arm"]], after=3)
            for key in item["questions"]:
                block.line("q." + key, self.question_codes[key] + "   /   " + self.Q[key]["name"],
                           BOLD, 9, GREEN, after=1)
            panels.append(block)
        for start, end in self.divide([r.h for r in panels], BODY, BODY, 12):
            page = Page(section, f"Comparisons   /   {start+1:02}–{end:02}")
            page.distribute(panels[start:end], minimum=12, maximum=54, edge=True)
            self.store(page)

    def questions(self):
        section = "Part III   /   Questions"
        for k, q in self.Q.items():
            f = q["family"]
            # Keep a readable minimum. Long questions get a facing list of
            # evidence and terms with a link in each direction.
            sizes = (10.75, 10.35, 10, 9.7, 9.35, 9.1)
            for split, size in ((mode, pt) for mode in (False, True) for pt in sizes):
                page = Page(section, f + "   /   " + self.F[f]["name"] + "   /   " + self.question_codes[k])
                if k == next(iter(self.Q)):
                    page.mark("questions", "III. Questions", 0)
                if k == self.family_questions[f][0]:
                    page.mark("familyq." + f, f + "  " + self.F[f]["name"])
                page.mark("q." + k, self.question_codes[k] + "  " + q["name"], 2)
                page.heading(self.question_codes[k] + "   /   " + q["name"], q["question"],
                             size=size * 2.02)
                page.line("f." + f, "Chapter   /   " + f + "   " + self.C[f]["title"], BOLD, size * .86,
                          GREEN, after=7)
                rows = []
                for field, title, color in (("host", "HOST   /   Immune measurements", GREEN),
                                            ("clinical", "PATHOGEN   /   Clinical evidence", ORANGE),
                                            ("reading", "Interpretation", INK),
                                            ("boundary", "Where the evidence ends", SLATE)):
                    if q[field]:
                        row = Panel()
                        row.tag(title, color, after=3)
                        row.para(q[field], SANS, size, leading=size * 1.35)
                        rows.append(row)
                row = Panel()
                b = Panel(WIDTH - 20)
                b.para("Full question   /   " + q["link"], BOLD, size * .94, GREEN, after=3)
                b.para(self.info["links"][q["link"]], SANS, size * .91)
                if q.get("scope_note"):
                    b.gap(4)
                    b.para(q["scope_note"], SANS, size * .91, ORANGE)
                if q.get("paired_with"):
                    other = q["paired_with"]
                    b.gap(4)
                    b.line("q." + other, "Same two featured results   /   " + self.Q[other]["name"],
                           BOLD, size * .88, GREEN)
                if q["source_limit"]:
                    b.gap(4)
                    b.para(q["source_limit"], BOLD, size * .89, ORANGE)
                if k == self.synthesis[f]["entry"]:
                    b.gap(5)
                    b.line("worked." + f, "Worked comparison   /   " + self.synthesis[f]["title"],
                           BOLD, 9, GREEN, after=1)
                direct, related = build.shared_labels(q, self.O, self.S)
                for label, keys in (("Study present in both arms", direct), ("Included study", related)):
                    if keys:
                        b.gap(3)
                        b.para(label + "   /   " + "  ·  ".join(keys), BOLD, size * .84, SUB)
                for trace in self.traces.get(k, []):
                    b.gap(2)
                    b.line("seq." + trace, "Follow-up   /   " + self.followups[trace]["name"],
                           SANS, size * .85, GREEN, after=0)
                row.shade(b, PALE, 10)
                rows.append(row)
                row = Panel()
                pair = q["focus"]
                row.tag("Two results in detail   /   " + pair["relation"], GREEN, after=4)
                for oid in (pair["host"], pair["clinical"]):
                    obs = self.O[oid]
                    src = self.S[obs["source"]]
                    label = (self.obs_codes[oid] + "   /   " + ARM_SHORT[obs["arm"]] + "   /   " +
                             obs["outcome"] + "    ·    " + src["author"] + " " + src["year"] +
                             "    ·    " + obs["access"])
                    row.line("o." + oid, label, SANS, size * .90, ARM_COLOR[obs["arm"]], after=2)
                row.gap(3)
                row.para(pair["reading"], SANS, size, after=5)
                row.para("What would change this reading?", BOLD, size * .92, after=2)
                row.para(pair["change"], SANS, size * .95, SUB)
                rows.append(row)
                row = Panel()
                row.tag("Observations   /   H   Host      P   Pathogen      C   Context", SUB)
                for arm in build.ARMS:
                    for oid in q["observations"]:
                        if self.O[oid]["arm"] == arm:
                            self.observation_line(row, oid, size * .89)
                rows.append(row)
                row = Panel()
                row.rule(pad=4)
                row.tokens(((self.T[t]["label"], "t." + t, GREEN) for t in q["terms"]), size * .86)
                for other in q["related"]:
                    row.line("q." + other, self.question_codes[other] + "   " + self.Q[other]["name"],
                             SANS, size * .9, SUB, after=1.8)
                rows.append(row)
                if split:
                    refs = Page(section, self.question_codes[k] + "   /   Evidence and terms")
                    refs.mark("qrefs." + k)
                    refs.heading(self.question_codes[k] + "   /   Evidence and terms", q["name"])
                    refs.line("q." + k, "Return to the question and interpretation", BOLD, 10,
                              GREEN, after=16)
                    refs.distribute(rows[-2:], minimum=10, maximum=30)
                    forward = Panel()
                    forward.line("qrefs." + k, "Observations, dictionary terms and related questions",
                                 BOLD, 10, GREEN)
                    page.distribute(rows[:-2] + [forward], minimum=6, maximum=26)
                    if max(page.h, refs.h) > BODY + .01:
                        continue
                    self.store(page)
                    page = refs
                else:
                    page.distribute(rows, minimum=5.5, maximum=21)
                if page.h <= BODY + .01:
                    break
            else:
                raise ValueError("Question exceeds the two-page layout: " + k)
            self.store(page)

    @staticmethod
    def divide(heights, first, rest, separation):
        """Fit whole records and balance page endings within each chapter."""
        n = len(heights)
        cost, ends = [float("inf")] * n + [0], [n] * n
        for start in range(n-1, -1, -1):
            slack = first if start == 0 else rest
            for stop in range(start, n):
                slack -= heights[stop] + (separation if stop != start else 0)
                if slack < -.001:
                    break
                score = slack ** 2 + cost[stop+1]
                if score < cost[start]:
                    cost[start], ends[start] = score, stop + 1
        if cost[0] == float("inf"):
            i = next(i for i, h in enumerate(heights) if h > (first if i == 0 else rest) + .001)
            raise ValueError(f"Record {i + 1} too tall for a page ({heights[i]:.1f} pt)")
        pos = 0
        while pos < n:
            yield pos, ends[pos]
            pos = ends[pos]

    def pack(self, section, items, heading, label, *, separation=9, max_gap=38):
        first = Page(section, "")
        heading(first)
        for start, end in self.divide([item[1].h for item in items], BODY - first.h,
                                      BODY, separation):
            page = first if not start else Page(section, "")
            page.title = label(items[start][0], items[end-1][0])
            page.distribute([item[1] for item in items[start:end]], minimum=separation,
                            maximum=max_gap)
            self.store(page)

    def evidence_record(self, k, compact=False):
        o = self.O[k]
        s = self.S[o["source"]]
        color = ARM_COLOR[o["arm"]]
        p = Panel()
        p.mark("o." + k)
        p.rule(color, weight=1, pad=2)
        p.gap(3)
        p.tag("   /   ".join((self.obs_codes[k], o["arm"], o["role"], o["id"])), color, after=3)
        p.para(o["outcome"], SERIF, 13.2, leading=15.3, after=4)
        p.para(o["estimate"], BOLD, 10, color, after=4)
        for label, value in (("Comparison", o["contrast"]), ("Population", o["population"]),
                             ("Design", o["design"] + "   ·   " + o["setting"]),
                             ("Place and time", o["compartment"] + "   ·   " + o["window"]),
                             ("Denominator", o["denominator"]), ("Uncertainty", o["uncertainty"]),
                             ("Qualification", o["qualification"])):
            p.pair(label, value, after=1.7 if compact else 3.7)
        if k in self.data["plots"]:
            p.gap(2 if compact else 4)
            p.put(self.chart(k, WIDTH - 84), 81)
            p.gap(2 if compact else 4)
        p.gap(1)
        p.pair("Study", o["study"] + "   ·   " + o["access"], color=SUB, size=8.75)
        surname = s["author"] + (" " + s["year"] if s["year"] else "")
        pub = ("PMID " if s["id"].isnumeric() else "") + s["id"]
        if s.get("notice") or s.get("catalog_note"):
            pub += "   ·   See source note"
        p.line("s." + s["id"], self.sources[s["id"]] + "   /   " + surname + "   ·   " + pub,
               BOLD, 8.55, GREEN, after=3)
        p.pair("Locator", o["locator"], color=SUB, size=8.75, link=s["url"])
        if o.get("corroboration"):
            p.pair("Later check", o["corroboration"], color=SUB, size=8.75, link="s." + s["id"])
        if k in self.profile_obs:
            profile = self.profile_obs[k]
            p.line("setting." + profile, "Setting   /   " + self.profiles[profile]["name"],
                   SANS, 8.8, GREEN, after=1.8)
        if k in self.experiment_for:
            x = self.experiment_for[k]
            p.line("x." + x["id"], "Experiment   /   " + x["title"], SANS, 8.8, GREEN, after=1.8)
        for q in self.oq[k]:
            p.line("q." + q, self.question_codes[q] + "   /   " + self.Q[q]["name"],
                   SANS, 8.8, SUB, after=1.8)
        p.gap(4)
        p.tokens(((self.T[t]["label"], "t." + t, GREEN) for t in o["terms"]), 7.8, after=0)
        return p

    def evidence(self):
        section = "Part IV   /   Evidence"
        for f, family in self.F.items():
            title = f + "   /   " + family["name"]

            keys = [k for k in self.obs_codes if
                    (self.Q[self.oq[k][0]] if self.oq[k] else self.experiment_for[k])["family"] == f]
            pos = 0
            while pos < len(keys):
                # Start odd chapters with a worked interpretation alongside one complete record.
                end = pos + (1 if pos == 0 and len(keys) % 2 else 2)
                group = keys[pos:end]
                span = "–".join(self.obs_codes[k] for k in group)
                p = Page(section, title + "   /   " + span)
                if pos == 0:
                    if f == next(iter(self.F)):
                        p.mark("evidence", "IV. Evidence", 0)
                    p.mark("familye." + f, title)
                    if len(group) == 1:
                        p.heading(title, family["capability"], size=19.5)
                        p.para("Records follow their first question or their experiment. The locator opens "
                               "the report record. Follow the S number for links and source notes.",
                               SANS, 9.25, SUB, after=11)
                    else:
                        p.line("f." + f, family["capability"], HEAVY, 13.05, GREEN, after=7)
                parts = [self.evidence_record(k) for k in group]
                if len(parts) == 2 and p.h + sum(part.h for part in parts) + 11 > BODY:
                    parts = [self.evidence_record(k, compact=True) for k in group]
                    # Longer clinical records can require their own page. Keep all the
                    # evidence and its footnotes together, even when both have a chart.
                    if p.h + sum(part.h for part in parts) + 10 > BODY:
                        end = pos + 1
                        p.title = title + "   /   " + self.obs_codes[group[0]]
                        parts = [self.evidence_record(group[0])]
                if len(parts) == 1 and self.oq[group[0]]:
                    key = self.oq[group[0]][0]
                    q = self.Q[key]
                    inner = Panel(WIDTH - 24)
                    inner.tag(self.question_codes[key] + "   /   Reading this observation")
                    inner.line("q." + key, q["question"], SERIF, 12, after=6)
                    inner.para(q["reading"], SANS, 10.1, after=7)
                    inner.para(q["boundary"], SANS, 9.8, SUB)
                    panel = Panel()
                    panel.shade(inner)
                    if p.h + parts[0].h + panel.h + 10 <= BODY:
                        parts.append(panel)
                p.distribute(parts, minimum=10, maximum=60)
                self.store(p)
                pos = end

    @staticmethod
    def initials(keys, field):
        starters = {}
        for k in keys:
            starters.setdefault(field(k)[0].upper(), k)
        return starters

    @staticmethod
    def letter_links(p, start, prefix):
        p.gap(3)
        p.tokens(((letter, prefix + k, GREEN) for letter, k in start.items()), 10.5, pad=5.2, after=8)

    def definition(self, k, firsts):
        t = self.T[k]
        p = Panel()
        letter = t["label"][0].upper()
        p.mark("t." + k, letter if firsts[letter] == k else None)
        p.rule(pad=2)
        p.gap(2)
        p.para(t["label"], HEAVY, 11.35, leading=14, after=2)
        p.para("   /   ".join((t["type"].upper(), t["origin"], k)), BOLD, 7.75, GREEN, after=3)
        p.para(t["definition"], SANS, 9.75, after=3)
        if k in self.data["cell_index"]:
            row = self.data["cell_index"][k]
            oid = row["observation"]
            if k.startswith("cell."):
                p.pair("Cell guide", row["group"], link="cell-guide." + k, color=GREEN)
            label = "RNA screen only" if row["screen_only"] else "HOST result"
            p.line("o." + oid, f"{label}   /   {self.obs_codes[oid]}   /   {self.O[oid]['outcome']}",
                   BOLD, 8.8, ORANGE if row["screen_only"] else GREEN)
            if row["pairs"]:
                p.para("Select a partner for its link and controls", SANS, 8.5, SUB, after=2)
                p.tokens(((self.map_names[next(t for t in pair.split("~") if t != k)],
                           "cell-link." + pair, GREEN) for pair in row["pairs"]), 8.5, after=3)
            else:
                p.para("This function has no measured link to a specific cell in this edition.", SANS, 9, SUB,
                       after=3)
        if k == "fn.limit-damage":
            p.pair("Earlier entry", "Injury limitation also covered restraint of activation. "
                   "The two need separate measurements.", link="t.fn.limit-activation", color=GREEN)
        if k in self.data["function_coverage"]:
            r = self.data["function_coverage"][k]
            p.pair("Map links", f"{sum(r.values())} connected. A controlled comparison varied the input on "
                   f"{r['varied']} and measured a response on {r['response']} more. "
                   f"Other designs {r['other']}  ·  Related only {r['related']}  ·  Unmapped {r['unmapped']}.",
                   link="branches." + t["parent"], color=GREEN)
        if t.get("gap"):
            use = t["gap"]["question"]
            p.pair("Open question", t["gap"]["reason"], color=SUB)
            p.line("q." + use, self.Q[use]["name"], BOLD, 9, GREEN)
        if t.get("measurement"):
            note = t["measurement"]
            x = self.experiments[note["experiment"]]
            p.line("x." + x["id"], x["title"], BOLD, 9, GREEN)
            p.pair("Study limit", note["reason"], color=SUB)
        p.pair("Distinguish", t["apart"])
        p.pair("Also called", "  ·  ".join(t["aliases"]), color=SUB)
        parent = t.get("parent")
        if parent:
            if parent in self.F:
                p.pair("Family", parent + "   " + self.F[parent]["name"], link="f." + parent, color=GREEN)
            else:
                p.pair("Broader term", self.T[parent]["label"], link="t." + parent, color=GREEN)
        for ref in t["mappings"]:
            p.para("   ·   ".join((ref["relation"], ref["identifier"], ref["label"])),
                   BOLD, 8.35, SLATE, link=ref["url"], after=3)
            if ref["note"]:
                p.para(ref["note"], SANS, 8.85, after=3.5)
        obs = self.to.get(k, [])
        qs = self.tq.get(k, [])
        if qs or obs:
            tokens = [(self.question_codes[q], "q." + q, GREEN) for q in qs[:4]]
            tokens.extend((self.obs_codes[i], "o." + i, ARM_COLOR[self.O[i]["arm"]]) for i in obs[:8])
            if len(obs) > 8 or len(qs) > 4:
                tokens.append((f"Selection from {len(qs)} questions and {len(obs)} records", None, SUB))
            p.tokens(tokens, 7.9, after=0)
        if k in self.topic_terms:
            dest = self.topic_terms[k]
            p.line("event." + dest, "Clinical topic   /   " + self.topics[dest]["name"], SANS, 8.5, GREEN, after=2)
        if k in self.interventions:
            p.line("tx." + k, "Comparison   /   " + self.interventions[k]["group"], SANS, 8.5, GREEN, after=2)
        if k in self.disorder_terms:
            group = self.disorder_terms[k]
            p.line("dx." + group["id"], f"IUIS 2026   /   {group['name']}", SANS, 8.5, GREEN, after=2)
        for profile in self.profile_terms.get(k, []):
            p.line("setting." + profile, "Setting   /   " + self.profiles[profile]["name"],
                   SANS, 8.5, GREEN, after=2)
        return p

    def dictionary(self):
        section = "Part V   /   Dictionary"
        keys = sorted(self.T, key=lambda k: self.T[k]["label"].casefold())
        firsts = self.initials(keys, lambda k: self.T[k]["label"])

        def heading(p):
            p.mark("dictionary", "V. Dictionary", 0)
            p.heading("Part V   /   Terminology", "Dictionary",
                      "Q links identify questions that feature a term. E links point to observations. "
                      "The offline reader includes every use, the original wording where available and "
                      "the earlier inventory. A retained definition can lack a current observation.")
            p.para("Follow external identifiers to their reference records. A broader match can include "
                   "more than the named cells or tissue. A gene and its protein have separate records.",
                   SANS, 9.5, SUB, after=5)
            self.letter_links(p, firsts, "t.")

        def label(first, last):
            def short(k):
                word = self.T[k]["label"]
                return word if len(word) <= 26 else word[:25].strip() + "…"
            return short(first) + "   /   " + short(last)
        self.pack(section, [(k, self.definition(k, firsts)) for k in keys],
                  heading, label, separation=7.5, max_gap=28)

    def source_record(self, k, firsts):
        s = self.S[k]
        letter = s["author"][0].upper()
        p = Panel()
        p.mark("s." + k, letter if firsts[letter] == k else None)
        p.rule(pad=2)
        p.gap(2)
        title = self.sources[k] + "   /   " + s["author"]
        if s["year"]:
            title += "   " + s["year"]
        p.para(title, HEAVY, 11.25, GREEN, link=s["url"], after=4)
        p.para(s["title"], SANS, 9.85, leading=12.7, link=s["url"], after=4)
        p.para("   /   ".join(filter(None, (s["journal"], s["access"], s.get("kind")))),
               BOLD, 8.3, SUB, after=3)
        prefix = "PMID " if k.isnumeric() else ("Posted results  " if s["access"] == "Registry results" else "")
        ids = [(prefix + k, s["url"], GREEN)]
        if s["doi"]:
            ids.append(("DOI " + s["doi"], "https://doi.org/" + quote(s["doi"], safe="/:()"), GREEN))
        if s["pmc"]:
            ids.append((s["pmc"], "https://pmc.ncbi.nlm.nih.gov/articles/" + s["pmc"] + "/", GREEN))
        if s.get("reading"):
            ids.append(("Reading copy", s["reading"], GREEN))
        ids.extend((build.check_label(c), c["url"], GREEN) for c in s.get("checks", []))
        p.tokens(ids, 7.95)
        if s.get("notice"):
            pending = s.get("pending_correction")
            p.pair("Correction" if pending else "Source note",
                   ("Scope unresolved. " if pending else "") + s["notice"],
                   color=ORANGE, link=s.get("notice_url"))
        p.pair("Catalog note", s.get("catalog_note"), color=SLATE)
        if s["population_groups"]:
            p.pair("Population", ", ".join(s["population_groups"]) + "   /   " + s["population_basis"],
                   size=8.9)
        p.pair("Study setting", s["study_setting"], size=8.9)
        p.pair("MeSH ages", ", ".join(s["age_headings"]), color=SUB, size=8.65)
        if s.get("includes"):
            p.pair("Includes", "   ·   ".join(s["includes"]), color=SUB, size=8.65)
        links = [(reg, "r." + reg, SLATE) for reg in s["registrations"]]
        links.extend((self.obs_codes[o] + "   " + ARM_SHORT[self.O[o]["arm"]], "o." + o,
                      ARM_COLOR[self.O[o]["arm"]]) for o in self.so[k])
        p.tokens(links, 8.2, after=0)
        return p

    def source_register(self):
        firsts = self.initials(self.source_order, lambda k: self.S[k]["author"])

        def heading(p):
            p.mark("sources", "VI. Source register", 0)
            p.heading("Part VI   /   Publications and posted results", "Source register",
                      "Search by first author or registry sponsor. Select a title for the public record. "
                      "Select a source note for a linked notice when available. The E numbers return "
                      "to observations. The trial identifiers lead to their public registers.")
            p.para("A report can describe a subset, extension or pooled population. A registration may "
                   "have several reports. A MeSH age heading is a PubMed indexing term. Check it against "
                   "the study description before drawing a conclusion about age.", SANS, 9.7, SUB, after=4)
            self.letter_links(p, firsts, "s.")

        self.pack("Part VI   /   Source register",
                  [(k, self.source_record(k, firsts)) for k in self.source_order], heading,
                  lambda a, b: self.sources[a] + "–" + self.sources[b] + "   /   "
                  + self.S[a]["author"][:21] + " – " + self.S[b]["author"][:21],
                  separation=9.5)

    def registrations(self):
        def heading(p):
            p.mark("trials", "VII. Trial registrations", 0)
            p.heading("Part VII   /   Trial identifiers", "Trial registrations",
                      "The age and site fields refer to a registry listing. Actual participants, "
                      "analysis sets, centers and periods can differ between publications. Follow "
                      "each S number for the reports linked to this registration.")
            p.gap(6)

        items = []
        for k in sorted(self.R):
            r = self.R[k]
            p = Panel()
            p.mark("r." + k)
            p.rule(pad=2.5)
            p.gap(2)
            p.para(k, BOLD, 10.65, GREEN, link=r["url"], after=4)
            p.para(r["name"], SANS, 10.1, leading=13.1, after=5)
            p.pair("Eligibility", r["eligibility"], color=SUB)
            p.pair("Sites", r["sites"], color=SUB)
            for s in self.rs[k]:
                v = self.S[s]
                p.line("s." + s, self.sources[s] + "   /   " + v["author"] + "  " + v["year"],
                       BOLD, 8.7, SLATE, after=2)
            items.append((k, p))
        self.pack("Part VII   /   Trial registrations", items, heading,
                  lambda a, b: a + "   –   " + b)

    def populations(self):
        p = Page("Scope and credits", "Population coverage")
        p.mark("populations", "Who contributed to each family", 1)
        p.heading("Population coverage", "Who contributed to each family",
                  "Counts refer to reports. Each report appears once in a family even when it supplies "
                  "several observations. A report can cover several participant groups and families.")
        p.gap(12)
        xs = (169, 205, 243, 284, 331, 373, 414, 461, WIDTH)
        p.at(0, p.h, "Family", BOLD, 8.45, SUB)
        for pos, label in zip(xs, ("All", "Pre", "Preg", "Infant", "Child", "Adult", "Older", "No age", "No site")):
            p.at(pos - width(label, BOLD, 8.45), p.h, label, BOLD, 8.45, SUB)
        p.gap(15)
        for k in [*self.F, None]:
            reports = build.family_sources(k, self.data, self.O, self.S) if k else list(self.S.values())
            p.rule(pad=3.1)
            p.at(0, p.h, self.F[k]["name"] if k else "All distinct reports", BOLD, 9.25,
                 GREEN if k else INK, "f." + k if k else None)
            for pos, count in zip(xs, build.population_counts(reports)):
                font = SANS if k else BOLD
                val = str(count)
                p.at(pos - width(val, font, 9.3), p.h, val, font, 9.3)
            p.gap(14.4)
        p.rule(pad=9)
        for label, text in [
                ("Participant groups", "Pre covers prenatal tissue. Preg covers pregnancy or postpartum. "
                 "Infant includes toddlers and Child includes adolescents. The adult and older adult "
                 "columns can overlap. These descriptions refer to the reported population or registry "
                 "baseline. A particular measurement may have a narrower sample."),
                ("Missing details", "No age counts reports with no participant group recorded in this edition. "
                 "No site counts reports without a study location. These columns describe gaps in the "
                 "extraction. Enrollment criteria and PubMed age headings remain separate."),
                ("Reading across families", "A count of zero means that no included source has that group recorded "
                 "for this family. Use the offline coverage table to open the underlying list of reports. "
                 "The source register gives the group descriptions and reading level.")]:
            p.para(label, SERIF, 13.2, after=4)
            p.para(text, SANS, 9.85, SUB, after=10)
        self.store(p)

    def verification(self):
        review = self.data["verification"]
        n, rows, counts = len(review["records"]), review["pairs"], review["counts"]
        p = Page("Scope and credits", "Evidence review")
        p.mark("verification", "Evidence review", 1)
        p.heading("Evidence review", "What changed since v" + review["edition"] + "?",
                  f"Of the original {n} abstract-only observations, we checked {counts['article']} in "
                  f"articles or author manuscripts. Another {counts['additional']} have additional "
                  f"supporting material. Abstracts alone support the other {counts['abstract']}.")
        later = [k for k, o in self.O.items() if k not in review["records"] and o["access"] == "Abstract"]
        if later:
            p.line("later-abstracts", f"Abstract-only results outside this review   /   {len(later)}",
                   BOLD, 9, GREEN)
        p.gap(9)
        xs = (260, 335, 425, WIDTH)
        p.at(0, p.h, "Family", BOLD, 8.6, SUB)
        for pos, label in zip(xs, ("Baseline", "Article", "Additional", "Abstract")):
            p.at(pos - width(label, BOLD, 8.6), p.h, label, BOLD, 8.6, SUB)
        p.gap(15)
        for row in [*review["families"], dict(total=n, **counts)]:
            k = row.get("id")
            p.rule(pad=3.2)
            p.at(0, p.h, self.F[k]["name"] if k else "All distinct results", BOLD, 9.4,
                 GREEN if k else INK, "f." + k if k else None)
            for pos, label in zip(xs, ("total", "article", "additional", "abstract")):
                val, face = str(row[label]), SANS if k else BOLD
                p.at(pos - width(val, face, 9.4), p.h, val, face, 9.4)
            p.gap(14)
        p.rule(pad=8)
        p.para("Current families count each baseline observation once. A result can appear in several families. "
               "Additional material includes excerpts, tables, registry results, theses, meeting reports, "
               "reviews and summaries. Some estimates still appear only in an abstract. A summary of "
               "the same study adds no independent replication.", SANS, 9.9, SUB, after=10)
        p.para("Reports under correction review", SERIF, 14.8, after=5)
        status = Counter(r["status"] for r in review["notices"])
        p.para(f"Among the earlier reports carrying a warning, the scope of the correction was checked "
               f"for {status['Scope checked']} and remains uncertain for {status['Scope unresolved']}. "
               f"Of the reports previously withheld, {status['Restored']} returned to the atlas and "
               f"{status['Withheld']} remain withheld.", SANS, 10, after=7)
        p.tokens([("PMID " + row["source"] + "   /   " + row["status"],
                   "s." + row["source"] if row["records"] else "withheld",
                   ORANGE if row["status"] in ("Scope unresolved", "Withheld", "Later warning") else GREEN)
                  for row in review["notices"] + review["later_notices"]])
        self.store(p)

        if later:
            def abstract_heading(page):
                page.mark("later-abstracts", "Other abstract-only results", 1)
                page.heading("Evidence review", "Other abstract-only results",
                             f"These {len(later)} observations fall outside the fixed review of v{review['edition']}. "
                             "The available abstract can omit the number of samples, the precise comparator "
                             "or the uncertainty. Select a result to check its limits and source.")

            items = []
            for k in later:
                row = Panel()
                o = self.O[k]
                source = self.S[o["source"]]
                row.line("o." + k, f"{self.obs_codes[k]}   /   {o['outcome']}", BOLD, 9.5, GREEN, after=2)
                row.para(f"{source['author']} {source['year']}   ·   " + o["qualification"], SANS, 9.1, SUB)
                items.append((self.obs_codes[k], row))
            self.pack("Scope and credits", items, abstract_heading, lambda a, b: f"Abstracts   /   {a} to {b}")

        def heading(page):
            page.mark("revisited", "Original highlighted results", 1)
            remaining = sum(len(row["remaining"]) for row in rows)
            pairs = sum(bool(row["remaining"]) for row in rows)
            page.heading("Evidence review", "Original highlighted results",
                         f"Abstracts remain the sole source for {remaining} of the {sum(len(row['original']) for row in rows)} "
                         f"results under review across {pairs} of the {len(rows)} original pairs. "
                         "Links below lead to the same observations as in the earlier edition.")
        panels = []
        for row in rows:
            k = row["id"]
            item = Panel()
            item.rule()
            item.line("q." + k, self.question_codes[k] + "   /   " + self.Q[k]["name"],
                      BOLD, 10.5, GREEN, after=4)
            item.para(row["note"], SANS, 9.8, after=5)
            item.tokens([(self.obs_codes[i] + "   /   " + self.O[i]["arm"] + "   ·   " +
                          review["labels"][review["records"][i]], "o." + i,
                          ORANGE if i in row["remaining"] else GREEN) for i in row["original"]])
            panels.append((k, item))
        self.pack("Scope and credits", panels, heading, lambda a, b: "Original highlighted results")

    def notes(self):
        p = Page("Scope and credits", "Review decisions")
        p.mark("notes", "Scope and credits", 0)
        p.heading("Review decisions", "What this edition covers",
                  f"The atlas covers selected human studies across {len(self.F)} functional families. The "
                  "question list defines its scope. Coverage within each family is selective.")
        p.gap(7)
        p.para("Reading the two arms", SERIF, 15.6, after=5)
        p.para("One trial can measure a host response and follow participants for illness. "
               "Read the outcome and comparator to distinguish detection, symptoms, progression and "
               "recovery. When the immune measurement follows illness, the illness itself may have "
               "changed the result.", SANS, 10.35, after=7)
        p.para("Results retain the units, time window and reported uncertainty. A missing event count "
               "is unknown. Zero means the authors observed no events. This edition does not pool "
               "estimates or grade individual risk.", SANS, 10.35, after=13)
        p.para("How much of each report was read?", SERIF, 15.6, after=6)
        p.para("These counts describe reading depth. Check the source line for each result. "
               "Two results from one paper can rely on different material.", SANS, 10.35, after=8)
        levels = Counter(s["access"] for s in self.S.values()).most_common()
        length = (len(levels) + 1) // 2
        top = p.h
        for side, part in enumerate((levels[:length], levels[length:])):
            col = Panel(WIDTH / 2 - 8)
            for label, count in part:
                col.pair(f"{count:,}", label, col=31, size=9.55, after=3.1)
            p.put(col, x=(WIDTH / 2 + 8) * side, y=top)
        p.rule(pad=9)
        p.para("Withheld reports contribute no observations. Check the source register for corrections, "
               "ambiguities and overlapping analyses before reuse.", SANS, 10.1, SUB)
        p.gap(10)
        p.line("verification", "Evidence review   /   Changes since v" + self.data["verification"]["edition"],
               BOLD, 10.1, GREEN)
        p.line("revisited", "The original highlighted comparisons and their remaining uncertainties",
               BOLD, 10.1, GREEN)
        self.store(p)
        self.verification()

        def heading(page):
            page.mark("withheld", "Withheld reports", 1)
            page.heading("Review decisions", "Reports awaiting reconciliation",
                         "Each entry links to a primary report, a notice and the related question. "
                         "The final paragraph gives the check needed before inclusion.")

        items = []
        for v in self.data["review"]:
            p = Panel()
            p.rule()
            p.para(v["title"], BOLD, 10.3, link=v["url"], after=5)
            p.para(v["reason"], SANS, 9.9, after=4)
            p.para(v["resolve"], SANS, 9.7, SUB, after=6)
            p.tokens((("PMID " + v["source"], v["url"], GREEN),
                      ("Published notice", v["notice_url"], ORANGE),
                      (self.question_codes[v["entry"]] + "   " + self.Q[v["entry"]]["name"],
                       "q." + v["entry"], GREEN)))
            items.append((v["id"], p))
        if items:
            self.pack("Scope and credits", items, heading,
                      lambda a, b: "Reports awaiting reconciliation")
        self.populations()
        p = Page("Scope and credits", "Edition " + self.info["version"])
        p.mark("credits", "References and citation", 1)
        p.heading("Source roles", "References and citation",
                  "Cite primary reports for their findings. Use the atlas citation for the organization "
                  "of the evidence, editorial interpretations and definitions.")
        p.gap(6)
        for ref in self.info["references"]:
            p.para(ref["title"], BOLD, 10.1, GREEN, link=ref["url"], after=3)
            p.para(ref["date"] + "   /   " + ref["role"], SANS, 9.65, after=6.5)
        p.line("vocabularies", "Vocabulary credits and interpretation", BOLD, 10.2, GREEN, after=4)
        p.rule(pad=7)
        p.para("Companion materials", SERIF, 15, after=6)
        p.para("The self-contained reader, immune-atlas/index.html, supports search, comparisons and "
               "filtered exports. Its dictionary also links to the earlier inventory. Each earlier "
               "record retains its own status. Reuse of a study in this edition does not add a second "
               "sample. The coverage and source registers document the limits of the collection.",
               SANS, 10.25, after=9)
        p.para("The illustration on the cover is a schematic. The printed charts show selected "
               "within-study contrasts. Chart scales are local to a measurement. Q, E and S numbers "
               "serve this print edition. Use the stable text identifiers in the electronic records "
               "when comparing editions.", SANS, 10.25, after=17)
        b = Panel(WIDTH - 28)
        b.tag("Suggested citation")
        b.para("IKHIS. Human immune atlas. Research draft, edition " + self.info["version"] + ", "
               + self.info["date"] + ". Include the question or observation identifier and the primary "
               "report when citing an interpretation.", SERIF, 11.25, after=9)
        b.para("Catalog SHA-256   " + self.digest, SANS, 8.45, SUB)
        p.shade(b, PALE, 14)
        self.store(p)

        p = Page("Scope and credits", "Terminology")
        p.mark("vocabularies", "Vocabulary credits", 1)
        p.heading("Definition and reference", "Vocabulary credits",
                  "These references help locate concepts across resources. A vocabulary match tells us "
                  "what a term denotes. It does not supply evidence for the clinical interpretation.")
        notes = {
            "CL": "A cell identity may be broader than the state or tissue location in a report.",
            "UBERON": "An anatomical site identifies a structure. Assay material and specimen collection remain separate.",
            "GO": "A process, structure or function can describe part of the observation. A related process need not be measured directly.",
            "UniProtKB": "Reviewed human protein records are separate from encoding genes. An example is one member of a broader group.",
            "HGNC": "The gene identified in the human protein record. Expression, protein quantity and function are distinct measurements.",
            "MONDO": "The Mondo Disease Ontology identifies diagnoses. A broader code can omit treatment, subtype or study eligibility.",
            "RxNorm": "The ingredient identifier is independent of product, formulation and schedule. An ingredient cannot stand for an entire drug class."
        }
        rows = []
        for v in self.data["vocabularies"]:
            row = Panel()
            mappings = [m for t in self.T.values() for m in t["mappings"]
                        if m["identifier"].startswith(v["id"] + ":")]
            row.rule(pad=4)
            row.para(f"{v['name']}   /   {len(mappings)} links", BOLD, 10.6, GREEN,
                     link=v["url"], after=4)
            row.para(notes[v["id"]], SANS, 10, after=3)
            row.para("Reference   /   " + " · ".join(sorted({m["basis"] for m in mappings})),
                     SANS, 8.6, SUB)
            rows.append(row)
        credit = Panel()
        credit.para(self.info["terminology"], SANS, 9, SUB)
        p.gap(12)
        p.distribute(rows + [credit], minimum=5, maximum=23)
        self.store(p)

    def layout(self):
        self.start()
        for k in self.F:
            self.chapter(k)
            self.worked_comparison(k)
        self.experiment_guide()
        self.clinical()
        self.event_guide()
        self.settings()
        self.conditions()
        self.treatment_guide()
        self.followup()
        self.questions()
        self.evidence()
        self.dictionary()
        self.source_register()
        self.registrations()
        self.notes()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=OUTPUT)
    parser.add_argument("--font-dir", type=Path)
    parser.add_argument("--check", action="store_true", help="Regenerate in memory and compare bytes.")
    args = parser.parse_args()
    fonts(args.font_dir)
    book = Book(build.validate(build.collection()))
    book.layout()
    stream = BytesIO()
    book.render(stream)
    result = stream.getvalue()
    if args.check:
        if not args.out.exists() or args.out.read_bytes() != result:
            raise SystemExit(f"PDF differs from {args.out}. Check source, ReportLab and fonts.")
    else:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_bytes(result)
    print(f"{len(book.pages)} pages, {len(book.pointers)} internal destinations. "
          f"SHA-256 {hashlib.sha256(result).hexdigest()}")


if __name__ == "__main__":
    main()
