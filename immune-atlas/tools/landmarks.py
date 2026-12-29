"""Original vector landmarks for the overview and the large-format network.

All geometry lives in a 164 by 126 drawing space. These are illustrative
silhouettes, not micrographs or representations of molecular structure.
"""
from math import cos, sin, pi

INK = "#244957"
SEA, PALE, AQUA = "#168984", "#d4efea", "#8bd1c4"
BLUE, SKY, LIGHT = "#4362a1", "#a6c8ed", "#e0ecfa"
PINK, ROSE, BLUSH = "#a93e59", "#ed99a4", "#fce7e5"
VIOLET, LILAC, MIST = "#734988", "#c7a3d8", "#f2e6f5"
RUST, GOLD, CREAM = "#a95c23", "#efb859", "#ffebbe"
WHITE = "#fffefa"


def paint(fill, stroke, w):
    return f'fill="{fill}" stroke="{stroke}" stroke-width="{w}"'


def path(d, fill="none", ink=INK, w=1.75):
    return f'<path d="{d}" {paint(fill, ink, w)}/>'


def dot(x, y, r, fill, ink="none", w=1.4):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" {paint(fill, ink, w)}/>'


def ellipse(x, y, a, b, fill, ink="none", w=1.6, tilt=0):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" '
            f'transform="rotate({tilt} {x} {y})" {paint(fill, ink, w)}/>')


def place(item, x=0, y=0, scale=1, angle=0):
    return f'<g transform="translate({x} {y}) rotate({angle}) scale({scale})">{item}</g>'


def flecks(color, points, size=1.25):
    return "".join(dot(x, y, r[0] if r else size, color) for x, y, *r in points)


def lymph(x, y, r, colors=(BLUE, SKY, LIGHT), angle=0, receptors=False):
    a, b, c = colors
    cell = (dot(0, 0, 30, c, a, 1.9)
            + path("M-23 13A26 26 0 0 1 -15 -21M20 17Q13 25 4 26", "none", b, 2.6)
            + path("M-18 2C-20 -13 -6 -22 6 -19C21 -15 24 -4 18 1Q12 5 13 11C9 23 -17 21 -18 2Z",
                   b, a, 1.35)
            + path("M-10 10Q-15 4 -13 -5M-7 -12Q0 -18 8 -13", "none", a, 1.3)
            + flecks(a, [(21, 10), (17, 16, 2.4), (-4, -5, 2), (5, 5, 1.2),
                         (7, -2), (-8, 3, 1.5), (1, -24), (23, 4), (-16, 19)]))
    if receptors:
        for i in range(9):
            cell += place(path("M0 -30V-36L-4 -40M0 -36L4 -40", "none", a, 2), angle=i * 40)
    return place(cell, x, y, r / 30, angle)


def red_cell(x, y, angle, s=1):
    d = (ellipse(0, 0, 15, 10, ROSE, PINK, 1.6)
         + ellipse(0, 0, 8.4, 4.7, BLUSH)
         + path("M-8 0C-6 -6 6 -6 8 -1", "none", PINK, 1.2))
    return place(d, x, y, s, angle)


def renewal():
    granulocyte = (
        path("M-33 -5C-34 -27 -16 -36 4 -33C23 -35 36 -15 32 2C35 24 17 34 1 33C-21 36 -35 17 -33 -5Z",
             BLUSH, PINK, 2)
        + path("M-15 2L-1 -9L11 11", "none", VIOLET, 4)
        + ellipse(-16, 5, 9, 14, LILAC, VIOLET, 1.5, 14)
        + ellipse(0, -13, 13, 8.5, LILAC, VIOLET, 1.5, 7)
        + ellipse(14, 7, 9, 14, LILAC, VIOLET, 1.5, 36)
        + flecks(PINK, [(16, -17), (20, -13, 2), (-12, -22), (5, 24, 2), (23, 15),
                        (-12, 22, 2), (-6, 18), (-2, 24), (-23, -10), (26, -5),
                        (-20, -14, 2), (2, 12), (-4, 8), (-7, 1), (7, -27)]))
    return (red_cell(40, 91, 31, 1.18) + red_cell(132, 41, 36, .9)
            + red_cell(61, 21, -27, .8) + lymph(51, 50, 25, (VIOLET, LILAC, MIST), -23)
            + place(granulocyte, 96, 72, 1.13, -18)
            + flecks(PINK, [(70, 103, 2.2), (23, 67, 3.1), (91, 22, 2.2), (101, 28, 1.7),
                            (144, 76, 2.7), (138, 86), (128, 97)]))


