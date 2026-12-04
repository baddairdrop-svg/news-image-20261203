"""Original procedural editorial illustrations for 3 Dec 2026.

Thirteen large scenes for the hero and grid stories plus nineteen
small pictograms for the ALSO lines. Every story gets a different
drawing, composed for its own event: architecture, vessels,
weather, courts, fields and spacecraft are all drawn from basic
shapes, gradients and silhouettes in this file. No stock art, no
photographs, no AI-generated imagery.
"""
import math

SS = 2


def D(v):
    return int(round(v * SS))


# palette helpers -------------------------------------------------

def mix(a, b, t):
    return tuple(int(a[k] + (b[k] - a[k]) * t) for k in range(3))


def sky(cv, x, y, w, h, top, bottom):
    cv.vgrad(D(x), D(y), D(w), D(h), top, bottom)


def glow(cv, cx, cy, r, rgb, steps=5):
    for i in range(steps, 0, -1):
        cv.circle(D(cx), D(cy), D(r * i / steps), rgb,
                  alpha=26 + 18 * (steps - i))


def smoke(cv, cx, cy, r, rgb=(120, 124, 140)):
    for dx, dy, rr, a in ((-0.5, 0.2, 0.7, 90), (0.0, -0.1, 1.0, 110),
                          (0.5, 0.25, 0.65, 80), (0.15, -0.55, 0.6, 70)):
        cv.circle(D(cx + dx * r), D(cy + dy * r), D(rr * r), rgb, alpha=a)


def flame(cv, cx, cy, r):
    glow(cv, cx, cy, r * 1.7, (255, 140, 40), steps=4)
    cv.ellipse(D(cx), D(cy), D(r * 0.55), D(r), (240, 90, 30))
    cv.ellipse(D(cx), D(cy + r * 0.25), D(r * 0.32), D(r * 0.6),
               (255, 170, 60))
    cv.ellipse(D(cx), D(cy + r * 0.45), D(r * 0.16), D(r * 0.32),
               (255, 225, 150))


def figure(cv, cx, cy, s, rgb):
    """Standing person silhouette, s = height in design px."""
    cv.circle(D(cx), D(cy - s * 0.42), D(s * 0.11), rgb)
    cv.poly([(D(cx - s * 0.13), D(cy - s * 0.3)),
             (D(cx + s * 0.13), D(cy - s * 0.3)),
             (D(cx + s * 0.09), D(cy + s * 0.12)),
             (D(cx - s * 0.09), D(cy + s * 0.12))], rgb)
    cv.line(D(cx - s * 0.06), D(cy + s * 0.12), D(cx - s * 0.1),
            D(cy + s * 0.5), rgb, thick=D(s * 0.07))
    cv.line(D(cx + s * 0.06), D(cy + s * 0.12), D(cx + s * 0.1),
            D(cy + s * 0.5), rgb, thick=D(s * 0.07))


