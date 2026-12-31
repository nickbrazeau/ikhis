"""Deterministic routing for a diagram with fixed biological landmarks.

The lattice occupies the space between labels. Short links get a direct line.
For the remaining links we minimize distance, turns, crossings and shared ink.
This layout never changes the identity or meaning of a relationship.
"""
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from functools import lru_cache
from heapq import heappop, heappush
from math import hypot

COLUMNS, MAX_ROWS = 6, 9
# Leave space for labeled local links and a vertical route on either side.
DX, DY = 426, 214
# A half-region offset for the short row must preserve the routing lattice.
W, H = (COLUMNS+2) * DX, MAX_ROWS * DY + 306
REGION_ROWS = (5, 5, 4)
WIDTH, HEIGHT = max(REGION_ROWS) * W, len(REGION_ROWS) * H
LEFT, TOP = 3 * DX // 2, 272
HALF_W, HALF_H = 79, 28
HORIZONTAL, VERTICAL = 1, 2
# Diagonal links enter at x ±66. Reserve the outermost north/south ports
# on that same pitch so the arrowheads still have separate landing points.
VERTICAL_PORTS = (0, 13, -13, 26, -26, 39, -39, 52, -52, 65, -65)
SIDE_PORTS = (0, 12, -12, 24, -24)


def left(region):
    """Center shorter rows in the common coordinate space."""
    return (WIDTH - REGION_ROWS[region["row"]] * W) // 2 + region["col"] * W


def positions(regions, nodes):
    """Share one lattice across regions so neighboring tracks stay well separated."""
    centers = {}
    for key, node in nodes.items():
        region = regions[node["family"]]
        centers[key] = (left(region) + LEFT + node["col"] * DX,
                        region["row"] * H + TOP + node["row"] * DY)
    return centers


def unit(a, b):
    x, y = b[0] - a[0], b[1] - a[1]
    length = hypot(x, y)
    return x / length, y / length


def inset(a, b):
    dx, dy = unit(a, b)
    s = min((HALF_W+4) / (abs(dx) or .001), (HALF_H+5) / (abs(dy) or .001))
    return round(a[0]+s*dx), round(a[1]+s*dy)


def rectangle(p, hw, hh):
    x, y = p
    return x - hw, y - hh, x + hw, y + hh


def overlap(first, second, margin=0):
    x, y, r, b = first
    l2, t2, r2, b2 = second
    return x < r2+margin and r > l2-margin and y < b2+margin and b > t2-margin


def tidy(points):
    out = []
    for x, y in points:
        if out and (x, y) == out[-1]:
            continue
        if len(out) >= 2:
            (a, b), (u, v) = out[-2:]
            if (x == u == a) or (y == v == b):
                out.pop()
        out.append((x, y))
    return out


def between(values, low, high):
    return values[bisect_left(values, low):bisect_right(values, high)]


