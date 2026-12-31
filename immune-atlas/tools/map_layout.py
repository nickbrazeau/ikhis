"""Deterministic routing for a diagram with fixed biological landmarks.

The lattice occupies the space between labels. Short links get a direct line.
For the remaining links we minimize distance, turns, crossings and shared ink.
This layout never changes the identity or meaning of a relationship.
"""
from bisect import bisect_left, bisect_right
from collections import defaultdict
from functools import lru_cache
from heapq import heappop, heappush
from math import hypot

COLUMNS, MAX_ROWS = 6, 7
# Leave space for labeled local links and a vertical route on either side.
DX, DY = 330, 166
# A half-region offset for the short row must preserve the routing lattice.
W, H = (COLUMNS+2) * DX, MAX_ROWS * DY + 306
REGION_ROWS = (5, 5, 4)
WIDTH, HEIGHT = max(REGION_ROWS) * W, len(REGION_ROWS) * H
LEFT, TOP = 3 * DX // 2, 272
HALF_W, HALF_H = 79, 28
HORIZONTAL, VERTICAL = 1, 2
# Keep ports apart from the diagonal links that enter at ±56.
VERTICAL_PORTS = (0, 21, -21, 42, -42)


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


class Router:
    def __init__(self, centers, headers):
        self.centers = centers
        self.plates = [rectangle(p, HALF_W+2, HALF_H+1) for p in centers.values()] + headers
        self.captions = []
        self.tracks = []
        self.occupied = {}
        self.ink = defaultdict(int)
        self.ports = set()
        self.used_steps = set()
        # Several tracks between neighboring concepts, with a wider space at
        # region boundaries. Offsets let two edges enter a node independently.
        # Continue the same pitch through the wider gutters. A separate grid
        # there would cross arrowheads in the staggered bottom row.
        self.xs = sorted({x+offset for x in range(DX//2, WIDTH, DX)
                          for offset in (-165, -153, -141, -129, -117, -104, -94, *VERTICAL_PORTS,
                                         94, 104, 117, 129, 141, 153, 165)
                          if 0 < x+offset < WIDTH})
        self.ys = sorted({y+offset for x, y in centers.values()
                          for offset in (-120, -108, -96, -83, -70, -58, -46, -15, 0, 15,
                                         46, 58, 70, 83, 96, 108, 120)}
                         | {m*H+i for m in range(len(REGION_ROWS)+1) for i in range(-72, 31, 12)
                            if 0 < m*H+i < HEIGHT})
        for rect in self.plates:
            self.reserve(rect, 0)

    def reserve(self, rect, weight):
        x, y, right, bottom = rect
        for u in between(self.xs, x-4, right+4):
            for v in between(self.ys, y-4, bottom+4):
                if not weight or (u, v) not in self.occupied:
                    self.occupied[u, v] = weight

    def mark(self, points):
        for (u, v), (x, y) in zip(points, points[1:]):
            self.tracks.append(((u, v), (x, y)))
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
                if self.occupied.get((x, y)) == 0:
                    continue
                candidates = ((u, y, HORIZONTAL, abs(u-x)) for u in self.xs[max(0, i-1):i+2] if u != x)
                moves = list(candidates) + [(x, v, VERTICAL, abs(v-y))
                                             for v in self.ys[max(0, j-1):j+2] if v != y]
                self.steps[x, y] = [((u, v), k, d) for u, v, k, d in moves
                                    if self.occupied.get((u, v)) != 0]

    def approaches(self, point):
        x, y = point
        for sign in (1, -1):
            for off in (0, 15, -15):
                yield ((x+94*sign, y+off), HORIZONTAL), (x+83*sign, y+off)
            for off in VERTICAL_PORTS:
                # The short run into a north/south port crosses one grid step.
                # It is outside the search loop, so check it at both ends here.
                if ((x+off, y+58*sign), (x+off, y+46*sign)) in self.used_steps:
                    continue
                yield ((x+off, y+58*sign), VERTICAL), (x+off, y+33*sign)

    def route(self, a, b):
        to = dict(self.approaches(b))
        start = dict(self.approaches(a))
        costs, prev, queue = {}, {}, []
        tx, ty = b

        def push(k, parent, cost):
            if cost >= costs.get(k, float("inf")):
                return
            (x, y), axis = k
            costs[k], prev[k] = cost, parent
            # Lower bound on the remaining distance to any port.
            remain = max(0, abs(tx-x)-94) + max(0, abs(ty-y)-58)
            heappush(queue, (cost+remain, cost, k))

        def penalty(point, axis):
            ink = self.ink.get(point, 0)
            return self.occupied.get(point, 0) + (1350 if ink & axis else 48 if ink else 0)

        for k, port in start.items():
            point, axis = k
            if point in self.steps and port not in self.ports:
                push(k, None, penalty(point, axis))
        best = float("inf")
        end = None
        while queue:
            score, cost, k = heappop(queue)
            if score >= best:
                break
            if cost > costs[k]:
                continue
            (x, y), axis = k
            for terminal_axis in (HORIZONTAL, VERTICAL):
                port = to.get(((x, y), terminal_axis))
                if port and port not in self.ports:
                    value = cost + (52 if axis != terminal_axis else 0)
                    if value < best:
                        best, end = value, (k, port)
            for point, direction, d in self.steps[x, y]:
                if (k[0], point) in self.used_steps:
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

    def label(self, points, width, *, reflow=False):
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
                if not .49 <= f <= .51 and length*min(f, 1-f) < room*.50 + 10:
                    continue
                score = base + abs(f-.5)*45
                for sx, sy, move in ([(0, -13, 0), (0, 14, 3), (0, 0, 12)] if horiz else
                                     [(0, 0, 0), (int(w/2)+6, 0, 15), (-int(w/2)-6, 0, 15)]):
                    c = x+sx, y+sy
                    rect = rectangle(c, w/2, 10)
                    if rect[0] < 5 or rect[1] < 5 or rect[2] > WIDTH-5 or rect[3] > HEIGHT-5:
                        continue
                    if any(overlap(rect, r, 3) for r in self.plates):
                        continue
                    if any(overlap(rect, r, 2) for r in self.captions):
                        continue
                    # Avoid covering the end of a shaft or the elbow of a different line.
                    cuts = 0
                    for u, v in self.tracks:
                        left, right = sorted((u[0], v[0]))
                        top, bottom = sorted((u[1], v[1]))
                        if overlap(rect, (left, top, right, bottom), 1) and cuts_box(u, v, rect):
                            cuts += 1
                    options.append((cuts, score + move, c, rect))
                    if (reflow and not cuts) or options[-1][:2] == (0, 0):
                        return self.place(c, rect)
        if not options:
            raise ValueError(f"No room for a label of width {width} on {points}")
        return self.place(*min(options)[2:])

    def place(self, center, rect):
        self.reserve(rect, 9000)
        self.captions.append(rect)
        return center


@lru_cache(maxsize=4)
def layout(coordinates, headers, pairs):
    centers = dict(coordinates)
    router = Router(centers, list(headers))
    routes = {}
    indirect = []
    for key, width in pairs:
        a, b = [centers[k] for k in key]
        dx, dy = abs(b[0]-a[0]), abs(b[1]-a[1])
        if dx <= DX and dy <= DY:
            path = [inset(a, b), inset(b, a)]
            router.ports.update(path)
            routes[key] = path, router.label(path, width)
            router.mark(path)
        else:
            indirect.append((dx+dy, key, width))
    router.build()
    for _, key, width in sorted(indirect):
        a, b = [centers[k] for k in key]
        points = router.route(a, b)
        routes[key] = points, router.label(points, width)
        router.mark(points)
    # A later long route can cross a previously chosen caption. Reposition
    # that caption after every track is fixed, without moving its endpoints.
    all_tracks = [(k, a, b) for k, (p, _) in routes.items() for a, b in zip(p, p[1:])]
    widths = dict(pairs)
    for i, (key, (points, center)) in enumerate(routes.items()):
        rect = router.captions[i]
        if any(k != key and cuts_box(a, b, rect) for k, a, b in all_tracks):
            router.tracks = [(a, b) for k, a, b in all_tracks if k != key]
            router.captions[i] = (0, 0, 0, 0)
            routes[key] = points, router.label(points, widths[key], reflow=True)
            router.captions[i] = router.captions.pop()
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