def barriers():
    s = path("M13 34Q38 25 60 30T105 29T151 25L150 39Q115 48 81 42T13 46Z", PALE, "none")
    s += path("M14 30Q36 20 60 26T107 25T150 21", "none", SEA, 1.7)
    for i in range(5):
        x, y = 21 + i * 24, [1, -2, 0, 3, 0][i]
        if i == 2:
            c = (path("M2 49Q-2 69 6 78L8 96Q13 100 18 96L20 77Q27 70 23 49Z", CREAM, RUST)
                 + ellipse(13, 85, 4, 8, GOLD, RUST, 1.2)
                 + flecks(GOLD, [(7, 56, 3.5), (16, 56, 4), (11, 64, 4), (18, 68, 3), (9, 72, 3)]))
        else:
            c = (path("M1 49Q11 46 23 49L24 94Q20 102 13 98Q2 103 1 96Z",
                      PALE if i % 2 else "#b9e2d7", SEA)
                 + ellipse(12, 79 - i, 6, 11, AQUA, SEA, 1.3, -6 if i % 2 else 8)
                 + path("M5 52L5 66", "none", WHITE, 2))
            for j in range(5):
                c += path(f"M{3+4*j} 48q0 -6 {4+j%2} -12", "none", SEA, 1.5)
        s += place(c, x, y)
    s += path("M15 104Q84 109 147 104M21 109Q81 113 142 109", "none", SEA, 1.4)
    return s + flecks(SEA, [(23, 14, 1.9), (60, 35), (92, 15, 2.2), (108, 34, 2.3),
                             (70, 44, 2), (46, 32, 1.6), (128, 12, 2)])


def dendrite():
    d = ("M-27,-10Q-32,-17 -51,-17Q-39,-22 -33,-21Q-38,-35 -44,-43"
         "Q-33,-38 -21,-25Q-19,-36 -14,-50Q-13,-33 -7,-30Q-1,-38 9,-43"
         "Q5,-37 8,-28Q19,-36 25,-49Q26,-34 20,-21Q33,-28 45,-26"
         "Q33,-20 31,-16Q40,-16 56,-9Q38,-9 31,0Q47,1 52,6"
         "Q30,7 26,13Q36,21 47,34Q30,24 21,24Q24,32 15,49Q16,29 7,29"
         "Q-2,37 -5,51Q-8,39 -7,29Q-19,30 -29,43Q-27,30 -21,21"
         "Q-39,24 -51,30Q-46,20 -30,10Q-37,5 -52,5Q-38,1 -27,-10Z")
    return (path(d, CREAM, RUST, 1.9)
            + path("M-15 2C-20 -9 -9 -19 4 -15C13 -17 23 -5 13 1Q7 4 5 13C1 21 -13 16 -15 2Z",
                   GOLD, RUST, 1.5)
            + path("M-10 -3Q-6 -14 4 -11", "none", CREAM, 2)
            + flecks(RUST, [(-20, -14), (13, -18, 2), (20, 9, 1.6), (-2, 20), (-20, 10, 1.6),
                            (22, -6), (5, -7, 1.6), (-6, 5), (-6, -22)]))


def sensing():
    return (place(dendrite(), 87, 65, .96, -6)
            + place(path("M0 9V-3L-5 -10M0 -3L5 -10", "none", RUST, 2.2), 39, 44, 1, -55)
            + path("M18 27L25 22L33 27L31 35L22 36Z", GOLD, RUST)
            + path("M128 8L134 17L123 18Z", GOLD, RUST)
            + dot(145, 81, 5, GOLD, RUST)
            + flecks(RUST, [(30, 62, 2.5), (36, 73), (24, 77, 1.7), (55, 15, 1.7),
                            (139, 30, 1.8), (129, 94, 2.2)]))


def traffic():
    # A circulating cell crosses a gap in the lining into tissue.
    wall = path("M6 34Q61 21 153 37L154 69Q126 61 99 63L73 63Q32 62 6 73Z", BLUSH, "none")
    for x, y, angle in [(26, 31, -7), (73, 28, 0), (125, 33, 8),
                        (27, 67, -8), (59, 63, -3), (132, 65, 9)]:
        length = 13 if x == 59 else 22
        wall += place(ellipse(0, 0, length, 4.8, PALE, SEA, 1.5)
                      + ellipse(0, 0, 6, 2.4, SEA, "none"), x, y, 1, angle)
    return (wall + lymph(36, 47, 12) + lymph(91, 66, 15.7, angle=64)
            + ellipse(67, 45, 10, 4.1, ROSE, PINK, 1.5, -8)
            + ellipse(129, 48, 11, 4.6, ROSE, PINK, 1.5, 9)
            + path("M54 15Q82 9 107 19M103 12L108 19L99 21", "none", BLUE, 2)
            + path("M95 87Q99 101 118 105M112 99L119 105L111 109", "none", BLUE, 2)
            + flecks(RUST, [(53, 88, 2), (39, 95, 2.8), (125, 84, 2.9), (143, 98, 3.6), (135, 106, 2)]))