class Obstructions:
    """Index labels and line segments by their grid cells for local collision tests."""

    def __init__(self):
        self.bins = defaultdict(dict)

    @staticmethod
    def cells(box, margin=0):
        x, y, r, b = box
        for i in range(int((x-margin)//DX), int((r+margin)//DX)+1):
            for j in range(int((y-margin)//DY), int((b+margin)//DY)+1):
                yield i, j

    def place(self, key, box, value):
        for cell in self.cells(box):
            self.bins[cell][key] = value

    def remove(self, key, box):
        for cell in self.cells(box):
            del self.bins[cell][key]

    def near(self, box):
        matches = {}
        for cell in self.cells(box, 3):
            matches.update(self.bins[cell])
        return matches.values()


class Router:
    def __init__(self, centers, headers, busy):
        self.centers = centers
        self.busy = busy
        self.plates = [rectangle(p, HALF_W+2, HALF_H+1) for p in centers.values()] + headers
        self.labels = Obstructions()
        self.tracks = Obstructions()
        self.occupied = set()
        self.ink = defaultdict(int)
        self.ports = set()
        self.used_steps = set()
        # Several tracks between neighboring concepts, with a wider space at
        # region boundaries. Offsets let two edges enter a node independently.
        # Continue the same pitch through the wider gutters. A separate grid
        # there would cross arrowheads in the staggered bottom row.
        self.xs = sorted({x+offset for x in range(DX//2, WIDTH, DX)
                          for offset in (-213, -201, -189, -177, -165, -153, -141, -129, -117, -104, -94, *VERTICAL_PORTS[:5],
                                         94, 104, 117, 129, 141, 153, 165, 177, 189, 201, 213)
                          if 0 < x+offset < WIDTH}
                         | {x+i for x, y in busy for i in VERTICAL_PORTS})
        self.ys = sorted({y+offset for x, y in centers.values()
                          for offset in (-168, -156, -144, -132, -120, -107, -94, -82, -70, -58, -46, *SIDE_PORTS[:3],
                                         46, 58, 70, 82, 94, 107, 120, 132, 144, 156, 168)}
                         | {y+i for x, y in busy for i in SIDE_PORTS}
                         | {m*H+i for m in range(len(REGION_ROWS)+1) for i in range(-72, 31, 12)
                            if 0 < m*H+i < HEIGHT})
        for rect in self.plates:
            self.reserve(rect)
            self.labels.place(rect, rect, (rect, 3))

    def reserve(self, rect):
        x, y, right, bottom = rect
        for u in between(self.xs, x-4, right+4):
            for v in between(self.ys, y-4, bottom+4):
                self.occupied.add((u, v))

    def mark(self, key, points):
        for i, ((u, v), (x, y)) in enumerate(zip(points, points[1:])):
            rect = min(x, u), min(y, v), max(x, u), max(y, v)
            self.tracks.place((key, i), rect, (key, (u, v), (x, y)))
            # Reserve segments in both directions. Two lines can cross at a
            # bend, but sharing even one lattice step obscures their identity.
            if x == u or y == v:
                grid = ([(x, r) for r in between(self.ys, min(v, y), max(v, y))] if x == u else
                        [(c, y) for c in between(self.xs, min(u, x), max(u, x))])
                for a, b in zip(grid, grid[1:]):
                    self.used_steps.update(((a, b), (b, a)))
            for c in between(self.xs, min(u, x)-9, max(x, u)+9):
                for r in between(self.ys, min(v, y)-8, max(y, v)+8):
                    if x == u:
                        self.ink[c, r] |= VERTICAL
                    elif y == v:
                        self.ink[c, r] |= HORIZONTAL
                    elif abs((r-v) - (y-v)*(c-u)/(x-u)) < 16:
                        self.ink[c, r] |= 4

    def build(self):
        self.steps = {}
        for i, x in enumerate(self.xs):
            for j, y in enumerate(self.ys):
                if (x, y) in self.occupied:
                    continue
                candidates = ((u, y, HORIZONTAL, abs(u-x)) for u in self.xs[max(0, i-1):i+2] if u != x)
                moves = list(candidates) + [(x, v, VERTICAL, abs(v-y))
                                             for v in self.ys[max(0, j-1):j+2] if v != y]
                self.steps[x, y] = [((u, v), k, d) for u, v, k, d in moves
                                    if (u, v) not in self.occupied]

    def approaches(self, point):
        x, y = point
        busy = point in self.busy
        for sign in (1, -1):
            for off in SIDE_PORTS if busy else SIDE_PORTS[:3]:
                yield ((x+94*sign, y+off), HORIZONTAL), (x+83*sign, y+off)
            for off in VERTICAL_PORTS if busy else VERTICAL_PORTS[:5]:
                # The short run into a north/south port crosses one grid step.
                # It is outside the search loop, so check it at both ends here.
                if ((x+off, y+58*sign), (x+off, y+46*sign)) in self.used_steps:
                    continue
                yield ((x+off, y+58*sign), VERTICAL), (x+off, y+33*sign)

    def route(self, a, b):
        to = dict(self.approaches(b))
        start = dict(self.approaches(a))
        costs, prev, queue, settled = {}, {}, [], set()
        tx, ty = b

        def push(k, parent, cost):
            if cost >= costs.get(k, float("inf")) or k in settled:
                return
            (x, y), axis = k
            costs[k], prev[k] = cost, parent
            # A weighted Manhattan heuristic favors a short route through
            # the gutters. Geometry and port constraints remain mandatory.
            remain = max(0, abs(tx-x)-94) + max(0, abs(ty-y)-58)
            heappush(queue, (cost+1.6*remain, cost, k))

        def penalty(point, axis):
            ink = self.ink.get(point, 0)
            return 25 if ink & axis else 12 if ink else 0

        for k, port in start.items():
            point, axis = k
            if point in self.steps and point not in self.occupied and port not in self.ports:
                push(k, None, penalty(point, axis))
        best = float("inf")
        end = None
        while queue:
            score, cost, k = heappop(queue)
            if score >= best:
                break
            if cost > costs[k]:
                continue
            settled.add(k)
            (x, y), axis = k
            for terminal_axis in (HORIZONTAL, VERTICAL):
                port = to.get(((x, y), terminal_axis))
                if port and port not in self.ports:
                    value = cost + (52 if axis != terminal_axis else 0)
                    if value < best:
                        best, end = value, (k, port)
            for point, direction, d in self.steps[x, y]:
                if point in self.occupied or (k[0], point) in self.used_steps:
                    continue
                step = d + (52 if direction != axis else 0) + penalty(point, direction)
                push((point, direction), k, cost + step)
        if not end:
            raise ValueError(f"Cannot route from {a} to {b}")
        k, port = end
        points = [port]
        while k:
            points.append(k[0])
            if prev[k] is None:
                points.append(start[k])
            k = prev[k]
        points = tidy(points[::-1])
        self.ports.update((points[0], points[-1]))
        return points

    def label(self, key, points, width, *, reflow=False):
        """Reserve a horizontal name, avoiding all node labels and earlier verbs."""
        options = []
        w = width + 11
        for i, (a, b) in enumerate(zip(points, points[1:])):
            dx, dy = b[0]-a[0], b[1]-a[1]
            length = hypot(dx, dy)
            if length < 37:
                continue
            horiz = not dy
            room = w if horiz else 32
            base = max(0, room+25-length) * 3 + i*3
            fractions = (.50, .34, .66, .20, .80, .10, .90)
            if reflow:
                # Search from the midpoint outwards when an intervening line
                # leaves a gap between the normal candidate positions.
                fractions = (.5 + sign * d / length for d in range(0, int(length/2), 3)
                             for sign in (1, -1))
            for f in fractions:
                x, y = round(a[0]+dx*f), round(a[1]+dy*f)
                if not .49 <= f <= .51 and length*min(f, 1-f) < (12 if reflow else room*.50 + 10):
                    continue
                score = base + abs(f-.5)*45
                for sx, sy, move in ([(0, -13, 0), (0, 14, 3), (0, 0, 12)] if horiz else
                                     [(0, 0, 0), (int(w/2)+6, 0, 15), (-int(w/2)-6, 0, 15)]):
                    c = x+sx, y+sy
                    rect = rectangle(c, w/2, 10)
                    if rect[0] < 5 or rect[1] < 5 or rect[2] > WIDTH-5 or rect[3] > HEIGHT-5:
                        continue
                    if any(overlap(rect, r, space) for r, space in self.labels.near(rect)):
                        continue
                    # Avoid covering the end of a shaft or the elbow of a different line.
                    cuts = sum(1 for other, u, v in self.tracks.near(rect)
                               if other != key and cuts_box(u, v, rect))
                    options.append((cuts, score + move, c, rect))
                    if (reflow and not cuts) or options[-1][:2] == (0, 0):
                        return self.place(key, c, rect)
        if not options:
            raise ValueError(f"No room for a label of width {width} on {points}")
        return self.place(key, *min(options)[2:])

    def place(self, key, center, rect):
        self.reserve(rect)
        self.labels.place(key, rect, (rect, 2))
        return center


@lru_cache(maxsize=4)
def layout(coordinates, headers, pairs):
    centers = dict(coordinates)
    degree = Counter(k for key, _ in pairs for k in key)
    router = Router(centers, list(headers), {centers[k] for k, n in degree.items() if n >= 8})
    for k, n in degree.items():
        if n >= 16:
            rect = rectangle(centers[k], 117, 76)
            router.labels.place(k, rect, (rect, 3))
    routes = {}
    indirect = []
    diagonals = set()
    for key, width in pairs:
        a, b = [centers[k] for k in key]
        dx, dy = abs(b[0]-a[0]), abs(b[1]-a[1])
        midpoint = (a[0]+b[0], a[1]+b[1])
        if dx <= DX and dy <= DY and midpoint not in diagonals:
            path = [inset(a, b), inset(b, a)]
            router.ports.update(path)
            if dx and dy:
                diagonals.add(midpoint)
                # A diagonal lands one pixel from the last vertical port.
                for (x, y), (u, v) in zip((a, b), path):
                    router.ports.add((x+(65 if u > x else -65), v))
            routes[key] = path, router.label(key, path, width)
            router.mark(key, path)
        else:
            # Give busy nodes early access to a port, but leave local
            # comparisons room for labels before long cross-region tracks.
            hub = max(degree[k] for k in key) >= 20
            indirect.append(((dx+dy) * (1 if hub else 3), key, width))
    router.build()
    for _, key, width in sorted(indirect):
        a, b = [centers[k] for k in key]
        points = router.route(a, b)
        routes[key] = points, router.label(key, points, width)
        router.mark(key, points)
    # A later long route can cross a previously chosen caption. Reposition
    # that caption after every track is fixed, without moving its endpoints.
    widths = dict(pairs)
    for key, (points, center) in routes.items():
        rect = rectangle(center, (widths[key]+11)/2, 10)
        if any(k != key and cuts_box(a, b, rect) for k, a, b in router.tracks.near(rect)):
            router.labels.remove(key, rect)
            routes[key] = points, router.label(key, points, widths[key], reflow=True)
    return routes


def cuts_box(a, b, rect):
    """Clip a segment against both axes of a closed rectangle."""
    lo, hi = 0, 1
    left, top, right, bottom = rect
    for p, q, low, high in zip(a, b, (left, top), (right, bottom)):
        if p == q:
            if p < low or p > high:
                return False
        else:
            lower, upper = sorted(((low-p)/(q-p), (high-p)/(q-p)))
            lo, hi = max(lo, lower), min(hi, upper)
            if lo > hi:
                return False
    return True