def building(cv, x, y, w, h, rgb, win=(255, 205, 110), lit=0.6):
    cv.rect(D(x), D(y), D(w), D(h), rgb)
    cols = max(2, int(w // 7))
    rows = max(2, int(h // 8))
    for r in range(rows):
        for c in range(cols):
            if (r * 7 + c * 3) % 10 < lit * 10:
                cv.rect(D(x + 3 + c * (w - 6) / cols),
                        D(y + 3 + r * (h - 6) / rows), D(3), D(4), win)


def columns(cv, x, y, w, h, rgb):
    """Classical portico: pediment, columns, steps."""
    cv.poly([(D(x), D(y + h * 0.3)), (D(x + w / 2), D(y)),
             (D(x + w), D(y + h * 0.3))], rgb)
    cv.rect(D(x), D(y + h * 0.3), D(w), D(h * 0.07), rgb)
    n = 6
    for i in range(n):
        cx = x + w * (0.08 + 0.84 * i / (n - 1))
        cv.rect(D(cx - w * 0.025), D(y + h * 0.38), D(w * 0.05),
                D(h * 0.42), rgb)
    cv.rect(D(x), D(y + h * 0.8), D(w), D(h * 0.06), rgb)
    cv.rect(D(x - w * 0.04), D(y + h * 0.86), D(w * 1.08),
            D(h * 0.05), rgb)
    cv.rect(D(x - w * 0.08), D(y + h * 0.91), D(w * 1.16),
            D(h * 0.05), rgb)


def ship(cv, cx, cy, s, hull, accent):
    cv.poly([(D(cx - s), D(cy)), (D(cx + s), D(cy)),
             (D(cx + s * 0.78), D(cy + s * 0.3)),
             (D(cx - s * 0.78), D(cy + s * 0.3))], hull)
    cv.rect(D(cx - s * 0.55), D(cy - s * 0.22), D(s * 0.5),
            D(s * 0.22), accent)
    cv.rect(D(cx + s * 0.1), D(cy - s * 0.3), D(s * 0.32),
            D(s * 0.3), accent)
    cv.line(D(cx + s * 0.5), D(cy), D(cx + s * 0.5), D(cy - s * 0.55),
            hull, thick=D(1.6))


def waves(cv, x, y, w, rgb, rows=3, amp=2.2):
    for r in range(rows):
        yy = y + r * 5
        pts = []
        for i in range(int(w) + 1):
            pts.append((D(x + i), D(yy + amp * math.sin(i / 6 + r))))
        for i in range(len(pts) - 1):
            cv.line(pts[i][0], pts[i][1], pts[i + 1][0],
                    pts[i + 1][1], rgb, thick=D(1.1), alpha=170)


def plane(cv, cx, cy, s, rgb):
    cv.poly([(D(cx - s), D(cy + s * 0.1)), (D(cx + s * 0.2), D(cy - s * 0.08)),
             (D(cx + s), D(cy - s * 0.02)), (D(cx + s * 0.2), D(cy + s * 0.16))],
            rgb)
    cv.poly([(D(cx - s * 0.05), D(cy)), (D(cx + s * 0.35), D(cy - s * 0.42)),
             (D(cx + s * 0.55), D(cy - s * 0.4)), (D(cx + s * 0.3), D(cy + s * 0.05))],
            rgb)
    cv.poly([(D(cx - s * 0.85), D(cy + s * 0.08)),
             (D(cx - s * 0.7), D(cy - s * 0.28)),
             (D(cx - s * 0.5), D(cy - s * 0.26)),
             (D(cx - s * 0.55), D(cy + s * 0.12))], rgb)


def seismograph(cv, x, y, w, h, rgb, spike=0.85):
    cv.rect(D(x), D(y), D(w), D(h), (10, 16, 30))
    cv.frame(D(x), D(y), D(w), D(h), (90, 110, 150), thick=D(1))
    mid = y + h / 2
    pts = []
    for i in range(int(w) - 4):
        t = i / max(1, w - 5)
        env = math.exp(-((t - 0.45) ** 2) / 0.02) * spike
        v = env * math.sin(i * 1.7) * h * 0.42
        pts.append((D(x + 2 + i), D(mid + v)))
    for i in range(len(pts) - 1):
        cv.line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1],
                rgb, thick=D(1.3))


# ---- 13 large scenes ---------------------------------------------

def scene_kyiv(cv, x, y, w, h):
    sky(cv, x, y, w, h, (66, 88, 128), (28, 40, 68))
    cv.circle(D(x + w * 0.85), D(y + h * 0.18), D(6), (230, 235, 245))
    building(cv, x + w * 0.04, y + h * 0.3, w * 0.2, h * 0.62, (24, 32, 54))
    building(cv, x + w * 0.78, y + h * 0.24, w * 0.18, h * 0.68, (20, 28, 48))
    # shopping centre with broken roof
    mx, my, mw, mh = x + w * 0.28, y + h * 0.44, w * 0.44, h * 0.48
    cv.rect(D(mx), D(my), D(mw), D(mh), (52, 64, 92))
    cv.poly([(D(mx), D(my)), (D(mx + mw * 0.42), D(my - h * 0.1)),
             (D(mx + mw * 0.62), D(my + h * 0.02)),
             (D(mx + mw), D(my - h * 0.06)), (D(mx + mw), D(my))],
            (70, 84, 116))
    for i in range(5):
        cv.rect(D(mx + 6 + i * mw / 5), D(my + mh * 0.35), D(mw / 7),
                D(mh * 0.5), (255, 205, 110) if i != 2 else (30, 36, 54))
    flame(cv, mx + mw * 0.55, my - h * 0.04, h * 0.16)
    smoke(cv, mx + mw * 0.62, my - h * 0.16, h * 0.14)
    # drone silhouette top-left
    dx, dy = x + w * 0.16, y + h * 0.16
    cv.line(D(dx - 7), D(dy), D(dx + 7), D(dy), (10, 12, 20), thick=D(2))
    cv.circle(D(dx - 7), D(dy - 2), D(2.4), (10, 12, 20))
    cv.circle(D(dx + 7), D(dy - 2), D(2.4), (10, 12, 20))
    cv.rect(D(dx - 2), D(dy - 1), D(4), D(4), (10, 12, 20))
    # rescue lights
    for i, c in enumerate(((255, 80, 80), (90, 140, 255))):
        glow(cv, mx + mw * (0.2 + 0.6 * i), my + mh + 2, 6, c, steps=3)
    cv.rect(D(x), D(y + h * 0.92), D(w), D(h * 0.08), (12, 18, 32))


def scene_india(cv, x, y, w, h):
    sky(cv, x, y, w, h, (96, 126, 180), (44, 64, 104))
    glow(cv, x + w * 0.5, y + h * 0.3, h * 0.5, (255, 205, 110), steps=4)
    columns(cv, x + w * 0.22, y + h * 0.16, w * 0.56, h * 0.62,
            (238, 226, 198))
    cv.rect(D(x + w * 0.3), D(y + h * 0.42), D(w * 0.4), D(h * 0.3),
            (40, 52, 84))
    # vote board
    bx, by = x + w * 0.68, y + h * 0.2
    cv.rect(D(bx), D(by), D(w * 0.26), D(h * 0.34), (14, 22, 40))
    cv.frame(D(bx), D(by), D(w * 0.26), D(h * 0.34), (214, 180, 92),
             thick=D(1.2))
    for r in range(4):
        for c in range(8):
            on = (r * 8 + c) < 22
            cv.circle(D(bx + 6 + c * (w * 0.26 - 12) / 7),
                      D(by + 7 + r * (h * 0.34 - 14) / 3), D(1.8),
                      (90, 220, 140) if on else (90, 100, 130))
    # saffron / white / green accents
    for i, c in enumerate(((245, 140, 50), (240, 240, 235),
                           (60, 170, 90))):
        cv.rect(D(x + w * 0.05), D(y + h * (0.2 + i * 0.09)),
                D(w * 0.1), D(h * 0.07), c)
    cv.rect(D(x), D(y + h * 0.8), D(w), D(h * 0.2), (26, 38, 64))
    for i in range(6):
        figure(cv, x + w * (0.3 + i * 0.08), y + h * 0.88, h * 0.16,
               (16, 22, 38))


def scene_kim(cv, x, y, w, h):
    sky(cv, x, y, w, h, (78, 104, 152), (34, 50, 84))
    # Tianjin skyline + TV tower
    building(cv, x + w * 0.03, y + h * 0.34, w * 0.16, h * 0.5, (28, 40, 66))
    building(cv, x + w * 0.8, y + h * 0.3, w * 0.16, h * 0.54, (24, 34, 58))
    tx = x + w * 0.68
    cv.line(D(tx), D(y + h * 0.84), D(tx), D(y + h * 0.1), (200, 210, 228),
            thick=D(2))
    cv.ellipse(D(tx), D(y + h * 0.26), D(w * 0.045), D(h * 0.07),
               (214, 180, 92))
    # armored train
    ty = y + h * 0.66
    cv.rect(D(x + w * 0.06), D(ty), D(w * 0.62), D(h * 0.16), (38, 58, 44))
    cv.rect(D(x + w * 0.06), D(ty), D(w * 0.62), D(h * 0.045), (214, 180, 92))
    for i in range(7):
        cv.rect(D(x + w * 0.1 + i * w * 0.08), D(ty + h * 0.055),
                D(w * 0.045), D(h * 0.055), (255, 220, 140))
    for i in range(5):
        cv.circle(D(x + w * (0.12 + i * 0.13)), D(ty + h * 0.19), D(3.4),
                  (12, 16, 26))
    cv.rect(D(x), D(ty + h * 0.21), D(w), D(1.6), (120, 130, 155))
    # flags
    for i, c in enumerate(((220, 60, 70), (200, 40, 50))):
        fx = x + w * (0.24 + i * 0.3)
        cv.line(D(fx), D(ty), D(fx), D(ty - h * 0.2), (200, 205, 220),
                thick=D(1.4))
        cv.rect(D(fx), D(ty - h * 0.2), D(w * 0.09), D(h * 0.08), c)
    cv.rect(D(x), D(y + h * 0.9), D(w), D(h * 0.1), (14, 22, 38))


def scene_hormuz(cv, x, y, w, h):
    sky(cv, x, y, w, h * 0.55, (240, 150, 80), (200, 90, 70))
    cv.circle(D(x + w * 0.78), D(y + h * 0.3), D(h * 0.16), (255, 210, 120))
    cv.rect(D(x), D(y + h * 0.55), D(w), D(h * 0.45), (24, 60, 96))
    waves(cv, x, y + h * 0.62, w, (120, 180, 230), rows=3)
    ship(cv, x + w * 0.42, y + h * 0.52, w * 0.3, (30, 34, 48),
         (200, 70, 60))
    flame(cv, x + w * 0.55, y + h * 0.42, h * 0.15)
    smoke(cv, x + w * 0.6, y + h * 0.26, h * 0.12)
    # naval mine in foreground
    mx, my = x + w * 0.82, y + h * 0.78
    cv.circle(D(mx), D(my), D(h * 0.11), (16, 20, 30))
    for a in range(8):
        ang = a * math.pi / 4
        cv.line(D(mx), D(my), D(mx + math.cos(ang) * h * 0.18),
                D(my + math.sin(ang) * h * 0.18), (16, 20, 30),
                thick=D(1.6))
    # strait headlands
    cv.poly([(D(x), D(y + h * 0.55)), (D(x + w * 0.16), D(y + h * 0.4)),
             (D(x + w * 0.3), D(y + h * 0.55))], (90, 70, 60))
    cv.poly([(D(x + w), D(y + h * 0.55)), (D(x + w * 0.86), D(y + h * 0.42)),
             (D(x + w * 0.72), D(y + h * 0.55))], (90, 70, 60))


def scene_gaza(cv, x, y, w, h):
    sky(cv, x, y, w, h, (210, 170, 110), (150, 120, 90))
    glow(cv, x + w * 0.2, y + h * 0.22, h * 0.3, (255, 230, 170), steps=3)
    # damaged skyline far
    for i, hh in enumerate((0.3, 0.42, 0.26, 0.36)):
        bx = x + w * (0.05 + i * 0.13)
        cv.rect(D(bx), D(y + h * (0.62 - hh)), D(w * 0.1), D(h * hh),
                (120, 105, 92))
        cv.poly([(D(bx), D(y + h * (0.62 - hh))),
                 (D(bx + w * 0.05), D(y + h * (0.62 - hh - 0.05))),
                 (D(bx + w * 0.1), D(y + h * (0.62 - hh)))], (110, 96, 84))
    # temporary base tents + convoy
    cv.rect(D(x), D(y + h * 0.62), D(w), D(h * 0.38), (176, 152, 112))
    for i in range(3):
        tx = x + w * (0.08 + i * 0.16)
        cv.poly([(D(tx), D(y + h * 0.8)), (D(tx + w * 0.07), D(y + h * 0.66)),
                 (D(tx + w * 0.14), D(y + h * 0.8))], (232, 226, 208))
    for i in range(2):
        vx = x + w * (0.62 + i * 0.18)
        cv.rect(D(vx), D(y + h * 0.74), D(w * 0.13), D(h * 0.09),
                (96, 110, 88))
        cv.circle(D(vx + w * 0.03), D(y + h * 0.85), D(2.6), (20, 22, 26))
        cv.circle(D(vx + w * 0.1), D(y + h * 0.85), D(2.6), (20, 22, 26))
    figure(cv, x + w * 0.56, y + h * 0.82, h * 0.2, (52, 62, 52))
    figure(cv, x + w * 0.6, y + h * 0.82, h * 0.2, (52, 62, 52))


def scene_taneco(cv, x, y, w, h):
    sky(cv, x, y, w, h, (40, 56, 88), (20, 30, 52))
    for i in range(14):
        cv.circle(D(x + (i * 37) % int(w)), D(y + (i * 13) % int(h * 0.4)),
                  D(0.9), (220, 228, 245), alpha=180)
    # refinery towers
    for i, (tx, th) in enumerate(((0.12, 0.55), (0.3, 0.7), (0.5, 0.5),
                                  (0.68, 0.62))):
        bx = x + w * tx
        cv.rect(D(bx), D(y + h * (0.88 - th)), D(w * 0.07), D(h * th),
                (58, 70, 96))
        cv.rect(D(bx - 2), D(y + h * (0.88 - th)), D(w * 0.07 + 4), D(3),
                (90, 104, 134))
        for r in range(4):
            cv.rect(D(bx + 2), D(y + h * (0.88 - th) + 6 + r * h * th / 5),
                    D(w * 0.07 - 4), D(2), (255, 180, 90))
    cv.ellipse(D(x + w * 0.84), D(y + h * 0.78), D(w * 0.1), D(h * 0.1),
               (70, 84, 110))
    flame(cv, x + w * 0.33, y + h * 0.24, h * 0.12)
    smoke(cv, x + w * 0.36, y + h * 0.12, h * 0.1)
    # drone path
    pts = [(x + w * 0.05 + i * w * 0.02,
            y + h * 0.3 - math.sin(i / 3) * h * 0.05) for i in range(16)]
    for i in range(len(pts) - 1):
        if i % 2 == 0:
            cv.line(D(pts[i][0]), D(pts[i][1]), D(pts[i + 1][0]),
                    D(pts[i + 1][1]), (214, 180, 92), thick=D(1.2))
    cv.rect(D(x), D(y + h * 0.88), D(w), D(h * 0.12), (10, 16, 28))


def scene_nuclear(cv, x, y, w, h):
    sky(cv, x, y, w, h, (66, 94, 144), (32, 48, 80))
    # Europe shield
    sx, sy = x + w * 0.5, y + h * 0.46
    cv.poly([(D(sx - w * 0.2), D(sy - h * 0.3)), (D(sx + w * 0.2), D(sy - h * 0.3)),
             (D(sx + w * 0.2), D(sy + h * 0.05)),
             (D(sx), D(sy + h * 0.34)), (D(sx - w * 0.2), D(sy + h * 0.05))],
            (30, 52, 110))
    cv.poly([(D(sx - w * 0.2), D(sy - h * 0.3)), (D(sx + w * 0.2), D(sy - h * 0.3)),
             (D(sx + w * 0.2), D(sy + h * 0.05)),
             (D(sx), D(sy + h * 0.34)), (D(sx - w * 0.2), D(sy + h * 0.05))],
            (214, 180, 92), alpha=0)
    cv.ring(D(sx), D(sy - h * 0.05), D(h * 0.13), (255, 220, 130),
            thick=D(1.6))
    for a in range(12):
        ang = a * math.pi / 6
        cv.circle(D(sx + math.cos(ang) * h * 0.13),
                  D(sy - h * 0.05 + math.sin(ang) * h * 0.13), D(1.7),
                  (255, 220, 130))
    # signing table
    cv.rect(D(x + w * 0.18), D(y + h * 0.8), D(w * 0.64), D(h * 0.06),
            (90, 64, 44))
    cv.rect(D(x + w * 0.4), D(y + h * 0.74), D(w * 0.2), D(h * 0.06),
            (240, 238, 230))
    figure(cv, x + w * 0.3, y + h * 0.72, h * 0.3, (18, 24, 40))
    figure(cv, x + w * 0.7, y + h * 0.72, h * 0.3, (18, 24, 40))
    for i, c in enumerate(((200, 40, 50), (40, 70, 180))):
        fx = x + w * (0.08 + i * 0.8)
        cv.line(D(fx), D(y + h * 0.85), D(fx), D(y + h * 0.3),
                (200, 205, 220), thick=D(1.4))
        cv.rect(D(fx), D(y + h * 0.3), D(w * 0.1), D(h * 0.1), c)


def scene_ransom(cv, x, y, w, h):
    sky(cv, x, y, w, h, (48, 70, 108), (24, 38, 64))
    # buildings: hospital, school, council
    building(cv, x + w * 0.06, y + h * 0.34, w * 0.24, h * 0.52, (36, 50, 80))
    cv.rect(D(x + w * 0.16), D(y + h * 0.4), D(w * 0.04), D(h * 0.12),
            (240, 90, 100))
    cv.rect(D(x + w * 0.135), D(y + h * 0.44), D(w * 0.09), D(h * 0.04),
            (240, 90, 100))
    building(cv, x + w * 0.38, y + h * 0.42, w * 0.22, h * 0.44, (32, 44, 72))
    cv.poly([(D(x + w * 0.36), D(y + h * 0.42)), (D(x + w * 0.49), D(y + h * 0.3)),
             (D(x + w * 0.62), D(y + h * 0.42))], (24, 34, 58))
    building(cv, x + w * 0.68, y + h * 0.3, w * 0.24, h * 0.56, (28, 40, 66))
    # big blocked padlock
    lx, ly = x + w * 0.5, y + h * 0.42
    glow(cv, lx, ly, h * 0.3, (90, 160, 255), steps=3)
    cv.ring(D(lx), D(ly - h * 0.08), D(h * 0.13), (220, 228, 245),
            thick=D(3))
    cv.rect(D(lx - w * 0.09), D(ly - h * 0.02), D(w * 0.18), D(h * 0.2),
            (230, 180, 70))
    cv.circle(D(lx), D(ly + h * 0.06), D(h * 0.035), (20, 26, 40))
    cv.line(D(lx - w * 0.13), D(ly - h * 0.16), D(lx + w * 0.13),
            D(ly + h * 0.2), (230, 70, 80), thick=D(4))
    cv.ring(D(lx), D(ly + h * 0.02), D(h * 0.24), (230, 70, 80),
            thick=D(3))
    cv.rect(D(x), D(y + h * 0.86), D(w), D(h * 0.14), (12, 20, 36))


def scene_scotus(cv, x, y, w, h):
    sky(cv, x, y, w, h, (116, 150, 204), (66, 96, 144))
    columns(cv, x + w * 0.2, y + h * 0.14, w * 0.6, h * 0.66,
            (242, 238, 228))
    cv.rect(D(x + w * 0.28), D(y + h * 0.44), D(w * 0.44), D(h * 0.3),
            (44, 58, 88))
    # scales of justice
    sx, sy = x + w * 0.5, y + h * 0.52
    cv.line(D(sx), D(sy - h * 0.14), D(sx), D(sy + h * 0.16),
            (214, 180, 92), thick=D(2.2))
    cv.line(D(sx - w * 0.16), D(sy - h * 0.12), D(sx + w * 0.16),
            D(sy - h * 0.12), (214, 180, 92), thick=D(2))
    for sgn in (-1, 1):
        px = sx + sgn * w * 0.16
        cv.line(D(px), D(sy - h * 0.12), D(px - w * 0.05), D(sy + h * 0.02),
                (214, 180, 92), thick=D(1.2))
        cv.line(D(px), D(sy - h * 0.12), D(px + w * 0.05), D(sy + h * 0.02),
                (214, 180, 92), thick=D(1.2))
        cv.poly([(D(px - w * 0.06), D(sy + h * 0.02)),
                 (D(px + w * 0.06), D(sy + h * 0.02)),
                 (D(px), D(sy + h * 0.07))], (214, 180, 92))
    cv.rect(D(x), D(y + h * 0.82), D(w), D(h * 0.18), (36, 52, 82))
    for i in range(5):
        figure(cv, x + w * (0.34 + i * 0.08), y + h * 0.9, h * 0.14,
               (20, 28, 46))


def scene_airline(cv, x, y, w, h):
    sky(cv, x, y, w, h, (96, 156, 222), (56, 112, 176))
    glow(cv, x + w * 0.82, y + h * 0.2, h * 0.24, (255, 240, 180), steps=3)
    plane(cv, x + w * 0.44, y + h * 0.34, w * 0.34, (245, 246, 248))
    cv.line(D(x + w * 0.1), D(y + h * 0.42), D(x + w * 0.3), D(y + h * 0.36),
            (255, 255, 255), thick=D(1.4), alpha=150)
    # credit chart
    bx, by = x + w * 0.08, y + h * 0.62
    cv.rect(D(bx), D(by), D(w * 0.4), D(h * 0.3), (14, 26, 48), alpha=220)
    for i, bh in enumerate((0.08, 0.13, 0.1, 0.2)):
        cv.rect(D(bx + 6 + i * w * 0.09), D(by + h * 0.28 - bh * h),
                D(w * 0.055), D(bh * h), (90, 220, 150))
    cv.line(D(bx + 4), D(by + h * 0.24), D(bx + w * 0.36), D(by + h * 0.06),
            (255, 220, 130), thick=D(1.8))
    # signing desk
    cv.rect(D(x + w * 0.58), D(y + h * 0.78), D(w * 0.36), D(h * 0.05),
            (90, 64, 44))
    cv.rect(D(x + w * 0.66), D(y + h * 0.72), D(w * 0.18), D(h * 0.06),
            (240, 238, 230))
    figure(cv, x + w * 0.76, y + h * 0.7, h * 0.26, (16, 24, 40))
    cv.rect(D(x), D(y + h * 0.84), D(w), D(h * 0.16), (30, 60, 100))
    for i in range(4):
        cv.rect(D(x + w * (0.06 + i * 0.24)), D(y + h * 0.9), D(w * 0.12),
                D(2.4), (255, 220, 130))


def scene_nepal(cv, x, y, w, h):
    sky(cv, x, y, w, h, (132, 172, 212), (86, 132, 174))
    # Himalaya backdrop
    for i, (px, ph) in enumerate(((0.02, 0.4), (0.3, 0.55), (0.58, 0.44),
                                  (0.8, 0.34))):
        cv.poly([(D(x + w * px), D(y + h * 0.62)),
                 (D(x + w * (px + 0.14)), D(y + h * (0.62 - ph))),
                 (D(x + w * (px + 0.28)), D(y + h * 0.62))], (90, 120, 160))
        cv.poly([(D(x + w * (px + 0.1)), D(y + h * (0.62 - ph + 0.09))),
                 (D(x + w * (px + 0.14)), D(y + h * (0.62 - ph))),
                 (D(x + w * (px + 0.18)), D(y + h * (0.62 - ph + 0.09)))],
                (245, 248, 252))
    # river valley
    cv.rect(D(x), D(y + h * 0.62), D(w), D(h * 0.38), (52, 110, 120))
    waves(cv, x, y + h * 0.7, w, (170, 220, 235), rows=3)
    # certificate office
    building(cv, x + w * 0.36, y + h * 0.48, w * 0.28, h * 0.3, (60, 70, 96),
             lit=0.8)
    cv.rect(D(x + w * 0.44), D(y + h * 0.4), D(w * 0.12), D(h * 0.09),
            (240, 238, 230))
    cv.line(D(x + w * 0.46), D(y + h * 0.45), D(x + w * 0.54),
            D(y + h * 0.45), (60, 70, 96), thick=D(1.2))
    for i in range(4):
        figure(cv, x + w * (0.2 + i * 0.07), y + h * 0.84, h * 0.18,
               (24, 32, 48))
    figure(cv, x + w * 0.78, y + h * 0.84, h * 0.18, (24, 32, 48))


def scene_nagekeo(cv, x, y, w, h):
    sky(cv, x, y, w, h, (58, 112, 158), (30, 72, 110))
    # Flores island shape
    cv.poly([(D(x + w * 0.08), D(y + h * 0.52)), (D(x + w * 0.3), D(y + h * 0.42)),
             (D(x + w * 0.55), D(y + h * 0.46)), (D(x + w * 0.8), D(y + h * 0.4)),
             (D(x + w * 0.94), D(y + h * 0.5)), (D(x + w * 0.8), D(y + h * 0.6)),
             (D(x + w * 0.5), D(y + h * 0.62)), (D(x + w * 0.24), D(y + h * 0.6))],
            (70, 150, 96))
    # epicentre rings
    ex, ey = x + w * 0.58, y + h * 0.5
    for r in (0.07, 0.13, 0.19):
        cv.ring(D(ex), D(ey), D(h * r), (255, 110, 110), thick=D(1.6),
                alpha=200)
    cv.circle(D(ex), D(ey), D(3), (255, 80, 80))
    # volcano
    cv.poly([(D(x + w * 0.16), D(y + h * 0.56)), (D(x + w * 0.26), D(y + h * 0.3)),
             (D(x + w * 0.36), D(y + h * 0.56))], (96, 88, 80))
    smoke(cv, x + w * 0.26, y + h * 0.24, h * 0.08, rgb=(200, 200, 210))
    waves(cv, x, y + h * 0.74, w, (150, 210, 240), rows=2)
    seismograph(cv, x + w * 0.06, y + h * 0.78, w * 0.42, h * 0.18,
                (255, 120, 120))
    seismograph(cv, x + w * 0.56, y + h * 0.78, w * 0.38, h * 0.18,
                (255, 220, 130), spike=0.5)


def scene_clipper(cv, x, y, w, h):
    sky(cv, x, y, w, h, (8, 12, 30), (4, 6, 18))
    for i in range(26):
        cv.circle(D(x + (i * 41) % int(w)), D(y + (i * 17) % int(h)),
                  D(0.9), (230, 238, 255), alpha=200)
    # Earth limb
    cv.ellipse(D(x + w * 0.16), D(y + h * 1.25), D(w * 0.42), D(h * 0.75),
               (50, 110, 200))
    cv.ellipse(D(x + w * 0.05), D(y + h * 1.05), D(w * 0.16), D(h * 0.3),
               (90, 180, 120), alpha=180)
    cv.ellipse(D(x + w * 0.3), D(y + h * 1.12), D(w * 0.12), D(h * 0.22),
               (240, 248, 255), alpha=150)
    # Jupiter + Europa
    cv.circle(D(x + w * 0.86), D(y + h * 0.3), D(h * 0.2), (216, 170, 120))
    for i, c in enumerate(((190, 140, 95), (230, 195, 150), (175, 125, 85))):
        cv.rect(D(x + w * 0.86 - h * 0.2), D(y + h * (0.2 + i * 0.09)),
                D(h * 0.4), D(h * 0.045), c, alpha=170)
    cv.circle(D(x + w * 0.68), D(y + h * 0.52), D(h * 0.07), (225, 238, 248))
    cv.line(D(x + w * 0.64), D(y + h * 0.48), D(x + w * 0.72),
            D(y + h * 0.56), (170, 200, 230), thick=D(1.2))
    # slingshot trajectory
    pts = []
    for i in range(21):
        t = i / 20
        px = x + w * (0.14 + 0.56 * t)
        py = y + h * (0.62 - 0.34 * math.sin(t * math.pi * 0.85))
        pts.append((px, py))
    for i in range(len(pts) - 1):
        if i % 2 == 0:
            cv.line(D(pts[i][0]), D(pts[i][1]), D(pts[i + 1][0]),
                    D(pts[i + 1][1]), (214, 180, 92), thick=D(1.4))
    # spacecraft
    sx, sy = x + w * 0.44, y + h * 0.3
    cv.rect(D(sx - w * 0.05), D(sy - h * 0.05), D(w * 0.1), D(h * 0.1),
            (230, 234, 242))
    cv.rect(D(sx - w * 0.2), D(sy - h * 0.035), D(w * 0.14), D(h * 0.07),
            (60, 90, 170))
    cv.rect(D(sx + w * 0.06), D(sy - h * 0.035), D(w * 0.14), D(h * 0.07),
            (60, 90, 170))
    cv.circle(D(sx), D(sy), D(h * 0.045), (214, 180, 92))
    cv.line(D(sx), D(sy), D(sx + w * 0.1), D(sy - h * 0.12),
            (230, 234, 242), thick=D(1.4))


SCENES = {
    "kyiv": scene_kyiv,
    "india": scene_india,
    "kim": scene_kim,
    "hormuz": scene_hormuz,
    "gaza": scene_gaza,
    "taneco": scene_taneco,
    "nuclear": scene_nuclear,
    "ransom": scene_ransom,
    "scotus": scene_scotus,
    "airline": scene_airline,
    "nepal": scene_nepal,
    "nagekeo": scene_nagekeo,
    "clipper": scene_clipper,
}


# ---- 19 ALSO pictograms (each drawn for its own story) -----------

def _base(cv, x, y, w, h, top, bottom):
    sky(cv, x, y, w, h, top, bottom)
    cv.frame(D(x), D(y), D(w), D(h), (90, 110, 150), thick=D(1))


def p_knesset(cv, x, y, w, h):
    _base(cv, x, y, w, h, (60, 80, 120), (30, 44, 74))
    # chamber seating arc with six seats breaking away
    cx, cy = x + w * 0.42, y + h * 0.62
    for r, n in ((0.3, 7), (0.44, 9)):
        for i in range(n):
            ang = math.pi * (0.08 + 0.84 * i / (n - 1))
            cv.circle(D(cx + math.cos(ang) * w * r),
                      D(cy - math.sin(ang) * h * r * 0.8), D(1.8),
                      (200, 210, 230))
    for i in range(3):
        cv.circle(D(x + w * (0.78 + i * 0.08)), D(y + h * (0.3 + i * 0.16)),
                  D(2), (255, 190, 90))
    cv.rect(D(x + w * 0.36), D(y + h * 0.58), D(w * 0.12), D(h * 0.1),
            (214, 180, 92))


def p_riyadh(cv, x, y, w, h):
    _base(cv, x, y, w, h, (40, 56, 88), (18, 28, 50))
    building(cv, x + w * 0.3, y + 3, w * 0.4, h - 6, (52, 66, 96))
    cv.line(D(x + 2), D(y + 3), D(x + w * 0.5), D(y + h * 0.4),
            (255, 170, 80), thick=D(1.6))
    flame(cv, x + w * 0.5, y + h * 0.42, 4)
    smoke(cv, x + w * 0.56, y + h * 0.3, 4)


def p_blacksea(cv, x, y, w, h):
    _base(cv, x, y, w, h, (30, 60, 100), (16, 36, 66))
    ship(cv, x + w * 0.32, y + h * 0.55, w * 0.22, (24, 30, 44),
         (190, 70, 60))
    ship(cv, x + w * 0.74, y + h * 0.6, w * 0.18, (24, 30, 44),
         (90, 110, 150))
    waves(cv, x + 2, y + h * 0.78, w - 4, (150, 200, 240), rows=1)


def p_kharkiv(cv, x, y, w, h):
    _base(cv, x, y, w, h, (44, 60, 92), (20, 30, 54))
    building(cv, x + 3, y + 4, w * 0.4, h - 8, (40, 52, 80))
    building(cv, x + w * 0.56, y + 6, w * 0.4, h - 10, (34, 44, 68))
    flame(cv, x + w * 0.5, y + h * 0.4, 4.5)
    smoke(cv, x + w * 0.56, y + h * 0.28, 4)
    glow(cv, x + w * 0.3, y + h - 3, 4, (255, 80, 80), steps=2)


def p_berlin(cv, x, y, w, h):
    _base(cv, x, y, w, h, (52, 72, 110), (26, 40, 68))
    # Brandenburg-style gate
    gx, gy, gw, gh = x + 3, y + h * 0.22, w - 6, h * 0.68
    cv.rect(D(gx), D(gy), D(gw), D(gh * 0.2), (225, 222, 210))
    for i in range(4):
        cv.rect(D(gx + gw * (0.06 + i * 0.26)), D(gy + gh * 0.2),
                D(gw * 0.13), D(gh * 0.8), (225, 222, 210))
    cv.rect(D(gx + gw * 0.36), D(gy - h * 0.14), D(gw * 0.28), D(h * 0.12),
            (225, 222, 210))
    cv.rect(D(x + w * 0.72), D(y + h * 0.34), D(w * 0.2), D(h * 0.4),
            (240, 238, 230))
    cv.line(D(x + w * 0.74), D(y + h * 0.46), D(x + w * 0.9),
            D(y + h * 0.46), (200, 60, 60), thick=D(1.3))


def p_kremlin(cv, x, y, w, h):
    _base(cv, x, y, w, h, (46, 64, 100), (22, 34, 60))
    cv.rect(D(x + w * 0.14), D(y + h * 0.4), D(w * 0.72), D(h * 0.5),
            (150, 70, 64))
    cv.poly([(D(x + w * 0.42), D(y + h * 0.4)), (D(x + w * 0.5), D(y + h * 0.08)),
             (D(x + w * 0.58), D(y + h * 0.4))], (70, 120, 90))
    cv.circle(D(x + w * 0.5), D(y + h * 0.3), D(2.6), (255, 220, 130))
    cv.rect(D(x + w * 0.6), D(y + h * 0.5), D(w * 0.26), D(h * 0.32),
            (240, 238, 230))
    cv.line(D(x + w * 0.62), D(y + h * 0.58), D(x + w * 0.84),
            D(y + h * 0.58), (120, 60, 60), thick=D(1.4))
    cv.line(D(x + w * 0.62), D(y + h * 0.68), D(x + w * 0.84),
            D(y + h * 0.68), (90, 100, 130), thick=D(1.2))


def p_vatican(cv, x, y, w, h):
    _base(cv, x, y, w, h, (70, 96, 140), (36, 56, 90))
    cv.ellipse(D(x + w * 0.5), D(y + h * 0.42), D(w * 0.26), D(h * 0.3),
               (238, 232, 218))
    cv.rect(D(x + w * 0.47), D(y + h * 0.06), D(w * 0.06), D(h * 0.12),
            (238, 232, 218))
    cv.line(D(x + w * 0.5), D(y + 1), D(x + w * 0.5), D(y + h * 0.1),
            (214, 180, 92), thick=D(1.6))
    cv.rect(D(x + w * 0.2), D(y + h * 0.66), D(w * 0.6), D(h * 0.24),
            (210, 202, 184))
    figure(cv, x + w * 0.5, y + h * 0.8, h * 0.34, (40, 48, 70))


def p_nobel(cv, x, y, w, h):
    _base(cv, x, y, w, h, (54, 74, 112), (26, 40, 68))
    cv.circle(D(x + w * 0.5), D(y + h * 0.4), D(h * 0.26), (214, 180, 92))
    cv.circle(D(x + w * 0.5), D(y + h * 0.4), D(h * 0.19), (238, 205, 120))
    cv.poly([(D(x + w * 0.38), D(y + h * 0.6)), (D(x + w * 0.46), D(y + h * 0.6)),
             (D(x + w * 0.42), D(y + h * 0.92))], (60, 100, 180))
    cv.poly([(D(x + w * 0.54), D(y + h * 0.6)), (D(x + w * 0.62), D(y + h * 0.6)),
             (D(x + w * 0.58), D(y + h * 0.92))], (220, 70, 80))
    cv.rect(D(x + w * 0.3), D(y + h * 0.84), D(w * 0.4), D(h * 0.08),
            (30, 40, 64))


def p_ottawa(cv, x, y, w, h):
    _base(cv, x, y, w, h, (56, 80, 120), (28, 44, 72))
    building(cv, x + w * 0.28, y + h * 0.3, w * 0.44, h * 0.6, (52, 64, 92))
    cv.poly([(D(x + w * 0.28), D(y + h * 0.3)), (D(x + w * 0.5), D(y + h * 0.08)),
             (D(x + w * 0.72), D(y + h * 0.3))], (44, 56, 84))
    cv.line(D(x + w * 0.5), D(y + h * 0.08), D(x + w * 0.5), D(y + 1),
            (200, 205, 220), thick=D(1.2))
    cv.rect(D(x + w * 0.5), D(y + 1), D(w * 0.16), D(h * 0.12),
            (220, 60, 70))
    cv.rect(D(x + w * 0.06), D(y + h * 0.3), D(w * 0.14), D(h * 0.18),
            (70, 130, 220))
    cv.rect(D(x + w * 0.06), D(y + h * 0.48), D(w * 0.14), D(h * 0.18),
            (240, 210, 90))


def p_signing(cv, x, y, w, h):
    _base(cv, x, y, w, h, (48, 68, 104), (24, 38, 64))
    cv.rect(D(x + w * 0.14), D(y + h * 0.62), D(w * 0.72), D(h * 0.08),
            (90, 64, 44))
    cv.rect(D(x + w * 0.3), D(y + h * 0.5), D(w * 0.4), D(h * 0.12),
            (240, 238, 230))
    cv.line(D(x + w * 0.36), D(y + h * 0.58), D(x + w * 0.56),
            D(y + h * 0.58), (40, 50, 80), thick=D(1.4))
    figure(cv, x + w * 0.5, y + h * 0.46, h * 0.52, (16, 22, 38))
    cv.poly([(D(x + w * 0.78), D(y + h * 0.7)), (D(x + w * 0.9), D(y + h * 0.7)),
             (D(x + w * 0.84), D(y + h * 0.3))], (255, 170, 60))


def p_food(cv, x, y, w, h):
    _base(cv, x, y, w, h, (52, 84, 96), (26, 48, 58))
    cv.ellipse(D(x + w * 0.36), D(y + h * 0.52), D(w * 0.24), D(h * 0.26),
               (240, 240, 235))
    cv.ellipse(D(x + w * 0.36), D(y + h * 0.52), D(w * 0.16), D(h * 0.17),
               (120, 200, 110))
    cv.circle(D(x + w * 0.3), D(y + h * 0.46), D(2.4), (230, 90, 80))
    cv.circle(D(x + w * 0.42), D(y + h * 0.58), D(2.4), (250, 200, 90))
    cv.rect(D(x + w * 0.66), D(y + h * 0.2), D(w * 0.26), D(h * 0.6),
            (240, 238, 230))
    for i in range(4):
        cv.line(D(x + w * 0.69), D(y + h * (0.3 + i * 0.12)),
                D(x + w * 0.89), D(y + h * (0.3 + i * 0.12)),
                (90, 100, 130), thick=D(1.1))


def p_pec(cv, x, y, w, h):
    _base(cv, x, y, w, h, (44, 74, 104), (22, 40, 62))
    # large security shield over a promulgation scroll
    sx, sy = x + w * 0.5, y + h * 0.44
    cv.poly([(D(sx - w * 0.26), D(sy - h * 0.3)), (D(sx + w * 0.26), D(sy - h * 0.3)),
             (D(sx + w * 0.26), D(sy + h * 0.08)), (D(sx), D(sy + h * 0.36)),
             (D(sx - w * 0.26), D(sy + h * 0.08))], (60, 140, 200))
    cv.poly([(D(sx - w * 0.26), D(sy - h * 0.3)), (D(sx + w * 0.26), D(sy - h * 0.3)),
             (D(sx + w * 0.26), D(sy + h * 0.08)), (D(sx), D(sy + h * 0.36)),
             (D(sx - w * 0.26), D(sy + h * 0.08))], (214, 180, 92), alpha=0)
    cv.circle(D(sx), D(sy - h * 0.02), D(h * 0.11), (240, 244, 250))
    cv.rect(D(x + w * 0.16), D(y + h * 0.82), D(w * 0.68), D(h * 0.1),
            (240, 238, 230))


def p_rio(cv, x, y, w, h):
    _base(cv, x, y, w, h, (40, 70, 110), (20, 40, 68))
    cv.poly([(D(x), D(y + h * 0.7)), (D(x + w * 0.3), D(y + h * 0.3)),
             (D(x + w * 0.52), D(y + h * 0.7))], (60, 130, 100))
    cv.poly([(D(x + w * 0.44), D(y + h * 0.7)), (D(x + w * 0.66), D(y + h * 0.36)),
             (D(x + w * 0.88), D(y + h * 0.7))], (52, 116, 90))
    cv.rect(D(x + w * 0.56), D(y + h * 0.74), D(w * 0.34), D(h * 0.12),
            (30, 40, 70))
    cv.rect(D(x + w * 0.62), D(y + h * 0.68), D(w * 0.2), D(h * 0.07),
            (90, 140, 230))
    glow(cv, x + w * 0.66, y + h * 0.68, 4, (255, 80, 80), steps=2)
    glow(cv, x + w * 0.78, y + h * 0.68, 4, (90, 140, 255), steps=2)


def p_stf(cv, x, y, w, h):
    _base(cv, x, y, w, h, (50, 72, 108), (24, 40, 66))
    columns(cv, x + 3, y + 2, w * 0.58, h - 4, (238, 234, 222))
    cv.rect(D(x + w * 0.66), D(y + h * 0.18), D(w * 0.28), D(h * 0.5),
            (240, 238, 230))
    cv.rect(D(x + w * 0.66), D(y + h * 0.18), D(w * 0.28), D(h * 0.12),
            (220, 70, 80))
    cv.circle(D(x + w * 0.8), D(y + h * 0.46), D(h * 0.09), (60, 70, 96))


def p_seoul(cv, x, y, w, h):
    _base(cv, x, y, w, h, (54, 74, 112), (26, 42, 68))
    # oversized gavel over a court bench line
    cv.line(D(x + w * 0.2), D(y + h * 0.88), D(x + w * 0.62),
            D(y + h * 0.34), (140, 98, 58), thick=D(3.4))
    cv.rect(D(x + w * 0.5), D(y + h * 0.12), D(w * 0.34), D(h * 0.24),
            (170, 120, 70))
    cv.rect(D(x + w * 0.5), D(y + h * 0.12), D(w * 0.08), D(h * 0.24),
            (120, 84, 50))
    cv.rect(D(x + w * 0.76), D(y + h * 0.12), D(w * 0.08), D(h * 0.24),
            (120, 84, 50))
    cv.rect(D(x + w * 0.08), D(y + h * 0.86), D(w * 0.5), D(h * 0.08),
            (90, 64, 44))
    cv.circle(D(x + w * 0.86), D(y + h * 0.66), D(h * 0.13), (214, 180, 92))


def p_bali(cv, x, y, w, h):
    _base(cv, x, y, w, h, (240, 160, 90), (200, 110, 80))
    cv.circle(D(x + w * 0.78), D(y + h * 0.3), D(h * 0.18), (255, 220, 150))
    cv.poly([(D(x), D(y + h * 0.72)), (D(x + w * 0.34), D(y + h * 0.3)),
             (D(x + w * 0.6), D(y + h * 0.72))], (70, 120, 90))
    cv.poly([(D(x + w * 0.2), D(y + h * 0.72)), (D(x + w * 0.3), D(y + h * 0.44)),
             (D(x + w * 0.4), D(y + h * 0.72))], (40, 70, 60))
    cv.poly([(D(x + w * 0.34), D(y + h * 0.72)), (D(x + w * 0.44), D(y + h * 0.5)),
             (D(x + w * 0.54), D(y + h * 0.72))], (40, 70, 60))
    cv.rect(D(x + w * 0.62), D(y + h * 0.6), D(w * 0.32), D(h * 0.14),
            (240, 238, 230))
    cv.rect(D(x + w * 0.62), D(y + h * 0.6), D(w * 0.32), D(h * 0.05),
            (220, 60, 70))


def p_fonterra(cv, x, y, w, h):
    _base(cv, x, y, w, h, (90, 160, 110), (50, 110, 70))
    cv.poly([(D(x), D(y + h * 0.55)), (D(x + w * 0.3), D(y + h * 0.3)),
             (D(x + w * 0.55), D(y + h * 0.55))], (120, 190, 130))
    cv.poly([(D(x + w * 0.4), D(y + h * 0.55)), (D(x + w * 0.66), D(y + h * 0.34)),
             (D(x + w * 0.92), D(y + h * 0.55))], (110, 180, 122))
    # cow
    cx, cy = x + w * 0.3, y + h * 0.72
    cv.ellipse(D(cx), D(cy), D(w * 0.16), D(h * 0.13), (245, 245, 242))
    cv.circle(D(cx + w * 0.17), D(cy - h * 0.05), D(h * 0.09), (245, 245, 242))
    cv.ellipse(D(cx - w * 0.05), D(cy), D(w * 0.05), D(h * 0.07), (40, 40, 46))
    cv.ellipse(D(cx + w * 0.06), D(cy + h * 0.03), D(w * 0.04), D(h * 0.06),
               (40, 40, 46))
    for dx in (-0.1, 0.1):
        cv.line(D(cx + w * dx), D(cy + h * 0.1), D(cx + w * dx),
                D(cy + h * 0.24), (40, 40, 46), thick=D(1.6))
    # rising bars
    for i, bh in enumerate((0.14, 0.22, 0.34)):
        cv.rect(D(x + w * (0.62 + i * 0.11)), D(y + h * (0.9 - bh)),
                D(w * 0.08), D(h * bh), (255, 220, 130))


def p_mackay(cv, x, y, w, h):
    _base(cv, x, y, w, h, (36, 84, 124), (18, 50, 82))
    cv.poly([(D(x), D(y + h * 0.5)), (D(x + w * 0.3), D(y + h * 0.4)),
             (D(x + w * 0.52), D(y + h * 0.52)), (D(x + w * 0.3), D(y + h * 0.62)),
             (D(x), D(y + h * 0.6))], (80, 160, 100))
    ex, ey = x + w * 0.72, y + h * 0.46
    for r in (0.1, 0.18):
        cv.ring(D(ex), D(ey), D(h * r), (255, 110, 110), thick=D(1.4))
    cv.circle(D(ex), D(ey), D(2.4), (255, 80, 80))
    seismograph(cv, x + 3, y + h * 0.72, w - 6, h * 0.22, (255, 150, 150),
                spike=0.6)


def p_elnino(cv, x, y, w, h):
    _base(cv, x, y, w, h, (30, 80, 130), (16, 48, 88))
    waves(cv, x + 2, y + h * 0.3, w - 4, (255, 150, 90), rows=2)
    waves(cv, x + 2, y + h * 0.55, w - 4, (255, 190, 110), rows=2)
    # thermometer
    tx = x + w * 0.78
    cv.rect(D(tx), D(y + h * 0.14), D(w * 0.09), D(h * 0.56),
            (240, 244, 250))
    cv.rect(D(tx + 1), D(y + h * 0.26), D(w * 0.09 - 2), D(h * 0.44),
            (240, 80, 70))
    cv.circle(D(tx + w * 0.045), D(y + h * 0.78), D(h * 0.12), (240, 80, 70))
    cv.ellipse(D(x + w * 0.3), D(y + h * 0.82), D(w * 0.22), D(h * 0.1),
               (255, 170, 90), alpha=170)


PICTOS = {
    "knesset": p_knesset,
    "riyadh": p_riyadh,
    "blacksea": p_blacksea,
    "kharkiv": p_kharkiv,
    "berlin": p_berlin,
    "kremlin": p_kremlin,
    "vatican": p_vatican,
    "nobel": p_nobel,
    "ottawa": p_ottawa,
    "signing": p_signing,
    "food": p_food,
    "pec": p_pec,
    "rio": p_rio,
    "stf": p_stf,
    "seoul": p_seoul,
    "bali": p_bali,
    "fonterra": p_fonterra,
    "mackay": p_mackay,
    "elnino": p_elnino,
}


# ---- world map ----------------------------------------------------

LAND = [
    # North America (incl. Central America)
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69),
     (-85, 66), (-80, 62), (-78, 58), (-70, 55), (-60, 52), (-55, 47),
     (-65, 44), (-70, 42), (-74, 39), (-76, 35), (-80, 32), (-81, 26),
     (-84, 30), (-89, 30), (-94, 29), (-97, 26), (-97, 22), (-94, 18),
     (-90, 15), (-86, 13), (-83, 9), (-79, 9), (-77, 7), (-83, 15),
     (-88, 16), (-92, 15), (-96, 16), (-102, 18), (-105, 20),
     (-110, 24), (-114, 30), (-117, 33), (-122, 37), (-124, 42),
     (-124, 47), (-128, 52), (-133, 57), (-145, 60), (-155, 60),
     (-162, 61), (-168, 66)],
    # Greenland
    [(-58, 64), (-52, 60), (-44, 60), (-32, 68), (-22, 70), (-20, 76),
     (-30, 80), (-50, 80), (-60, 76), (-58, 70), (-58, 64)],
    # South America
    [(-77, 7), (-72, 12), (-64, 10), (-55, 6), (-50, 0), (-44, -3),
     (-35, -8), (-39, -13), (-40, -21), (-48, -26), (-52, -33),
     (-57, -38), (-62, -39), (-65, -41), (-65, -45), (-67, -50),
     (-68, -54), (-71, -54), (-73, -50), (-74, -44), (-73, -37),
     (-71, -30), (-70, -20), (-70, -18), (-75, -15), (-77, -12),
     (-79, -8), (-81, -4), (-80, 1), (-77, 4), (-77, 7)],
    # Africa
    [(-6, 35), (0, 36), (10, 37), (11, 34), (20, 32), (30, 31),
     (32, 31), (35, 28), (38, 22), (40, 15), (43, 12), (48, 11),
     (51, 12), (51, 10), (48, 5), (42, -2), (40, -10), (40, -18),
     (36, -22), (33, -26), (28, -33), (20, -35), (17, -32), (15, -27),
     (13, -18), (12, -12), (9, -1), (9, 4), (4, 6), (-4, 5), (-8, 5),
     (-13, 8), (-17, 15), (-17, 21), (-15, 25), (-13, 28), (-9, 31),
     (-6, 35)],
    # Europe + Asia (Eurasia, coarse single mass)
    [(-9, 43), (-2, 44), (0, 46), (-5, 48), (0, 49), (2, 51), (5, 53),
     (8, 55), (8, 57), (12, 56), (18, 56), (21, 55), (24, 58),
     (28, 59), (30, 60), (28, 66), (32, 70), (45, 68), (60, 69),
     (75, 72), (90, 75), (105, 77), (120, 73), (135, 72), (150, 70),
     (165, 69), (178, 66), (178, 64), (162, 60), (156, 51), (150, 45),
     (142, 42), (140, 35), (138, 35), (133, 34), (129, 33), (126, 38),
     (122, 38), (120, 34), (121, 31), (118, 25), (114, 22), (108, 15),
     (107, 12), (105, 9), (103, 6), (100, 6), (98, 10), (97, 16),
     (94, 17), (92, 21), (89, 22), (86, 20), (80, 15), (77, 8),
     (72, 20), (70, 22), (66, 25), (61, 25), (57, 26), (52, 28),
     (50, 29), (48, 30), (50, 26), (55, 24), (59, 22), (55, 17),
     (52, 15), (45, 12), (43, 12), (40, 15), (38, 20), (35, 28),
     (36, 36), (30, 36), (27, 37), (23, 36), (19, 40), (15, 38),
     (16, 40), (12, 44), (8, 44), (3, 43), (3, 42), (0, 39),
     (-2, 37), (-6, 36), (-9, 37), (-9, 43)],
    # UK + Ireland (small)
    [(-5, 50), (-3, 53), (-5, 55), (-3, 58), (-1, 57), (0, 53),
     (1, 51), (-2, 50), (-5, 50)],
    [(-10, 52), (-8, 55), (-6, 55), (-6, 52), (-8, 51), (-10, 52)],
    # Japan
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (141, 43),
     (143, 43), (142, 45), (140, 42), (139, 38), (135, 34), (131, 32),
     (130, 31)],
    # Indonesia / Papua (coarse)
    [(95, 5), (100, 0), (104, -3), (106, -6), (110, -7), (114, -7),
     (119, -9), (120, -10), (115, -8), (108, -8), (102, -4),
     (97, 2), (95, 5)],
    [(109, 1), (113, 4), (117, 6), (119, 2), (117, -2), (113, -3),
     (110, -2), (109, 1)],
    [(131, -1), (136, -2), (141, -3), (146, -6), (147, -9), (143, -8),
     (138, -7), (133, -4), (131, -1)],
    # Australia
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33),
     (130, -32), (135, -35), (138, -35), (140, -38), (145, -38),
     (147, -38), (150, -37), (153, -30), (153, -27), (151, -24),
     (149, -20), (146, -19), (143, -15), (142, -11), (142, -14),
     (141, -17), (140, -18), (136, -15), (135, -12), (132, -11),
     (130, -12), (126, -14), (122, -17), (118, -20), (114, -21),
     (113, -22)],
    # New Zealand
    [(167, -45), (170, -43), (173, -41), (176, -38), (178, -37),
     (176, -40), (174, -41), (171, -44), (168, -46), (167, -45)],
]