def systemic():
    # Liver, circulation and red cells. The dots represent circulating products.
    organ = (path("M15 49C12 25 33 16 57 19C80 20 93 34 142 29Q154 30 143 42"
                  "C127 61 114 57 93 68C68 79 54 59 34 79Q12 98 15 49Z", ROSE, PINK, 2.2)
             + path("M89 27Q84 46 88 62Q66 63 50 68C69 57 74 42 76 25Z", BLUSH, PINK, 1.5)
             + path("M23 48Q20 27 49 26M99 36Q118 39 135 35", "none", BLUSH, 3)
             + path("M80 76Q77 52 49 46M70 59L62 37M75 59Q96 49 114 47", "none", SEA, 3.6))
    blood = path("M22 97Q67 82 110 92T151 93M22 113Q67 98 110 108T151 109", "none", PINK, 1.5)
    for x, y, a in [(40, 100, -14), (75, 96, 0), (122, 102, 12)]:
        blood += place(ellipse(0, 0, 10, 5, ROSE, PINK, 1.4)
                       + ellipse(0, 0, 5, 2, BLUSH), x, y, 1, a)
    return organ + blood + flecks(RUST, [(55, 80, 2), (68, 78, 2.4), (91, 79, 3.1),
                                         (102, 84, 2.5), (105, 74, 1.7), (59, 100, 2), (91, 97, 2.2)])


def signals():
    s = (lymph(41, 72, 27, (SEA, AQUA, PALE), 18)
         + lymph(125, 49, 26, (BLUE, SKY, LIGHT), 163))
    for x, y, r in [(68, 40, 4), (81, 46, 2), (76, 59, 3.4), (88, 63, 4.7), (92, 47, 2.4),
                    (103, 77, 3), (90, 84, 3.8), (72, 78, 2)]:
        s += dot(x, y, r, GOLD, RUST, .9)
    return (s + path("M21 38Q43 11 87 23M79 17L88 23L78 26", "none", SEA, 1.6)
            + path("M143 84Q115 112 75 102M82 109L74 102L84 99", "none", BLUE, 1.6))


def presentation():
    return (place(dendrite(), 49, 61, .84, -13) + lymph(120, 65, 31, angle=-136)
            + path("M76 48L82 50V57M76 77L82 75V68", "none", RUST, 3)
            + path("M83 55V71", "none", PINK, 4)
            + path("M92 63H88L85 59M88 63L85 67", "none", BLUE, 3)
            + path("M92 78L87 79L89 85", "none", BLUE, 2)
            + flecks(VIOLET, [(85, 27, 2), (79, 88), (100, 99, 1.9)]))


def selection():
    return (lymph(39, 67, 23, (VIOLET, LILAC, MIST), 10, True)
            + path("M75 66C91 66 77 30 101 30M92 24L100 30L93 35M75 66C91 66 77 95 101 95M93 89L100 95L93 100",
                   "none", VIOLET, 2)
            + lymph(126, 31, 19, (VIOLET, LILAC, MIST), -30, True)
            + lymph(126, 93, 19, (VIOLET, LILAC, MIST), 30, True))


def clearance():
    s = (path("M106 45Q93 52 101 66Q109 79 124 68C160 43 150 92 109 103Q91 121 62 105C17 112 9 62 28 43"
              "C34 15 73 6 86 21Q116 13 127 33C130 41 111 38 106 45Z", CREAM, RUST, 2)
         + path("M44 75C31 57 50 33 73 37C85 37 88 49 77 55C68 60 60 61 63 75C64 87 50 89 44 75Z",
                GOLD, RUST, 1.5)
         + path("M46 65Q45 49 63 44M26 54Q14 81 44 95M111 94Q126 90 132 81", "none", WHITE, 3)
         + dot(115, 55, 10, AQUA, SEA) + dot(115, 55, 4, SEA) + dot(140, 28, 6.5, AQUA, SEA))
    for x, y, r in [(50, 30, 3), (80, 78, 7), (100, 88, 5), (74, 95, 4), (56, 98, 2),
                    (91, 32, 3.5), (87, 60, 4), (34, 67, 2)]:
        s += dot(x, y, r, "#f9d691", RUST, 1.1)
    return s


def effector():
    return (lymph(48, 65, 34, (PINK, ROSE, BLUSH), -6)
            + path("M103 43L104 31L117 35Q133 22 141 40L150 44L145 56Q154 72 147 79L149 90L137 91"
                   "Q125 101 111 89L101 87L104 77Q96 72 102 63L97 56Z", MIST, VIOLET, 1.8)
            + ellipse(127, 64, 13, 18, LILAC, VIOLET, 1.6, -23)
            + path("M121 56L126 63L124 69L131 73", "none", VIOLET, 1.2)
            + flecks(PINK, [(68, 45, 3.2), (77, 52, 3.3), (84, 71, 4.2), (76, 68, 2),
                            (84, 57, 1.6), (91, 49, 2.5), (96, 68, 2), (88, 78, 2),
                            (73, 78, 3.8), (92, 61, 3), (67, 72, 1.7)])
            + path("M19 31L14 24M27 26L24 17M37 23L36 16", "none", PINK, 2))


def antibody(x, y, scale, angle):
    s = ""
    for sign in (1, -1):
        s += (f'<g transform="scale({sign} 1)">'
              + path("M5 38V6Q5 2 9 -4L29 -36", "none", BLUE, 9)
              + path("M5 38V6Q5 2 9 -4L29 -36", "none", SKY, 5.2)
              + path("M24 -10L38 -32", "none", SEA, 8)
              + path("M24 -10L38 -32", "none", AQUA, 4.6)
              + path("M0 22H9M15 -23L23 -17M24 -20L31 -15", "none", BLUE, 1.5)
              + "</g>")
    s += path("M-7 4H7M-8 0H8", "none", RUST, 2.1)
    return place(s, x, y, scale, angle)


def antibodies():
    return (antibody(77, 67, 1.22, -12)
            + antibody(130, 84, .47, 26)
            + dot(23, 24, 7, GOLD, RUST) + dot(114, 10, 6, GOLD, RUST)
            + flecks(SEA, [(34, 83, 3.1), (51, 95, 2), (141, 42, 2.1), (43, 67, 2)]))


def memory():
    return (lymph(68, 66, 32, (VIOLET, LILAC, MIST), 10, True)
            + lymph(129, 45, 15, (VIOLET, LILAC, MIST), 80, True)
            + path("M57 15C22 20 2 74 37 108M36 97L38 109L26 107M88 111Q128 108 136 77M128 84L136 76L141 86",
                   "none", VIOLET, 2.1)
            + dot(89, 15, 5, GOLD, RUST) + dot(120, 87, 4, GOLD, RUST))


def regulation():
    return (lymph(45, 62, 31, (SEA, AQUA, PALE), -8)
            + lymph(122, 69, 26, (VIOLET, LILAC, MIST), 165)
            + path("M75 61L88 65M92 45L84 84", "none", INK, 4)
            + path("M95 64L99 65M99 53L103 56M95 77L100 76", "none", VIOLET, 2.3)
            + flecks(SEA, [(58, 104, 3), (71, 95, 2.7), (69, 27, 2.2), (84, 33, 2), (99, 22, 3.4)]))


def recovery():
    s = (path("M12 66Q45 55 74 74Q87 81 101 70Q121 60 151 64L152 98Q118 94 81 106Q49 92 12 101Z", PALE, "none")
         + path("M14 68Q49 59 71 71T114 69Q129 63 150 65M16 98Q43 91 78 102T147 95", "none", SEA, 2))
    for i in (0, 1):
        s += (f'<g transform="translate({164*i} 0) scale({1-2*i} 1)">'
              + path("M13 39Q20 32 30 37Q40 34 45 40L44 58Q21 56 14 61Z", AQUA, SEA)
              + path("M45 40C56 33 63 43 62 49Q62 60 77 65Q55 62 44 58Z", PALE, SEA)
              + ellipse(28, 48, 7, 5, PALE, SEA, 1.4, -12)
              + ellipse(55, 52, 4, 7, AQUA, SEA, 1.25, -23)
              + path("M47 24L73 30L66 23M73 30L64 34", "none", SEA, 1.9)
              + path("M23 85Q42 68 62 84Q45 78 23 85Z", AQUA, SEA, 1.4)
              + ellipse(44, 79, 6, 2.4, SEA, "none")
              + "</g>")
    return s + flecks(RUST, [(75, 84), (83, 88, 1.8), (71, 93, 1.7), (90, 94), (91, 79, 1.7)])


ART = dict(F01=renewal, F02=barriers, F03=sensing, F04=traffic,
           F05=presentation, F06=selection, F07=clearance, F08=effector,
           F09=antibodies, F10=memory, F11=regulation, F12=recovery,
           F13=signals, F14=systemic)


def symbols():
    return "".join(f'<g id="art-{k}" stroke-linejoin="round" stroke-linecap="round">{draw()}</g>'
                   for k, draw in ART.items())