REGION_COLOR = {
    "MID-EAST": (240, 176, 80),
    "E. EUROPE": (120, 150, 240),
    "W. EUROPE": (140, 170, 250),
    "N. EUROPE": (120, 200, 240),
    "N. AMERICA": (110, 170, 230),
    "S. AMERICA": (80, 205, 150),
    "S. ASIA": (245, 130, 150),
    "E. ASIA": (250, 110, 130),
    "SE ASIA": (80, 215, 200),
    "OCEANIA": (110, 190, 250),
    "GLOBAL": (240, 210, 110),
    "SPACE": (180, 160, 250),
}


def _proj(lon, lat, x, y, w, h):
    px = x + (lon + 180) / 360 * w
    py = y + (80 - lat) / 140 * h
    return px, py


def draw_world_map(cv, x, y, w, h, stories):
    cv.rect(D(x), D(y), D(w), D(h), (16, 34, 62))
    cv.frame(D(x), D(y), D(w), D(h), (70, 96, 140), thick=D(1))
    # graticule
    for lon in range(-150, 181, 30):
        px, _ = _proj(lon, 0, x, y, w, h)
        cv.line(D(px), D(y + 1), D(px), D(y + h - 1), (40, 66, 104),
                thick=D(0.8))
    for lat in range(-60, 81, 30):
        _, py = _proj(0, lat, x, y, w, h)
        cv.line(D(x + 1), D(py), D(x + w - 1), D(py), (40, 66, 104),
                thick=D(0.8))
    for poly in LAND:
        pts = [(_proj(lon, lat, x, y, w, h)) for lon, lat in poly]
        cv.poly([(D(px), D(py)) for px, py in pts], (86, 128, 96))
    # small dots for ALSO stories first
    for s in stories:
        if s[1] == 3 and s[10] is not None:
            px, py = _proj(s[10], s[11], x, y, w, h)
            cv.circle(D(px), D(py), D(2.2), REGION_COLOR[s[2]])
    # numbered pins for heroes + grid
    for s in stories:
        if s[1] <= 2 and s[10] is not None:
            px, py = _proj(s[10], s[11], x, y, w, h)
            cv.circle(D(px), D(py), D(6), (214, 180, 92))
            cv.ring(D(px), D(py), D(6), (11, 18, 32), thick=D(1))
            txt = str(s[0])
            # tiny number: reuse scene-free mini digits via blocks
            _pin_number(cv, px, py, txt)


_DIGITS = {
    "0": ["111", "101", "101", "101", "111"],
    "1": ["010", "110", "010", "010", "111"],
    "2": ["111", "001", "111", "100", "111"],
    "3": ["111", "001", "111", "001", "111"],
    "4": ["101", "101", "111", "001", "001"],
    "5": ["111", "100", "111", "001", "111"],
    "6": ["111", "100", "111", "101", "111"],
    "7": ["111", "001", "010", "010", "010"],
    "8": ["111", "101", "111", "101", "111"],
    "9": ["111", "101", "111", "001", "111"],
}


def _pin_number(cv, cx, cy, txt):
    scale = 1.15
    total_w = len(txt) * 4 * scale - scale
    x0 = cx - total_w / 2
    y0 = cy - 2.5 * scale
    for i, ch in enumerate(txt):
        rows = _DIGITS[ch]
        for r in range(5):
            for c in range(3):
                if rows[r][c] == "1":
                    cv.rect(D(x0 + (i * 4 + c) * scale),
                            D(y0 + r * scale), D(scale), D(scale),
                            (11, 18, 32))
