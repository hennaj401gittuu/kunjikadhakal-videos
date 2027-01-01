"""Doodle style: full-colour cartoon people and detailed historical settings, drawn in code (free).
Look modelled on 'Historical Doodle' Shorts: thick dark outlines, flat colours with soft cel shading,
big expressive faces, period clothes, warm lamp-lit interiors.

Public API
  person(c, x, y, s, **look)        feet at (x, y); s=1 -> about 560 px tall. Returns dict of anchor points.
  background(c, W, H, kind, seed)   paints a full scene background.
  thing(c, kind, x, y, s, t)        props (bowl, scroll, jar, lamp, goblet, fork, crown, coins, ...).
  LOOKS                              ready-made people (cleopatra, egypt_woman, egypt_servant, ...).
"""
import cairo, math, random

INK = (0.13, 0.10, 0.09)
SKINS = {"light": (0.98, 0.84, 0.74), "fair": (0.96, 0.80, 0.68), "tan": (0.88, 0.66, 0.50),
         "white": (0.99, 0.96, 0.94), "olive": (0.80, 0.60, 0.44), "brown": (0.66, 0.45, 0.31), "dark": (0.46, 0.30, 0.20)}
HAIRS = {"black": (0.10, 0.09, 0.10), "brown": (0.38, 0.23, 0.13), "auburn": (0.55, 0.24, 0.12),
         "blonde": (0.93, 0.76, 0.40), "grey": (0.74, 0.73, 0.72), "white": (0.95, 0.94, 0.92), "red": (0.78, 0.33, 0.14)}
CLOTH = {"white": (0.97, 0.96, 0.93), "linen": (0.93, 0.89, 0.80), "purple": (0.50, 0.18, 0.42), "red": (0.72, 0.16, 0.14),
         "blue": (0.20, 0.33, 0.62), "green": (0.25, 0.45, 0.30), "brown": (0.45, 0.30, 0.18), "grey": (0.50, 0.50, 0.52),
         "black": (0.16, 0.15, 0.17), "gold": (0.93, 0.72, 0.22), "navy": (0.16, 0.20, 0.36), "cream": (0.95, 0.90, 0.76),
         "teal": (0.18, 0.50, 0.52), "pink": (0.90, 0.55, 0.62), "orange": (0.88, 0.50, 0.18), "maroon": (0.50, 0.12, 0.16)}
GOLD = (0.95, 0.74, 0.22)


def col(v, default):
    if v is None: return default
    if isinstance(v, (list, tuple)): return tuple(v)
    return CLOTH.get(v, HAIRS.get(v, SKINS.get(v, default)))


def shade(c3, k):
    return tuple(max(0, min(1, v * k)) for v in c3)


def fill_stroke(c, fillc, lw=5, ink=INK):
    c.set_source_rgb(*fillc); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()


def poly(c, pts, fillc, lw=5, close=True):
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    if close: c.close_path()
    fill_stroke(c, fillc, lw)


def blob(c, pts, fillc, lw=5, tension=0.5):
    """smooth closed shape through points (Catmull-Rom -> Bezier)"""
    n = len(pts); c.new_path(); c.move_to(*pts[0])
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) * tension / 3, p1[1] + (p2[1] - p0[1]) * tension / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * tension / 3, p2[1] - (p3[1] - p1[1]) * tension / 3)
        c.curve_to(*c1, *c2, *p2)
    c.close_path(); fill_stroke(c, fillc, lw)


def ellipse(c, x, y, rx, ry, fillc=None, lw=5, stroke=True):
    c.new_path(); c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    if fillc is not None:
        c.set_source_rgb(*fillc)
        if stroke: c.fill_preserve()
        else: c.fill(); return
    if stroke: c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()


def limb(c, pts, width, fillc, lw=4.5):
    """a tapered sleeve/arm/leg along a polyline"""
    left, right = [], []
    for i, (x, y) in enumerate(pts):
        if i < len(pts) - 1: dx, dy = pts[i + 1][0] - x, pts[i + 1][1] - y
        else: dx, dy = x - pts[i - 1][0], y - pts[i - 1][1]
        L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
        w = width[i] if isinstance(width, (list, tuple)) else width
        left.append((x + nx * w / 2, y + ny * w / 2)); right.append((x - nx * w / 2, y - ny * w / 2))
    c.new_path(); c.move_to(*left[0])
    for p in left[1:]: c.line_to(*p)
    # round end cap
    ex, ey = pts[-1]; w = (width[-1] if isinstance(width, (list, tuple)) else width) / 2
    a = math.atan2(left[-1][1] - ey, left[-1][0] - ex)
    c.arc_negative(ex, ey, w, a, a - math.pi) if False else c.arc(ex, ey, w, a, a + math.pi)
    for p in reversed(right[:-1]): c.line_to(*p)
    c.close_path(); fill_stroke(c, fillc, lw)


# ------------------------------------------------------------------ faces
def face(c, cx, cy, r, emo="neutral", female=False, skin=SKINS["tan"], look_dx=0.0, makeup=None, t=0.0, seed=0, blink=True):
    """eyes, brows, nose, mouth on a head centred at (cx, cy) with radius r (head already drawn)."""
    lw = max(2.5, r * 0.06)
    ex = r * 0.36; ey = cy - r * 0.02
    closed = emo in ("smug_closed", "bliss") or (blink and (t * 0.8 + seed * 0.37 + 1.3) % 4 < 0.09)
    squint = emo in ("disgust", "angry", "laugh")
    for side in (-1, 1):
        x = cx + side * ex
        if closed:
            c.new_path(); c.set_source_rgb(*INK); c.set_line_width(lw)
            c.arc(x, ey - r * 0.02, r * 0.14, 0.15 * math.pi, 0.85 * math.pi) if emo != "laugh" else c.arc_negative(x, ey + r * 0.06, r * 0.14, -0.15 * math.pi, -0.85 * math.pi)
            c.stroke()
            if female:
                for k in (-1, 0, 1):
                    c.move_to(x + k * r * 0.08 + side * r * 0.06, ey + r * 0.06); c.line_to(x + k * r * 0.1 + side * r * 0.1, ey + r * 0.14); c.stroke()
            continue
        ry = r * (0.21 if emo not in ("shock", "scared") else 0.26) * (0.55 if squint else 1)
        rx = r * (0.165 if not female else 0.18)
        ellipse(c, x, ey, rx, ry, (1, 1, 1), lw * 0.8)
        ir = min(rx, ry) * (0.72 if emo not in ("shock", "scared") else 0.5)
        px = x + look_dx * rx * 0.45 + (r * 0.02 if side < 0 else -r * 0.0)
        ellipse(c, px, ey + ry * 0.08, ir, ir * 1.05, (0.32, 0.20, 0.12) if not makeup == "blue" else (0.20, 0.25, 0.40), stroke=False)
        ellipse(c, px, ey + ry * 0.1, ir * 0.55, ir * 0.58, (0.06, 0.05, 0.05), stroke=False)
        ellipse(c, px + ir * 0.35, ey - ir * 0.35, ir * 0.25, ir * 0.25, (1, 1, 1), stroke=False)
        if female or makeup:
            # upper lid line + lashes (+ winged liner for Egyptians)
            c.new_path(); c.set_source_rgb(*INK); c.set_line_width(lw * 1.5)
            c.save(); c.translate(x, ey); c.scale(rx, ry); c.arc(0, 0, 1.02, math.pi * 1.05, math.pi * 1.95); c.restore(); c.stroke()
            if makeup == "kohl":
                c.move_to(x + side * rx * 0.95, ey - ry * 0.2); c.line_to(x + side * rx * 1.7, ey - ry * 0.65); c.set_line_width(lw * 1.3); c.stroke()
                c.set_source_rgba(0.25, 0.35, 0.65, 0.45); c.save(); c.translate(x, ey - ry * 0.75); c.scale(rx * 1.1, ry * 0.45); c.arc(0, 0, 1, math.pi, 2 * math.pi); c.restore(); c.fill()
            else:
                c.move_to(x + side * rx * 0.9, ey - ry * 0.4); c.line_to(x + side * rx * 1.3, ey - ry * 0.8); c.set_line_width(lw); c.stroke()
    # brows
    c.set_source_rgb(*INK); c.set_line_width(lw * (1.2 if not female else 0.9))
    for side in (-1, 1):
        x = cx + side * ex; by = ey - r * (0.3 if emo not in ("shock", "scared") else 0.4)
        inner = {"angry": 0.10, "disgust": 0.08, "sad": -0.10, "worried": -0.10, "scared": -0.08, "smug": 0.0}.get(emo, -0.02)
        c.new_path(); c.move_to(x - side * r * 0.16, by + inner * r); c.curve_to(x - side * r * 0.05, by - r * 0.06, x + side * r * 0.08, by - r * 0.06, x + side * r * 0.18, by + r * 0.02); c.stroke()
    # nose
    c.new_path(); c.set_line_width(lw * 0.8)
    c.move_to(cx + r * 0.02, cy + r * 0.12); c.curve_to(cx + r * 0.10, cy + r * 0.22, cx + r * 0.06, cy + r * 0.27, cx - r * 0.04, cy + r * 0.27); c.stroke()
    # blush
    if female or emo in ("bliss", "smug_closed"):
        for side in (-1, 1):
            c.set_source_rgba(0.95, 0.45, 0.45, 0.25); c.new_path(); c.arc(cx + side * r * 0.45, cy + r * 0.22, r * 0.11, 0, 7); c.fill()
    # mouth
    my = cy + r * 0.47; lipc = (0.75, 0.30, 0.32) if female else shade(skin, 0.6)
    c.set_source_rgb(*INK); c.set_line_width(lw)
    if emo in ("happy", "bliss", "smug_closed", "proud"):
        c.new_path(); c.move_to(cx - r * 0.2, my - r * 0.04); c.curve_to(cx - r * 0.1, my + r * 0.1, cx + r * 0.1, my + r * 0.1, cx + r * 0.22, my - r * 0.06); c.stroke()
        if female:
            c.set_source_rgba(*lipc, 0.8); c.new_path(); c.move_to(cx - r * 0.15, my); c.curve_to(cx - r * 0.05, my + r * 0.07, cx + r * 0.06, my + r * 0.07, cx + r * 0.16, my - r * 0.02); c.set_line_width(lw * 1.6); c.stroke()
    elif emo in ("smug", "smirk"):
        c.new_path(); c.move_to(cx - r * 0.16, my + r * 0.02); c.curve_to(cx, my + r * 0.06, cx + r * 0.14, my + r * 0.02, cx + r * 0.24, my - r * 0.1); c.stroke()
    elif emo in ("laugh", "grin"):
        c.new_path(); c.move_to(cx - r * 0.26, my - r * 0.08); c.curve_to(cx - r * 0.2, my + r * 0.3, cx + r * 0.2, my + r * 0.3, cx + r * 0.26, my - r * 0.08); c.close_path()
        fill_stroke(c, (0.45, 0.10, 0.12), lw)
        c.new_path(); c.rectangle(cx - r * 0.2, my - r * 0.06, r * 0.4, r * 0.08); c.set_source_rgb(1, 1, 1); c.fill()
    elif emo in ("shock", "scared"):
        ellipse(c, cx, my + r * 0.04, r * 0.12, r * 0.16, (0.35, 0.08, 0.10), lw)
    elif emo == "disgust":
        c.new_path(); c.move_to(cx - r * 0.24, my + r * 0.04)
        for k in range(1, 7): c.line_to(cx - r * 0.24 + k * r * 0.08, my + (r * 0.07 if k % 2 else -r * 0.02))
        c.stroke()
        # tongue out a little + sweat drop
        ellipse(c, cx + r * 0.05, my + r * 0.12, r * 0.07, r * 0.06, (0.85, 0.35, 0.4), lw * 0.6)
        c.set_source_rgb(0.65, 0.85, 1); c.new_path(); c.move_to(cx + r * 0.8, cy - r * 0.45); c.curve_to(cx + r * 0.72, cy - r * 0.3, cx + r * 0.75, cy - r * 0.2, cx + r * 0.82, cy - r * 0.2)
        c.curve_to(cx + r * 0.9, cy - r * 0.2, cx + r * 0.9, cy - r * 0.32, cx + r * 0.8, cy - r * 0.45); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw * 0.6); c.stroke()
    elif emo in ("sad", "cry", "worried"):
        c.new_path(); c.move_to(cx - r * 0.18, my + r * 0.08); c.curve_to(cx - r * 0.08, my - r * 0.04, cx + r * 0.08, my - r * 0.04, cx + r * 0.18, my + r * 0.08); c.stroke()
        if emo == "cry":
            for side in (-1, 1):
                c.set_source_rgba(0.55, 0.8, 1, 0.9); c.new_path(); c.move_to(cx + side * ex, ey + r * 0.15); c.curve_to(cx + side * ex - r * 0.06, ey + r * 0.35, cx + side * ex + r * 0.05, ey + r * 0.45, cx + side * ex, ey + r * 0.15); c.fill()
    elif emo == "angry":
        c.new_path(); c.move_to(cx - r * 0.2, my + r * 0.06); c.line_to(cx + r * 0.2, my + r * 0.06); c.stroke()
    else:
        c.new_path(); c.move_to(cx - r * 0.14, my + r * 0.02); c.curve_to(cx - r * 0.04, my + r * 0.06, cx + r * 0.06, my + r * 0.06, cx + r * 0.15, my + r * 0.01); c.stroke()
        if female:
            c.set_source_rgba(*lipc, 0.7); c.new_path(); c.move_to(cx - r * 0.1, my + r * 0.04); c.curve_to(cx - r * 0.02, my + r * 0.08, cx + r * 0.05, my + r * 0.08, cx + r * 0.11, my + r * 0.03); c.set_line_width(lw * 1.4); c.stroke()


# ------------------------------------------------------------------ hair
def hair_back(c, cx, cy, r, style, hc, lw):
    if style in ("egypt_bob", "bob"):
        blob(c, [(cx - r * 1.12, cy + r * 0.75), (cx - r * 1.15, cy - r * 0.4), (cx - r * 0.6, cy - r * 1.08), (cx + r * 0.6, cy - r * 1.08),
                 (cx + r * 1.15, cy - r * 0.4), (cx + r * 1.12, cy + r * 0.75)], hc, lw)
    elif style in ("long", "long_wavy", "braids", "veil"):
        blob(c, [(cx - r * 1.2, cy + r * 2.0), (cx - r * 1.2, cy - r * 0.3), (cx - r * 0.6, cy - r * 1.1), (cx + r * 0.6, cy - r * 1.1),
                 (cx + r * 1.2, cy - r * 0.3), (cx + r * 1.2, cy + r * 2.0), (cx, cy + r * 1.7)], hc, lw)
        if style == "braids":
            for side in (-1, 1):
                for k in range(5):
                    ellipse(c, cx + side * r * 1.05, cy + r * (0.2 + k * 0.38), r * 0.17, r * 0.2, shade(hc, 1.25), lw * 0.7)
    elif style == "bun":
        ellipse(c, cx, cy - r * 1.05, r * 0.42, r * 0.36, hc, lw)
    elif style == "wild":        # bushy, messy composer hair (Beethoven)
        pts = []
        for k in range(17):
            a = math.pi * (0.78 + k * 0.09); rr = r * (1.42 if k % 2 else 1.18)
            pts.append((cx + math.cos(a) * rr, cy - r * 0.05 + math.sin(a) * rr * 0.95))
        pts += [(cx + r * 1.1, cy + r * 0.75), (cx - r * 1.1, cy + r * 0.75)]
        blob(c, pts, hc, lw, 0.25)
    elif style == "periwig":     # big curly baroque wig (Louis XIV era men)
        for side in (-1, 1):
            for k in range(6):
                ellipse(c, cx + side * r * (1.05 + 0.08 * (k % 2)), cy + r * (-0.6 + k * 0.42), r * 0.36, r * 0.32, hc, lw * 0.8)
        for k in range(7):
            a = math.pi * (1.05 + k * 0.15)
            ellipse(c, cx + math.cos(a) * r * 1.0, cy - r * 0.1 + math.sin(a) * r * 1.0, r * 0.38, r * 0.34, hc, lw * 0.8)


def hair_front(c, cx, cy, r, style, hc, lw):
    if style == "bald": return
    if style in ("egypt_bob", "bob"):
        # straight fringe
        c.new_path(); c.move_to(cx - r * 1.0, cy - r * 0.05); c.curve_to(cx - r * 1.05, cy - r * 1.15, cx + r * 1.05, cy - r * 1.15, cx + r * 1.0, cy - r * 0.05)
        c.line_to(cx + r * 0.82, cy - r * 0.05); c.line_to(cx + r * 0.82, cy - r * 0.42); c.line_to(cx - r * 0.82, cy - r * 0.42); c.line_to(cx - r * 0.82, cy - r * 0.05); c.close_path()
        fill_stroke(c, hc, lw)
        c.set_source_rgba(1, 1, 1, 0.18); c.set_line_width(r * 0.08)
        c.new_path(); c.arc(cx, cy - r * 0.25, r * 0.75, math.pi * 1.2, math.pi * 1.5); c.stroke()
    elif style in ("long", "long_wavy", "bun", "veil", "braids"):
        c.new_path(); c.move_to(cx - r * 1.02, cy + r * 0.2); c.curve_to(cx - r * 1.1, cy - r * 1.2, cx + r * 1.1, cy - r * 1.2, cx + r * 1.02, cy + r * 0.2)
        c.curve_to(cx + r * 0.9, cy - r * 0.45, cx + r * 0.3, cy - r * 0.62, cx - r * 0.05, cy - r * 0.55)
        c.curve_to(cx - r * 0.45, cy - r * 0.6, cx - r * 0.95, cy - r * 0.35, cx - r * 1.02, cy + r * 0.2); c.close_path(); fill_stroke(c, hc, lw)
        c.set_source_rgba(1, 1, 1, 0.16); c.set_line_width(r * 0.07); c.new_path(); c.arc(cx - r * 0.1, cy - r * 0.3, r * 0.7, math.pi * 1.15, math.pi * 1.45); c.stroke()
    elif style in ("short", "curly", "short_curly"):
        pts = []
        for k in range(11):
            a = math.pi * (1.0 + k * 0.1)
            rr = r * (1.08 if style == "short" else 1.15 + 0.06 * (k % 2))
            pts.append((cx + math.cos(a) * rr, cy - r * 0.05 + math.sin(a) * rr))
        pts += [(cx + r * 0.85, cy - r * 0.2), (cx + r * 0.3, cy - r * 0.55), (cx - r * 0.4, cy - r * 0.5), (cx - r * 0.95, cy - r * 0.15)]
        blob(c, pts, hc, lw, 0.3 if style != "short" else 0.5)
    elif style == "wild":
        pts = [(cx - r * 1.0, cy - r * 0.05)]
        for k in range(7):
            x = cx - r * 0.9 + k * r * 0.3; pts += [(x, cy - r * (0.95 + 0.1 * (k % 2))), (x + r * 0.15, cy - r * (0.45 + 0.15 * (k % 3)))]
        pts += [(cx + r * 1.0, cy - r * 0.05), (cx + r * 0.9, cy - r * 1.05), (cx, cy - r * 1.25), (cx - r * 0.9, cy - r * 1.05)]
        blob(c, pts, hc, lw, 0.2)
    elif style == "periwig":
        for k in range(7):
            a = math.pi * (1.1 + k * 0.133)
            ellipse(c, cx + math.cos(a) * r * 0.92, cy - r * 0.2 + math.sin(a) * r * 0.85, r * 0.3, r * 0.27, hc, lw * 0.8)
        c.set_source_rgba(1, 1, 1, 0.15); c.set_line_width(r * 0.06); c.new_path(); c.arc(cx - r * 0.2, cy - r * 0.6, r * 0.4, math.pi * 1.1, math.pi * 1.5); c.stroke()
    elif style == "receding":
        for side in (-1, 1):
            blob(c, [(cx + side * r * 0.98, cy + r * 0.25), (cx + side * r * 1.05, cy - r * 0.35), (cx + side * r * 0.75, cy - r * 0.75), (cx + side * r * 0.82, cy - r * 0.2)], hc, lw)
    elif style == "tonsure":
        for side in (-1, 1):
            blob(c, [(cx + side * r * 1.0, cy + r * 0.15), (cx + side * r * 1.04, cy - r * 0.45), (cx + side * r * 0.6, cy - r * 0.6), (cx + side * r * 0.75, cy - r * 0.15)], hc, lw)


def ship_model(c, x, y, sc, lw=4, t=0.0):
    """little 18th-century frigate (hull + three masts + sails + flags), base centre at (x, y), about 300*sc wide."""
    c.save(); c.translate(x, y); c.scale(sc, sc)
    blob(c, [(-150, -60), (150, -60), (120, 0), (-120, 0)], (0.45, 0.28, 0.14), lw, 0.3)
    c.set_source_rgb(0.95, 0.8, 0.3); c.set_line_width(6); c.new_path(); c.move_to(-140, -42); c.line_to(140, -42); c.stroke()
    for k in range(5): ellipse(c, -90 + k * 45, -24, 7, 7, (0.15, 0.12, 0.1), 0, stroke=False)
    for mx, mh in ((-70, 200), (10, 250), (85, 190)):
        c.set_source_rgb(*INK); c.set_line_width(7); c.new_path(); c.move_to(mx, -60); c.line_to(mx, -60 - mh); c.stroke()
        sw = 0.5 + 0.05 * math.sin(t * 3 + mx)
        for k, (yy, hh, ww) in enumerate(((-75, 70, 62), (-150, 55, 50))):
            if -yy + hh > mh + 40: continue
            blob(c, [(mx - ww, yy - hh), (mx + ww, yy - hh), (mx + ww * 1.08, yy), (mx, yy + 8), (mx - ww * 1.08, yy)], (0.98, 0.97, 0.92), lw * 0.8, 0.35)
        poly(c, [(mx, -60 - mh), (mx + 45, -60 - mh + 12 + 6 * math.sin(t * 6 + mx)), (mx, -60 - mh + 26)], (0.2, 0.35, 0.8) if mx != 10 else (0.97, 0.97, 0.97), lw * 0.6)
    c.restore()


def pouf(c, cx, cy, r, lw, kind="pouf", t=0.0):
    """towering powdered 1770s hairdo over a frame; kind: pouf (feathers), pouf_ship, pouf_inoc, pouf_garden, beehive."""
    hc = (0.93, 0.92, 0.9) if kind != "beehive" else (0.55, 0.36, 0.2)
    top = cy - r * (3.3 if kind != "beehive" else 2.3)
    blob(c, [(cx - r * 1.08, cy - r * 0.1), (cx - r * 1.2, cy - r * 0.9), (cx - r * 1.05, cy - r * 1.9), (cx - r * 0.75, top + r * 0.4), (cx, top),
             (cx + r * 0.75, top + r * 0.4), (cx + r * 1.05, cy - r * 1.9), (cx + r * 1.2, cy - r * 0.9), (cx + r * 1.08, cy - r * 0.1),
             (cx + r * 0.85, cy - r * 0.45), (cx, cy - r * 0.62), (cx - r * 0.85, cy - r * 0.45)], hc, lw, 0.45)
    c.set_source_rgba(*shade(hc, 0.75), 0.9); c.set_line_width(lw * 0.6)
    for k in range(5):
        yy = cy - r * (0.9 + k * 0.48)
        c.new_path(); c.arc(cx, yy, r * (0.95 - k * 0.07), math.pi * 1.15, math.pi * 1.85); c.stroke()
    if kind == "beehive":
        return
    for side in (-1, 1):
        for k in range(3): ellipse(c, cx + side * r * 1.12, cy + r * (-0.15 + k * 0.32), r * 0.22, r * 0.15, hc, lw * 0.7)
    for k in range(7):  # pearl string
        a = math.pi * (1.2 + k * 0.1)
        ellipse(c, cx + math.cos(a) * r * 1.0, cy - r * 1.6 + math.sin(a) * r * 0.5, r * 0.07, r * 0.07, (0.98, 0.97, 1.0), lw * 0.35)
    if kind in ("pouf", "pouf_garden", "pouf_inoc"):
        for k, a in enumerate((-0.35, 0.0, 0.3)):
            c.save(); c.translate(cx + r * 0.3 + k * r * 0.15, top + r * 0.35); c.rotate(a + 0.05 * math.sin(t * 2 + k))
            blob(c, [(-r * 0.12, 0), (-r * 0.28, -r * 0.8), (0, -r * 1.3), (r * 0.28, -r * 0.8), (r * 0.12, 0)], [(0.98, 0.98, 0.98), (0.95, 0.55, 0.7), (0.6, 0.75, 0.95)][k], lw * 0.6)
            c.restore()
    if kind == "pouf_ship":
        ship_model(c, cx, top + r * 0.45, r / 190.0, lw * 0.7, t)
    if kind == "pouf_garden":
        for k in range(4): ellipse(c, cx - r * 0.6 + k * r * 0.4, cy - r * 2.2 + (k % 2) * r * 0.3, r * 0.14, r * 0.14, (0.85, 0.15, 0.25), lw * 0.4)
    if kind == "pouf_inoc":   # rising sun, serpent of Asclepius on a club, olive branch
        ellipse(c, cx - r * 0.35, cy - r * 2.5, r * 0.35, r * 0.35, GOLD, lw * 0.6)
        for k in range(8):
            a = k * math.pi / 4
            c.set_source_rgb(*GOLD); c.set_line_width(lw * 0.6); c.new_path(); c.move_to(cx - r * 0.35 + math.cos(a) * r * 0.45, cy - r * 2.5 + math.sin(a) * r * 0.45); c.line_to(cx - r * 0.35 + math.cos(a) * r * 0.62, cy - r * 2.5 + math.sin(a) * r * 0.62); c.stroke()
        c.set_source_rgb(0.45, 0.28, 0.14); c.set_line_width(r * 0.12); c.new_path(); c.move_to(cx + r * 0.45, cy - r * 1.2); c.line_to(cx + r * 0.45, cy - r * 2.7); c.stroke()
        c.set_source_rgb(0.2, 0.55, 0.25); c.set_line_width(r * 0.08); c.new_path(); c.move_to(cx + r * 0.45, cy - r * 1.3)
        for k in range(6): c.curve_to(cx + r * (0.45 + (0.3 if k % 2 == 0 else -0.3)), cy - r * (1.4 + k * 0.22), cx + r * 0.45, cy - r * (1.5 + k * 0.22), cx + r * 0.45, cy - r * (1.55 + k * 0.22))
        c.stroke()
        for k in range(5): ellipse(c, cx - r * 0.7 + k * r * 0.12, cy - r * (1.4 + k * 0.15), r * 0.12, r * 0.05, (0.4, 0.6, 0.3), lw * 0.3)


def headwear(c, cx, cy, r, kind, lw, cloth=None):
    if not kind: return
    if kind in EXTRA_HEADS: EXTRA_HEADS[kind](c, cx, cy, r, lw, cloth); return
    if kind in ("pouf", "pouf_ship", "pouf_inoc", "pouf_garden", "beehive"):
        pouf(c, cx, cy, r, lw, kind); return
    if kind == "egypt_band":     # gold headband with a little cobra (uraeus)
        c.new_path(); c.save(); c.translate(cx, cy - r * 0.42); c.scale(r * 1.02, r * 0.28); c.arc(0, 0, 1, math.pi * 1.02, math.pi * 1.98); c.restore()
        c.set_source_rgb(*GOLD); c.set_line_width(r * 0.16); c.stroke()
        blob(c, [(cx - r * 0.08, cy - r * 0.62), (cx - r * 0.16, cy - r * 0.95), (cx, cy - r * 1.12), (cx + r * 0.16, cy - r * 0.95), (cx + r * 0.08, cy - r * 0.62)], GOLD, lw * 0.8)
    elif kind == "nightcap":     # droopy white sleeping cap with a pompom
        blob(c, [(cx - r * 1.05, cy - r * 0.35), (cx - r * 0.8, cy - r * 1.05), (cx, cy - r * 1.6), (cx + r * 1.0, cy - r * 1.35), (cx + r * 1.65, cy - r * 0.45), (cx + r * 1.2, cy - r * 0.75), (cx + r * 1.05, cy - r * 0.35), (cx, cy - r * 0.62)], (0.95, 0.95, 0.97), lw, 0.45)
        ellipse(c, cx + r * 1.65, cy - r * 0.35, r * 0.2, r * 0.2, (0.8, 0.25, 0.25), lw * 0.8)
    elif kind == "head_cone":    # Egyptian wax head cone sitting on top of the head
        c.save(); c.translate(cx, cy - r * 0.78); c.scale(r / 150.0, r / 150.0); thing(c, "head_cone", 0, 0, 1.0); c.restore()
    elif kind == "feather_crown":  # Aztec emperor's gold band with a tall fan of green quetzal feathers
        for k in range(9):
            a = -0.9 + k * 0.225
            c.save(); c.translate(cx, cy - r * 0.6); c.rotate(a)
            blob(c, [(-r * 0.1, 0), (-r * 0.16, -r * 0.9), (0, -r * 1.25), (r * 0.16, -r * 0.9), (r * 0.1, 0)], [(0.1, 0.55, 0.4), (0.15, 0.68, 0.45), (0.2, 0.45, 0.75)][k % 3], lw * 0.7)
            c.restore()
        c.new_path(); c.save(); c.translate(cx, cy - r * 0.5); c.scale(r * 1.02, r * 0.3); c.arc(0, 0, 1, math.pi * 1.02, math.pi * 1.98); c.restore()
        c.set_source_rgb(*GOLD); c.set_line_width(r * 0.2); c.stroke()
        ellipse(c, cx, cy - r * 0.78, r * 0.14, r * 0.14, (0.2, 0.7, 0.75), lw * 0.6)
    elif kind == "headband":
        c.new_path(); c.save(); c.translate(cx, cy - r * 0.45); c.scale(r * 1.02, r * 0.26); c.arc(0, 0, 1, math.pi * 1.02, math.pi * 1.98); c.restore()
        c.set_source_rgb(*col(cloth, GOLD)); c.set_line_width(r * 0.12); c.stroke()
    elif kind == "crown":
        pts = [(cx - r * 0.85, cy - r * 0.62)]
        for k in range(5):
            xx = cx - r * 0.85 + k * r * 0.425
            pts += [(xx + r * 0.21, cy - r * 1.35 + (0 if k % 2 == 0 else r * 0.15)), (xx + r * 0.425, cy - r * 0.95)]
        pts[-1] = (cx + r * 0.85, cy - r * 0.62)
        poly(c, pts, GOLD, lw)
        for k in (-1, 0, 1): ellipse(c, cx + k * r * 0.42, cy - r * 0.8, r * 0.08, r * 0.08, (0.75, 0.12, 0.15) if k == 0 else (0.2, 0.4, 0.8), lw * 0.5)
    elif kind == "tiara":
        pts = [(cx - r * 0.7, cy - r * 0.7), (cx - r * 0.35, cy - r * 0.95), (cx, cy - r * 1.18), (cx + r * 0.35, cy - r * 0.95), (cx + r * 0.7, cy - r * 0.7)]
        poly(c, pts, (0.9, 0.9, 0.95), lw * 0.8, close=True)
        ellipse(c, cx, cy - r * 0.95, r * 0.08, r * 0.08, (0.55, 0.2, 0.7), lw * 0.5)
    elif kind == "veil" or kind == "headscarf":
        cc = col(cloth, CLOTH["linen"])
        blob(c, [(cx - r * 1.3, cy + r * 1.6), (cx - r * 1.25, cy - r * 0.4), (cx - r * 0.7, cy - r * 1.2), (cx + r * 0.7, cy - r * 1.2),
                 (cx + r * 1.25, cy - r * 0.4), (cx + r * 1.3, cy + r * 1.6), (cx + r * 0.9, cy + r * 0.3), (cx + r * 0.8, cy - r * 0.55),
                 (cx, cy - r * 0.78), (cx - r * 0.8, cy - r * 0.55), (cx - r * 0.9, cy + r * 0.3)], cc, lw, 0.45)
    elif kind == "wimple":       # nun
        blob(c, [(cx - r * 1.25, cy + r * 1.4), (cx - r * 1.25, cy - r * 0.5), (cx, cy - r * 1.25), (cx + r * 1.25, cy - r * 0.5), (cx + r * 1.25, cy + r * 1.4),
                 (cx + r * 0.85, cy + r * 0.4), (cx + r * 0.88, cy - r * 0.45), (cx, cy - r * 0.8), (cx - r * 0.88, cy - r * 0.45), (cx - r * 0.85, cy + r * 0.4)], CLOTH["black"], lw, 0.45)
        c.new_path(); c.save(); c.translate(cx, cy - r * 0.05); c.scale(r * 0.92, r * 0.95); c.arc(0, 0, 1, math.pi * 1.0, math.pi * 2.0); c.restore()
        c.set_source_rgb(1, 1, 1); c.set_line_width(r * 0.14); c.stroke()
    elif kind == "cap":           # servant / maid cap
        blob(c, [(cx - r * 1.05, cy - r * 0.1), (cx - r * 0.95, cy - r * 0.85), (cx, cy - r * 1.18), (cx + r * 0.95, cy - r * 0.85), (cx + r * 1.05, cy - r * 0.1),
                 (cx + r * 0.8, cy - r * 0.45), (cx, cy - r * 0.62), (cx - r * 0.8, cy - r * 0.45)], (0.97, 0.96, 0.93), lw, 0.45)
    elif kind == "flat_cap":      # Victorian working man's flat cap with a peak
        cc_ = (0.32, 0.3, 0.28) if cloth is None else col(cloth, (0.32, 0.3, 0.28))
        blob(c, [(cx - r * 1.02, cy - r * 0.35), (cx - r * 0.9, cy - r * 0.95), (cx, cy - r * 1.15), (cx + r * 0.95, cy - r * 0.9), (cx + r * 1.05, cy - r * 0.4), (cx, cy - r * 0.5)], cc_, lw, 0.45)
        blob(c, [(cx + r * 0.2, cy - r * 0.48), (cx + r * 1.35, cy - r * 0.5), (cx + r * 1.3, cy - r * 0.32), (cx + r * 0.2, cy - r * 0.3)], shade(cc_, 0.8), lw * 0.8, 0.4)
    elif kind == "laurel":
        for side in (-1, 1):
            for k in range(5):
                a = math.pi * (1.5 + side * (0.12 + k * 0.1))
                ellipse(c, cx + math.cos(a) * r * 0.98, cy - r * 0.2 + math.sin(a) * r * 0.98, r * 0.14, r * 0.07, (0.35, 0.6, 0.25), lw * 0.4)
    elif kind == "helmet":        # roman
        blob(c, [(cx - r * 1.05, cy), (cx - r * 1.0, cy - r * 0.8), (cx, cy - r * 1.15), (cx + r * 1.0, cy - r * 0.8), (cx + r * 1.05, cy), (cx + r * 0.85, cy - r * 0.35), (cx - r * 0.85, cy - r * 0.35)], (0.78, 0.68, 0.35), lw)
        blob(c, [(cx - r * 0.15, cy - r * 1.1), (cx - r * 0.5, cy - r * 1.55), (cx + r * 0.6, cy - r * 1.6), (cx + r * 0.2, cy - r * 1.1)], (0.75, 0.12, 0.12), lw)
    elif kind == "viking_helmet":  # rounded iron cap with eye-and-nose guard (Gjermundbu style), NO horns
        blob(c, [(cx - r * 1.05, cy - r * 0.2), (cx - r * 1.0, cy - r * 0.85), (cx, cy - r * 1.2), (cx + r * 1.0, cy - r * 0.85), (cx + r * 1.05, cy - r * 0.2), (cx, cy - r * 0.45)], (0.55, 0.56, 0.6), lw, 0.45)
        c.set_source_rgb(0.4, 0.4, 0.44); c.set_line_width(r * 0.12); c.new_path(); c.move_to(cx, cy - r * 1.18); c.line_to(cx, cy - r * 0.45); c.stroke()
        c.new_path(); c.move_to(cx - r * 1.0, cy - r * 0.5); c.curve_to(cx - r * 0.3, cy - r * 0.62, cx + r * 0.3, cy - r * 0.62, cx + r * 1.0, cy - r * 0.5); c.stroke()
        poly(c, [(cx - r * 0.09, cy - r * 0.5), (cx + r * 0.09, cy - r * 0.5), (cx + r * 0.07, cy + r * 0.05), (cx - r * 0.07, cy + r * 0.05)], (0.45, 0.46, 0.5), lw * 0.7)
    elif kind == "horned_helmet":  # the opera-style horned helmet (myth)
        blob(c, [(cx - r * 1.05, cy - r * 0.2), (cx - r * 1.0, cy - r * 0.85), (cx, cy - r * 1.2), (cx + r * 1.0, cy - r * 0.85), (cx + r * 1.05, cy - r * 0.2), (cx, cy - r * 0.45)], (0.78, 0.66, 0.35), lw, 0.45)
        for sd in (-1, 1):
            blob(c, [(cx + sd * r * 0.8, cy - r * 0.7), (cx + sd * r * 1.45, cy - r * 1.0), (cx + sd * r * 1.7, cy - r * 1.75), (cx + sd * r * 1.55, cy - r * 1.8), (cx + sd * r * 1.25, cy - r * 1.25), (cx + sd * r * 0.75, cy - r * 1.0)], (0.97, 0.93, 0.82), lw * 0.8, 0.4)
        c.set_source_rgb(0.6, 0.5, 0.25); c.set_line_width(r * 0.1); c.new_path(); c.move_to(cx - r, cy - r * 0.5); c.curve_to(cx - r * 0.3, cy - r * 0.62, cx + r * 0.3, cy - r * 0.62, cx + r, cy - r * 0.5); c.stroke()
    elif kind == "lion_hood":      # Hercules lion-skin hood (Commodus)
        blob(c, [(cx - r * 1.3, cy + r * 0.9), (cx - r * 1.35, cy - r * 0.5), (cx - r * 0.8, cy - r * 1.3), (cx, cy - r * 1.5), (cx + r * 0.8, cy - r * 1.3), (cx + r * 1.35, cy - r * 0.5), (cx + r * 1.3, cy + r * 0.9), (cx + r * 0.98, cy + r * 0.2), (cx + r * 0.8, cy - r * 0.48), (cx - r * 0.8, cy - r * 0.48), (cx - r * 0.98, cy + r * 0.2)], (0.66, 0.38, 0.15), lw, 0.45)
        blob(c, [(cx - r * 0.8, cy - r * 0.55), (cx - r * 0.75, cy - r * 1.1), (cx, cy - r * 1.35), (cx + r * 0.75, cy - r * 1.1), (cx + r * 0.8, cy - r * 0.55)], (0.93, 0.72, 0.38), lw, 0.45)
        for sd in (-1, 1):
            ellipse(c, cx + sd * r * 0.75, cy - r * 1.32, r * 0.2, r * 0.2, (0.93, 0.72, 0.38), lw * 0.8)
            ellipse(c, cx + sd * r * 0.32, cy - r * 1.02, r * 0.08, r * 0.1, INK, 0, stroke=False)
        ellipse(c, cx, cy - r * 0.8, r * 0.14, r * 0.09, INK, 0, stroke=False)
        for k in range(5): poly(c, [(cx - r * 0.6 + k * r * 0.3 - r * 0.07, cy - r * 0.55), (cx - r * 0.6 + k * r * 0.3 + r * 0.07, cy - r * 0.55), (cx - r * 0.6 + k * r * 0.3, cy - r * 0.38)], (1, 1, 0.97), 2.5)
    elif kind == "bear_hood":      # berserker bear-skin hood with ears
        blob(c, [(cx - r * 1.15, cy + r * 0.2), (cx - r * 1.1, cy - r * 0.9), (cx, cy - r * 1.25), (cx + r * 1.1, cy - r * 0.9), (cx + r * 1.15, cy + r * 0.2), (cx + r * 0.85, cy - r * 0.45), (cx - r * 0.85, cy - r * 0.45)], (0.4, 0.27, 0.16), lw, 0.45)
        for sd in (-1, 1): ellipse(c, cx + sd * r * 0.75, cy - r * 1.05, r * 0.22, r * 0.2, (0.4, 0.27, 0.16), lw * 0.8)
    elif kind == "cocked_hat":
        c.save(); c.translate(cx, cy - r * 0.38); c.scale(r / 112.0, r / 112.0); thing(c, "cocked_hat", 0, 0, 1.0); c.restore()
    elif kind in ("bandana", "bandana_spots"):   # knotted pirate headscarf
        bc_ = col(cloth, CLOTH["red"])
        blob(c, [(cx - r * 1.0, cy + r * 0.02), (cx - r * 1.45, cy + r * 0.3), (cx - r * 1.3, cy - r * 0.1), (cx - r * 1.5, cy - r * 0.2), (cx - r * 0.95, cy - r * 0.25)], bc_, lw * .8, 0.4)
        blob(c, [(cx - r * 1.04, cy - r * 0.18), (cx - r * 0.95, cy - r * 0.8), (cx, cy - r * 1.18), (cx + r * 0.95, cy - r * 0.8), (cx + r * 1.04, cy - r * 0.28), (cx, cy - r * 0.5)], bc_, lw, 0.45)
        if kind == "bandana_spots":
            for dx, dy in ((-0.55, -0.75), (0, -0.95), (0.5, -0.8), (-0.2, -0.65), (0.75, -0.5), (0.25, -0.62)): ellipse(c, cx + r * dx, cy + r * dy, r * 0.07, r * 0.07, (1, 1, 1), 0, stroke=False)
    elif kind == "bandana_patch":
        headwear(c, cx, cy, r, "bandana", lw, cloth)
        c.set_source_rgb(*INK); c.set_line_width(r * 0.09); c.new_path(); c.move_to(cx - r * 0.9, cy - r * 0.42); c.line_to(cx + r * 0.95, cy + r * 0.08); c.stroke()
        blob(c, [(cx + r * 0.06, cy - r * 0.3), (cx + r * 0.62, cy - r * 0.28), (cx + r * 0.6, cy + r * 0.15), (cx + r * 0.34, cy + r * 0.28), (cx + r * 0.08, cy + r * 0.12)], (0.12, 0.11, 0.13), lw, 0.4)
    elif kind in ("tricorne_feather", "tricorne_wig"):
        if kind == "tricorne_wig": headwear(c, cx, cy, r, "wig_white", lw)
        else:
            blob(c, [(cx + r * 0.5, cy - r * 1.0), (cx + r * 0.8, cy - r * 2.0), (cx + r * 1.5, cy - r * 2.15), (cx + r * 1.2, cy - r * 1.5), (cx + r * 0.85, cy - r * 0.95)], (0.85, 0.15, 0.15), lw * .8, 0.5)
        headwear(c, cx, cy - (r * 0.25 if kind == "tricorne_wig" else 0), r, "cocked_hat", lw)
    elif kind in ("blackbeard", "blackbeard_fuses"):   # huge ribboned beard + tricorne (+ burning matches)
        for k in range(5):
            x_ = cx + (k - 2) * r * 0.42; y_ = cy + r * (1.15 - 0.09 * (k - 2) ** 2)
            for j in range(3): ellipse(c, x_, y_ + j * r * 0.24, r * (0.19 - 0.02 * j), r * 0.17, (0.12, 0.10, 0.12), lw * .7)
            cc = [(0.85, 0.15, 0.2), (0.25, 0.5, 0.9), (0.95, 0.75, 0.2)][k % 3]; yb = y_ + r * 0.74
            for sd in (-1, 1): poly(c, [(x_, yb), (x_ + sd * r * 0.2, yb - r * 0.12), (x_ + sd * r * 0.2, yb + r * 0.12)], cc, lw * .6)
        if kind == "blackbeard_fuses":
            for sd in (-1, 1):
                c.set_source_rgb(*INK); c.set_line_width(r * 0.15); c.new_path(); c.move_to(cx + sd * r * 0.95, cy - r * 0.6); c.curve_to(cx + sd * r * 1.5, cy - r * 0.4, cx + sd * r * 1.2, cy + r * 0.1, cx + sd * r * 1.5, cy + r * 0.25); c.stroke()
                c.set_source_rgb(0.85, 0.7, 0.45); c.set_line_width(r * 0.09); c.new_path(); c.move_to(cx + sd * r * 0.95, cy - r * 0.6); c.curve_to(cx + sd * r * 1.5, cy - r * 0.4, cx + sd * r * 1.2, cy + r * 0.1, cx + sd * r * 1.5, cy + r * 0.25); c.stroke()
                ellipse(c, cx + sd * r * 1.5, cy + r * 0.25, r * 0.13, r * 0.13, (1, 0.5, 0.1), lw * .6)
                for k in range(3): c.set_source_rgba(0.92, 0.92, 0.9, 0.5 - k * 0.12); c.new_path(); c.arc(cx + sd * r * (1.55 + 0.12 * k), cy - r * (0.1 + 0.38 * k), r * (0.16 + 0.08 * k), 0, 7); c.fill()
        headwear(c, cx, cy, r, "cocked_hat", lw)
    elif kind == "judge_cap":        # mop-like thrum cap and big spectacles (mock trial judge)
        for k in range(13):
            a = math.pi * (1.02 + k * 0.08); c.set_source_rgb(*INK); c.set_line_width(r * 0.26); x_, y_ = cx + math.cos(a) * r * 0.95, cy - r * 0.15 + math.sin(a) * r * 0.85
            for wd, cc in ((0.27, INK), (0.18, (0.9, 0.87, 0.78))): c.set_source_rgb(*cc); c.set_line_width(r * wd); c.new_path(); c.move_to(x_ * .6 + cx * .4, y_ * .6 + (cy - r) * .4); c.line_to(cx + math.cos(a) * r * 1.25, cy + r * 0.02 + math.sin(a) * r * 0.75); c.stroke()
        blob(c, [(cx - r * 0.8, cy - r * 0.6), (cx, cy - r * 1.35), (cx + r * 0.8, cy - r * 0.6), (cx, cy - r * 0.5)], (0.9, 0.87, 0.78), lw, 0.5)
        for sx in (-0.2, 0.5): c.set_source_rgb(*INK); c.set_line_width(r * 0.08); c.new_path(); c.arc(cx + sx * r, cy - r * 0.05, r * 0.31, 0, 7); c.stroke()
    elif kind == "tricorne":      # 18th-century three-cornered hat worn on the head (Frederick the Great)
        c.save(); c.translate(cx, cy - r * 0.5); c.scale(r / 105.0, r / 105.0); thing(c, "tricorne", 0, 0, 1.0); c.restore()
    elif kind == "turban":
        blob(c, [(cx - r * 1.08, cy - r * 0.25), (cx - r * 1.1, cy - r * 0.9), (cx - r * 0.4, cy - r * 1.35), (cx + r * 0.5, cy - r * 1.35), (cx + r * 1.1, cy - r * 0.9), (cx + r * 1.08, cy - r * 0.25),
                 (cx, cy - r * 0.5)], col(cloth, CLOTH["cream"]), lw, 0.45)
    elif kind == "ming_hat":      # black Ming official's hat with two side wings
        poly(c, [(cx - r * 0.85, cy - r * 0.55), (cx - r * 0.8, cy - r * 1.3), (cx + r * 0.8, cy - r * 1.3), (cx + r * 0.85, cy - r * 0.55)], CLOTH["black"], lw)
        poly(c, [(cx - r * 0.55, cy - r * 1.3), (cx - r * 0.5, cy - r * 1.6), (cx + r * 0.5, cy - r * 1.6), (cx + r * 0.55, cy - r * 1.3)], CLOTH["black"], lw)
        for side in (-1, 1):
            poly(c, [(cx + side * r * 0.8, cy - r * 1.0), (cx + side * r * 1.75, cy - r * 1.12), (cx + side * r * 1.78, cy - r * 0.92), (cx + side * r * 0.82, cy - r * 0.82)], CLOTH["black"], lw * 0.8)
        c.set_source_rgb(*col(cloth, GOLD)) if cloth else c.set_source_rgb(0.35, 0.33, 0.36); c.set_line_width(r * 0.08)
        c.new_path(); c.move_to(cx - r * 0.82, cy - r * 0.7); c.line_to(cx + r * 0.82, cy - r * 0.7); c.stroke()
    elif kind == "ming_crown":    # Ming emperor's black-and-gold winged crown
        poly(c, [(cx - r * 0.85, cy - r * 0.55), (cx - r * 0.8, cy - r * 1.45), (cx + r * 0.8, cy - r * 1.45), (cx + r * 0.85, cy - r * 0.55)], CLOTH["black"], lw)
        for side in (-1, 1):
            blob(c, [(cx + side * r * 0.3, cy - r * 1.45), (cx + side * r * 0.9, cy - r * 1.9), (cx + side * r * 1.0, cy - r * 1.55), (cx + side * r * 0.6, cy - r * 1.35)], GOLD, lw * 0.8)
        c.set_source_rgb(*GOLD); c.set_line_width(r * 0.12); c.new_path(); c.move_to(cx - r * 0.84, cy - r * 0.72); c.line_to(cx + r * 0.84, cy - r * 0.72); c.stroke()
        ellipse(c, cx, cy - r * 1.05, r * 0.16, r * 0.16, (0.8, 0.15, 0.15), lw * 0.6)
    elif kind == "bicorne":       # Napoleon's black two-cornered hat worn sideways, with a blue-white-red cockade
        c.new_path(); c.move_to(cx - r * 1.55, cy - r * 0.62); c.curve_to(cx - r * 0.9, cy - r * 0.5, cx + r * 0.9, cy - r * 0.5, cx + r * 1.55, cy - r * 0.62)
        c.curve_to(cx + r * 1.0, cy - r * 1.05, cx + r * 0.5, cy - r * 1.62, cx, cy - r * 1.66); c.curve_to(cx - r * 0.5, cy - r * 1.62, cx - r * 1.0, cy - r * 1.05, cx - r * 1.55, cy - r * 0.62)
        c.close_path(); fill_stroke(c, (0.1, 0.09, 0.11), lw)
        for k, cc_ in enumerate(((0.2, 0.3, 0.7), (0.97, 0.97, 0.97), (0.8, 0.15, 0.15))):
            ellipse(c, cx + r * 0.45, cy - r * 1.05, r * (0.26 - k * 0.08), r * (0.26 - k * 0.08), cc_, lw * 0.5)
    elif kind == "eboshi":        # tall black Japanese court hat (shogun / noble)
        blob(c, [(cx - r * 0.6, cy - r * 0.6), (cx - r * 0.55, cy - r * 1.5), (cx - r * 0.1, cy - r * 2.0), (cx + r * 0.45, cy - r * 1.75), (cx + r * 0.6, cy - r * 0.6)], CLOTH["black"], lw, 0.35)
        c.set_source_rgba(1, 1, 1, 0.18); c.set_line_width(r * 0.06); c.new_path(); c.move_to(cx - r * 0.3, cy - r * 0.8); c.line_to(cx - r * 0.25, cy - r * 1.6); c.stroke()
    elif kind == "tophat":
        poly(c, [(cx - r * 0.65, cy - r * 0.7), (cx - r * 0.6, cy - r * 1.9), (cx + r * 0.6, cy - r * 1.9), (cx + r * 0.65, cy - r * 0.7)], CLOTH["black"], lw)
        ellipse(c, cx, cy - r * 0.7, r * 1.05, r * 0.16, CLOTH["black"], lw)
    elif kind == "wig_white":     # 18th-century powdered wig
        blob(c, [(cx - r * 1.2, cy + r * 0.6), (cx - r * 1.25, cy - r * 0.5), (cx - r * 0.7, cy - r * 1.25), (cx, cy - r * 1.45), (cx + r * 0.7, cy - r * 1.25),
                 (cx + r * 1.25, cy - r * 0.5), (cx + r * 1.2, cy + r * 0.6), (cx + r * 0.9, cy - r * 0.35), (cx - r * 0.9, cy - r * 0.35)], (0.96, 0.95, 0.93), lw, 0.45)
        for side in (-1, 1):
            for k in range(3): ellipse(c, cx + side * r * 1.1, cy + r * (-0.2 + k * 0.32), r * 0.22, r * 0.16, (0.96, 0.95, 0.93), lw * 0.7)


# ------------------------------------------------------------------ outfits / bodies
POSES = {  # (left shoulder->elbow angle, elbow->hand angle, right ...) in degrees from straight down; + = outward
    "stand": (12, 5, 12, 5), "point": (12, 5, 95, 95), "wave": (12, 5, 150, 175), "cheer": (150, 170, 150, 170),
    "hips": (35, -60, 35, -60), "shock": (40, 150, 40, 150), "hold": (12, 5, 30, -70), "hold2": (30, -70, 30, -70),
    "think": (12, 5, 30, -150), "shrug": (60, -20, 60, -20), "pray": (25, -115, 25, -115), "cover_mouth": (12, 5, 25, -160),
    "reach": (60, 70, 60, 70), "stir": (25, -50, 35, -60),
    "pinch_nose": (12, 5, 22, -168), "sniff": (12, 5, 30, -150), "offer": (12, 5, 70, 20), "brush": (12, 5, 22, -160),
    "write": (12, 5, 40, -35), "facepalm": (12, 5, 15, -175), "both_out": (75, 10, 75, 10), "carry": (40, -95, 40, -95)}


def person(c, x, y, s=1.0, outfit="egypt_dress", cloth="white", cloth2=None, skin="tan", hair="egypt_bob", haircol="black",
           head=None, headcloth=None, emo="neutral", pose="stand", female=True, facing=1, t=0.0, seed=0, beard=None,
           jewel=None, makeup=None, held=None, look=None, body="slim", sweat=False, action=None, stink=False, sparkle_teeth=False, red_stripe=False, shiny_head=False, metal_nose=False, **_):
    """Draw a cartoon person with feet at (x, y). s=1 -> ~560 px tall. Returns anchor points (hands, head)."""
    if look:
        L = dict(LOOKS.get(look, {}) if isinstance(look, str) else look)
        loc = locals(); kw = dict(outfit=outfit, cloth=cloth, cloth2=cloth2, skin=skin, hair=hair, haircol=haircol, head=head, headcloth=headcloth,
                                  female=female, beard=beard, jewel=jewel, makeup=makeup, body=body)
        for k, v in L.items(): kw[k] = v
        metal_nose = kw.get("metal_nose", metal_nose)
        outfit, cloth, cloth2, skin, hair, haircol, head, headcloth, female, beard, jewel, makeup, body = (
            kw["outfit"], kw["cloth"], kw["cloth2"], kw["skin"], kw["hair"], kw["haircol"], kw["head"], kw["headcloth"], kw["female"], kw["beard"], kw["jewel"], kw["makeup"], kw["body"])
    skc = col(skin, SKINS["tan"]) if not isinstance(skin, str) else SKINS.get(skin, SKINS["tan"])
    hc = HAIRS.get(haircol, haircol if isinstance(haircol, tuple) else HAIRS["black"])
    cc = col(cloth, CLOTH["white"]); cc2 = col(cloth2, shade(cc, 0.8))
    lw = 5.0
    bob = math.sin(t * 2.0 + seed) * 3
    if action == "stomp": bob = -abs(math.sin(t * 5.5)) * 40
    if action == "jump": bob = -abs(math.sin(t * 4)) * 70
    c.save(); c.translate(x, y); c.scale(s * facing, s)
    hr = 70                       # head radius
    hx, hy = (math.sin(t * 14) * 12 if action == "shake" else 0), -478 + bob        # head centre
    nk = -405 + bob               # neck base
    sh = -385 + bob               # shoulder line
    wide = {"slim": 1.0, "broad": 1.18, "round": 1.3, "child": 0.8}.get(body, 1.0)
    shw = (58 if female else 70) * wide
    hipw = (62 if female else 58) * wide
    # shadow
    c.set_source_rgba(0, 0, 0, 0.18); c.new_path(); c.save(); c.translate(0, 0); c.scale(120 * wide, 18); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill()
    # legs / feet (hidden by long clothes)
    long_dress = outfit in ("egypt_dress", "gown", "robe", "monk", "toga", "nun", "kaftan", "royal_robe")
    if not long_dress:
        legc = col(cloth2, CLOTH["brown"]) if outfit in ("tunic", "peasant", "soldier", "egypt_kilt", "victorian") else skc
        if outfit == "egypt_kilt": legc = skc
        for side in (-1, 1):
            lift = 0
            if action == "stomp": lift = max(0, math.sin(t * 5.5 + (0 if side < 0 else math.pi))) * 60
            sw = math.sin(t * 6 + (0 if side < 0 else math.pi)) * 22 if action == "walk" else 0
            limb(c, [(side * 26, -210 + bob), (side * 30 + sw * 0.5, -105 - lift), (side * 32 + sw, -18 - lift)], [46, 38, 32], legc)
            blob(c, [(side * 32 - 22, -2), (side * 32 - 18, -26), (side * 32 + 28, -24), (side * 32 + 44, -4)], (0.35, 0.22, 0.14) if outfit != "egypt_kilt" else skc, 4)
    else:
        for side in (-1, 1):
            blob(c, [(side * 40 - 26, -2), (side * 40 - 20, -24), (side * 40 + 26, -22), (side * 40 + 40, -4)], skc if outfit in ("egypt_dress", "toga") else (0.3, 0.2, 0.12), 4)
    # back hair (behind body)
    hair_back(c, hx, hy, hr, hair if head not in ("veil", "headscarf", "wimple") else None, hc, lw)
    # cape / cloak behind
    if outfit in ("royal_robe", "general"):
        blob(c, [(-shw - 10, sh + 5), (shw + 10, sh + 5), (shw + 70, -30), (-shw - 70, -30)], col(cloth2, CLOTH["red"]) if outfit == "general" else (0.55, 0.10, 0.14), lw, 0.3)
    # torso + skirt
    if outfit in ("egypt_dress", "gown", "robe", "monk", "nun", "kaftan", "royal_robe", "toga"):
        flare = {"egypt_dress": 85, "gown": 150, "robe": 115, "monk": 110, "nun": 110, "kaftan": 110, "royal_robe": 140, "toga": 105}[outfit]
        waist = -255 + bob
        blob(c, [(-shw + 6, sh + 6), (-hipw * 0.72, waist), (-flare, -10), (0, -2), (flare, -10), (hipw * 0.72, waist), (shw - 6, sh + 6), (0, sh - 4)], cc, lw, 0.35)
        # folds
        c.set_source_rgba(*shade(cc, 0.75), 0.9); c.set_line_width(3.5)
        for k in (-0.45, 0.1, 0.5):
            c.new_path(); c.move_to(k * hipw * 0.6, waist + 30); c.curve_to(k * flare * 0.6, -120, k * flare * 0.8, -60, k * flare * 0.85, -14); c.stroke()
        if outfit == "gown":           # bodice + contrast panel
            blob(c, [(-shw + 8, sh + 6), (-hipw * 0.6, waist), (hipw * 0.6, waist), (shw - 8, sh + 6), (0, sh + 30)], cc2, lw, 0.3)
            blob(c, [(-40, waist + 5), (40, waist + 5), (70, -14), (-70, -14)], col(cloth2, GOLD) if cloth2 else shade(cc, 1.25), 4, 0.3)
            c.set_source_rgb(*GOLD); c.set_line_width(7); c.new_path(); c.move_to(-hipw * 0.62, waist); c.line_to(hipw * 0.62, waist); c.stroke()
        if outfit in ("monk", "nun"):
            c.set_source_rgb(0.85, 0.72, 0.45); c.set_line_width(8); c.new_path(); c.move_to(-hipw * 0.7, waist); c.curve_to(-20, waist + 12, 20, waist + 12, hipw * 0.7, waist); c.stroke()
            c.new_path(); c.move_to(10, waist + 10); c.line_to(18, waist + 120); c.set_line_width(6); c.stroke()
        if outfit == "royal_robe":
            for k in range(-4, 5):   # ermine trim
                ellipse(c, k * flare / 4.3, -18, 14, 10, (0.98, 0.98, 0.98), 3)
            c.set_source_rgb(*GOLD); c.set_line_width(8); c.new_path(); c.move_to(-hipw * 0.65, waist); c.line_to(hipw * 0.65, waist); c.stroke()
        if outfit == "egypt_dress":
            c.set_source_rgb(*shade(cc, 0.85)); c.set_line_width(3)
            c.new_path(); c.move_to(-hipw * 0.68, waist); c.curve_to(-10, waist + 10, 10, waist + 10, hipw * 0.68, waist); c.stroke()
        if outfit == "toga":
            blob(c, [(-shw + 4, sh + 4), (shw - 4, sh + 50), (hipw * 0.9, waist + 40), (-hipw * 0.2, waist - 10)], shade(cc, 0.92), 4, 0.3)
            c.set_source_rgb(0.6, 0.15, 0.2); c.set_line_width(9); c.new_path(); c.move_to(-shw + 6, sh + 8); c.line_to(hipw * 0.85, waist + 45); c.stroke()
    else:
        # tunic / armour / kilt / suit / peasant / soldier / victorian
        waist = -235 + bob
        top = cc
        blob(c, [(-shw, sh + 6), (-hipw, waist + 40), (hipw, waist + 40), (shw, sh + 6), (0, sh - 4)], top, lw, 0.3)
        if outfit == "egypt_kilt":
            poly(c, [(-hipw, waist + 20), (hipw, waist + 20), (hipw + 12, -150), (-hipw - 12, -150)], CLOTH["white"], lw)
            c.set_source_rgb(*shade(CLOTH["white"], 0.8)); c.set_line_width(3)
            for k in range(-2, 3): c.new_path(); c.move_to(k * 22, waist + 25); c.line_to(k * 26, -155); c.stroke()
            # bare chest: repaint torso in skin
            blob(c, [(-shw, sh + 6), (-hipw, waist + 22), (hipw, waist + 22), (shw, sh + 6), (0, sh - 4)], skc, lw, 0.3)
        elif outfit == "soldier":
            poly(c, [(-hipw - 6, waist + 30), (hipw + 6, waist + 30), (hipw + 16, -150), (-hipw - 16, -150)], col(cloth2, CLOTH["red"]), lw)
            for k in range(-3, 4): c.set_source_rgb(*shade(GOLD, 0.8)); c.new_path(); c.rectangle(k * 18 - 7, waist + 30, 14, 70); c.fill()
            c.set_source_rgba(*shade(top, 0.75), 1); c.set_line_width(4)
            for k in range(1, 4): c.new_path(); c.move_to(-hipw + 6, sh + 40 * k); c.line_to(hipw - 6, sh + 40 * k); c.stroke()
        elif outfit in ("tunic", "peasant"):
            poly(c, [(-hipw - 4, waist + 30), (hipw + 4, waist + 30), (hipw + 22, -170), (-hipw - 22, -170)], top, lw)
            c.set_source_rgb(*shade(top, 0.6)); c.set_line_width(9); c.new_path(); c.move_to(-hipw, waist + 35); c.line_to(hipw, waist + 35); c.stroke()
        elif outfit == "victorian":
            poly(c, [(-hipw - 4, waist + 30), (hipw + 4, waist + 30), (hipw + 10, -190), (-hipw - 10, -190)], top, lw)
            poly(c, [(-14, sh + 4), (14, sh + 4), (6, sh + 60), (-6, sh + 60)], (0.97, 0.97, 0.97), 3)
    if red_stripe:   # red paint smear across the clothes (Athenian Assembly rope)
        c.set_source_rgba(0.88, 0.1, 0.1, 0.9); c.set_line_width(26); c.new_path(); c.move_to(-shw - 10, sh + 120); c.curve_to(-20, sh + 150, 30, sh + 175, hipw + 30, sh + 230); c.stroke()
    # necklace / collar
    if jewel in ("collar", "egypt_collar"):
        c.new_path(); c.save(); c.translate(0, nk + 18); c.scale(shw * 0.72, 32); c.arc(0, 0, 1, 0.05 * math.pi, 0.95 * math.pi); c.restore()
        c.set_source_rgb(*GOLD); c.set_line_width(22); c.stroke()
        for k in range(9):
            a = math.pi * (0.1 + k * 0.1)
            ellipse(c, math.cos(a) * shw * 0.72, nk + 18 + math.sin(a) * 32, 5, 5, (0.2, 0.45, 0.75) if k % 2 else (0.75, 0.15, 0.15), 2)
    elif jewel == "pearls":
        for k in range(11):
            a = math.pi * (0.12 + k * 0.076)
            ellipse(c, math.cos(a) * 36, nk + 6 + math.sin(a) * 26, 6.5, 6.5, (0.98, 0.97, 0.93), 2.5)
    elif jewel in ("ruff", "ruff_pearls"):   # Elizabethan lace ruff (fan-shaped standing collar behind the head + pleated band)
        c.new_path(); c.save(); c.translate(0, nk - 40); c.scale(150, 120); c.arc(0, 0, 1, math.pi * 0.95, math.pi * 2.05); c.restore(); c.close_path()
        fill_stroke(c, (0.98, 0.97, 0.95), 4)
        for k in range(13):
            a = math.pi * (1.0 + k / 12.0)
            c.set_source_rgba(0.75, 0.72, 0.7, 0.8); c.set_line_width(2.5); c.new_path(); c.move_to(0, nk - 40); c.line_to(math.cos(a) * 145, nk - 40 + math.sin(a) * 115); c.stroke()
        for k in range(9):
            ellipse(c, -64 + k * 16, nk + 4, 11, 13, (0.98, 0.97, 0.95), 2.5)
        if jewel == "ruff_pearls":
            for k in range(11):
                a = math.pi * (0.12 + k * 0.076)
                ellipse(c, math.cos(a) * 44, nk + 26 + math.sin(a) * 34, 6.5, 6.5, (0.98, 0.97, 0.93), 2.5)
    elif jewel == "cross":
        c.set_source_rgb(*INK); c.set_line_width(3); c.new_path(); c.move_to(-22, nk + 2); c.line_to(0, nk + 60); c.line_to(22, nk + 2); c.stroke()
        c.set_source_rgb(*GOLD); c.set_line_width(7); c.new_path(); c.move_to(0, nk + 52); c.line_to(0, nk + 88); c.move_to(-12, nk + 64); c.line_to(12, nk + 64); c.stroke()
    # arms
    la1, la2, ra1, ra2 = POSES.get(pose, POSES["stand"])
    if pose == "wave": ra2 += math.sin(t * 7) * 15
    if pose == "cheer": la1 += math.sin(t * 6) * 6; ra1 -= math.sin(t * 6) * 6
    if pose == "stir": ra2 += math.sin(t * 5) * 18
    sleeve = cc if outfit not in ("egypt_dress", "egypt_kilt", "toga") else skc
    if outfit in ("soldier",): sleeve = skc
    hands = []
    for side, a1, a2 in ((-1, la1, la2), (1, ra1, ra2)):
        L1, L2 = 92, 86
        sx = side * (shw - 8)
        r1 = math.radians(a1); r2 = math.radians(a2)
        ex_ = sx + side * math.sin(r1) * L1; ey_ = sh + 10 + math.cos(r1) * L1
        hx_ = ex_ + side * math.sin(r2) * L2; hy_ = ey_ + math.cos(r2) * L2
        sl = sleeve if outfit not in ("gown", "royal_robe", "monk", "nun", "robe", "kaftan") else cc
        p0, p1, p2 = (sx, sh + 12), (ex_, ey_), (hx_, hy_)
        ctrl = (2 * p1[0] - (p0[0] + p2[0]) / 2, 2 * p1[1] - (p0[1] + p2[1]) / 2)
        pts = [((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * ctrl[0] + u * u * p2[0], (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * ctrl[1] + u * u * p2[1]) for u in [k / 8 for k in range(9)]]
        limb(c, pts, [40 - k * 1.7 for k in range(9)], sl)
        if sl is not skc and outfit not in ("monk", "nun", "robe", "kaftan"):
            pass
        ellipse(c, hx_, hy_, 17, 16, skc, 4)                     # hand
        if jewel in ("collar", "egypt_collar") and outfit in ("egypt_dress", "egypt_kilt"):
            c.set_source_rgb(*GOLD); c.set_line_width(9); c.new_path(); c.move_to(*_lerp((sx, sh + 12), (ex_, ey_), 0.35, 12)); c.line_to(*_lerp((sx, sh + 12), (ex_, ey_), 0.35, -12)); c.stroke()
        hands.append((hx_, hy_))
    # neck
    poly(c, [(-18, nk - 30), (18, nk - 30), (20, nk + 8), (-20, nk + 8)], skc, 4)
    if outfit == "egypt_dress":    # V neckline edge
        c.set_source_rgb(*shade(cc, 0.8)); c.set_line_width(4); c.new_path(); c.move_to(-26, nk + 4); c.line_to(0, nk + 55); c.line_to(26, nk + 4); c.stroke()
    # head
    if head in ("veil", "headscarf", "wimple"): headwear(c, hx, hy, hr, head, lw, headcloth)
    for side in (-1, 1): ellipse(c, hx + side * hr * 0.97, hy + hr * 0.08, hr * 0.17, hr * 0.24, skc, 4)    # ears
    ellipse(c, hx, hy, hr * 0.98, hr * 1.04, skc, lw)
    # soft shading on face
    c.set_source_rgba(*shade(skc, 0.8), 0.35); c.new_path(); c.save(); c.translate(hx - hr * 0.1, hy + hr * 0.05); c.scale(hr * 0.98, hr * 1.04)
    c.arc(0, 0, 0.97, math.pi * 0.35, math.pi * 0.9); c.restore(); c.close_path(); c.fill()
    if beard:
        bc = HAIRS.get(beard, hc)
        blob(c, [(hx - hr * 0.92, hy + hr * 0.05), (hx - hr * 0.75, hy + hr * 0.95), (hx, hy + hr * 1.45), (hx + hr * 0.75, hy + hr * 0.95), (hx + hr * 0.92, hy + hr * 0.05),
                 (hx + hr * 0.5, hy + hr * 0.6), (hx, hy + hr * 0.7), (hx - hr * 0.5, hy + hr * 0.6)], bc, lw, 0.45)
    face(c, hx, hy, hr, emo, female, skc, look_dx=0.2, makeup=makeup, t=t, seed=seed)
    if metal_nose:   # Tycho Brahe's shiny metal nose bridge
        blob(c, [(hx - hr * 0.1, hy - hr * 0.05), (hx + hr * 0.12, hy - hr * 0.05), (hx + hr * 0.16, hy + hr * 0.26), (hx - hr * 0.08, hy + hr * 0.3)], GOLD, 3, 0.5)
        c.set_source_rgba(1, 1, 1, 0.7); c.new_path(); c.arc(hx, hy + hr * 0.05, hr * 0.04, 0, 7); c.fill()
    if beard:   # moustache over mouth line
        bc = HAIRS.get(beard, hc)
        blob(c, [(hx - hr * 0.35, hy + hr * 0.45), (hx, hy + hr * 0.33), (hx + hr * 0.35, hy + hr * 0.45), (hx, hy + hr * 0.5)], bc, 3, 0.5)
    if head not in ("veil", "headscarf", "wimple", "wig_white", "turban", "tophat", "helmet", "bandana_patch", "bandana", "bandana_spots", "tricorne_wig"):
        hair_front(c, hx, hy, hr, hair, hc, lw)
    if head and head not in ("veil", "headscarf", "wimple"): headwear(c, hx, hy, hr, head, lw, headcloth)
    if jewel in ("collar", "egypt_collar") and female:
        for side in (-1, 1): ellipse(c, hx + side * hr * 0.98, hy + hr * 0.4, hr * 0.09, hr * 0.12, GOLD, 2.5)
    if shiny_head:
        c.set_source_rgba(1, 1, 1, 0.75); c.set_line_width(12); c.new_path(); c.arc(hx - hr * 0.1, hy - hr * 0.2, hr * 0.7, math.pi * 1.15, math.pi * 1.55); c.stroke()
        ph = (t * 1.3) % 1; star(c, hx - hr * 0.35, hy - hr * 0.85, 16 + 16 * math.sin(ph * math.pi), (1, 1, 0.9), math.sin(ph * math.pi))
    if sweat:
        for k, (dx, dy) in enumerate(((0.95, -0.55), (1.12, -0.2))):
            c.set_source_rgb(0.6, 0.85, 1); c.new_path(); c.move_to(hx + hr * dx, hy + hr * dy); c.curve_to(hx + hr * (dx - 0.1), hy + hr * (dy + 0.18), hx + hr * (dx + 0.1), hy + hr * (dy + 0.18), hx + hr * dx, hy + hr * dy)
            c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.5); c.stroke()
    if stink:
        stink_lines(c, hx + hr * 1.3, hy - hr * 0.6, hr * 0.9, t)
    if sparkle_teeth:
        ph = (t * 1.5) % 1; a = math.sin(ph * math.pi)
        star(c, hx + hr * 0.35, hy + hr * 0.45, 18 + 14 * a, (1, 1, 1), a)
    # item in the right hand
    if held:
        hx_, hy_ = hands[1]
        c.save(); c.translate(hx_, hy_ - 6); c.scale(facing, 1); thing(c, held, 0, 0, 0.6, t); c.restore()
    c.restore()
    return {"hands": [(x + hx_ * s * facing, y + hy_ * s) for hx_, hy_ in hands], "head": (x + hx * s * facing, y + hy * s), "top": y - 560 * s}


def star(c, x, y, r, colr=(1, 0.95, 0.6), a=1.0):
    c.set_source_rgba(*colr, a); c.new_path(); c.move_to(x, y - r); c.line_to(x + r * 0.22, y - r * 0.22); c.line_to(x + r, y); c.line_to(x + r * 0.22, y + r * 0.22)
    c.line_to(x, y + r); c.line_to(x - r * 0.22, y + r * 0.22); c.line_to(x - r, y); c.line_to(x - r * 0.22, y - r * 0.22); c.close_path(); c.fill()


def stink_lines(c, x, y, h, t, colr=(0.45, 0.62, 0.22)):
    """wavy green stink lines rising from (x, y)"""
    c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 0, 1):
        ph = (t * 0.6 + (k + 1) * 0.3) % 1
        c.set_source_rgba(*colr, 0.85 * math.sin(ph * math.pi) + 0.15); c.set_line_width(h * 0.06)
        x0 = x + k * h * 0.35; y0 = y - ph * h * 0.3
        c.new_path(); c.move_to(x0, y0)
        for j in range(3): c.curve_to(x0 - h * 0.12, y0 - h * (0.15 + j * 0.3), x0 + h * 0.12, y0 - h * (0.25 + j * 0.3), x0, y0 - h * (0.3 + j * 0.3))
        c.stroke()
    c.restore()


def _lerp(a, b, k, off):
    x = a[0] + (b[0] - a[0]) * k; y = a[1] + (b[1] - a[1]) * k
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1
    return (x - dy / L * off, y + dx / L * off)


LOOKS = {
    # Egypt
    "cleopatra": dict(outfit="egypt_dress", cloth="white", skin="olive", hair="egypt_bob", haircol="black", head="egypt_band", jewel="collar", makeup="kohl", female=True),
    "egypt_woman": dict(outfit="egypt_dress", cloth="white", skin="brown", hair="braids", haircol="black", head="headband", headcloth="gold", jewel="collar", female=True),
    "egypt_servant": dict(outfit="egypt_dress", cloth="linen", skin="brown", hair="braids", haircol="black", head="headband", headcloth="red", female=True),
    "egypt_old_woman": dict(outfit="robe", cloth="linen", skin="tan", hair="long", haircol="grey", head="headscarf", headcloth="cream", female=True),
    "egypt_man": dict(outfit="egypt_kilt", cloth="white", skin="brown", hair="bald", female=False, jewel="collar"),
    "egypt_priest": dict(outfit="robe", cloth="white", skin="brown", hair="bald", female=False, jewel="collar"),
    "pharaoh": dict(outfit="egypt_kilt", cloth="white", skin="brown", hair="bald", head="crown", jewel="collar", female=False),
    # Rome
    "roman_general": dict(outfit="soldier", cloth=(0.78, 0.62, 0.32), cloth2="red", skin="fair", hair="short_curly", haircol="brown", female=False),
    "roman_senator": dict(outfit="toga", cloth="white", skin="fair", hair="short", haircol="grey", female=False, head="laurel"),
    "roman_woman": dict(outfit="gown", cloth="cream", cloth2="teal", skin="fair", hair="bun", haircol="auburn", female=True, jewel="pearls"),
    "emperor": dict(outfit="toga", cloth="white", skin="fair", hair="receding", haircol="grey", head="laurel", female=False, body="round"),
    "roman_young": dict(outfit="toga", cloth="white", skin="fair", hair="short_curly", haircol="brown", female=False),
    "roman_worker": dict(outfit="egypt_kilt", cloth="linen", skin="olive", hair="short", haircol="black", female=False),
    "poet": dict(outfit="toga", cloth="cream", skin="fair", hair="short_curly", haircol="black", female=False),
    # Medieval / Byzantine
    "queen": dict(outfit="gown", cloth="purple", cloth2="gold", skin="light", hair="long_wavy", haircol="black", head="crown", jewel="pearls", female=True),
    "princess": dict(outfit="gown", cloth="purple", cloth2="gold", skin="light", hair="long_wavy", haircol="black", head="tiara", jewel="pearls", female=True),
    "king": dict(outfit="royal_robe", cloth="red", skin="fair", hair="short", haircol="brown", head="crown", beard="brown", female=False),
    "tycho": dict(outfit="tunic", cloth="black", cloth2=(0.85, 0.7, 0.3), skin="fair", hair="receding", haircol="auburn", beard="auburn", female=False),
    "byron": dict(outfit="victorian", cloth="navy", cloth2="white", skin="light", hair="short_curly", haircol="black", female=False),
    "justinian": dict(outfit="robe", cloth="purple", skin="olive", hair="short", haircol="brown", head="crown", female=False),
    "noble_man": dict(outfit="tunic", cloth="maroon", cloth2="brown", skin="fair", hair="short", haircol="brown", beard="brown", female=False),
    "peasant_man": dict(outfit="peasant", cloth="brown", cloth2="grey", skin="tan", hair="short", haircol="brown", beard="brown", female=False),
    "peasant_woman": dict(outfit="gown", cloth="brown", cloth2="cream", skin="tan", hair="long", haircol="brown", head="headscarf", headcloth="cream", female=True),
    "maid": dict(outfit="gown", cloth="grey", cloth2="white", skin="fair", hair="bun", haircol="blonde", head="cap", female=True),
    "monk": dict(outfit="monk", cloth="brown", skin="fair", hair="tonsure", haircol="brown", female=False),
    "nun": dict(outfit="nun", cloth="black", skin="fair", hair="bald", head="wimple", female=True, jewel="cross"),
    "bishop": dict(outfit="robe", cloth="white", skin="fair", hair="short", haircol="grey", female=False, jewel="cross"),
    "doctor": dict(outfit="robe", cloth="black", skin="fair", hair="receding", haircol="grey", beard="grey", female=False),
    # Early modern
    "marie_antoinette": dict(outfit="gown", cloth="blue", cloth2="cream", skin="light", hair="bun", haircol="white", head="pouf_ship", jewel="pearls", female=True),
    "marie_antoinette_feathers": dict(outfit="gown", cloth="pink", cloth2="cream", skin="light", hair="bun", haircol="white", head="pouf", jewel="pearls", female=True),
    "pouf_lady": dict(outfit="gown", cloth="green", cloth2="cream", skin="light", hair="bun", haircol="white", head="pouf_garden", jewel="pearls", female=True),
    "pouf_lady_inoc": dict(outfit="gown", cloth="maroon", cloth2="cream", skin="fair", hair="bun", haircol="white", head="pouf_inoc", jewel="pearls", female=True),
    "leonard": dict(outfit="victorian", cloth="purple", cloth2="white", skin="light", hair="periwig", haircol="white", female=False),
    "maria_theresa": dict(outfit="gown", cloth="black", cloth2="white", skin="light", hair="bun", haircol="brown", head="veil", headcloth="black", jewel="pearls", female=True),
    "louis_xvi": dict(outfit="royal_robe", cloth="blue", cloth2="gold", skin="light", hair="periwig", haircol="white", female=False),
    "hermit": dict(outfit="robe", cloth="brown", skin="fair", hair="long", haircol="grey", beard="grey", female=False),
    "charles_hamilton": dict(outfit="victorian", cloth="green", cloth2="cream", skin="light", hair="short", haircol="white", head="wig_white", female=False),
    "horace_walpole": dict(outfit="victorian", cloth="navy", cloth2="white", skin="light", hair="short", haircol="white", head="wig_white", female=False),
    "aristides": dict(outfit="toga", cloth="white", cloth2="blue", skin="olive", hair="short_curly", haircol="brown", beard="brown", female=False),
    "athenian_farmer": dict(outfit="tunic", cloth="brown", skin="tan", hair="short_curly", haircol="black", beard="black", female=False),
    "athenian_citizen": dict(outfit="toga", cloth="cream", skin="olive", hair="short_curly", haircol="black", beard="black", female=False),
    "hoplite": dict(outfit="soldier", cloth="red", skin="olive", hair="short_curly", haircol="brown", beard="brown", head="helmet", female=False),
    "lady_1700s": dict(outfit="gown", cloth="pink", cloth2="cream", skin="light", hair="bun", haircol="white", head="wig_white", jewel="pearls", female=True),
    "gentleman_1700s": dict(outfit="victorian", cloth="navy", cloth2="cream", skin="light", hair="short", haircol="white", head="wig_white", female=False),
    "victorian_man": dict(outfit="victorian", cloth="black", cloth2="grey", skin="light", hair="short", haircol="brown", head="tophat", beard="brown", female=False),
    "victorian_woman": dict(outfit="gown", cloth="teal", cloth2="cream", skin="light", hair="bun", haircol="brown", jewel="pearls", female=True),
    "merchant": dict(outfit="kaftan", cloth="green", skin="tan", hair="short", haircol="black", head="turban", headcloth="cream", beard="black", female=False),
    "egypt_cone_woman": dict(outfit="egypt_dress", cloth="white", skin="brown", hair="braids", haircol="black", head="head_cone", jewel="collar", makeup="kohl", female=True),
    "egypt_cone_man": dict(outfit="egypt_kilt", cloth="white", skin="brown", hair="egypt_bob", haircol="black", head="head_cone", jewel="collar", female=False),
    "egypt_worker": dict(outfit="egypt_kilt", cloth="linen", skin="brown", hair="short", haircol="black", female=False),
    "egypt_scribe": dict(outfit="robe", cloth="white", skin="tan", hair="egypt_bob", haircol="black", head="headband", headcloth="blue", female=False),
    "boy_pharaoh": dict(outfit="egypt_kilt", cloth="white", skin="brown", hair="bald", head="crown", jewel="collar", body="child", female=False),
    "herodotus": dict(outfit="toga", cloth="cream", skin="olive", hair="short_curly", haircol="grey", beard="grey", female=False),
    "pettigrew": dict(outfit="victorian", cloth="black", cloth2="white", skin="light", hair="receding", haircol="grey", beard="grey", female=False),
    "duke_hamilton": dict(outfit="victorian", cloth="navy", cloth2="white", skin="light", hair="short", haircol="white", jewel="cross", female=False),
    "georgian_footman": dict(outfit="victorian", cloth="red", cloth2="cream", skin="light", hair="short", haircol="white", head="wig_white", female=False),
    "georgian_gardener": dict(outfit="peasant", cloth="brown", cloth2="cream", skin="fair", hair="short", haircol="brown", head="cap", female=False),
    "scientist": dict(outfit="tunic", cloth="white", cloth2="white", skin="fair", hair="short", haircol="brown", female=False),
    "scientist_woman": dict(outfit="tunic", cloth="white", cloth2="white", skin="light", hair="long", haircol="blonde", female=True),
    "child": dict(outfit="tunic", cloth="blue", cloth2="brown", skin="tan", hair="short", haircol="brown", body="child", female=False),
    # Versailles (Louis XIV era)
    "louis_xiv": dict(outfit="victorian", cloth=(0.18, 0.24, 0.62), cloth2="white", skin="fair", hair="periwig", haircol="black", head="crown", female=False),
    "louis_xiv_nightgown": dict(outfit="robe", cloth="cream", skin="fair", hair="periwig", haircol="black", female=False),
    "courtier": dict(outfit="victorian", cloth="maroon", cloth2="white", skin="light", hair="periwig", haircol="brown", female=False),
    "courtier_2": dict(outfit="victorian", cloth="teal", cloth2="cream", skin="fair", hair="periwig", haircol="blonde", female=False),
    "court_lady": dict(outfit="gown", cloth="blue", cloth2="cream", skin="light", hair="bun", haircol="brown", jewel="pearls", female=True),
    "palatine": dict(outfit="gown", cloth="green", cloth2="gold", skin="fair", hair="bun", haircol="brown", jewel="pearls", female=True, body="round"),
    "lully": dict(outfit="victorian", cloth="black", cloth2="white", skin="tan", hair="periwig", haircol="brown", female=False),
    "royal_surgeon": dict(outfit="victorian", cloth="black", cloth2="white", skin="fair", hair="periwig", haircol="grey", female=False),
    "royal_doctor": dict(outfit="robe", cloth="black", skin="fair", hair="periwig", haircol="grey", female=False),
    "swiss_guard": dict(outfit="soldier", cloth="red", cloth2="blue", skin="fair", hair="short", haircol="brown", beard="brown", female=False),
    "valet": dict(outfit="victorian", cloth="navy", cloth2="white", skin="fair", hair="short", haircol="white", head="wig_white", female=False),
    # Victorian London (Great Stink)
    "disraeli": dict(outfit="victorian", cloth="black", cloth2="white", skin="light", hair="short_curly", haircol="black", beard="black", female=False),
    "queen_victoria": dict(outfit="gown", cloth="black", cloth2=(0.3, 0.26, 0.34), skin="light", hair="bun", haircol="brown", head="tiara", jewel="pearls", female=True, body="round"),
    "prince_albert": dict(outfit="victorian", cloth="navy", cloth2="white", skin="light", hair="receding", haircol="brown", beard="brown", female=False),
    "bazalgette": dict(outfit="victorian", cloth="black", cloth2="grey", skin="light", hair="receding", haircol="black", beard="black", female=False),
    "mp": dict(outfit="victorian", cloth="grey", cloth2="white", skin="fair", hair="short", haircol="grey", beard="grey", female=False),
    "thames_boatman": dict(outfit="peasant", cloth="brown", cloth2="grey", skin="tan", hair="short", haircol="brown", head="cap", female=False),
    # Medieval England (eel rents)
    "william_conqueror": dict(outfit="royal_robe", cloth="red", skin="fair", hair="short", haircol="brown", head="crown", female=False, body="round"),
    "reeve": dict(outfit="tunic", cloth="green", cloth2="brown", skin="fair", hair="short", haircol="brown", beard="brown", female=False),
    "henry_i": dict(outfit="royal_robe", cloth="blue", skin="fair", hair="short", haircol="grey", head="crown", beard="grey", female=False),
    # Heian Japan
    "heian_lady": dict(outfit="gown", cloth=(0.72, 0.15, 0.25), cloth2=(0.95, 0.75, 0.3), skin="light", hair="long", haircol="black", female=True),
    "heian_lady_2": dict(outfit="gown", cloth=(0.25, 0.4, 0.65), cloth2=(0.9, 0.85, 0.7), skin="light", hair="long", haircol="black", female=True),
    "heian_noble": dict(outfit="robe", cloth=(0.2, 0.22, 0.4), skin="light", hair="bun", haircol="black", female=False),
    # Medieval / early-modern medicine
    "physician": dict(outfit="robe", cloth="maroon", skin="fair", hair="short", haircol="brown", beard="brown", head="cap", female=False),
    "barber_surgeon": dict(outfit="tunic", cloth="blue", cloth2="brown", skin="tan", hair="short", haircol="black", female=False),
    "apothecary_man": dict(outfit="robe", cloth="green", skin="fair", hair="receding", haircol="grey", beard="grey", female=False),
    "patient_man": dict(outfit="peasant", cloth="grey", cloth2="brown", skin="fair", hair="short", haircol="brown", female=False),
    "patient_woman": dict(outfit="gown", cloth="green", cloth2="cream", skin="fair", hair="long", haircol="auburn", head="headscarf", headcloth="cream", female=True),
    "charles_ii": dict(outfit="victorian", cloth=(0.55, 0.1, 0.15), cloth2="white", skin="olive", hair="periwig", haircol="black", head="crown", female=False),
    "charles_ii_bed": dict(outfit="robe", cloth="white", skin="olive", hair="periwig", haircol="black", female=False),
    "stuart_doctor": dict(outfit="robe", cloth="black", skin="fair", hair="periwig", haircol="grey", female=False),
    "queen_anne": dict(outfit="gown", cloth=(0.55, 0.12, 0.2), cloth2="gold", skin="light", hair="bun", haircol="brown", head="crown", jewel="pearls", female=True, body="round"),
    "tudor_doctor": dict(outfit="robe", cloth="black", skin="fair", hair="short", haircol="grey", beard="grey", head="cap", female=False),
    "venice_apothecary": dict(outfit="robe", cloth="red", skin="olive", hair="short", haircol="black", beard="black", head="cap", female=False),
    # Victorian London's worst jobs
    "mayhew": dict(outfit="victorian", cloth="brown", cloth2="cream", skin="light", hair="receding", haircol="brown", head="tophat", female=False, body="round"),
    "knocker_upper": dict(outfit="gown", cloth=(0.25, 0.25, 0.3), cloth2=(0.85, 0.8, 0.7), skin="fair", hair="bun", haircol="grey", head="cap", female=True),
    "mill_worker": dict(outfit="peasant", cloth="grey", cloth2="brown", skin="fair", hair="short", haircol="brown", head="flat_cap", female=False),
    "mudlark": dict(outfit="peasant", cloth=(0.45, 0.38, 0.3), cloth2=(0.35, 0.3, 0.25), skin="tan", hair="short", haircol="brown", head="flat_cap", female=False),
    "jack_black": dict(outfit="victorian", cloth=(0.2, 0.45, 0.25), cloth2="white", skin="fair", hair="short", haircol="black", head="tophat", female=False),
    "nightman": dict(outfit="peasant", cloth=(0.35, 0.32, 0.28), cloth2=(0.5, 0.42, 0.3), skin="tan", hair="short", haircol="black", head="flat_cap", beard="black", female=False),
    "tosher": dict(outfit="peasant", cloth=(0.3, 0.26, 0.2), cloth2=(0.75, 0.7, 0.55), skin="fair", hair="short", haircol="grey", beard="grey", head="flat_cap", female=False),
    "pure_finder": dict(outfit="gown", cloth=(0.4, 0.33, 0.28), cloth2=(0.55, 0.45, 0.35), skin="fair", hair="bun", haircol="grey", head="headscarf", headcloth="brown", female=True),
    "tanner": dict(outfit="peasant", cloth="brown", cloth2=(0.6, 0.5, 0.35), skin="fair", hair="short", haircol="brown", beard="brown", female=False, body="broad"),
    "insect_lady": dict(outfit="gown", cloth=(0.85, 0.8, 0.55), cloth2=(0.4, 0.6, 0.35), skin="light", hair="long", haircol="black", female=True),
}


# Ancient Greece (Weird Things Ancient Greeks Did)
LOOKS.update({
    "chassenee": dict(outfit="robe", cloth="black", skin="fair", hair="short", haircol="brown", head="cap", female=False),
    "medieval_judge": dict(outfit="robe", cloth="maroon", skin="fair", hair="short", haircol="grey", beard="grey", female=False, jewel="cross"),
    "medieval_dandy": dict(outfit="tunic", cloth="green", cloth2="gold", skin="fair", hair="short_curly", haircol="brown", female=False),
    "gerald": dict(outfit="robe", cloth="white", skin="fair", hair="tonsure", haircol="brown", female=False),
    "albertus": dict(outfit="monk", cloth="black", skin="fair", hair="tonsure", haircol="grey", female=False),
    "innocent_iii": dict(outfit="royal_robe", cloth="white", skin="fair", hair="short", haircol="grey", head="crown", female=False, jewel="cross"),
    "weevil_lawyer": dict(outfit="robe", cloth="navy", skin="fair", hair="receding", haircol="grey", beard="grey", female=False),
    "ekirch": dict(outfit="victorian", cloth="navy", skin="fair", hair="receding", haircol="grey", female=False),
})
LOOKS.update({
    "pythagoras": dict(outfit="robe", cloth="white", cloth2="cream", skin="olive", hair="long", haircol="grey", beard="grey", head="turban", headcloth="cream", female=False),
    "pythagorean": dict(outfit="robe", cloth="white", skin="olive", hair="short_curly", haircol="black", beard="black", female=False),
    "pythagorean_2": dict(outfit="robe", cloth="linen", skin="tan", hair="short", haircol="brown", female=False),
    "aeschylus": dict(outfit="toga", cloth="cream", cloth2="blue", skin="olive", hair="bald", haircol="grey", beard="grey", female=False),
    "aeschylus_soldier": dict(outfit="soldier", cloth=(0.78, 0.62, 0.32), cloth2="blue", skin="olive", hair="bald", haircol="grey", beard="grey", head="helmet", female=False),
    "chrysippus": dict(outfit="toga", cloth="white", cloth2="green", skin="olive", hair="receding", haircol="white", beard="white", female=False, body="round"),
    "draco": dict(outfit="robe", cloth=(0.35, 0.3, 0.45), skin="olive", hair="short", haircol="grey", beard="grey", female=False),
    "solon": dict(outfit="toga", cloth="white", skin="olive", hair="short_curly", haircol="white", beard="white", female=False),
    "plutarch": dict(outfit="toga", cloth="cream", skin="olive", hair="receding", haircol="brown", beard="brown", female=False),
    "aristophanes": dict(outfit="toga", cloth=(0.95, 0.85, 0.6), skin="olive", hair="receding", haircol="black", beard="black", female=False),
    "odysseus": dict(outfit="tunic", cloth="brown", cloth2="brown", skin="tan", hair="short_curly", haircol="brown", beard="brown", head="cap", female=False),
    "symposiast": dict(outfit="toga", cloth="white", cloth2="red", skin="olive", hair="short_curly", haircol="black", beard="black", head="laurel", female=False),
    "symposiast_2": dict(outfit="toga", cloth=(0.75, 0.85, 0.95), skin="tan", hair="short", haircol="brown", head="laurel", female=False),
    "greek_woman": dict(outfit="gown", cloth="white", cloth2="blue", skin="olive", hair="bun", haircol="black", head="headband", headcloth="gold", female=True),
    "spartan": dict(outfit="soldier", cloth="red", cloth2="red", skin="tan", hair="long", haircol="brown", beard="brown", female=False, body="broad"),
    "spartan_old": dict(outfit="robe", cloth="red", skin="tan", hair="long", haircol="grey", beard="grey", female=False),
    "spartan_cook": dict(outfit="peasant", cloth="linen", cloth2="brown", skin="tan", hair="short", haircol="black", beard="black", female=False),
    "demaratus": dict(outfit="robe", cloth="red", skin="tan", hair="long", haircol="white", beard="white", female=False),
    "xerxes": dict(outfit="kaftan", cloth="purple", skin="tan", hair="long", haircol="black", beard="black", head="crown", female=False),
    "persian_scout": dict(outfit="kaftan", cloth="blue", skin="tan", hair="short", haircol="black", beard="black", head="turban", headcloth="cream", female=False),
    "pontus_king": dict(outfit="royal_robe", cloth="purple", skin="fair", hair="short_curly", haircol="brown", beard="brown", head="crown", female=False, body="round"),
    "dionysius": dict(outfit="royal_robe", cloth="red", skin="olive", hair="short_curly", haircol="black", beard="black", head="laurel", female=False),
    "sybarite": dict(outfit="toga", cloth="purple", skin="fair", hair="short_curly", haircol="blonde", head="laurel", jewel="pearls", female=False, body="round"),
    "scythian_archer": dict(outfit="tunic", cloth=(0.75, 0.5, 0.2), cloth2=(0.55, 0.25, 0.2), skin="fair", hair="short", haircol="auburn", beard="auburn", head="cap", female=False),
    "scythian_archer_2": dict(outfit="tunic", cloth=(0.3, 0.45, 0.35), cloth2=(0.55, 0.25, 0.2), skin="fair", hair="short", haircol="blonde", beard="blonde", head="cap", female=False),
    "olympic_judge": dict(outfit="robe", cloth="purple", skin="olive", hair="short", haircol="grey", beard="grey", head="laurel", female=False),
    "greek_boxer": dict(outfit="tunic", cloth="white", cloth2="brown", skin="tan", hair="short_curly", haircol="black", female=False, body="broad"),
    "greek_boxer_2": dict(outfit="tunic", cloth=(0.85, 0.75, 0.55), cloth2="brown", skin="olive", hair="short", haircol="brown", beard="brown", female=False, body="broad"),
    "eupolus": dict(outfit="tunic", cloth=(0.6, 0.2, 0.2), cloth2="brown", skin="fair", hair="short_curly", haircol="brown", beard="brown", female=False, body="broad"),
    "callippus": dict(outfit="tunic", cloth=(0.25, 0.4, 0.7), cloth2="brown", skin="olive", hair="short", haircol="black", female=False),
    "pythia": dict(outfit="gown", cloth="white", cloth2="gold", skin="olive", hair="long", haircol="black", head="laurel", female=True),
    "modern_man": dict(outfit="victorian", cloth="grey", cloth2="white", skin="light", hair="receding", haircol="grey", female=False),
})


# ------------------------------------------------------------------ props
def thing(c, kind, x, y, s=1.0, t=0.0, colr=None):
    """props drawn with their base at (x, y)."""
    c.save(); c.translate(x, y); c.scale(s, s); lw = 5
    if kind == "bowl":
        c.new_path(); c.move_to(-90, -50); c.curve_to(-85, 20, 85, 20, 90, -50); c.close_path(); fill_stroke(c, (0.72, 0.42, 0.25), lw)
        ellipse(c, 0, -50, 90, 18, (0.42, 0.26, 0.16), lw)
        ellipse(c, 0, -50, 76, 12, col(colr, (0.36, 0.22, 0.12)), 0, stroke=False)
    elif kind == "jar":
        blob(c, [(-40, 0), (-62, -70), (-42, -140), (-28, -150), (28, -150), (42, -140), (62, -70), (40, 0)], col(colr, (0.78, 0.48, 0.30)), lw, 0.4)
        ellipse(c, 0, -150, 30, 9, (0.4, 0.25, 0.15), lw)
        c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(8); c.new_path(); c.arc(-15, -80, 40, math.pi * 0.9, math.pi * 1.3); c.stroke()
        c.set_source_rgb(*shade(col(colr, (0.78, 0.48, 0.30)), 0.6)); c.set_line_width(4)
        c.new_path(); c.move_to(-58, -90); c.curve_to(-20, -80, 20, -80, 58, -90); c.stroke()
    elif kind == "scroll":
        poly(c, [(-110, -60), (110, -60), (110, 0), (-110, 0)], (0.96, 0.88, 0.66), lw)
        for k in range(4): c.set_source_rgba(0.35, 0.25, 0.15, 0.7); c.new_path(); c.rectangle(-90, -50 + k * 12, 150 - (k % 2) * 40, 4); c.fill()
        for sx in (-110, 110): ellipse(c, sx, -30, 14, 34, (0.88, 0.76, 0.52), lw)
    elif kind == "lamp":       # oil lamp with flame
        c.new_path(); c.move_to(-50, 0); c.curve_to(-55, -40, 40, -45, 60, -25); c.line_to(70, -10); c.curve_to(40, 5, -30, 8, -50, 0); c.close_path(); fill_stroke(c, (0.75, 0.45, 0.25), lw)
        fl = 1 + 0.15 * math.sin(t * 13)
        for k, (cr, rr) in enumerate((((1, 0.6, 0.1), 1.0), ((1, 0.9, 0.4), 0.55))):
            c.set_source_rgb(*cr); c.new_path(); c.move_to(62, -20); c.curve_to(48, -45 * rr * fl, 70, -70 * rr * fl, 70, -85 * rr * fl); c.curve_to(82, -60 * rr * fl, 84, -40 * rr * fl, 66, -20); c.fill()
        g = cairo.RadialGradient(68, -50, 5, 68, -50, 140); g.add_color_stop_rgba(0, 1, 0.8, 0.4, 0.35); g.add_color_stop_rgba(1, 1, 0.8, 0.4, 0)
        c.set_source(g); c.new_path(); c.arc(68, -50, 140, 0, 7); c.fill()
    elif kind == "candle":
        poly(c, [(-14, 0), (-14, -110), (14, -110), (14, 0)], (0.97, 0.94, 0.85), 4)
        fl = 1 + 0.15 * math.sin(t * 11)
        c.set_source_rgb(1, 0.75, 0.2); c.new_path(); c.move_to(0, -112); c.curve_to(-14, -130, -4, -150 * fl, 0, -165 * fl); c.curve_to(6, -150 * fl, 14, -130, 0, -112); c.fill()
        g = cairo.RadialGradient(0, -140, 4, 0, -140, 160); g.add_color_stop_rgba(0, 1, 0.85, 0.45, 0.4); g.add_color_stop_rgba(1, 1, 0.85, 0.45, 0)
        c.set_source(g); c.new_path(); c.arc(0, -140, 160, 0, 7); c.fill()
    elif kind == "goblet":
        c.new_path(); c.move_to(-40, -120); c.curve_to(-38, -60, 38, -60, 40, -120); c.close_path(); fill_stroke(c, GOLD, lw)
        poly(c, [(-6, -70), (6, -70), (8, -15), (-8, -15)], GOLD, 4); ellipse(c, 0, -10, 34, 10, GOLD, 4)
        ellipse(c, 0, -120, 40, 8, (0.55, 0.08, 0.15), 4)
    elif kind == "fork":
        c.set_source_rgb(*GOLD); c.set_line_width(9); c.new_path(); c.move_to(0, 0); c.line_to(0, -110); c.stroke()
        c.set_line_width(7)
        for dx in (-12, 12): c.new_path(); c.move_to(0, -105); c.curve_to(dx, -112, dx, -130, dx, -165); c.stroke()
        c.set_source_rgb(*INK); c.set_line_width(2.5); c.new_path(); c.move_to(-4, 0); c.line_to(-4, -110); c.stroke()
    elif kind == "crown":
        c.save(); c.translate(0, -60); headwear(c, 0, 60, 70, "crown", 5); c.restore()
    elif kind == "coins":
        for k, (dx, dy) in enumerate(((-30, 0), (10, -4), (40, 2), (-10, -22), (22, -26), (5, -46))):
            ellipse(c, dx, dy, 26, 12, GOLD, 4)
    elif kind == "plate":
        ellipse(c, 0, -10, 110, 28, (0.92, 0.9, 0.86), lw)
        blob(c, [(-60, -20), (-40, -60), (10, -70), (60, -45), (55, -20)], (0.62, 0.32, 0.18), 4)
    elif kind == "bread":
        blob(c, [(-70, 0), (-60, -45), (0, -60), (60, -45), (70, 0)], (0.85, 0.6, 0.3), lw)
    elif kind == "herbs":
        for k in range(7):
            c.set_source_rgb(0.25, 0.5, 0.25); c.set_line_width(5); c.new_path(); c.move_to(0, 0); c.curve_to(-30 + k * 10, -40, -50 + k * 16, -70, -60 + k * 20, -110); c.stroke()
            ellipse(c, -60 + k * 20, -110, 12, 7, (0.35, 0.62, 0.3), 2)
    elif kind == "potion":
        blob(c, [(-40, 0), (-50, -50), (-18, -90), (-14, -130), (14, -130), (18, -90), (50, -50), (40, 0)], col(colr, (0.45, 0.75, 0.55)), lw, 0.45)
        poly(c, [(-16, -130), (16, -130), (14, -150), (-14, -150)], (0.6, 0.42, 0.25), 4)
    elif kind == "book":
        poly(c, [(-80, 0), (-80, -110), (80, -110), (80, 0)], col(colr, (0.5, 0.15, 0.15)), lw)
        poly(c, [(-70, -8), (-70, -100), (70, -100), (70, -8)], (0.96, 0.92, 0.82), 3)
    elif kind == "dung":     # unappetising brown lumps with stink lines
        for (dx, dy, r) in ((-30, -15, 30), (20, -18, 28), (-5, -40, 26)):
            ellipse(c, dx, dy, r, r * 0.75, (0.40, 0.27, 0.12), 4)
        c.set_source_rgba(0.45, 0.6, 0.25, 0.8); c.set_line_width(5)
        for k in (-1, 0, 1):
            c.new_path(); c.move_to(k * 28, -70)
            for j in range(4): c.curve_to(k * 28 - 12, -80 - j * 22, k * 28 + 12, -90 - j * 22, k * 28, -100 - j * 22 + math.sin(t * 3 + k) * 4)
            c.stroke()
    elif kind == "cat":
        blob(c, [(-60, 0), (-65, -60), (-30, -90), (30, -85), (60, -50), (55, 0)], (0.9, 0.6, 0.3), lw)
        ellipse(c, 50, -105, 40, 36, (0.9, 0.6, 0.3), lw)
        for side in (-1, 1): poly(c, [(50 + side * 30, -128), (50 + side * 38, -165), (50 + side * 10, -138)], (0.9, 0.6, 0.3), 4)
        for side in (-1, 1): ellipse(c, 50 + side * 14, -108, 6, 8, INK, 0, stroke=False)
    elif kind == "chest":
        poly(c, [(-110, 0), (-110, -90), (110, -90), (110, 0)], (0.5, 0.3, 0.16), lw)
        c.new_path(); c.move_to(-110, -90); c.curve_to(-110, -150, 110, -150, 110, -90); c.close_path(); fill_stroke(c, (0.55, 0.33, 0.18), lw)
        for k in (-60, 60): c.set_source_rgb(*GOLD); c.new_path(); c.rectangle(k - 8, -140, 16, 140); c.fill()
        for k in range(5): ellipse(c, -60 + k * 30, -100, 12, 7, GOLD, 3)
    elif kind == "bathtub":
        c.new_path(); c.move_to(-230, -150); c.line_to(230, -150); c.curve_to(225, -20, 180, 0, 150, 0); c.line_to(-150, 0); c.curve_to(-180, 0, -225, -20, -230, -150); c.close_path()
        fill_stroke(c, (0.97, 0.97, 0.97), 6)
        ellipse(c, 0, -150, 230, 26, (0.75, 0.88, 0.95), 5)
        for k in range(9): ellipse(c, -170 + k * 42, -150 + (k % 3) * 6 - 6, 10, 6, (0.85, 0.2, 0.3), 2)
    elif kind == "vat":        # stone tub full of yellow liquid
        c.new_path(); c.move_to(-170, -150); c.line_to(170, -150); c.line_to(150, 0); c.line_to(-150, 0); c.close_path(); fill_stroke(c, (0.78, 0.74, 0.68), 6)
        for k in range(3): c.set_source_rgba(*INK, 0.25); c.set_line_width(3); c.new_path(); c.move_to(-160 + k * 3, -100 + k * 45); c.line_to(160 - k * 3, -100 + k * 45); c.stroke()
        ellipse(c, 0, -150, 170, 26, col(colr, (0.93, 0.82, 0.35)), 5)
        for k in range(5): ellipse(c, -110 + k * 55, -150 + (k % 2) * 6, 10, 5, shade(col(colr, (0.93, 0.82, 0.35)), 1.1), 2)
    elif kind == "amphora":
        blob(c, [(-10, 0), (-45, -60), (-55, -150), (-30, -210), (-18, -250), (18, -250), (30, -210), (55, -150), (45, -60), (10, 0)], col(colr, (0.78, 0.45, 0.28)), 5, 0.45)
        for side in (-1, 1): c.set_source_rgb(*INK); c.set_line_width(9); c.new_path(); c.move_to(side * 18, -240); c.curve_to(side * 50, -245, side * 55, -215, side * 32, -200); c.stroke()
    elif kind == "big_coin":     # gold coin with an emperor profile
        ellipse(c, 0, -110, 110, 110, (0.88, 0.66, 0.18), 6); ellipse(c, 0, -110, 92, 92, GOLD, 4)
        blob(c, [(-35, -60), (-45, -120), (-20, -165), (25, -170), (45, -140), (40, -115), (55, -100), (35, -95), (30, -60)], (0.86, 0.64, 0.18), 4)
        for k in range(6): ellipse(c, -38 + k * 13, -165 + abs(k - 2.5) * 6, 8, 5, (0.8, 0.58, 0.15), 2)
        c.set_source_rgba(1, 1, 1, 0.4); c.set_line_width(10); c.new_path(); c.arc(0, -110, 75, math.pi * 1.1, math.pi * 1.4); c.stroke()
    elif kind == "pot_urine":    # clay collection pot with yellow liquid
        blob(c, [(-70, 0), (-95, -90), (-75, -170), (75, -170), (95, -90), (70, 0)], (0.75, 0.42, 0.26), 6, 0.4)
        ellipse(c, 0, -170, 76, 18, (0.93, 0.8, 0.25), 5)
        for k in range(3): ellipse(c, -30 + k * 30, -172, 6, 3, (1, 0.92, 0.5), 0, stroke=False)
        c.set_source_rgba(1, 1, 1, 0.22); c.set_line_width(10); c.new_path(); c.arc(-30, -90, 55, math.pi * 0.85, math.pi * 1.25); c.stroke()
    elif kind == "toga_pile":    # dirty folded togas
        for k in range(3):
            blob(c, [(-110 + k * 10, -k * 40), (-115 + k * 10, -40 - k * 40), (110 - k * 10, -45 - k * 40), (115 - k * 10, -k * 40)], [(0.86, 0.82, 0.72), (0.8, 0.76, 0.64), (0.9, 0.86, 0.76)][k], 5, 0.3)
            for j in range(4): ellipse(c, -70 + j * 45 + k * 7, -20 - k * 40, 9, 6, (0.5, 0.4, 0.28), 0, stroke=False)
    elif kind == "toga_clean":   # bright white toga on a line, glowing
        g = cairo.RadialGradient(0, -150, 10, 0, -150, 260); g.add_color_stop_rgba(0, 1, 1, 0.85, 0.6); g.add_color_stop_rgba(1, 1, 1, 0.85, 0)
        c.set_source(g); c.new_path(); c.arc(0, -150, 260, 0, 7); c.fill()
        blob(c, [(-120, -300), (120, -300), (140, -40), (60, 0), (-60, 0), (-140, -40)], (1, 1, 0.99), 6, 0.3)
        c.set_source_rgb(0.65, 0.15, 0.2); c.set_line_width(14); c.new_path(); c.move_to(-120, -290); c.line_to(130, -30); c.stroke()
    elif kind == "tax_tablet":   # wax tablet / decree reading TAX
        poly(c, [(-120, 0), (-120, -170), (120, -170), (120, 0)], (0.6, 0.4, 0.22), 6)
        poly(c, [(-100, -20), (-100, -150), (100, -150), (100, -20)], (0.25, 0.2, 0.15), 4)
        c.select_font_face("Bebas Neue"); c.set_font_size(90); tw = c.text_extents("TAX").x_advance
        c.set_source_rgb(0.95, 0.85, 0.5); c.move_to(-tw / 2, -50); c.show_text("TAX")
    elif kind == "sign":         # wooden sign with text colr=str
        txt = str(colr or "")
        c.select_font_face("Bebas Neue"); c.set_font_size(70); tw = c.text_extents(txt).x_advance
        c.set_source_rgb(0.4, 0.26, 0.14); c.set_line_width(12); c.new_path(); c.move_to(0, 0); c.line_to(0, -120); c.stroke()
        poly(c, [(-tw / 2 - 30, -120), (tw / 2 + 30, -120), (tw / 2 + 30, -210), (-tw / 2 - 30, -210)], (0.72, 0.52, 0.3), 5)
        c.set_source_rgb(*INK); c.move_to(-tw / 2, -140); c.show_text(txt)
    elif kind == "twig_brush":
        c.set_source_rgb(0.55, 0.38, 0.2); c.set_line_width(10); c.new_path(); c.move_to(0, 0); c.line_to(0, -120); c.stroke()
        for k in range(5): c.new_path(); c.move_to(0, -118); c.line_to(-14 + k * 7, -150); c.set_line_width(4); c.stroke()
    elif kind == "scroll_open":
        poly(c, [(-140, 0), (-140, -230), (140, -230), (140, 0)], (0.96, 0.88, 0.66), 5)
        for k in range(7): c.set_source_rgba(0.3, 0.2, 0.12, 0.75); c.new_path(); c.rectangle(-110, -205 + k * 26, 200 - (k % 3) * 40, 8); c.fill()
        for yy in (-230, 0): ellipse(c, 0, yy, 150, 16, (0.88, 0.76, 0.52), 5)
    elif kind == "quill":
        blob(c, [(0, 0), (-10, -60), (10, -170), (40, -200), (20, -100)], (0.97, 0.97, 0.95), 4)
    elif kind == "bed":
        poly(c, [(-260, 0), (-260, -140), (260, -140), (260, 0)], (0.55, 0.36, 0.2), 6)
        poly(c, [(-250, -140), (-250, -190), (250, -190), (250, -140)], (0.97, 0.95, 0.9), 5)
        blob(c, [(-240, -190), (-235, -235), (-120, -240), (-110, -190)], (0.97, 0.95, 0.9), 5)
    elif kind == "table":
        poly(c, [(-260, -150), (260, -150), (260, -120), (-260, -120)], (0.55, 0.34, 0.18), 5)
        for sx in (-220, 220): poly(c, [(sx - 12, -120), (sx + 12, -120), (sx + 12, 0), (sx - 12, 0)], (0.48, 0.3, 0.16), 4)
    elif kind == "throne":
        poly(c, [(-110, 0), (-110, -360), (-70, -410), (70, -410), (110, -360), (110, 0)], GOLD, 6)
        poly(c, [(-80, -150), (-80, -340), (80, -340), (80, -150)], (0.55, 0.1, 0.15), 5)
    elif kind == "chaise_percee":   # royal 'pierced chair': velvet box-chair with a hidden pot
        poly(c, [(-120, 0), (-120, -170), (120, -170), (120, 0)], (0.55, 0.33, 0.16), lw)
        poly(c, [(-100, -20), (-100, -150), (100, -150), (100, -20)], (0.62, 0.40, 0.2), 4)
        for sx in (-120, 120): poly(c, [(sx - 10, -170), (sx + 10, -170), (sx + 10, -260), (sx - 10, -260)], GOLD, 4)
        poly(c, [(-130, -170), (130, -170), (120, -200), (-120, -200)], (0.7, 0.12, 0.18), lw)
        poly(c, [(-110, -260), (110, -260), (110, -420), (-110, -420)], (0.7, 0.12, 0.18), lw)
        for k in range(3): ellipse(c, -60 + k * 60, -340, 10, 10, GOLD, 3)
        ellipse(c, 0, -186, 55, 12, (0.15, 0.1, 0.08), 3)
        # pot peeking out underneath
        ellipse(c, 0, -10, 70, 16, (0.97, 0.97, 0.97), 4); ellipse(c, 0, -10, 70, 6, (0.25, 0.4, 0.75), 0, stroke=False)
    elif kind == "chamber_pot":
        c.new_path(); c.move_to(-90, -110); c.curve_to(-100, -20, -60, 0, 0, 0); c.curve_to(60, 0, 100, -20, 90, -110); c.close_path(); fill_stroke(c, (0.98, 0.97, 0.95), lw)
        ellipse(c, 0, -110, 100, 22, (0.98, 0.97, 0.95), lw); ellipse(c, 0, -110, 82, 14, col(colr, (0.93, 0.8, 0.3)), 3)
        c.set_source_rgb(0.25, 0.4, 0.75); c.set_line_width(8); c.new_path(); c.move_to(-95, -95); c.curve_to(-30, -88, 30, -88, 95, -95); c.stroke()
        c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.arc(112, -65, 30, -math.pi / 2, math.pi / 2); c.stroke()
        for k in range(3): ellipse(c, -40 + k * 40, -45, 10, 10, (0.25, 0.4, 0.75), 2)
    elif kind == "sword":            # court smallsword, point up
        poly(c, [(-7, -40), (7, -40), (2, -300), (-2, -300)], (0.85, 0.87, 0.9), 3)
        poly(c, [(-50, -40), (50, -40), (50, -28), (-50, -28)], GOLD, 4)
        poly(c, [(-9, -28), (9, -28), (9, 0), (-9, 0)], (0.3, 0.2, 0.12), 3); ellipse(c, 0, 4, 14, 14, GOLD, 3)
        c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(2); c.new_path(); c.move_to(-1, -50); c.line_to(-1, -280); c.stroke()
    elif kind == "tricorne":         # black three-cornered hat
        c.new_path(); c.move_to(-120, -20); c.curve_to(-60, -10, 60, -10, 120, -20); c.curve_to(100, -90, 60, -120, 0, -125); c.curve_to(-60, -120, -100, -90, -120, -20); c.close_path()
        fill_stroke(c, (0.12, 0.11, 0.13), lw)
        c.set_source_rgb(*GOLD); c.set_line_width(6); c.new_path(); c.move_to(-112, -28); c.curve_to(-60, -18, 60, -18, 112, -28); c.stroke()
        ellipse(c, -70, -40, 14, 14, (0.95, 0.95, 0.95), 3)
    elif kind == "shirt":            # white linen shirt with lace ruffles
        poly(c, [(-80, 0), (-90, -170), (-150, -150), (-170, -210), (-80, -260), (80, -260), (170, -210), (150, -150), (90, -170), (80, 0)], (0.99, 0.99, 0.97), lw)
        for k in range(5): ellipse(c, 0, -240 + k * 22, 26, 10, (0.95, 0.94, 0.9), 2)
        for sx in (-160, 160): ellipse(c, sx, -180, 18, 26, (0.95, 0.94, 0.9), 2)
    elif kind == "perfume":
        blob(c, [(-50, 0), (-62, -60), (-30, -110), (-16, -130), (16, -130), (30, -110), (62, -60), (50, 0)], col(colr, (0.95, 0.6, 0.75)), lw, 0.45)
        ellipse(c, 0, -150, 22, 24, GOLD, 4)
        c.set_source_rgba(1, 1, 1, 0.45); c.set_line_width(8); c.new_path(); c.arc(-15, -55, 30, math.pi * 0.9, math.pi * 1.35); c.stroke()
        c.set_source_rgba(1, 0.75, 0.85, 0.5); c.set_line_width(4)
        for k in range(3):
            c.new_path(); c.move_to(30 + k * 18, -165)
            c.curve_to(55 + k * 18, -185 - math.sin(t * 3 + k) * 8, 30 + k * 18, -210, 60 + k * 18, -235); c.stroke()
    elif kind == "pheasant":         # whole roast bird on a silver platter
        ellipse(c, 0, -14, 150, 32, (0.85, 0.86, 0.88), lw)
        blob(c, [(-100, -30), (-110, -80), (-60, -130), (30, -135), (100, -100), (110, -40)], (0.78, 0.45, 0.2), lw)
        for sx in (-70, 85): c.set_source_rgb(0.95, 0.92, 0.85); c.set_line_width(10); c.new_path(); c.move_to(sx, -60); c.line_to(sx + (-30 if sx < 0 else 30), -120); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.3); c.set_line_width(10); c.new_path(); c.arc(-20, -85, 45, math.pi * 1.1, math.pi * 1.5); c.stroke()
        for k in range(4): ellipse(c, -110 + k * 70, -25, 14, 9, (0.3, 0.55, 0.25), 2)
    elif kind == "soup":             # bowl of soup with steam
        c.new_path(); c.move_to(-90, -50); c.curve_to(-85, 20, 85, 20, 90, -50); c.close_path(); fill_stroke(c, (0.96, 0.95, 0.92), lw)
        c.set_source_rgb(0.25, 0.4, 0.75); c.set_line_width(6); c.new_path(); c.move_to(-80, -30); c.curve_to(-30, -18, 30, -18, 80, -30); c.stroke()
        ellipse(c, 0, -50, 90, 18, (0.96, 0.95, 0.92), lw); ellipse(c, 0, -50, 76, 12, col(colr, (0.75, 0.55, 0.25)), 0, stroke=False)
        for k in range(3):
            ph = (t * 0.6 + k * 0.33) % 1
            c.set_source_rgba(1, 1, 1, 0.55 * (1 - ph)); c.set_line_width(7); c.new_path(); c.move_to(-30 + k * 30, -60 - ph * 30)
            c.curve_to(-45 + k * 30, -90 - ph * 40, -15 + k * 30, -110 - ph * 40, -30 + k * 30, -140 - ph * 40); c.stroke()
    elif kind == "pliers":           # old tooth-pulling pliers
        c.set_source_rgb(0.55, 0.57, 0.6); c.set_line_width(18)
        c.new_path(); c.move_to(-20, 0); c.curve_to(-25, -80, -10, -150, 15, -230); c.stroke()
        c.new_path(); c.move_to(20, 0); c.curve_to(25, -80, 10, -150, -15, -230); c.stroke()
        c.set_source_rgb(*INK); c.set_line_width(3)
        c.new_path(); c.move_to(-20, 0); c.curve_to(-25, -80, -10, -150, 15, -230); c.stroke()
        c.new_path(); c.move_to(20, 0); c.curve_to(25, -80, 10, -150, -15, -230); c.stroke()
        ellipse(c, 0, -130, 14, 14, (0.4, 0.42, 0.45), 3)
        ellipse(c, 0, -250, 26, 30, (0.98, 0.97, 0.9), 4)
    elif kind == "tooth":            # big cartoon molar
        c.new_path(); c.move_to(-80, -200); c.curve_to(-110, -120, -70, -60, -60, 0); c.curve_to(-40, 10, -20, -60, 0, -70)
        c.curve_to(20, -60, 40, 10, 60, 0); c.curve_to(70, -60, 110, -120, 80, -200); c.curve_to(40, -235, 20, -200, 0, -215); c.curve_to(-20, -200, -40, -235, -80, -200); c.close_path()
        fill_stroke(c, col(colr, (0.98, 0.96, 0.88)), lw)
        c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(10); c.new_path(); c.arc(-30, -150, 30, math.pi * 1.0, math.pi * 1.5); c.stroke()
    elif kind == "scalpel":          # Félix's curved royal blade
        poly(c, [(-8, 0), (8, 0), (8, -110), (-8, -110)], (0.45, 0.3, 0.18), 4)
        c.new_path(); c.move_to(-8, -110); c.curve_to(-30, -170, -10, -230, 40, -260); c.curve_to(10, -210, 5, -160, 8, -110); c.close_path(); fill_stroke(c, (0.85, 0.87, 0.9), 4)
        poly(c, [(-16, -104), (16, -104), (16, -116), (-16, -116)], GOLD, 3)
    elif kind == "staff":            # tall conductor's cane
        c.set_source_rgb(0.42, 0.26, 0.14); c.set_line_width(16); c.new_path(); c.move_to(0, 0); c.line_to(0, -420); c.stroke()
        c.set_source_rgb(*INK); c.set_line_width(3); c.new_path(); c.move_to(-8, 0); c.line_to(-8, -420); c.stroke(); c.new_path(); c.move_to(8, 0); c.line_to(8, -420); c.stroke()
        ellipse(c, 0, -430, 26, 26, GOLD, 4); poly(c, [(-10, -6), (10, -6), (6, 0), (-6, 0)], GOLD, 2)
        for k in range(3): ellipse(c, 0, -440 + k * 3, 12, 4, (1, 0.9, 0.5), 0, stroke=False) if k == 0 else None
    elif kind == "razor":            # big old straight razor, blade open
        poly(c, [(-14, 0), (14, 0), (18, -170), (-18, -170)], (0.32, 0.2, 0.12), lw)
        for k in range(3): ellipse(c, 0, -40 - k * 50, 6, 6, GOLD, 2)
        ellipse(c, 0, -172, 14, 14, (0.6, 0.62, 0.66), 3)
        c.new_path(); c.move_to(-10, -175); c.line_to(-30, -330); c.curve_to(10, -360, 70, -340, 80, -300); c.line_to(14, -170); c.close_path(); fill_stroke(c, (0.86, 0.88, 0.92), lw)
        c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(8); c.new_path(); c.move_to(-14, -200); c.line_to(-26, -310); c.stroke()
    elif kind == "beard_token":      # Russian beard-tax token: coin with a beard + moustache, "PAID"
        ellipse(c, 0, -110, 110, 110, col(colr, (0.72, 0.45, 0.25)), 6); ellipse(c, 0, -110, 92, 92, (0.82, 0.55, 0.3), 4)
        c.new_path(); c.move_to(-50, -120); c.curve_to(-55, -60, -25, -40, 0, -35); c.curve_to(25, -40, 55, -60, 50, -120)
        c.curve_to(30, -100, -30, -100, -50, -120); c.close_path(); fill_stroke(c, (0.6, 0.36, 0.18), 4)
        blob(c, [(-45, -130), (-20, -140), (0, -128), (20, -140), (45, -130), (20, -118), (0, -122), (-20, -118)], (0.55, 0.32, 0.16), 3)
        ellipse(c, -22, -165, 7, 7, INK, 0); ellipse(c, 22, -165, 7, 7, INK, 0)
        c.select_font_face("Bebas Neue"); c.set_font_size(44); te = c.text_extents("PAID")
        c.move_to(-te.x_advance / 2, -52); c.set_source_rgb(1, 0.92, 0.6); c.show_text("PAID")
    elif kind == "comb":             # antler comb with teeth, in Viking style
        poly(c, [(-130, -60), (130, -60), (130, -110), (-130, -110)], col(colr, (0.92, 0.86, 0.7)), lw)
        for k in range(14):
            xk = -122 + k * 18.5; poly(c, [(xk, -60), (xk + 10, -60), (xk + 8, 0), (xk + 2, 0)], col(colr, (0.92, 0.86, 0.7)), 2.5)
        poly(c, [(-140, -105), (140, -105), (140, -125), (-140, -125)], (0.6, 0.42, 0.24), 4)
        for k in range(5): ellipse(c, -100 + k * 50, -85, 9, 9, (0.6, 0.42, 0.24), 2)
    elif kind == "coffin":           # simple wooden coffin standing upright
        poly(c, [(-60, 0), (60, 0), (85, -260), (55, -360), (-55, -360), (-85, -260)], (0.5, 0.32, 0.18), lw)
        poly(c, [(-10, -300), (10, -300), (10, -150), (-10, -150)], (0.85, 0.7, 0.4), 3)
        poly(c, [(-45, -240), (45, -240), (45, -220), (-45, -220)], (0.85, 0.7, 0.4), 3)
    elif kind == "cut_beard":        # a loose cut-off beard tied with a ribbon
        blob(c, [(-60, -200), (60, -200), (70, -120), (30, -20), (0, 0), (-30, -20), (-70, -120)], col(colr, (0.5, 0.3, 0.15)), lw)
        for k in range(5): c.set_source_rgba(*INK, 0.4); c.set_line_width(3); c.new_path(); c.move_to(-40 + k * 20, -170); c.curve_to(-40 + k * 20, -110, -30 + k * 15, -60, -10 + k * 5, -25); c.stroke()
        poly(c, [(-62, -205), (62, -205), (62, -180), (-62, -180)], (0.8, 0.15, 0.2), 4)
    elif kind == "tweezers":         # bronze Viking tweezers
        c.set_source_rgb(0.78, 0.55, 0.25); c.set_line_width(16)
        c.new_path(); c.move_to(0, -260); c.curve_to(-30, -200, -40, -80, -22, 0); c.stroke()
        c.new_path(); c.move_to(0, -260); c.curve_to(30, -200, 40, -80, 22, 0); c.stroke()
        c.set_source_rgb(*INK); c.set_line_width(3)
        for sx in (-1, 1):
            c.new_path(); c.move_to(0, -268); c.curve_to(sx * -38, -200, sx * -48, -80, sx * -30, 0); c.stroke()
        ellipse(c, 0, -262, 18, 12, (0.78, 0.55, 0.25), 3)
        poly(c, [(-28, -150), (28, -150), (24, -138), (-24, -138)], GOLD, 2)
    elif kind == "ear_pick":         # tiny bone ear pick on a ring
        ellipse(c, 0, -250, 26, 26, None, 6)
        poly(c, [(-7, -224), (7, -224), (5, -30), (-5, -30)], (0.95, 0.9, 0.78), 4)
        ellipse(c, 0, -20, 14, 20, (0.95, 0.9, 0.78), 4)
        for k in range(3): c.set_source_rgba(*INK, 0.5); c.set_line_width(2); c.new_path(); c.move_to(-6, -180 + k * 40); c.line_to(6, -172 + k * 40); c.stroke()
    elif kind == "soap":             # chunky bar of grey-yellow lye soap with bubbles
        poly(c, [(-110, 0), (110, 0), (120, -90), (-100, -90)], col(colr, (0.92, 0.86, 0.6)), lw)
        poly(c, [(-100, -90), (120, -90), (95, -125), (-120, -125)], (0.97, 0.93, 0.72), lw)
        c.select_font_face("Bebas Neue"); c.set_font_size(54); te = c.text_extents("LYE")
        c.move_to(-te.x_advance / 2 + 5, -25); c.set_source_rgb(*INK); c.show_text("LYE")
        for (bx, by, br) in [(-80, -160, 22), (-30, -190, 15), (40, -170, 26), (90, -210, 14), (0, -240, 18)]:
            ellipse(c, bx, by, br, br, (0.85, 0.93, 1.0), 3)
    elif kind == "bandage":          # roll of linen bandage, unrolling
        ellipse(c, -40, -60, 60, 60, (0.98, 0.97, 0.94), lw); ellipse(c, -40, -60, 20, 20, (0.85, 0.83, 0.78), 3)
        poly(c, [(-40, 0), (140, 0), (150, -30), (-40, -30)], (0.98, 0.97, 0.94), 4)
        for k in range(4): c.set_source_rgba(*INK, 0.25); c.set_line_width(2); c.new_path(); c.move_to(k * 35, -2); c.line_to(k * 35, -28); c.stroke()
    elif kind == "wig":              # huge curly periwig on a stand
        c.set_source_rgb(0.4, 0.26, 0.14); c.set_line_width(12); c.new_path(); c.move_to(0, 0); c.line_to(0, -150); c.stroke()
        ellipse(c, 0, -4, 60, 12, (0.4, 0.26, 0.14), 4)
        hc = col(colr, HAIRS["black"])
        for k in range(14):
            a = math.pi * (0.95 + k * 0.08)
            ellipse(c, math.cos(a) * 90, -200 + math.sin(a) * 90 + (60 if k in (0, 13) else 0), 36, 36, hc, 4)
        for k in range(5): ellipse(c, -100 + k * 50, -150 + (k % 2) * 10, 34, 40, hc, 4)
        for side in (-1, 1):
            for j in range(3): ellipse(c, side * 95, -110 + j * 40, 30, 28, hc, 4)
    elif kind == "palace_gate":      # gilded iron gate section
        for k in range(9):
            xx = -260 + k * 65; c.set_source_rgb(*INK); c.set_line_width(10); c.new_path(); c.move_to(xx, 0); c.line_to(xx, -380); c.stroke()
            poly(c, [(xx - 12, -380), (xx + 12, -380), (xx, -420)], GOLD, 3)
        for yy in (-60, -300): poly(c, [(-280, yy), (280, yy), (280, yy - 18), (-280, yy - 18)], GOLD, 4)
        ellipse(c, 0, -210, 60, 60, GOLD, 5); ellipse(c, 0, -210, 38, 38, (0.95, 0.85, 0.4), 3)
        for k in range(12):
            a = k * math.pi / 6; c.set_source_rgb(*GOLD); c.set_line_width(6); c.new_path(); c.move_to(math.cos(a) * 62, -210 + math.sin(a) * 62); c.line_to(math.cos(a) * 95, -210 + math.sin(a) * 95); c.stroke()
    elif kind == "sponge_stick":     # Roman tersorium: sea sponge on a wooden stick
        c.set_source_rgb(*INK); c.set_line_width(16); c.new_path(); c.move_to(0, 0); c.line_to(0, -260); c.stroke()
        c.set_source_rgb(0.62, 0.42, 0.22); c.set_line_width(10); c.new_path(); c.move_to(0, -2); c.line_to(0, -258); c.stroke()
        blob(c, [(-55, -250), (-70, -300), (-45, -345), (0, -360), (45, -345), (70, -300), (55, -250), (0, -235)], col(colr if not isinstance(colr, str) else None, (0.93, 0.78, 0.38)), lw, 0.5)
        for (dx, dy) in ((-25, -300), (10, -320), (30, -285), (-5, -270), (-35, -330), (25, -340)): ellipse(c, dx, dy, 7, 6, (0.7, 0.55, 0.22), 0, stroke=False)
    elif kind == "latrine_bench":    # long marble bench with keyhole seat holes (draw in front of people so they look seated)
        poly(c, [(-480, 0), (-480, -170), (480, -170), (480, 0)], (0.93, 0.91, 0.87), 6)
        poly(c, [(-500, -170), (500, -170), (490, -205), (-490, -205)], (0.97, 0.96, 0.93), 6)
        for k in range(5):
            xx = -380 + k * 190
            c.set_source_rgb(0.15, 0.12, 0.1); c.new_path(); c.arc(xx, -188, 22, 0, 7); c.fill()
            poly(c, [(xx - 12, -186), (xx + 12, -186), (xx + 10, -170), (xx - 10, -170)], (0.15, 0.12, 0.1), 0)
            poly(c, [(xx - 20, -170), (xx + 20, -170), (xx + 20, -20), (xx - 20, -20)], (0.2, 0.17, 0.14), 3)
        c.set_source_rgb(0.35, 0.6, 0.8); c.new_path(); c.rectangle(-480, -14, 960, 14); c.fill()
    elif kind == "octopus":
        for k in range(8):
            a0 = -60 + k * 17; c.set_source_rgb(*INK); c.set_line_width(30); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.new_path(); c.move_to(a0 * 0.6, -60); c.curve_to(a0 * 1.2, -10 + math.sin(t * 3 + k) * 10, a0 * 2.2, -40, a0 * 2.6 + math.sin(t * 2 + k) * 12, 0); c.stroke()
            c.set_source_rgb(0.72, 0.3, 0.55); c.set_line_width(20)
            c.new_path(); c.move_to(a0 * 0.6, -60); c.curve_to(a0 * 1.2, -10 + math.sin(t * 3 + k) * 10, a0 * 2.2, -40, a0 * 2.6 + math.sin(t * 2 + k) * 12, 0); c.stroke()
        blob(c, [(-80, -50), (-95, -150), (-60, -230), (0, -250), (60, -230), (95, -150), (80, -50), (0, -35)], (0.78, 0.34, 0.6), lw, 0.5)
        for sx in (-32, 32): ellipse(c, sx, -130, 22, 26, (1, 1, 1), 4); ellipse(c, sx + 5, -126, 10, 12, INK, 0, stroke=False)
        c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.arc(0, -95, 18, 0.2, math.pi - 0.2); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT)
    elif kind == "rat":
        c.set_source_rgb(*INK); c.set_line_width(8); c.new_path(); c.move_to(-80, -25); c.curve_to(-150, -10, -170, -70, -210, -40 + math.sin(t * 4) * 8); c.stroke()
        c.set_source_rgb(0.85, 0.6, 0.6); c.set_line_width(4); c.new_path(); c.move_to(-80, -25); c.curve_to(-150, -10, -170, -70, -210, -40 + math.sin(t * 4) * 8); c.stroke()
        blob(c, [(-90, 0), (-100, -50), (-40, -85), (40, -80), (100, -40), (120, -20), (90, 0)], (0.55, 0.55, 0.58), lw, 0.5)
        ellipse(c, 40, -88, 22, 24, (0.85, 0.6, 0.62), 4)
        ellipse(c, 75, -50, 8, 9, INK, 0, stroke=False); ellipse(c, 122, -22, 9, 8, (0.85, 0.5, 0.55), 3)
        c.set_source_rgb(*INK); c.set_line_width(2)
        for dy in (-8, 0, 8): c.new_path(); c.move_to(118, -22 + dy * 0.5); c.line_to(160, -30 + dy * 2); c.stroke()
    elif kind == "strigil":          # curved bronze body scraper
        c.set_source_rgb(*INK); c.set_line_width(30); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.new_path(); c.move_to(0, 0); c.line_to(0, -150); c.curve_to(0, -250, 60, -300, 130, -270); c.stroke()
        c.set_source_rgb(0.8, 0.6, 0.25); c.set_line_width(20)
        c.new_path(); c.move_to(0, 0); c.line_to(0, -150); c.curve_to(0, -250, 60, -300, 130, -270); c.stroke()
        c.set_source_rgba(1, 1, 0.8, 0.6); c.set_line_width(5); c.new_path(); c.move_to(-4, -40); c.line_to(-4, -140); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT)
        poly(c, [(-22, 0), (22, 0), (22, -60), (-22, -60)], (0.45, 0.28, 0.14), 4)
    elif kind == "grime_jar":        # little flask of scraped oil-sweat-dirt ("gloios")
        blob(c, [(-50, 0), (-65, -70), (-40, -130), (-22, -150), (22, -150), (40, -130), (65, -70), (50, 0)], (0.85, 0.9, 0.9), lw, 0.45)
        blob(c, [(-58, -10), (-62, -70), (-40, -95), (40, -95), (62, -70), (58, -10)], (0.5, 0.42, 0.22), 3, 0.45)
        poly(c, [(-18, -150), (18, -150), (16, -185), (-16, -185)], (0.6, 0.4, 0.22), 4)
        if isinstance(colr, str):
            c.select_font_face("Bebas Neue"); c.set_font_size(34); tw = c.text_extents(colr).x_advance
            poly(c, [(-tw / 2 - 10, -55), (tw / 2 + 10, -55), (tw / 2 + 10, -95), (-tw / 2 - 10, -95)], (0.96, 0.9, 0.72), 3)
            c.set_source_rgb(*INK); c.move_to(-tw / 2, -62); c.show_text(colr)
    elif kind == "fish":
        blob(c, [(-120, -60), (-60, -110), (40, -110), (110, -70), (40, -20), (-60, -15)], col(colr if not isinstance(colr, str) else None, (0.55, 0.7, 0.8)), lw, 0.5)
        poly(c, [(-115, -62), (-190, -110), (-175, -60), (-190, -10)], (0.45, 0.6, 0.72), lw)
        ellipse(c, 65, -75, 13, 13, (1, 1, 1), 3); ellipse(c, 68, -75, 6, 6, INK, 0, stroke=False)
        for k in range(3): c.set_source_rgba(*INK, 0.5); c.set_line_width(3); c.new_path(); c.arc(-20 + k * 30, -62, 22, -0.9, 0.9); c.stroke()
    elif kind == "dormouse":         # chubby grey dormouse with a bushy tail
        blob(c, [(-150, -40), (-200, -110), (-180, -190), (-130, -170), (-110, -90)], (0.55, 0.52, 0.5), lw, 0.5)
        blob(c, [(-110, 0), (-125, -70), (-70, -130), (40, -130), (100, -80), (110, -20), (80, 0)], (0.62, 0.6, 0.58), lw, 0.5)
        ellipse(c, 0, -30, 60, 28, (0.92, 0.88, 0.82), 0, stroke=False)
        for sx in (20, 75): ellipse(c, sx, -140, 22, 26, (0.75, 0.68, 0.66), 4)
        ellipse(c, 70, -82, 13, 15, INK, 0, stroke=False); ellipse(c, 74, -86, 4, 4, (1, 1, 1), 0, stroke=False)
        ellipse(c, 112, -48, 9, 7, (0.85, 0.5, 0.55), 3)
    elif kind == "glirarium":        # terracotta dormouse-fattening jar with air holes and a spiral ledge
        blob(c, [(-110, 0), (-150, -110), (-140, -240), (-90, -300), (90, -300), (140, -240), (150, -110), (110, 0)], (0.78, 0.45, 0.28), lw, 0.4)
        ellipse(c, 0, -300, 95, 20, (0.6, 0.32, 0.18), 5)
        for (dx, dy) in ((-80, -90), (-30, -150), (30, -100), (80, -170), (-60, -220), (50, -240), (0, -60)):
            ellipse(c, dx, dy, 11, 11, (0.25, 0.14, 0.08), 3)
        c.set_source_rgba(*INK, 0.6); c.set_line_width(6)
        for k in range(3): c.new_path(); c.move_to(-130 + k * 10, -60 - k * 80); c.curve_to(-40, -40 - k * 80, 40, -80 - k * 80, 130 - k * 10, -100 - k * 80); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.2); c.set_line_width(12); c.new_path(); c.arc(-50, -160, 80, math.pi * 0.8, math.pi * 1.2); c.stroke()
    elif kind == "flame":            # flickering fire burst
        for k, (cc, sc) in enumerate((((0.92, 0.25, 0.1), 1.0), ((0.98, 0.6, 0.12), 0.72), ((1, 0.92, 0.4), 0.42))):
            c.save(); c.scale(sc, sc)
            pts = []
            for j in range(9):
                a = math.pi * (j / 8.0); r = 140 + (60 if j % 2 else 0) + math.sin(t * 9 + j * 1.7) * 18
                pts.append((-math.cos(a) * 110, -math.sin(a) * r - 20))
            blob(c, [(-110, 0)] + pts + [(110, 0)], cc, 4 if k == 0 else 0, 0.5)
            c.restore()
    elif kind == "scales":           # balance scale
        poly(c, [(-80, 0), (80, 0), (60, -30), (-60, -30)], (0.5, 0.32, 0.16), lw)
        poly(c, [(-8, -30), (8, -30), (8, -300), (-8, -300)], GOLD, 4)
        tilt = math.sin(t * 2) * 10
        c.set_source_rgb(*INK); c.set_line_width(8); c.new_path(); c.move_to(-170, -290 + tilt); c.line_to(170, -290 - tilt); c.stroke()
        for sx, dy in ((-170, tilt), (170, -tilt)):
            c.set_line_width(3); c.new_path(); c.move_to(sx, -290 + dy); c.line_to(sx - 50, -190 + dy); c.move_to(sx, -290 + dy); c.line_to(sx + 50, -190 + dy); c.stroke()
            c.new_path(); c.move_to(sx - 65, -190 + dy); c.curve_to(sx - 50, -150 + dy, sx + 50, -150 + dy, sx + 65, -190 + dy); c.close_path(); fill_stroke(c, GOLD, 4)
        ellipse(c, 0, -305, 16, 16, GOLD, 4)
    elif kind == "fortuna":          # small framed fresco of the goddess Fortuna with her wheel
        poly(c, [(-110, 0), (-110, -260), (110, -260), (110, 0)], (0.55, 0.15, 0.12), lw)
        poly(c, [(-90, -20), (-90, -240), (90, -240), (90, -20)], (0.95, 0.85, 0.65), 4)
        ellipse(c, -20, -170, 26, 28, SKINS["fair"], 4)
        blob(c, [(-55, -30), (-50, -120), (-20, -145), (10, -120), (15, -30)], (0.3, 0.55, 0.5), 4)
        ellipse(c, 45, -80, 36, 36, None, 5)
        for k in range(4): a = k * math.pi / 4; c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(45 + math.cos(a) * 36, -80 + math.sin(a) * 36); c.line_to(45 - math.cos(a) * 36, -80 - math.sin(a) * 36); c.stroke()
    elif kind == "coffee_pot":       # tall copper coffee pot with spout and black coffee steam
        poly(c, [(-60, 0), (-48, -200), (48, -200), (60, 0)], col(colr, (0.78, 0.45, 0.22)), lw)
        ellipse(c, 0, -205, 52, 14, shade(col(colr, (0.78, 0.45, 0.22)), 0.8), lw)
        poly(c, [(-20, -205), (20, -205), (12, -240), (-12, -240)], shade(col(colr, (0.78, 0.45, 0.22)), 0.8), lw)
        ellipse(c, 0, -246, 12, 10, GOLD, 4)
        c.new_path(); c.move_to(50, -60); c.curve_to(110, -80, 110, -170, 140, -200); c.line_to(150, -190); c.curve_to(125, -150, 125, -60, 56, -30); c.close_path(); fill_stroke(c, shade(col(colr, (0.78, 0.45, 0.22)), 0.9), lw)
        c.set_source_rgb(*INK); c.set_line_width(14); c.new_path(); c.move_to(-50, -170); c.curve_to(-130, -160, -130, -40, -55, -40); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.3); c.set_line_width(10); c.new_path(); c.move_to(-25, -180); c.line_to(-32, -30); c.stroke()
        c.set_source_rgba(0.95, 0.95, 0.95, 0.6); c.set_line_width(7)
        for k in range(2):
            c.new_path(); x0 = 145 + k * 20; c.move_to(x0, -210)
            for j in range(4): c.curve_to(x0 - 15, -225 - j * 30 - 10 * math.sin(t * 3 + k), x0 + 15, -240 - j * 30, x0, -255 - j * 30)
            c.stroke()
    elif kind == "teapot":           # round blue-and-white china teapot
        ellipse(c, 0, -90, 110, 90, col(colr, (0.95, 0.95, 0.98)), lw)
        for k in range(3): ellipse(c, -50 + k * 50, -95, 18, 18, (0.2, 0.35, 0.75), 3)
        c.set_source_rgb(0.2, 0.35, 0.75); c.set_line_width(8); c.new_path(); c.move_to(-100, -60); c.curve_to(-30, -45, 30, -45, 100, -60); c.stroke()
        ellipse(c, 0, -178, 50, 14, col(colr, (0.95, 0.95, 0.98)), lw); ellipse(c, 0, -198, 14, 12, (0.2, 0.35, 0.75), 4)
        c.new_path(); c.move_to(100, -110); c.curve_to(150, -120, 160, -160, 185, -175); c.line_to(192, -162); c.curve_to(170, -140, 160, -90, 104, -70); c.close_path(); fill_stroke(c, col(colr, (0.95, 0.95, 0.98)), lw)
        c.set_source_rgb(*INK); c.set_line_width(14); c.new_path(); c.move_to(-105, -140); c.curve_to(-180, -130, -180, -50, -100, -55); c.stroke()
        c.set_source_rgba(0.95, 0.95, 0.95, 0.6); c.set_line_width(7); c.new_path(); c.move_to(190, -180)
        for j in range(3): c.curve_to(175, -195 - j * 30 - 8 * math.sin(t * 3), 205, -210 - j * 30, 190, -225 - j * 30)
        c.stroke()
    elif kind == "cup":              # china cup on a saucer, filled with coffee (default) or tea (colr)
        ellipse(c, 0, -8, 90, 16, (0.97, 0.97, 0.99), lw)
        c.new_path(); c.move_to(-60, -100); c.curve_to(-58, -20, 58, -20, 60, -100); c.close_path(); fill_stroke(c, (0.97, 0.97, 0.99), lw)
        ellipse(c, 0, -100, 60, 14, (0.97, 0.97, 0.99), lw); ellipse(c, 0, -100, 50, 9, col(colr, (0.28, 0.16, 0.08)), 0, stroke=False)
        c.set_source_rgb(0.2, 0.35, 0.75); c.set_line_width(6); c.new_path(); c.move_to(-57, -75); c.curve_to(-20, -66, 20, -66, 57, -75); c.stroke()
        c.set_source_rgb(*INK); c.set_line_width(10); c.new_path(); c.arc(70, -68, 22, -math.pi / 2, math.pi / 2); c.stroke()
    elif kind == "toilet_paper":     # big sheet of old paper, curling at the corner (colr for tint)
        cc = col(colr, (0.96, 0.9, 0.72))
        poly(c, [(-130, 0), (-120, -260), (130, -250), (120, -10)], cc, lw)
        c.new_path(); c.move_to(130, -250); c.curve_to(90, -230, 100, -200, 80, -190); c.line_to(130, -200); c.close_path(); fill_stroke(c, shade(cc, 0.85), 4)
        c.set_source_rgba(0.55, 0.45, 0.25, 0.35); c.set_line_width(3)
        for k in range(7): c.new_path(); c.move_to(-110, -230 + k * 32); c.curve_to(-40, -226 + k * 32, 40, -236 + k * 32, 110, -230 + k * 32); c.stroke()
    elif kind == "hand_mirror":      # gilded hand mirror
        c.set_source_rgb(*GOLD); poly(c, [(-14, 0), (14, 0), (12, -110), (-12, -110)], GOLD, 4)
        ellipse(c, 0, -200, 85, 100, GOLD, lw); ellipse(c, 0, -200, 68, 82, (0.75, 0.85, 0.92), 4)
        c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(10); c.new_path(); c.move_to(-35, -240); c.line_to(10, -270); c.stroke()
    elif kind == "lead_pot":         # little pot of white lead paste (ceruse) with a brush
        c.new_path(); c.move_to(-80, -110); c.line_to(-70, 0); c.line_to(70, 0); c.line_to(80, -110); c.close_path(); fill_stroke(c, (0.55, 0.7, 0.85), lw)
        ellipse(c, 0, -110, 82, 18, (0.55, 0.7, 0.85), lw); ellipse(c, 0, -112, 70, 12, (0.98, 0.98, 0.98), 3)
        poly(c, [(20, -118), (34, -122), (110, -260), (96, -262)], (0.55, 0.35, 0.18), 4)
        ellipse(c, 24, -120, 16, 12, (0.99, 0.99, 0.99), 3)
        c.set_source_rgb(*INK); c.set_line_width(3); c.select_font_face("Sans", 0, 1); c.set_font_size(30)
        e = c.text_extents("LEAD"); c.move_to(-e.width / 2, -50); c.show_text("LEAD")
    elif kind == "prison_bars":      # iron bar window/door section
        poly(c, [(-150, 0), (-150, -360), (150, -360), (150, 0)], (0.25, 0.25, 0.28), 6)
        for k in range(6): poly(c, [(-130 + k * 52, -350), (-118 + k * 52, -350), (-118 + k * 52, -10), (-130 + k * 52, -10)], (0.55, 0.56, 0.6), 3)
        poly(c, [(-150, -200), (150, -200), (150, -184), (-150, -184)], (0.55, 0.56, 0.6), 3)
    elif kind == "egg":              # cracked raw egg spilling its white into a dish
        ellipse(c, 0, -14, 110, 22, (0.85, 0.88, 0.92), lw)
        blob(c, [(-80, -20), (-60, -40), (0, -46), (60, -38), (85, -20), (0, -10)], (0.97, 0.97, 0.94), 3, 0.5)
        ellipse(c, 10, -34, 26, 16, (0.98, 0.72, 0.15), 3)
        for side in (-1, 1):
            c.save(); c.translate(side * 55, -120); c.rotate(side * 0.35)
            c.new_path(); c.arc(0, 0, 48, 0, math.pi); c.line_to(-48, 0); [c.line_to(-48 + k * 16, -14 if k % 2 else 0) for k in range(1, 7)]; c.close_path()
            fill_stroke(c, (0.98, 0.95, 0.88), lw); c.restore()
    elif kind == "head_cone":        # Egyptian wax head cone (beeswax, cream with honey streaks)
        c.new_path(); c.move_to(-95, 0); c.curve_to(-80, -120, -30, -210, 0, -230); c.curve_to(30, -210, 80, -120, 95, 0); c.curve_to(40, 14, -40, 14, -95, 0); c.close_path()
        fill_stroke(c, (0.96, 0.88, 0.62), lw)
        c.set_source_rgba(0.85, 0.62, 0.2, 0.55); c.set_line_width(7)
        for k in (-45, 0, 40): c.new_path(); c.move_to(k * 0.4, -200 + abs(k)); c.curve_to(k * 0.8, -140, k * 1.1, -70, k * 1.2 + 5, -6 - 8 * math.sin(t * 2 + k)); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.45); c.set_line_width(10); c.new_path(); c.move_to(-25, -190); c.curve_to(-50, -130, -60, -70, -65, -20); c.stroke()
    elif kind == "grain_bag":        # cloth sack of grain, label text on it (colr = "BARLEY"/"WHEAT")
        cc = (0.86, 0.76, 0.55)
        blob(c, [(-110, 0), (-125, -110), (-95, -220), (-40, -245), (40, -245), (95, -220), (125, -110), (110, 0)], cc, lw, 0.4)
        c.set_source_rgb(*INK); c.set_line_width(7); c.new_path(); c.move_to(-50, -230); c.curve_to(-20, -215, 20, -215, 50, -230); c.stroke()
        for k in range(9):
            ellipse(c, -70 + k * 18, -258 - (k % 3) * 6, 9, 14, (0.9, 0.72, 0.3) if colr != "WHEAT" else (0.85, 0.6, 0.25), 2)
        if isinstance(colr, str):
            c.set_source_rgb(*INK); c.select_font_face("Sans", 0, 1); c.set_font_size(38)
            e = c.text_extents(colr); c.move_to(-e.width / 2, -150); c.show_text(colr)
    elif kind == "sprout":           # little green sprouts growing (wiggling)
        for k in range(5):
            xx = -80 + k * 40; hh = 90 + (k % 2) * 50; sw = math.sin(t * 2 + k) * 8
            c.set_source_rgb(0.25, 0.6, 0.2); c.set_line_width(9); c.new_path(); c.move_to(xx, 0); c.curve_to(xx + sw, -hh * 0.4, xx - sw, -hh * 0.7, xx + sw, -hh); c.stroke()
            for side in (-1, 1):
                c.save(); c.translate(xx + sw, -hh * (0.55 + 0.2 * (side > 0))); c.rotate(side * 0.7)
                ellipse(c, side * 22, 0, 24, 10, (0.4, 0.78, 0.3), 3); c.restore()
    elif kind == "beer_jug":         # tall clay beer jar with a mud stopper and foam
        cc = col(colr if not isinstance(colr, str) else None, (0.72, 0.42, 0.25))
        blob(c, [(-40, 0), (-75, -80), (-85, -190), (-50, -280), (50, -280), (85, -190), (75, -80), (40, 0)], cc, lw, 0.4)
        ellipse(c, 0, -285, 52, 16, (0.98, 0.95, 0.85), lw)
        for k in range(5): ellipse(c, -40 + k * 20, -298 - (k % 2) * 10, 18, 14, (1, 0.98, 0.9), 3)
        c.set_source_rgba(*INK, 0.5); c.set_line_width(5); c.new_path(); c.move_to(-75, -150); c.curve_to(-20, -135, 20, -135, 75, -150); c.stroke()
        if isinstance(colr, str):
            c.set_source_rgb(1, 0.95, 0.8); c.select_font_face("Sans", 0, 1); c.set_font_size(32)
            e = c.text_extents(colr); c.move_to(-e.width / 2, -90); c.show_text(colr)
    elif kind == "fly":              # cartoon fly buzzing in a little loop
        fx_ = math.sin(t * 6) * 40; fy_ = math.cos(t * 5) * 25 - 60
        c.save(); c.translate(fx_, fy_)
        for side in (-1, 1): ellipse(c, side * 22, -26, 24, 14, (0.85, 0.92, 1.0), 3)
        ellipse(c, 0, 0, 30, 22, (0.15, 0.15, 0.18), 4); ellipse(c, 26, -4, 14, 14, (0.15, 0.15, 0.18), 3)
        ellipse(c, 30, -8, 6, 6, (0.85, 0.15, 0.1), 0, stroke=False)
        c.restore()
        c.set_source_rgba(*INK, 0.5); c.set_line_width(3)
        for k in range(3): c.new_path(); c.arc(fx_ - 50 - k * 12, fy_, 10 + k * 6, 2.2, 4.1); c.stroke()
    elif kind == "honey_pot":        # clay pot overflowing with golden honey
        c.new_path(); c.move_to(-95, -150); c.curve_to(-130, -60, -90, 0, 0, 0); c.curve_to(90, 0, 130, -60, 95, -150); c.close_path(); fill_stroke(c, (0.7, 0.4, 0.22), lw)
        ellipse(c, 0, -152, 100, 24, (0.98, 0.72, 0.12), lw)
        for k, xx in enumerate((-60, 10, 70)):
            dl = 50 + 30 * k + 12 * math.sin(t * 2 + k)
            c.new_path(); c.move_to(xx - 14, -150); c.line_to(xx - 12, -150 + dl); c.arc(xx, -150 + dl, 12, math.pi, 0); c.line_to(xx + 14, -150); c.close_path(); fill_stroke(c, (0.98, 0.72, 0.12), 3)
        c.set_source_rgb(*INK); c.select_font_face("Sans", 0, 1); c.set_font_size(30)
        e = c.text_extents("HONEY"); c.move_to(-e.width / 2, -18); c.show_text("HONEY")
    elif kind == "kohl_pot":         # small stone kohl jar with a stick applicator
        poly(c, [(-45, 0), (-55, -100), (55, -100), (45, 0)], (0.45, 0.55, 0.6), lw)
        ellipse(c, 0, -100, 58, 14, (0.12, 0.12, 0.14), lw)
        poly(c, [(8, -100), (18, -100), (60, -260), (50, -262)], (0.55, 0.35, 0.18), 4)
        ellipse(c, 55, -262, 9, 9, (0.12, 0.12, 0.14), 3)
        c.set_source_rgb(*GOLD); c.set_line_width(6); c.new_path(); c.move_to(-52, -55); c.line_to(52, -55); c.stroke()
    elif kind == "pyramid":          # big stone pyramid with block lines
        poly(c, [(-300, 0), (0, -330), (300, 0)], (0.92, 0.76, 0.48), lw)
        poly(c, [(0, -330), (300, 0), (40, 0)], (0.8, 0.62, 0.38), 0)
        c.set_source_rgba(*INK, 0.35); c.set_line_width(3)
        for k in range(1, 8):
            yy = -k * 41; hw = 300 * (1 - k / 8.0); c.new_path(); c.move_to(-hw, yy); c.line_to(hw, yy); c.stroke()
        c.set_source_rgb(*INK); c.set_line_width(lw); c.new_path(); c.move_to(-300, 0); c.line_to(0, -330); c.line_to(300, 0); c.close_path(); c.stroke()
    elif kind == "stone_block":      # big limestone block
        poly(c, [(-120, 0), (-120, -130), (120, -130), (120, 0)], (0.9, 0.8, 0.6), lw)
        poly(c, [(-120, -130), (-80, -165), (160, -165), (120, -130)], (0.96, 0.88, 0.7), lw)
        poly(c, [(120, 0), (160, -35), (160, -165), (120, -130)], (0.78, 0.66, 0.46), lw)
    elif kind == "mortar":           # stone mortar with pestle (grinding powder)
        c.new_path(); c.move_to(-100, -110); c.curve_to(-95, 0, 95, 0, 100, -110); c.close_path(); fill_stroke(c, (0.65, 0.62, 0.58), lw)
        ellipse(c, 0, -110, 100, 22, (0.92, 0.92, 0.9), lw)
        c.save(); c.rotate(0.45 + 0.15 * math.sin(t * 5)); poly(c, [(-14, -90), (14, -90), (22, -280), (-22, -280)], (0.55, 0.52, 0.48), 4); c.restore()
    elif kind == "curtain":          # tall heavy drape gathered with a tie (colr = cloth colour)
        cc = col(colr if not isinstance(colr, str) else None, (0.2, 0.42, 0.3))
        poly(c, [(-50, -560), (50, -560), (50, -540), (-50, -540)], GOLD, 4)
        blob(c, [(-110, -540), (110, -540), (70, -300), (120, 0), (-120, 0), (-70, -300)], cc, lw, 0.3)
        for k in (-60, -20, 20, 60):
            c.set_source_rgba(*shade(cc, 0.65), 0.8); c.set_line_width(6); c.new_path(); c.move_to(k, -530); c.curve_to(k * 0.4, -320, k * 0.4, -300, k * 1.3, -10); c.stroke()
        ellipse(c, 0, -300, 75, 16, GOLD, 4)
    elif kind == "handkerchief":     # white hanky
        blob(c, [(-80, 0), (-95, -90), (-40, -150), (40, -140), (95, -80), (70, 0)], (0.98, 0.98, 0.96), lw, 0.4)
        for k in (-40, 0, 40): c.set_source_rgba(0.6, 0.65, 0.8, 0.7); c.set_line_width(3); c.new_path(); c.move_to(k, -10); c.line_to(k * 0.7, -130); c.stroke()
    elif kind == "rowboat":          # small wooden pleasure boat
        c.new_path(); c.move_to(-260, -90); c.curve_to(-200, 10, 200, 10, 260, -90); c.close_path(); fill_stroke(c, (0.55, 0.33, 0.18), lw)
        poly(c, [(-262, -100), (262, -100), (262, -86), (-262, -86)], (0.8, 0.6, 0.35), 4)
        c.set_source_rgb(0.45, 0.3, 0.16); c.set_line_width(12); c.new_path(); c.move_to(-120, -110); c.line_to(-330, -10); c.stroke()
    elif kind == "bricks":           # stack of red bricks
        for r in range(4):
            for k in range(4 - r):
                xx = -150 + r * 38 + k * 76
                poly(c, [(xx, -r * 42), (xx + 72, -r * 42), (xx + 72, -r * 42 - 38), (xx, -r * 42 - 38)], (0.72, 0.28, 0.18) if (k + r) % 2 else (0.78, 0.34, 0.22), 4)
    elif kind == "eel":              # long wriggling eel
        ph = t * 6
        pts = [(-230 + i * 46, -60 + 30 * math.sin(i * 0.9 + ph)) for i in range(11)]
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_source_rgb(*INK); c.set_line_width(58); c.new_path(); c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.stroke()
        c.set_source_rgb(*col(colr if not isinstance(colr, str) else None, (0.42, 0.45, 0.3))); c.set_line_width(46); c.new_path(); c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.stroke()
        c.set_source_rgb(0.72, 0.7, 0.5); c.set_line_width(14); c.new_path(); c.move_to(pts[0][0], pts[0][1] + 10); [c.line_to(q[0], q[1] + 12) for q in pts[1:]]; c.stroke()
        hx, hy = pts[-1]; ellipse(c, hx + 10, hy - 6, 11, 11, (1, 1, 1), 3); ellipse(c, hx + 13, hy - 6, 5, 5, INK, 0, stroke=False)
        c.set_line_cap(cairo.LINE_CAP_BUTT)
    elif kind == "eel_stick":        # a 'stick' of eels: 25 eels threaded on a rod (shown as a bundle)
        c.set_source_rgb(0.45, 0.3, 0.16); c.set_line_width(14); c.new_path(); c.move_to(-170, -300); c.line_to(170, -300); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(9):
            x0 = -150 + k * 37; L = 240 + (k % 3) * 25
            for w, cc in ((30, INK), (21, (0.42, 0.45, 0.3) if k % 2 else (0.36, 0.4, 0.27))):
                c.set_source_rgb(*cc); c.set_line_width(w); c.new_path(); c.move_to(x0, -300)
                for j in range(1, 7): c.line_to(x0 + 14 * math.sin(j * 1.1 + k + t * 4), -300 + L * j / 6)
                c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT)
    elif kind == "lamprey":          # lamprey pie: golden pie with an eel head poking out
        c.new_path(); c.move_to(-170, -60); c.curve_to(-160, 0, 160, 0, 170, -60); c.close_path(); fill_stroke(c, (0.72, 0.5, 0.28), lw)
        ellipse(c, 0, -70, 175, 50, (0.9, 0.68, 0.35), lw)
        for k in (-90, -30, 30, 90): c.set_source_rgba(*INK, 0.5); c.set_line_width(4); c.new_path(); c.move_to(k, -95); c.line_to(k + 20, -50); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for w, cc in ((40, INK), (30, (0.42, 0.45, 0.3))): c.set_source_rgb(*cc); c.set_line_width(w); c.new_path(); c.move_to(40, -80); c.curve_to(60, -150, 120, -170, 110, -230); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT)
        ellipse(c, 112, -226, 8, 8, (1, 1, 1), 2); ellipse(c, 114, -226, 4, 4, INK, 0, stroke=False)
    elif kind == "mill":             # small watermill with wheel
        poly(c, [(-170, 0), (-170, -260), (130, -260), (130, 0)], (0.85, 0.78, 0.62), lw)
        poly(c, [(-200, -250), (-20, -400), (160, -250)], (0.55, 0.3, 0.2), lw)
        poly(c, [(-60, 0), (-60, -110), (0, -110), (0, 0)], (0.45, 0.3, 0.18), 4)
        c.save(); c.translate(190, -110); c.rotate(t * 0.8)
        ellipse(c, 0, 0, 120, 120, (0.55, 0.38, 0.22), lw); ellipse(c, 0, 0, 90, 90, (0.62, 0.45, 0.28), 4)
        for k in range(8): c.save(); c.rotate(k * math.pi / 4); poly(c, [(-8, 0), (8, 0), (8, 125), (-8, 125)], (0.45, 0.3, 0.18), 3); c.restore()
        c.restore()
    elif kind == "ohaguro_bowl":     # lacquer bowl of black tooth dye with brush
        c.new_path(); c.move_to(-110, -70); c.curve_to(-100, 10, 100, 10, 110, -70); c.close_path(); fill_stroke(c, (0.62, 0.08, 0.08), lw)
        ellipse(c, 0, -70, 110, 24, (0.35, 0.05, 0.05), lw); ellipse(c, 0, -70, 94, 17, (0.06, 0.05, 0.06), 0, stroke=False)
        c.set_source_rgba(1, 1, 1, 0.3); c.set_line_width(6); c.new_path(); c.arc(-30, -72, 30, 3.4, 4.2); c.stroke()
        c.set_source_rgb(0.85, 0.7, 0.4); c.set_line_width(10); c.new_path(); c.move_to(30, -80); c.line_to(150, -220); c.stroke()
        ellipse(c, 25, -76, 14, 10, (0.05, 0.05, 0.05), 3)
    elif kind == "iron_nails":       # rusty iron scraps soaking for the dye
        for k in range(6):
            c.save(); c.translate(-100 + k * 40, -20 - (k % 2) * 15); c.rotate(-0.6 + k * 0.25)
            poly(c, [(-6, 0), (6, 0), (6, -110), (-6, -110)], (0.5, 0.32, 0.22), 3); poly(c, [(-16, -110), (16, -110), (16, -124), (-16, -124)], (0.45, 0.28, 0.2), 3)
            c.restore()
    elif kind == "black_smile":      # close-up of a smiling mouth with lacquer-black teeth
        ellipse(c, 0, -120, 330, 260, (0.98, 0.9, 0.84), lw); ellipse(c, -230, -230, 60, 34, (0.98, 0.7, 0.72), 0, stroke=False); ellipse(c, 230, -230, 60, 34, (0.98, 0.7, 0.72), 0, stroke=False)
        c.new_path(); c.move_to(-230, -150); c.curve_to(-120, -40, 120, -40, 230, -150); c.curve_to(120, -110, -120, -110, -230, -150); c.close_path()
        fill_stroke(c, (0.82, 0.22, 0.28), lw)
        c.new_path(); c.move_to(-190, -138); c.curve_to(-100, -60, 100, -60, 190, -138); c.curve_to(100, -112, -100, -112, -190, -138); c.close_path(); fill_stroke(c, (0.04, 0.04, 0.05), 3)
        c.set_source_rgba(1, 1, 1, 0.55)
        for k in (-110, -40, 40, 110): c.new_path(); c.arc(k, -110, 7, 0, 7); c.fill()
    elif kind == "white_smile":      # close-up of a plain white-toothed grin (for contrast)
        ellipse(c, 0, -120, 330, 260, (0.98, 0.9, 0.84), lw); ellipse(c, -230, -230, 60, 34, (0.98, 0.7, 0.72), 0, stroke=False); ellipse(c, 230, -230, 60, 34, (0.98, 0.7, 0.72), 0, stroke=False)
        c.new_path(); c.move_to(-230, -150); c.curve_to(-120, -40, 120, -40, 230, -150); c.curve_to(120, -110, -120, -110, -230, -150); c.close_path()
        fill_stroke(c, (0.82, 0.22, 0.28), lw)
        c.new_path(); c.move_to(-190, -138); c.curve_to(-100, -60, 100, -60, 190, -138); c.curve_to(100, -112, -100, -112, -190, -138); c.close_path(); fill_stroke(c, (1, 1, 0.97), 3)
        for k in (-120, -60, 0, 60, 120): c.set_source_rgba(*INK, 0.4); c.set_line_width(3); c.new_path(); c.move_to(k, -125); c.line_to(k, -85); c.stroke()
    elif kind == "caterpillar":      # friendly green caterpillar
        for k in range(6): ellipse(c, -125 + k * 48, -45 - 14 * math.sin(k * 1.2 + t * 5), 34, 34, (0.45, 0.72, 0.3) if k % 2 else (0.5, 0.8, 0.35), 4)
        ellipse(c, 140, -60 - 14 * math.sin(6 * 1.2 + t * 5), 40, 40, (0.55, 0.82, 0.38), 4)
        for dx in (128, 154): ellipse(c, dx, -68 - 14 * math.sin(6 * 1.2 + t * 5), 7, 9, INK, 0, stroke=False)
    elif kind == "folding_fan":      # open Japanese folding fan
        for k in range(9):
            a = math.pi * (1.1 + k * 0.1)
            poly(c, [(0, 0), (230 * math.cos(a), 230 * math.sin(a)), (230 * math.cos(a + 0.1), 230 * math.sin(a + 0.1))], (0.95, 0.85, 0.6) if k % 2 else (0.9, 0.35, 0.3), 3)
        ellipse(c, 0, 0, 12, 12, GOLD, 3)
    elif kind == "sewer_pipe":       # big brick sewer outfall pouring into the river
        ellipse(c, 0, -150, 150, 150, (0.62, 0.28, 0.2), lw); ellipse(c, 0, -150, 115, 115, (0.12, 0.1, 0.08), 4)
        for k in range(14): a = k * math.pi / 7; c.set_source_rgba(*INK, 0.4); c.set_line_width(3); c.new_path(); c.move_to(115 * math.cos(a), -150 + 115 * math.sin(a)); c.line_to(150 * math.cos(a), -150 + 150 * math.sin(a)); c.stroke()
        ph = (t * 1.5) % 1
        c.set_source_rgba(0.45, 0.4, 0.2, 0.9); c.new_path(); c.move_to(-80, -80); c.curve_to(-70, 0, 70, 0, 80, -80); c.line_to(60, 40 + 20 * ph); c.line_to(-60, 40 + 20 * ph); c.close_path(); c.fill()
    elif kind == "lamprey_mouth":    # face-on lamprey sucker disc with rings of tiny teeth
        ellipse(c, 0, -200, 200, 200, (0.45, 0.48, 0.32), lw)
        ellipse(c, 0, -200, 165, 165, (0.85, 0.55, 0.5), lw)
        for ring, (rr, n, sz) in enumerate(((140, 26, 13), (105, 20, 12), (70, 14, 11))):
            for k in range(n):
                a = k * 2 * math.pi / n + ring * 0.2
                tx, ty = rr * math.cos(a), -200 + rr * math.sin(a)
                c.save(); c.translate(tx, ty); c.rotate(a + math.pi / 2)
                poly(c, [(-sz * 0.7, 0), (sz * 0.7, 0), (0, sz * 1.6)], (0.98, 0.92, 0.6), 2.5); c.restore()
        ellipse(c, 0, -200, 38, 38, (0.15, 0.05, 0.05), 4)
        for sx in (-1, 1): ellipse(c, sx * 175, -330, 18, 18, (1, 1, 1), 4); ellipse(c, sx * 175, -330, 8, 8, INK, 0, stroke=False)
    elif kind == "urine_flask":      # medieval matula: round glass flask of urine (colr = liquid colour)
        liq = col(colr if not isinstance(colr, str) else None, (0.95, 0.78, 0.22))
        c.new_path(); c.arc(0, -90, 90, 0, 7); fill_stroke(c, (0.88, 0.95, 0.98), 6)
        c.save(); c.new_path(); c.arc(0, -90, 84, 0, 7); c.clip(); c.set_source_rgb(*liq); c.rectangle(-90, -110, 180, 120); c.fill()
        c.set_source_rgba(1, 1, 1, 0.35); c.rectangle(-90, -112, 180, 8); c.fill(); c.restore()
        c.new_path(); c.arc(0, -90, 90, 0, 7); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        poly(c, [(-24, -172), (-20, -260), (20, -260), (24, -172)], (0.88, 0.95, 0.98), 5)
        ellipse(c, 0, -262, 30, 9, (0.8, 0.9, 0.95), 5)
        c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(10); c.new_path(); c.arc(-20, -100, 55, math.pi * 1.05, math.pi * 1.4); c.stroke()
    elif kind == "urine_wheel":      # uroscopy chart: ring of flasks from pale to black
        ellipse(c, 0, -230, 230, 230, (0.96, 0.9, 0.74), 6); ellipse(c, 0, -230, 80, 80, (0.85, 0.3, 0.2), 5)
        c.select_font_face("Bebas Neue"); c.set_font_size(48); tw = c.text_extents("URINE").x_advance
        c.set_source_rgb(1, 0.95, 0.8); c.move_to(-tw / 2, -212); c.show_text("URINE")
        cols = [(1, 0.98, 0.85), (0.98, 0.93, 0.6), (0.97, 0.85, 0.35), (0.95, 0.72, 0.2), (0.9, 0.55, 0.15), (0.85, 0.4, 0.12),
                (0.7, 0.3, 0.1), (0.55, 0.35, 0.2), (0.45, 0.55, 0.25), (0.35, 0.25, 0.15), (0.22, 0.15, 0.1), (0.08, 0.06, 0.05)]
        for k, cc in enumerate(cols):
            a = k * 2 * math.pi / len(cols) - math.pi / 2 + (t * 0.15)
            fx, fy = 155 * math.cos(a), -230 + 155 * math.sin(a)
            c.new_path(); c.arc(fx, fy + 10, 26, 0, 7); fill_stroke(c, cc, 4)
            poly(c, [(fx - 7, fy - 12), (fx - 6, fy - 36), (fx + 6, fy - 36), (fx + 7, fy - 12)], (0.88, 0.95, 0.98), 3)
    elif kind == "leech":            # wriggling dark leech
        ph = t * 5; pts = [(-110 + i * 27, -30 + 14 * math.sin(i * 0.8 + ph)) for i in range(9)]
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for w, cc in ((62, INK), (50, (0.2, 0.26, 0.16)), (16, (0.55, 0.45, 0.2))):
            c.set_source_rgb(*cc); c.set_line_width(w); c.new_path(); c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT)
        hx, hy = pts[-1]; ellipse(c, hx + 8, hy - 8, 8, 8, (1, 1, 1), 3); ellipse(c, hx + 10, hy - 8, 4, 4, INK, 0, stroke=False)
    elif kind == "leech_jar":        # glass jar of leeches with a label
        poly(c, [(-95, 0), (-95, -230), (95, -230), (95, 0)], (0.78, 0.9, 0.92), 6)
        ellipse(c, 0, -232, 98, 16, (0.55, 0.35, 0.2), 5)
        for k in range(5):
            ph = t * 4 + k; x0 = -60 + k * 30; c.set_line_cap(cairo.LINE_CAP_ROUND)
            for w, cc in ((24, INK), (16, (0.2, 0.26, 0.16))):
                c.set_source_rgb(*cc); c.set_line_width(w); c.new_path(); c.move_to(x0, -40 - (k % 2) * 30)
                for j in range(1, 5): c.line_to(x0 + 14 * math.sin(j + ph), -40 - (k % 2) * 30 - j * 28)
                c.stroke()
            c.set_line_cap(cairo.LINE_CAP_BUTT)
        poly(c, [(-70, -150), (70, -150), (70, -100), (-70, -100)], (0.96, 0.9, 0.74), 4)
        c.select_font_face("Bebas Neue"); c.set_font_size(42); tw = c.text_extents("LEECHES").x_advance
        c.set_source_rgb(*INK); c.move_to(-tw / 2, -110); c.show_text("LEECHES")
        c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(10); c.new_path(); c.move_to(-75, -210); c.line_to(-75, -30); c.stroke()
    elif kind == "barber_pole":      # red-and-white striped pole with brass ends
        poly(c, [(-30, -20), (-30, -420), (30, -420), (30, -20)], (0.98, 0.97, 0.95), 5)
        c.save(); c.rectangle(-27, -420, 54, 400); c.clip()
        for k in range(-2, 12):
            y0 = -20 - k * 45 - (t * 40) % 45
            c.set_source_rgb(0.82, 0.12, 0.12); c.new_path(); c.move_to(-30, y0); c.line_to(30, y0 - 40); c.line_to(30, y0 - 60); c.line_to(-30, y0 - 20); c.close_path(); c.fill()
        c.restore(); c.set_source_rgb(*INK); c.set_line_width(5); c.rectangle(-30, -420, 60, 400); c.stroke()
        for yy in (-20, -420): ellipse(c, 0, yy, 42, 22, GOLD, 5)
        ellipse(c, 0, -450, 28, 28, GOLD, 5)
    elif kind == "snake":            # coiled green viper with flicking tongue
        for k, r in enumerate((120, 95, 70)):
            ellipse(c, 0, -30 - k * 38, r, 34, (0.38, 0.6, 0.25) if k % 2 == 0 else (0.32, 0.52, 0.2), 5)
            for j in range(6): ellipse(c, -r * 0.7 + j * r * 0.28, -30 - k * 38, 9, 6, (0.2, 0.32, 0.12), 0, stroke=False)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for w, cc in ((38, INK), (28, (0.38, 0.6, 0.25))): c.set_source_rgb(*cc); c.set_line_width(w); c.new_path(); c.move_to(40, -140); c.curve_to(60, -200, 20, -230, 50, -260); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT)
        blob(c, [(30, -255), (55, -290), (100, -285), (110, -262), (70, -245)], (0.38, 0.6, 0.25), 5)
        ellipse(c, 70, -275, 8, 8, (1, 0.9, 0.2), 3); ellipse(c, 71, -275, 3, 6, INK, 0, stroke=False)
        fl = 20 + 15 * abs(math.sin(t * 8))
        c.set_source_rgb(0.85, 0.1, 0.15); c.set_line_width(4); c.new_path(); c.move_to(108, -265); c.line_to(108 + fl, -262); c.line_to(118 + fl, -272); c.move_to(108 + fl, -262); c.line_to(118 + fl, -254); c.stroke()
    elif kind == "albarello":        # blue-and-white apothecary jar with a label (colr = label text)
        txt = str(colr or "")
        blob(c, [(-70, 0), (-80, -30), (-72, -60), (-72, -200), (-82, -230), (-60, -250), (60, -250), (82, -230), (72, -200), (72, -60), (80, -30), (70, 0)], (0.95, 0.94, 0.9), 6, 0.3)
        for yy in (-40, -215): c.set_source_rgb(0.15, 0.3, 0.65); c.rectangle(-72, yy - 8, 144, 16); c.fill()
        poly(c, [(-62, -170), (62, -170), (62, -90), (-62, -90)], (0.96, 0.88, 0.6), 4)
        c.select_font_face("Bebas Neue"); fs = 50; c.set_font_size(fs); tw = c.text_extents(txt).x_advance
        if tw > 110: fs = fs * 110 / tw; c.set_font_size(fs); tw = c.text_extents(txt).x_advance
        c.set_source_rgb(0.35, 0.12, 0.1); c.move_to(-tw / 2, -113); c.show_text(txt)
        ellipse(c, 0, -255, 58, 12, (0.55, 0.35, 0.2), 4)
    elif kind == "mummy":            # standing bandaged mummy (friendly cartoon)
        blob(c, [(-60, 0), (-75, -200), (-70, -380), (-50, -470), (50, -470), (70, -380), (75, -200), (60, 0)], (0.9, 0.84, 0.68), 6, 0.35)
        c.set_source_rgba(0.55, 0.45, 0.3, 0.8); c.set_line_width(4)
        for k in range(16):
            yy = -20 - k * 28; c.new_path(); c.move_to(-72, yy); c.line_to(72, yy - 18 + (k % 3) * 6); c.stroke()
        poly(c, [(-45, -410), (45, -410), (45, -380), (-45, -380)], (0.2, 0.15, 0.12), 3)
        for sx in (-1, 1): ellipse(c, sx * 20, -395, 9, 9, (1, 1, 1), 2); ellipse(c, sx * 20, -395, 4, 4, INK, 0, stroke=False)
    elif kind == "powder":           # little paper of brown powder with a spoon
        blob(c, [(-110, 0), (-60, -20), (60, -20), (110, 0)], (0.96, 0.92, 0.8), 5)
        blob(c, [(-70, -10), (-40, -60), (0, -80), (40, -60), (70, -10)], col(colr if not isinstance(colr, str) else None, (0.42, 0.28, 0.16)), 4, 0.5)
        c.set_source_rgb(0.7, 0.7, 0.72); c.set_line_width(10); c.new_path(); c.move_to(60, -40); c.line_to(160, -110); c.stroke()
        ellipse(c, 50, -32, 26, 14, (0.78, 0.78, 0.8), 4)
    elif kind == "touch_piece":      # gold angel coin with a hole and a white ribbon loop
        c.set_source_rgb(*INK); c.set_line_width(18); c.new_path(); c.move_to(-60, -200); c.curve_to(-80, -380, 80, -380, 60, -200); c.stroke()
        c.set_source_rgb(1, 1, 1); c.set_line_width(11); c.new_path(); c.move_to(-60, -200); c.curve_to(-80, -380, 80, -380, 60, -200); c.stroke()
        ellipse(c, 0, -110, 100, 100, (0.88, 0.66, 0.18), 6); ellipse(c, 0, -110, 84, 84, GOLD, 4)
        blob(c, [(-30, -60), (-10, -120), (10, -165), (30, -120), (15, -60)], (0.86, 0.64, 0.18), 4)          # angel body
        for sx in (-1, 1): blob(c, [(0, -130), (sx * 55, -160), (sx * 45, -110)], (0.98, 0.85, 0.35), 3)        # wings
        ellipse(c, 0, -190, 12, 12, (0.96, 0.9, 0.74), 4)
    elif kind == "chicken":          # plump white hen with red comb
        blob(c, [(-90, -40), (-110, -110), (-60, -160), (40, -150), (90, -110), (80, -40), (20, -10), (-50, -10)], (0.98, 0.97, 0.94), 6, 0.45)
        blob(c, [(-90, -90), (-150, -150), (-130, -80)], (0.96, 0.94, 0.9), 5)             # tail
        ellipse(c, 70, -190, 45, 45, (0.98, 0.97, 0.94), 6)
        for k in range(3): ellipse(c, 55 + k * 16, -238 - (k % 2) * 6, 11, 14, (0.88, 0.18, 0.15), 3)
        poly(c, [(110, -195), (140, -185), (110, -175)], (0.96, 0.7, 0.15), 4)
        ellipse(c, 108, -165, 9, 13, (0.88, 0.18, 0.15), 3)
        ellipse(c, 82, -198, 9, 10, (1, 1, 1), 3); ellipse(c, 84, -198, 5, 5, INK, 0, stroke=False)
        for sx in (-20, 25): c.set_source_rgb(0.9, 0.62, 0.15); c.set_line_width(7); c.new_path(); c.move_to(sx, -15); c.line_to(sx, 0); c.stroke()
        blob(c, [(-40, -100), (10, -120), (30, -80), (-20, -60)], (0.9, 0.88, 0.84), 4)    # wing
    elif kind == "skull_drops":      # dark glass bottle of 'drops' with a cartoon skull label
        blob(c, [(-55, 0), (-60, -150), (-25, -180), (-20, -230), (20, -230), (25, -180), (60, -150), (55, 0)], (0.35, 0.22, 0.12), 6, 0.3)
        poly(c, [(-24, -230), (24, -230), (22, -265), (-22, -265)], (0.6, 0.42, 0.25), 4)
        poly(c, [(-45, -130), (45, -130), (45, -30), (-45, -30)], (0.96, 0.9, 0.74), 4)
        ellipse(c, 0, -90, 24, 22, (1, 1, 1), 3); poly(c, [(-12, -72), (12, -72), (10, -60), (-10, -60)], (1, 1, 1), 3)
        for sx in (-1, 1): ellipse(c, sx * 9, -92, 6, 7, INK, 0, stroke=False)
        c.set_source_rgba(1, 1, 1, 0.3); c.set_line_width(8); c.new_path(); c.move_to(-42, -145); c.line_to(-42, -20); c.stroke()
    elif kind in ("horse", "horse_royal", "horse_sleep", "horse_consul"):   # cartoon horse facing right (Caligula's Incitatus)
        coat = col(colr if not isinstance(colr, str) else None, (0.55, 0.33, 0.18)); mane = (0.22, 0.13, 0.08)
        blob(c, [(-170, -260), (-215, -200), (-230, -120), (-200, -110), (-185, -190)], mane, 5, 0.5)          # tail
        for lx, ph in ((-130, 0), (-85, 1), (95, 1), (140, 0)):
            sw = 6 * math.sin(t * 3 + ph * 2) if kind != "horse_sleep" else 0
            poly(c, [(lx - 16, -190), (lx + 16, -190), (lx + 14 + sw, -22), (lx - 14 + sw, -22)], shade(coat, 0.92 if ph else 1), 5)
            poly(c, [(lx - 18 + sw, -28), (lx + 18 + sw, -28), (lx + 20 + sw, 0), (lx - 20 + sw, 0)], (0.2, 0.17, 0.15), 4)
        ellipse(c, 0, -225, 185, 82, coat, 6)                                                                   # body
        poly(c, [(95, -270), (150, -400), (215, -385), (185, -215)], coat, 6)                                   # neck
        blob(c, [(140, -400), (175, -445), (235, -430), (300, -345), (290, -315), (245, -315), (190, -360)], coat, 6, 0.4)   # head
        ellipse(c, 285, -330, 22, 16, shade(coat, 0.8), 3)                                                      # muzzle
        ellipse(c, 290, -334, 5, 4, INK, 0, stroke=False)
        poly(c, [(165, -430), (170, -480), (195, -440)], coat, 5)                                               # ear
        blob(c, [(130, -420), (165, -450), (150, -380), (105, -280), (90, -250), (100, -300)], mane, 5, 0.5)    # mane
        if kind == "horse_sleep":
            c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.arc(215, -395, 13, 0.2, math.pi - 0.2); c.stroke()
            c.set_source_rgba(1, 1, 1, 0.9); c.select_font_face("Sans", 0, 1)
            for k in range(3):
                c.set_font_size(40 + k * 14); c.move_to(250 + k * 45, -470 - k * 55 - 10 * math.sin(t * 2 + k)); c.show_text("Z")
        else:
            ellipse(c, 215, -395, 15, 15, (1, 1, 1), 4); ellipse(c, 219, -393, 8, 9, INK, 0, stroke=False)
            ellipse(c, 221, -397, 3, 3, (1, 1, 1), 0, stroke=False)
        if kind in ("horse_royal", "horse_consul", "horse_sleep"):
            blob(c, [(-150, -295), (110, -295), (130, -175), (-160, -175)], (0.5, 0.12, 0.45), 6, 0.15)        # purple blanket
            c.set_source_rgb(0.95, 0.78, 0.2); c.set_line_width(9); c.new_path(); c.move_to(-152, -190); c.line_to(126, -190); c.stroke()
            for k in range(6): star(c, -110 + k * 45, -240, 12, (0.98, 0.85, 0.3))
        if kind in ("horse_royal", "horse_consul"):
            c.set_source_rgb(0.95, 0.75, 0.15); c.set_line_width(14); c.new_path(); c.move_to(130, -370); c.curve_to(150, -320, 200, -300, 215, -330); c.stroke()
            for k, (gx, gy) in enumerate(((140, -350), (160, -325), (185, -314), (208, -322))):
                ellipse(c, gx, gy, 10, 10, [(0.85, 0.15, 0.2), (0.2, 0.55, 0.9), (0.2, 0.75, 0.35), (0.85, 0.15, 0.2)][k], 3)
        if kind == "horse_consul":
            for k in range(7):
                a = math.pi * (0.95 + k * 0.17); lx, ly = 195 + 55 * math.cos(a), -440 + 30 * math.sin(a)
                ellipse(c, lx, ly, 16, 9, (0.35, 0.62, 0.25), 3)
    elif kind == "ivory_manger":      # ivory feeding trough full of hay, gold trim
        poly(c, [(-150, -40), (-130, 0), (-110, 0), (-120, -40)], (0.93, 0.89, 0.78), 5); poly(c, [(150, -40), (130, 0), (110, 0), (120, -40)], (0.93, 0.89, 0.78), 5)
        for k in range(9): blob(c, [(-140 + k * 32, -170), (-125 + k * 32, -215), (-105 + k * 32, -168)], (0.92, 0.78, 0.35), 3, 0.5)
        poly(c, [(-185, -175), (185, -175), (150, -40), (-150, -40)], (0.97, 0.94, 0.84), 6)
        c.set_source_rgb(0.92, 0.72, 0.2); c.set_line_width(10); c.new_path(); c.move_to(-180, -165); c.line_to(180, -165); c.stroke()
        for k in range(3): ellipse(c, -95 + k * 95, -105, 26, 26, (0.95, 0.9, 0.78), 4); star(c, -95 + k * 95, -105, 10, (0.95, 0.75, 0.2))
    elif kind == "gold_oats":         # bowl of oats sprinkled with gold flakes
        c.new_path(); c.move_to(-120, -70); c.curve_to(-110, 10, 110, 10, 120, -70); c.close_path(); fill_stroke(c, (0.6, 0.38, 0.2), 6)
        ellipse(c, 0, -72, 120, 26, (0.86, 0.74, 0.5), 5)
        rr = random.Random(7)
        for k in range(26): ellipse(c, rr.uniform(-100, 100), -72 + rr.uniform(-16, 14), 9, 5, (0.78, 0.65, 0.42), 0, stroke=False)
        for k in range(12):
            gx, gy = rr.uniform(-95, 95), -75 + rr.uniform(-14, 10); poly(c, [(gx - 9, gy), (gx, gy - 8), (gx + 10, gy + 1), (gx + 1, gy + 7)], (1, 0.84, 0.2), 2)
    elif kind == "ship_model":       # 18th-century frigate model with sails and flags
        ship_model(c, 0, 0, 1.0, lw, t)
    elif kind in ("pouf_head", "pouf_head_ship", "beehive_head"):   # wig-stand head wearing a pouf (or a 1960s beehive)
        poly(c, [(-60, 0), (60, 0), (40, -40), (-40, -40)], (0.45, 0.28, 0.14), lw)
        blob(c, [(-35, -40), (-45, -110), (45, -110), (35, -40)], (0.92, 0.84, 0.78), lw, 0.4)
        ellipse(c, 0, -190, 78, 92, (0.95, 0.86, 0.8), lw)
        for sx in (-1, 1): ellipse(c, sx * 28, -195, 7, 9, INK, 0, stroke=False)
        c.set_source_rgb(0.85, 0.3, 0.35); c.set_line_width(5); c.new_path(); c.arc(0, -165, 18, 0.3, math.pi - 0.3); c.stroke()
        pouf(c, 0, -190, 80, lw, {"pouf_head": "pouf", "pouf_head_ship": "pouf_ship", "beehive_head": "beehive"}[kind], t)
    elif kind == "lard_pot":         # pot of pomade: pig lard + mutton fat
        blob(c, [(-80, 0), (-95, -90), (-85, -150), (85, -150), (95, -90), (80, 0)], (0.78, 0.62, 0.45), lw, 0.4)
        blob(c, [(-85, -150), (-60, -195), (-20, -175), (10, -210), (50, -180), (85, -150)], (0.98, 0.96, 0.88), lw, 0.45)
        poly(c, [(-60, -50), (60, -50), (60, -110), (-60, -110)], (0.98, 0.94, 0.8), lw * 0.8)
        c.select_font_face("Bebas Neue"); c.set_font_size(58); tw = c.text_extents("LARD").x_advance
        c.set_source_rgb(*INK); c.move_to(-tw / 2, -58); c.show_text("LARD")
    elif kind == "hair_frame":       # wire frame + stuffed cushion used to build a pouf
        blob(c, [(-90, 0), (-110, -60), (-60, -110), (60, -110), (110, -60), (90, 0)], (0.82, 0.68, 0.5), lw, 0.45)
        c.set_source_rgb(0.35, 0.35, 0.4); c.set_line_width(5)
        for k in range(5):
            c.new_path(); c.move_to(-80 + k * 40, -100); c.curve_to(-60 + k * 30, -250, 60 - k * 30 + (k - 2) * 20, -300, (k - 2) * 15, -380); c.stroke()
        for k in range(3): c.new_path(); c.save(); c.translate(0, -160 - k * 70); c.scale(90 - k * 22, 20); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.stroke()
    elif kind == "hourglass":        # wooden hourglass with falling sand
        for yy in (0, -230): poly(c, [(-70, yy), (70, yy), (70, yy - 22), (-70, yy - 22)] if yy == 0 else [(-70, yy), (70, yy), (70, yy + 22), (-70, yy + 22)], (0.5, 0.32, 0.16), lw)
        for sx in (-58, 58): c.set_source_rgb(0.5, 0.32, 0.16); c.set_line_width(10); c.new_path(); c.move_to(sx, -22); c.line_to(sx, -208); c.stroke()
        blob(c, [(-45, -24), (-40, -80), (-6, -115), (-40, -150), (-45, -206), (45, -206), (40, -150), (6, -115), (40, -80), (45, -24)], (0.85, 0.93, 0.97), lw * 0.8, 0.2)
        k = (t * 0.15) % 1.0
        poly(c, [(-38, -24), (38, -24), (0, -24 - 50 * (0.3 + k * 0.7))], (0.92, 0.75, 0.4), 0)
        poly(c, [(-30 * (1 - k * 0.6), -190 + 40 * k), (30 * (1 - k * 0.6), -190 + 40 * k), (0, -125)], (0.92, 0.75, 0.4), 0)
        c.set_source_rgb(0.92, 0.75, 0.4); c.set_line_width(4); c.new_path(); c.move_to(0, -118); c.line_to(0, -30); c.stroke()
    elif kind == "spectacles":       # round 18th-century spectacles
        for sx in (-55, 55): ellipse(c, sx, -50, 45, 40, (0.85, 0.93, 0.97), 7)
        c.set_source_rgb(*INK); c.set_line_width(7); c.new_path(); c.arc(0, -50, 12, math.pi * 1.1, math.pi * 1.9); c.stroke()
        for sx in (-1, 1): c.new_path(); c.move_to(sx * 100, -55); c.line_to(sx * 140, -75); c.stroke()
    elif kind == "ale_mug":          # pewter tankard of ale with foam
        poly(c, [(-55, 0), (55, 0), (50, -150), (-50, -150)], (0.68, 0.7, 0.74), lw)
        c.new_path(); c.move_to(52, -120); c.curve_to(110, -120, 110, -30, 54, -35); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke_preserve(); c.set_source_rgb(0.68, 0.7, 0.74); c.set_line_width(7); c.stroke()
        blob(c, [(-58, -140), (-62, -175), (-25, -195), (10, -180), (40, -198), (62, -170), (58, -140)], (0.99, 0.97, 0.88), lw, 0.45)
    elif kind == "gnome":            # garden gnome: red pointy hat, white beard, blue coat
        blob(c, [(-55, 0), (-60, -100), (-35, -140), (35, -140), (60, -100), (55, 0)], (0.25, 0.4, 0.75), lw, 0.4)
        ellipse(c, 0, -165, 42, 40, (0.98, 0.84, 0.74), lw)
        blob(c, [(-40, -165), (-45, -110), (0, -70), (45, -110), (40, -165), (0, -150)], (0.98, 0.98, 0.98), lw, 0.45)
        ellipse(c, 0, -160, 10, 8, (0.95, 0.6, 0.55), lw * 0.6)
        for sx in (-16, 16): ellipse(c, sx, -178, 5, 6, INK, 0, stroke=False)
        poly(c, [(-50, -190), (50, -190), (10, -330)], (0.85, 0.15, 0.15), lw)
        for sx in (-30, 30): ellipse(c, sx, 0, 26, 12, (0.35, 0.22, 0.12), lw * 0.7)
    elif kind == "windup_key":       # brass clockwork wind-up key
        c.save(); c.rotate(0.3 * math.sin(t * 4))
        c.set_source_rgb(*GOLD); c.set_line_width(16); c.new_path(); c.move_to(0, -10); c.line_to(0, -90); c.stroke()
        for sx in (-1, 1): blob(c, [(0, -90), (sx * 70, -130), (sx * 90, -100), (sx * 70, -70)], GOLD, lw, 0.45)
        c.restore()
    elif kind == "hermit_hut":       # rustic hermitage: thatched wooden hut with a dark doorway
        poly(c, [(-200, 0), (200, 0), (200, -220), (-200, -220)], (0.55, 0.38, 0.22), lw)
        c.set_source_rgba(0.35, 0.22, 0.12, 0.8); c.set_line_width(5)
        for k in range(1, 8): c.new_path(); c.move_to(-200 + k * 50, 0); c.line_to(-200 + k * 50, -220); c.stroke()
        poly(c, [(-250, -200), (250, -200), (0, -420)], (0.78, 0.65, 0.35), lw)
        c.set_source_rgba(0.55, 0.42, 0.2, 0.8); c.set_line_width(4)
        for k in range(10): c.new_path(); c.move_to(-230 + k * 46, -205); c.line_to(-115 + k * 23, -310); c.stroke()
        c.new_path(); c.move_to(-60, 0); c.line_to(-60, -130); c.arc(0, -130, 60, math.pi, 2 * math.pi); c.line_to(60, 0); c.close_path(); fill_stroke(c, (0.12, 0.09, 0.08), lw)
    elif kind == "ostrakon":         # broken pottery shard with a scratched name (colr = text)
        blob(c, [(-150, 0), (-170, -90), (-110, -170), (20, -190), (150, -150), (175, -60), (120, 0)], (0.78, 0.42, 0.25), lw, 0.3)
        c.set_source_rgba(0.55, 0.28, 0.15, 0.6); c.set_line_width(5); c.new_path(); c.move_to(-140, -20); c.line_to(130, -15); c.stroke()
        txt = str(colr or "")
        if txt:
            c.select_font_face("serif"); c.set_font_size(52); tw = c.text_extents(txt).x_advance
            if tw > 280: c.set_font_size(52 * 280 / tw); tw = 280
            c.set_source_rgb(0.18, 0.1, 0.06); c.move_to(-tw / 2, -80); c.show_text(txt)
    elif kind == "ostraka_pile":     # heap of pottery shards
        for k in range(14):
            x0 = -170 + (k * 61) % 340; y0 = -10 - (k // 5) * 45 - (k * 13) % 20
            blob(c, [(x0 - 40, y0), (x0 - 30, y0 - 40), (x0 + 20, y0 - 50), (x0 + 45, y0 - 15)], [(0.78, 0.42, 0.25), (0.7, 0.36, 0.2), (0.85, 0.5, 0.3)][k % 3], lw * 0.8, 0.3)
    elif kind == "greek_shield":     # round bronze hoplite shield
        ellipse(c, 0, -130, 120, 125, (0.8, 0.6, 0.25), lw)
        ellipse(c, 0, -130, 95, 100, (0.75, 0.2, 0.15), lw * 0.8)
        poly(c, [(0, -200), (40, -110), (0, -60), (-40, -110)], (0.95, 0.8, 0.35), lw * 0.7)
    elif kind == "garden_statue":    # grey stone statue of a robed figure on a pedestal
        st = (0.78, 0.78, 0.76)
        poly(c, [(-90, 0), (90, 0), (75, -120), (-75, -120)], shade(st, 0.9), lw)
        blob(c, [(-60, -120), (-70, -300), (-40, -380), (40, -380), (70, -300), (60, -120)], st, lw, 0.4)
        ellipse(c, 0, -420, 45, 48, st, lw)
        blob(c, [(-50, -430), (-45, -480), (0, -500), (45, -480), (50, -430), (0, -455)], shade(st, 0.85), lw, 0.45)
        for sx in (-15, 15): c.set_source_rgb(*shade(st, 0.5)); c.set_line_width(4); c.new_path(); c.move_to(sx - 7, -425); c.line_to(sx + 7, -425); c.stroke()
        c.set_source_rgba(*shade(st, 0.7), 1); c.set_line_width(4)
        for k in range(3): c.new_path(); c.move_to(-30 + k * 30, -300); c.line_to(-25 + k * 25, -130); c.stroke()
    elif kind == "pineapple":        # golden pineapple with a spiky green crown
        for k, (a, h) in enumerate(((-0.55, 150), (-0.3, 190), (0, 215), (0.3, 190), (0.55, 150))):
            bx = math.sin(a) * 20; tx = math.sin(a) * h * 0.75; ty = -235 - math.cos(a) * h
            poly(c, [(bx - 18, -225), (tx, ty), (bx + 18, -225)], [(0.25, 0.55, 0.22), (0.32, 0.65, 0.25)][k % 2], 4)
        blob(c, [(-80, -30), (-95, -130), (-70, -215), (0, -240), (70, -215), (95, -130), (80, -30), (0, 0)], (0.95, 0.72, 0.18), 6, 0.45)
        c.save(); c.new_path(); c.move_to(-80, -30); c.curve_to(-110, -150, -60, -240, 0, -240); c.curve_to(60, -240, 110, -150, 80, -30); c.curve_to(40, 5, -40, 5, -80, -30); c.clip()
        c.set_source_rgba(0.6, 0.38, 0.08, 0.75); c.set_line_width(4)
        for k in range(-5, 6):
            c.new_path(); c.move_to(k * 34 - 120, 0); c.line_to(k * 34 + 120, -260); c.stroke()
            c.new_path(); c.move_to(k * 34 + 120, 0); c.line_to(k * 34 - 120, -260); c.stroke()
        c.restore()
    elif kind == "rotten_pineapple": # brown, droopy, rotten pineapple
        for k, a in enumerate((-0.9, -0.4, 0.4, 0.9)):
            poly(c, [(-14 + k * 9, -170), (math.sin(a) * 170, -150 + abs(math.sin(a)) * 60), (14 + k * 9, -170)], (0.45, 0.4, 0.2), 4)
        blob(c, [(-95, -20), (-100, -100), (-60, -175), (0, -185), (60, -175), (100, -100), (95, -20), (0, 0)], (0.55, 0.38, 0.18), 6, 0.45)
        for k in range(6): ellipse(c, -60 + (k * 37) % 120, -40 - (k * 53) % 120, 16, 12, (0.3, 0.38, 0.15), 3)
    elif kind == "mummy_table":      # mummy lying on a table, half unwrapped, bandage trailing
        poly(c, [(-300, -140), (300, -140), (300, -110), (-300, -110)], (0.55, 0.35, 0.2), 5)
        for lx in (-270, 270): poly(c, [(lx - 14, -110), (lx + 14, -110), (lx + 12, 0), (lx - 12, 0)], (0.45, 0.28, 0.16), 4)
        blob(c, [(-280, -150), (-250, -200), (150, -205), (230, -195), (280, -170), (270, -140), (-270, -140)], (0.9, 0.84, 0.68), 6, 0.3)
        c.set_source_rgba(0.55, 0.45, 0.3, 0.8); c.set_line_width(4)
        for k in range(14): xx = -240 + k * 30; c.new_path(); c.move_to(xx, -145); c.line_to(xx + 14, -202); c.stroke()
        ellipse(c, 225, -178, 50, 34, (0.72, 0.6, 0.42), 5)
        for sx in (-1, 1): ellipse(c, 222 + sx * 16, -184, 7, 6, (0.25, 0.18, 0.12), 0, stroke=False)
        c.set_source_rgb(0.97, 0.95, 0.88); c.set_line_width(16); c.new_path(); c.move_to(-60, -195); c.curve_to(-40, -300, 60, -120, 90, -60); c.curve_to(110, -20, 150, -10, 200, 0); c.stroke()
        c.set_source_rgba(*INK, 0.6); c.set_line_width(3); c.new_path(); c.move_to(-60, -195); c.curve_to(-40, -300, 60, -120, 90, -60); c.stroke()
    elif kind == "ticket":           # paper admission ticket
        c.rotate(-0.12); poly(c, [(-170, -170), (170, -170), (170, 0), (-170, 0)], (0.98, 0.93, 0.78), 6)
        poly(c, [(-150, -150), (150, -150), (150, -20), (-150, -20)], (0.98, 0.93, 0.78), 3)
        c.set_source_rgb(0.55, 0.12, 0.1); c.select_font_face("Serif", 0, 1); c.set_font_size(44)
        for txt, yy in (("ADMIT ONE", -100), ("~ MUMMY ~", -45)):
            ex = c.text_extents(txt); c.move_to(-ex.width / 2, yy); c.show_text(txt)
    elif kind == "sarcophagus":      # painted Egyptian coffin standing upright
        blob(c, [(-80, 0), (-95, -200), (-85, -380), (-55, -470), (55, -470), (85, -380), (95, -200), (80, 0)], (0.85, 0.62, 0.22), 6, 0.35)
        ellipse(c, 0, -400, 48, 55, (0.95, 0.78, 0.5), 5)
        for sx in (-1, 1): ellipse(c, sx * 17, -410, 9, 6, (1, 1, 1), 2); ellipse(c, sx * 17, -410, 4, 4, INK, 0, stroke=False)
        poly(c, [(-50, -355), (50, -355), (60, -320), (-60, -320)], (0.2, 0.4, 0.75), 4)
        for k in range(5): c.set_source_rgb(*[(0.2, 0.4, 0.75), (0.75, 0.2, 0.15)][k % 2]); c.rectangle(-70, -290 + k * 50, 140, 18); c.fill()
    elif kind == "amulet":           # blue scarab amulet on a string
        c.set_source_rgb(0.7, 0.55, 0.3); c.set_line_width(4); c.new_path(); c.arc(0, -150, 80, math.pi * 1.1, math.pi * 1.9); c.stroke()
        ellipse(c, 0, -70, 70, 85, (0.15, 0.55, 0.75), 6)
        c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(0, -150); c.line_to(0, 10); c.stroke()
        ellipse(c, 0, -145, 34, 20, (0.1, 0.42, 0.6), 4)
        for sx in (-1, 1):
            for dy in (-90, -40): c.new_path(); c.move_to(sx * 65, dy); c.line_to(sx * 95, dy - 20); c.stroke()
    elif kind == "garlic":           # bulb of garlic
        for dx in (-35, 0, 35): blob(c, [(dx - 30, -10), (dx - 38, -70), (dx, -120), (dx + 38, -70), (dx + 30, -10)], (0.97, 0.95, 0.9), 4, 0.5)
        c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(0, -120); c.line_to(-4, -150); c.stroke()
    elif kind == "onion":
        blob(c, [(-70, -40), (-60, -110), (0, -150), (60, -110), (70, -40), (0, 0)], (0.75, 0.45, 0.6), 5, 0.5)
        for k in (-30, 0, 30): c.set_source_rgba(*INK, 0.4); c.set_line_width(3); c.new_path(); c.move_to(k, -140); c.curve_to(k * 1.6, -90, k * 1.4, -40, k * 0.5, -8); c.stroke()
        c.set_source_rgb(0.4, 0.6, 0.3); c.set_line_width(8); c.new_path(); c.move_to(0, -150); c.line_to(10, -200); c.stroke()
    elif kind == "wine_bottle":
        blob(c, [(-45, 0), (-48, -170), (-18, -210), (-16, -280), (16, -280), (18, -210), (48, -170), (45, 0)], col(colr if not isinstance(colr, str) else None, (0.2, 0.42, 0.22)), 6, 0.25)
        poly(c, [(-18, -280), (18, -280), (16, -305), (-16, -305)], (0.6, 0.42, 0.25), 4)
        poly(c, [(-38, -130), (38, -130), (38, -60), (-38, -60)], (0.96, 0.9, 0.74), 4)
        c.set_source_rgba(1, 1, 1, 0.3); c.set_line_width(8); c.new_path(); c.move_to(-32, -165); c.line_to(-32, -20); c.stroke()
    elif kind == "brass_pot":        # brass cooking vessel
        c.new_path(); c.move_to(-130, -140); c.curve_to(-150, -20, 150, -20, 130, -140); c.close_path(); fill_stroke(c, (0.85, 0.62, 0.22), 6)
        ellipse(c, 0, -140, 132, 24, (0.5, 0.25, 0.15), 5)
        c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(10); c.new_path(); c.arc(-40, -90, 60, math.pi * 0.8, math.pi * 1.1); c.stroke()
    elif kind == "petri_dish":       # lab dish with bacteria spots (colonies vanish when colr == 'clean')
        ellipse(c, 0, -40, 170, 50, (0.85, 0.93, 0.96), 6); ellipse(c, 0, -46, 150, 40, (0.95, 0.88, 0.55), 4)
        if colr != "clean":
            rr = random.Random(3)
            for k in range(14): ellipse(c, rr.uniform(-110, 110), -46 + rr.uniform(-25, 25), rr.uniform(8, 16), rr.uniform(5, 9), (0.55, 0.75, 0.3), 2)
        c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(6); c.new_path(); c.arc(-40, -60, 90, math.pi * 1.1, math.pi * 1.4); c.stroke()
    elif kind == "microscope":
        poly(c, [(-90, 0), (90, 0), (90, -30), (-90, -30)], (0.25, 0.25, 0.3), 5)
        c.set_source_rgb(*INK); c.set_line_width(36); c.new_path(); c.move_to(40, -30); c.curve_to(80, -120, 70, -220, 10, -260); c.stroke()
        c.set_source_rgb(0.3, 0.3, 0.36); c.set_line_width(26); c.new_path(); c.move_to(40, -30); c.curve_to(80, -120, 70, -220, 10, -260); c.stroke()
        poly(c, [(-60, -120), (40, -120), (40, -105), (-60, -105)], (0.25, 0.25, 0.3), 4)
        c.save(); c.translate(-20, -230); c.rotate(-0.4); poly(c, [(-22, 0), (22, 0), (18, -120), (-18, -120)], (0.85, 0.86, 0.9), 5); c.restore()
    elif kind == "bucket":           # wooden stable bucket with iron hoops; colr="dung" fills it with brown lumps
        if colr == "dung":
            for (dx, r) in ((-40, 34), (5, 38), (45, 30), (-15, 30)): ellipse(c, dx, -175 - (r % 7), r, r * 0.7, (0.40, 0.27, 0.12), 4)
        poly(c, [(-95, -180), (95, -180), (75, 0), (-75, 0)], (0.62, 0.42, 0.22), lw)
        for yy in (-150, -40): poly(c, [(-92 + (yy + 180) * 0.1, yy), (92 - (yy + 180) * 0.1, yy), (90 - (yy + 190) * 0.1, yy + 16), (-90 + (yy + 190) * 0.1, yy + 16)], (0.45, 0.45, 0.48), 3)
        for k in (-45, 0, 45): c.set_source_rgba(*INK, 0.35); c.set_line_width(3); c.new_path(); c.move_to(k, -175); c.line_to(k * 0.8, -5); c.stroke()
        c.set_source_rgb(*INK); c.set_line_width(7); c.new_path(); c.arc(0, -180, 92, math.pi * 1.05, math.pi * 1.95); c.stroke()
    elif kind == "pea_shooter":      # long rubber tube / pea shooter with a dried pea flying out
        c.save(); c.rotate(-0.5)
        poly(c, [(-20, 0), (20, 0), (14, -330), (-14, -330)], (0.35, 0.3, 0.28), lw)
        ph = (t * 1.5) % 1; ellipse(c, 0, -350 - ph * 160, 13, 13, (0.6, 0.75, 0.3), 3)
        c.restore()
    elif kind == "knock_pole":       # knocker-upper's long bamboo pole with wire tip
        c.set_source_rgb(*INK); c.set_line_width(18); c.new_path(); c.move_to(0, 0); c.line_to(60, -620); c.stroke()
        c.set_source_rgb(0.85, 0.72, 0.4); c.set_line_width(11); c.new_path(); c.move_to(0, 0); c.line_to(60, -620); c.stroke()
        for k in range(1, 6): c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(k * 10 - 7, -k * 104); c.line_to(k * 10 + 9, -k * 104); c.stroke()
        c.set_source_rgb(0.5, 0.5, 0.52); c.set_line_width(6)
        for a in (-0.5, 0, 0.5): c.new_path(); c.move_to(60, -620); c.line_to(60 + math.sin(a) * 40, -620 - math.cos(a) * 40); c.stroke()
    elif kind == "window":           # sash window in a brick wall; colr="lit" for a glowing pane, "shut" dark
        poly(c, [(-130, 0), (130, 0), (130, -330), (-130, -330)], (0.7, 0.32, 0.2), lw)
        glass = (0.98, 0.85, 0.45) if colr == "lit" else (0.18, 0.2, 0.32)
        poly(c, [(-100, -30), (100, -30), (100, -300), (-100, -300)], (0.95, 0.94, 0.9), lw)
        for (x0, y0) in ((-90, -290), (5, -290), (-90, -160), (5, -160)): poly(c, [(x0, y0), (x0 + 85, y0), (x0 + 85, y0 + 120), (x0, y0 + 120)], glass, 3)
        poly(c, [(-115, -30), (115, -30), (115, -10), (-115, -10)], (0.85, 0.82, 0.75), 4)
        if colr == "broken":         # smashed panes: white crack lines + glass shards on the sill
            c.set_source_rgb(0.95, 0.97, 1); c.set_line_width(4)
            for (cx_, cy_) in ((-48, -230), (48, -100), (-48, -100), (48, -230)):
                for a in range(6):
                    c.new_path(); c.move_to(cx_, cy_); c.line_to(cx_ + 46 * math.cos(a * 1.05 + 0.3), cy_ + 58 * math.sin(a * 1.05 + 0.3)); c.stroke()
            for k in range(5): poly(c, [(-80 + k * 38, -10), (-70 + k * 38, -40), (-58 + k * 38, -10)], (0.75, 0.85, 0.95), 3)
    elif kind == "alarm_clock":      # twin-bell wind-up alarm clock, ringing
        sh_ = math.sin(t * 40) * 6
        c.save(); c.translate(sh_, 0)
        for sx in (-1, 1): ellipse(c, sx * 70, -235, 42, 34, GOLD, lw)
        ellipse(c, 0, -130, 115, 115, (0.8, 0.2, 0.18), lw); ellipse(c, 0, -130, 90, 90, (0.98, 0.96, 0.9), 4)
        c.set_source_rgb(*INK); c.set_line_width(7); c.new_path(); c.move_to(0, -130); c.line_to(0, -195); c.stroke(); c.new_path(); c.move_to(0, -130); c.line_to(45, -110); c.stroke()
        for sx in (-1, 1): c.set_line_width(8); c.new_path(); c.move_to(sx * 70, -30); c.line_to(sx * 95, 0); c.stroke()
        c.restore()
        for sx in (-1, 1):
            c.set_source_rgba(*INK, 0.8); c.set_line_width(5)
            for r in (150, 180): c.new_path(); c.arc(0, -150, r, (-0.35 if sx > 0 else math.pi - 0.35), (0.35 if sx > 0 else math.pi + 0.35)); c.stroke()
    elif kind == "tosher_pole":      # 7-8 ft pole with an iron hoe on the end
        c.set_source_rgb(*INK); c.set_line_width(18); c.new_path(); c.move_to(0, 0); c.line_to(0, -560); c.stroke()
        c.set_source_rgb(0.55, 0.38, 0.2); c.set_line_width(11); c.new_path(); c.move_to(0, 0); c.line_to(0, -560); c.stroke()
        poly(c, [(-10, -560), (90, -560), (100, -500), (-10, -530)], (0.4, 0.4, 0.44), lw)
    elif kind == "dark_lantern":     # tin dark lantern with a beam
        g = cairo.LinearGradient(0, -100, 380, -100); g.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.55); g.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
        c.set_source(g); c.new_path(); c.move_to(40, -110); c.line_to(400, -200); c.line_to(400, 0); c.close_path(); c.fill()
        poly(c, [(-50, 0), (50, 0), (50, -170), (-50, -170)], (0.3, 0.3, 0.32), lw)
        ellipse(c, 25, -95, 28, 34, (1, 0.88, 0.45), 4)
        poly(c, [(-60, -170), (60, -170), (35, -205), (-35, -205)], (0.3, 0.3, 0.32), lw)
        c.set_source_rgb(*INK); c.set_line_width(6); c.new_path(); c.arc(0, -215, 25, math.pi, 0); c.stroke()
    elif kind == "rat_cage":         # dome-shaped carrying cage full of rats
        for k in range(3): thing(c, "rat", -60 + k * 60, -10 - (k % 2) * 30, 0.45, t + k)
        c.set_source_rgb(*INK); c.set_line_width(5)
        for k in range(-4, 5): c.new_path(); c.move_to(k * 34, 0); c.curve_to(k * 34, -150, k * 12, -230, 0, -240); c.stroke()
        poly(c, [(-160, 0), (160, 0), (160, 18), (-160, 18)], (0.45, 0.3, 0.18), 4)
        c.set_line_width(8); c.new_path(); c.arc(0, -255, 22, math.pi, 0); c.stroke()
    elif kind == "rat_sash":         # Jack Black's sash with a crown, V.R. and iron rats
        poly(c, [(-60, -320), (0, -320), (120, 0), (60, 0)], (0.98, 0.96, 0.88), lw)
        ellipse(c, 30, -170, 34, 30, GOLD, 4)
        c.select_font_face("Bebas Neue"); c.set_font_size(30); c.set_source_rgb(*INK); c.move_to(14, -160); c.show_text("VR")
        for yy in (-260, -80): thing(c, "rat", 30 + (yy + 260) * 0.3, yy + 20, 0.28, t)
    elif kind == "cesspit":          # dark pit in the floor with a brick rim and ladder
        ellipse(c, 0, -40, 230, 70, (0.62, 0.32, 0.2), lw); ellipse(c, 0, -40, 195, 52, (0.22, 0.16, 0.08), 4)
        ellipse(c, 0, -32, 160, 36, (0.36, 0.26, 0.1), 0, stroke=False)
        if colr != "open":
            c.set_source_rgb(0.5, 0.34, 0.18); c.set_line_width(12)
            for sx in (-60, 20): c.new_path(); c.move_to(sx, -20); c.line_to(sx + 10, -260); c.stroke()
            for k in range(1, 5): c.set_line_width(8); c.new_path(); c.move_to(-60 + k * 2, -20 - k * 55); c.line_to(20 + k * 2, -20 - k * 55); c.stroke()
    elif kind == "tub":              # wooden tub on a rope (nightman's tub)
        c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.move_to(0, -150); c.line_to(0, -420); c.stroke()
        poly(c, [(-80, -140), (80, -140), (65, 0), (-65, 0)], (0.55, 0.38, 0.2), lw)
        for yy in (-115, -35): poly(c, [(-78, yy), (78, yy), (76, yy + 12), (-76, yy + 12)], (0.4, 0.4, 0.42), 3)
        ellipse(c, 0, -142, 78, 14, (0.36, 0.26, 0.1), 4)
    elif kind == "night_cart":       # horse-less night-soil cart with a big barrel
        for sx in (-150, 150): ellipse(c, sx, -70, 70, 70, (0.5, 0.33, 0.18), lw); ellipse(c, sx, -70, 14, 14, INK, 0, stroke=False)
        poly(c, [(-230, -110), (230, -110), (230, -150), (-230, -150)], (0.55, 0.38, 0.2), lw)
        blob(c, [(-170, -150), (-185, -260), (-150, -360), (150, -360), (185, -260), (170, -150)], (0.62, 0.42, 0.22), lw, 0.3)
        for xx in (-110, 0, 110): poly(c, [(xx - 10, -150), (xx + 10, -150), (xx + 10, -360), (xx - 10, -360)], (0.42, 0.42, 0.45), 3)
        c.set_source_rgb(0.5, 0.34, 0.18); c.set_line_width(14); c.new_path(); c.move_to(230, -130); c.line_to(380, -110); c.stroke()
    elif kind == "coal":             # lumps of coal
        for (dx, dy, r) in ((-50, -25, 32), (0, -30, 38), (48, -22, 30), (-20, -65, 28), (25, -70, 25)):
            poly(c, [(dx - r, dy + r * 0.6), (dx - r * 0.6, dy - r * 0.7), (dx + r * 0.5, dy - r * 0.8), (dx + r, dy + r * 0.3), (dx + r * 0.3, dy + r * 0.8)], (0.16, 0.16, 0.18), 4)
            c.set_source_rgba(1, 1, 1, 0.35); c.new_path(); c.arc(dx - r * 0.2, dy - r * 0.3, r * 0.15, 0, 7); c.fill()
    elif kind == "copper_nail":      # big shiny copper nail
        poly(c, [(-14, -300), (14, -300), (14, -40), (0, 0), (-14, -40)], (0.86, 0.5, 0.25), lw)
        ellipse(c, 0, -305, 50, 16, (0.9, 0.56, 0.3), lw)
    elif kind == "rope":             # coil of old rope
        for r in (90, 66, 42): c.set_source_rgb(*INK); c.set_line_width(20); c.new_path(); c.save(); c.translate(0, -45); c.scale(1, 0.45); c.arc(0, 0, r, 0, 7); c.restore(); c.stroke(); c.set_source_rgb(0.75, 0.62, 0.4); c.set_line_width(13); c.new_path(); c.save(); c.translate(0, -45); c.scale(1, 0.45); c.arc(0, 0, r, 0, 7); c.restore(); c.stroke()
    elif kind == "hide":             # animal skin stretched on a wooden frame
        c.set_source_rgb(0.45, 0.3, 0.16); c.set_line_width(14)
        for (a, b) in (((-170, 0), (-150, -420)), ((170, 0), (150, -420)), ((-160, -400), (160, -400))): c.new_path(); c.move_to(*a); c.line_to(*b); c.stroke()
        blob(c, [(-120, -380), (-60, -395), (0, -370), (60, -395), (120, -380), (130, -250), (110, -90), (40, -60), (0, -80), (-40, -60), (-110, -90), (-130, -250)], (0.85, 0.7, 0.5), lw, 0.4)
    elif kind == "glove":            # elegant leather lady's glove
        cc = (0.55, 0.32, 0.18) if colr is None else col(colr, (0.55, 0.32, 0.18))
        blob(c, [(-50, 0), (-55, -140), (-95, -180), (-80, -200), (-45, -175), (-50, -300), (-30, -305), (-20, -200), (-12, -320), (8, -322), (12, -205), (30, -310), (50, -305), (42, -195), (65, -280), (82, -272), (60, -140), (50, 0)], cc, lw, 0.35)
        poly(c, [(-55, 0), (55, 0), (55, -30), (-55, -30)], shade(cc, 0.75), 4)
    elif kind == "slipper":          # soft Roman house slipper (soccus), side view
        cc = (0.62, 0.22, 0.2) if colr is None else col(colr, (0.62, 0.22, 0.2))
        blob(c, [(-150, 0), (-160, -50), (-130, -95), (-60, -100), (20, -80), (90, -110), (150, -70), (160, -20), (140, 0)], cc, lw, 0.4)
        poly(c, [(-150, 0), (150, 0), (150, -18), (-150, -18)], shade(cc, 0.6), 4)
        c.set_source_rgb(*GOLD); c.set_line_width(6); c.new_path(); c.move_to(-120, -80); c.curve_to(-40, -95, 40, -70, 120, -90); c.stroke()
    elif kind == "potato":           # lumpy brown potato with little eyes (drawn at 0.55 so it fits a hand)
        c.save(); c.scale(0.55, 0.55); thing(c, "potato_big", 0, 0, 1.0, t, colr); c.restore()
    elif kind == "potato_big":
        cc = (0.72, 0.52, 0.3) if colr is None or isinstance(colr, str) else col(colr, (0.72, 0.52, 0.3))
        blob(c, [(-130, -10), (-150, -80), (-110, -150), (-20, -170), (80, -150), (145, -95), (135, -25), (60, 5), (-40, 8)], cc, lw, 0.45)
        for (px, py) in ((-70, -100), (10, -130), (70, -70), (-20, -50), (95, -120)):
            ellipse(c, px, py, 9, 6, shade(cc, 0.55), 0, stroke=False)
    elif kind == "potato_pile":      # heap of potatoes
        for (px, py, ss) in ((-150, 0, 0.8), (0, 0, 0.9), (150, 0, 0.8), (-80, -110, 0.8), (80, -110, 0.85), (0, -210, 0.75)):
            c.save(); c.translate(px, py); c.scale(ss, ss); thing(c, "potato_big", 0, 0, 1.0); c.restore()
    elif kind == "birdcage":         # gilded birdcage with a little songbird
        c.set_source_rgb(*GOLD); c.set_line_width(7)
        for k in range(-4, 5):
            c.new_path(); c.move_to(k * 30, 0); c.line_to(k * 30, -230); c.stroke()
        c.new_path(); c.arc(0, -230, 120, math.pi, 0); c.set_line_width(lw); c.set_source_rgb(*INK); c.stroke_preserve(); c.set_line_width(8); c.set_source_rgb(*GOLD); c.stroke()
        poly(c, [(-135, 0), (135, 0), (135, -25), (-135, -25)], GOLD, lw)
        ellipse(c, 0, -360, 22, 22, GOLD, lw * 0.7)
        hop = abs(math.sin(t * 5)) * 18
        blob(c, [(-50, -110 - hop), (-35, -165 - hop), (20, -175 - hop), (55, -140 - hop), (35, -105 - hop)], (0.98, 0.82, 0.2), lw * 0.8, 0.45)
        poly(c, [(55, -150 - hop), (80, -142 - hop), (55, -134 - hop)], (0.95, 0.55, 0.15), 3)
        ellipse(c, 30, -150 - hop, 6, 6, INK, 0, stroke=False)
    elif kind == "leather_book":     # leather-bound book with gold tooling
        poly(c, [(-130, 0), (130, 0), (130, -330), (-130, -330)], (0.5, 0.26, 0.14), lw)
        poly(c, [(-130, 0), (-100, 0), (-100, -330), (-130, -330)], (0.4, 0.2, 0.1), 4)
        c.set_source_rgb(*GOLD); c.set_line_width(5); c.rectangle(-75, -300, 180, 270); c.stroke(); c.new_path(); c.arc(15, -165, 40, 0, 7); c.stroke()
    elif kind == "wolf":             # grey tame wolf sitting, pointy ears
        blob(c, [(-90, 0), (-100, -110), (-40, -170), (50, -160), (90, -90), (80, 0)], (0.55, 0.55, 0.58), lw, 0.45)
        ellipse(c, 0, -60, 45, 50, (0.85, 0.85, 0.86), 0, stroke=False)
        c.set_source_rgb(*INK); c.set_line_width(14); c.new_path(); c.move_to(-95, -30); c.curve_to(-160, -40 + math.sin(t * 6) * 20, -170, -110, -150, -130 + math.sin(t * 6) * 15); c.stroke()
        c.set_source_rgb(0.5, 0.5, 0.53); c.set_line_width(9); c.new_path(); c.move_to(-95, -30); c.curve_to(-160, -40 + math.sin(t * 6) * 20, -170, -110, -150, -130 + math.sin(t * 6) * 15); c.stroke()
        for ex in (20, 85): poly(c, [(ex - 22, -255), (ex, -320), (ex + 22, -255)], (0.5, 0.5, 0.53), 4)
        ellipse(c, 50, -220, 72, 62, (0.6, 0.6, 0.63), lw)
        blob(c, [(70, -230), (150, -210), (150, -185), (70, -180)], (0.85, 0.85, 0.86), 4, 0.5)
        ellipse(c, 150, -200, 12, 10, INK, 0, stroke=False); ellipse(c, 65, -240, 9, 10, INK, 0, stroke=False)
    elif kind == "dog":              # friendly cartoon street dog, sitting
        blob(c, [(-90, 0), (-100, -110), (-40, -170), (50, -160), (90, -90), (80, 0)], (0.78, 0.6, 0.38), lw, 0.45)
        c.set_source_rgb(*INK); c.set_line_width(9); c.new_path(); c.move_to(-95, -30); c.curve_to(-160, -40 + math.sin(t * 8) * 25, -170, -110, -150, -130 + math.sin(t * 8) * 20); c.stroke()
        ellipse(c, 50, -220, 75, 65, (0.82, 0.64, 0.42), lw)
        blob(c, [(0, -260), (-20, -200), (10, -175), (25, -250)], (0.55, 0.38, 0.22), 4, 0.5)
        ellipse(c, 70, -232, 9, 11, INK, 0, stroke=False); ellipse(c, 122, -205, 17, 13, INK, 0, stroke=False)
        c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.arc(95, -190, 18, 0.3, math.pi - 0.6); c.stroke()
    elif kind == "notebook":         # Mayhew's reporter notebook and pencil
        poly(c, [(-110, 0), (110, 0), (110, -260), (-110, -260)], (0.98, 0.96, 0.88), lw)
        for k in range(6): c.set_source_rgba(0.4, 0.5, 0.8, 0.6); c.set_line_width(3); c.new_path(); c.move_to(-85, -215 + k * 35); c.line_to(85, -215 + k * 35); c.stroke()
        for k in range(5): ellipse(c, -80 + k * 40, -262, 10, 10, (0.6, 0.6, 0.62), 3)
        c.set_source_rgb(*INK); c.set_line_width(14); c.new_path(); c.move_to(60, -20); c.line_to(150, -230); c.stroke()
        c.set_source_rgb(0.95, 0.8, 0.25); c.set_line_width(9); c.new_path(); c.move_to(60, -20); c.line_to(150, -230); c.stroke()
    elif kind == "wave":             # wall of dirty brown-green water rushing in, with foam
        off = math.sin(t * 3) * 25
        c.new_path(); c.move_to(-700, 0); c.line_to(-700, -260 + off)
        c.curve_to(-450, -330 + off, -250, -200, -60, -300 + off); c.curve_to(120, -420 + off, 330, -300, 420, -180)
        c.curve_to(470, -110, 420, -40, 700, 0); c.close_path(); fill_stroke(c, (0.42, 0.45, 0.28), lw)
        for k in range(7):
            ellipse(c, -600 + k * 170 + off, -250 - 40 * math.sin(k + t * 2), 38, 26, (0.92, 0.92, 0.85), 3)
        c.set_source_rgba(0.3, 0.32, 0.18, 0.7); c.set_line_width(6)
        for k in range(5): c.new_path(); c.move_to(-600 + k * 260, -120); c.curve_to(-540 + k * 260, -150, -480 + k * 260, -90, -420 + k * 260, -120); c.stroke()
    elif kind == "mercury_bowl":     # bronze bowl brimming with shiny silver liquid mercury
        c.new_path(); c.move_to(-120, -70); c.curve_to(-115, 20, 115, 20, 120, -70); c.close_path(); fill_stroke(c, (0.62, 0.45, 0.22), lw)
        for k in (-80, 0, 80): c.set_source_rgba(*INK, 0.35); c.set_line_width(3); c.new_path(); c.arc(k, -30, 14, 0, 7); c.stroke()
        wob = 4 * math.sin(t * 5)
        ellipse(c, 0, -72, 120, 24, (0.45, 0.47, 0.52), lw)
        ellipse(c, 0, -74 + wob * 0.3, 104, 16, (0.82, 0.85, 0.9), 0, stroke=False)
        ellipse(c, -30 + wob, -78, 40, 6, (1, 1, 1), 0, stroke=False)
        for k, (dx, dy, r) in enumerate(((150, -10, 16), (175, -4, 10), (-150, -6, 12))):
            ellipse(c, dx, dy, r * 1.3, r, (0.78, 0.8, 0.86), 3); ellipse(c, dx - r * 0.35, dy - r * 0.35, r * 0.4, r * 0.25, (1, 1, 1), 0, stroke=False)
    elif kind == "cinnabar":         # chunk of bright red cinnabar ore (mercury sulfide) on grey rock
        blob(c, [(-130, 0), (-140, -60), (-80, -110), (0, -95), (90, -120), (140, -55), (130, 0)], (0.55, 0.52, 0.5), lw, 0.35)
        for (cx, cy, w, h) in ((-70, -70, 40, 70), (-20, -100, 38, 95), (30, -80, 42, 80), (80, -60, 34, 60), (-110, -40, 28, 45)):
            poly(c, [(cx - w / 2, cy + h / 2), (cx - w / 2, cy - h / 3), (cx, cy - h / 2 - 15), (cx + w / 2, cy - h / 3), (cx + w / 2, cy + h / 2)], (0.86, 0.13, 0.12), 4)
            poly(c, [(cx, cy - h / 2 - 15), (cx + w / 2, cy - h / 3), (cx + w / 2, cy + h / 2), (cx + 4, cy + h / 2)], (0.66, 0.08, 0.08), 0)
            c.set_source_rgba(1, 0.75, 0.7, 0.8); c.set_line_width(4); c.new_path(); c.move_to(cx - w / 4, cy + h / 3); c.line_to(cx - w / 4, cy - h / 4); c.stroke()
    elif kind == "junk_ship":        # Chinese junk with red battened sails, rocking
        c.rotate(0.03 * math.sin(t * 2))
        c.new_path(); c.move_to(-330, -150); c.line_to(330, -170); c.curve_to(300, -60, 230, 0, 160, 0); c.line_to(-180, 0); c.curve_to(-260, -20, -320, -80, -330, -150); c.close_path(); fill_stroke(c, (0.55, 0.33, 0.18), lw)
        poly(c, [(-330, -150), (-300, -210), (-200, -205), (-200, -150)], (0.6, 0.38, 0.2), lw)
        poly(c, [(330, -170), (300, -230), (220, -225), (220, -165)], (0.6, 0.38, 0.2), lw)
        for k in range(5): ellipse(c, -200 + k * 90, -95, 14, 14, (0.9, 0.75, 0.3), 3)
        for mx, hh, sw in ((-90, 520, 190), (110, 460, 170)):
            c.set_source_rgb(*INK); c.set_line_width(12); c.new_path(); c.move_to(mx, -160); c.line_to(mx, -160 - hh); c.stroke()
            poly(c, [(mx - sw * 0.55, -200), (mx + sw * 0.6, -200), (mx + sw * 0.5, -150 - hh), (mx - sw * 0.35, -170 - hh)], (0.8, 0.25, 0.15), lw)
            for j in range(1, 6):
                yy = -200 - (hh - 30) * j / 6; c.set_source_rgba(*INK, 0.8); c.set_line_width(5); c.new_path(); c.move_to(mx - sw * 0.52, yy); c.line_to(mx + sw * 0.57, yy - 8); c.stroke()
    elif kind == "sea_monster":      # huge green sea serpent rising from the waves
        ph = math.sin(t * 2.5) * 15
        for k, hx in enumerate((-280, -130)):
            c.new_path(); c.move_to(hx - 70, 0); c.curve_to(hx - 60, -140 - ph, hx + 60, -140 - ph, hx + 70, 0); c.close_path(); fill_stroke(c, (0.25, 0.6, 0.4), lw)
            for j in (-30, 0, 30): poly(c, [(hx + j - 14, -120 - ph), (hx + j, -165 - ph), (hx + j + 14, -120 - ph)], (0.9, 0.55, 0.2), 3)
        c.new_path(); c.move_to(0, 0); c.curve_to(10, -250 + ph, 140, -380 + ph, 200, -360 + ph); c.line_to(150, -300 + ph); c.curve_to(110, -280, 90, -120, 110, 0); c.close_path(); fill_stroke(c, (0.25, 0.6, 0.4), lw)
        blob(c, [(130, -330 + ph), (180, -420 + ph), (280, -420 + ph), (330, -370 + ph), (300, -320 + ph), (200, -310 + ph)], (0.3, 0.66, 0.45), lw, 0.4)
        ellipse(c, 230, -395 + ph, 20, 20, (1, 0.95, 0.4), 4); ellipse(c, 235, -395 + ph, 8, 12, INK, 0, stroke=False)
        poly(c, [(285, -340 + ph), (330, -360 + ph), (300, -330 + ph)], (0.95, 0.95, 0.9), 3)
        for j in range(4): poly(c, [(150 + j * 30, -420 + ph + j * 2), (160 + j * 30, -470 + ph), (175 + j * 30, -418 + ph)], (0.9, 0.55, 0.2), 3)
        for k in range(6): ellipse(c, -330 + k * 120, 0, 60, 16, (0.85, 0.93, 0.98), 3)
    elif kind == "carriage":         # covered imperial carriage on two big wheels (colr="fish" piles fish around it)
        poly(c, [(-260, -150), (260, -150), (260, -420), (-260, -420)], (0.15, 0.13, 0.15), lw)
        poly(c, [(-300, -420), (0, -520), (300, -420)], (0.75, 0.15, 0.12), lw)
        poly(c, [(-200, -190), (200, -190), (200, -380), (-200, -380)], (0.85, 0.7, 0.35), lw)
        c.set_source_rgba(*INK, 0.5); c.set_line_width(4)
        for k in range(-3, 4): c.new_path(); c.move_to(k * 50, -380); c.line_to(k * 50, -190); c.stroke()
        for k in range(8): ellipse(c, -230 + k * 66, -420, 10, 10, GOLD, 3)
        for wx in (-170, 170):
            ellipse(c, wx, -95, 95, 95, (0.45, 0.28, 0.15), 6); ellipse(c, wx, -95, 18, 18, GOLD, 4)
            c.save(); c.translate(wx, -95); c.rotate(t * 2)
            c.set_source_rgb(*INK); c.set_line_width(5)
            for a in range(8): c.new_path(); c.move_to(0, 0); c.line_to(85 * math.cos(a * 0.785), 85 * math.sin(a * 0.785)); c.stroke()
            c.restore()
        if colr == "fish":
            for k in range(9):
                fx0 = -330 + (k % 3) * 40 if k < 5 else 220 + (k % 3) * 45; fy0 = -10 - (k // 3) * 40
                c.save(); c.translate(fx0 if k < 5 else fx0, fy0 - (k % 2) * 30); c.rotate(0.3 * ((k % 3) - 1))
                blob(c, [(-55, 0), (-20, -24), (35, -18), (55, 0), (35, 18), (-20, 22)], (0.62, 0.7, 0.72), 4, 0.4)
                poly(c, [(-55, 0), (-80, -22), (-80, 22)], (0.55, 0.62, 0.65), 3); ellipse(c, 36, -4, 6, 6, INK, 0, stroke=False)
                c.restore()
    elif kind == "terracotta":       # terracotta warrior statue (clay soldier) on a base
        poly(c, [(-90, 0), (90, 0), (90, -30), (-90, -30)], (0.55, 0.42, 0.32), 4)
        clay = (0.72, 0.5, 0.36)
        poly(c, [(-55, -30), (-20, -30), (-20, -170), (-55, -170)], shade(clay, 0.9), lw); poly(c, [(20, -30), (55, -30), (55, -170), (20, -170)], shade(clay, 0.9), lw)
        poly(c, [(-80, -150), (80, -150), (70, -330), (-70, -330)], clay, lw)
        for k in range(5): c.set_source_rgba(*INK, 0.5); c.set_line_width(3); c.new_path(); c.move_to(-70, -170 - k * 32); c.line_to(70, -170 - k * 32); c.stroke()
        for k in range(-3, 4): ellipse(c, k * 20, -250, 4, 4, INK, 0, stroke=False)
        poly(c, [(-100, -320), (-70, -330), (-60, -200), (-95, -200)], clay, lw); poly(c, [(100, -320), (70, -330), (60, -200), (95, -200)], clay, lw)
        ellipse(c, 0, -385, 52, 60, clay, lw)
        ellipse(c, 0, -450, 30, 22, shade(clay, 0.8), 4)
        c.set_source_rgb(*INK); c.set_line_width(5)
        for ex in (-18, 18): c.new_path(); c.move_to(ex - 9, -392); c.line_to(ex + 9, -392); c.stroke()
        c.new_path(); c.move_to(-14, -360); c.line_to(14, -360); c.stroke()
        c.new_path(); c.move_to(-22, -372); c.curve_to(-10, -366, 10, -366, 22, -372); c.stroke()
    elif kind == "cacao_beans":      # pile of brown cacao beans (money)
        rr = random.Random(3)
        for k in range(16):
            bx = rr.uniform(-120, 120); by = -20 - (16 - k) * 4 - rr.uniform(0, 30) * (1 - abs(bx) / 130)
            c.save(); c.translate(bx, by); c.rotate(rr.uniform(-0.8, 0.8))
            ellipse(c, 0, 0, 30, 18, (0.45, 0.25, 0.14), 4); c.set_source_rgba(*INK, 0.6); c.set_line_width(3); c.new_path(); c.move_to(-20, 0); c.curve_to(-5, -5, 5, 5, 20, 0); c.stroke()
            c.restore()
    elif kind == "cacao_pod":        # big ribbed cacao pod (yellow-orange) split showing white pulp beans
        blob(c, [(-70, -40), (-60, -180), (0, -260), (60, -180), (70, -40), (0, 0)], (0.95, 0.6, 0.15), lw, 0.45)
        c.set_source_rgba(0.7, 0.35, 0.05, 0.8); c.set_line_width(4)
        for k in (-40, -15, 15, 40): c.new_path(); c.move_to(k * 0.8, -10); c.curve_to(k * 1.4, -100, k * 1.4, -170, k * 0.3, -250); c.stroke()
        c.set_source_rgb(0.4, 0.25, 0.1); c.set_line_width(12); c.new_path(); c.move_to(0, -255); c.line_to(0, -300); c.stroke()
        ellipse(c, 0, -310, 40, 12, (0.3, 0.55, 0.25), 4)
    elif kind == "fake_bean":        # giant cacao bean split open: full of sand/mud instead of cacao
        c.save(); c.translate(-80, -120); c.rotate(-0.35)
        ellipse(c, 0, 0, 110, 70, (0.45, 0.25, 0.14), lw); ellipse(c, 10, 0, 85, 50, (0.82, 0.68, 0.42), 4)
        rr = random.Random(5)
        for k in range(30): ellipse(c, 10 + rr.uniform(-70, 70), rr.uniform(-35, 35), 4, 4, (0.6, 0.46, 0.25), 0, stroke=False)
        c.restore()
        c.save(); c.translate(90, -150); c.rotate(0.4)
        ellipse(c, 0, 0, 110, 70, (0.45, 0.25, 0.14), lw); ellipse(c, -10, 0, 85, 50, (0.38, 0.27, 0.18), 4)
        c.restore()
        rr = random.Random(9)
        for k in range(40): ellipse(c, rr.uniform(-160, 60), -rr.uniform(0, 30), 5, 5, (0.82, 0.68, 0.42), 0, stroke=False)
    elif kind == "tomato":
        ellipse(c, 0, -60, 70, 60, (0.9, 0.18, 0.12), lw)
        ellipse(c, -22, -82, 16, 10, (1, 0.6, 0.55), 0, stroke=False)
        for a in range(5): poly(c, [(0, -118), (34 * math.cos(a * 1.256), -118 + 14 * math.sin(a * 1.256)), (6, -114)], (0.25, 0.55, 0.2), 3)
    elif kind == "chili":
        c.new_path(); c.move_to(-90, -40); c.curve_to(-40, -90, 60, -60, 100, 10); c.curve_to(40, -20, -40, -30, -90, -20); c.close_path(); fill_stroke(c, (0.88, 0.12, 0.08), lw)
        poly(c, [(-95, -45), (-120, -55), (-118, -35), (-92, -22)], (0.25, 0.55, 0.2), 4)
    elif kind in ("tulip", "tulip_red"):   # striped 'broken' tulip (Semper Augustus look: white with red flames) in a pot, or plain red
        c.set_source_rgb(0.25, 0.55, 0.25); c.set_line_width(12); c.new_path(); c.move_to(0, -60); c.curve_to(10, -150, -5, -230, 0, -300); c.stroke()
        for sd in (-1, 1): blob(c, [(0, -90), (sd * 70, -150), (sd * 90, -230), (sd * 30, -160)], (0.3, 0.6, 0.3), 4, 0.5)
        pet = (0.97, 0.96, 0.95) if kind == "tulip" else (0.88, 0.15, 0.2)
        blob(c, [(-62, -330), (-70, -420), (-40, -470), (-20, -405), (0, -480), (20, -405), (40, -470), (70, -420), (62, -330), (0, -290)], pet, 5, 0.35)
        if kind == "tulip":
            c.set_source_rgb(0.82, 0.08, 0.18); c.set_line_width(9)
            for fx_ in (-40, -14, 14, 40): c.new_path(); c.move_to(fx_ * 0.6, -305); c.curve_to(fx_, -360, fx_ * 1.2, -400, fx_ * 0.9, -450); c.stroke()
        poly(c, [(-80, 0), (80, 0), (100, -90), (-100, -90)], (0.75, 0.42, 0.25), lw); poly(c, [(-108, -90), (108, -90), (108, -115), (-108, -115)], (0.65, 0.35, 0.2), lw)
    elif kind == "tulip_bulb":     # brown papery tulip bulb (looks just like an onion)
        blob(c, [(-80, -30), (-75, -120), (-20, -180), (0, -230), (20, -180), (75, -120), (80, -30), (0, 0)], (0.72, 0.5, 0.3), lw, 0.5)
        for k in (-35, 0, 35): c.set_source_rgba(*INK, 0.35); c.set_line_width(3); c.new_path(); c.move_to(k * 0.2, -215); c.curve_to(k * 1.5, -150, k * 1.4, -60, k * 0.5, -6); c.stroke()
        c.set_source_rgb(0.9, 0.85, 0.7); c.set_line_width(5)
        for k in (-20, 0, 20): c.new_path(); c.move_to(k, 0); c.line_to(k * 1.6, 25); c.stroke()
    elif kind == "kennel":         # wooden dog kennel house with a dog peeking out
        poly(c, [(-170, 0), (170, 0), (170, -200), (-170, -200)], (0.7, 0.48, 0.28), lw)
        poly(c, [(-200, -190), (0, -330), (200, -190)], (0.55, 0.2, 0.16), lw)
        c.new_path(); c.move_to(-70, 0); c.line_to(-70, -110); c.arc(0, -110, 70, math.pi, 0); c.line_to(70, 0); c.close_path(); fill_stroke(c, (0.2, 0.14, 0.1), 4)
        ellipse(c, 0, -70, 45, 40, (0.82, 0.64, 0.42), 4); ellipse(c, -15, -80, 6, 7, INK, 0, stroke=False); ellipse(c, 15, -80, 6, 7, INK, 0, stroke=False); ellipse(c, 0, -60, 10, 8, INK, 0, stroke=False)
        for k in range(4): c.set_source_rgba(*INK, 0.3); c.set_line_width(3); c.new_path(); c.move_to(-170, -45 - k * 45); c.line_to(-75, -45 - k * 45); c.stroke(); c.new_path(); c.move_to(75, -45 - k * 45); c.line_to(170, -45 - k * 45); c.stroke()
    elif kind == "rabbit_horde":   # a crowd of hopping rabbits charging
        for k in range(14):
            rx = -420 + (k % 7) * 140 + (k // 7) * 70; ry = -(k // 7) * 90 - abs(math.sin(t * 9 + k)) * 40
            c.save(); c.translate(rx, ry); c.scale(0.75, 0.75); thing(c, "rabbit", 0, 0, 1.0, t); c.restore()
    elif kind == "rabbit":           # brown rabbit sitting
        ellipse(c, 0, -60, 80, 60, (0.7, 0.55, 0.4), lw); ellipse(c, 55, -125, 42, 38, (0.7, 0.55, 0.4), lw)
        for ex in (40, 70): blob(c, [(ex - 12, -150), (ex - 18, -240), (ex, -260), (ex + 14, -240), (ex + 10, -150)], (0.7, 0.55, 0.4), 4)
        ellipse(c, 70, -130, 6, 7, INK, 0, stroke=False); ellipse(c, 93, -118, 6, 5, (0.95, 0.55, 0.6), 0, stroke=False)
        ellipse(c, -78, -55, 20, 20, (0.97, 0.95, 0.9), 4)
    elif kind == "turkey":           # plump turkey with fanned tail
        for k in range(7):
            a = math.pi * (0.15 + k * 0.7 / 6)
            c.save(); c.translate(-30, -120); c.rotate(-a + math.pi / 2)
            blob(c, [(-22, 0), (-30, -110), (0, -150), (30, -110), (22, 0)], [(0.55, 0.3, 0.15), (0.75, 0.5, 0.2)][k % 2], 4); c.restore()
        ellipse(c, 0, -80, 85, 70, (0.4, 0.26, 0.16), lw)
        c.set_source_rgb(*INK); c.set_line_width(6)
        for lx in (-20, 20): c.new_path(); c.move_to(lx, -15); c.line_to(lx, 0); c.stroke()
        blob(c, [(55, -110), (60, -190), (95, -200), (110, -175), (85, -150), (80, -110)], (0.55, 0.65, 0.75), 4)
        ellipse(c, 92, -182, 5, 5, INK, 0, stroke=False); poly(c, [(108, -180), (128, -172), (108, -168)], (0.95, 0.75, 0.2), 3)
        blob(c, [(104, -168), (112, -140), (100, -130), (96, -160)], (0.85, 0.15, 0.15), 3)
    elif kind == "pitcher":          # big painted clay pitcher of frothy chocolate (colr="gold" for a gold cup)
        if colr == "gold":
            c.new_path(); c.move_to(-60, -150); c.curve_to(-60, -20, 60, -20, 60, -150); c.close_path(); fill_stroke(c, GOLD, lw)
            ellipse(c, 0, -150, 60, 14, (0.35, 0.2, 0.1), 4); poly(c, [(-20, -40), (20, -40), (30, 0), (-30, 0)], GOLD, 4)
            for k in range(5): ellipse(c, -36 + k * 18, -158 - 6 * math.sin(k + t * 3), 14, 10, (0.86, 0.72, 0.55), 2)
        else:
            blob(c, [(-80, 0), (-100, -100), (-70, -200), (70, -200), (100, -100), (80, 0)], (0.72, 0.38, 0.22), lw, 0.4)
            c.set_source_rgb(0.95, 0.85, 0.6); c.set_line_width(10); c.new_path(); c.move_to(-90, -110); c.line_to(90, -110); c.stroke()
            for k in range(6): poly(c, [(-80 + k * 30, -90), (-65 + k * 30, -70), (-50 + k * 30, -90)], (0.25, 0.2, 0.15), 0)
            ellipse(c, 0, -200, 70, 16, (0.35, 0.2, 0.1), 4)
            for k in range(6): ellipse(c, -50 + k * 20, -212 - 8 * math.sin(k + t * 3), 18, 13, (0.86, 0.72, 0.55), 2)
    elif kind == "pithos":           # huge clay storage jar lying on its side (Diogenes' home), opening facing right
        blob(c, [(-260, -20), (-300, -150), (-240, -290), (60, -310), (220, -260), (260, -160), (220, -50), (60, 0)], (0.78, 0.48, 0.3), lw, 0.4)
        ellipse(c, 235, -160, 55, 105, (0.6, 0.36, 0.22), lw); ellipse(c, 240, -160, 38, 82, (0.18, 0.1, 0.06), 0, stroke=False)
        c.set_source_rgba(*INK, 0.5); c.set_line_width(4)
        for k in (-150, -60, 30): c.new_path(); c.move_to(k, -295); c.curve_to(k - 30, -200, k - 30, -100, k, -15); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(10); c.new_path(); c.move_to(-200, -260); c.curve_to(-100, -290, 0, -295, 80, -285); c.stroke()
        c.set_source_rgba(*INK, 0.8); c.set_line_width(5); c.new_path(); c.move_to(-120, -300); c.line_to(-100, -250); c.line_to(-130, -210); c.stroke()
    elif kind == "bed_sack":         # long linen bed-sack (bedding roll) tied with cord, a lump inside
        blob(c, [(-230, -10), (-260, -90), (-220, -170), (200, -175), (250, -100), (215, -15)], (0.93, 0.88, 0.76), lw, 0.45)
        c.set_source_rgba(*INK, 0.35); c.set_line_width(4)
        for k in (-120, 0, 110): c.new_path(); c.move_to(k, -165); c.curve_to(k + 20, -110, k - 20, -60, k, -15); c.stroke()
        for k in (-170, 150):
            poly(c, [(k - 10, -180), (k + 10, -180), (k + 10, -5), (k - 10, -5)], (0.6, 0.42, 0.22), 3)
        c.set_source_rgb(0.6, 0.42, 0.22); c.set_line_width(5); c.new_path(); c.move_to(160, -100); c.curve_to(230, -60, 260, -40, 290, -10); c.stroke()
        c.set_source_rgba(0.75, 0.7, 0.6, 0.6); c.new_path(); c.arc(-60, -120, 40, math.pi, 2 * math.pi); c.fill()
    elif kind == "barge":            # Cleopatra's golden barge: gilded hull, purple sail, silver oars
        c.new_path(); c.move_to(-420, -120); c.curve_to(-380, -10, 380, -10, 440, -150); c.line_to(470, -230); c.curve_to(420, -170, 300, -130, 0, -130); c.curve_to(-250, -130, -380, -140, -420, -120); c.close_path(); fill_stroke(c, (0.92, 0.72, 0.22), lw)
        c.set_source_rgba(1, 1, 1, 0.3); c.set_line_width(8); c.new_path(); c.move_to(-360, -90); c.curve_to(-100, -60, 200, -60, 380, -110); c.stroke()
        for k in range(7):
            ox = -300 + k * 95; c.set_source_rgb(0.82, 0.84, 0.88); c.set_line_width(9); c.new_path(); c.move_to(ox, -70); c.line_to(ox - 60 + 20 * math.sin(t * 3 + k), 40); c.stroke()
        poly(c, [(-12, -130), (12, -130), (12, -560), (-12, -560)], (0.55, 0.35, 0.2), 4)
        sw = 12 * math.sin(t * 1.5)
        c.new_path(); c.move_to(20, -540); c.curve_to(230 + sw, -470, 240 + sw, -260, 20, -180); c.close_path(); fill_stroke(c, (0.55, 0.16, 0.5), lw)
        c.new_path(); c.move_to(-20, -540); c.curve_to(-200 + sw, -470, -210 + sw, -260, -20, -180); c.close_path(); fill_stroke(c, (0.48, 0.12, 0.44), lw)
        poly(c, [(-330, -130), (-180, -130), (-180, -230), (-330, -230)], (0.98, 0.9, 0.6), 4)
        poly(c, [(-345, -230), (-165, -230), (-255, -275)], (0.9, 0.7, 0.2), 4)
    elif kind == "pearl":            # huge glossy pearl earring
        c.set_source_rgb(0.85, 0.68, 0.2); c.set_line_width(6); c.new_path(); c.arc(0, -230, 22, 0, 7); c.stroke()
        c.new_path(); c.move_to(0, -208); c.line_to(0, -175); c.stroke()
        g = cairo.RadialGradient(-25, -120, 10, 0, -95, 85); g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(0.6, 0.93, 0.9, 0.88); g.add_color_stop_rgb(1, 0.78, 0.74, 0.8)
        c.new_path(); c.arc(0, -95, 80, 0, 7); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
        ellipse(c, -28, -125, 18, 11, (1, 1, 1), 0, stroke=False)
    elif kind == "vinegar_cup":      # gold cup of vinegar with a pearl fizzing in it
        c.new_path(); c.move_to(-90, -170); c.curve_to(-85, -60, 85, -60, 90, -170); c.close_path(); fill_stroke(c, (0.92, 0.72, 0.22), lw)
        poly(c, [(-12, -80), (12, -80), (12, -20), (-12, -20)], (0.85, 0.65, 0.2), 4); ellipse(c, 0, -12, 60, 14, (0.85, 0.65, 0.2), lw)
        ellipse(c, 0, -170, 90, 20, (0.82, 0.78, 0.45), lw)
        ellipse(c, 10, -172, 22, 9, (0.97, 0.95, 0.92), 3)
        for k in range(6):
            ph = (t * 1.3 + k / 6) % 1; c.set_source_rgba(1, 1, 0.9, 0.8 * (1 - ph)); c.new_path(); c.arc(-40 + k * 16, -180 - ph * 90, 5 + 4 * ph, 0, 7); c.fill()
    elif kind == "fishing_rod":      # long rod with line and a fish dangling (colr="salt" for a dried salted fish)
        c.set_source_rgb(0.55, 0.36, 0.18); c.set_line_width(12); c.new_path(); c.move_to(-200, 0); c.line_to(200, -420); c.stroke()
        c.set_source_rgba(*INK, 0.8); c.set_line_width(2.5); sw = 15 * math.sin(t * 2.5)
        c.new_path(); c.move_to(200, -420); c.line_to(260 + sw, -300); c.stroke()
        c.save(); c.translate(250 + sw, -200); c.rotate(math.pi / 2); c.scale(0.7, 0.7)
        fc = (0.72, 0.62, 0.45) if colr == "salt" else (0.55, 0.7, 0.8)
        blob(c, [(-120, -60), (-60, -110), (40, -110), (110, -70), (40, -20), (-60, -15)], fc, lw, 0.5)
        poly(c, [(-115, -62), (-190, -110), (-175, -60), (-190, -10)], shade(fc, 0.85), lw)
        if colr == "salt":
            for k in range(14): c.set_source_rgba(1, 1, 1, 0.9); c.new_path(); c.arc(-90 + (k * 37) % 190, -95 + (k * 23) % 70, 4, 0, 7); c.fill()
            c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(55, -85); c.line_to(75, -65); c.move_to(75, -85); c.line_to(55, -65); c.stroke()
        else:
            ellipse(c, 65, -75, 13, 13, (1, 1, 1), 3); ellipse(c, 68, -75, 6, 6, INK, 0, stroke=False)
        c.restore()
    elif kind == "metal_nose":       # Tycho Brahe's metal nose (colr="brass" -> dull brass with green stains)
        base = (0.72, 0.58, 0.28) if colr == "brass" else GOLD
        blob(c, [(-30, 0), (-55, -40), (-30, -200), (0, -230), (30, -200), (55, -40), (30, 0), (0, 12)], base, lw, 0.5)
        c.set_source_rgba(1, 1, 1, 0.45); c.set_line_width(10); c.new_path(); c.move_to(-12, -200); c.curve_to(-30, -140, -32, -80, -28, -40); c.stroke()
        for sx in (-1, 1): ellipse(c, sx * 22, -10, 14, 8, shade(base, 0.55), 3)
        if colr == "brass":
            for (gx, gy, gr) in ((18, -120, 20), (-20, -70, 14), (25, -40, 11), (-10, -170, 9)): ellipse(c, gx, gy, gr, gr * 0.8, (0.35, 0.62, 0.42), 0, stroke=False)
    elif kind == "elk":              # big friendly brown elk (moose) standing, facing right, with wide antlers
        for lx in (-130, -80, 80, 130): poly(c, [(lx - 16, -230), (lx + 16, -230), (lx + 13, 0), (lx - 13, 0)], (0.42, 0.28, 0.16), 4)
        blob(c, [(-190, -230), (-180, -380), (120, -400), (200, -300), (160, -220), (-150, -210)], (0.52, 0.34, 0.2), lw, 0.5)
        ellipse(c, -10, -250, 130, 30, (0.66, 0.5, 0.34), 0, stroke=False)
        blob(c, [(130, -360), (200, -470), (290, -470), (360, -380), (330, -330), (230, -330)], (0.52, 0.34, 0.2), lw, 0.5)
        ellipse(c, 345, -365, 40, 34, (0.62, 0.44, 0.3), 4)
        blob(c, [(240, -335), (230, -280), (260, -270), (270, -330)], (0.45, 0.3, 0.18), 3, 0.5)
        ac = (0.9, 0.82, 0.62)
        for side in (-1, 1):
            ax = 230 + side * 40
            blob(c, [(ax, -470), (ax + side * 70, -560), (ax + side * 150, -600), (ax + side * 170, -540), (ax + side * 120, -500), (ax + side * 40, -460)], ac, 4, 0.4)
            for k in range(3): poly(c, [(ax + side * (80 + k * 30), -575 - k * 8), (ax + side * (95 + k * 30), -650 - k * 10), (ax + side * (110 + k * 30), -580 - k * 8)], ac, 3)
        ellipse(c, 285, -430, 11, 11, INK, 0, stroke=False)
        c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.arc(330, -345, 16, 0.3, math.pi - 0.5); c.stroke()
    elif kind == "bear":             # big friendly brown bear sitting, facing front
        blob(c, [(-170, 0), (-200, -180), (-130, -330), (130, -330), (200, -180), (170, 0)], (0.45, 0.3, 0.18), lw, 0.5)
        ellipse(c, 0, -150, 110, 120, (0.65, 0.5, 0.34), 0, stroke=False)
        for sx in (-1, 1):
            ellipse(c, sx * 120, -20, 60, 35, (0.4, 0.26, 0.15), lw)
            ellipse(c, sx * 150, -200 + 6 * math.sin(t * 3 + sx), 45, 80, (0.42, 0.28, 0.16), lw)
        ellipse(c, 0, -400, 120, 105, (0.47, 0.32, 0.19), lw)
        for sx in (-1, 1): ellipse(c, sx * 95, -485, 34, 32, (0.47, 0.32, 0.19), lw); ellipse(c, sx * 95, -485, 16, 15, (0.7, 0.5, 0.4), 0, stroke=False)
        ellipse(c, 0, -365, 55, 42, (0.75, 0.6, 0.45), 4)
        ellipse(c, 0, -385, 20, 14, INK, 0, stroke=False)
        for sx in (-1, 1): ellipse(c, sx * 45, -425, 11, 12, INK, 0, stroke=False)
        c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.arc(0, -360, 20, 0.3, math.pi - 0.3); c.stroke()
    elif kind == "silkworm":         # chubby cream silkworm on a green mulberry leaf
        blob(c, [(-170, 0), (-120, -90), (0, -120), (140, -80), (180, 0), (0, 20)], (0.35, 0.65, 0.3), lw, 0.5)
        c.set_source_rgb(0.2, 0.45, 0.2); c.set_line_width(4); c.new_path(); c.move_to(-150, -10); c.line_to(160, -40); c.stroke()
        for k in range(7):
            ellipse(c, -100 + k * 30, -70 - 10 * math.sin(k * 0.9 + t * 4), 24, 26, (0.96, 0.94, 0.86), 3)
        ellipse(c, 105, -95, 22, 22, (0.92, 0.88, 0.8), 3); ellipse(c, 112, -100, 4, 4, INK, 0, stroke=False)
    elif kind == "cocoon":           # fluffy white silk cocoon with a thread unwinding
        ellipse(c, 0, -80, 120, 75, (0.98, 0.97, 0.92), lw)
        c.set_source_rgba(0.7, 0.68, 0.6, 0.6); c.set_line_width(3)
        for k in range(6): c.new_path(); c.arc(0, -80, 30 + k * 15, -0.5 + k * 0.4, 1.0 + k * 0.4); c.stroke()
        c.set_source_rgb(0.95, 0.85, 0.5); c.set_line_width(4); c.new_path(); c.move_to(110, -60); c.curve_to(180, -20, 220, -120, 300 + 10 * math.sin(t * 3), -60); c.stroke()
    elif kind == "hollow_cane":      # monk's bamboo walking cane cut open, full of tiny silkworm eggs
        poly(c, [(-20, 0), (20, 0), (20, -620), (-20, -620)], (0.78, 0.66, 0.36), lw)
        for k in range(1, 6): c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(-20, -k * 110); c.line_to(20, -k * 110); c.stroke()
        poly(c, [(-12, -300), (12, -300), (12, -500), (-12, -500)], (0.35, 0.25, 0.12), 3)
        for k in range(14): ellipse(c, -5 + (k % 2) * 10, -310 - k * 13, 5, 5, (0.95, 0.92, 0.8), 0, stroke=False)
    elif kind == "silk_roll":        # shiny roll of purple and gold silk cloth
        ellipse(c, -150, -90, 40, 90, (0.55, 0.2, 0.6), lw)
        poly(c, [(-150, -180), (150, -180), (150, 0), (-150, 0)], (0.62, 0.25, 0.68), lw)
        ellipse(c, 150, -90, 40, 90, (0.7, 0.35, 0.75), lw); ellipse(c, 150, -90, 14, 30, (0.4, 0.15, 0.45), 3)
        for k in range(3): c.set_source_rgb(*GOLD); c.rectangle(-150, -150 + k * 55, 300, 10); c.fill()
        c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(12); c.new_path(); c.move_to(-130, -160); c.line_to(130, -160); c.stroke()
    elif kind == "donkey":           # friendly grey donkey standing, facing right
        for lx in (-110, -60, 70, 120): poly(c, [(lx - 14, -150), (lx + 14, -150), (lx + 12, 0), (lx - 12, 0)], (0.62, 0.6, 0.58), 4)
        blob(c, [(-160, -150), (-150, -260), (130, -265), (170, -160), (120, -130), (-120, -125)], (0.66, 0.64, 0.62), lw, 0.5)
        ellipse(c, 0, -160, 110, 30, (0.85, 0.83, 0.8), 0, stroke=False)
        blob(c, [(110, -230), (170, -330), (230, -330), (280, -260), (250, -230), (170, -210)], (0.66, 0.64, 0.62), lw, 0.5)
        ellipse(c, 265, -250, 32, 26, (0.85, 0.82, 0.78), 4)
        for ex in (165, 200): blob(c, [(ex - 12, -320), (ex - 20, -420), (ex, -440), (ex + 14, -330)], (0.62, 0.6, 0.58), 4, 0.5)
        ellipse(c, 220, -300, 9, 9, INK, 0, stroke=False)
        c.set_source_rgb(0.3, 0.28, 0.27); c.set_line_width(6); c.new_path(); c.move_to(-160, -230); c.curve_to(-200, -200, -190, -150, -210, -110 + 8 * math.sin(t * 4)); c.stroke()
    elif kind == "mouse":            # small grey mouse with pink ears and a long tail
        c.set_source_rgb(0.85, 0.55, 0.6); c.set_line_width(4); c.new_path(); c.move_to(-60, -20); c.curve_to(-120, -10, -130, -60, -160, -40 + 6 * math.sin(t * 5)); c.stroke()
        blob(c, [(-70, -5), (-70, -60), (0, -85), (60, -50), (80, -15), (0, 0)], (0.7, 0.68, 0.68), lw, 0.5)
        ellipse(c, 25, -80, 20, 20, (0.95, 0.7, 0.75), 4); ellipse(c, 80, -15, 7, 7, (0.9, 0.45, 0.5), 2); ellipse(c, 50, -40, 6, 6, INK, 0, stroke=False)
    elif kind == "obelisk":          # tall granite obelisk with hieroglyph marks (colr = label below)
        poly(c, [(-70, 0), (70, 0), (50, -820), (-50, -820)], (0.78, 0.5, 0.42), lw)
        poly(c, [(-50, -820), (50, -820), (0, -900)], (0.85, 0.62, 0.4), lw)
        c.set_source_rgba(*INK, 0.55); c.set_line_width(4)
        for k in range(12):
            yy = -90 - k * 60; c.new_path(); c.arc(-8, yy, 10, 0, 7); c.stroke(); c.new_path(); c.move_to(12, yy - 15); c.line_to(12, yy + 15); c.stroke()
        poly(c, [(-120, 0), (120, 0), (100, 40), (-100, 40)], (0.6, 0.58, 0.55), 4)
    elif kind == "moon_flag":        # grey Moon surface with a little flag and footprints
        c.new_path(); c.move_to(-320, 0); c.curve_to(-250, -120, 250, -120, 320, 0); c.close_path(); fill_stroke(c, (0.75, 0.75, 0.78), lw)
        for (cx, cy, r) in ((-150, -40, 30), (80, -60, 20), (190, -25, 26)): ellipse(c, cx, cy, r, r * 0.45, (0.6, 0.6, 0.64), 3)
        c.set_source_rgb(0.85, 0.85, 0.88); c.set_line_width(6); c.new_path(); c.move_to(0, -90); c.line_to(0, -330); c.stroke()
        poly(c, [(0, -330), (150, -330), (150, -240), (0, -240)], (0.97, 0.97, 0.95), 4)
        for k in range(3): c.set_source_rgb(0.72, 0.16, 0.14); c.rectangle(0, -320 + k * 30, 150, 12); c.fill()
        poly(c, [(0, -330), (60, -330), (60, -285), (0, -285)], (0.2, 0.28, 0.6), 3)
    elif kind == "boar":             # whole roast boar on a spit with an apple
        c.set_source_rgb(0.4, 0.4, 0.42); c.set_line_width(10); c.new_path(); c.move_to(-260, -120); c.line_to(260, -120); c.stroke()
        blob(c, [(-180, -110), (-170, -210), (100, -220), (190, -150), (160, -70), (-150, -60)], (0.72, 0.42, 0.2), lw, 0.5)
        poly(c, [(150, -175), (230, -150), (160, -110)], (0.62, 0.35, 0.18), 4)
        ellipse(c, 225, -145, 22, 22, (0.85, 0.18, 0.15), 4)
        c.set_source_rgba(1, 1, 1, 0.3); c.set_line_width(10); c.new_path(); c.move_to(-120, -190); c.curve_to(-40, -210, 40, -210, 100, -195); c.stroke()
        for lx in (-260, 260): poly(c, [(lx - 8, -120), (lx + 8, -120), (lx + 20, 0), (lx - 20, 0)], (0.45, 0.3, 0.18), 4)
    elif kind == "wreath":           # big golden-green laurel wreath
        for k in range(18):
            a = math.pi * (0.15 + 0.7 * k / 17) if k < 9 else math.pi * (0.85 + 0.7 * (k - 9) / 8)
            a = math.pi + (k / 17) * math.pi * 1.6 - math.pi * 0.3
            lx, ly = math.cos(a) * 110, -120 + math.sin(a) * 70
            c.save(); c.translate(lx, ly); c.rotate(a + math.pi / 2); ellipse(c, 0, 0, 14, 30, (0.45, 0.62, 0.25), 3); c.restore()
    elif kind == "red_rope":         # long rope dripping with red paint, stretched between two posts
        for px in (-300, 300): poly(c, [(px - 12, 0), (px + 12, 0), (px + 10, -230), (px - 10, -230)], (0.55, 0.38, 0.22), 4)
        c.set_source_rgb(*INK); c.set_line_width(26); c.new_path(); c.move_to(-300, -200); c.curve_to(-120, -150 + 10 * math.sin(t * 3), 120, -150 - 10 * math.sin(t * 3), 300, -200); c.stroke()
        c.set_source_rgb(0.85, 0.1, 0.1); c.set_line_width(18); c.new_path(); c.move_to(-300, -200); c.curve_to(-120, -150 + 10 * math.sin(t * 3), 120, -150 - 10 * math.sin(t * 3), 300, -200); c.stroke()
        for k in range(7):
            dx = -240 + k * 80; ph = (t * 0.8 + k * 0.3) % 1
            c.set_source_rgb(0.85, 0.1, 0.1); c.new_path(); c.arc(dx, -160 + ph * 140, 8, 0, 7); c.fill()
    elif kind == "kylix":            # wide shallow Greek wine cup on a short stem, two handles
        poly(c, [(-30, 0), (30, 0), (12, -30), (-12, -30)], (0.15, 0.12, 0.1), 4)
        c.new_path(); c.move_to(-130, -70); c.curve_to(-110, -20, 110, -20, 130, -70); c.close_path(); fill_stroke(c, (0.82, 0.42, 0.18), lw)
        ellipse(c, 0, -70, 130, 16, (0.15, 0.12, 0.1), lw); ellipse(c, 0, -70, 110, 10, (0.45, 0.05, 0.12), 0, stroke=False)
        for sx in (-1, 1):
            c.set_source_rgb(*INK); c.set_line_width(10); c.new_path(); c.arc(sx * 140, -62, 18, 0, 7); c.stroke()
        c.set_source_rgb(0.15, 0.12, 0.1); c.set_line_width(4); c.new_path(); c.move_to(-80, -45); c.line_to(80, -45); c.stroke()
    elif kind == "kottabos":         # tall bronze pole with a little disc on top and a plate halfway down
        poly(c, [(-70, 0), (70, 0), (40, -30), (-40, -30)], (0.55, 0.42, 0.2), lw)
        c.set_source_rgb(*INK); c.set_line_width(16); c.new_path(); c.move_to(0, -30); c.line_to(0, -560); c.stroke()
        c.set_source_rgb(0.78, 0.58, 0.25); c.set_line_width(9); c.new_path(); c.move_to(0, -30); c.line_to(0, -560); c.stroke()
        ellipse(c, 0, -210, 110, 22, (0.85, 0.65, 0.3), lw)
        c.save(); c.translate(0, -575); c.rotate(0.12 * math.sin(t * 3)); ellipse(c, 0, 0, 55, 12, (0.95, 0.75, 0.35), lw); c.restore()
    elif kind == "zeus_statue":      # bronze statue of Zeus raising a thunderbolt, on a stone base
        br = (0.66, 0.5, 0.26)
        poly(c, [(-120, 0), (120, 0), (105, -110), (-105, -110)], (0.8, 0.78, 0.72), lw)
        c.set_source_rgb(*INK); c.select_font_face("serif"); c.set_font_size(34); tw = c.text_extents("ZEUS").x_advance; c.move_to(-tw / 2, -45); c.show_text("ZEUS")
        an = person(c, 0, -110, 0.82, outfit="robe", cloth=br, skin=shade(br, 1.12), hair="short_curly", haircol=shade(br, 0.7), beard=shade(br, 0.7),
                    emo="proud", pose="wave", female=False, facing=1, t=0.0, seed=1)
        hx2, hy2 = an["hands"][1]
        poly(c, [(hx2 - 5, hy2), (hx2 + 30, hy2 - 70), (hx2 + 10, hy2 - 60), (hx2 + 45, hy2 - 140), (hx2 - 5, hy2 - 50), (hx2 + 15, hy2 - 58), (hx2 - 20, hy2 + 5)], GOLD, 4)
    elif kind == "cabbage":
        ellipse(c, 0, -90, 105, 90, (0.45, 0.7, 0.3), lw)
        for k, a in enumerate((-0.9, -0.3, 0.3, 0.9)):
            c.set_source_rgb(*shade((0.45, 0.7, 0.3), 0.7)); c.set_line_width(4); c.new_path(); c.move_to(0, -20); c.curve_to(a * 60, -80, a * 90, -120, a * 70, -170); c.stroke()
        ellipse(c, 0, -110, 55, 45, (0.65, 0.85, 0.45), 4)
    elif kind == "tortoise":
        for lx in (-70, 60): ellipse(c, lx, -18, 26, 22, (0.55, 0.6, 0.3), 4)
        ellipse(c, 125, -55, 34, 28, (0.6, 0.65, 0.35), 4); ellipse(c, 138, -62, 6, 6, INK, 0, stroke=False)
        c.new_path(); c.move_to(-120, -25); c.curve_to(-120, -170, 120, -170, 120, -25); c.close_path(); fill_stroke(c, (0.5, 0.35, 0.18), lw)
        c.set_source_rgb(0.35, 0.22, 0.1); c.set_line_width(4)
        for (cx, cy) in ((-50, -70), (0, -100), (50, -70), (0, -50)): c.new_path(); c.arc(cx, cy, 24, 0, 7); c.stroke()
    elif kind == "candle_tortoise":  # tortoise with a lit candle on its shell (Ahmed III's tulip festivals)
        thing(c, "tortoise", 0, 0, 1.0, t)
        thing(c, "candle", 0, -118, 0.9, t)
    elif kind == "eagle":            # eagle flying, wings flapping, holding a tortoise in its talons
        fl = math.sin(t * 6) * 0.5
        for sx in (-1, 1):
            blob(c, [(sx * 20, -150), (sx * 140, -230 - fl * 120 * sx * sx), (sx * 260, -210 - fl * 160), (sx * 200, -150), (sx * 60, -120)], (0.42, 0.28, 0.15), lw, 0.4)
        ellipse(c, 0, -140, 55, 38, (0.45, 0.3, 0.16), lw)
        ellipse(c, 60, -165, 30, 28, (0.98, 0.97, 0.92), 4); poly(c, [(84, -168), (112, -158), (86, -150)], GOLD, 3)
        ellipse(c, 66, -172, 5, 5, INK, 0, stroke=False)
        thing(c, "tortoise", 0, -40, 0.45, t)
    elif kind == "beans":            # pile of fava beans + an open green pod
        for k in range(9):
            bx = -90 + (k % 5) * 45; by = -25 - (k // 5) * 40
            c.save(); c.translate(bx, by); c.rotate(0.3 * ((k % 3) - 1)); ellipse(c, 0, 0, 26, 18, (0.72, 0.62, 0.35), 4)
            c.set_source_rgb(0.4, 0.3, 0.15); c.set_line_width(3); c.new_path(); c.move_to(-10, -3); c.line_to(10, -3); c.stroke(); c.restore()
        blob(c, [(60, -10), (100, -60), (180, -90), (200, -70), (150, -20), (90, 0)], (0.45, 0.72, 0.3), lw, 0.4)
        for k in range(3): ellipse(c, 105 + k * 30, -45 - k * 12, 12, 9, (0.7, 0.85, 0.5), 2)
    elif kind == "bean_plant":
        c.set_source_rgb(0.3, 0.55, 0.22); c.set_line_width(8); c.new_path(); c.move_to(0, 0); c.line_to(0, -170); c.stroke()
        for k in range(5): ellipse(c, (-1) ** k * 30, -40 - k * 30, 26, 14, (0.38, 0.65, 0.28), 3)
        for k in range(2): ellipse(c, (-1) ** k * 18, -90 - k * 40, 8, 20, (0.4, 0.7, 0.3), 3)
    elif kind == "triangle":         # right triangle diagram on a wax tablet: a, b, c
        poly(c, [(-170, 0), (170, 0), (170, -240), (-170, -240)], (0.72, 0.52, 0.3), lw)
        poly(c, [(-150, -20), (150, -20), (150, -220), (-150, -220)], (0.25, 0.22, 0.18), 4)
        c.set_source_rgb(0.98, 0.95, 0.85); c.set_line_width(7); c.new_path(); c.move_to(-110, -45); c.line_to(110, -45); c.line_to(110, -195); c.close_path(); c.stroke()
        c.rectangle(85, -70, 25, 25); c.set_line_width(4); c.stroke()
        c.select_font_face("serif"); c.set_font_size(36)
        for (tx, ty, s_) in ((0, -55, "a"), (122, -110, "b"), (-20, -130, "c")): c.move_to(tx, ty); c.show_text(s_)
    elif kind == "axon":             # rotating wooden law board on a post
        poly(c, [(-15, 0), (15, 0), (12, -120), (-12, -120)], (0.5, 0.33, 0.18), 4)
        poly(c, [(-110, -120), (110, -120), (110, -420), (-110, -420)], (0.75, 0.55, 0.32), lw)
        c.set_source_rgba(0.25, 0.14, 0.06, 0.8); c.set_line_width(5)
        for k in range(8): c.new_path(); c.move_to(-85, -390 + k * 34); c.line_to(85 - (k % 3) * 25, -390 + k * 34); c.stroke()
        poly(c, [(-120, -415), (120, -415), (120, -435), (-120, -435)], (0.5, 0.33, 0.18), 4)
    elif kind == "cloak_pile":       # heap of cloaks, shirts and hats
        cols = [(0.72, 0.16, 0.14), (0.25, 0.4, 0.7), (0.9, 0.85, 0.7), (0.45, 0.6, 0.3), (0.55, 0.18, 0.45), (0.85, 0.6, 0.2)]
        for k in range(10):
            bx = -200 + (k * 97) % 400; by = -20 - (k // 3) * 70
            blob(c, [(bx - 110, by + 20), (bx - 80, by - 60), (bx + 40, by - 80), (bx + 120, by - 10), (bx + 60, by + 25)], cols[k % 6], lw, 0.4)
        for (hx2, hy2) in ((-90, -270), (110, -240)):
            ellipse(c, hx2, hy2, 70, 16, (0.75, 0.6, 0.35), 4); ellipse(c, hx2, hy2 - 20, 38, 28, (0.75, 0.6, 0.35), 4)
    elif kind == "flying_cloak":
        c.rotate(0.3 * math.sin(t * 2))
        blob(c, [(-110, 0), (-90, -90), (0, -120), (100, -80), (120, 0), (0, -30)], (0.72, 0.16, 0.14) if colr is None else colr, lw, 0.4)
    elif kind == "figs":
        for k, (fx2, fy2) in enumerate(((-50, -45), (40, -45), (0, -95))):
            blob(c, [(fx2 - 40, fy2 + 40), (fx2 - 45, fy2 - 10), (fx2, fy2 - 55), (fx2 + 45, fy2 - 10), (fx2 + 40, fy2 + 40)], (0.45, 0.22, 0.38), lw, 0.5)
            c.set_source_rgb(0.3, 0.45, 0.2); c.set_line_width(6); c.new_path(); c.move_to(fx2, fy2 - 50); c.line_to(fx2 + 6, fy2 - 68); c.stroke()
        c.save(); c.translate(90, -30); blob(c, [(-35, 30), (-38, -15), (0, -40), (38, -15), (35, 30)], (0.45, 0.22, 0.38), lw, 0.5)
        ellipse(c, 0, 0, 24, 22, (0.85, 0.35, 0.35), 3); c.restore()
    elif kind == "pig":
        for lx in (-70, -30, 40, 80): poly(c, [(lx - 10, -60), (lx + 10, -60), (lx + 9, 0), (lx - 9, 0)], (0.92, 0.65, 0.65), 4)
        ellipse(c, 0, -100, 120, 70, (0.95, 0.7, 0.7), lw)
        ellipse(c, 120, -120, 50, 45, (0.95, 0.7, 0.7), lw); ellipse(c, 162, -112, 18, 14, (0.9, 0.55, 0.6), 3)
        ellipse(c, 132, -135, 6, 6, INK, 0, stroke=False)
        poly(c, [(100, -160), (115, -200), (130, -158)], (0.92, 0.6, 0.62), 3)
        c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.arc(-125, -110, 15, 0, 5); c.stroke()
    elif kind == "poulaine":         # medieval pointy shoe (crakow) with a very long stuffed toe; colr = leather colour
        cc = col(colr, (0.45, 0.12, 0.14))
        blob(c, [(-120, 0), (-130, -60), (-90, -95), (-40, -80), (60, -40), (200, -22), (330, -30 + math.sin(t * 2) * 4), (340, -22), (210, 0)], cc, lw, 0.45)
        ellipse(c, -85, -82, 42, 14, shade(cc, 0.6), 3)
        c.set_source_rgb(*GOLD); c.set_line_width(4)
        for k in range(3): c.new_path(); c.move_to(-60 + k * 30, -78 + k * 8); c.line_to(-50 + k * 30, -52 + k * 8); c.stroke()
        for k in range(4): ellipse(c, 60 + k * 60, -26 + k * 1, 6, 5, (0.92, 0.85, 0.6), 0, stroke=False)
    elif kind == "goose":            # barnacle goose: black neck and head, white face, grey barred back
        fl = math.sin(t * 3) * 6
        blob(c, [(-110, -60), (-60, -110), (40, -115), (90, -80), (80, -40), (-20, -20), (-100, -30)], (0.72, 0.74, 0.78), lw, 0.5)
        c.set_source_rgb(0.4, 0.42, 0.48); c.set_line_width(3)
        for k in range(4): c.new_path(); c.move_to(-70 + k * 35, -95); c.curve_to(-60 + k * 35, -70, -50 + k * 35, -60, -45 + k * 35, -55); c.stroke()
        poly(c, [(60, -95), (95, -150), (110, -205 + fl), (80, -210 + fl), (55, -150), (35, -100)], (0.12, 0.12, 0.14), 4)
        ellipse(c, 100, -215 + fl, 34, 26, (0.97, 0.97, 0.95), 4); ellipse(c, 110, -238 + fl, 26, 10, (0.12, 0.12, 0.14), 0, stroke=False)
        poly(c, [(128, -218 + fl), (150, -212 + fl), (128, -205 + fl)], (0.15, 0.15, 0.15), 3)
        ellipse(c, 112, -220 + fl, 5, 5, INK, 0, stroke=False)
        for lx in (-20, 20): poly(c, [(lx - 5, -25), (lx + 5, -25), (lx + 5, 0), (lx - 5, 0)], (0.15, 0.15, 0.15), 3)
    elif kind == "goose_tree":       # the legendary barnacle tree: shells hanging from branches with little geese poking out
        c.set_source_rgb(*INK); c.set_line_width(34); c.new_path(); c.move_to(0, 0); c.line_to(0, -360); c.stroke()
        c.set_source_rgb(0.45, 0.3, 0.16); c.set_line_width(26); c.new_path(); c.move_to(0, 0); c.line_to(0, -360); c.stroke()
        for sx in (-1, 1):
            c.set_source_rgb(*INK); c.set_line_width(18); c.new_path(); c.move_to(0, -300); c.curve_to(sx * 80, -340, sx * 160, -330, sx * 230, -300); c.stroke()
            c.set_source_rgb(0.45, 0.3, 0.16); c.set_line_width(11); c.new_path(); c.move_to(0, -300); c.curve_to(sx * 80, -340, sx * 160, -330, sx * 230, -300); c.stroke()
        ellipse(c, 0, -420, 230, 110, (0.33, 0.56, 0.28), lw)
        for k, (hx, hy) in enumerate([(-200, -290), (-110, -315), (110, -315), (200, -290), (0, -330)]):
            sw = math.sin(t * 2 + k) * 6
            c.set_source_rgb(*INK); c.set_line_width(3); c.new_path(); c.move_to(hx, hy); c.line_to(hx + sw, hy + 40); c.stroke()
            ellipse(c, hx + sw, hy + 70, 22, 32, (0.92, 0.9, 0.82), 4)
            ellipse(c, hx + sw, hy + 104, 13, 11, (0.12, 0.12, 0.14), 3); ellipse(c, hx + sw + 3, hy + 105, 6, 5, (0.97, 0.97, 0.95), 0, stroke=False)
    elif kind == "trencher":         # thick slab of stale brown bread used as a plate, with stew soaking in
        blob(c, [(-150, 0), (-160, -40), (-120, -70), (120, -72), (160, -40), (150, 0)], (0.6, 0.4, 0.2), lw, 0.4)
        ellipse(c, 0, -62, 140, 22, (0.72, 0.52, 0.3), 4)
        ellipse(c, -10, -66, 90, 13, (0.5, 0.25, 0.12), 0, stroke=False)
        for (mx, my) in [(-40, -72), (10, -76), (50, -70)]: ellipse(c, mx, my, 16, 10, (0.62, 0.3, 0.2), 3)
        ellipse(c, 30, -80, 8, 6, (0.4, 0.62, 0.3), 2)
        c.set_source_rgb(0.42, 0.26, 0.12); c.set_line_width(3)
        for k in range(5): c.new_path(); c.arc(-110 + k * 55, -30, 4, 0, 6.3); c.stroke()
    elif kind == "football":         # medieval leather-covered inflated bladder ball, laced
        r = 70; ellipse(c, 0, -r, r * 1.05, r, (0.62, 0.42, 0.24), lw)
        c.set_source_rgb(0.4, 0.25, 0.12); c.set_line_width(4)
        c.new_path(); c.move_to(-r, -r); c.curve_to(-r * 0.4, -r * 1.5, r * 0.4, -r * 1.5, r, -r); c.stroke()
        c.new_path(); c.move_to(-r, -r); c.curve_to(-r * 0.4, -r * 0.5, r * 0.4, -r * 0.5, r, -r); c.stroke()
        c.set_source_rgb(0.95, 0.9, 0.75); c.set_line_width(3)
        for k in range(5): c.new_path(); c.move_to(-20 + k * 10, -r * 1.33); c.line_to(-14 + k * 10, -r * 1.2); c.stroke()
        ellipse(c, -r * 0.35, -r * 1.35, 14, 8, (0.85, 0.68, 0.45), 0, stroke=False)
    elif kind == "weevil":           # small green vine weevil with a long snout
        wig = math.sin(t * 8) * 4
        for k in range(3):
            c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.move_to(-30 + k * 30, -30); c.line_to(-40 + k * 30 + wig, 0); c.stroke()
        ellipse(c, -10, -50, 60, 35, (0.36, 0.6, 0.3), lw)
        c.set_source_rgb(0.22, 0.42, 0.2); c.set_line_width(3); c.new_path(); c.move_to(-60, -50); c.line_to(45, -50); c.stroke()
        ellipse(c, 60, -60, 22, 20, (0.3, 0.52, 0.26), 4)
        c.set_source_rgb(*INK); c.set_line_width(8); c.new_path(); c.move_to(78, -62); c.curve_to(110, -60, 125, -45, 132, -25); c.stroke()
        c.set_source_rgb(*INK); c.set_line_width(3)
        for sx in (-1, 1): c.new_path(); c.move_to(70, -75); c.line_to(80 + sx * 14, -105); c.stroke()
        ellipse(c, 66, -66, 6, 6, (1, 1, 1), 2); ellipse(c, 67, -66, 3, 3, INK, 0, stroke=False)
    elif kind == "pig_dressed":      # the Falaise sow dressed up in a man's waistcoat, breeches and gloves
        for lx in (-70, -30, 40, 80): poly(c, [(lx - 12, -60), (lx + 12, -60), (lx + 11, 0), (lx - 11, 0)], (0.25, 0.3, 0.55), 4)
        for lx in (-70, -30, 40, 80): ellipse(c, lx, -4, 15, 10, (0.95, 0.95, 0.9), 3)
        ellipse(c, 0, -100, 120, 70, (0.95, 0.7, 0.7), lw)
        blob(c, [(-80, -150), (60, -160), (95, -100), (60, -40), (-80, -40), (-110, -100)], (0.75, 0.2, 0.18), lw, 0.5)
        for k in range(3): ellipse(c, 70, -130 + k * 30, 6, 6, GOLD, 2)
        ellipse(c, 120, -120, 50, 45, (0.95, 0.7, 0.7), lw); ellipse(c, 162, -112, 18, 14, (0.9, 0.55, 0.6), 3)
        ellipse(c, 132, -135, 6, 6, INK, 0, stroke=False)
        poly(c, [(100, -160), (115, -200), (130, -158)], (0.92, 0.6, 0.62), 3)
        c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.arc(-125, -110, 15, 0, 5); c.stroke()
    elif kind == "pig_masked":       # dressed sow wearing a pale human-face mask tied on with string
        thing(c, "pig_dressed", 0, 0, 1.0, t)
        ellipse(c, 128, -122, 44, 50, (0.96, 0.85, 0.72), 4)
        for ex in (114, 144): ellipse(c, ex, -134, 6, 5, INK, 0, stroke=False)
        c.set_source_rgb(*INK); c.set_line_width(3); c.new_path(); c.arc(129, -112, 14, 0.4, 2.7); c.stroke()
        c.new_path(); c.move_to(85, -128); c.line_to(100, -126); c.stroke()
    elif kind == "alms_basket":      # wicker basket of leftover bread trenchers for the poor
        poly(c, [(-120, -110), (120, -110), (95, 0), (-95, 0)], (0.78, 0.6, 0.32), lw)
        c.set_source_rgb(0.55, 0.38, 0.18); c.set_line_width(3)
        for k in range(4): c.new_path(); c.move_to(-112 + k * 4, -85 + k * 25); c.line_to(112 - k * 6, -85 + k * 25); c.stroke()
        for k in range(4): blob(c, [(-100 + k * 50, -110), (-95 + k * 50, -150), (-55 + k * 50, -160), (-50 + k * 50, -110)], (0.6, 0.4, 0.2), 4, 0.4)
    elif kind == "black_broth":
        thing(c, "soup", 0, 0, 1.0, t, (0.16, 0.06, 0.05))
    elif kind == "bow":              # Scythian bow (curved) held vertically
        c.set_source_rgb(*INK); c.set_line_width(14); c.new_path(); c.move_to(0, -120); c.curve_to(60, -80, -40, -40, 30, 0); c.curve_to(-40, 40, 60, 80, 0, 120); c.stroke()
        c.set_source_rgb(0.55, 0.35, 0.15); c.set_line_width(8); c.new_path(); c.move_to(0, -120); c.curve_to(60, -80, -40, -40, 30, 0); c.curve_to(-40, 40, 60, 80, 0, 120); c.stroke()
        c.set_source_rgb(0.9, 0.9, 0.85); c.set_line_width(2); c.new_path(); c.move_to(0, -120); c.line_to(0, 120); c.stroke()
    elif kind == "spear":
        c.set_source_rgb(*INK); c.set_line_width(14); c.new_path(); c.move_to(0, 160); c.line_to(0, -300); c.stroke()
        c.set_source_rgb(0.55, 0.38, 0.2); c.set_line_width(8); c.new_path(); c.move_to(0, 160); c.line_to(0, -300); c.stroke()
        poly(c, [(0, -380), (22, -310), (0, -290), (-22, -310)], (0.8, 0.8, 0.78), 4)
    elif kind == "persian_army":     # rows of tiny soldiers with spears on the horizon
        for row in range(3):
            for k in range(22):
                sx2 = -700 + k * 66 + row * 30; sy2 = -row * 40
                ellipse(c, sx2, sy2 - 60, 14, 14, (0.85, 0.65, 0.5), 2.5)
                poly(c, [(sx2 - 14, sy2 - 46), (sx2 + 14, sy2 - 46), (sx2 + 16, sy2), (sx2 - 16, sy2)], [(0.55, 0.2, 0.45), (0.3, 0.35, 0.65), (0.75, 0.55, 0.2)][(k + row) % 3], 2.5)
                c.set_source_rgb(*INK); c.set_line_width(3); c.new_path(); c.move_to(sx2 + 20, sy2); c.line_to(sx2 + 20, sy2 - 100); c.stroke()
    elif kind == "rock":
        blob(c, [(-130, 0), (-120, -70), (-40, -120), (60, -110), (130, -50), (120, 0)], (0.62, 0.6, 0.56), lw, 0.4)
        c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(8); c.new_path(); c.move_to(-60, -90); c.curve_to(-20, -105, 20, -105, 50, -95); c.stroke()
    elif kind == "arrows":           # a dark cloud of arrows blotting out the sky
        rnd2 = random.Random(5)
        for k in range(40):
            ax = rnd2.uniform(-500, 500); ay = rnd2.uniform(-250, 50) + (t * 120) % 60
            c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(ax, ay); c.line_to(ax + 50, ay + 30); c.stroke()
            poly(c, [(ax + 50, ay + 30), (ax + 38, ay + 30), (ax + 46, ay + 20)], INK, 2)
    elif kind == "couch":            # Greek dining couch (kline)
        poly(c, [(-200, -60), (200, -60), (200, -110), (-200, -110)], (0.65, 0.4, 0.2), lw)
        poly(c, [(-200, -110), (-160, -110), (-170, -200), (-210, -190)], (0.65, 0.4, 0.2), lw)
        blob(c, [(-190, -110), (-150, -150), (180, -140), (195, -110)], (0.75, 0.2, 0.2), lw, 0.4)
        for lx in (-180, 180): poly(c, [(lx - 12, 0), (lx + 12, 0), (lx + 12, -60), (lx - 12, -60)], (0.5, 0.3, 0.15), 4)
    elif kind == "splash":           # flying red wine droplets
        for k in range(9):
            ph = (t * 1.2 + k / 9) % 1; ang = k * 0.7
            c.set_source_rgb(0.6, 0.05, 0.15); c.new_path(); c.arc(math.cos(ang) * (40 + ph * 90), math.sin(ang) * (30 + ph * 60) - 60, 14 - ph * 6, 0, 7); c.fill()
        blob(c, [(-50, -60), (-20, -110), (40, -100), (60, -50), (10, -20)], (0.6, 0.05, 0.15), 4, 0.5)
    elif kind == "basin":            # bronze basin of water with little floating saucers
        c.new_path(); c.move_to(-220, -110); c.curve_to(-200, 10, 200, 10, 220, -110); c.close_path(); fill_stroke(c, (0.78, 0.58, 0.25), lw)
        ellipse(c, 0, -110, 220, 36, (0.45, 0.65, 0.85), lw)
        for k, bx in enumerate((-120, -30, 70, 150)):
            ellipse(c, bx, -112 + 4 * math.sin(t * 3 + k), 32, 10, (0.85, 0.45, 0.2), 3)
    elif kind == "heart":
        c.new_path(); c.move_to(0, 0); c.curve_to(-120, -80, -80, -190, 0, -130); c.curve_to(80, -190, 120, -80, 0, 0); c.close_path(); fill_stroke(c, (0.9, 0.2, 0.3), lw)
    elif kind == "cake":             # honey cake on a plate
        ellipse(c, 0, -10, 120, 22, (0.96, 0.95, 0.92), lw)
        poly(c, [(-80, -20), (80, -20), (70, -90), (-70, -90)], (0.85, 0.6, 0.3), lw)
        ellipse(c, 0, -90, 70, 16, (0.95, 0.75, 0.25), 4)
        for k in range(3): c.set_source_rgb(0.95, 0.75, 0.25); c.new_path(); c.arc(-40 + k * 40, -75, 8, 0, 7); c.fill()
    elif kind == "no_sign":          # red circle with a slash
        c.set_source_rgb(*INK); c.set_line_width(30); c.new_path(); c.arc(0, -150, 140, 0, 7); c.stroke()
        c.set_source_rgb(0.9, 0.15, 0.12); c.set_line_width(22); c.new_path(); c.arc(0, -150, 140, 0, 7); c.stroke()
        c.new_path(); c.move_to(-99, -249); c.line_to(99, -51); c.stroke()
    elif kind == "theatre_mask":     # comedy mask
        blob(c, [(-90, -60), (-95, -170), (0, -210), (95, -170), (90, -60), (0, -10)], (0.97, 0.95, 0.88), lw, 0.45)
        for sx in (-1, 1): ellipse(c, sx * 38, -135, 20, 16, INK, 0, stroke=False)
        c.new_path(); c.move_to(-50, -80); c.curve_to(-30, -35, 30, -35, 50, -80); c.close_path(); fill_stroke(c, INK, 3)
    elif kind == "gravestone":       # Greek grave stele with an inscription
        poly(c, [(-110, 0), (110, 0), (100, -380), (-100, -380)], (0.85, 0.83, 0.78), lw)
        poly(c, [(-120, -380), (120, -380), (0, -450)], (0.8, 0.78, 0.72), lw)
        c.set_source_rgba(*INK, 0.6); c.set_line_width(5)
        for k in range(6): c.new_path(); c.move_to(-70, -320 + k * 40); c.line_to(70 - (k % 2) * 30, -320 + k * 40); c.stroke()
        c.select_font_face("serif"); c.set_font_size(36); c.set_source_rgb(*INK); lab = colr if isinstance(colr, str) else "MARATHON"; c.set_font_size(36 if len(lab) <= 8 else 36 * 8 / len(lab)); tw = c.text_extents(lab).x_advance; c.move_to(-tw / 2, -60); c.show_text(lab)
    elif kind in ("viking_helmet", "horned_helmet"):   # helmet as an object
        headwear(c, 0, -60, 120, kind, lw)
    elif kind == "round_shield":     # Viking wooden round shield, painted, iron boss
        cc = col(colr, (0.75, 0.18, 0.15))
        ellipse(c, 0, -150, 150, 150, (0.62, 0.45, 0.28), lw)
        for k in range(4):
            c.save(); c.new_path(); c.arc(0, -150, 140, k * math.pi / 2, k * math.pi / 2 + math.pi / 4); c.line_to(0, -150); c.close_path()
            c.set_source_rgb(*cc); c.fill(); c.restore()
        for k in range(8): c.set_source_rgba(*INK, 0.35); c.set_line_width(3); c.new_path(); c.move_to(0, -150); c.line_to(140 * math.cos(k * 0.785), -150 + 140 * math.sin(k * 0.785)); c.stroke()
        ellipse(c, 0, -150, 40, 40, (0.6, 0.6, 0.64), lw)
    elif kind == "axe":              # bearded Viking axe, head up
        c.set_source_rgb(*INK); c.set_line_width(26); c.new_path(); c.move_to(0, 0); c.line_to(0, -330); c.stroke()
        c.set_source_rgb(0.6, 0.4, 0.22); c.set_line_width(18); c.new_path(); c.move_to(0, -4); c.line_to(0, -326); c.stroke()
        blob(c, [(5, -320), (90, -360), (120, -300), (100, -230), (60, -250), (5, -270)], (0.7, 0.72, 0.76), lw, 0.35)
    elif kind == "longship":         # Viking longship with dragon prow and striped square sail, rocking
        c.save(); c.rotate(math.sin(t * 1.6) * 0.03)
        c.set_source_rgb(*INK); c.set_line_width(12); c.new_path(); c.move_to(0, -60); c.line_to(0, -520); c.stroke()
        c.new_path(); c.move_to(-210, -500); c.curve_to(-200, -300, -200, -260, -220, -170); c.line_to(220, -170); c.curve_to(200, -260, 200, -300, 210, -500); c.close_path(); fill_stroke(c, (0.95, 0.92, 0.85), lw)
        for k in range(4):
            c.save(); c.new_path(); c.move_to(-210, -500); c.curve_to(-200, -300, -200, -260, -220, -170); c.line_to(220, -170); c.curve_to(200, -260, 200, -300, 210, -500); c.close_path(); c.clip()
            c.set_source_rgb(0.75, 0.15, 0.12); c.rectangle(-230 + k * 120, -520, 60, 360); c.fill(); c.restore()
        c.new_path(); c.move_to(-210, -500); c.curve_to(-200, -300, -200, -260, -220, -170); c.line_to(220, -170); c.curve_to(200, -260, 200, -300, 210, -500); c.close_path(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
        hull = (0.55, 0.36, 0.2)
        c.new_path(); c.move_to(-430, -170); c.curve_to(-360, -40, 360, -40, 430, -170); c.line_to(360, -110); c.line_to(-360, -110); c.close_path(); fill_stroke(c, hull, lw)
        for sd in (-1, 1):   # curled dragon prow / stern
            blob(c, [(sd * 380, -140), (sd * 470, -260), (sd * 470, -360), (sd * 520, -390), (sd * 545, -350), (sd * 505, -330), (sd * 500, -250), (sd * 420, -120)], hull, lw, 0.4)
        ellipse(c, 515, -365, 7, 7, INK, 0, stroke=False)
        for k in range(7): ellipse(c, -300 + k * 100, -125, 34, 34, [(0.85, 0.7, 0.2), (0.75, 0.18, 0.15)][k % 2], 4)
        c.restore()
    elif kind == "sunstone":         # clear Iceland-spar crystal (rhombohedron) showing a double image
        poly(c, [(-120, -40), (60, -10), (130, -170), (-50, -200)], (0.85, 0.93, 0.98), lw)
        poly(c, [(-50, -200), (130, -170), (150, -230), (-30, -260)], (0.95, 0.98, 1.0), lw * 0.8)
        poly(c, [(60, -10), (130, -170), (150, -230), (80, -70)], (0.7, 0.82, 0.92), lw * 0.8)
        for dx in (-8, 14): ellipse(c, dx - 10, -110, 20, 20, (0.95, 0.75, 0.25), 3)
        c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(6); c.new_path(); c.move_to(-90, -60); c.line_to(-30, -170); c.stroke()
    elif kind == "tinder_fungus":    # hoof-shaped bracket fungus
        blob(c, [(-150, -10), (-140, -110), (-60, -170), (60, -170), (140, -110), (150, -10)], (0.62, 0.52, 0.42), lw, 0.45)
        for k in range(3): c.set_source_rgba(0.35, 0.27, 0.2, 0.8); c.set_line_width(5); c.new_path(); c.move_to(-135 + k * 10, -40 - k * 40); c.curve_to(-50, -60 - k * 40, 50, -60 - k * 40, 135 - k * 10, -40 - k * 40); c.stroke()
        poly(c, [(-150, -10), (150, -10), (140, 10), (-140, 10)], (0.45, 0.36, 0.28), lw * 0.8)
    elif kind == "fire_steel":       # C-shaped Viking fire-steel with a flint and sparks
        c.set_source_rgb(*INK); c.set_line_width(34); c.new_path(); c.arc(0, -90, 90, math.pi * 0.15, math.pi * 0.85); c.stroke()
        c.set_source_rgb(0.55, 0.56, 0.6); c.set_line_width(22); c.new_path(); c.arc(0, -90, 90, math.pi * 0.15, math.pi * 0.85); c.stroke()
        poly(c, [(60, -150), (150, -190), (170, -120), (90, -100)], (0.4, 0.42, 0.45), lw)
        for k in range(6):
            a = -0.5 - k * 0.35 + 0.2 * math.sin(t * 9 + k); rr = 60 + 30 * ((t * 3 + k * 0.3) % 1)
            star(c, 60 + math.cos(a) * rr, -150 + math.sin(a) * rr, 12, (1, 0.8, 0.2), 0.9)
    elif kind == "chessman":         # walrus-ivory Lewis-style rook warrior biting the top of his shield
        iv = (0.96, 0.91, 0.78)
        poly(c, [(-110, 0), (110, 0), (100, -50), (-100, -50)], shade(iv, 0.9), lw)
        blob(c, [(-80, -50), (-90, -260), (-60, -330), (60, -330), (90, -260), (80, -50)], iv, lw, 0.4)
        ellipse(c, 0, -380, 62, 66, iv, lw)
        blob(c, [(-62, -390), (-55, -440), (0, -460), (55, -440), (62, -390)], shade(iv, 0.88), lw, 0.45)
        for dx in (-24, 24): ellipse(c, dx, -395, 11, 13, (1, 1, 1), 3); ellipse(c, dx, -395, 5, 6, INK, 0, stroke=False)
        poly(c, [(-80, -360), (80, -360), (95, -120), (0, -70), (-95, -120)], shade(iv, 0.95), lw)    # kite shield
        poly(c, [(-80, -360), (80, -360), (80, -345), (-80, -345)], shade(iv, 0.8), 3)
        for dx in (-30, -10, 10, 30): c.set_source_rgb(1, 1, 1); c.rectangle(dx - 8, -372, 14, 14); c.fill(); c.set_source_rgb(*INK); c.set_line_width(2); c.rectangle(dx - 8, -372, 14, 14); c.stroke()
        c.set_source_rgba(*INK, 0.4); c.set_line_width(4)
        for k in range(3): c.new_path(); c.move_to(-60 + k * 60, -300); c.line_to(-50 + k * 50, -150); c.stroke()
    elif kind == "filed_teeth":      # close-up grin with horizontal grooves filed into the upper front teeth
        ellipse(c, 0, -120, 330, 260, (0.98, 0.86, 0.76), lw)
        c.new_path(); c.move_to(-230, -150); c.curve_to(-120, -40, 120, -40, 230, -150); c.curve_to(120, -110, -120, -110, -230, -150); c.close_path(); fill_stroke(c, (0.82, 0.22, 0.28), lw)
        c.new_path(); c.move_to(-190, -138); c.curve_to(-100, -60, 100, -60, 190, -138); c.curve_to(100, -112, -100, -112, -190, -138); c.close_path(); fill_stroke(c, (1, 0.98, 0.9), 3)
        for k in (-120, -60, 0, 60, 120): c.set_source_rgba(*INK, 0.4); c.set_line_width(3); c.new_path(); c.move_to(k, -125); c.line_to(k, -80); c.stroke()
        for k in (-90, -30, 30, 90):
            for g in range(2): c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.move_to(k - 20, -112 + g * 13); c.line_to(k + 20, -112 + g * 13); c.stroke()
        c.set_source_rgba(*INK, 0.6); c.set_line_width(6)
        for sd in (-1, 1): c.new_path(); c.move_to(sd * 80, -300); c.curve_to(sd * 60, -330, sd * 160, -340, sd * 180, -300); c.stroke()
    elif kind in ("rune_slab", "rune_stone"):   # marble parapet (rune_slab) or tall rune stone with runes scratched in
        if kind == "rune_slab": poly(c, [(-300, 0), (300, 0), (300, -220), (-300, -220)], (0.93, 0.92, 0.88), lw)
        else: blob(c, [(-170, 0), (-190, -250), (-120, -480), (0, -520), (120, -480), (190, -250), (170, 0)], (0.66, 0.64, 0.6), lw, 0.4)
        if kind == "rune_slab":
            for k in range(6): c.set_source_rgba(0.6, 0.6, 0.62, 0.5); c.set_line_width(2); c.new_path(); c.move_to(-280 + k * 100, -10); c.curve_to(-240 + k * 100, -100, -300 + k * 100, -150, -250 + k * 100, -210); c.stroke()
        rr = random.Random(7); x0, y0, n, rows = (-230, -150, 8, 1) if kind == "rune_slab" else (-110, -420, 4, 5)
        c.set_source_rgb(*(INK if kind == "rune_slab" else (0.75, 0.15, 0.12))); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for row in range(rows):
            for k in range(n):
                xx = x0 + k * (58 if kind == "rune_slab" else 60); yy = y0 + row * 80
                c.new_path(); c.move_to(xx, yy); c.line_to(xx, yy + 60); c.stroke()
                for _ in range(rr.randint(1, 2)):
                    a = rr.choice([0, 1]); y1 = yy + rr.choice([5, 20, 35])
                    c.new_path(); c.move_to(xx, y1); c.line_to(xx + (20 if a else -20), y1 + rr.choice([-15, 15])); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT)
    elif kind == "phone":            # generic smartphone with wireless waves and an earbud (no logos)
        poly(c, [(-80, 0), (80, 0), (80, -300), (-80, -300)], (0.15, 0.15, 0.18), lw)
        poly(c, [(-66, -20), (66, -20), (66, -280), (-66, -280)], (0.35, 0.6, 0.85), 3)
        for k in range(3):
            a = 0.5 + 0.5 * math.sin(t * 4 - k)
            c.set_source_rgba(0.2, 0.45, 0.9, a); c.set_line_width(10); c.new_path(); c.arc(110, -220, 40 + k * 35, -0.7, 0.7); c.stroke()
        ellipse(c, 300, -210, 34, 40, (0.97, 0.97, 0.97), lw); poly(c, [(290, -180), (312, -180), (312, -90), (290, -90)], (0.97, 0.97, 0.97), lw * 0.8)
    elif kind == "blue_tooth":       # cartoon tooth that has gone dark blue-grey
        blob(c, [(-90, -60), (-100, -220), (-50, -260), (0, -235), (50, -260), (100, -220), (90, -60), (55, 0), (25, -60), (-25, -60), (-55, 0)], (0.42, 0.5, 0.68), lw, 0.4)
        c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(10); c.new_path(); c.arc(-30, -180, 40, math.pi, math.pi * 1.5); c.stroke()
    elif kind == "wash_basin":       # big wooden basin of murky shared wash water with floating spit bubbles
        c.new_path(); c.move_to(-230, -120); c.curve_to(-210, 10, 210, 10, 230, -120); c.close_path(); fill_stroke(c, (0.6, 0.4, 0.22), lw)
        for k in range(5): c.set_source_rgba(*INK, 0.4); c.set_line_width(3); c.new_path(); c.move_to(-160 + k * 80, -110); c.line_to(-140 + k * 70, -20); c.stroke()
        ellipse(c, 0, -120, 230, 38, (0.55, 0.62, 0.42), lw)
        for k in range(6): ellipse(c, -150 + k * 60, -122 + 4 * math.sin(t * 3 + k), 12 + (k % 3) * 4, 6, (0.8, 0.85, 0.6), 2)
    elif kind == "hair_comb_lice":   # antler comb (re-use) with tiny lice
        thing(c, "comb", 0, 0, 1.0, t, colr)
        for k in range(4): ellipse(c, -90 + k * 60, -30 - 10 * math.sin(t * 6 + k), 8, 6, INK, 0, stroke=False)
    elif kind == "cheese":           # giant round cheddar wheel with a royal crest
        c.new_path(); c.move_to(-260, -60); c.line_to(-260, -300); c.curve_to(-200, -360, 200, -360, 260, -300); c.line_to(260, -60)
        c.curve_to(200, 0, -200, 0, -260, -60); c.close_path(); fill_stroke(c, (0.96, 0.78, 0.32), lw)
        ellipse(c, 0, -300, 260, 60, (0.99, 0.86, 0.45), lw)
        for k in range(6): ellipse(c, -170 + k * 68, -300 + (k % 2) * 18, 12 + (k % 3) * 4, 6, (0.88, 0.68, 0.25), 0, stroke=False)
        ellipse(c, 0, -165, 70, 70, (0.85, 0.2, 0.2), lw)
        thing(c, "crown", 0, -150, 0.45, t)
        c.set_source_rgba(1, 1, 1, 0.3); c.set_line_width(10); c.new_path(); c.move_to(-220, -260); c.line_to(-220, -90); c.stroke()
    elif kind == "cheese_rotten":    # the same cheese gone grey-green and mouldy
        thing(c, "cheese", 0, 0, 1.0, t)
        for k in range(9): ellipse(c, -200 + (k * 53) % 400, -100 - (k * 37) % 220, 22 + k % 3 * 8, 16, (0.45, 0.6, 0.35), 3)
    elif kind == "christmas_tree":   # decorated tree with candles, star and presents
        poly(c, [(-30, 0), (30, 0), (30, -70), (-30, -70)], (0.45, 0.28, 0.15), lw)
        for k, (w, y0) in enumerate(((250, -60), (200, -230), (150, -390))):
            poly(c, [(-w, y0), (w, y0), (0, y0 - 230)], [(0.15, 0.48, 0.25), (0.18, 0.55, 0.28), (0.2, 0.6, 0.3)][k], lw)
        cols = [(0.9, 0.2, 0.2), (0.95, 0.8, 0.2), (0.3, 0.5, 0.95), (0.95, 0.55, 0.85)]
        for k in range(14):
            bx = math.sin(k * 2.3) * (180 - (k % 7) * 22); by = -100 - (k * 41) % 480
            ellipse(c, bx, by, 15, 15, cols[k % 4], 3)
        for k in range(7):
            cx2 = math.cos(k * 1.9) * (150 - k * 15); cy2 = -140 - k * 62
            poly(c, [(cx2 - 6, cy2), (cx2 + 6, cy2), (cx2 + 6, cy2 - 30), (cx2 - 6, cy2 - 30)], (0.98, 0.96, 0.88), 2)
            f = 1 + 0.2 * math.sin(t * 12 + k); ellipse(c, cx2, cy2 - 40 * f, 6, 11 * f, (1, 0.75, 0.2), 0, stroke=False)
        star(c, 0, -640, 45, (1, 0.88, 0.25))
        for k, (px, w, cc) in enumerate(((-200, 90, (0.85, 0.2, 0.25)), (160, 110, (0.25, 0.45, 0.85)))):
            poly(c, [(px - w / 2, 0), (px + w / 2, 0), (px + w / 2, -w * 0.8), (px - w / 2, -w * 0.8)], cc, lw)
            c.set_source_rgb(1, 0.85, 0.3); c.rectangle(px - 8, -w * 0.8, 16, w * 0.8); c.fill()
    elif kind == "photo_frame":      # gold oval frame holding a sepia portrait
        ellipse(c, 0, -160, 120, 160, (0.85, 0.68, 0.25), lw)
        ellipse(c, 0, -160, 95, 132, (0.86, 0.76, 0.6), 3)
        ellipse(c, 0, -195, 38, 44, (0.6, 0.45, 0.32), 0, stroke=False)
        blob(c, [(-75, -60), (-60, -130), (0, -150), (60, -130), (75, -60)], (0.45, 0.32, 0.22), 0, 0.5)
        c.set_source_rgb(0.4, 0.28, 0.18); c.new_path(); c.arc(0, -170, 30, 0, math.pi); c.fill()
    elif kind == "ring":             # gold ring with a big gem (coronation ring)
        c.set_source_rgb(*INK); c.set_line_width(46); c.new_path(); c.arc(0, -140, 110, 0, 7); c.stroke()
        c.set_source_rgb(0.95, 0.78, 0.25); c.set_line_width(34); c.new_path(); c.arc(0, -140, 110, 0, 7); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(8); c.new_path(); c.arc(0, -140, 110, math.pi * 1.1, math.pi * 1.4); c.stroke()
        poly(c, [(-55, -255), (55, -255), (35, -300), (-35, -300)], (0.25, 0.4, 0.9), lw)
        poly(c, [(-35, -300), (35, -300), (0, -330)], (0.5, 0.65, 1.0), 4)
    elif kind == "ice_bowl":         # bowl full of ice cubes and cold water
        thing(c, "bowl", 0, 0, 1.4, t, (0.6, 0.8, 0.95))
        for k in range(6):
            x0 = -90 + k * 34; y0 = -80 - (k % 2) * 22
            poly(c, [(x0 - 22, y0), (x0 + 22, y0 + 4), (x0 + 18, y0 - 38), (x0 - 20, y0 - 40)], (0.85, 0.95, 1.0), 3)
    elif kind == "black_letter":     # writing paper with a thick black mourning border
        poly(c, [(-150, 0), (150, 0), (150, -380), (-150, -380)], INK, lw)
        poly(c, [(-115, -35), (115, -35), (115, -345), (-115, -345)], (0.98, 0.96, 0.9), 0)
        for k in range(7): c.set_source_rgba(0.2, 0.2, 0.3, 0.6); c.rectangle(-90, -310 + k * 38, 170 - (k % 3) * 30, 6); c.fill()
    elif kind == "thistle":          # purple Scottish thistle
        c.set_source_rgb(0.25, 0.45, 0.2); c.set_line_width(12); c.new_path(); c.move_to(0, 0); c.line_to(0, -220); c.stroke()
        for sx in (-1, 1): blob(c, [(0, -90), (sx * 90, -140), (sx * 60, -110), (sx * 100, -90), (0, -70)], (0.3, 0.55, 0.25), 4, 0.3)
        ellipse(c, 0, -230, 45, 40, (0.35, 0.55, 0.3), lw)
        for k in range(9):
            a = math.pi * (1.1 + k * 0.1); c.set_source_rgb(0.62, 0.3, 0.72); c.set_line_width(14)
            c.new_path(); c.move_to(0, -260); c.line_to(math.cos(a) * 80, -260 + math.sin(a) * 90); c.stroke()
    elif kind == "ice_cream":        # huge chocolate ice in a glass dish with apricots
        poly(c, [(-60, 0), (60, 0), (30, -50), (-30, -50)], (0.85, 0.92, 0.98), 4)
        c.new_path(); c.move_to(-150, -60); c.curve_to(-140, -10, 140, -10, 150, -60); c.close_path(); fill_stroke(c, (0.85, 0.92, 0.98), lw)
        for k, (dx, dy, r) in enumerate(((-60, -110, 75), (60, -110, 75), (0, -190, 80))): ellipse(c, dx, dy, r, r * 0.85, (0.45, 0.26, 0.14), lw)
        for dx in (-170, 175): ellipse(c, dx, -30, 38, 34, (0.98, 0.6, 0.2), 4)
        c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(8); c.new_path(); c.arc(-20, -200, 40, math.pi, math.pi * 1.4); c.stroke()
    elif kind == "flowers":          # vase of fresh flowers
        thing(c, "jar", 0, 0, 0.8, t, (0.3, 0.45, 0.75))
        for k in range(7):
            a = -math.pi / 2 + (k - 3) * 0.28; fx_ = math.cos(a) * 170; fy_ = -110 + math.sin(a) * 170
            c.set_source_rgb(0.25, 0.5, 0.22); c.set_line_width(6); c.new_path(); c.move_to(0, -110); c.line_to(fx_, fy_); c.stroke()
            for p in range(5): ellipse(c, fx_ + math.cos(p * 1.26) * 18, fy_ + math.sin(p * 1.26) * 18, 15, 15, [(0.98, 0.95, 0.95), (0.95, 0.55, 0.65), (0.98, 0.85, 0.3)][k % 3], 3)
            ellipse(c, fx_, fy_, 10, 10, (0.95, 0.75, 0.2), 2)
    elif kind == "orb":              # golden sovereign's orb with a cross
        ellipse(c, 0, -130, 120, 120, (0.95, 0.78, 0.25), lw)
        c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.move_to(-120, -130); c.line_to(120, -130); c.stroke()
        c.new_path(); c.move_to(0, -250); c.line_to(0, -130); c.stroke()
        for k in range(5): ellipse(c, -80 + k * 40, -130, 10, 10, [(0.9, 0.2, 0.2), (0.2, 0.6, 0.3), (0.3, 0.4, 0.9)][k % 3], 2)
        poly(c, [(-12, -250), (12, -250), (12, -330), (-12, -330)], (0.95, 0.78, 0.25), 4)
        poly(c, [(-40, -300), (40, -300), (40, -278), (-40, -278)], (0.95, 0.78, 0.25), 4)
        c.set_source_rgba(1, 1, 1, 0.45); c.set_line_width(10); c.new_path(); c.arc(-30, -170, 60, math.pi, math.pi * 1.4); c.stroke()
    elif kind == "christmas_card":   # 1843-style folded Christmas card with a family toasting
        poly(c, [(-200, 0), (200, 0), (200, -280), (-200, -280)], (0.98, 0.95, 0.85), lw)
        poly(c, [(-180, -20), (180, -20), (180, -260), (-180, -260)], (0.7, 0.85, 0.65), 3)
        for k in range(3):
            ellipse(c, -80 + k * 80, -150, 26, 30, (0.98, 0.85, 0.7), 3)
            poly(c, [(-105 + k * 80, -40), (-55 + k * 80, -40), (-60 + k * 80, -120), (-100 + k * 80, -120)], [(0.8, 0.2, 0.2), (0.2, 0.4, 0.7), (0.5, 0.3, 0.6)][k], 3)
        c.set_source_rgb(0.75, 0.15, 0.15); c.select_font_face("Serif", 0, 1); c.set_font_size(30)
        c.move_to(-150, -220); c.show_text("A Merry Christmas")
    elif kind == "hair_lock":        # lock of hair tied with a ribbon
        for k in range(5):
            c.set_source_rgb(*shade((0.55, 0.35, 0.2), 0.8 + k * 0.08)); c.set_line_width(16)
            c.new_path(); c.move_to(-10 + k * 6, -40); c.curve_to(-80 + k * 25, -120, 60 - k * 10, -200, -20 + k * 12, -300); c.stroke()
        blob(c, [(-50, -150), (0, -175), (50, -150), (0, -125)], (0.2, 0.3, 0.6), 4, 0.3)
        for sx in (-1, 1): poly(c, [(0, -150), (sx * 60, -90), (sx * 40, -80)], (0.2, 0.3, 0.6), 3)
    elif kind == "dressing_gown":    # quilted dressing gown on a hanger
        c.set_source_rgb(*INK); c.set_line_width(6); c.new_path(); c.move_to(-120, -400); c.line_to(0, -440); c.line_to(120, -400); c.stroke()
        blob(c, [(-130, -400), (-200, -260), (-150, 0), (150, 0), (200, -260), (130, -400), (0, -370)], (0.35, 0.3, 0.55), lw, 0.3)
        c.set_source_rgb(0.85, 0.7, 0.3); c.set_line_width(12); c.new_path(); c.move_to(-140, -200); c.line_to(140, -200); c.stroke()
        c.set_source_rgba(0.2, 0.15, 0.3, 0.5); c.set_line_width(3)
        for k in range(5): c.new_path(); c.move_to(-120 + k * 60, -360); c.line_to(-140 + k * 70, -20); c.stroke()
    elif kind == "hand_cast":        # white plaster cast of a hand on a small cushion
        blob(c, [(-170, 0), (-180, -60), (170, -60), (180, 0)], (0.7, 0.2, 0.25), lw, 0.4)
        blob(c, [(-120, -60), (-130, -130), (-60, -150), (60, -140), (120, -110), (130, -60)], (0.95, 0.94, 0.9), lw, 0.4)
        for k in range(4): blob(c, [(-50 + k * 40, -140), (-58 + k * 40, -260 + abs(k - 1.5) * 25), (-30 + k * 40, -265 + abs(k - 1.5) * 25), (-20 + k * 40, -140)], (0.95, 0.94, 0.9), 4, 0.4)
        blob(c, [(-120, -100), (-200, -170), (-180, -190), (-100, -135)], (0.95, 0.94, 0.9), 4, 0.4)
    elif kind == "sandwiches":       # plate piled with sandwiches
        ellipse(c, 0, -15, 200, 35, (0.95, 0.95, 0.98), lw)
        for k, (dx, dy) in enumerate(((-90, -40), (0, -40), (90, -40), (-45, -95), (45, -95), (0, -150))):
            poly(c, [(dx - 55, dy), (dx + 55, dy), (dx, dy - 55)], (0.97, 0.88, 0.65), 4)
            c.set_source_rgb(0.4, 0.7, 0.3); c.rectangle(dx - 40, dy - 8, 80, 6); c.fill()
    elif kind == "bust":             # white marble bust on a plinth
        poly(c, [(-80, 0), (80, 0), (65, -200), (-65, -200)], (0.85, 0.83, 0.8), lw)
        blob(c, [(-110, -200), (-100, -290), (0, -310), (100, -290), (110, -200)], (0.95, 0.94, 0.92), lw, 0.4)
        ellipse(c, 0, -370, 60, 72, (0.95, 0.94, 0.92), lw)
        c.set_source_rgb(0.75, 0.74, 0.72); c.new_path(); c.arc(0, -350, 50, 0.2, math.pi - 0.2); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(3)
        for sx in (-22, 22): c.new_path(); c.arc(sx, -380, 7, math.pi, 2 * math.pi); c.stroke()
    elif kind == "wash_jug":         # china jug, basin, soap and a folded towel
        c.new_path(); c.move_to(-160, -60); c.curve_to(-150, 0, 150, 0, 160, -60); c.close_path(); fill_stroke(c, (0.95, 0.95, 0.98), lw)
        blob(c, [(-50, -60), (-70, -180), (-40, -260), (40, -260), (70, -180), (50, -60)], (0.95, 0.95, 0.98), lw, 0.4)
        c.set_source_rgb(0.3, 0.4, 0.75); c.set_line_width(8); c.new_path(); c.move_to(-60, -160); c.line_to(60, -160); c.stroke()
        poly(c, [(180, 0), (330, 0), (330, -60), (180, -60)], (0.98, 0.98, 0.98), 4)
        c.set_source_rgb(0.4, 0.5, 0.8); c.rectangle(180, -40, 150, 8); c.fill()
        thing(c, "steam", 0, -270, 0.8, t)
    elif kind == "diary_stack":      # tall stack of leather diaries
        for k in range(7):
            w = 220 - (k % 2) * 20; y0 = -k * 70
            poly(c, [(-w / 2, y0), (w / 2, y0), (w / 2, y0 - 66), (-w / 2, y0 - 66)], [(0.55, 0.2, 0.2), (0.2, 0.35, 0.25), (0.3, 0.25, 0.45)][k % 3], 4)
            c.set_source_rgb(0.95, 0.8, 0.3); c.rectangle(-w / 2 + 20, y0 - 40, 40, 12); c.fill()
    elif kind == "warship":          # big 19th-century sailing warship with gun ports, rocking on the waves
        c.save(); c.rotate(math.sin(t * 1.5) * 0.025); ship_model(c, 0, 0, 1.6, lw, t); c.restore()
    elif kind == "cannon":           # black field cannon on a wooden two-wheel carriage, muzzle to the right
        poly(c, [(-170, -40), (60, -40), (40, -10), (-170, -10)], (0.55, 0.36, 0.2), lw)
        c.save(); c.translate(-40, -95); c.rotate(-0.18)
        blob(c, [(-150, -38), (170, -26), (190, -30), (190, 30), (170, 26), (-150, 38), (-175, 0)], (0.2, 0.2, 0.23), lw, 0.3)
        ellipse(c, 190, 0, 10, 30, (0.08, 0.08, 0.1), 3)
        c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(8); c.new_path(); c.move_to(-120, -20); c.line_to(150, -14); c.stroke()
        c.restore()
        ellipse(c, -60, -60, 62, 62, (0.6, 0.4, 0.22), lw)
        for k in range(8):
            a = k * math.pi / 4; c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(-60, -60); c.line_to(-60 + 55 * math.cos(a), -60 + 55 * math.sin(a)); c.stroke()
        ellipse(c, -60, -60, 12, 12, (0.3, 0.3, 0.32), 3)
    elif kind == "musket":           # long musket, barrel up (also good as a held item)
        c.set_source_rgb(*INK); c.set_line_width(14); c.new_path(); c.move_to(0, -90); c.line_to(0, -420); c.stroke()
        c.set_source_rgb(0.55, 0.56, 0.6); c.set_line_width(8); c.new_path(); c.move_to(0, -92); c.line_to(0, -416); c.stroke()
        blob(c, [(-14, -200), (16, -200), (22, -60), (40, 0), (-30, 0), (-18, -60)], (0.55, 0.32, 0.16), lw, 0.3)
        poly(c, [(10, -120), (34, -128), (34, -108), (10, -104)], (0.3, 0.3, 0.32), 3)
    elif kind == "flag":             # flag on a pole; colr "us" (stars and stripes, 1859-style) or "uk" (union flag) or "hbc" (red ensign)
        kind_f = colr if isinstance(colr, str) else "us"
        c.set_source_rgb(0.4, 0.26, 0.14); c.set_line_width(12); c.new_path(); c.move_to(0, 0); c.line_to(0, -520); c.stroke()
        ellipse(c, 0, -525, 12, 12, GOLD, 3)
        w, h = 300, 190; wv = lambda x: 10 * math.sin(t * 4 + x / 50)
        c.save(); c.new_path(); c.move_to(6, -510 + wv(0))
        for k in range(11): c.line_to(6 + k * w / 10, -510 + wv(k * 30))
        for k in range(10, -1, -1): c.line_to(6 + k * w / 10, -510 + h + wv(k * 30))
        c.close_path(); c.clip()
        if kind_f == "us":
            for k in range(13): c.set_source_rgb(*((0.8, 0.12, 0.15) if k % 2 == 0 else (0.98, 0.98, 0.98))); c.rectangle(0, -520 + k * (h + 20) / 13, w + 20, (h + 20) / 13 + 1); c.fill()
            c.set_source_rgb(0.15, 0.2, 0.5); c.rectangle(0, -520, 130, 112); c.fill()
            for i in range(4):
                for j in range(3): star(c, 22 + i * 30, -490 + j * 30, 8, (1, 1, 1))
        elif kind_f == "uk":
            c.set_source_rgb(0.12, 0.2, 0.5); c.rectangle(0, -520, w + 20, h + 20); c.fill()
            for wd, cc in ((40, (1, 1, 1)), (16, (0.8, 0.12, 0.15))):
                c.set_source_rgb(*cc); c.set_line_width(wd); c.new_path(); c.move_to(6, -510); c.line_to(6 + w, -510 + h); c.move_to(6, -510 + h); c.line_to(6 + w, -510); c.stroke()
            for wd, cc in ((60, (1, 1, 1)), (34, (0.8, 0.12, 0.15))):
                c.set_source_rgb(*cc); c.set_line_width(wd); c.new_path(); c.move_to(6 + w / 2, -520); c.line_to(6 + w / 2, -510 + h + 10); c.move_to(0, -510 + h / 2); c.line_to(w + 20, -510 + h / 2); c.stroke()
        elif kind_f == "fr":
            for k, cc in enumerate(((0.12, 0.2, 0.55), (0.98, 0.98, 0.98), (0.85, 0.12, 0.15))): c.set_source_rgb(*cc); c.rectangle(k * (w + 20) / 3, -520, (w + 20) / 3 + 1, h + 20); c.fill()
        else:
            c.set_source_rgb(0.8, 0.12, 0.15); c.rectangle(0, -520, w + 20, h + 20); c.fill()
            c.set_source_rgb(0.98, 0.98, 0.98); c.select_font_face("Bebas Neue"); c.set_font_size(80); c.move_to(110, -390); c.show_text("HBC")
        c.restore()
        c.save(); c.new_path(); c.move_to(6, -510 + wv(0))
        for k in range(11): c.line_to(6 + k * w / 10, -510 + wv(k * 30))
        for k in range(10, -1, -1): c.line_to(6 + k * w / 10, -510 + h + wv(k * 30))
        c.close_path(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke(); c.restore()
    elif kind == "passport":         # green booklet passport, open, with a mummy photo and "KING (DECEASED)" line
        poly(c, [(-230, 0), (0, 15), (0, -300), (-230, -310)], (0.96, 0.93, 0.84), lw)
        poly(c, [(0, 15), (230, 0), (230, -310), (0, -300)], (0.96, 0.93, 0.84), lw)
        poly(c, [(-205, -150), (-95, -150), (-95, -280), (-205, -280)], (0.85, 0.78, 0.62), 4)
        ellipse(c, -150, -220, 34, 44, (0.72, 0.6, 0.42), 4)
        for k in range(3): c.set_source_rgba(0.45, 0.35, 0.25, 0.8); c.set_line_width(3); c.new_path(); c.move_to(-180, -240 + k * 18); c.line_to(-120, -236 + k * 18); c.stroke()
        for k in range(4): c.set_source_rgba(*INK, 0.5); c.set_line_width(4); c.new_path(); c.move_to(-200, -120 + k * 28); c.line_to(-40, -118 + k * 28); c.stroke()
        c.select_font_face("Bebas Neue"); c.set_source_rgb(*INK); c.set_font_size(46); c.move_to(30, -240); c.show_text("OCCUPATION:")
        c.set_source_rgb(0.75, 0.1, 0.1); c.set_font_size(52); c.move_to(30, -175); c.show_text("KING")
        c.set_font_size(40); c.move_to(30, -125); c.show_text("(DECEASED)")
        ellipse(c, 150, -60, 45, 45, None, 5); c.set_source_rgba(0.2, 0.3, 0.7, 0.7); c.set_line_width(5); c.new_path(); c.arc(150, -60, 45, 0, 7); c.stroke()
    elif kind == "plane":            # 1970s military transport plane, side view, nose right
        blob(c, [(-380, -120), (300, -120), (380, -90), (390, -60), (300, -30), (-340, -30), (-400, -110)], (0.62, 0.66, 0.62), lw, 0.3)
        poly(c, [(-330, -120), (-400, -260), (-350, -260), (-260, -120)], (0.58, 0.62, 0.58), lw)
        poly(c, [(-60, -100), (60, -100), (-100, 40), (-170, 40)], (0.52, 0.56, 0.52), lw)
        for k in range(8): ellipse(c, -220 + k * 60, -90, 14, 12, (0.5, 0.7, 0.9), 3)
        poly(c, [(310, -110), (360, -100), (360, -82), (310, -88)], (0.4, 0.6, 0.85), 3)
        for wx in (-80, 200): ellipse(c, wx, -5, 22, 22, (0.15, 0.15, 0.17), 4)
        for k, cc in enumerate(((0.15, 0.2, 0.55), (0.98, 0.98, 0.98), (0.8, 0.12, 0.15))): ellipse(c, -355, -190, 26 - k * 8, 26 - k * 8, cc, 3 if k == 0 else 0, stroke=(k == 0))
    elif kind == "red_carpet":       # long red carpet seen in perspective with gold edges
        poly(c, [(-120, -260), (120, -260), (330, 0), (-330, 0)], (0.78, 0.1, 0.12), lw)
        c.set_source_rgb(*GOLD); c.set_line_width(8); c.new_path(); c.move_to(-110, -255); c.line_to(-310, -6); c.move_to(110, -255); c.line_to(310, -6); c.stroke()
    elif kind == "drum":             # medieval drum (tabor) with rope lacing and sticks
        blob(c, [(-110, -30), (-110, -200), (110, -200), (110, -30)], (0.75, 0.2, 0.18), lw, 0.05)
        ellipse(c, 0, -200, 110, 30, (0.96, 0.92, 0.82), lw); ellipse(c, 0, -30, 110, 30, None, lw)
        c.set_source_rgb(0.95, 0.85, 0.55); c.set_line_width(5)
        for k in range(6): c.new_path(); c.move_to(-100 + k * 40, -185); c.line_to(-80 + k * 40, -45); c.move_to(-80 + k * 40, -185); c.line_to(-100 + k * 40, -45); c.stroke()
        for sx, a in ((-60, -0.5), (60, 0.5)):
            c.save(); c.translate(sx, -235 - 20 * abs(math.sin(t * 8 + sx))); c.rotate(a)
            c.set_source_rgb(0.55, 0.36, 0.2); c.set_line_width(10); c.new_path(); c.move_to(0, 0); c.line_to(0, -110); c.stroke(); ellipse(c, 0, -112, 12, 12, (0.95, 0.9, 0.8), 3); c.restore()
    elif kind == "fiddle":           # medieval fiddle with bow
        blob(c, [(0, 0), (-75, -40), (-60, -110), (-45, -150), (-70, -200), (-50, -260), (0, -275), (50, -260), (70, -200), (45, -150), (60, -110), (75, -40)], (0.72, 0.42, 0.18), lw, 0.4)
        poly(c, [(-14, -270), (14, -270), (12, -400), (-12, -400)], (0.3, 0.2, 0.12), lw * 0.8)
        for dx in (-20, 20): ellipse(c, dx, -170, 6, 22, INK, 0, stroke=False)
        c.save(); c.translate(0, -140); c.rotate(-0.5 + 0.15 * math.sin(t * 6))
        c.set_source_rgb(0.4, 0.26, 0.14); c.set_line_width(7); c.new_path(); c.move_to(-200, 0); c.line_to(200, 0); c.stroke(); c.restore()
        c.set_source_rgba(0.95, 0.9, 0.7, 0.9); c.set_line_width(2)
        for dx in (-8, 0, 8): c.new_path(); c.move_to(dx, -40); c.line_to(dx * 0.6, -395); c.stroke()
    elif kind == "clay_tablet":      # Mesopotamian clay tablet covered in cuneiform wedges
        blob(c, [(-110, 0), (-120, -150), (-100, -300), (100, -305), (120, -150), (110, 0)], (0.78, 0.6, 0.42), lw, 0.25)
        rr = random.Random(7)
        for row in range(9):
            for k in range(7):
                x = -85 + k * 26 + rr.uniform(-4, 4); y = -270 + row * 30
                c.set_source_rgba(0.4, 0.27, 0.16, 0.9); c.new_path(); c.move_to(x, y); c.line_to(x + 14, y + 4); c.line_to(x + 2, y + 12); c.close_path(); c.fill()
        c.set_source_rgba(1, 1, 1, 0.2); c.set_line_width(8); c.new_path(); c.move_to(-95, -280); c.line_to(-100, -40); c.stroke()
    elif kind == "copper_ingot":     # bun-shaped copper ingot; colr "bad" = dull, green, cracked low-grade copper
        bad = colr == "bad"
        cc = (0.5, 0.48, 0.32) if bad else (0.85, 0.48, 0.25)
        blob(c, [(-130, 0), (-140, -50), (-90, -100), (90, -100), (140, -50), (130, 0)], cc, lw, 0.4)
        if bad:
            for (x, y, r) in ((-60, -50, 22), (30, -70, 16), (70, -30, 20), (-10, -20, 14)): ellipse(c, x, y, r, r * 0.7, (0.35, 0.55, 0.4), 3)
            c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(-20, -100); c.line_to(0, -60); c.line_to(-15, -30); c.line_to(5, 0); c.stroke()
        else:
            c.set_source_rgba(1, 0.9, 0.7, 0.6); c.set_line_width(10); c.new_path(); c.move_to(-80, -80); c.curve_to(-40, -95, 20, -95, 60, -85); c.stroke()
    elif kind == "mold":             # fuzzy green-grey fungus patches (put "front" over a mummy or food)
        rr = random.Random(3)
        for k in range(9):
            x = rr.uniform(-120, 120); y = rr.uniform(-380, -40); r = rr.uniform(18, 40) * (1 + 0.05 * math.sin(t * 3 + k))
            ellipse(c, x, y, r, r * 0.8, (0.45, 0.6, 0.35), 3)
            for j in range(6):
                a = j * 1.05 + k; c.set_source_rgb(0.75, 0.85, 0.6); c.new_path(); c.arc(x + r * 0.6 * math.cos(a), y + r * 0.5 * math.sin(a), 5, 0, 7); c.fill()
    elif kind == "tv":               # 1970s wooden TV set with antenna; screen shows a little mummy and LIVE
        for a in (-0.5, 0.5):
            c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.move_to(0, -300); c.line_to(170 * math.sin(a), -300 - 170 * math.cos(a)); c.stroke()
        for lx in (-140, 140): poly(c, [(lx - 10, 0), (lx + 10, 0), (lx + 6, -40), (lx - 6, -40)], (0.3, 0.2, 0.12), 3)
        blob(c, [(-220, -40), (-230, -300), (230, -300), (220, -40)], (0.55, 0.36, 0.2), lw, 0.15)
        blob(c, [(-190, -70), (-195, -270), (120, -270), (115, -70)], (0.55, 0.7, 0.75), lw, 0.25)
        c.save(); c.translate(-40, -85); c.scale(0.35, 0.35); thing(c, "mummy", 0, 0, 1.0, t); c.restore()
        c.select_font_face("Bebas Neue"); c.set_font_size(44); c.set_source_rgb(0.85, 0.1, 0.1); c.move_to(-180, -230); c.show_text("LIVE")
        for k in range(2): ellipse(c, 175, -230 + k * 70, 22, 22, (0.85, 0.75, 0.5), 4)
    # ---- Roman emperors (16 Dec 2026)
    elif kind == "ostrich":          # big startled ostrich
        c.set_source_rgb(*INK); c.set_line_width(26)
        for lx in (-35, 35):
            c.new_path(); c.move_to(lx, -190); c.line_to(lx + 10, -95); c.line_to(lx, -8); c.line_to(lx + 32, -4); c.stroke()
        c.set_source_rgb(0.92, 0.68, 0.58); c.set_line_width(16)
        for lx in (-35, 35):
            c.new_path(); c.move_to(lx, -190); c.line_to(lx + 10, -95); c.line_to(lx, -8); c.line_to(lx + 32, -4); c.stroke()
        for k in range(4): blob(c, [(-100, -250 - k * 22), (-190, -300 - k * 25), (-180, -240 - k * 20)], (0.97, 0.96, 0.93), 4)
        blob(c, [(-130, -240), (-110, -340), (10, -370), (120, -320), (130, -220), (40, -165), (-80, -170)], (0.2, 0.18, 0.2), 6, 0.45)
        blob(c, [(-90, -220), (-60, -300), (40, -300), (70, -230), (0, -195)], (0.3, 0.28, 0.3), 4)
        nx = 10 * math.sin(t * 3)
        limb(c, [(95, -300), (140, -400), (125 + nx, -520), (140 + nx, -610)], [52, 40, 34, 34], (0.92, 0.68, 0.58))
        ellipse(c, 150 + nx, -635, 48, 40, (0.92, 0.7, 0.6), 5)
        for k in range(4): c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(125 + nx + k * 14, -668); c.line_to(118 + nx + k * 18, -700); c.stroke()
        poly(c, [(188 + nx, -648), (250 + nx, -628), (188 + nx, -615)], (0.95, 0.72, 0.25), 4)
        ellipse(c, 162 + nx, -645, 17, 19, (1, 1, 1), 4); ellipse(c, 166 + nx, -643, 8, 9, INK, 0, stroke=False)
    elif kind == "ostrich_head":     # comic ostrich head and neck, held up (neck wrapped in a ribbon)
        limb(c, [(0, 0), (-14, -90), (6, -190), (0, -260)], [58, 48, 42, 44], (0.92, 0.68, 0.58))
        poly(c, [(-38, 6), (38, 6), (34, -34), (-34, -34)], (0.72, 0.14, 0.18), 5); c.set_source_rgb(*GOLD); c.set_line_width(5); c.new_path(); c.move_to(-36, -14); c.line_to(36, -14); c.stroke()
        ellipse(c, 12, -300, 68, 56, (0.93, 0.71, 0.6), 6)
        for k in range(6): c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.move_to(-30 + k * 16, -345); c.line_to(-44 + k * 22, -390); c.stroke()
        poly(c, [(66, -322), (168, -296), (66, -268)], (0.95, 0.72, 0.25), 5); c.set_source_rgb(*INK); c.set_line_width(3); c.new_path(); c.move_to(70, -294); c.line_to(150, -295); c.stroke()
        c.set_source_rgb(*INK); c.set_line_width(7)
        c.new_path(); c.move_to(14, -330); c.line_to(44, -300); c.move_to(44, -330); c.line_to(14, -300); c.stroke()
    elif kind in ("laurel_sprig", "laurel_leaf"):
        c.set_source_rgb(0.35, 0.26, 0.12); c.set_line_width(8); c.new_path(); c.move_to(0, 0); c.curve_to(-10, -80, 10, -160, 0, -230); c.stroke()
        for k in range(5):
            for sx in (-1, 1):
                yy = -35 - k * 42
                blob(c, [(0, yy), (sx * 34, yy - 34), (sx * 78, yy - 38), (sx * 44, yy - 4)], (0.28, 0.55, 0.27) if (k + (sx > 0)) % 2 else (0.38, 0.65, 0.3), 4)
        blob(c, [(0, -225), (-18, -260), (0, -300), (18, -260)], (0.38, 0.65, 0.3), 4)
    elif kind == "club":             # Hercules' knobbly club
        blob(c, [(-14, 0), (-18, -90), (-46, -190), (-40, -280), (0, -305), (40, -280), (46, -190), (18, -90), (14, 0)], (0.55, 0.36, 0.2), 6, 0.45)
        for (dx, dy) in ((-24, -200), (20, -240), (4, -165), (-10, -265), (26, -185)): ellipse(c, dx, dy, 10, 8, (0.4, 0.25, 0.13), 3)
    elif kind == "wooden_sword":
        poly(c, [(-16, -60), (16, -60), (16, -270), (0, -310), (-16, -270)], (0.76, 0.55, 0.32), 5)
        poly(c, [(-46, -46), (46, -46), (46, -64), (-46, -64)], (0.55, 0.36, 0.2), 5); poly(c, [(-11, -46), (11, -46), (11, 10), (-11, 10)], (0.55, 0.36, 0.2), 5)
        c.set_source_rgba(0.4, 0.25, 0.12, 0.6); c.set_line_width(3)
        for dx in (-6, 5): c.new_path(); c.move_to(dx, -75); c.line_to(dx, -255); c.stroke()
    elif kind == "lead_plate":       # heavy lead slab
        poly(c, [(-130, 0), (130, 0), (130, -60), (-130, -60)], (0.42, 0.44, 0.5), 6)
        poly(c, [(-130, -60), (130, -60), (100, -95), (-100, -95)], (0.58, 0.6, 0.66), 6)
        c.select_font_face("Bebas Neue"); c.set_font_size(50); tw = c.text_extents("LEAD").x_advance; c.set_source_rgb(0.9, 0.9, 0.92); c.move_to(-tw / 2, -13); c.show_text("LEAD")
    elif kind == "lyre":
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for w_, cc_ in ((30, INK), (20, GOLD)):
            for sx in (-1, 1):
                c.set_source_rgb(*cc_); c.set_line_width(w_); c.new_path(); c.move_to(sx * 45, -60); c.curve_to(sx * 130, -120, sx * 60, -190, sx * 95, -270); c.stroke()
            c.new_path(); c.move_to(-88, -235); c.line_to(88, -235); c.stroke()
        blob(c, [(-75, -20), (-70, -90), (70, -90), (75, -20), (0, 0)], (0.6, 0.36, 0.18), 5, 0.4)
        c.set_source_rgb(0.98, 0.96, 0.9); c.set_line_width(3)
        for k in range(5): c.new_path(); c.move_to(-32 + k * 16, -232); c.line_to(-24 + k * 12 + 3 * math.sin(t * 20 + k), -50); c.stroke()
    elif kind == "seal":             # cute grey seal
        blob(c, [(-190, -10), (-170, -60), (-60, -110), (40, -160), (60, -230), (120, -250), (165, -210), (150, -130), (120, -20), (0, 0)], (0.5, 0.54, 0.6), 6, 0.45)
        blob(c, [(-180, -20), (-250, -70), (-230, -10), (-255, 20)], (0.45, 0.49, 0.55), 5); blob(c, [(40, -50), (10, 5), (80, 5)], (0.42, 0.46, 0.52), 5)
        ellipse(c, 98, -205, 9, 11, INK, 0, stroke=False); ellipse(c, 138, -205, 8, 10, INK, 0, stroke=False); ellipse(c, 124, -184, 12, 8, INK, 0, stroke=False)
        c.set_source_rgb(*INK); c.set_line_width(3)
        for sx in (-1, 1):
            for j in (0, 1): c.new_path(); c.move_to(124 + sx * 12, -176 + j * 6); c.line_to(124 + sx * 52, -182 + j * 16); c.stroke()
    elif kind == "sealskin":         # seal hide used as a lightning-proof blanket
        blob(c, [(-150, -20), (-175, -120), (-120, -250), (-40, -300), (40, -300), (120, -250), (175, -120), (150, -20), (60, -40), (0, 0), (-60, -40)], (0.48, 0.52, 0.58), 6, 0.4)
        for (dx, dy) in ((-80, -170), (60, -210), (10, -110), (-40, -70), (90, -110), (-20, -230)): ellipse(c, dx, dy, 15, 10, (0.36, 0.4, 0.46), 0, stroke=False)
        for sx in (-1, 1): ellipse(c, sx * 26, -272, 7, 9, INK, 0, stroke=False)
        ellipse(c, 0, -254, 11, 7, INK, 0, stroke=False)
    elif kind == "lightning":        # flashing bolt, (x, y) = lower tip
        a = 0.55 + 0.45 * abs(math.sin(t * 7))
        g = cairo.RadialGradient(0, -220, 10, 0, -220, 330); g.add_color_stop_rgba(0, 1, 1, 0.75, 0.6 * a); g.add_color_stop_rgba(1, 1, 1, 0.75, 0); c.set_source(g); c.new_path(); c.arc(0, -220, 330, 0, 7); c.fill()
        poly(c, [(0, 0), (70, -220), (15, -205), (90, -440), (-40, -440), (-80, -170), (-18, -185)], (1, 0.88, 0.25), 6)
    elif kind in ("sandal", "sandal_left", "sandal_right"):
        c.save()
        if kind == "sandal_left": c.scale(-1, 1)
        blob(c, [(-130, 0), (-140, -26), (-40, -30), (60, -30), (140, -22), (135, 0)], (0.5, 0.3, 0.16), 6, 0.35)
        c.set_source_rgb(*INK); c.set_line_width(24)
        for p_ in (((20, -26), (45, -100), (95, -26)), ((-40, -28), (0, -130), (50, -28)), ((-120, -26), (-95, -160), (-30, -28))):
            c.new_path(); c.move_to(*p_[0]); c.curve_to(p_[1][0] - 20, p_[1][1], p_[1][0] + 20, p_[1][1], *p_[2]); c.set_source_rgb(*INK); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(0.72, 0.45, 0.24); c.set_line_width(15); c.stroke()
        c.restore()
        if kind != "sandal":
            c.select_font_face("Bebas Neue"); c.set_font_size(64); tx_ = "LEFT" if kind == "sandal_left" else "RIGHT"; tw = c.text_extents(tx_).x_advance
            c.new_path(); c.move_to(-tw / 2, 66); c.text_path(tx_); c.set_source_rgb(0, 0, 0); c.set_line_width(10); c.stroke_preserve(); c.set_source_rgb(1, 0.95, 0.8); c.fill()
    elif kind == "cucumber":
        blob(c, [(-150, -40), (-120, -85), (0, -95), (120, -75), (155, -35), (110, -5), (0, -8), (-120, 0)], (0.32, 0.58, 0.26), 6, 0.45)
        c.set_source_rgba(0.7, 0.88, 0.5, 0.8); c.set_line_width(6)
        for k in range(3): c.new_path(); c.move_to(-110, -60 + k * 18); c.curve_to(-40, -78 + k * 22, 50, -74 + k * 22, 120, -50 + k * 12); c.stroke()
        c.set_source_rgb(0.3, 0.45, 0.2); c.set_line_width(10); c.new_path(); c.move_to(-146, -48); c.curve_to(-170, -60, -175, -80, -165, -95); c.stroke()
    elif kind == "cucumber_cart":    # raised cucumber bed on wheels
        poly(c, [(-220, -60), (220, -60), (205, -150), (-205, -150)], (0.6, 0.4, 0.22), 6); ellipse(c, 0, -150, 205, 20, (0.35, 0.23, 0.13), 4)
        for k in range(7):
            xx = -165 + k * 55
            c.set_source_rgb(0.25, 0.5, 0.22); c.set_line_width(7); c.new_path(); c.move_to(xx, -150); c.curve_to(xx - 20, -190, xx + 20, -210, xx, -245 - (k % 2) * 20); c.stroke()
            blob(c, [(xx - 34, -215), (xx, -250 - (k % 2) * 20), (xx + 34, -215), (xx, -190)], (0.4, 0.68, 0.32), 4)
        for k in range(4): c.save(); c.translate(-140 + k * 95, -130); c.scale(0.42, 0.42); thing(c, "cucumber", 0, 0); c.restore()
        for xx in (-130, 130):
            ellipse(c, xx, -45, 46, 46, (0.5, 0.32, 0.17), 7); ellipse(c, xx, -45, 10, 10, GOLD, 3)
            for j in range(4):
                a = j * math.pi / 4 + t * 1.2; c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(xx - 42 * math.cos(a), -45 - 42 * math.sin(a)); c.line_to(xx + 42 * math.cos(a), -45 + 42 * math.sin(a)); c.stroke()
    elif kind == "stylus":           # iron writing pen, point up (colr "fly" = fly on the tip)
        poly(c, [(-9, 0), (9, 0), (7, -200), (0, -260), (-7, -200)], (0.72, 0.74, 0.78), 5); poly(c, [(-20, 0), (20, 0), (14, 26), (-14, 26)], (0.6, 0.62, 0.68), 4)
        if colr == "fly":
            for sx in (-1, 1): ellipse(c, sx * 48, -262, 48, 26, (0.85, 0.92, 1), 4)
            ellipse(c, 0, -238, 32, 48, (0.15, 0.15, 0.18), 4); ellipse(c, 0, -296, 25, 22, (0.15, 0.15, 0.18), 4)
            c.set_source_rgb(1, 0.35, 0.3); c.set_line_width(5)
            for sx in (-12, 12): c.new_path(); c.move_to(sx - 7, -304); c.line_to(sx + 7, -290); c.move_to(sx + 7, -304); c.line_to(sx - 7, -290); c.stroke()
    elif kind == "name_slab":        # silver tombstone-shaped place card; label = name
        c.new_path(); c.move_to(-110, 0); c.line_to(-110, -210); c.arc(0, -210, 110, math.pi, 2 * math.pi); c.line_to(110, 0); c.close_path(); fill_stroke(c, (0.75, 0.77, 0.82), 7)
        c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(8); c.new_path(); c.arc(0, -210, 88, math.pi * 1.1, math.pi * 1.45); c.stroke()
        lab = colr if isinstance(colr, str) else "MARCUS"; c.select_font_face("DM Serif Display"); c.set_font_size(54); tw = c.text_extents(lab).x_advance; c.set_font_size(54 * min(1, 185 / tw)); tw = c.text_extents(lab).x_advance
        c.set_source_rgb(0.15, 0.13, 0.18); c.move_to(-tw / 2, -150); c.show_text(lab)
        c.set_line_width(6)
        for k in range(3): c.new_path(); c.move_to(-60 + k * 8, -105 + k * 28); c.line_to(60 - k * 8, -105 + k * 28); c.stroke()
    elif kind == "black_feast":      # everything black: dishes and food
        ellipse(c, 0, -14, 190, 36, (0.2, 0.19, 0.24), 6)
        for (dx, r) in ((-110, 42), (-40, 55), (45, 50), (115, 38)): ellipse(c, dx, -44, r, r * 0.75, (0.12, 0.11, 0.15), 5); c.set_source_rgba(0.7, 0.7, 0.9, 0.5); c.set_line_width(6); c.new_path(); c.arc(dx, -44, r * 0.6, math.pi * 1.1, math.pi * 1.5); c.stroke()
    elif kind == "ghost_dancer":
        a = 18 * math.sin(t * 4)
        blob(c, [(-80, 0), (-100 + a, -180), (-60 + a, -330), (0 + a, -380), (60 + a, -330), (100 + a, -180), (80, 0), (40, -30), (0, 0), (-40, -30)], (0.78, 0.82, 0.92), 6, 0.4)
        for sx in (-1, 1): ellipse(c, sx * 24 + a, -290, 13, 18, INK, 0, stroke=False); blob(c, [(sx * 75 + a, -220), (sx * 160 + a, -290 - sx * a), (sx * 150 + a, -240 - sx * a), (sx * 85 + a, -160)], (0.78, 0.82, 0.92), 5)
        ellipse(c, a, -240, 14, 20, INK, 0, stroke=False)
    elif kind == "air_cushion":      # inflated dinner cushion; colr "flat" = the air is gone
        if colr == "flat":
            blob(c, [(-170, 0), (-185, -18), (-80, -34), (0, -22), (80, -36), (185, -16), (170, 0)], (0.62, 0.2, 0.46), 6, 0.4)
            for k in range(3):
                ph = (t * 0.9 + k * 0.33) % 1; c.set_source_rgba(1, 1, 1, 0.9 * (1 - ph)); c.set_line_width(9); c.new_path(); c.arc(200 + ph * 130, -24 - k * 16, 14 + 12 * ph, 0, 5); c.stroke()
        else:
            blob(c, [(-160, 0), (-185, -60), (-150, -130), (0, -150), (150, -130), (185, -60), (160, 0)], (0.68, 0.22, 0.5), 6, 0.5)
            c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(14); c.new_path(); c.move_to(-120, -100); c.curve_to(-70, -125, -20, -128, 30, -126); c.stroke()
            for sx in (-1, 1): ellipse(c, sx * 182, -62, 14, 20, GOLD, 4)
            c.set_source_rgb(*GOLD); c.set_line_width(7); c.new_path(); c.move_to(-176, -40); c.curve_to(-60, -20, 60, -20, 176, -40); c.stroke()
    elif kind == "lion":             # friendly (but huge) lion, sitting, facing front
        blob(c, [(-120, 0), (-140, -150), (-80, -260), (80, -260), (140, -150), (120, 0)], (0.88, 0.66, 0.32), 6, 0.45)
        c.set_source_rgb(*INK); c.set_line_width(22); c.new_path(); c.move_to(120, -20); c.curve_to(230, -20, 230, -130 + 20 * math.sin(t * 3), 200, -170); c.stroke(); c.set_source_rgb(0.88, 0.66, 0.32); c.set_line_width(12); c.stroke()
        c.new_path(); c.move_to(120, -20); c.curve_to(230, -20, 230, -130 + 20 * math.sin(t * 3), 200, -170); c.stroke(); ellipse(c, 200, -180, 26, 30, (0.5, 0.28, 0.12), 5)
        for sx in (-1, 1): ellipse(c, sx * 62, -14, 52, 26, (0.93, 0.74, 0.42), 5)
        pts = []
        for k in range(16):
            a = k * math.pi / 8; r_ = 165 if k % 2 else 138; pts.append((r_ * math.cos(a), -330 + r_ * math.sin(a)))
        blob(c, pts, (0.55, 0.3, 0.13), 6, 0.6)
        for sx in (-1, 1): ellipse(c, sx * 88, -420, 30, 30, (0.88, 0.66, 0.32), 5)
        ellipse(c, 0, -330, 100, 95, (0.92, 0.71, 0.37), 5)
        for sx in (-1, 1): ellipse(c, sx * 38, -350, 17, 19, (1, 1, 1), 4); ellipse(c, sx * 38, -348, 8, 10, INK, 0, stroke=False)
        ellipse(c, 0, -295, 48, 34, (0.98, 0.9, 0.75), 4); poly(c, [(-18, -318), (18, -318), (0, -298)], (0.35, 0.18, 0.12), 4)
        c.new_path(); c.move_to(-28, -290); c.curve_to(-20, -250, 20, -250, 28, -290); c.close_path(); fill_stroke(c, (0.5, 0.1, 0.12), 4)
        for sx in (-1, 1): poly(c, [(sx * 18, -288), (sx * 10, -288), (sx * 14, -270)], (1, 1, 1), 2)
    elif kind == "spider_web":       # giant heap of cobwebs with a worried spider
        blob(c, [(-190, 0), (-170, -120), (-90, -210), (10, -240), (110, -200), (180, -110), (195, 0)], (0.86, 0.87, 0.9), 6, 0.5)
        c.set_source_rgba(0.45, 0.46, 0.52, 0.8); c.set_line_width(3)
        for k in range(9): a = math.pi * k / 8; c.new_path(); c.move_to(0, -90); c.line_to(185 * math.cos(a), -90 - 135 * math.sin(a)); c.stroke()
        for r_ in (35, 70, 105, 135): c.new_path(); c.save(); c.translate(0, -90); c.scale(1.25, 1); c.arc(0, 0, r_, math.pi, 2 * math.pi); c.restore(); c.stroke()
        sy = -250 + 12 * math.sin(t * 4); c.set_source_rgb(*INK); c.set_line_width(6)
        for sx in (-1, 1):
            for k in range(4): c.new_path(); c.move_to(60, sy); c.curve_to(60 + sx * 30, sy - 45 + k * 14, 60 + sx * 55, sy - 25 + k * 16, 60 + sx * 62, sy + 5 + k * 14); c.stroke()
        ellipse(c, 60, sy, 34, 30, (0.22, 0.18, 0.25), 4)
        for sx in (-1, 1): ellipse(c, 60 + sx * 11, sy - 4, 9, 10, (1, 1, 1), 2); ellipse(c, 60 + sx * 11, sy - 2, 4, 5, INK, 0, stroke=False)
    elif kind == "spoon":            # lottery spoon; label = the prize
        c.save(); c.translate(0, -110)
        ellipse(c, -170, 0, 95, 66, (0.88, 0.89, 0.93), 6); ellipse(c, -170, 4, 74, 46, (0.75, 0.77, 0.82), 3)
        poly(c, [(-78, -34), (230, -34), (230, 34), (-78, 34)], (0.88, 0.89, 0.93), 6)
        lab = colr if isinstance(colr, str) else "10 FLIES"; c.select_font_face("Bebas Neue"); c.set_font_size(62); tw = c.text_extents(lab).x_advance; c.set_font_size(62 * min(1, 285 / tw)); tw = c.text_extents(lab).x_advance
        c.set_source_rgb(0.3, 0.1, 0.15); c.move_to(76 - tw / 2, 22); c.show_text(lab); c.restore()
    elif kind == "wax_food":         # shiny fake fruit and roast
        ellipse(c, 0, -12, 170, 32, (0.82, 0.84, 0.88), 6)
        ellipse(c, -75, -62, 48, 46, (0.88, 0.22, 0.2), 5); ellipse(c, 80, -58, 46, 42, (0.95, 0.72, 0.25), 5); blob(c, [(-50, -30), (-45, -120), (10, -145), (55, -110), (45, -30)], (0.72, 0.42, 0.22), 5)
        for k in range(7): ellipse(c, 118 + (k % 3) * 17 - k * 3, -35 - (k // 2) * 18, 14, 14, (0.5, 0.2, 0.5), 3)
        for (dx, dy) in ((-90, -80), (66, -74), (-20, -108)): c.set_source_rgba(1, 1, 1, 0.85); c.new_path(); c.save(); c.translate(dx, dy); c.rotate(-0.6); c.scale(16, 7); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill()
        for dx in (-70, 0, 78): c.set_source_rgb(0.95, 0.93, 0.85); c.set_line_width(5); c.new_path(); c.move_to(dx, -14); c.curve_to(dx - 4, 0, dx + 4, 8, dx, 22); c.stroke()
    elif kind == "rooster":          # proud colourful rooster
        for k in range(5):
            cc_ = [(0.12, 0.32, 0.35), (0.16, 0.45, 0.4), (0.1, 0.25, 0.4), (0.5, 0.2, 0.12), (0.16, 0.4, 0.3)][k]
            blob(c, [(-70, -130), (-150 - k * 14, -260 - k * 14 + 8 * math.sin(t * 3)), (-230 + k * 12, -200 - k * 22), (-190 + k * 18, -120 - k * 12), (-90, -100)], cc_, 5)
        blob(c, [(-100, -110), (-60, -180), (40, -200), (110, -160), (100, -70), (30, -35), (-60, -50)], (0.75, 0.32, 0.12), 6, 0.45)
        blob(c, [(30, -180), (45, -290), (110, -300), (130, -180), (90, -130)], (0.95, 0.68, 0.2), 6, 0.45)
        ellipse(c, 85, -310, 46, 44, (0.95, 0.68, 0.2), 6)
        for k in range(4): ellipse(c, 52 + k * 20, -362 - (12 if k in (1, 2) else 0), 15, 21, (0.88, 0.14, 0.14), 4)
        poly(c, [(124, -325), (170, -308), (124, -294)], (0.97, 0.78, 0.2), 4); ellipse(c, 122, -272, 13, 22, (0.88, 0.14, 0.14), 4)
        ellipse(c, 98, -318, 13, 14, (1, 1, 1), 4); ellipse(c, 101, -317, 6, 7, INK, 0, stroke=False)
        blob(c, [(-60, -130), (10, -160), (60, -120), (10, -80), (-50, -85)], (0.5, 0.18, 0.1), 5)
        c.set_source_rgb(0.92, 0.65, 0.15); c.set_line_width(10)
        for lx in (-15, 35): c.new_path(); c.move_to(lx, -42); c.line_to(lx, -4); c.move_to(lx - 20, 0); c.line_to(lx, -6); c.line_to(lx + 24, 0); c.stroke()
    elif kind == "calendar":         # stone calendar whose months are all his own names
        poly(c, [(-190, 0), (190, 0), (190, -400), (-190, -400)], (0.86, 0.83, 0.76), 7); poly(c, [(-210, -400), (210, -400), (190, -440), (-190, -440)], (0.78, 0.74, 0.66), 6)
        for k, w_ in enumerate(("AMAZONIUS", "INVICTUS", "FELIX", "PIUS", "LUCIUS", "AELIUS", "AURELIUS", "COMMODUS", "AUGUSTUS", "HERCULEUS", "ROMANUS", "EXSUPERATORIUS")):
            c.select_font_face("Bebas Neue"); c.set_font_size(42); tw = c.text_extents(w_).x_advance; c.set_font_size(42 * min(1, 160 / tw)); tw = c.text_extents(w_).x_advance
            c.set_source_rgb(*((0.7, 0.12, 0.12) if w_ == "COMMODUS" else (0.22, 0.17, 0.14))); c.move_to((-95 if k < 6 else 95) - tw / 2, -340 + (k % 6) * 60); c.show_text(w_)
    elif kind == "elephant":
        for lx in (-110, -50, 50, 110): poly(c, [(lx - 30, -150), (lx + 30, -150), (lx + 28, 0), (lx - 28, 0)], (0.55, 0.57, 0.63), 5)
        blob(c, [(-190, -180), (-160, -320), (0, -370), (150, -320), (180, -190), (110, -120), (-120, -120)], (0.62, 0.64, 0.7), 6, 0.45)
        limb(c, [(250, -290), (320, -220), (315, -120), (350 + 12 * math.sin(t * 2), -60)], [80, 62, 46, 36], (0.62, 0.64, 0.7))
        ellipse(c, 205, -320, 95, 90, (0.62, 0.64, 0.7), 6); blob(c, [(130, -390), (60, -370), (50, -260), (110, -210), (165, -260)], (0.54, 0.56, 0.62), 6)
        blob(c, [(250, -255), (310, -225), (350, -250), (300, -240)], (0.97, 0.94, 0.85), 4); ellipse(c, 232, -345, 10, 12, INK, 0, stroke=False)
    elif kind == "camel":
        for lx in (-90, -50, 60, 100): poly(c, [(lx - 14, -170), (lx + 14, -170), (lx + 12, 0), (lx - 12, 0)], (0.78, 0.58, 0.34), 5)
        blob(c, [(-150, -190), (-120, -270), (-60, -360), (0, -275), (60, -350), (120, -270), (150, -190), (60, -150), (-80, -150)], (0.84, 0.64, 0.38), 6, 0.45)
        limb(c, [(125, -230), (190, -230), (205, -330), (215, -385)], [66, 52, 44, 44], (0.84, 0.64, 0.38)); blob(c, [(190, -420), (230, -440), (310, -400), (305, -365), (215, -365)], (0.84, 0.64, 0.38), 5)
        ellipse(c, 240, -410, 8, 10, INK, 0, stroke=False); c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(305, -378); c.curve_to(285, -368, 270, -372, 260, -378); c.stroke()
    elif kind == "snow_mountain":
        blob(c, [(-330, 0), (-230, -170), (-110, -270), (-20, -400), (60, -330), (170, -210), (330, 0)], (0.94, 0.97, 1.0), 6, 0.35)
        for p_ in (((-60, -300), (-110, -150)), ((40, -280), (90, -130)), ((-160, -130), (-190, -50)), ((150, -120), (190, -40))): c.set_source_rgba(0.6, 0.72, 0.88, 0.7); c.set_line_width(9); c.new_path(); c.move_to(*p_[0]); c.line_to(*p_[1]); c.stroke()
    elif kind == "petals":           # petals pouring down; (x, y) = ground, 900 wide
        rr = random.Random(7)
        for k in range(70):
            px = rr.uniform(-520, 520); sp = rr.uniform(0.25, 0.5); ph = (t * sp + rr.random()) % 1
            c.save(); c.translate(px + 25 * math.sin(t * 2 + k), -900 + ph * 900); c.rotate(t * 2 + k); ellipse(c, 0, 0, 20, 12, [(0.92, 0.35, 0.5), (0.6, 0.38, 0.8), (0.98, 0.7, 0.78)][k % 3], 2.5); c.restore()
        for k in range(34): ellipse(c, -520 + k * 32, -10 - rr.uniform(0, 30), 30, 18, [(0.92, 0.35, 0.5), (0.6, 0.38, 0.8), (0.98, 0.7, 0.78)][k % 3], 3)
    elif kind == "crowd":            # two rows of Roman spectators, clapping; colr "bored" / "shock" changes faces
        rr = random.Random(11); em = {"bored": "sad", "shock": "shock", "angry": "angry"}.get(colr, "happy")
        for row in (0, 1):
            for k in range(7 - row):
                px = -420 + k * 140 + row * 70; py = -70 - (1 - row) * 130 + 6 * math.sin(t * 5 + k * 1.7 + row); sk = [SKINS["fair"], SKINS["olive"], SKINS["tan"], SKINS["brown"]][(k + row) % 4]
                blob(c, [(px - 62, py + 130), (px - 55, py + 60), (px, py + 42), (px + 55, py + 60), (px + 62, py + 130)], [(0.95, 0.93, 0.88), (0.75, 0.35, 0.3), (0.4, 0.5, 0.7), (0.85, 0.7, 0.4)][(k * 3 + row) % 4], 5)
                ellipse(c, px, py, 48, 52, sk, 5); blob(c, [(px - 50, py - 10), (px - 40, py - 50), (px, py - 64), (px + 40, py - 50), (px + 50, py - 10), (px, py - 34)], [(0.2, 0.14, 0.1), (0.4, 0.25, 0.14), (0.7, 0.68, 0.65)][(k + row) % 3], 4)
                face(c, px, py, 48, em, False, sk, t=t, seed=k + row * 9)
                if em == "happy":
                    q = 10 * abs(math.sin(t * 9 + k))
                    for sx in (-1, 1): ellipse(c, px + sx * (9 + q), py + 72, 14, 17, sk, 4)
    elif kind == "chariot":          # racing chariot seen from the side (colr "broken" = tipped over)
        c.save()
        if colr == "broken": c.translate(0, -30); c.rotate(-0.6)
        blob(c, [(-120, -70), (-110, -190), (60, -230), (90, -70)], (0.72, 0.15, 0.18), 6, 0.25); c.set_source_rgb(*GOLD); c.set_line_width(10); c.new_path(); c.move_to(-110, -185); c.line_to(60, -224); c.stroke()
        c.set_source_rgb(0.5, 0.32, 0.17); c.set_line_width(14); c.new_path(); c.move_to(80, -90); c.line_to(250, -120); c.stroke()
        ellipse(c, -20, -62, 64, 64, None, 18); c.set_source_rgb(*GOLD); c.set_line_width(8); c.new_path(); c.arc(-20, -62, 64, 0, 7); c.stroke()
        for j in range(4): a = j * math.pi / 4 + t * 3; c.set_source_rgb(0.5, 0.32, 0.17); c.set_line_width(8); c.new_path(); c.move_to(-20 - 58 * math.cos(a), -62 - 58 * math.sin(a)); c.line_to(-20 + 58 * math.cos(a), -62 + 58 * math.sin(a)); c.stroke()
        c.restore()
    elif kind == "ten_horses":       # a ridiculous team of ten horses
        for k in range(10):
            hc_ = [(0.55, 0.33, 0.18), (0.85, 0.83, 0.8), (0.3, 0.2, 0.15), (0.7, 0.48, 0.28)][k % 4]
            c.save(); c.translate(-330 + k * 72, -140 + k * 14 - abs(math.sin(t * 8 + k)) * 14); c.scale(0.62, 0.62); thing(c, "horse", 0, 0, 1.0, t + k, hc_); c.restore()
    elif kind == "gladiator_helmet":
        blob(c, [(-95, 0), (-110, -110), (-70, -200), (0, -225), (70, -200), (110, -110), (95, 0), (0, 20)], (0.8, 0.62, 0.28), 7, 0.45)
        blob(c, [(-14, -215), (-20, -290), (10, -300), (20, -215)], (0.75, 0.15, 0.17), 5)
        for sx in (-1, 1): ellipse(c, sx * 42, -110, 24, 24, (0.12, 0.1, 0.1), 5)
        c.set_source_rgb(*INK); c.set_line_width(6); c.new_path(); c.move_to(0, -200); c.line_to(0, 10); c.stroke()
    elif kind == "pouch":            # fat money pouch; label = amount
        blob(c, [(-110, 0), (-135, -90), (-60, -175), (60, -175), (135, -90), (110, 0)], (0.62, 0.42, 0.22), 6, 0.5); blob(c, [(-55, -175), (-75, -225), (0, -205), (75, -225), (55, -175)], (0.7, 0.5, 0.28), 5)
        c.set_source_rgb(*GOLD); c.set_line_width(11); c.new_path(); c.move_to(-58, -176); c.line_to(58, -176); c.stroke()
        if isinstance(colr, str):
            c.select_font_face("Bebas Neue"); c.set_font_size(74); tw = c.text_extents(colr).x_advance; c.set_font_size(74 * min(1, 215 / tw)); tw = c.text_extents(colr).x_advance; c.new_path(); c.move_to(-tw / 2, -62); c.text_path(colr); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke_preserve(); c.set_source_rgb(1, 0.88, 0.35); c.fill()
        for (dx, dy) in ((-120, 8), (-85, 16), (110, 12), (140, 4)): ellipse(c, dx, dy, 26, 12, GOLD, 4)
    elif kind == "rome_city":        # little walled city of Rome (colr "fire" = burning)
        poly(c, [(-260, 0), (260, 0), (260, -110), (-260, -110)], (0.82, 0.7, 0.52), 6)
        for k in range(9): poly(c, [(-260 + k * 60, -110), (-225 + k * 60, -110), (-225 + k * 60, -135), (-260 + k * 60, -135)], (0.82, 0.7, 0.52), 4)
        for (bx, bw, bh) in ((-190, 100, 130), (-60, 130, 190), (90, 90, 120), (190, 90, 160)):
            poly(c, [(bx - bw / 2, -135), (bx + bw / 2, -135), (bx + bw / 2, -135 - bh), (bx - bw / 2, -135 - bh)], (0.94, 0.9, 0.82), 5); poly(c, [(bx - bw / 2 - 8, -135 - bh), (bx + bw / 2 + 8, -135 - bh), (bx, -175 - bh)], (0.76, 0.36, 0.25), 5)
            for j in (-1, 0, 1): c.set_source_rgba(*INK, 0.5); c.set_line_width(7); c.new_path(); c.move_to(bx + j * bw * 0.28, -140); c.line_to(bx + j * bw * 0.28, -125 - bh); c.stroke()
        c.new_path(); c.move_to(-35, 0); c.line_to(-35, -55); c.arc(0, -55, 35, math.pi, 0); c.line_to(35, 0); c.close_path(); fill_stroke(c, (0.28, 0.18, 0.12), 5)
        if colr == "fire":
            for k, fx_ in enumerate((-200, -70, 60, 190)): c.save(); c.translate(fx_, -230 - (k % 2) * 50); c.scale(1.1, 1.1); thing(c, "flame", 0, 0, 1.0, t + k); c.restore()
    elif kind == "handkerchief_flag":
        c.set_source_rgb(0.5, 0.32, 0.17); c.set_line_width(9); c.new_path(); c.move_to(0, 0); c.line_to(0, -200); c.stroke()
        blob(c, [(0, -200), (90, -210 + 8 * math.sin(t * 5)), (150, -185), (140, -120), (70, -135), (0, -120)], (1, 1, 1), 4)
    elif kind == "sleeper":          # person asleep in bed; colr "nero" = Nero with a lead plate on his chest
        poly(c, [(-240, 0), (240, 0), (240, -90), (-240, -90)], (0.5, 0.31, 0.17), 6)
        for lx in (-225, 225): poly(c, [(lx - 14, 30), (lx + 14, 30), (lx + 14, -150 if lx < 0 else -110), (lx - 14, -150 if lx < 0 else -110)], (0.42, 0.25, 0.13), 5)
        blob(c, [(-215, -90), (-222, -130), (-130, -140), (-90, -120), (-92, -90)], (0.97, 0.96, 0.93), 5)
        br = 4 * math.sin(t * 2)
        blob(c, [(-95, -88), (-85, -150 - br), (0, -172 - br), (120, -150), (215, -140), (232, -90)], (0.5, 0.18, 0.42) if colr == "nero" else (0.3, 0.42, 0.62), 6, 0.4)
        sk = SKINS["light"] if colr == "nero" else SKINS["tan"]
        c.save(); c.translate(-140, -158); c.rotate(-0.35)
        if colr == "nero": blob(c, [(-58, 10), (-40, 62), (0, 84), (40, 62), (58, 10), (28, 34), (0, 40), (-28, 34)], HAIRS["auburn"], 5, 0.45)
        ellipse(c, 0, 0, 56, 58, sk, 5)
        if colr == "nero": blob(c, [(-58, -5), (-50, -48), (0, -72), (50, -48), (58, -5), (30, -32), (-30, -32)], HAIRS["auburn"], 5, 0.45)
        face(c, 0, 4, 54, "worried" if colr == "nero" else "bliss", False, sk, t=1.0 if colr == "nero" else t)
        c.restore()
        if colr == "nero": c.save(); c.translate(15, -168 - br); c.scale(0.85, 0.85); thing(c, "lead_plate", 0, 0); c.restore()
        else:
            c.select_font_face("Bebas Neue")
            for k in range(3): c.set_source_rgba(1, 1, 1, 0.9); c.set_font_size(40 + k * 16); c.move_to(-90 + k * 42, -240 - k * 46 - 8 * math.sin(t * 2 + k)); c.show_text("Z")
    elif kind == "bier":             # funeral stretcher with a man only pretending to be dead (one eye open)
        c.set_source_rgb(0.45, 0.28, 0.15); c.set_line_width(16); c.new_path(); c.move_to(-330, -60); c.line_to(330, -60); c.stroke()
        poly(c, [(-235, -45), (235, -45), (235, -82), (-235, -82)], (0.6, 0.4, 0.22), 6)
        blob(c, [(-110, -82), (-95, -140), (0, -165), (130, -140), (215, -150), (232, -84)], (0.96, 0.95, 0.91), 6, 0.4)
        ellipse(c, -160, -128, 58, 55, SKINS["tan"], 6)
        c.set_source_rgb(*INK); c.set_line_width(6); c.new_path(); c.arc(-182, -138, 12, 0.2, math.pi - 0.2); c.stroke()
        if (t * 0.6) % 1 > 0.25: ellipse(c, -138, -140, 13, 15, (1, 1, 1), 4); ellipse(c, -134 + 4 * math.sin(t * 5), -139, 6, 7, INK, 0, stroke=False)
        else: c.new_path(); c.arc(-138, -138, 12, 0.2, math.pi - 0.2); c.stroke()
        c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.move_to(-178, -106); c.curve_to(-165, -100, -150, -100, -138, -108); c.stroke()
        for k in range(5): ellipse(c, -30 + k * 24, -158 + abs(k - 2) * 5, 13, 13, [(0.9, 0.4, 0.5), (0.98, 0.85, 0.4)][k % 2], 3)
    elif kind == "bee":
        fx_ = math.sin(t * 6) * 30; fy_ = math.cos(t * 5) * 20 - 60
        c.save(); c.translate(fx_, fy_); fl = 0.8 + 0.2 * math.sin(t * 40)
        for sx in (-1, 1): ellipse(c, -4 + sx * 20, -44, 22, 32 * fl, (0.88, 0.95, 1), 3)
        ellipse(c, 0, 0, 50, 34, (0.98, 0.78, 0.2), 5)
        for dx in (-20, 2, 22): c.set_source_rgb(*INK); c.set_line_width(9); c.new_path(); h_ = 34 * math.sqrt(max(0, 1 - (dx / 50) ** 2)) - 3; c.move_to(dx, -h_); c.line_to(dx, h_); c.stroke()
        poly(c, [(-50, -6), (-68, 0), (-50, 6)], INK, 2); ellipse(c, 46, -6, 22, 22, (0.98, 0.78, 0.2), 4)
        ellipse(c, 52, -10, 6, 7, INK, 0, stroke=False); c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.arc(52, 0, 8, 0.2, 2.6); c.stroke()
        for dx in (38, 54): c.new_path(); c.move_to(dx, -26); c.line_to(dx + 8, -44); c.stroke()
        c.restore()
    elif kind == "titled_book":      # closed book; label = title, "|" splits lines
        poly(c, [(-100, 0), (-100, -260), (100, -260), (100, 0)], (0.5, 0.14, 0.16), 7); poly(c, [(100, 0), (100, -260), (120, -248), (120, -8)], (0.95, 0.91, 0.8), 5)
        c.set_source_rgb(*GOLD); c.set_line_width(5); c.rectangle(-84, -244, 168, 228); c.stroke(); c.rectangle(-78, -260, 0.1, 260)
        ls = (colr if isinstance(colr, str) else "HISTORY").split("|"); c.new_path()
        for k, ln in enumerate(ls):
            c.select_font_face("Bebas Neue"); c.set_font_size(58); tw = c.text_extents(ln).x_advance; c.set_font_size(58 * min(1, 150 / tw)); tw = c.text_extents(ln).x_advance
            c.set_source_rgb(1, 0.88, 0.45); c.move_to(-tw / 2, -110 - (len(ls) - 1) * 29 + k * 58); c.show_text(ln)
    elif kind == "crossed_list":     # winners' list with NERO crossed out
        thing(c, "scroll_open", 0, 0, 1.0); poly(c, [(-118, -20), (118, -20), (118, -212), (-118, -212)], (0.96, 0.88, 0.66), 0.1)
        c.select_font_face("Bebas Neue"); c.set_font_size(40); c.set_source_rgb(*INK)
        for k, w_ in enumerate(("WINNERS", "NERO", "NERO", "NERO")):
            tw = c.text_extents(w_).x_advance; c.set_source_rgb(*INK); c.move_to(-tw / 2, -170 + k * 46); c.show_text(w_)
            if k: c.set_source_rgb(0.85, 0.1, 0.1); c.set_line_width(8); c.new_path(); c.move_to(-60, -180 + k * 46); c.line_to(60, -188 + k * 46); c.stroke()
    elif kind == "lion_skin":        # folded-out lion pelt with head
        blob(c, [(-60, -150), (-160, -130), (-110, -80), (-70, -60), (-120, 10), (-60, -5), (0, 25), (60, -5), (120, 10), (70, -60), (110, -80), (160, -130), (60, -150)], (0.9, 0.69, 0.36), 6, 0.4)
        c.save(); c.translate(0, -150); headwear(c, 0, 40, 62, "lion_hood", 5); c.restore()
    elif kind == "hand_five":        # big hand, five fingers spread
        for (a, L) in ((-1.0, 95), (-0.42, 135), (-0.08, 148), (0.25, 138), (0.6, 115)):
            for w_, cc_ in ((50, INK), (38, SKINS["fair"])):
                c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*cc_); c.set_line_width(w_); c.new_path(); c.move_to(math.sin(a) * 40, -90 - math.cos(a) * 25); c.line_to(math.sin(a) * (40 + L), -90 - math.cos(a) * (25 + L)); c.stroke()
        poly(c, [(-42, 20), (42, 20), (40, -40), (-40, -40)], SKINS["fair"], 6); ellipse(c, 0, -85, 66, 64, SKINS["fair"], 6)
        c.set_source_rgb(*SKINS["fair"]); c.new_path(); c.arc(0, -85, 60, 0, 7); c.fill(); c.set_source_rgba(*INK, 0.5); c.set_line_width(5); c.new_path(); c.arc(-10, -60, 42, math.pi * 1.2, math.pi * 1.8); c.stroke()
    elif kind == "dice":
        for (dx, dy, r_, n_) in ((-65, 0, -0.15, 5), (60, 8, 0.2, 3)):
            c.save(); c.translate(dx, dy - 55); c.rotate(r_); poly(c, [(-50, 50), (50, 50), (50, -50), (-50, -50)], (0.97, 0.94, 0.86), 6)
            for (px, py) in (((-25, -25), (25, 25), (0, 0), (25, -25), (-25, 25)) if n_ == 5 else ((-25, -25), (25, 25), (0, 0))): ellipse(c, px, py, 9, 9, INK, 0, stroke=False)
            c.restore()
    elif kind == "leopard":          # sitting leopard, facing front
        yl = (0.95, 0.76, 0.36)
        blob(c, [(-105, 0), (-120, -140), (-70, -250), (70, -250), (120, -140), (105, 0)], yl, 6, 0.45)
        for sx in (-1, 1): ellipse(c, sx * 55, -14, 46, 24, shade(yl, 1.04), 5); ellipse(c, sx * 72, -385, 28, 28, yl, 5)
        ellipse(c, 0, -315, 96, 88, yl, 6)
        for (dx, dy) in ((-70, -110), (-40, -170), (30, -130), (68, -180), (0, -80), (60, -70), (-60, -215), (10, -210), (-60, -365), (0, -385), (55, -362), (-80, -310), (80, -310), (-30, -375), (30, -372)): ellipse(c, dx, dy, 13, 11, (0.3, 0.18, 0.08), 0, stroke=False); ellipse(c, dx, dy, 5, 4, (0.8, 0.55, 0.22), 0, stroke=False)
        for sx in (-1, 1): ellipse(c, sx * 36, -328, 16, 18, (1, 1, 1), 4); ellipse(c, sx * 36, -326, 7, 10, INK, 0, stroke=False)
        ellipse(c, 0, -280, 42, 30, (0.99, 0.94, 0.82), 4); poly(c, [(-14, -300), (14, -300), (0, -284)], (0.4, 0.18, 0.15), 4); c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.arc(0, -282, 18, 0.3, math.pi - 0.3); c.stroke()
    elif kind == "purple_cloak":     # imperial cloak dropped on the ground
        blob(c, [(-190, 0), (-170, -60), (-90, -110), (-20, -80), (50, -130), (130, -80), (195, -40), (185, 5), (0, 15)], (0.5, 0.16, 0.45), 6, 0.45)
        c.set_source_rgb(*GOLD); c.set_line_width(9); c.new_path(); c.move_to(-185, -8); c.curve_to(-80, 10, 80, 12, 188, -8); c.stroke(); c.set_source_rgba(0.25, 0.05, 0.22, 0.7); c.set_line_width(6)
        for p_ in (((-90, -105), (-70, -20)), ((-15, -78), (10, -10)), ((55, -125), (70, -25))): c.new_path(); c.move_to(*p_[0]); c.line_to(*p_[1]); c.stroke()
        ellipse(c, -20, -84, 18, 18, GOLD, 4)
    elif kind == "baby":             # swaddled crying newborn
        blob(c, [(-130, -20), (-120, -90), (-20, -110), (100, -90), (150, -50), (100, -8), (-40, 0)], (0.97, 0.95, 0.88), 6, 0.45)
        c.set_source_rgba(*INK, 0.35); c.set_line_width(5)
        for k in range(4): c.new_path(); c.move_to(-40 + k * 42, -102 + k * 5); c.line_to(-65 + k * 42, -8); c.stroke()
        ellipse(c, -95, -70, 52, 50, SKINS["light"], 5); c.set_source_rgb(*INK); c.set_line_width(5)
        for sx in (-1, 1): c.new_path(); c.arc(-95 + sx * 20, -78, 10, math.pi * 1.1, math.pi * 1.9); c.stroke()
        ellipse(c, -95, -50, 15, 12 + 4 * math.sin(t * 9), (0.5, 0.1, 0.14), 4); c.new_path(); c.arc(-95, -124, 8, 0.5, 5); c.stroke()
    elif kind == "dining_table":     # long table with white cloth, filling the frame width
        poly(c, [(-620, -330), (620, -330), (660, 420), (-660, 420)], (0.96, 0.94, 0.9), lw)
        ellipse(c, 0, -330, 640, 46, (0.99, 0.98, 0.95), lw)
        c.set_source_rgba(0.6, 0.55, 0.5, 0.6); c.set_line_width(5)
        for k in range(-5, 6): c.new_path(); c.move_to(k * 112, -270); c.curve_to(k * 116 + 14, -60, k * 118 - 14, 160, k * 121, 400); c.stroke()
    elif kind == "royal_heart":      # small shrivelled embalmed heart, walnut-like, not gory
        blob(c, [(0, 0), (-62, -38), (-78, -92), (-44, -126), (0, -108), (44, -126), (78, -92), (62, -38)], (0.5, 0.27, 0.2), lw, 0.5)
        c.set_source_rgb(0.32, 0.16, 0.12); c.set_line_width(5)
        for (a, b, e, f) in ((-48, -90, -20, -50), (-12, -98, 8, -60), (40, -96, 24, -50), (-30, -40, 4, -24), (52, -62, 30, -30)):
            c.new_path(); c.move_to(a, b); c.curve_to(a + 16, b + 8, e - 14, f - 10, e, f); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.22); c.set_line_width(9); c.new_path(); c.arc(-36, -90, 24, math.pi, math.pi * 1.5); c.stroke()
    elif kind == "heart_box_empty":  # the same silver box, now empty
        poly(c, [(-150, -120), (150, -120), (170, -270), (-170, -270)], (0.8, 0.82, 0.87), lw)
        poly(c, [(-132, -134), (132, -134), (150, -255), (-150, -255)], (0.5, 0.1, 0.2), 4)
        ellipse(c, 0, -118, 155, 36, (0.3, 0.05, 0.12), lw)
        c.new_path(); c.move_to(-160, -112); c.curve_to(-120, -70, 120, -70, 160, -112); c.line_to(148, 0); c.line_to(-148, 0); c.close_path(); fill_stroke(c, (0.84, 0.86, 0.9), lw)
    elif kind == "heart_box":        # open silver box on velvet with the shrivelled heart inside
        poly(c, [(-150, -120), (150, -120), (170, -270), (-170, -270)], (0.8, 0.82, 0.87), lw)
        poly(c, [(-132, -134), (132, -134), (150, -255), (-150, -255)], (0.5, 0.1, 0.2), 4)
        ellipse(c, 0, -118, 155, 36, (0.45, 0.08, 0.18), lw)
        c.save(); c.translate(0, -92); c.scale(0.95, 0.95); thing(c, "royal_heart", 0, 0, 1.0, t); c.restore()
        c.new_path(); c.move_to(-160, -112); c.curve_to(-120, -70, 120, -70, 160, -112); c.line_to(148, 0); c.line_to(-148, 0); c.close_path(); fill_stroke(c, (0.84, 0.86, 0.9), lw)
        c.set_source_rgb(0.6, 0.63, 0.7); c.set_line_width(5)
        for k in range(-2, 3): c.new_path(); c.arc(k * 52, -40, 18, 0, 7); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(8); c.new_path(); c.move_to(-128, -84); c.line_to(-122, -18); c.stroke()
    elif kind == "mice_toast":       # two roasted mice on buttered toast on a plate
        ellipse(c, 0, -10, 190, 40, (0.95, 0.95, 0.97), lw); ellipse(c, 0, -14, 150, 28, (0.85, 0.88, 0.95), 3)
        blob(c, [(-130, -20), (-138, -62), (-60, -82), (60, -82), (138, -62), (130, -20), (0, -8)], (0.8, 0.52, 0.24), lw, 0.35)
        blob(c, [(-112, -44), (-60, -74), (60, -74), (112, -44), (0, -28)], (0.96, 0.8, 0.42), 3, 0.4)
        for mx in (-58, 52):
            c.save(); c.translate(mx, -52); c.scale(0.72, 0.72); 
            c.set_source_rgb(0.75, 0.45, 0.4); c.set_line_width(6); c.new_path(); c.move_to(-60, -20); c.curve_to(-92, 0, -86, 40, -66, 44); c.stroke()
            blob(c, [(-70, -5), (-70, -60), (0, -85), (60, -50), (86, -15), (0, 0)], (0.6, 0.38, 0.24), lw, 0.5)
            ellipse(c, 22, -80, 20, 20, (0.85, 0.55, 0.5), 4); ellipse(c, 86, -15, 7, 7, (0.3, 0.12, 0.12), 2)
            c.set_source_rgb(*INK); c.set_line_width(4)
            for q in (-1, 1): c.new_path(); c.move_to(42, -44); c.line_to(58, -44 + q * 8 + 0); c.move_to(58, -44); c.line_to(42, -44 + q * 8); c.stroke()
            c.restore()
        ellipse(c, 0, -92, 12, 8, (0.3, 0.6, 0.3), 3)
    elif kind == "mole_plate":       # whole mole served on a plate with parsley
        ellipse(c, 0, -10, 200, 42, (0.95, 0.95, 0.97), lw); ellipse(c, 0, -14, 158, 30, (0.85, 0.88, 0.95), 3)
        blob(c, [(-130, -20), (-140, -90), (-60, -140), (50, -130), (120, -80), (150, -40), (100, -18)], (0.22, 0.2, 0.24), lw, 0.5)
        blob(c, [(112, -78), (176, -62), (172, -42), (110, -38)], (0.95, 0.62, 0.66), 4, 0.5)
        for px in (20, 78): blob(c, [(px - 22, -28), (px - 10, -54), (px + 26, -46), (px + 34, -20), (px, -10)], (0.95, 0.66, 0.66), 4, 0.5)
        c.set_source_rgb(0.98, 0.98, 0.98); c.set_line_width(6); c.new_path(); c.move_to(78, -92); c.line_to(98, -76); c.move_to(98, -92); c.line_to(78, -76); c.stroke()
        for px in (-160, -140, 150): ellipse(c, px, -26, 16, 11, (0.3, 0.6, 0.3), 3)
    elif kind == "fly_plate":        # shiny bluebottle fly on a plate, legs up
        ellipse(c, 0, -10, 200, 42, (0.95, 0.95, 0.97), lw); ellipse(c, 0, -14, 158, 30, (0.85, 0.88, 0.95), 3)
        for sx in (-1, 1): blob(c, [(sx * 14, -60), (sx * 120, -120), (sx * 140, -70), (sx * 50, -30)], (0.88, 0.95, 1.0), 4, 0.5)
        ellipse(c, 0, -62, 52, 64, (0.12, 0.3, 0.62), lw); ellipse(c, -16, -84, 14, 20, (0.4, 0.62, 0.95), 0, stroke=False)
        ellipse(c, 0, -138, 40, 34, (0.1, 0.18, 0.36), lw)
        for sx in (-1, 1):
            ellipse(c, sx * 24, -146, 18, 20, (0.8, 0.16, 0.12), 4)
            c.set_source_rgb(*INK); c.set_line_width(6)
            for k in range(3): c.new_path(); c.move_to(sx * 44, -50 - k * 22); c.line_to(sx * (74 + k * 5), -72 - k * 26 + 5 * math.sin(t * 20 + k)); c.line_to(sx * (84 + k * 5), -42 - k * 26); c.stroke()
    elif kind == "hedgehog_plate":   # roast hedgehog on a silver platter
        ellipse(c, 0, -10, 190, 38, (0.86, 0.88, 0.92), lw)
        pts = []
        for k in range(15):
            a = math.pi * (1 - k / 14); r = 150 if k % 2 == 0 else 118
            pts.append((-10 + math.cos(a) * r, -18 - math.sin(a) * r * 0.95))
        poly(c, pts, (0.45, 0.29, 0.17), lw)
        c.set_source_rgb(0.85, 0.7, 0.45); c.set_line_width(5)
        for (qx, qy) in ((-90, -50), (-60, -90), (-20, -110), (20, -90), (-40, -50), (0, -60), (50, -70)): c.new_path(); c.move_to(qx, qy); c.line_to(qx - 12, qy - 26); c.stroke()
        blob(c, [(76, -18), (84, -76), (130, -78), (184, -34), (150, -14)], (0.85, 0.62, 0.42), lw, 0.5)
        ellipse(c, 184, -36, 11, 10, INK, 0, stroke=False); ellipse(c, 126, -52, 7, 7, INK, 0, stroke=False)
    elif kind == "roast_ostrich":    # giant roast bird with two long legs on a platter
        ellipse(c, 0, -10, 230, 44, (0.86, 0.88, 0.92), lw)
        for sx in (-1, 1):
            limb(c, [(sx * 80, -80), (sx * 160, -190), (sx * 200, -300)], [80, 44, 22], (0.75, 0.42, 0.18)); ellipse(c, sx * 203, -312, 20, 20, (0.97, 0.95, 0.9), 4)
        blob(c, [(-150, -30), (-160, -130), (-70, -215), (70, -215), (160, -130), (150, -30), (0, -10)], (0.82, 0.48, 0.2), lw, 0.5)
        c.set_source_rgba(1, 0.9, 0.6, 0.55); c.set_line_width(14); c.new_path(); c.arc(-40, -110, 70, math.pi, math.pi * 1.45); c.stroke()
    elif kind == "crocodile_steak":  # crocodile on a platter, grinning, with a lemon
        ellipse(c, 0, -10, 250, 40, (0.86, 0.88, 0.92), lw)
        blob(c, [(-240, -20), (-170, -70), (-60, -110), (60, -100), (110, -70), (110, -20)], (0.36, 0.5, 0.26), lw, 0.45)
        for k in range(6): poly(c, [(-150 + k * 38, -76 - min(k, 3) * 9), (-132 + k * 38, -112 - min(k, 3) * 9), (-114 + k * 38, -76 - min(k, 3) * 9)], (0.28, 0.4, 0.2), 4)
        blob(c, [(80, -90), (130, -112), (250, -70), (256, -44), (90, -44)], (0.4, 0.55, 0.28), lw, 0.35)
        blob(c, [(84, -44), (240, -40), (236, -18), (90, -16)], (0.5, 0.62, 0.36), 4, 0.35)
        for k in range(7): poly(c, [(106 + k * 20, -46), (116 + k * 20, -30), (126 + k * 20, -46)], (1, 1, 0.95), 2)
        ellipse(c, 128, -104, 17, 17, (0.98, 0.85, 0.3), 4); ellipse(c, 130, -104, 5, 11, INK, 0, stroke=False)
    elif kind == "hyena":            # spotted pet hyena sitting, big grin, collar (label = name tag)
        blob(c, [(-90, 0), (-104, -100), (-50, -180), (50, -190), (90, -90), (80, 0)], (0.76, 0.62, 0.42), lw, 0.45)
        for (qx, qy, r) in ((-60, -60, 13), (-30, -110, 15), (-70, -105, 10), (10, -60, 12), (30, -130, 12), (-10, -30, 10)): ellipse(c, qx, qy, r, r * 0.85, (0.36, 0.25, 0.16), 0, stroke=False)
        c.set_source_rgb(*INK); c.set_line_width(22); c.new_path(); c.move_to(-95, -30); c.curve_to(-150, -30, -165, -70 + math.sin(t * 6) * 10, -150, -100); c.stroke()
        for k in range(6): poly(c, [(-46 + k * 13, -190 - k * 16), (-64 + k * 13, -226 - k * 17), (-28 + k * 13, -206 - k * 16)], (0.28, 0.2, 0.14), 3)
        for ex in (8, 82): ellipse(c, ex, -312, 27, 32, (0.5, 0.37, 0.25), lw); ellipse(c, ex, -308, 14, 18, (0.85, 0.6, 0.55), 0, stroke=False)
        ellipse(c, 48, -250, 76, 68, (0.8, 0.66, 0.46), lw)
        blob(c, [(62, -262), (150, -240), (156, -200), (70, -186)], (0.32, 0.24, 0.2), 4, 0.5)
        poly(c, [(74, -212), (150, -212), (136, -190), (84, -190)], (1, 1, 0.95), 3)
        for k in range(5): c.set_source_rgb(*INK); c.set_line_width(2.5); c.new_path(); c.move_to(86 + k * 13, -212); c.line_to(86 + k * 12, -190); c.stroke()
        ellipse(c, 154, -236, 13, 11, INK, 0, stroke=False); ellipse(c, 60, -272, 10, 12, INK, 0, stroke=False); ellipse(c, 63, -276, 3, 4, (1, 1, 1), 0, stroke=False)
        c.set_source_rgb(0.75, 0.12, 0.12); c.set_line_width(17); c.new_path(); c.move_to(-14, -176); c.curve_to(20, -158, 56, -164, 82, -184); c.stroke()
        poly(c, [(-32, -160), (104, -160), (104, -104), (-32, -104)], GOLD, 4)
        c.select_font_face("Bebas Neue"); c.set_font_size(50); tx = str(colr or "BILLY"); w_ = c.text_extents(tx).x_advance; c.set_source_rgb(*INK); c.move_to(36 - w_ / 2, -114); c.show_text(tx)
    elif kind == "dino_skeleton":    # big carnivorous dinosaur skeleton on a museum stand (Megalosaurus)
        bone = (0.95, 0.9, 0.76)
        poly(c, [(-380, 0), (380, 0), (360, -34), (-360, -34)], (0.4, 0.26, 0.16), lw)
        limb(c, [(-40, -300), (-200, -290), (-330, -220), (-420, -130)], [40, 30, 18, 8], bone)
        limb(c, [(-60, -290), (80, -330), (170, -420), (220, -500)], [44, 40, 34, 30], bone)
        for k in range(6): c.set_source_rgb(*INK); c.set_line_width(20); c.new_path(); c.move_to(-30 + k * 26, -300 - k * 6); c.curve_to(-60 + k * 26, -250, -50 + k * 26, -200, -14 + k * 24, -180 - k * 5); c.stroke(); c.set_source_rgb(*bone); c.set_line_width(11); c.new_path(); c.move_to(-30 + k * 26, -300 - k * 6); c.curve_to(-60 + k * 26, -250, -50 + k * 26, -200, -14 + k * 24, -180 - k * 5); c.stroke()
        for lx in (-70, 0): limb(c, [(lx, -280), (lx + 50, -180), (lx - 10, -100), (lx + 20, -40)], [36, 28, 22, 22], bone); blob(c, [(lx, -34), (lx + 10, -54), (lx + 80, -40), (lx + 78, -32)], bone, 4, 0.3)
        limb(c, [(130, -350), (170, -300), (200, -320)], [18, 14, 10], bone)
        blob(c, [(170, -540), (230, -590), (330, -570), (410, -520), (400, -490), (210, -480)], bone, lw, 0.35)
        blob(c, [(210, -476), (390, -462), (380, -436), (220, -440)], bone, lw, 0.3)
        for k in range(8): poly(c, [(250 + k * 18, -488), (259 + k * 18, -462), (268 + k * 18, -488)], (1, 1, 1), 2.5)
        ellipse(c, 260, -545, 20, 18, INK, 0, stroke=False); ellipse(c, 340, -535, 14, 9, INK, 0, stroke=False)
    elif kind == "animal_parade":    # queue of worried animals (pig, hedgehog-ish, tortoise, rooster)
        for (nm, qx, qs) in (("rooster", -330, 0.75), ("tortoise", -110, 0.9), ("rabbit", 120, 0.8), ("goose", 330, 0.75)): thing(c, nm, qx, 0, qs, t + qx)
    elif kind == "walnut":
        ellipse(c, 0, -62, 72, 62, (0.72, 0.5, 0.28), lw)
        c.set_source_rgb(0.45, 0.28, 0.13); c.set_line_width(5); c.new_path(); c.move_to(0, -124); c.curve_to(-14, -80, 14, -40, 0, 0); c.stroke()
        for sx in (-1, 1):
            for k in range(3): c.new_path(); c.move_to(sx * (14 + k * 15), -104 + k * 10); c.curve_to(sx * (34 + k * 12), -80, sx * (10 + k * 14), -50, sx * (26 + k * 10), -22 - k * 5); c.stroke()
    elif kind == "koban":            # oval Edo gold coin (ryo)
        ellipse(c, 0, -130, 88, 130, (0.96, 0.76, 0.22), lw); ellipse(c, 0, -130, 72, 112, (0.99, 0.85, 0.38), 3)
        c.set_source_rgb(0.7, 0.48, 0.1); c.set_line_width(4)
        for k in range(8): c.new_path(); c.move_to(-46, -206 + k * 22); c.line_to(46, -206 + k * 22); c.stroke()
        for yy in (-200, -60): ellipse(c, 0, yy, 22, 18, (0.96, 0.76, 0.22), 4)
    elif kind == "koban_pile":       # little heap of gold ryo coins
        for (qx, qy, r) in ((-110, 0, 1.4), (90, 0, 1.7), (-10, -4, 1.5), (-60, -40, 1.6), (50, -44, 1.45), (0, -84, 1.55)):
            c.save(); c.translate(qx, qy - 26); ellipse(c, 0, 10, 92, 30, (0.75, 0.52, 0.12), 4); ellipse(c, 0, 0, 92, 30, (0.98, 0.8, 0.3), lw)
            c.set_source_rgb(0.7, 0.48, 0.1); c.set_line_width(3)
            for k in range(-2, 3): c.new_path(); c.move_to(k * 26, -18); c.line_to(k * 26, 18); c.stroke()
            c.restore()
    elif kind == "yoke_buckets":     # shoulder pole with two full night-soil buckets hanging (base = feet level)
        sw = math.sin(t * 5) * 10
        limb(c, [(-270, -372), (0, -392), (270, -372)], 20, (0.72, 0.52, 0.28))
        for sx in (-1, 1):
            c.set_source_rgb(*INK); c.set_line_width(6)
            for q in (-46, 46): c.new_path(); c.move_to(sx * 252, -372); c.line_to(sx * 252 + q + sw, -206); c.stroke()
            c.save(); c.translate(sx * 252 + sw, -60); c.scale(0.78, 0.78); thing(c, "bucket", 0, 0, 1.0, t, "dung"); c.restore()
    elif kind == "daikon":           # giant white radish with green leaves, standing up
        for k in range(5):
            a = -0.9 + k * 0.45; blob(c, [(-8, -290), (math.sin(a) * 90 - 24, -370 - math.cos(a) * 30), (math.sin(a) * 150, -410 - math.cos(a) * 40), (math.sin(a) * 90 + 24, -360 - math.cos(a) * 20), (8, -290)], (0.3, 0.6, 0.28), 4, 0.5)
        blob(c, [(-56, -290), (-70, -200), (-46, -80), (0, 0), (46, -80), (70, -200), (56, -290), (0, -308)], (0.98, 0.97, 0.93), lw, 0.45)
        c.set_source_rgba(0.55, 0.75, 0.4, 0.45); c.new_path(); c.save(); c.translate(0, -280); c.scale(50, 20); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill()
        c.set_source_rgba(0.6, 0.58, 0.5, 0.8); c.set_line_width(4)
        for (qx, qy) in ((-40, -200), (14, -160), (-22, -110), (30, -220)): c.new_path(); c.move_to(qx, qy); c.line_to(qx + 22, qy + 3); c.stroke()
    elif kind == "daikon_pile":      # mountain of radishes
        for row, (n, yy) in enumerate(((7, 0), (6, -90), (5, -180), (3, -265), (2, -345))):
            for k in range(n):
                qx = (k - (n - 1) / 2) * 118
                c.save(); c.translate(qx - 95, yy - 34); c.rotate(math.pi / 2 + 0.06 * ((k * 7 + row) % 3 - 1)); c.translate(0, 0); c.scale(0.62, 0.62); thing(c, "daikon", 0, 150, 1.0, t); c.restore()
    elif kind == "edo_toilet":       # small wooden outhouse with a half door and slatted window
        poly(c, [(-190, 0), (190, 0), (190, -560), (-190, -560)], (0.62, 0.45, 0.28), lw)
        c.set_source_rgba(*INK, 0.35); c.set_line_width(4)
        for k in range(1, 6): c.new_path(); c.move_to(-190 + k * 63, -555); c.line_to(-190 + k * 63, -5); c.stroke()
        poly(c, [(-110, 0), (110, 0), (110, -480), (-110, -480)], (0.16, 0.11, 0.08), lw)
        poly(c, [(-110, 0), (110, 0), (110, -230), (-110, -230)], (0.75, 0.56, 0.34), lw)
        c.set_source_rgb(*INK); c.set_line_width(4)
        for k in (-55, 0, 55): c.new_path(); c.move_to(k, -226); c.line_to(k, -4); c.stroke()
        ellipse(c, 84, -120, 9, 9, (0.3, 0.2, 0.1), 3)
        poly(c, [(-250, -550), (250, -550), (190, -660), (-190, -660)], (0.35, 0.38, 0.45), lw)
        for k in range(-4, 5): c.set_source_rgb(0.22, 0.24, 0.3); c.set_line_width(6); c.new_path(); c.move_to(k * 42, -655); c.line_to(k * 54, -554); c.stroke()
    elif kind == "pee_pot":          # small ceramic pot of yellow liquid
        blob(c, [(-60, 0), (-88, -70), (-66, -120), (66, -120), (88, -70), (60, 0)], (0.45, 0.55, 0.65), lw, 0.45)
        ellipse(c, 0, -120, 72, 18, (0.35, 0.42, 0.5), lw); ellipse(c, 0, -118, 58, 12, (0.95, 0.85, 0.3), 0, stroke=False)
        c.set_source_rgba(1, 1, 1, 0.4); c.set_line_width(8); c.new_path(); c.arc(-30, -62, 34, math.pi * 0.9, math.pi * 1.3); c.stroke()
    elif kind == "sake_barrel":      # straw-belted street barrel, open top full of yellow liquid; label on front
        poly(c, [(-130, -270), (130, -270), (112, 0), (-112, 0)], (0.82, 0.64, 0.38), lw)
        c.set_source_rgba(*INK, 0.3); c.set_line_width(4)
        for k in range(-3, 4): c.new_path(); c.move_to(k * 36, -268); c.line_to(k * 31, -4); c.stroke()
        for yy in (-236, -46): limb(c, [(-128 - yy * 0.02, yy), (0, yy + 14), (128 + yy * 0.02, yy)], 22, (0.6, 0.42, 0.2))
        ellipse(c, 0, -270, 130, 30, (0.6, 0.42, 0.2), lw); ellipse(c, 0, -268, 108, 21, (0.95, 0.85, 0.3), 0, stroke=False)
        ellipse(c, 0, -142, 66, 60, (0.97, 0.94, 0.85), 4)
        if colr: c.select_font_face("Bebas Neue"); c.set_font_size(62); w_ = c.text_extents(str(colr)).x_advance; c.set_source_rgb(0.7, 0.12, 0.12); c.move_to(-w_ / 2, -120); c.show_text(str(colr))
    elif kind == "modern_toilet":    # ordinary white flush toilet
        poly(c, [(-120, -270), (120, -270), (112, -470), (-112, -470)], (0.95, 0.97, 0.99), lw); poly(c, [(-130, -470), (130, -470), (130, -500), (-130, -500)], (0.98, 0.99, 1.0), lw)
        poly(c, [(-92, -420), (-42, -420), (-42, -404), (-92, -404)], (0.75, 0.78, 0.82), 4)
        blob(c, [(-80, 0), (-70, -90), (-150, -220), (150, -220), (70, -90), (80, 0)], (0.95, 0.97, 0.99), lw, 0.3)
        ellipse(c, 0, -226, 158, 46, (0.98, 0.99, 1.0), lw); ellipse(c, 0, -222, 116, 28, (0.5, 0.75, 0.9), 4)
        c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(5); c.new_path(); c.arc(0, -222, 40, t * 4, t * 4 + 4); c.stroke()
    elif kind == "crop_rows":        # rows of droopy thirsty seedlings (colr="green": lush crops)
        for row in range(3):
            for k in range(7):
                qx = -390 + k * 130 + row * 20; qy = row * 62
                ellipse(c, qx, qy, 52, 14, (0.42, 0.28, 0.16), 4)
                g = (0.3, 0.62, 0.28) if colr == "green" else (0.68, 0.64, 0.3)
                for sx in (-1, 1):
                    if colr == "green": blob(c, [(qx, qy - 4), (qx + sx * 18, qy - 70), (qx + sx * 48, qy - 98), (qx + sx * 36, qy - 44)], g, 4, 0.5)
                    else: blob(c, [(qx, qy - 4), (qx + sx * 12, qy - 44), (qx + sx * 46, qy - 30), (qx + sx * 24, qy - 22)], g, 3, 0.5)
    elif kind == "long_scoop":       # night-soil ladle on a long pole, held like a weapon
        limb(c, [(0, 60), (0, -210)], 18, (0.72, 0.52, 0.28))
        poly(c, [(-62, -310), (62, -310), (50, -200), (-50, -200)], (0.6, 0.42, 0.24), lw); ellipse(c, 0, -310, 62, 16, (0.4, 0.27, 0.12), 4)
    elif kind == "whip":             # leather whip cracking (held)
        limb(c, [(0, 40), (10, -70)], 22, (0.4, 0.22, 0.12))
        q = math.sin(t * 7)
        for col_, lw_ in ((INK, 15), ((0.55, 0.32, 0.16), 8)):
            c.set_source_rgb(*col_); c.set_line_width(lw_); c.set_line_cap(cairo.LINE_CAP_ROUND); c.new_path(); c.move_to(10, -70); c.curve_to(60, -260 - q * 60, 240, -260 + q * 80, 270, -70 + q * 60); c.curve_to(290, 20 + q * 60, 360, 10 + q * 90, 390, 90 + q * 60); c.stroke()
    elif kind == "whip_big":         # coiled whip for a close-up
        for rr in (120, 92, 64):
            for col_, lw_ in ((INK, 30), ((0.55, 0.32, 0.16), 20)): c.set_source_rgb(*col_); c.set_line_width(lw_); c.new_path(); c.arc(-20, -150, rr, 0, 7); c.stroke()
        for col_, lw_ in ((INK, 24), ((0.55, 0.32, 0.16), 14)): c.set_source_rgb(*col_); c.set_line_width(lw_); c.new_path(); c.move_to(-130, -200); c.curve_to(-200, -260, -120, -330, -60, -310); c.stroke()
        limb(c, [(60, -80), (170, 10)], 44, (0.36, 0.18, 0.1))
        for k in range(4): c.set_source_rgb(*GOLD); c.set_line_width(7); c.new_path(); c.move_to(62 + k * 26, -50 + k * 21); c.line_to(90 + k * 26, -84 + k * 21); c.stroke()
    elif kind == "shackles":         # iron foot-chains
        iron = (0.5, 0.52, 0.58)
        for k in range(7):
            qx = -105 + k * 35; qy = -96 + 34 * (1 - ((k - 3) / 3) ** 2)
            c.save(); c.translate(qx, qy); c.rotate(0.5 if k % 2 else -0.4); c.scale(24, 14); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(*INK); c.set_line_width(17); c.stroke_preserve(); c.set_source_rgb(*iron); c.set_line_width(9); c.stroke()
        for sx in (-1, 1):
            c.new_path(); c.arc(sx * 170, -110, 66, 0, 7); c.set_source_rgb(*INK); c.set_line_width(40); c.stroke(); c.new_path(); c.arc(sx * 170, -110, 66, 0, 7); c.set_source_rgb(*iron); c.set_line_width(29); c.stroke()
            c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(7); c.new_path(); c.arc(sx * 170, -110, 72, math.pi * 1.1, math.pi * 1.5); c.stroke()
            poly(c, [(sx * 170 - 24, -52), (sx * 170 + 24, -52), (sx * 170 + 24, -16), (sx * 170 - 24, -16)], (0.4, 0.42, 0.48), 4)
    elif kind == "branding_iron":    # glowing iron on a long handle, pointing down into the water (held: tip down)
        limb(c, [(0, -60), (0, 260)], 16, (0.4, 0.42, 0.46)); limb(c, [(0, -110), (0, -40)], 28, (0.5, 0.3, 0.16))
        g = 0.75 + 0.25 * math.sin(t * 9)
        c.set_source_rgba(1, 0.5, 0.1, 0.3); c.new_path(); c.arc(0, 290, 80, 0, 7); c.fill()
        poly(c, [(-60, 258), (60, 258), (60, 306), (-60, 306)], (1, 0.35 * g + 0.15, 0.1), lw)
    elif kind == "sea_face":         # the sea itself as a character: big wave with a face; label = scared|smug|angry
        e = colr or "angry"; sw = math.sin(t * 3) * 10
        for k, (cc, dy) in enumerate((((0.16, 0.4, 0.6), 40), ((0.25, 0.56, 0.76), 0))):
            blob(c, [(-380, 220), (-360, -60 - dy), (-250 + sw, -190 - dy), (-110, -270 - dy), (60 + sw, -330 - dy), (220 + sw, -300 - dy), (300, -200 - dy), (235, -205), (330, -60), (390, 220)], cc, 6, 0.5)
        for (qx, qy, r) in ((225, -300, 34), (270, -260, 30), (160, -328, 34), (90, -332, 28), (290, -212, 24), (20, -318, 24)): ellipse(c, qx + sw, qy, r, r * 0.85, (0.97, 0.99, 1.0), 4)
        for sx in (-1, 1):
            ellipse(c, -20 + sx * 78, -130, 46, 54 if e != "smug" else 34, (1, 1, 1), lw); ellipse(c, -8 + sx * 78, -122, 20, 24 if e != "smug" else 18, INK, 0, stroke=False); ellipse(c, -2 + sx * 78, -132, 7, 7, (1, 1, 1), 0, stroke=False)
            c.set_source_rgb(*INK); c.set_line_width(14); c.new_path()
            yi, yo = {"angry": (-180, -216), "scared": (-222, -190), "smug": (-176, -186)}.get(e, (-190, -200))
            c.move_to(-20 + sx * 36, yi); c.line_to(-20 + sx * 124, yo); c.stroke()
        if e == "scared": ellipse(c, -20, -20, 34, 42, (0.08, 0.16, 0.3), lw)
        elif e == "smug": c.new_path(); c.move_to(-110, -46); c.curve_to(-60, 20, 40, 16, 84, -60); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke()
        else: c.new_path(); c.move_to(-90, 0); c.curve_to(-50, -60, 20, -60, 56, 0); c.close_path(); fill_stroke(c, (0.08, 0.16, 0.3), lw)
        if colr == "scared":
            for (qx, qy) in ((-190, -180), (150, -190)): blob(c, [(qx, qy), (qx - 16, qy + 34), (qx, qy + 48), (qx + 16, qy + 34)], (0.8, 0.94, 1), 4, 0.5)
    elif kind == "boat_bridge":      # plank road laid over a row of ships; label "broken" = smashed
        br = colr == "broken"
        for k in range(6):
            qx = -450 + k * 180; b_ = math.sin(t * 2.4 + k) * 7; rot = ((-1) ** k) * (0.42 + 0.06 * k) if br else 0
            c.save(); c.translate(qx, b_ + (k % 3) * 34 * br); c.rotate(rot)
            blob(c, [(-84, -70), (-66, 10), (0, 26), (66, 10), (84, -70), (60, -56), (-60, -56)], (0.55, 0.34, 0.18), lw, 0.35)
            c.set_source_rgb(*GOLD); c.set_line_width(7); c.new_path(); c.move_to(-66, -32); c.curve_to(-30, -20, 30, -20, 66, -32); c.stroke()
            ellipse(c, 0, -14, 11, 11, (1, 1, 1), 3); ellipse(c, 2, -14, 4, 4, INK, 0, stroke=False)
            c.restore()
        if not br:
            poly(c, [(-620, -78), (620, -78), (620, -110), (-620, -110)], (0.8, 0.6, 0.36), lw)
            for k in range(-15, 16): c.set_source_rgb(*INK); c.set_line_width(3); c.new_path(); c.move_to(k * 40, -108); c.line_to(k * 40, -80); c.stroke()
            for sx in (-1, 1): pass
            for k in range(7):
                limb(c, [(-600 + k * 200, -108), (-600 + k * 200, -176)], 14, (0.5, 0.32, 0.18))
            c.set_source_rgb(0.88, 0.76, 0.5); c.set_line_width(9)
            for k in range(6): c.new_path(); c.move_to(-600 + k * 200, -168); c.curve_to(-540 + k * 200, -132, -460 + k * 200, -132, -400 + k * 200, -168); c.stroke()
        else:
            for k in range(7):
                c.save(); c.translate(-420 + k * 140, -120 + (k % 3) * 80 + 8 * math.sin(t * 3 + k)); c.rotate(k * 0.9 + 0.3); poly(c, [(-80, -14), (70, -14), (84, 0), (66, 14), (-80, 14)], (0.8, 0.6, 0.36), lw); c.restore()
    elif kind == "water_splash":     # blue water splash with flying drops ("splash" is red wine)
        for k in range(7):
            a = math.pi * (0.1 + k * 0.133); r = 150 + 22 * math.sin(t * 5 + k)
            blob(c, [(math.cos(a) * r, -20 - math.sin(a) * r - 18), (math.cos(a) * r - 13, -20 - math.sin(a) * r + 10), (math.cos(a) * r, -20 - math.sin(a) * r + 22), (math.cos(a) * r + 13, -20 - math.sin(a) * r + 10)], (0.82, 0.94, 1.0), 4, 0.5)
        poly(c, [(-130, -10), (-120, -90), (-76, -40), (-48, -124), (-8, -50), (28, -130), (58, -44), (112, -96), (130, -10)], (0.62, 0.85, 0.97), lw)
        ellipse(c, 0, -8, 165, 30, (0.45, 0.74, 0.92), lw); ellipse(c, 0, -10, 110, 17, (0.88, 0.97, 1.0), 0, stroke=False)
    elif kind == "gold_bowl":        # golden mixing bowl with handles
        c.new_path(); c.move_to(-120, -170); c.curve_to(-120, -40, -50, -30, -30, -24); c.line_to(-50, 0); c.line_to(50, 0); c.line_to(30, -24); c.curve_to(50, -30, 120, -40, 120, -170); c.close_path(); fill_stroke(c, GOLD, lw)
        ellipse(c, 0, -170, 120, 26, (0.75, 0.52, 0.12), lw)
        for sx in (-1, 1): c.set_source_rgb(*INK); c.set_line_width(20); c.new_path(); c.arc(sx * 122, -128, 30, -1.6 if sx > 0 else 1.5, 1.6 if sx > 0 else 4.8); c.stroke(); c.set_source_rgb(*GOLD); c.set_line_width(11); c.new_path(); c.arc(sx * 122, -128, 30, -1.6 if sx > 0 else 1.5, 1.6 if sx > 0 else 4.8); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(9); c.new_path(); c.move_to(-88, -140); c.curve_to(-84, -90, -66, -64, -50, -54); c.stroke()
    elif kind == "sea_gifts":        # golden cup, golden bowl and Persian sword dropping into a splash
        b_ = abs(math.sin(t * 2.2)) * 26
        thing(c, "gold_bowl", 0, -60 - b_, 1.0, t); c.save(); c.translate(-210, -120 - b_ * 0.6); c.rotate(-0.3); thing(c, "goblet", 0, 0, 1.2, t); c.restore()
        c.save(); c.translate(210, -60 - b_ * 0.8); c.rotate(0.35)
        poly(c, [(-14, 0), (14, 0), (14, -190), (0, -230), (-14, -190)], (0.85, 0.88, 0.93), lw); poly(c, [(-52, 10), (52, 10), (44, -14), (-44, -14)], GOLD, lw); limb(c, [(0, 10), (0, 64)], 24, (0.5, 0.15, 0.2)); ellipse(c, 0, 74, 17, 17, GOLD, 4); c.restore()
    # ---- added 17 Dec 2026: pirates
    elif kind == "pirate_ship":      # wooden pirate ship with black flags, rocking; base = waterline
        c.save(); c.rotate(math.sin(t * 1.5) * 0.03); ship_model(c, 0, 0, 1.6, lw, t)
        fy_ = -60 * 1.6 - 250 * 1.6; w_ = 8 * math.sin(t * 5)
        poly(c, [(16, fy_), (150, fy_ + 6 + w_), (146, fy_ + 92 + w_), (16, fy_ + 86)], (0.1, 0.1, 0.12), lw)
        ellipse(c, 80, fy_ + 36 + w_ * .6, 20, 18, (0.97, 0.96, 0.92), 2); poly(c, [(70, fy_ + 50 + w_ * .6), (90, fy_ + 50 + w_ * .6), (88, fy_ + 64 + w_ * .6), (72, fy_ + 64 + w_ * .6)], (0.97, 0.96, 0.92), 2)
        for sx in (-1, 1): ellipse(c, 80 + sx * 8, fy_ + 36 + w_ * .6, 5, 5, INK, 0, stroke=False)
        for mx, mh in ((-70, 200), (85, 190)): poly(c, [(mx * 1.6, -96 - mh * 1.6), (mx * 1.6 + 78, -96 - mh * 1.6 + 18 + w_), (mx * 1.6, -96 - mh * 1.6 + 46)], (0.1, 0.1, 0.12), lw * .8)
        c.restore()
    elif kind == "cocked_hat":       # proper pirate cocked hat: upturned wings, gold trim
        blob(c, [(-70, -55), (-62, -120), (0, -142), (62, -120), (70, -55)], (0.16, 0.15, 0.18), lw, 0.45)
        c.new_path(); c.move_to(-165, -105); c.curve_to(-120, -30, -50, -2, 0, 0); c.curve_to(50, -2, 120, -30, 165, -105); c.curve_to(110, -92, 60, -108, 0, -112); c.curve_to(-60, -108, -110, -92, -165, -105); c.close_path(); fill_stroke(c, (0.12, 0.11, 0.13), lw)
        c.set_source_rgb(*GOLD); c.set_line_width(7); c.new_path(); c.move_to(-150, -96); c.curve_to(-105, -82, -60, -98, 0, -101); c.curve_to(60, -98, 105, -82, 150, -96); c.stroke()
        ellipse(c, 62, -62, 15, 15, (0.95, 0.95, 0.95), 4); ellipse(c, 62, -62, 6, 6, (0.8, 0.15, 0.15), 0, stroke=False)
    elif kind == "wool_hat":         # hideous lumpy green-and-orange hat with a wilted flower
        blob(c, [(-130, -10), (-105, -120), (-40, -190), (50, -170), (112, -105), (130, -10)], (0.55, 0.6, 0.2), 6, 0.5)
        for k in range(5): c.set_source_rgb(0.85, 0.45, 0.15); c.set_line_width(14); c.new_path(); c.move_to(-105 + k * 46, -24); c.curve_to(-95 + k * 42, -90, -70 + k * 34, -110, -50 + k * 24, -150); c.stroke()
        blob(c, [(-170, 8), (-150, -38), (0, -22), (150, -38), (170, 8), (0, 24)], (0.48, 0.36, 0.2), 6, 0.5); ellipse(c, 10, -190, 30, 26, (0.75, 0.3, 0.5), 5)
        c.set_source_rgb(0.3, 0.45, 0.2); c.set_line_width(8); c.new_path(); c.move_to(80, -120); c.curve_to(120, -200, 170, -200, 175, -140); c.stroke(); ellipse(c, 176, -126, 20, 18, (0.8, 0.7, 0.3), 4)
    elif kind == "chest_empty":      # open food chest, nothing inside but a cobweb
        poly(c, [(-170, -120), (170, -120), (150, -250), (-150, -250)], (0.5, 0.3, 0.16), 7); poly(c, [(-150, -126), (150, -126), (134, -236), (-134, -236)], (0.16, 0.1, 0.07), 4)
        c.set_source_rgba(1, 1, 1, .7); c.set_line_width(4)
        for a in range(5): c.new_path(); c.move_to(-132, -234); c.line_to(-132 + 110 * math.cos(a * .39), -234 + 100 * math.sin(a * .39)); c.stroke()
        for r_ in (40, 70, 95): c.new_path(); c.arc(-132, -234, r_, 0, 1.56); c.stroke()
        poly(c, [(-175, 0), (175, 0), (175, -120), (-175, -120)], (0.6, 0.37, 0.19), 7); c.select_font_face("Bebas Neue"); c.set_font_size(84); tw = c.text_extents("FOOD").x_advance; c.set_source_rgb(0.2, 0.1, 0.05); c.move_to(-tw / 2, -30); c.show_text("FOOD")
    elif kind == "wooden_leg":       # carved peg leg with leather cup
        blob(c, [(-26, 0), (-38, -190), (38, -190), (26, 0)], (0.72, 0.5, 0.28), 6, 0.2); blob(c, [(-62, -170), (-74, -280), (74, -280), (62, -170)], (0.5, 0.3, 0.16), 6, 0.3); ellipse(c, 0, -280, 73, 18, (0.25, 0.15, 0.08), 5)
        for yy in (-250, -205): c.set_source_rgb(*GOLD); c.set_line_width(9); c.new_path(); c.move_to(-66, yy); c.line_to(66, yy); c.stroke()
    elif kind == "tally":            # driftwood board with rows of tally marks (days passing)
        poly(c, [(-150, 0), (150, -8), (145, -300), (-155, -292)], (0.72, 0.54, 0.34), 7)
        for k in range(4):
            for q in range(2):
                x0 = -130 + q * 140; y0 = -255 + k * 66; c.set_source_rgb(0.97, 0.94, 0.85); c.set_line_width(8)
                for j in range(4): c.new_path(); c.move_to(x0 + j * 24, y0); c.line_to(x0 + j * 24 + 3, y0 + 44); c.stroke()
                c.new_path(); c.move_to(x0 - 12, y0 + 38); c.line_to(x0 + 88, y0 + 6); c.stroke()
    elif kind == "flintlock":        # old pistol pointing right with a puff of smoke
        blob(c, [(-20, -30), (30, -48), (190, -52), (190, -28), (40, -18), (20, 0)], (0.5, 0.32, 0.17), 6, 0.3); poly(c, [(40, -60), (215, -60), (215, -42), (40, -42)], (0.6, 0.62, 0.67), 5); blob(c, [(-30, 34), (-30, -20), (10, -38), (36, -20), (8, 10), (-2, 40)], (0.5, 0.32, 0.17), 6, 0.4); poly(c, [(20, -60), (44, -60), (34, -88)], (0.6, 0.62, 0.67), 4)
        for k in range(3): c.set_source_rgba(0.95, 0.95, 0.92, 0.75 - k * .18); c.new_path(); c.arc(250 + k * 34, -54 - k * 16, 22 + k * 9, 0, 7); c.fill()
    elif kind == "judge_tree":       # big tree: trunk on the left, thick branch to the right, canopy above
        limb(c, [(-330, 60), (-320, -300), (-290, -640)], [130, 105, 90], (0.48, 0.32, 0.18), 7); limb(c, [(-310, -190), (-60, -215), (260, -205), (380, -230)], [80, 64, 50, 30], (0.48, 0.32, 0.18), 7)
        for k, (dx, dy, r) in enumerate(((-480, -600, 150), (-130, -690, 130), (-300, -740, 170), (90, -760, 130), (-440, -430, 100), (270, -720, 120))): blob(c, [(dx - r, dy), (dx - r * .7, dy - r * .7), (dx, dy - r * .9), (dx + r * .7, dy - r * .7), (dx + r, dy), (dx + r * .6, dy + r * .6), (dx - r * .6, dy + r * .6)], [(0.3, 0.58, 0.28), (0.36, 0.66, 0.32)][k % 2], 6, .5)
    elif kind == "leaf_clump":
        for k, (dx, dy, r) in enumerate(((-110, 0, 75), (110, 6, 78), (0, 16, 90))): blob(c, [(dx - r, dy), (dx - r * .6, dy - r * .6), (dx, dy - r * .75), (dx + r * .7, dy - r * .5), (dx + r, dy), (dx + r * .5, dy + r * .6), (dx - r * .5, dy + r * .6)], [(0.3, 0.58, 0.28), (0.36, 0.66, 0.32)][k % 2], 6, 0.5)
    elif kind == "small_ship":       # friendly merchant ship (rocking), base = waterline
        c.save(); c.rotate(math.sin(t * 1.5 + 1) * 0.03); ship_model(c, 0, 0, 1.2, lw, t); c.restore()
    elif kind == "jolly_roger":      # black skull flag on a pole
        c.set_source_rgb(*INK); c.set_line_width(19); c.new_path(); c.move_to(-170, 0); c.line_to(-170, -430); c.stroke(); c.set_source_rgb(0.5, 0.33, 0.18); c.set_line_width(11); c.new_path(); c.move_to(-170, 0); c.line_to(-170, -430); c.stroke()
        wv = lambda x: 12 * math.sin(t * 4 + x / 60)
        poly(c, [(-164 + k * 37, -425 + wv(k * 37)) for k in range(11)] + [(-164 + k * 37, -175 + wv(k * 37)) for k in range(10, -1, -1)], (0.11, 0.11, 0.13), 6)
        o = wv(180)
        for a in (-0.5, 0.5):
            c.save(); c.translate(20, -240 + o); c.rotate(a); limb(c, [(-85, 0), (85, 0)], 20, (0.97, 0.96, 0.92), 4)
            for sx in (-1, 1): ellipse(c, sx * 92, -9, 13, 12, (0.97, 0.96, 0.92), 3); ellipse(c, sx * 92, 9, 13, 12, (0.97, 0.96, 0.92), 3)
            c.restore()
        poly(c, [(-14, -270 + o), (54, -270 + o), (48, -232 + o), (-8, -232 + o)], (0.97, 0.96, 0.92), 4); ellipse(c, 20, -315 + o, 62, 55, (0.97, 0.96, 0.92), 5)
        for sx in (-1, 1): ellipse(c, 20 + sx * 25, -312 + o, 17, 18, INK, 0, stroke=False)
        poly(c, [(20, -296 + o), (12, -280 + o), (28, -280 + o)], INK, 1)
        for k in range(3): c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(5 + k * 15, -262 + o); c.line_to(5 + k * 15, -236 + o); c.stroke()
    elif kind == "hats_pile":        # heap of stolen hats
        for (dx, dy, s_, r_) in ((-130, 0, 1.0, -0.1), (120, 0, 1.0, 0.12), (0, -8, 1.1, 0), (-75, -88, 0.95, 0.15), (75, -90, 0.95, -0.12), (0, -170, 0.95, 0.06)):
            c.save(); c.translate(dx, dy + 15); c.rotate(r_); c.scale(s_, s_); thing(c, "cocked_hat", 0, 0, 1.0); c.restore()
    elif kind == "hats_floating":    # hats drifting on the waves
        for k, (dx, dy) in enumerate(((-230, -60), (0, -110), (220, -50), (-100, 20), (130, 40))):
            b_ = math.sin(t * 2.4 + k * 1.3) * 10
            c.save(); c.translate(dx, dy + b_); c.rotate(0.12 * math.sin(t * 2 + k)); thing(c, "cocked_hat", 0, 0, 0.95); c.restore()
            c.set_source_rgb(0.85, 0.95, 1.0); c.set_line_width(9); c.new_path(); c.move_to(dx - 140, dy - 12); c.curve_to(dx - 60, dy - 34, dx + 60, dy + 8, dx + 140, dy - 12); c.stroke()
    elif kind == "speech":           # speech bubble; label = words, "|" splits lines; tail bottom-left
        ls = (colr if isinstance(colr, str) else "ARRR!").split("|"); c.select_font_face("Bebas Neue"); c.set_font_size(84)
        tw = max(c.text_extents(ln).x_advance for ln in ls); w_ = tw / 2 + 48; h_ = 92 * len(ls) + 44
        poly(c, [(-w_ * .45, -60), (-w_ * .12, -60), (-w_ * .62, 14)], (1, 1, 0.98), 7)
        blob(c, [(-w_, -50), (-w_, -50 - h_), (w_, -50 - h_), (w_, -50)], (1, 1, 0.98), 7, 0.22)
        c.set_source_rgb(1, 1, 0.98); c.new_path(); c.move_to(-w_ * .43, -62); c.line_to(-w_ * .14, -62); c.line_to(-w_ * .3, -38); c.close_path(); c.fill()
        for k, ln in enumerate(ls):
            x_ = c.text_extents(ln).x_advance; c.set_source_rgb(*INK); c.move_to(-x_ / 2, -50 - h_ + 100 + k * 92); c.show_text(ln)
    elif kind in ("rum_barrel", "rum_empty"):   # barrel marked RUM; empty one lies with a last drop
        if kind == "rum_empty": c.translate(0, -115); c.rotate(math.pi / 2); c.translate(0, 130)
        blob(c, [(-95, 0), (-125, -130), (-95, -260), (95, -260), (125, -130), (95, 0)], (0.62, 0.4, 0.2), 6, 0.4)
        for k in (-50, 0, 50): c.set_source_rgba(*INK, 0.35); c.set_line_width(4); c.new_path(); c.move_to(k, -4); c.curve_to(k * 1.3, -90, k * 1.3, -170, k, -256); c.stroke()
        for yy, ww in ((-48, 112), (-212, 112)): c.set_source_rgb(*INK); c.set_line_width(24); c.new_path(); c.move_to(-ww, yy); c.line_to(ww, yy); c.stroke(); c.set_source_rgb(0.5, 0.52, 0.56); c.set_line_width(15); c.new_path(); c.move_to(-ww + 3, yy); c.line_to(ww - 3, yy); c.stroke()
        ellipse(c, 0, -258, 95, 20, (0.2, 0.12, 0.08) if kind == "rum_empty" else (0.72, 0.5, 0.28), 5)
        tx = colr if isinstance(colr, str) else "RUM"; c.select_font_face("Bebas Neue"); c.set_font_size(96); tw = c.text_extents(tx).x_advance; c.set_font_size(96 * min(1, 190 / tw)); tw = c.text_extents(tx).x_advance; c.set_source_rgb(0.16, 0.09, 0.05); c.move_to(-tw / 2, -98); c.show_text(tx)
    elif kind == "ribbon_beard":     # close-up of Blackbeard's huge beard in ribboned braids
        blob(c, [(-190, -330), (-210, -180), (-120, -90), (0, -60), (120, -90), (210, -180), (190, -330), (90, -270), (0, -300), (-90, -270)], (0.1, 0.09, 0.11), 7, 0.5)
        blob(c, [(-95, -262), (-40, -236), (0, -250), (40, -236), (95, -262), (50, -292), (0, -276), (-50, -292)], (0.17, 0.15, 0.18), 5, 0.5)
        for k in range(6):
            x_ = -165 + k * 66; y_ = -125 + (8 * (k - 2.5) ** 2) * -1.2 + 40; sw = math.sin(t * 2.5 + k) * 6
            for j in range(4): ellipse(c, x_ + sw * j / 3, y_ + j * 30, 23 - j * 2.5, 20, (0.14, 0.12, 0.15), 4)
            cc = [(0.85, 0.15, 0.2), (0.2, 0.45, 0.85), (0.95, 0.75, 0.2)][k % 3]; yb = y_ + 112
            for sd in (-1, 1): poly(c, [(x_ + sw, yb), (x_ + sw + sd * 34, yb - 20), (x_ + sw + sd * 34, yb + 20)], cc, 4)
            ellipse(c, x_ + sw, yb, 10, 10, cc, 3)
    elif kind == "fuse":             # slow-burning cannon match, coiled cord with a glowing smoking tip
        for wd, cc in ((30, INK), (20, (0.82, 0.68, 0.45))):
            c.set_source_rgb(*cc); c.set_line_width(wd); c.set_line_cap(cairo.LINE_CAP_ROUND); c.new_path(); c.move_to(-160, -10); c.curve_to(-40, 20, 190, -20, 110, -90); c.curve_to(40, -140, -110, -110, -70, -50); c.curve_to(-30, -10, 90, -100, 60, -230); c.stroke()
        ellipse(c, 60, -240, 24, 26, (1, 0.45, 0.1), 5); ellipse(c, 60, -244, 11, 13, (1, 0.9, 0.4), 0, stroke=False)
        c.save(); c.translate(60, -262); c.scale(0.6, 0.6); thing(c, "smoke", 0, 0, 1.0, t); c.restore()
    elif kind == "brimstone_pot":    # iron pot of burning yellow sulphur with choking smoke
        for k in range(5):
            ph = (t * 0.35 + k * 0.2) % 1; c.set_source_rgba(0.85, 0.8, 0.25, 0.5 * (1 - ph)); c.new_path(); c.arc(math.sin(ph * 5 + k * 2) * 60, -190 - ph * 300, 45 + ph * 95, 0, 7); c.fill()
        c.save(); c.translate(0, -135); c.scale(1.5, 1.3); thing(c, "flame", -35, 0, 0.8, t); thing(c, "flame", 35, 0, 0.8, t + 1); thing(c, "flame", 0, 0, 1.0, t + 2); c.restore()
        blob(c, [(-100, 0), (-140, -80), (-115, -150), (115, -150), (140, -80), (100, 0)], (0.22, 0.22, 0.25), 6, 0.45); ellipse(c, 0, -150, 116, 24, (0.95, 0.82, 0.2), 5)
        for k in range(4): ellipse(c, -70 + k * 46, -152 + (k % 2) * 8, 24, 12, (1, 0.9, 0.35), 3)
        c.select_font_face("Bebas Neue"); c.set_font_size(52); tw = c.text_extents("SULFUR").x_advance; c.set_source_rgb(0.95, 0.85, 0.3); c.move_to(-tw / 2, -58); c.show_text("SULFUR")
    elif kind in ("hardtack", "weevil_biscuit"):   # ship's biscuit (with wriggling weevils)
        ellipse(c, 0, -120, 170, 118, (0.8, 0.62, 0.36), 7); ellipse(c, 0, -126, 150, 100, (0.9, 0.74, 0.48), 0, stroke=False)
        for i in range(-2, 3):
            for j in range(-1, 2): ellipse(c, i * 52 + (j % 2) * 22, -124 + j * 48, 7, 6, (0.45, 0.3, 0.15), 0, stroke=False)
        if kind == "weevil_biscuit":
            for k, (dx, dy) in enumerate(((-95, -165), (20, -190), (105, -120), (-40, -90), (60, -60), (-130, -100))):
                c.save(); c.translate(dx + math.sin(t * 4 + k) * 8, dy); c.rotate(math.sin(t * 5 + k * 2) * 0.4 + k)
                for s_ in (-1, 1):
                    for j in (-12, 0, 12): c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(j, 0); c.line_to(j + 3, s_ * 24); c.stroke()
                ellipse(c, 0, 0, 25, 14, (0.3, 0.18, 0.1), 3); ellipse(c, 26, 0, 11, 10, (0.4, 0.22, 0.12), 3); c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.move_to(34, 0); c.line_to(50, 6); c.stroke(); c.restore()
    elif kind == "sea_turtle":       # big green sea turtle
        f_ = math.sin(t * 3) * 0.15
        for sx, sy, a in ((-1, -60, 0.5), (1, -60, -0.5)):
            c.save(); c.translate(sx * 110, sy); c.rotate(a * sx * sx + f_ * sx); blob(c, [(0, -25), (sx * 120, 10), (sx * 130, 45), (sx * 40, 30), (0, 20)], (0.45, 0.65, 0.4), 5, 0.5); c.restore()
        blob(c, [(130, -110), (190, -170), (245, -160), (250, -115), (200, -80), (130, -60)], (0.5, 0.7, 0.42), 6, 0.5); ellipse(c, 218, -138, 9, 11, INK, 0, stroke=False)
        c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(250, -112); c.curve_to(235, -104, 222, -106, 212, -112); c.stroke()
        blob(c, [(-170, -50), (-140, -160), (0, -220), (130, -160), (165, -50), (0, -20)], (0.36, 0.46, 0.24), 7, 0.5)
        for (dx, dy) in ((0, -150), (-75, -125), (75, -125), (-40, -75), (40, -75), (-115, -75), (112, -75)): ellipse(c, dx, dy, 30, 25, (0.55, 0.6, 0.3), 4)
    elif kind in ("leather_bag", "leather_meal"):   # empty leather satchel / strips of fried leather on a plate
        if kind == "leather_bag":
            c.set_source_rgb(*INK); c.set_line_width(26); c.new_path(); c.arc(0, -190, 105, math.pi, 0); c.stroke(); c.set_source_rgb(0.5, 0.3, 0.15); c.set_line_width(16); c.new_path(); c.arc(0, -190, 105, math.pi, 0); c.stroke()
            blob(c, [(-140, 0), (-150, -110), (-125, -205), (125, -205), (150, -110), (140, 0)], (0.62, 0.38, 0.2), 7, 0.35); blob(c, [(-128, -205), (128, -205), (110, -105), (0, -75), (-110, -105)], (0.7, 0.45, 0.24), 6, 0.35); poly(c, [(-20, -95), (20, -95), (20, -50), (-20, -50)], GOLD, 5)
            for k in range(9): c.set_source_rgb(0.9, 0.75, 0.5); c.set_line_width(4); c.new_path(); c.move_to(-120 + k * 30, -14); c.line_to(-106 + k * 30, -14); c.stroke()
        else:
            ellipse(c, 0, -40, 190, 48, (0.85, 0.86, 0.88), 7); ellipse(c, 0, -46, 145, 32, (0.95, 0.95, 0.96), 3)
            for k, (dx, dy, a) in enumerate(((-70, -58, 0.2), (60, -55, -0.25), (0, -84, 0.1), (-30, -112, -0.3), (40, -110, 0.35))):
                c.save(); c.translate(dx, dy); c.rotate(a); blob(c, [(-72, -14), (-24, -22), (30, -10), (76, -18), (70, 16), (10, 12), (-66, 18)], (0.5, 0.29, 0.14), 5, 0.5)
                for j in range(5): c.set_source_rgb(0.85, 0.7, 0.48); c.set_line_width(4); c.new_path(); c.move_to(-54 + j * 26, 8); c.line_to(-42 + j * 26, 8); c.stroke()
                c.restore()
            c.save(); c.translate(0, -130); c.scale(0.6, 0.6); thing(c, "steam", 0, 0, 1.0, t); c.restore()
    elif kind == "salmagundi":       # big mixed plate: meat, fish, eggs, fruit, vegetables
        ellipse(c, 0, -40, 240, 60, (0.62, 0.42, 0.24), 7); ellipse(c, 0, -48, 205, 42, (0.78, 0.58, 0.36), 3)
        for k in range(7): blob(c, [(-190 + k * 62 - 46, -50), (-190 + k * 62, -112 - (k % 2) * 22), (-190 + k * 62 + 46, -50)], (0.4, 0.66, 0.3), 5, 0.5)
        c.save(); c.translate(-80, -70); c.rotate(-0.15); thing(c, "fish", 0, 0, 0.75); c.restore(); thing(c, "chicken", 85, -62, 0.6) if False else None
        blob(c, [(30, -60), (40, -140), (100, -165), (160, -130), (165, -60)], (0.82, 0.5, 0.24), 6, 0.5); limb(c, [(150, -120), (205, -165)], 18, (0.97, 0.95, 0.88)); ellipse(c, 212, -172, 15, 13, (0.97, 0.95, 0.88), 4)
        for (dx, dy) in ((-150, -80), (0, -78), (10, -150)): ellipse(c, dx, dy, 30, 23, (1, 1, 1), 4); ellipse(c, dx, dy, 13, 11, (1, 0.75, 0.15), 0, stroke=False)
        for k, (dx, dy) in enumerate(((-40, -130), (-62, -112), (-22, -110), (-45, -152))): ellipse(c, dx, dy, 14, 14, (0.5, 0.2, 0.5), 3)
    elif kind == "seat_of_ease":     # ship's toilet: wooden box with holes over the sea
        poly(c, [(-210, 0), (210, 0), (210, -150), (-210, -150)], (0.6, 0.4, 0.22), 7); poly(c, [(-230, -150), (230, -150), (180, -205), (-180, -205)], (0.75, 0.54, 0.32), 7)
        for k in range(1, 4): c.set_source_rgba(*INK, 0.35); c.set_line_width(4); c.new_path(); c.move_to(-208, -k * 38); c.line_to(208, -k * 38); c.stroke()
        for sx in (-90, 90): ellipse(c, sx, -178, 56, 17, (0.12, 0.2, 0.3), 6)
    elif kind == "lead_pipe":        # flattened lead toilet tube from the wreck
        blob(c, [(-60, 0), (-50, -10), (-75, -200), (75, -200), (50, -10), (60, 0)], (0.55, 0.58, 0.62), 7, 0.15); ellipse(c, 0, -215, 130, 36, (0.66, 0.69, 0.73), 7); ellipse(c, 0, -215, 72, 18, (0.16, 0.17, 0.2), 5)
        for a in range(6): ellipse(c, math.cos(a * 1.047) * 102, -215 + math.sin(a * 1.047) * 27, 7, 5, (0.15, 0.15, 0.18), 0, stroke=False)
        c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(12); c.new_path(); c.move_to(-42, -170); c.line_to(-32, -40); c.stroke()
    elif kind == "tow_rag":          # shared rope's end with frayed brown tip
        sw = math.sin(t * 2.5) * 14
        for wd, cc in ((44, INK), (32, (0.85, 0.72, 0.48))): c.set_source_rgb(*cc); c.set_line_width(wd); c.set_line_cap(cairo.LINE_CAP_BUTT); c.new_path(); c.move_to(0, -420); c.curve_to(20, -320, -20 + sw, -240, sw, -120); c.stroke()
        for k in range(7): c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); y_ = -400 + k * 42; c.move_to(-14, y_ + 14); c.line_to(16, y_ - 8); c.stroke()
        for k in range(11):
            a = (k - 5) * 0.13
            for wd, cc in ((15, INK), (9, [(0.75, 0.58, 0.34), (0.55, 0.38, 0.2)][k % 2])): c.set_source_rgb(*cc); c.set_line_width(wd); c.set_line_cap(cairo.LINE_CAP_ROUND); c.new_path(); c.move_to(sw, -125); c.curve_to(sw + a * 60, -80, sw + a * 160, -50, sw + a * 190 + sw * .5, -6); c.stroke()
        c.set_source_rgb(*INK); c.set_line_width(44); c.new_path(); c.move_to(sw, -140); c.line_to(sw, -116); c.stroke()
    elif kind == "medicine_chest":   # open wooden chest with bottles, jars and bandage, red cross-free label
        poly(c, [(-200, -150), (200, -150), (180, -300), (-180, -300)], (0.5, 0.3, 0.16), 7); poly(c, [(-180, -160), (180, -160), (164, -285), (-164, -285)], (0.75, 0.2, 0.2), 4)
        for k, cc in enumerate(((0.35, 0.6, 0.4), (0.45, 0.35, 0.65), (0.85, 0.55, 0.2), (0.3, 0.5, 0.7), (0.8, 0.75, 0.6))):
            x_ = -140 + k * 70; blob(c, [(x_ - 28, -110), (x_ - 30, -190), (x_ - 12, -215), (x_ - 12, -240), (x_ + 12, -240), (x_ + 12, -215), (x_ + 30, -190), (x_ + 28, -110)], cc, 5, 0.3); poly(c, [(x_ - 10, -238), (x_ + 10, -238), (x_ + 8, -256), (x_ - 8, -256)], (0.75, 0.55, 0.35), 3)
        poly(c, [(-205, 0), (205, 0), (205, -150), (-205, -150)], (0.6, 0.37, 0.19), 7); poly(c, [(-130, -35), (130, -35), (130, -115), (-130, -115)], (0.96, 0.9, 0.74), 5)
        c.select_font_face("Bebas Neue"); c.set_font_size(62); tw = c.text_extents("MEDICINE").x_advance; c.set_source_rgb(*INK); c.move_to(-tw / 2, -54); c.show_text("MEDICINE")
    elif kind == "clyster":          # big metal clyster pump (syringe)
        p_ = math.sin(t * 2) * 14; c.save(); c.translate(0, -130); c.rotate(-0.28)
        poly(c, [(130, -14), (240, -7), (240, 7), (130, 14)], (0.7, 0.72, 0.76), 5); poly(c, [(-120, -55), (130, -55), (130, 55), (-120, 55)], (0.78, 0.8, 0.84), 7); poly(c, [(-230 + p_, -10), (-120, -10), (-120, 10), (-230 + p_, 10)], (0.6, 0.62, 0.66), 5)
        c.set_source_rgb(*INK); c.set_line_width(26); c.new_path(); c.arc(-262 + p_, 0, 30, 0, 7); c.stroke(); c.set_source_rgb(0.78, 0.8, 0.84); c.set_line_width(15); c.new_path(); c.arc(-262 + p_, 0, 30, 0, 7); c.stroke()
        for x_ in (-120, 130): poly(c, [(x_ - 9, -64), (x_ + 9, -64), (x_ + 9, 64), (x_ - 9, 64)], (0.6, 0.62, 0.66), 5)
        c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(13); c.new_path(); c.move_to(-95, -30); c.line_to(100, -30); c.stroke(); c.restore()
    elif kind == "silver_coins":     # pieces of eight; label = number above the heap
        rr = random.Random(5)
        for k in range(26): x_ = rr.uniform(-170, 170); ellipse(c, x_, -10 - rr.uniform(0, 1) * max(0, 110 - abs(x_) * .6), 40, 17, (0.82, 0.84, 0.88), 4)
        for (dx, dy) in ((0, -125), (-60, -95), (66, -92)): ellipse(c, dx, dy, 48, 44, (0.88, 0.9, 0.93), 5); c.select_font_face("Bebas Neue"); c.set_font_size(54); c.set_source_rgb(*INK); c.move_to(dx - 12, dy + 19); c.show_text("8")
        if isinstance(colr, str):
            c.set_font_size(130); tw = c.text_extents(colr).x_advance; c.new_path(); c.move_to(-tw / 2, -190); c.text_path(colr); c.set_source_rgb(*INK); c.set_line_width(18); c.stroke_preserve(); c.set_source_rgb(1, 0.88, 0.35); c.fill()
    elif kind == "price_list":       # parchment price list; label = "ITEM=PRICE|ITEM=PRICE", optional first row "#HEADING"
        raw = (colr if isinstance(colr, str) else "RIGHT ARM=600").split("|"); hd = raw.pop(0)[1:] if raw[0].startswith("#") else "PRICE LIST"; rows = [(r + "=").split("=")[:2] for r in raw]; h_ = 130 + 76 * len(rows)
        poly(c, [(-230, 0), (230, 0), (230, -h_), (-230, -h_)], (0.96, 0.89, 0.7), 7)
        for yy in (0, -h_): blob(c, [(-250, yy - 16), (250, yy - 16), (250, yy + 16), (-250, yy + 16)], (0.85, 0.72, 0.48), 6, 0.3)
        c.select_font_face("Bebas Neue"); c.set_font_size(66); tw = c.text_extents(hd).x_advance; c.set_source_rgb(0.65, 0.12, 0.12); c.move_to(-tw / 2, -h_ + 84); c.show_text(hd)
        for k, r in enumerate(rows): yy = -h_ + 160 + k * 76; c.set_source_rgb(*INK); c.set_font_size(58); c.move_to(-200, yy); c.show_text(r[0]); tw = c.text_extents(r[1]).x_advance; c.set_source_rgb(0.7, 0.4, 0.05); c.move_to(200 - tw, yy); c.show_text(r[1])
    elif kind == "treasure_map":     # old map with a red X and dotted route
        blob(c, [(-240, 0), (-225, -150), (-240, -310), (0, -298), (240, -310), (228, -150), (240, 0), (0, -12)], (0.94, 0.84, 0.6), 7, 0.2); blob(c, [(-150, -60), (-170, -170), (-60, -250), (90, -235), (165, -150), (120, -60), (0, -40)], (0.7, 0.78, 0.48), 5, 0.5)
        c.set_source_rgb(*INK); c.set_line_width(7); c.set_dash([14, 14]); c.new_path(); c.move_to(-130, -90); c.curve_to(-80, -200, 0, -60, 70, -150); c.stroke(); c.set_dash([])
        c.set_source_rgb(0.85, 0.1, 0.1); c.set_line_width(17); c.new_path(); c.move_to(62, -190); c.line_to(122, -130); c.move_to(122, -190); c.line_to(62, -130); c.stroke(); poly(c, [(-95, -165), (-70, -215), (-45, -165)], (0.4, 0.55, 0.3), 4)
    elif kind == "shovel":
        limb(c, [(0, -130), (0, -400)], 22, (0.62, 0.42, 0.22)); poly(c, [(-45, -400), (45, -400), (45, -424), (-45, -424)], (0.62, 0.42, 0.22), 5); blob(c, [(-60, -140), (60, -140), (55, -40), (0, 0), (-55, -40)], (0.62, 0.64, 0.68), 6, 0.35)
    elif kind == "plank":            # plank sticking out to the right over the sea
        poly(c, [(-420, -20), (300, -34), (300, -4), (-420, 14)], (0.75, 0.54, 0.32), 7)
        for k in (-200, 0, 180): c.set_source_rgba(*INK, 0.4); c.set_line_width(4); c.new_path(); c.move_to(k - 70, -8); c.line_to(k + 60, -12); c.stroke()
    elif kind == "parrot":           # green and red parrot, bobbing head
        h_ = math.sin(t * 5) * 6
        blob(c, [(-20, -40), (-50, 60), (-10, 70), (20, -30)], (0.15, 0.4, 0.8), 5, 0.4); blob(c, [(-55, -60), (-50, -190), (10, -220), (55, -150), (40, -40), (0, -10)], (0.2, 0.65, 0.3), 6, 0.5); blob(c, [(-50, -150), (-70, -50), (-25, -30), (5, -110)], (0.12, 0.5, 0.25), 5, 0.5)
        ellipse(c, 15 + h_, -215, 55, 52, (0.85, 0.2, 0.18), 6); blob(c, [(58 + h_, -240), (108 + h_, -215), (88 + h_, -170), (62 + h_, -195)], (0.95, 0.85, 0.5), 5, 0.5); ellipse(c, 30 + h_, -226, 16, 16, (1, 1, 1), 4); ellipse(c, 34 + h_, -226, 7, 8, INK, 0, stroke=False)
        for x_ in (-12, 22): c.set_source_rgb(0.35, 0.3, 0.25); c.set_line_width(9); c.new_path(); c.move_to(x_, -18); c.line_to(x_, 4); c.stroke()
    elif kind == "branch":           # big leafy branch (front layer) for someone sitting in a tree
        limb(c, [(-520, 0), (-150, -22), (200, -8), (420, 10)], [80, 66, 50, 30], (0.45, 0.3, 0.17), 6)
        for k, (dx, dy, r) in enumerate(((-390, -20, 85), (-240, 45, 72), (240, 25, 92), (370, -20, 80), (60, 66, 58), (-90, 62, 54))): blob(c, [(dx - r, dy), (dx - r * .6, dy - r * .7), (dx, dy - r * .85), (dx + r * .7, dy - r * .6), (dx + r, dy), (dx + r * .5, dy + r * .6), (dx - r * .5, dy + r * .6)], [(0.3, 0.58, 0.28), (0.36, 0.66, 0.32)][k % 2], 6, 0.5)
    elif kind == "crowbar":
        for wd, cc in ((34, INK), (22, (0.45, 0.47, 0.52))): c.set_source_rgb(*cc); c.set_line_width(wd); c.set_line_cap(cairo.LINE_CAP_ROUND); c.new_path(); c.move_to(0, 60); c.line_to(0, -230); c.curve_to(0, -290, 60, -290, 62, -240); c.stroke()
    elif kind == "film_camera":      # 1950 film camera on tripod
        for dx in (-110, 0, 110): limb(c, [(0, -210), (dx, 0)], 18, (0.5, 0.35, 0.2))
        poly(c, [(-110, -210), (110, -210), (110, -340), (-110, -340)], (0.2, 0.22, 0.26), 7); poly(c, [(110, -300), (190, -325), (190, -225), (110, -250)], (0.35, 0.37, 0.42), 6)
        for dx in (-55, 55):
            ellipse(c, dx, -395, 58, 58, (0.28, 0.3, 0.35), 7)
            for k in range(3): a = t * 3 + k * 2.1; ellipse(c, dx + math.cos(a) * 30, -395 + math.sin(a) * 30, 12, 12, (0.7, 0.72, 0.76), 3)
    elif kind == "paper_scraps":     # tiny torn fragments of a printed page, one reads HILO
        for k, (dx, dy, a, r) in enumerate(((0, -130, 0.05, 1.7), (-170, -60, -0.3, .9), (165, -70, 0.25, .95), (-120, -215, 0.35, .8), (130, -230, -0.2, .85), (-30, -20, 0.1, .7), (235, -170, 0.5, .6), (-235, -150, 0.2, .65))):
            c.save(); c.translate(dx, dy); c.rotate(a); c.scale(r, r); blob(c, [(-62, 30), (-70, -12), (-40, -44), (18, -36), (66, -40), (58, 10), (66, 38), (0, 32)], (0.82, 0.7, 0.5), 5, 0.25)
            if k: 
                for j in range(3): c.set_source_rgba(*INK, 0.6); c.set_line_width(5); c.new_path(); c.move_to(-42, -18 + j * 17); c.line_to(38 - j * 10, -18 + j * 17); c.stroke()
            else: c.select_font_face("DM Serif Display", cairo.FONT_SLANT_ITALIC); c.set_font_size(46); tw = c.text_extents("Hilo").x_advance; c.set_source_rgb(*INK); c.move_to(-tw / 2, 14); c.show_text("Hilo")
            c.restore()
    elif kind == "hammock":          # sailor's hammock slung between two posts
        for sx in (-230, 230): limb(c, [(sx, 0), (sx, -330)], 26, (0.42, 0.28, 0.16))
        sw = math.sin(t * 2) * 10; blob(c, [(-225, -260), (-120, -150 + sw), (0, -110 + sw), (120, -150 + sw), (225, -260), (110, -60 + sw), (0, -35 + sw), (-110, -60 + sw)], (0.88, 0.82, 0.66), 6, 0.5)
    elif kind == "snuffed_candle":   # candle just blown out
        poly(c, [(-34, -20), (34, -20), (34, -190), (-34, -190)], (0.96, 0.93, 0.82), 6); ellipse(c, 0, -14, 85, 20, (0.8, 0.62, 0.25), 6); c.set_source_rgb(*INK); c.set_line_width(8); c.new_path(); c.move_to(0, -190); c.line_to(5, -222); c.stroke()
        c.save(); c.translate(5, -230); c.scale(0.5, 0.6); thing(c, "smoke", 0, 0, 1.0, t); c.restore()
    elif kind == "ballot":           # raised hands voting
        for k, (dx, cc) in enumerate(((-190, "tan"), (-65, "brown"), (65, "fair"), (190, "dark"))):
            b_ = abs(math.sin(t * 3 + k)) * 22; poly(c, [(dx - 21, -150 - b_), (dx + 21, -150 - b_), (dx + 21, -240 - b_), (dx - 21, -240 - b_)], SKINS[cc], 6); poly(c, [(dx - 36, 0), (dx + 36, 0), (dx + 31, -190 - b_), (dx - 31, -190 - b_)], [(0.75, 0.25, 0.2), (0.9, 0.86, 0.75), (0.25, 0.4, 0.6), (0.5, 0.35, 0.2)][k], 6); ellipse(c, dx, -255 - b_, 42, 40, SKINS[cc], 6)
            for j in range(4): limb(c, [(dx - 26 + j * 17, -268 - b_), (dx - 32 + j * 21, -332 - b_ + abs(j - 1.5) * 8)], 16, SKINS[cc], 4)
            ellipse(c, dx, -255 - b_, 37, 33, SKINS[cc], 0, stroke=False)
    elif kind == "timber_furs":      # real pirate loot: logs, fur bale, cloth rolls
        for (dx, dy) in ((-170, -40), (-90, -40), (-130, -105)): ellipse(c, dx, dy, 42, 40, (0.8, 0.6, 0.36), 6); ellipse(c, dx, dy, 22, 20, (0.88, 0.7, 0.46), 3)
        blob(c, [(-30, 0), (-40, -120), (30, -150), (95, -120), (90, 0)], (0.45, 0.3, 0.18), 6, 0.4)
        for k in range(12): c.set_source_rgb(0.3, 0.19, 0.1); c.set_line_width(5); c.new_path(); x_ = -20 + (k % 4) * 30; y_ = -25 - (k // 4) * 38; c.move_to(x_, y_); c.line_to(x_ + 8, y_ - 16); c.stroke()
        for k, cc in enumerate(((0.8, 0.25, 0.3), (0.25, 0.45, 0.7), (0.95, 0.9, 0.8))): poly(c, [(115, -k * 48), (245, -k * 48), (245, -44 - k * 48), (115, -44 - k * 48)], cc, 5); ellipse(c, 245, -22 - k * 48, 11, 22, shade(cc, .8), 4)
    elif kind == "bookshelf":        # cabin bookshelf stuffed with books
        poly(c, [(-190, 0), (190, 0), (190, -420), (-190, -420)], (0.4, 0.25, 0.14), 7); rr = random.Random(4)
        for r_ in range(3):
            y_ = -18 - r_ * 134; poly(c, [(-172, y_), (172, y_), (172, y_ - 116), (-172, y_ - 116)], (0.25, 0.15, 0.09), 4); x_ = -166
            while x_ < 140: w_ = rr.uniform(24, 40); h_ = rr.uniform(74, 108); poly(c, [(x_, y_), (x_ + w_, y_), (x_ + w_, y_ - h_), (x_, y_ - h_)], rr.choice([(0.7, 0.2, 0.2), (0.2, 0.4, 0.55), (0.3, 0.5, 0.3), (0.85, 0.65, 0.25), (0.5, 0.3, 0.5)]), 4); x_ += w_ + 2
    elif kind == "devil_shadow":     # spooky dark figure with glowing eyes and little horns
        b_ = math.sin(t * 2) * 8; blob(c, [(-120, 0), (-110, -260 + b_), (-70, -380 + b_), (0, -410 + b_), (70, -380 + b_), (110, -260 + b_), (120, 0)], (0.1, 0.07, 0.13), 6, 0.45)
        for sx in (-1, 1): blob(c, [(sx * 50, -385 + b_), (sx * 92, -410 + b_), (sx * 88, -470 + b_), (sx * 66, -425 + b_), (sx * 34, -398 + b_)], (0.75, 0.12, 0.1), 6, 0.5); ellipse(c, sx * 32, -320 + b_, 18, 11, (1, 0.35, 0.1), 0, stroke=False)
        c.set_source_rgb(1, 0.35, 0.1); c.set_line_width(8); c.new_path(); c.arc(0, -290 + b_, 38, 0.4, math.pi - 0.4); c.stroke()
    elif kind == "journal_page":     # open logbook; label = lines split by "|"
        poly(c, [(-300, 0), (300, 0), (290, -330), (-290, -330)], (0.45, 0.27, 0.15), 7); poly(c, [(-280, -14), (0, -26), (0, -322), (-272, -312)], (0.97, 0.92, 0.78), 5); poly(c, [(280, -14), (0, -26), (0, -322), (272, -312)], (0.97, 0.92, 0.78), 5)
        ls = (colr if isinstance(colr, str) else "RUM|ALL OUT").split("|"); m = (len(ls) + 1) // 2; c.select_font_face("Special Elite")
        for k, ln in enumerate(ls):
            cx_ = -138 if k < m else 138; r_ = k if k < m else k - m; c.set_font_size(54); tw = c.text_extents(ln).x_advance; c.set_font_size(54 * min(1, 235 / tw)); tw = c.text_extents(ln).x_advance; c.set_source_rgb(0.15, 0.1, 0.25); c.move_to(cx_ - tw / 2, -220 + r_ * 70); c.show_text(ln)
    elif kind in EXTRA_THINGS: EXTRA_THINGS[kind](c, t, colr if isinstance(colr, str) else None)
    elif kind == "smoke":
        for k in range(4):
            ph = (t * 0.4 + k * 0.25) % 1
            c.set_source_rgba(0.9, 0.9, 0.88, 0.55 * (1 - ph)); c.new_path(); c.arc(math.sin(ph * 5 + k) * 30, -ph * 380, 30 + ph * 70, 0, 7); c.fill()
    elif kind == "steam":
        for k in range(3):
            ph = (t * 0.5 + k * 0.33) % 1
            c.set_source_rgba(1, 1, 1, 0.6 * (1 - ph)); c.set_line_width(10); c.new_path(); c.move_to(-30 + k * 30, -ph * 60)
            c.curve_to(-50 + k * 30, -60 - ph * 80, -10 + k * 30, -100 - ph * 80, -30 + k * 30, -160 - ph * 80); c.stroke()
    c.restore()


# ------------------------------------------------------------------ backgrounds
def _vgrad(c, W, y0, y1, top, bot):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot)
    c.set_source(g); c.rectangle(0, y0, W, y1 - y0); c.fill()


def _stone_wall(c, W, y0, y1, base, rnd, bw=170, bh=70, lw=3):
    c.set_source_rgb(*base); c.rectangle(0, y0, W, y1 - y0); c.fill()
    row = 0; y = y0
    while y < y1:
        off = (row % 2) * bw / 2; x = -off
        while x < W:
            k = rnd.uniform(0.9, 1.08)
            c.set_source_rgb(*shade(base, k)); c.rectangle(x + 3, y + 3, bw - 6, bh - 6); c.fill()
            c.set_source_rgba(*INK, 0.35); c.set_line_width(lw); c.rectangle(x + 2, y + 2, bw - 4, bh - 4); c.stroke()
            x += bw
        y += bh; row += 1


def _floor(c, W, H, y0, base, kind="tiles"):
    c.set_source_rgb(*base); c.rectangle(0, y0, W, H - y0); c.fill()
    c.set_source_rgba(*INK, 0.28); c.set_line_width(3)
    if kind == "tiles":
        n = 12
        for i in range(-n, n + 1):     # converging lines
            c.new_path(); c.move_to(W / 2 + i * W / n * 0.35, y0); c.line_to(W / 2 + i * W / n * 1.3, H); c.stroke()
        yy = y0; step = 24
        while yy < H: c.new_path(); c.move_to(0, yy); c.line_to(W, yy); c.stroke(); step *= 1.35; yy += step
    elif kind == "planks":
        yy = y0; step = 28
        while yy < H: c.new_path(); c.move_to(0, yy); c.line_to(W, yy); c.stroke(); step *= 1.25; yy += step
    elif kind == "sand":
        rnd = random.Random(3)
        for _ in range(500): c.set_source_rgba(*shade(base, rnd.uniform(0.8, 1.05)), 0.6); c.new_path(); c.arc(rnd.uniform(0, W), rnd.uniform(y0, H), rnd.uniform(2, 6), 0, 7); c.fill()


def _column(c, x, ytop, ybot, w, colr, cap="lotus"):
    poly(c, [(x - w / 2, ytop + 40), (x + w / 2, ytop + 40), (x + w / 2, ybot), (x - w / 2, ybot)], colr, 5)
    c.set_source_rgba(1, 1, 1, 0.18); c.rectangle(x - w / 2 + 10, ytop + 45, w * 0.18, ybot - ytop - 50); c.fill()
    c.set_source_rgba(0, 0, 0, 0.18); c.rectangle(x + w / 2 - w * 0.22, ytop + 45, w * 0.2, ybot - ytop - 50); c.fill()
    if cap == "lotus":
        blob(c, [(x - w / 2, ytop + 45), (x - w * 0.85, ytop - 10), (x, ytop - 30), (x + w * 0.85, ytop - 10), (x + w / 2, ytop + 45)], shade(colr, 1.05), 5)
        for k in range(4): c.set_source_rgb(*[(0.2, 0.45, 0.6), (0.75, 0.25, 0.2), (0.2, 0.55, 0.4), (0.85, 0.65, 0.2)][k]); c.rectangle(x - w / 2, ytop + 60 + k * 14, w, 10); c.fill()
    else:
        poly(c, [(x - w * 0.7, ytop + 10), (x + w * 0.7, ytop + 10), (x + w * 0.6, ytop + 45), (x - w * 0.6, ytop + 45)], shade(colr, 1.05), 5)


def _hieroglyph_band(c, W, y, h, rnd, base=(0.85, 0.72, 0.5)):
    c.set_source_rgb(*shade(base, 0.92)); c.rectangle(0, y, W, h); c.fill()
    cols = [(0.2, 0.42, 0.62), (0.72, 0.25, 0.18), (0.2, 0.5, 0.35), (0.85, 0.62, 0.18), (0.2, 0.2, 0.2)]
    x = 20
    while x < W:
        c.set_source_rgb(*rnd.choice(cols)); k = rnd.randint(0, 4)
        if k == 0: c.arc(x + 15, y + h / 2, h * 0.25, 0, 7); c.fill()
        elif k == 1: c.rectangle(x + 5, y + h * 0.2, 20, h * 0.6); c.fill()
        elif k == 2: c.new_path(); c.move_to(x, y + h * 0.8); c.line_to(x + 15, y + h * 0.2); c.line_to(x + 30, y + h * 0.8); c.close_path(); c.fill()
        elif k == 3: c.new_path(); c.arc(x + 15, y + h * 0.45, h * 0.2, 0, 7); c.fill(); c.rectangle(x + 12, y + h * 0.5, 6, h * 0.35); c.fill()
        else: c.set_line_width(5); c.new_path(); c.move_to(x + 2, y + h * 0.3); c.curve_to(x + 15, y + h * 0.1, x + 25, y + h * 0.9, x + 30, y + h * 0.6); c.stroke()
        x += 42
    c.set_source_rgba(*INK, 0.5); c.set_line_width(3); c.rectangle(0, y, W, h); c.stroke()


def _arch_window(c, x, y, w, h, glass=(0.55, 0.65, 0.8), stained=False):
    c.new_path(); c.move_to(x - w / 2, y + h); c.line_to(x - w / 2, y + w / 2); c.arc(x, y + w / 2, w / 2, math.pi, 2 * math.pi); c.line_to(x + w / 2, y + h); c.close_path()
    if stained:
        c.save(); c.clip_preserve()
        rnd = random.Random(int(x))
        for i in range(0, int(w), 26):
            for j in range(0, int(h), 26):
                c.set_source_rgb(*rnd.choice([(0.8, 0.2, 0.2), (0.2, 0.35, 0.75), (0.95, 0.75, 0.2), (0.2, 0.6, 0.35)])); c.rectangle(x - w / 2 + i, y + j, 26, 26); c.fill()
        c.restore()
    fill_stroke(c, glass, 6) if not stained else (c.set_source_rgb(*INK), c.set_line_width(6), c.stroke())
    c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(x, y); c.line_to(x, y + h); c.stroke()


def _light_rays(c, W, H, x0, y0, n=4, a=0.16, t=0.0):
    for k in range(n):
        c.save(); c.set_source_rgba(1, 0.92, 0.65, a * (0.8 + 0.2 * math.sin(t + k)))
        c.new_path(); c.move_to(x0 + k * 90, y0); c.line_to(x0 + k * 90 + 70, y0); c.line_to(x0 + k * 160 + 480, H); c.line_to(x0 + k * 160 + 240, H); c.close_path(); c.fill(); c.restore()


def _banner(c, x, y, w, h, colr, emblem=(0.95, 0.75, 0.2)):
    poly(c, [(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x, y + h - 50), (x - w / 2, y + h)], colr, 5)
    ellipse(c, x, y + h * 0.4, w * 0.22, w * 0.22, emblem, 4)


def _palm(c, x, y, h, rnd):
    c.set_source_rgb(0.45, 0.32, 0.2); c.set_line_width(22); c.new_path(); c.move_to(x, y); c.curve_to(x + 20, y - h * 0.4, x - 10, y - h * 0.7, x + 15, y - h); c.stroke()
    for k in range(7):
        a = math.pi * (1.1 + k * 0.13)
        c.set_source_rgb(0.22, 0.48, 0.25); c.set_line_width(16); c.new_path(); c.move_to(x + 15, y - h)
        c.curve_to(x + 15 + math.cos(a) * 80, y - h + math.sin(a) * 80 - 30, x + 15 + math.cos(a) * 150, y - h + math.sin(a) * 120, x + 15 + math.cos(a) * 190, y - h + math.sin(a) * 90 + 60); c.stroke()


def background(c, W, H, kind="egypt_palace", seed=0, t=0.0):
    rnd = random.Random(seed)
    fl = H * 0.66                      # floor line
    if kind in ("georgian_garden", "hermitage"):   # 18th-century landscape garden: lawn, trees, lake, rustic hut
        _vgrad(c, W, 0, H * 0.6, (0.55, 0.72, 0.88), (0.9, 0.88, 0.78))
        c.set_source_rgb(0.42, 0.58, 0.36); c.new_path(); c.move_to(0, H * 0.52)
        for i in range(9): c.line_to(i * W / 8, H * 0.5 + rnd.uniform(-25, 15))
        c.line_to(W, H); c.line_to(0, H); c.close_path(); c.fill()
        ellipse(c, W * 0.7, H * 0.6, W * 0.32, H * 0.035, (0.5, 0.7, 0.85), 4)
        for k in range(5):
            x = W * (0.05 + k * 0.23) + rnd.uniform(-30, 30); y = H * (0.56 + (k % 2) * 0.02)
            c.set_source_rgb(0.4, 0.27, 0.15); c.set_line_width(W * 0.025); c.new_path(); c.move_to(x, y); c.line_to(x, y - H * 0.12); c.stroke()
            ellipse(c, x, y - H * 0.17, W * 0.1, H * 0.08, [(0.28, 0.5, 0.25), (0.33, 0.56, 0.28)][k % 2], 4)
        if kind == "hermitage": thing(c, "hermit_hut", W * 0.5, H * 0.66, W / 1080 * 1.6, t)
        _floor(c, W, H, H * 0.66, (0.45, 0.6, 0.32), "sand")
        return
    if kind in EXTRA_BGS: EXTRA_BGS[kind](c, W, H, rnd, t); return
    # ---- added 17 Dec 2026: pirate settings
    if kind in ("ship_deck", "ship_deck_night", "ship_bow"):   # deck planks, rail, mast with rigging, open sea
        nt = kind == "ship_deck_night"; hz = H * 0.5
        _vgrad(c, W, 0, hz, (0.07, 0.1, 0.24) if nt else (0.42, 0.7, 0.9), (0.2, 0.26, 0.45) if nt else (0.88, 0.93, 0.9))
        if nt:
            for _ in range(60): c.set_source_rgba(1, 1, 0.9, rnd.uniform(.4, 1)); c.new_path(); c.arc(rnd.uniform(0, W), rnd.uniform(0, hz * .8), rnd.uniform(1.5, 4), 0, 7); c.fill()
            ellipse(c, W * 0.82, H * 0.16, H * 0.06, H * 0.06, (0.98, 0.95, 0.8), 0, stroke=False)
        else:
            for k in range(4):
                x_, y_ = rnd.uniform(0, W), rnd.uniform(H * .08, H * .3)
                for j in range(3): ellipse(c, x_ + j * W * .035, y_ - (j % 2) * H * .015, W * .045, H * .028, (1, 1, 1), 0, stroke=False)
        _vgrad(c, W, hz, H * 0.72, (0.1, 0.2, 0.36) if nt else (0.16, 0.5, 0.68), (0.06, 0.13, 0.26) if nt else (0.1, 0.38, 0.56))
        c.set_source_rgba(1, 1, 1, 0.2 if nt else 0.5); c.set_line_width(5)
        for k in range(16): x_ = rnd.uniform(0, W); y_ = rnd.uniform(hz + 12, H * .64); c.new_path(); c.move_to(x_, y_); c.curve_to(x_ + 25, y_ - 10, x_ + 50, y_ - 10, x_ + 80, y_); c.stroke()
        wd = (0.36, 0.25, 0.2) if nt else (0.62, 0.42, 0.24)
        if kind == "ship_bow":       # bowsprit and grating of the 'head'
            limb(c, [(W * .5, H * .72), (W * .97, H * .22)], [60, 26], shade(wd, .85), 6)
            for k in range(4): c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.move_to(W * (.6 + k * .1), H * (.62 - k * .107)); c.line_to(W * (.45 + k * .08), 0); c.stroke()
        for mx in ((W * 0.2,) if kind == "ship_bow" else (W * 0.14, W * 0.86)):
            poly(c, [(mx - 30, 0), (mx + 30, 0), (mx + 36, H * .72), (mx - 36, H * .72)], shade(wd, .85), 5)
            for yy in (.3, .34, .6): c.set_source_rgb(0.85, 0.74, 0.5); c.set_line_width(9); c.new_path(); c.move_to(mx - 33, H * yy); c.line_to(mx + 33, H * yy); c.stroke()
            poly(c, [(mx - W * .2, H * .04), (mx + W * .2, H * .04), (mx + W * .2, H * .065), (mx - W * .2, H * .065)], shade(wd, .75), 5)
            blob(c, [(mx - W * .19, H * .065), (mx - W * .1, H * .12), (mx, H * .135), (mx + W * .1, H * .12), (mx + W * .19, H * .065)], (0.6, 0.6, 0.66) if nt else (0.97, 0.94, 0.85), 5, 0.4)
            for sd in (-1, 1):
                c.set_source_rgb(0.2, 0.14, 0.1); c.set_line_width(4)
                for k in range(4): c.new_path(); c.move_to(mx + sd * 20, H * .1); c.line_to(mx + sd * (90 + k * 36), H * .62); c.stroke()
                for k in range(7): yy = .22 + k * .056; f_ = (yy - .1) / .52; c.new_path(); c.move_to(mx + sd * (20 + 70 * f_), H * yy); c.line_to(mx + sd * (20 + 178 * f_), H * yy); c.stroke()
        poly(c, [(0, H * .60), (W, H * .60), (W, H * .625), (0, H * .625)], wd, 5)
        for k in range(17): x_ = W * (k + .5) / 17; blob(c, [(x_ - 12, H * .625), (x_ - 20, H * .66), (x_ - 11, H * .72), (x_ + 11, H * .72), (x_ + 20, H * .66), (x_ + 12, H * .625)], shade(wd, 1.1), 4, .4)
        _floor(c, W, H, H * .72, shade(wd, 1.12), "planks")
        for k in range(14): x_ = rnd.uniform(0, W); c.set_source_rgba(*INK, .25); c.set_line_width(3); c.new_path(); y_ = H * rnd.choice([.745, .8, .86]); c.move_to(x_, y_); c.line_to(x_, y_ + 40); c.stroke()
        return
    if kind in ("ship_hold", "ship_hold_smoke"):   # below deck: ribs, beams, barrels, hammocks, lantern
        _vgrad(c, W, 0, fl, (0.3, 0.2, 0.13), (0.42, 0.28, 0.17))
        for k in range(14): c.set_source_rgba(*INK, .4); c.set_line_width(4); c.new_path(); c.move_to(0, k * fl / 14); c.line_to(W, k * fl / 14); c.stroke()
        for k in range(6): x_ = W * (k + .5) / 6; poly(c, [(x_ - 26, 0), (x_ + 26, 0), (x_ + 26, fl), (x_ - 26, fl)], (0.36, 0.23, 0.13), 5)
        poly(c, [(0, 0), (W, 0), (W, H * .075), (0, H * .075)], (0.3, 0.19, 0.11), 5); c.save(); c.translate(0, 0); thing(c, "hammock", W * .5, H * .58, W / 1920 * 1.15, .5); c.restore()
        for (x_, s_) in ((.05, 1.15), (.16, .95), (.93, 1.2), (.83, .95)): thing(c, "rum_barrel", W * x_, H * .72, s_ * W / 1920, 0, "BEEF" if x_ in (.16, .83) else "RUM")
        g = cairo.RadialGradient(W * .68, H * .2, 5, W * .68, H * .2, W * .3); g.add_color_stop_rgba(0, 1, .8, .4, .55); g.add_color_stop_rgba(1, 1, .7, .3, 0); c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.move_to(W * .68, H * .07); c.line_to(W * .68, H * .14); c.stroke(); poly(c, [(W * .68 - 26, H * .14), (W * .68 + 26, H * .14), (W * .68 + 32, H * .22), (W * .68 - 32, H * .22)], (1, 0.85, 0.45), 6)
        _floor(c, W, H, fl, (0.4, 0.27, 0.16), "planks")
        if kind == "ship_hold_smoke":
            for k in range(26): c.set_source_rgba(0.85, 0.78, 0.25, .13); c.new_path(); c.arc(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(90, 260), 0, 7); c.fill()
        return
    if kind == "captain_cabin":      # great cabin: stern windows, panelling, bookshelf, charts
        _vgrad(c, W, 0, fl, (0.5, 0.32, 0.19), (0.42, 0.26, 0.15))
        for k in range(9): x_ = W * k / 8; c.set_source_rgba(*INK, .35); c.set_line_width(4); c.new_path(); c.move_to(x_, 0); c.line_to(x_, fl); c.stroke()
        for k in range(4):
            x_ = W * (.33 + k * .115); poly(c, [(x_, H * .46), (x_ + W * .1, H * .46), (x_ + W * .1, H * .14), (x_, H * .14)], (0.6, 0.82, 0.92), 8); poly(c, [(x_, H * .46), (x_ + W * .1, H * .46), (x_ + W * .1, H * .34), (x_, H * .34)], (0.2, 0.5, 0.68), 4)
            c.set_source_rgb(0.35, 0.22, 0.12); c.set_line_width(8); c.new_path(); c.move_to(x_ + W * .05, H * .14); c.line_to(x_ + W * .05, H * .46); c.move_to(x_, H * .3); c.line_to(x_ + W * .1, H * .3); c.stroke()
        for sx in (.315, .8): poly(c, [(W * sx, H * .1), (W * (sx + .03), H * .1), (W * (sx + .035), H * .52), (W * (sx - .01), H * .52)], (0.65, 0.15, 0.18), 5)
        thing(c, "bookshelf", W * .14, fl + 8, W / 1920 * 1.25); _floor(c, W, H, fl, (0.5, 0.34, 0.2), "planks"); ellipse(c, W * .55, H * .86, W * .34, H * .075, (0.6, 0.2, 0.2), 5); return
    if kind in ("island", "island_day"):   # tropical beach with palms and turquoise sea
        _vgrad(c, W, 0, H * .5, (0.35, 0.72, 0.95), (0.9, 0.96, 0.92)); ellipse(c, W * .8, H * .14, H * .07, H * .07, (1, 0.93, 0.55), 0, stroke=False)
        for k in range(3): ellipse(c, W * (.15 + k * .25), H * (.12 + .06 * (k % 2)), W * .07, H * .025, (1, 1, 1), 0, stroke=False)
        _vgrad(c, W, H * .46, H * .66, (0.1, 0.55, 0.72), (0.4, 0.82, 0.82)); c.set_source_rgba(1, 1, 1, .6); c.set_line_width(5)
        for k in range(14): x_ = rnd.uniform(0, W); y_ = rnd.uniform(H * .48, H * .62); c.new_path(); c.move_to(x_, y_); c.curve_to(x_ + 25, y_ - 8, x_ + 50, y_ - 8, x_ + 80, y_); c.stroke()
        _floor(c, W, H, H * .64, (0.95, 0.85, 0.6), "sand")
        for (x_, h_) in ((.06, .5), (.95, .56), (.17, .36)): _palm(c, W * x_, H * .72, H * h_, rnd)
        return
    if kind == "jungle":             # Panama jungle: layered greens, trunks, vines
        _vgrad(c, W, 0, H, (0.35, 0.6, 0.38), (0.15, 0.35, 0.22))
        for L_, g_ in ((0, (0.28, 0.52, 0.32)), (1, (0.2, 0.43, 0.25))):
            for k in range(9): x_ = W * (k + .5 * L_) / 8; blob(c, [(x_ - W * .09, H * (.5 + .1 * L_)), (x_ - W * .07, H * (.2 + .12 * L_)), (x_, H * (.1 + .12 * L_)), (x_ + W * .07, H * (.2 + .12 * L_)), (x_ + W * .09, H * (.5 + .1 * L_))], g_, 4, .5)
        for x_ in (.08, .3, .74, .93): limb(c, [(W * x_, H * .75), (W * (x_ + .01), H * .4), (W * x_, -20)], [70, 50, 44], (0.38, 0.26, 0.16), 6)
        for k in range(10): x_ = W * (k + .3) / 10; c.set_source_rgb(0.13, 0.33, 0.16); c.set_line_width(8); c.new_path(); c.move_to(x_, 0); c.curve_to(x_ + 40, H * .12, x_ - 30, H * .2, x_ + 15, H * rnd.uniform(.2, .4)); c.stroke()
        for k in range(12): x_ = W * k / 11; blob(c, [(x_ - 30, 0), (x_ - 110, H * .1), (x_, H * .14), (x_ + 110, H * .1), (x_ + 30, 0)], (0.22, 0.5, 0.26), 5, .5)
        _floor(c, W, H, H * .7, (0.42, 0.38, 0.22), "sand")
        for k in range(9): 
            x_ = W * (k + .5) / 9
            for a in (-.7, -.25, .25, .7): blob(c, [(x_, H * .73), (x_ + a * 60 - 14, H * .68), (x_ + a * 150, H * (.62 + abs(a) * .04)), (x_ + a * 60 + 14, H * .69)], (0.26, 0.56, 0.28), 4, .5)
        return
    if kind in ("charleston", "colonial_port"):   # colonial harbour town: pastel houses, church steeple, quay, ships
        _vgrad(c, W, 0, H * .63, (0.55, 0.78, 0.92), (0.97, 0.92, 0.8)); thing(c, "small_ship", W * .12, H * .6, W / 1920 * .9, 0); 
        for k, cc in enumerate(((0.93, 0.8, 0.6), (0.85, 0.65, 0.6), (0.7, 0.8, 0.8), (0.95, 0.9, 0.75), (0.78, 0.72, 0.85), (0.9, 0.7, 0.5))):
            x_ = W * (.26 + k * .125); h_ = H * (.26 + .05 * (k % 3)); poly(c, [(x_, H * .62), (x_ + W * .12, H * .62), (x_ + W * .12, H * .62 - h_), (x_, H * .62 - h_)], cc, 5); poly(c, [(x_ - 12, H * .62 - h_), (x_ + W * .12 + 12, H * .62 - h_), (x_ + W * .06, H * .53 - h_)], (0.55, 0.3, 0.24), 5)
            for i in range(2):
                for j in range(2): poly(c, [(x_ + W * (.02 + i * .05), H * (.57 - j * .12)), (x_ + W * (.05 + i * .05), H * (.57 - j * .12)), (x_ + W * (.05 + i * .05), H * (.5 - j * .12)), (x_ + W * (.02 + i * .05), H * (.5 - j * .12))], (0.35, 0.5, 0.6), 4)
        _vgrad(c, W, H * .62, H * .7, (0.2, 0.5, 0.65), (0.15, 0.42, 0.58)); _floor(c, W, H, H * .7, (0.68, 0.58, 0.45), "planks"); return
    if kind in ("pirate_sea", "pirate_storm"):         # bright open sea, horizon at 0.45 H (for ships)
        st_ = kind == "pirate_storm"; _vgrad(c, W, 0, H * .56, (0.2, 0.22, 0.32) if st_ else (0.4, 0.72, 0.93), (0.5, 0.52, 0.6) if st_ else (0.95, 0.93, 0.82))
        for k in range(5):
            x_, y_ = rnd.uniform(0, W), rnd.uniform(H * .06, H * .28)
            for j in range(3): ellipse(c, x_ + j * W * .035, y_ - (j % 2) * H * .02, W * .045 * (2 if st_ else 1), H * .03 * (2 if st_ else 1), (0.36, 0.37, 0.45) if st_ else (1, 1, 1), 0, stroke=False)
        if st_:
            c.set_source_rgba(.85, .9, 1, .45); c.set_line_width(4)
            for k in range(140): x_ = rnd.uniform(0, W); y_ = rnd.uniform(0, H * .9); c.new_path(); c.move_to(x_, y_); c.line_to(x_ - 14, y_ + 46); c.stroke()
        for k in range(7): y_ = H * (.46 + k * .085); cc = (0.12 - k * .009, 0.34 - k * .02, 0.48 - k * .02) if st_ else (0.16 - k * .012, 0.52 - k * .03, 0.7 - k * .03); blob(c, [(-60, H + 40), (-60, y_)] + [(W * j / 8, y_ + (14 if (j + k) % 2 else -12) * (1 + k * .25)) for j in range(9)] + [(W + 60, y_), (W + 60, H + 40)], cc, 0.01, .5)
        c.set_source_rgba(1, 1, 1, .5); c.set_line_width(5)
        for k in range(24): x_ = rnd.uniform(0, W); y_ = rnd.uniform(H * .5, H * .97); c.new_path(); c.move_to(x_, y_); c.curve_to(x_ + 30, y_ - 12, x_ + 60, y_ - 12, x_ + 95, y_); c.stroke()
        return
    if kind == "film_set":           # 1950 studio: painted pirate backdrop, lights
        _vgrad(c, W, 0, fl, (0.22, 0.22, 0.27), (0.3, 0.3, 0.36)); poly(c, [(W * .18, fl), (W * .82, fl), (W * .82, H * .1), (W * .18, H * .1)], (0.5, 0.78, 0.92), 8); poly(c, [(W * .18, fl), (W * .82, fl), (W * .82, H * .46), (W * .18, H * .46)], (0.2, 0.52, 0.68), 5); thing(c, "pirate_ship", W * .5, H * .52, W / 1920 * .85, 0)
        for sx, d_ in ((.07, 1), (.93, -1)):
            limb(c, [(W * sx, fl), (W * sx, H * .22)], 18, (0.15, 0.15, 0.17)); poly(c, [(W * sx - 50, H * .14), (W * sx + 50, H * .14), (W * sx + 60 * d_ + 40, H * .26), (W * sx + 60 * d_ - 60, H * .26)], (0.3, 0.3, 0.34), 6)
            c.set_source_rgba(1, .95, .7, .16); c.new_path(); c.move_to(W * sx, H * .22); c.line_to(W * (sx + d_ * .3), H); c.line_to(W * (sx + d_ * .62), H); c.close_path(); c.fill()
        _floor(c, W, H, fl, (0.45, 0.36, 0.28), "planks"); return
    if kind in ("tavern", "pub"):          # Georgian country pub: beams, barrels, fireplace
        _vgrad(c, W, 0, fl, (0.62, 0.45, 0.3), (0.5, 0.35, 0.22))
        for k in range(4): poly(c, [(0, H * (0.06 + k * 0.0)), (W, H * 0.06), (W, H * 0.1), (0, H * 0.1)], (0.35, 0.22, 0.12), 4) if k == 0 else None
        for x in (W * 0.05, W * 0.95): poly(c, [(x - 25, 0), (x + 25, 0), (x + 25, fl), (x - 25, fl)], (0.35, 0.22, 0.12), 4)
        poly(c, [(W * 0.55, fl), (W * 0.9, fl), (W * 0.9, H * 0.32), (W * 0.55, H * 0.32)], (0.6, 0.55, 0.5), 5)
        poly(c, [(W * 0.62, fl), (W * 0.83, fl), (W * 0.83, H * 0.44), (W * 0.62, H * 0.44)], (0.12, 0.08, 0.06), 4)
        thing(c, "flame", W * 0.725, fl - 10, 1.2, t)
        for k in range(3):
            x = W * (0.12 + k * 0.13); y = fl
            ellipse(c, x, y - 80, 60, 85, (0.55, 0.36, 0.18), 4)
            for dy in (-140, -20): c.set_source_rgb(0.25, 0.25, 0.28); c.set_line_width(6); c.new_path(); c.move_to(x - 55, y + dy * 0.5 - 30); c.line_to(x + 55, y + dy * 0.5 - 30); c.stroke()
        _floor(c, W, H, fl, (0.45, 0.32, 0.2), "planks")
        return
    if kind in ("ur_house", "mesopotamia"):   # mud-brick merchant house in Ur: brick wall, shelves of clay tablets, doorway
        _vgrad(c, W, 0, fl, (0.82, 0.66, 0.46), (0.72, 0.56, 0.38))
        for row in range(int(fl / 60) + 1):
            for k in range(-1, int(W / 130) + 2):
                x = k * 130 + (65 if row % 2 else 0); y = row * 60
                c.set_source_rgba(0.5, 0.36, 0.22, 0.35); c.set_line_width(3); c.rectangle(x, y, 130, 60); c.stroke()
        poly(c, [(W * 0.62, fl), (W * 0.92, fl), (W * 0.92, H * 0.3), (W * 0.77, H * 0.24), (W * 0.62, H * 0.3)], (0.95, 0.85, 0.62), 5)
        for k in range(3):
            yy = H * (0.22 + k * 0.12)
            poly(c, [(W * 0.04, yy), (W * 0.5, yy), (W * 0.5, yy + 14), (W * 0.04, yy + 14)], (0.5, 0.33, 0.18), 4)
            for j in range(6): thing(c, "clay_tablet", W * (0.08 + j * 0.075), yy, 0.16 + 0.03 * ((j + k) % 2))
        _floor(c, W, H, fl, (0.7, 0.55, 0.38), "sand")
        return
    if kind in ("egypt_palace", "egypt_house", "egypt_bedroom"):
        wall = (0.86, 0.73, 0.52) if kind != "egypt_house" else (0.80, 0.64, 0.45)
        _vgrad(c, W, 0, fl, shade(wall, 1.05), shade(wall, 0.9))
        _hieroglyph_band(c, W, H * 0.06, H * 0.05, rnd, wall)
        _hieroglyph_band(c, W, fl - H * 0.06, H * 0.04, rnd, wall)
        if kind == "egypt_palace":
            for k, x in enumerate((W * 0.1, W * 0.9)): _column(c, x, H * 0.12, fl, W * 0.13, (0.88, 0.78, 0.58))
            c.set_source_rgba(0.95, 0.9, 0.8, 0.9); c.rectangle(W * 0.3, H * 0.15, W * 0.4, H * 0.3); c.fill()     # doorway light
            c.set_source_rgba(*INK, 0.6); c.set_line_width(5); c.rectangle(W * 0.3, H * 0.15, W * 0.4, H * 0.3); c.stroke()
        else:
            for k in range(3):    # shelves of jars
                yy = H * (0.22 + k * 0.12)
                poly(c, [(W * 0.05, yy), (W * 0.45, yy), (W * 0.45, yy + 14), (W * 0.05, yy + 14)], (0.55, 0.36, 0.2), 4)
                for j in range(4): thing(c, "jar", W * (0.09 + j * 0.1), yy, 0.35 + 0.08 * ((j + k) % 2), colr=rnd.choice([(0.78, 0.48, 0.3), (0.7, 0.55, 0.35), (0.6, 0.4, 0.3)]))
            _arch_window(c, W * 0.78, H * 0.18, W * 0.18, H * 0.22, (0.35, 0.45, 0.7))
        _floor(c, W, H, fl, (0.78, 0.62, 0.42), "tiles")
        # rug
        c.save(); c.translate(W / 2, H * 0.83); c.scale(1, 0.32)
        poly(c, [(-W * 0.4, -H * 0.2), (W * 0.4, -H * 0.2), (W * 0.4, H * 0.2), (-W * 0.4, H * 0.2)], (0.68, 0.2, 0.15), 5)
        poly(c, [(-W * 0.34, -H * 0.15), (W * 0.34, -H * 0.15), (W * 0.34, H * 0.15), (-W * 0.34, H * 0.15)], (0.85, 0.65, 0.25), 4)
        c.restore()
        g = cairo.RadialGradient(W * 0.5, H * 0.3, 50, W * 0.5, H * 0.4, H * 0.9); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.18); g.add_color_stop_rgba(1, 0.2, 0.1, 0, 0.35)
        c.set_source(g); c.paint()
    elif kind in ("nile", "egypt_outdoor"):
        _vgrad(c, W, 0, H * 0.5, (0.98, 0.72, 0.5), (0.99, 0.88, 0.62))
        ellipse(c, W * 0.7, H * 0.38, W * 0.09, W * 0.09, (1, 0.93, 0.6), 0, stroke=False)
        # pyramids
        for (px, pw) in ((W * 0.2, W * 0.35), (W * 0.45, W * 0.22)):
            poly(c, [(px - pw / 2, H * 0.5), (px, H * 0.5 - pw * 0.6), (px + pw / 2, H * 0.5)], (0.88, 0.7, 0.45), 4)
        _vgrad(c, W, H * 0.5, H * 0.62, (0.45, 0.65, 0.78), (0.3, 0.5, 0.65))
        c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(4)
        for k in range(10): c.new_path(); x0 = rnd.uniform(0, W); yy = rnd.uniform(H * 0.51, H * 0.6); c.move_to(x0, yy); c.line_to(x0 + 80, yy); c.stroke()
        _floor(c, W, H, H * 0.62, (0.85, 0.72, 0.5), "sand")
        for k in range(14):   # reeds
            xx = rnd.uniform(0, W); c.set_source_rgb(0.3, 0.5, 0.25); c.set_line_width(6); c.new_path(); c.move_to(xx, H * 0.64); c.curve_to(xx + 5, H * 0.58, xx - 8, H * 0.55, xx + 3, H * 0.5); c.stroke()
        _palm(c, W * 0.08, H * 0.64, H * 0.3, rnd); _palm(c, W * 0.92, H * 0.63, H * 0.26, rnd)
    elif kind in ("giza", "pyramid_site"):
        _vgrad(c, W, 0, H * 0.6, (0.98, 0.7, 0.45), (0.99, 0.9, 0.65))
        ellipse(c, W * 0.82, H * 0.2, W * 0.06, W * 0.06, (1, 0.95, 0.65), 0, stroke=False)
        sc = min(W, H) / 1080.0
        thing(c, "pyramid", W * 0.28, H * 0.6, 1.5 * sc, t); thing(c, "pyramid", W * 0.66, H * 0.6, 1.0 * sc, t)
        poly(c, [(W * 0.66 - 300 * sc * 0.55, H * 0.6), (W * 0.66 - 300 * sc * 0.15, H * 0.6 - 160 * sc), (W * 0.66 - 300 * sc * 0.05, H * 0.6 - 160 * sc), (W * 0.66 - 300 * sc * 0.3, H * 0.6)], (0.8, 0.66, 0.44), 4)
        _floor(c, W, H, H * 0.6, (0.88, 0.74, 0.5), "sand")
        for k in range(4): thing(c, "stone_block", W * (0.08 + k * 0.28) + rnd.uniform(-40, 40), H * (0.7 + 0.03 * (k % 2)), 0.45 * sc, t)
        _palm(c, W * 0.95, H * 0.62, H * 0.28, rnd)
    elif kind == "temple":
        _vgrad(c, W, 0, H, (0.28, 0.2, 0.12), (0.12, 0.08, 0.05))
        for k in range(5):
            x = W * (0.05 + k * 0.225); _column(c, x, H * 0.05, H * 0.72, W * 0.12, (0.55, 0.45, 0.3))
        _floor(c, W, H, H * 0.72, (0.42, 0.33, 0.22), "tiles")
        _light_rays(c, W, H, W * 0.15, 0, 4, 0.18, t)
        c.save(); c.translate(W * 0.5, H * 0.78); thing(c, "smoke", 0, 0, 1.2, t); c.restore()
    elif kind in ("castle_hall", "great_hall", "banquet"):
        _stone_wall(c, W, 0, H * 0.68, (0.55, 0.55, 0.58), rnd)
        for x in (W * 0.25, W * 0.75): _arch_window(c, x, H * 0.08, W * 0.12, H * 0.2, (0.75, 0.82, 0.9))
        _banner(c, W * 0.5, H * 0.06, W * 0.12, H * 0.2, (0.6, 0.12, 0.15))
        for x in (W * 0.08, W * 0.92):
            c.save(); c.translate(x, H * 0.45); thing(c, "candle", 0, 0, 0.8, t); c.restore()
        _floor(c, W, H, H * 0.68, (0.48, 0.44, 0.42), "tiles")
        if kind == "banquet":
            c.save(); c.translate(W / 2, H * 0.86); thing(c, "table", 0, 0, W / 560); c.restore()
            for k in range(4): thing(c, "plate", W * (0.2 + k * 0.2), H * 0.86 - 150 * W / 560, 0.55)
        g = cairo.RadialGradient(W * 0.5, H * 0.4, 50, W * 0.5, H * 0.4, H); g.add_color_stop_rgba(0, 1, 0.8, 0.5, 0.12); g.add_color_stop_rgba(1, 0, 0, 0.05, 0.45)
        c.set_source(g); c.paint()
    elif kind in ("church", "byzantine"):
        _vgrad(c, W, 0, H * 0.68, (0.72, 0.62, 0.45), (0.6, 0.5, 0.36))
        for k, x in enumerate((W * 0.2, W * 0.5, W * 0.8)):
            # gold mosaic saints (simplified)
            poly(c, [(x - W * 0.1, H * 0.05), (x + W * 0.1, H * 0.05), (x + W * 0.1, H * 0.3), (x - W * 0.1, H * 0.3)], (0.85, 0.68, 0.3), 5)
            ellipse(c, x, H * 0.12, W * 0.035, W * 0.035, (0.95, 0.85, 0.5), 4); ellipse(c, x, H * 0.12, W * 0.022, W * 0.026, (0.9, 0.72, 0.58), 3)
            poly(c, [(x - W * 0.05, H * 0.15), (x + W * 0.05, H * 0.15), (x + W * 0.06, H * 0.29), (x - W * 0.06, H * 0.29)], [(0.25, 0.3, 0.6), (0.6, 0.15, 0.2), (0.2, 0.45, 0.35)][k], 4)
        for x in (W * 0.35, W * 0.65): _arch_window(c, x, H * 0.36, W * 0.08, H * 0.16, stained=True)
        _floor(c, W, H, H * 0.68, (0.6, 0.55, 0.5), "tiles")
        _light_rays(c, W, H, W * 0.3, H * 0.36, 2, 0.12, t)
    elif kind in ("roman_street", "rome"):
        _vgrad(c, W, 0, H * 0.45, (0.55, 0.75, 0.95), (0.85, 0.9, 0.95))
        x = -30
        while x < W:
            w = rnd.uniform(W * 0.25, W * 0.38); h = rnd.uniform(H * 0.3, H * 0.4)
            base = rnd.choice([(0.92, 0.75, 0.5), (0.88, 0.62, 0.42), (0.95, 0.85, 0.65), (0.8, 0.5, 0.35)])
            poly(c, [(x, H * 0.62), (x, H * 0.62 - h), (x + w, H * 0.62 - h), (x + w, H * 0.62)], base, 5)
            poly(c, [(x - 12, H * 0.62 - h), (x + w + 12, H * 0.62 - h), (x + w, H * 0.62 - h - 40), (x, H * 0.62 - h - 40)], (0.72, 0.32, 0.22), 5)
            for k in range(2):
                ww = w * 0.22; xx = x + w * (0.18 + k * 0.42)
                c.new_path(); c.move_to(xx, H * 0.62 - h * 0.35); c.line_to(xx, H * 0.62 - h * 0.7); c.arc(xx + ww / 2, H * 0.62 - h * 0.7, ww / 2, math.pi, 2 * math.pi); c.line_to(xx + ww, H * 0.62 - h * 0.35); c.close_path()
                fill_stroke(c, (0.3, 0.2, 0.15), 4)
            x += w
        _column(c, W * 0.5, H * 0.25, H * 0.62, W * 0.06, (0.92, 0.9, 0.85), cap="plain")
        _floor(c, W, H, H * 0.62, (0.68, 0.62, 0.55), "tiles")
    elif kind in ("arena", "colosseum"):                               # inside the Colosseum: arched tiers, crowd dots, sand
        _vgrad(c, W, 0, H * 0.3, (0.42, 0.7, 0.95), (0.85, 0.92, 0.95))
        for row in range(4):
            y0 = H * (0.12 + row * 0.115); c.set_source_rgb(*shade((0.86, 0.75, 0.58), 1.02 - row * 0.05)); c.rectangle(0, y0, W, H * 0.12); c.fill()
            c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(0, y0); c.line_to(W, y0); c.stroke()
            if row == 0:
                n = 16
                for k in range(n):
                    x = W * (k + 0.5) / n; aw = W / n * 0.28; c.new_path(); c.move_to(x - aw, y0 + H * 0.11); c.line_to(x - aw, y0 + H * 0.05); c.arc(x, y0 + H * 0.05, aw, math.pi, 0); c.line_to(x + aw, y0 + H * 0.11); c.close_path(); fill_stroke(c, (0.3, 0.2, 0.15), 3)
            else:
                for k in range(46):
                    x = W * (k + rnd.uniform(0.2, 0.8)) / 46; yy = y0 + H * rnd.uniform(0.04, 0.085)
                    c.set_source_rgb(*rnd.choice([(0.95, 0.93, 0.88), (0.7, 0.3, 0.28), (0.4, 0.5, 0.7), (0.85, 0.65, 0.3)])); c.new_path(); c.arc(x, yy + H * 0.022, H * 0.018, math.pi, 0); c.fill()
                    c.set_source_rgb(*rnd.choice([SKINS["fair"], SKINS["olive"], SKINS["brown"]])); c.new_path(); c.arc(x, yy, H * 0.012, 0, 7); c.fill()
        poly(c, [(0, H * 0.575), (W, H * 0.575), (W, H * 0.67), (0, H * 0.67)], (0.72, 0.52, 0.36), 6)
        for k in range(6): _c = W * (0.08 + k * 0.168); poly(c, [(_c - W * 0.03, H * 0.575), (_c + W * 0.03, H * 0.575), (_c + W * 0.03, H * 0.645), (_c, H * 0.66), (_c - W * 0.03, H * 0.645)], (0.7, 0.14, 0.16), 4)
        _floor(c, W, H, H * 0.67, (0.92, 0.8, 0.58), "sand")
    elif kind in ("black_room",):                                       # Domitian's funeral dining room: everything black
        _vgrad(c, W, 0, H * 0.66, (0.07, 0.06, 0.1), (0.13, 0.11, 0.17))
        for x in (0.1, 0.36, 0.64, 0.9): _column(c, W * x, H * 0.05, H * 0.66, W * 0.06, (0.17, 0.15, 0.22), cap="plain")
        _floor(c, W, H, H * 0.66, (0.12, 0.1, 0.15), "tiles")
        for x in (0.23, 0.5, 0.77):
            g = cairo.RadialGradient(W * x, H * 0.4, 5, W * x, H * 0.4, H * 0.28); g.add_color_stop_rgba(0, 1, 0.75, 0.35, 0.5); g.add_color_stop_rgba(1, 1, 0.7, 0.3, 0); c.set_source(g); c.new_path(); c.arc(W * x, H * 0.4, H * 0.28, 0, 7); c.fill()
            c.save(); c.translate(W * x, H * 0.43); c.scale(H / 1500, H / 1500); thing(c, "lamp", 0, 0); c.restore()
    elif kind in ("roman_palace", "triclinium", "roman_banquet"):                        # frescoed imperial room with garden view
        _vgrad(c, W, 0, H * 0.66, (0.68, 0.18, 0.15), (0.56, 0.13, 0.12))
        c.set_source_rgb(0.12, 0.1, 0.12); c.rectangle(0, H * 0.52, W, H * 0.14); c.fill(); c.set_source_rgb(*GOLD); c.rectangle(0, H * 0.51, W, H * 0.012); c.fill(); c.rectangle(0, H * 0.1, W, H * 0.012); c.fill()
        for x in (0.22, 0.78):
            poly(c, [(W * x - W * 0.085, H * 0.16), (W * x + W * 0.085, H * 0.16), (W * x + W * 0.085, H * 0.46), (W * x - W * 0.085, H * 0.46)], (0.55, 0.75, 0.85), 6)
            for k in range(5): ellipse(c, W * (x - 0.065 + k * 0.032), H * (0.4 - (k % 2) * 0.03), W * 0.024, H * 0.06, (0.3, 0.52, 0.3), 3)
            for k in range(6): ellipse(c, W * (x - 0.068 + k * 0.027), H * 0.37 - (k % 3) * H * 0.02, 8, 8, (0.95, 0.65, 0.2), 2)
        for x in (0.04, 0.4, 0.6, 0.96): _column(c, W * x, H * 0.03, H * 0.66, W * 0.04, (0.94, 0.9, 0.82), cap="plain")
        _floor(c, W, H, H * 0.66, (0.82, 0.76, 0.66), "tiles")
        if kind == "roman_banquet":                                      # long low table with food and silver
            for x in (0.1, 0.5, 0.9): poly(c, [(W * x - 22, H * 0.62), (W * x + 22, H * 0.62), (W * x + 16, H * 0.8), (W * x - 16, H * 0.8)], (0.85, 0.65, 0.25), 5)
            poly(c, [(W * 0.02, H * 0.6), (W * 0.98, H * 0.6), (W * 0.98, H * 0.635), (W * 0.02, H * 0.635)], (0.6, 0.36, 0.18), 6)
            for k, kd in enumerate(("plate", "goblet", "bread", "amphora", "plate", "goblet", "figs", "plate")): c.save(); c.translate(W * (0.08 + k * 0.12), H * 0.6); c.scale(H / 1600, H / 1600); thing(c, kd, 0, 0); c.restore()
    elif kind in ("vault", "cellar"):                                   # underground vaulted room
        _stone_wall(c, W, 0, H * 0.7, (0.44, 0.4, 0.4), rnd)
        for k in range(3):
            x = W * (0.18 + k * 0.32); c.new_path(); c.move_to(x - W * 0.12, H * 0.7); c.line_to(x - W * 0.12, H * 0.35); c.arc(x, H * 0.35, W * 0.12, math.pi, 0); c.line_to(x + W * 0.12, H * 0.7); c.close_path(); fill_stroke(c, (0.2, 0.17, 0.2), 7)
        _floor(c, W, H, H * 0.7, (0.38, 0.34, 0.34), "tiles")
    elif kind in ("storm", "stormy_road"):                              # black storm clouds over Roman hills
        _vgrad(c, W, 0, H * 0.62, (0.14, 0.16, 0.26), (0.36, 0.4, 0.5))
        for k in range(11): ellipse(c, W * rnd.uniform(0, 1), H * rnd.uniform(0.02, 0.2), W * rnd.uniform(0.09, 0.16), H * rnd.uniform(0.07, 0.12), (0.22 + 0.02 * (k % 3), 0.24 + 0.02 * (k % 3), 0.34), 4)
        poly(c, [(0, H * 0.55), (W * 0.3, H * 0.45), (W * 0.6, H * 0.53), (W * 0.85, H * 0.44), (W, H * 0.5), (W, H * 0.66), (0, H * 0.66)], (0.24, 0.32, 0.28), 4)
        for x in (0.07, 0.14, 0.9, 0.97): blob(c, [(W * x - W * 0.018, H * 0.64), (W * x - W * 0.02, H * 0.45), (W * x, H * 0.3), (W * x + W * 0.02, H * 0.45), (W * x + W * 0.018, H * 0.64)], (0.14, 0.26, 0.2), 4)
        _floor(c, W, H, H * 0.64, (0.42, 0.4, 0.4), "tiles")
        c.set_source_rgba(0.75, 0.82, 0.95, 0.4); c.set_line_width(3)
        for _ in range(130): x = rnd.uniform(0, W); y = rnd.uniform(0, H); c.new_path(); c.move_to(x, y); c.line_to(x - 12, y + 42); c.stroke()
    elif kind in ("praetorian_camp", "camp_gate"):                      # brick wall and gate of the Praetorian camp
        _vgrad(c, W, 0, H * 0.4, (0.5, 0.72, 0.92), (0.95, 0.88, 0.75))
        _stone_wall(c, W, H * 0.22, H * 0.67, (0.78, 0.46, 0.32), rnd)
        for k in range(17): poly(c, [(W * k / 16 - W * 0.02, H * 0.23), (W * k / 16 + W * 0.02, H * 0.23), (W * k / 16 + W * 0.02, H * 0.16), (W * k / 16 - W * 0.02, H * 0.16)], (0.74, 0.43, 0.3), 4)
        c.new_path(); c.move_to(W * 0.39, H * 0.67); c.line_to(W * 0.39, H * 0.46); c.arc(W * 0.5, H * 0.46, W * 0.11, math.pi, 0); c.line_to(W * 0.61, H * 0.67); c.close_path(); fill_stroke(c, (0.4, 0.26, 0.15), 7)
        for k in range(5): c.set_source_rgba(*INK, 0.6); c.set_line_width(4); c.new_path(); c.move_to(W * (0.42 + k * 0.04), H * 0.67); c.line_to(W * (0.42 + k * 0.04), H * 0.36); c.stroke()
        for x in (0.2, 0.8): _banner(c, W * x, H * 0.26, W * 0.08, H * 0.28, (0.66, 0.12, 0.15))
        _floor(c, W, H, H * 0.67, (0.84, 0.74, 0.58), "sand")
    elif kind in ("split_garden", "split_palace"):                      # Diocletian's seaside palace and vegetable garden
        _vgrad(c, W, 0, H * 0.42, (0.4, 0.72, 0.96), (0.88, 0.94, 0.96)); ellipse(c, W * 0.88, H * 0.12, H * 0.07, H * 0.07, (1, 0.93, 0.55), 0, stroke=False)
        c.set_source_rgb(0.18, 0.5, 0.72); c.rectangle(0, H * 0.42, W, H * 0.17); c.fill()
        for k in range(16): c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(4); xx = rnd.uniform(0, W); yy = rnd.uniform(H * 0.44, H * 0.54); c.new_path(); c.move_to(xx, yy); c.line_to(xx + 50, yy); c.stroke()
        poly(c, [(0, H * 0.6), (W * 0.42, H * 0.6), (W * 0.42, H * 0.2), (0, H * 0.2)], (0.95, 0.9, 0.8), 6); poly(c, [(0, H * 0.2), (W * 0.44, H * 0.2), (W * 0.42, H * 0.15), (0, H * 0.15)], (0.78, 0.4, 0.28), 5)
        for k in range(5):
            x = W * (0.045 + k * 0.083); c.new_path(); c.move_to(x - W * 0.026, H * 0.6); c.line_to(x - W * 0.026, H * 0.36); c.arc(x, H * 0.36, W * 0.026, math.pi, 0); c.line_to(x + W * 0.026, H * 0.6); c.close_path(); fill_stroke(c, (0.5, 0.42, 0.38), 4)
        _floor(c, W, H, H * 0.58, (0.5, 0.36, 0.22), "sand")
        for row in range(4):
            yy = H * (0.65 + row * 0.1); c.set_source_rgba(0.3, 0.2, 0.12, 0.5); c.set_line_width(10); c.new_path(); c.move_to(0, yy + 8); c.line_to(W, yy + 8); c.stroke()
            for k in range(13): c.save(); c.translate(W * (k + 0.5 * (row % 2)) / 12, yy); sc_ = H / 1080 * (0.34 + row * 0.09); c.scale(sc_, sc_); thing(c, "cabbage", 0, 0); c.restore()
    elif kind in ("split_today", "old_town"):                           # modern old town inside the palace walls
        _vgrad(c, W, 0, H * 0.4, (0.42, 0.72, 0.96), (0.9, 0.94, 0.96)); _stone_wall(c, W, H * 0.14, H * 0.66, (0.93, 0.87, 0.76), rnd)
        for k in range(5):
            x = W * (0.1 + k * 0.2); c.new_path(); c.move_to(x - W * 0.055, H * 0.66); c.line_to(x - W * 0.055, H * 0.4); c.arc(x, H * 0.4, W * 0.055, math.pi, 0); c.line_to(x + W * 0.055, H * 0.66); c.close_path(); fill_stroke(c, [(0.35, 0.5, 0.55), (0.55, 0.35, 0.3)][k % 2], 5)
            cw = W * 0.07; poly(c, [(x - cw, H * 0.46), (x + cw, H * 0.46), (x + cw * 1.15, H * 0.52), (x - cw * 1.15, H * 0.52)], [(0.85, 0.25, 0.22), (0.2, 0.5, 0.6), (0.95, 0.72, 0.25)][k % 3], 4)
            for j in (-1, 1): poly(c, [(x + j * W * 0.03 - 22, H * 0.19), (x + j * W * 0.03 + 22, H * 0.19), (x + j * W * 0.03 + 22, H * 0.27), (x + j * W * 0.03 - 22, H * 0.27)], (0.3, 0.45, 0.4), 4)
        _floor(c, W, H, H * 0.66, (0.88, 0.82, 0.72), "tiles")
    elif kind == "fullery":
        _stone_wall(c, W, 0, H * 0.66, (0.82, 0.72, 0.58), rnd, 150, 60)
        _arch_window(c, W * 0.5, H * 0.08, W * 0.2, H * 0.2, (0.6, 0.78, 0.92))
        for k in range(4):   # drying cloth lines
            yy = H * (0.32 + k * 0.0); c.set_source_rgb(*INK); c.set_line_width(3)
        c.set_source_rgb(*INK); c.set_line_width(3); c.new_path(); c.move_to(0, H * 0.33); c.line_to(W, H * 0.36); c.stroke()
        for k in range(5): poly(c, [(W * (0.05 + k * 0.2), H * 0.335), (W * (0.17 + k * 0.2), H * 0.338), (W * (0.16 + k * 0.2), H * 0.45), (W * (0.06 + k * 0.2), H * 0.45)], [(0.97, 0.96, 0.93), (0.6, 0.15, 0.2), (0.95, 0.92, 0.85)][k % 3], 4)
        _floor(c, W, H, H * 0.66, (0.62, 0.56, 0.5), "tiles")
    elif kind in ("street", "medieval_street", "market"):
        _vgrad(c, W, 0, H * 0.5, (0.65, 0.78, 0.9), (0.85, 0.88, 0.9))
        x = -40
        while x < W:
            w = rnd.uniform(W * 0.22, W * 0.32); h = rnd.uniform(H * 0.3, H * 0.42)
            base = rnd.choice([(0.9, 0.85, 0.72), (0.85, 0.78, 0.62), (0.8, 0.72, 0.6)])
            poly(c, [(x, H * 0.62), (x, H * 0.62 - h), (x + w, H * 0.62 - h), (x + w, H * 0.62)], base, 5)
            poly(c, [(x - 15, H * 0.62 - h), (x + w / 2, H * 0.62 - h - w * 0.4), (x + w + 15, H * 0.62 - h)], (0.55, 0.28, 0.2), 5)
            c.set_source_rgb(0.4, 0.25, 0.14); c.set_line_width(10)
            for k in range(3): c.new_path(); c.move_to(x, H * 0.62 - h + k * h / 3); c.line_to(x + w, H * 0.62 - h + k * h / 3); c.stroke()
            for k in range(2): poly(c, [(x + w * (0.2 + k * 0.45), H * 0.62 - h * 0.8), (x + w * (0.4 + k * 0.45), H * 0.62 - h * 0.8), (x + w * (0.4 + k * 0.45), H * 0.62 - h * 0.6), (x + w * (0.2 + k * 0.45), H * 0.62 - h * 0.6)], (0.95, 0.82, 0.45), 4)
            x += w
        _floor(c, W, H, H * 0.62, (0.55, 0.47, 0.38), "sand")
        if kind == "market":
            for k in range(3):
                sx = W * (0.1 + k * 0.33); sw = W * 0.26
                poly(c, [(sx, H * 0.66), (sx + sw, H * 0.66), (sx + sw, H * 0.74), (sx, H * 0.74)], (0.55, 0.35, 0.2), 5)
                for j in range(6):
                    cc_ = [(0.85, 0.2, 0.2), (0.95, 0.85, 0.3), (0.2, 0.5, 0.7)][(j + k) % 3]
                    poly(c, [(sx + j * sw / 6, H * 0.5), (sx + (j + 1) * sw / 6, H * 0.5), (sx + (j + 1) * sw / 6, H * 0.55), (sx + j * sw / 6, H * 0.55)], cc_, 3)
                c.set_source_rgb(*INK); c.set_line_width(6)
                for px in (sx, sx + sw): c.new_path(); c.move_to(px, H * 0.5); c.line_to(px, H * 0.74); c.stroke()
                for j in range(4): thing(c, rnd.choice(["jar", "potion", "bread"]), sx + sw * (0.15 + j * 0.23), H * 0.66, 0.3)
    elif kind in ("bedroom", "chamber"):
        _vgrad(c, W, 0, H * 0.68, (0.62, 0.48, 0.42), (0.5, 0.38, 0.33))
        poly(c, [(W * 0.6, H * 0.08), (W * 0.95, H * 0.08), (W * 0.95, H * 0.6), (W * 0.6, H * 0.6)], (0.75, 0.2, 0.25), 5)    # curtain
        c.set_source_rgba(*INK, 0.3); c.set_line_width(4)
        for k in range(6): c.new_path(); c.move_to(W * (0.62 + k * 0.06), H * 0.1); c.line_to(W * (0.62 + k * 0.06), H * 0.6); c.stroke()
        _arch_window(c, W * 0.25, H * 0.1, W * 0.16, H * 0.24, (0.15, 0.2, 0.4))
        ellipse(c, W * 0.25, H * 0.16, W * 0.025, W * 0.025, (0.97, 0.95, 0.8), 0, stroke=False)
        _floor(c, W, H, H * 0.68, (0.5, 0.35, 0.22), "planks")
        g = cairo.RadialGradient(W * 0.2, H * 0.55, 30, W * 0.3, H * 0.5, H); g.add_color_stop_rgba(0, 1, 0.75, 0.4, 0.25); g.add_color_stop_rgba(1, 0.05, 0.02, 0.05, 0.5)
        c.set_source(g); c.paint()
    elif kind in ("apothecary", "kitchen", "workshop"):
        _stone_wall(c, W, 0, H * 0.68, (0.7, 0.62, 0.5), rnd, 140, 60)
        for k in range(3):
            yy = H * (0.12 + k * 0.13)
            poly(c, [(W * 0.04, yy), (W * 0.96, yy), (W * 0.96, yy + 14), (W * 0.04, yy + 14)], (0.5, 0.32, 0.18), 4)
            for j in range(7): thing(c, rnd.choice(["jar", "potion", "jar", "book"]), W * (0.08 + j * 0.13), yy, 0.3 + 0.06 * (j % 2), colr=rnd.choice([(0.78, 0.48, 0.3), (0.45, 0.65, 0.55), (0.6, 0.3, 0.5)]))
        for k in range(5): thing(c, "herbs", W * (0.15 + k * 0.17), H * 0.07, -0.5)
        _floor(c, W, H, H * 0.68, (0.55, 0.42, 0.3), "planks")
        g = cairo.RadialGradient(W * 0.5, H * 0.5, 50, W * 0.5, H * 0.5, H); g.add_color_stop_rgba(0, 1, 0.8, 0.45, 0.15); g.add_color_stop_rgba(1, 0.05, 0.02, 0, 0.45)
        c.set_source(g); c.paint()
    elif kind in ("throne_room", "court"):
        _vgrad(c, W, 0, H * 0.68, (0.45, 0.12, 0.15), (0.3, 0.08, 0.1))
        for x in (W * 0.12, W * 0.88): _column(c, x, H * 0.05, H * 0.68, W * 0.1, (0.82, 0.76, 0.66), cap="plain")
        _banner(c, W * 0.3, H * 0.05, W * 0.1, H * 0.22, (0.2, 0.3, 0.6)); _banner(c, W * 0.7, H * 0.05, W * 0.1, H * 0.22, (0.2, 0.3, 0.6))
        _floor(c, W, H, H * 0.68, (0.6, 0.52, 0.45), "tiles")
        poly(c, [(W * 0.42, H * 0.68), (W * 0.58, H * 0.68), (W * 0.75, H), (W * 0.25, H)], (0.7, 0.12, 0.15), 4)    # carpet
    elif kind in ("balcony", "night"):
        _vgrad(c, W, 0, H * 0.6, (0.06, 0.08, 0.2), (0.15, 0.18, 0.35))
        for _ in range(80): c.set_source_rgba(1, 1, 1, rnd.uniform(0.4, 1)); c.new_path(); c.arc(rnd.uniform(0, W), rnd.uniform(0, H * 0.5), rnd.uniform(1, 3), 0, 7); c.fill()
        ellipse(c, W * 0.78, H * 0.12, W * 0.07, W * 0.07, (0.97, 0.96, 0.85), 0, stroke=False)
        g = cairo.RadialGradient(W * 0.78, H * 0.12, 10, W * 0.78, H * 0.12, W * 0.3); g.add_color_stop_rgba(0, 1, 1, 0.9, 0.35); g.add_color_stop_rgba(1, 1, 1, 0.9, 0)
        c.set_source(g); c.paint()
        for (px, pw) in ((W * 0.3, W * 0.3), (W * 0.55, W * 0.2)): poly(c, [(px - pw / 2, H * 0.6), (px, H * 0.6 - pw * 0.55), (px + pw / 2, H * 0.6)], (0.15, 0.17, 0.3), 3)
        _floor(c, W, H, H * 0.6, (0.6, 0.52, 0.42), "tiles")
        for k in range(9):   # balustrade
            xx = k * W / 8
            poly(c, [(xx - 18, H * 0.6), (xx + 18, H * 0.6), (xx + 22, H * 0.72), (xx - 22, H * 0.72)], (0.82, 0.76, 0.66), 4)
        poly(c, [(0, H * 0.58), (W, H * 0.58), (W, H * 0.61), (0, H * 0.61)], (0.88, 0.82, 0.72), 4)
    elif kind in ("battlefield", "field", "village"):
        _vgrad(c, W, 0, H * 0.55, (0.6, 0.72, 0.85), (0.88, 0.85, 0.75))
        for k in range(3):
            c.set_source_rgb(*[(0.45, 0.6, 0.38), (0.4, 0.55, 0.32), (0.36, 0.5, 0.28)][k]); c.new_path(); c.move_to(0, H * (0.5 + k * 0.04))
            for i in range(9): c.line_to(i * W / 8, H * (0.47 + k * 0.05) + rnd.uniform(-20, 20))
            c.line_to(W, H); c.line_to(0, H); c.close_path(); c.fill()
        _floor(c, W, H, H * 0.64, (0.45, 0.58, 0.3), "sand")
    elif kind == "bathhouse":
        _vgrad(c, W, 0, H * 0.68, (0.82, 0.86, 0.85), (0.7, 0.75, 0.75))
        for x in (W * 0.1, W * 0.9): _column(c, x, H * 0.05, H * 0.68, W * 0.1, (0.92, 0.9, 0.86), cap="plain")
        _arch_window(c, W * 0.5, H * 0.08, W * 0.18, H * 0.24, (0.8, 0.88, 0.95))
        _floor(c, W, H, H * 0.68, (0.75, 0.78, 0.78), "tiles")
        thing(c, "steam", W * 0.5, H * 0.65, 2.0, t)
    elif kind in ("versailles", "hall_of_mirrors"):
        _vgrad(c, W, 0, H * 0.68, (0.96, 0.9, 0.74), (0.88, 0.78, 0.58))
        n = 4
        for k in range(n):
            x = W * (0.125 + k * 0.25)
            # arched mirror with gold frame and soft reflections
            w = W * 0.15; h = H * 0.44; y = H * 0.14
            c.new_path(); c.move_to(x - w / 2 - 14, y + h + 10); c.line_to(x - w / 2 - 14, y + w / 2); c.arc(x, y + w / 2, w / 2 + 14, math.pi, 2 * math.pi); c.line_to(x + w / 2 + 14, y + h + 10); c.close_path(); fill_stroke(c, GOLD, 5)
            c.new_path(); c.move_to(x - w / 2, y + h); c.line_to(x - w / 2, y + w / 2); c.arc(x, y + w / 2, w / 2, math.pi, 2 * math.pi); c.line_to(x + w / 2, y + h); c.close_path(); fill_stroke(c, (0.72, 0.8, 0.86), 4)
            c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(14); c.new_path(); c.move_to(x - w * 0.3, y + h * 0.9); c.line_to(x + w * 0.1, y + h * 0.3); c.stroke()
            c.set_source_rgba(*INK, 0.35); c.set_line_width(3)
            for j in range(1, 4): c.new_path(); c.move_to(x - w / 2, y + w / 2 + j * (h - w / 2) / 4); c.line_to(x + w / 2, y + w / 2 + j * (h - w / 2) / 4); c.stroke()
            c.new_path(); c.move_to(x, y); c.line_to(x, y + h); c.stroke()
        for k in range(n + 1):   # gold pilasters
            x = W * (k * 0.25)
            poly(c, [(x - W * 0.02, H * 0.08), (x + W * 0.02, H * 0.08), (x + W * 0.02, H * 0.68), (x - W * 0.02, H * 0.68)], (0.9, 0.72, 0.35), 4)
        poly(c, [(0, 0), (W, 0), (W, H * 0.08), (0, H * 0.08)], (0.9, 0.72, 0.35), 4)
        for k in range(12): ellipse(c, W * (0.04 + k * 0.083), H * 0.04, 12, 12, (1, 0.86, 0.45), 3)
        for x in (W * 0.25, W * 0.75):   # chandeliers
            c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(x, 0); c.line_to(x, H * 0.06); c.stroke()
            ellipse(c, x, H * 0.09, W * 0.05, H * 0.025, GOLD, 4)
            for j in range(-3, 4):
                cx_ = x + j * W * 0.015; ellipse(c, cx_, H * 0.07, 6, 9, (1, 0.92, 0.55), 2)
                g = cairo.RadialGradient(cx_, H * 0.07, 2, cx_, H * 0.07, 60); g.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.4); g.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
                c.set_source(g); c.new_path(); c.arc(cx_, H * 0.07, 60, 0, 7); c.fill()
            for j in range(5): ellipse(c, x - W * 0.03 + j * W * 0.015, H * 0.12 + (j % 2) * 8, 5, 9, (0.85, 0.92, 1), 2)
        _floor(c, W, H, H * 0.68, (0.62, 0.42, 0.24), "tiles")
        g = cairo.RadialGradient(W * 0.5, H * 0.35, 50, W * 0.5, H * 0.4, H); g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.15); g.add_color_stop_rgba(1, 0.2, 0.1, 0, 0.3)
        c.set_source(g); c.paint()
    elif kind in ("versailles_outside", "versailles_gate"):
        _vgrad(c, W, 0, H * 0.4, (0.55, 0.75, 0.95), (0.88, 0.92, 0.96))
        # long palace facade with rows of windows and a central pavilion
        fy0, fy1 = H * 0.16, H * 0.58
        poly(c, [(0, fy1), (0, fy0 + H * 0.06), (W, fy0 + H * 0.06), (W, fy1)], (0.95, 0.86, 0.7), 5)
        poly(c, [(0, fy0 + H * 0.06), (W, fy0 + H * 0.06), (W, fy0), (0, fy0)], (0.35, 0.4, 0.5), 5)   # slate roof
        poly(c, [(W * 0.38, fy1), (W * 0.38, fy0 - H * 0.04), (W * 0.62, fy0 - H * 0.04), (W * 0.62, fy1)], (0.97, 0.9, 0.75), 5)
        poly(c, [(W * 0.36, fy0 - H * 0.04), (W * 0.5, fy0 - H * 0.12), (W * 0.64, fy0 - H * 0.04)], (0.35, 0.4, 0.5), 5)
        ellipse(c, W * 0.5, fy0 + H * 0.0, W * 0.025, W * 0.025, GOLD, 4)
        for row in range(3):
            for k in range(16):
                xx = W * (0.03 + k * 0.062); yy = fy0 + H * (0.09 + row * 0.115)
                poly(c, [(xx, yy), (xx + W * 0.03, yy), (xx + W * 0.03, yy + H * 0.08), (xx, yy + H * 0.08)], (0.45, 0.55, 0.68), 3)
                poly(c, [(xx - 4, yy - 6), (xx + W * 0.03 + 4, yy - 6), (xx + W * 0.03 + 4, yy), (xx - 4, yy)], GOLD, 2)
        _floor(c, W, H, fy1, (0.78, 0.72, 0.62), "sand")
        if kind == "versailles_gate":
            for k in range(4):
                c.save(); c.translate(W * (0.12 + k * 0.25), H * 0.74); thing(c, "palace_gate", 0, 0, H / 1300); c.restore()
    elif kind in ("royal_bedroom", "kings_bedroom"):
        _vgrad(c, W, 0, H * 0.68, (0.82, 0.6, 0.3), (0.7, 0.48, 0.22))
        for k in range(7): poly(c, [(W * (k * 0.16), H * 0.05), (W * (k * 0.16 + 0.012), H * 0.05), (W * (k * 0.16 + 0.012), H * 0.68), (W * (k * 0.16), H * 0.68)], GOLD, 2)
        # canopy bed in the back
        bx = W * 0.5
        poly(c, [(bx - W * 0.2, H * 0.06), (bx + W * 0.2, H * 0.06), (bx + W * 0.2, H * 0.13), (bx - W * 0.2, H * 0.13)], (0.7, 0.12, 0.18), 5)
        for k in range(8): ellipse(c, bx - W * 0.18 + k * W * 0.052, H * 0.13, W * 0.022, H * 0.018, GOLD, 3)
        for sx in (-1, 1): poly(c, [(bx + sx * W * 0.2, H * 0.13), (bx + sx * W * 0.13, H * 0.13), (bx + sx * W * 0.16, H * 0.6), (bx + sx * W * 0.22, H * 0.6)], (0.75, 0.14, 0.2), 5)
        poly(c, [(bx - W * 0.13, H * 0.13), (bx + W * 0.13, H * 0.13), (bx + W * 0.13, H * 0.5), (bx - W * 0.13, H * 0.5)], (0.95, 0.88, 0.7), 4)
        poly(c, [(bx - W * 0.17, H * 0.5), (bx + W * 0.17, H * 0.5), (bx + W * 0.17, H * 0.6), (bx - W * 0.17, H * 0.6)], (0.97, 0.95, 0.9), 5)
        # gilded balustrade separating the bed from the crowd
        for k in range(15):
            xx = W * (0.05 + k * 0.064)
            poly(c, [(xx - 9, H * 0.6), (xx + 9, H * 0.6), (xx + 12, H * 0.69), (xx - 12, H * 0.69)], GOLD, 3)
        poly(c, [(0, H * 0.585), (W, H * 0.585), (W, H * 0.605), (0, H * 0.605)], GOLD, 4)
        _floor(c, W, H, H * 0.69, (0.6, 0.4, 0.22), "tiles")
        g = cairo.RadialGradient(W * 0.5, H * 0.4, 50, W * 0.5, H * 0.4, H); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.12); g.add_color_stop_rgba(1, 0.1, 0.03, 0, 0.4)
        c.set_source(g); c.paint()
    elif kind in ("marble_stable", "stable"):
        _vgrad(c, W, 0, fl, (0.93, 0.91, 0.88), (0.8, 0.78, 0.75))
        for k in range(14):
            x0 = rnd.uniform(0, W); c.set_source_rgba(0.55, 0.55, 0.6, 0.35); c.set_line_width(3); c.new_path(); c.move_to(x0, rnd.uniform(0, fl * 0.3))
            c.curve_to(x0 + rnd.uniform(-80, 80), fl * 0.4, x0 + rnd.uniform(-80, 80), fl * 0.6, x0 + rnd.uniform(-60, 60), fl); c.stroke()
        for x in (W * 0.07, W * 0.93): _column(c, x, H * 0.08, fl, W * 0.11, (0.95, 0.93, 0.9), cap="ionic")
        _banner(c, W * 0.5, H * 0.08, W * 0.22, H * 0.16, (0.5, 0.12, 0.45))
        _floor(c, W, H, fl, (0.86, 0.72, 0.4), "planks")
        for k in range(40):
            x0 = rnd.uniform(0, W); y0 = rnd.uniform(fl + 10, H); c.set_source_rgba(0.95, 0.82, 0.4, 0.8); c.set_line_width(4); c.new_path(); c.move_to(x0, y0); c.line_to(x0 + rnd.uniform(-40, 40), y0 + rnd.uniform(-12, 12)); c.stroke()
        g = cairo.RadialGradient(W * 0.5, H * 0.35, 50, W * 0.5, H * 0.4, H); g.add_color_stop_rgba(0, 1, 0.88, 0.6, 0.08); g.add_color_stop_rgba(1, 0.06, 0.03, 0, 0.4)
        c.set_source(g); c.paint()
    elif kind in ("balmoral", "highlands"):                              # Scottish castle with turrets under grey hills
        _vgrad(c, W, 0, H * 0.6, (0.62, 0.7, 0.8), (0.86, 0.88, 0.88))
        for k, (col_, y0) in enumerate((((0.45, 0.5, 0.55), 0.42), ((0.38, 0.5, 0.38), 0.5))):
            c.set_source_rgb(*col_); c.new_path(); c.move_to(0, H * y0)
            for i in range(7): c.line_to(i * W / 6, H * (y0 - 0.08 * ((i + k) % 2)) + rnd.uniform(-20, 20))
            c.line_to(W, H); c.line_to(0, H); c.close_path(); c.fill()
        cx = W * 0.62; base = H * 0.6
        poly(c, [(cx - W * 0.2, base), (cx + W * 0.16, base), (cx + W * 0.16, base - H * 0.22), (cx - W * 0.2, base - H * 0.22)], (0.85, 0.82, 0.74), 5)
        poly(c, [(cx + W * 0.1, base), (cx + W * 0.2, base), (cx + W * 0.2, base - H * 0.36), (cx + W * 0.1, base - H * 0.36)], (0.88, 0.85, 0.77), 5)
        poly(c, [(cx + W * 0.09, base - H * 0.36), (cx + W * 0.21, base - H * 0.36), (cx + W * 0.15, base - H * 0.44)], (0.4, 0.42, 0.5), 5)
        for tx in (cx - W * 0.2, cx + W * 0.16):
            poly(c, [(tx - W * 0.02, base - H * 0.22), (tx + W * 0.02, base - H * 0.22), (tx + W * 0.02, base - H * 0.28), (tx - W * 0.02, base - H * 0.28)], (0.88, 0.85, 0.77), 4)
            poly(c, [(tx - W * 0.025, base - H * 0.28), (tx + W * 0.025, base - H * 0.28), (tx, base - H * 0.33)], (0.4, 0.42, 0.5), 4)
        for k in range(6): poly(c, [(cx - W * 0.18 + k * W * 0.055, base - H * 0.15), (cx - W * 0.16 + k * W * 0.055, base - H * 0.15), (cx - W * 0.16 + k * W * 0.055, base - H * 0.08), (cx - W * 0.18 + k * W * 0.055, base - H * 0.08)], (0.5, 0.6, 0.75), 3)
        c.set_source_rgb(0.62, 0.42, 0.62)
        for k in range(30): ellipse(c, rnd.uniform(0, W), rnd.uniform(H * 0.7, H), 14, 8, (0.62, 0.4, 0.62), 0, stroke=False)
        c.set_source_rgb(0.4, 0.55, 0.32); c.rectangle(0, H * 0.66, W, H * 0.34); c.fill()
        for k in range(40): ellipse(c, rnd.uniform(0, W), rnd.uniform(H * 0.68, H), 16, 9, (0.6, 0.38, 0.6), 0, stroke=False)
    elif kind in ("tartan_room", "balmoral_room"):                        # tartan everywhere: walls, curtains, carpet
        _vgrad(c, W, 0, fl, (0.75, 0.2, 0.2), (0.6, 0.15, 0.15))
        def tartan(x0, y0, x1, y1, base):
            c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
            c.set_source_rgb(*base); c.paint()
            for i in range(int((x1 - x0) / 60) + 2):
                c.set_source_rgba(0.1, 0.25, 0.15, 0.45); c.rectangle(x0 + i * 60, y0, 22, y1 - y0); c.fill()
                c.set_source_rgba(1, 0.95, 0.6, 0.35); c.rectangle(x0 + i * 60 + 35, y0, 4, y1 - y0); c.fill()
            for j in range(int((y1 - y0) / 60) + 2):
                c.set_source_rgba(0.1, 0.25, 0.15, 0.45); c.rectangle(x0, y0 + j * 60, x1 - x0, 22); c.fill()
                c.set_source_rgba(1, 0.95, 0.6, 0.35); c.rectangle(x0, y0 + j * 60 + 35, x1 - x0, 4); c.fill()
            c.restore()
        tartan(0, 0, W, fl, (0.72, 0.18, 0.18))
        poly(c, [(W * 0.38, H * 0.08), (W * 0.62, H * 0.08), (W * 0.62, H * 0.5), (W * 0.38, H * 0.5)], (0.85, 0.9, 0.95), 6)
        c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.move_to(W * 0.5, H * 0.08); c.line_to(W * 0.5, H * 0.5); c.move_to(W * 0.38, H * 0.29); c.line_to(W * 0.62, H * 0.29); c.stroke()
        for k in range(8): ellipse(c, W * (0.41 + k * 0.03), H * (0.12 + (k % 3) * 0.1), 18, 12, (1, 1, 1), 0, stroke=False)
        for x0 in (W * 0.3, W * 0.62): tartan(x0, H * 0.05, x0 + W * 0.08, H * 0.55, (0.2, 0.35, 0.55))
        tartan(0, fl, W, H, (0.2, 0.4, 0.3))
        c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.move_to(0, fl); c.line_to(W, fl); c.stroke()
        thing(c, "thistle", W * 0.12, fl - H * 0.02, W / 1920 * 0.9, t)
    elif kind in ("victorian_parlour", "lecture_hall"):
        _vgrad(c, W, 0, fl, (0.45, 0.2, 0.18), (0.32, 0.14, 0.12))
        for k in range(9):
            x = W * (0.05 + k * 0.115); c.set_source_rgba(0.95, 0.78, 0.4, 0.12); c.rectangle(x, 0, W * 0.04, fl); c.fill()
        poly(c, [(0, fl - H * 0.12), (W, fl - H * 0.12), (W, fl), (0, fl)], (0.36, 0.22, 0.14), 4)
        for k, x in enumerate((W * 0.2, W * 0.8)):
            poly(c, [(x - W * 0.09, H * 0.1), (x + W * 0.09, H * 0.1), (x + W * 0.09, H * 0.3), (x - W * 0.09, H * 0.3)], (0.75, 0.6, 0.3), 6)
            poly(c, [(x - W * 0.07, H * 0.12), (x + W * 0.07, H * 0.12), (x + W * 0.07, H * 0.28), (x - W * 0.07, H * 0.28)], [(0.45, 0.55, 0.45), (0.5, 0.45, 0.35)][k], 3)
        c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(W * 0.5, 0); c.line_to(W * 0.5, H * 0.08); c.stroke()
        for k in range(5): ellipse(c, W * (0.42 + k * 0.04), H * 0.09, W * 0.012, H * 0.012, (1, 0.9, 0.5), 3)
        poly(c, [(W * 0.38, H * 0.085), (W * 0.62, H * 0.085), (W * 0.6, H * 0.095), (W * 0.4, H * 0.095)], (0.85, 0.7, 0.3), 3)
        _floor(c, W, H, fl, (0.42, 0.26, 0.16), "planks")
        g = cairo.RadialGradient(W * 0.5, H * 0.3, 50, W * 0.5, H * 0.4, H); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.12); g.add_color_stop_rgba(1, 0.05, 0.02, 0, 0.45)
        c.set_source(g); c.paint()
    elif kind in ("greenhouse", "pinery"):
        _vgrad(c, W, 0, fl, (0.75, 0.88, 0.95), (0.9, 0.95, 0.92))
        c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(10)
        for k in range(9): c.new_path(); c.move_to(W * k / 8, 0); c.line_to(W * k / 8, fl); c.stroke()
        for k in range(1, 5): c.new_path(); c.move_to(0, fl * k / 5); c.line_to(W, fl * k / 5); c.stroke()
        c.set_source_rgb(*INK); c.set_line_width(5)
        for k in range(9): c.new_path(); c.move_to(W * k / 8, 0); c.line_to(W * k / 8, fl); c.stroke()
        _floor(c, W, H, fl, (0.5, 0.36, 0.22), "planks")
        poly(c, [(0, fl - H * 0.02), (W, fl - H * 0.02), (W, fl + H * 0.06), (0, fl + H * 0.06)], (0.45, 0.3, 0.18), 5)
        for k in range(7):
            c.save(); c.translate(W * (0.07 + k * 0.145), fl + H * 0.005); thing(c, "pineapple", 0, 0, H / 3400); c.restore()
        _light_rays(c, W, H, W * 0.8, 0, 4, 0.12, t)
    elif kind in ("latrine", "roman_toilet"):
        _vgrad(c, W, 0, H * 0.66, (0.86, 0.78, 0.64), (0.72, 0.62, 0.48))
        for k in range(6):   # painted wall panels
            x = W * (0.02 + k * 0.17); poly(c, [(x, H * 0.12), (x + W * 0.15, H * 0.12), (x + W * 0.15, H * 0.42), (x, H * 0.42)], [(0.62, 0.2, 0.15), (0.85, 0.7, 0.4)][k % 2], 4)
        c.save(); c.translate(W * 0.5, H * 0.44); thing(c, "fortuna", 0, 0, H / 1300); c.restore()
        _arch_window(c, W * 0.15, H * 0.02, W * 0.06, H * 0.08, (0.8, 0.88, 0.95)); _arch_window(c, W * 0.85, H * 0.02, W * 0.06, H * 0.08, (0.8, 0.88, 0.95))
        _floor(c, W, H, H * 0.66, (0.7, 0.66, 0.6), "tiles")
        g = cairo.RadialGradient(W * 0.5, H * 0.4, 50, W * 0.5, H * 0.4, H); g.add_color_stop_rgba(0, 1, 0.85, 0.55, 0.06); g.add_color_stop_rgba(1, 0.05, 0.03, 0, 0.42)
        c.set_source(g); c.paint()
    elif kind in ("garum_factory", "fish_factory"):
        _vgrad(c, W, 0, H * 0.5, (0.6, 0.8, 0.95), (0.9, 0.92, 0.9))
        c.set_source_rgb(0.3, 0.55, 0.75); c.new_path(); c.rectangle(0, H * 0.42, W, H * 0.12); c.fill()
        _floor(c, W, H, H * 0.54, (0.82, 0.74, 0.58), "sand")
        for k in range(4):
            x = W * (0.12 + k * 0.25); poly(c, [(x - W * 0.1, H * 0.86), (x - W * 0.1, H * 0.66), (x + W * 0.1, H * 0.66), (x + W * 0.1, H * 0.86)], (0.78, 0.74, 0.68), 5)
            ellipse(c, x, H * 0.66, W * 0.1, H * 0.025, (0.62, 0.45, 0.25), 4)
    elif kind in ("corridor", "staircase"):
        _vgrad(c, W, 0, H * 0.68, (0.78, 0.72, 0.6), (0.6, 0.54, 0.44))
        for k in range(3):
            x = W * (0.18 + k * 0.32); w = W * 0.2; h = H * 0.5; y = H * 0.12
            c.new_path(); c.move_to(x - w / 2, y + h); c.line_to(x - w / 2, y + w / 2); c.arc(x, y + w / 2, w / 2, math.pi, 2 * math.pi); c.line_to(x + w / 2, y + h); c.close_path()
            fill_stroke(c, (0.32, 0.27, 0.22), 5)
        if kind == "staircase":
            for k in range(8):
                yy = H * (0.68 + k * 0.04); poly(c, [(W * (0.55 - k * 0.03), yy), (W, yy), (W, yy + H * 0.04), (W * (0.55 - k * 0.03), yy + H * 0.04)], shade((0.8, 0.76, 0.7), 1 - k * 0.03), 4)
            poly(c, [(0, H * 0.68), (W * 0.55, H * 0.68), (W * 0.3, H), (0, H)], (0.7, 0.66, 0.6), 4)
        else:
            _floor(c, W, H, H * 0.68, (0.7, 0.66, 0.6), "tiles")
        for x in (W * 0.02, W * 0.98):
            c.save(); c.translate(x, H * 0.42); thing(c, "candle", 0, 0, 0.7, t); c.restore()
        g = cairo.RadialGradient(W * 0.5, H * 0.45, 50, W * 0.5, H * 0.45, H); g.add_color_stop_rgba(0, 1, 0.8, 0.45, 0.08); g.add_color_stop_rgba(1, 0.05, 0.03, 0, 0.5)
        c.set_source(g); c.paint()
    elif kind in ("prison", "cell"):
        _stone_wall(c, W, 0, H * 0.68, (0.55, 0.53, 0.5), rnd, 150, 70)
        x0, y0, w, h = W * 0.62, H * 0.12, W * 0.26, H * 0.18          # barred window with daylight
        poly(c, [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], (0.75, 0.85, 0.95), 6)
        for k in range(5): poly(c, [(x0 + w * (0.12 + k * 0.19), y0), (x0 + w * (0.12 + k * 0.19) + 12, y0), (x0 + w * (0.12 + k * 0.19) + 12, y0 + h), (x0 + w * (0.12 + k * 0.19), y0 + h)], (0.3, 0.3, 0.33), 3)
        _light_rays(c, W, H, x0, y0 + h, n=3, a=0.12, t=t)
        for k in range(4):                                           # chains on the wall
            c.set_source_rgb(0.3, 0.3, 0.32); c.set_line_width(6); c.new_path(); c.arc(W * 0.12, H * (0.22 + k * 0.035), 14, 0, 7); c.stroke()
        _floor(c, W, H, H * 0.68, (0.45, 0.42, 0.38), "tiles")
        for k in range(30): c.set_source_rgb(0.82, 0.7, 0.35); c.set_line_width(3); xx = rnd.uniform(0, W); yy = rnd.uniform(H * 0.7, H); c.new_path(); c.move_to(xx, yy); c.line_to(xx + rnd.uniform(-30, 30), yy - rnd.uniform(5, 15)); c.stroke()
        g = cairo.RadialGradient(W * 0.6, H * 0.4, 50, W * 0.5, H * 0.5, H); g.add_color_stop_rgba(0, 1, 0.85, 0.55, 0.1); g.add_color_stop_rgba(1, 0.03, 0.02, 0.05, 0.55)
        c.set_source(g); c.paint()
    elif kind in ("swedish_palace", "rococo"):
        _vgrad(c, W, 0, H * 0.68, (0.82, 0.86, 0.9), (0.68, 0.74, 0.8))
        for k in range(4):
            x = W * (0.06 + k * 0.3); poly(c, [(x, H * 0.08), (x + W * 0.2, H * 0.08), (x + W * 0.2, H * 0.6), (x, H * 0.6)], (0.9, 0.92, 0.95), 5)
            c.set_source_rgb(*GOLD); c.set_line_width(6); c.new_path(); c.rectangle(x + 15, H * 0.08 + 15, W * 0.2 - 30, H * 0.52 - 30); c.stroke()
            ellipse(c, x + W * 0.1, H * 0.16, 28, 20, GOLD, 3)
        _floor(c, W, H, H * 0.68, (0.62, 0.45, 0.3), "planks")
        g = cairo.RadialGradient(W * 0.5, H * 0.4, 50, W * 0.5, H * 0.5, H); g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.12); g.add_color_stop_rgba(1, 0.05, 0.03, 0.02, 0.4)
        c.set_source(g); c.paint()
    elif kind in ("chinese_palace", "forbidden_city", "ming_palace"):
        _vgrad(c, W, 0, H * 0.68, (0.78, 0.2, 0.16), (0.6, 0.13, 0.1))
        for x in (W * 0.1, W * 0.37, W * 0.63, W * 0.9):                    # red lacquer columns with gold bands
            poly(c, [(x - W * 0.04, H * 0.06), (x + W * 0.04, H * 0.06), (x + W * 0.04, H * 0.68), (x - W * 0.04, H * 0.68)], (0.72, 0.1, 0.1), 5)
            for yy in (H * 0.1, H * 0.62): poly(c, [(x - W * 0.045, yy), (x + W * 0.045, yy), (x + W * 0.045, yy + H * 0.02), (x - W * 0.045, yy + H * 0.02)], GOLD, 4)
        poly(c, [(0, 0), (W, 0), (W, H * 0.06), (0, H * 0.06)], (0.2, 0.45, 0.4), 5)                   # painted beam
        for k in range(12): ellipse(c, W * (0.04 + k * 0.085), H * 0.03, W * 0.02, H * 0.012, GOLD, 3)
        for x in (W * 0.235, W * 0.765):                                    # red lanterns
            c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(x, H * 0.06); c.line_to(x, H * 0.14); c.stroke()
            ellipse(c, x, H * 0.18, W * 0.05, H * 0.04, (0.9, 0.2, 0.15), 5)
            poly(c, [(x - W * 0.02, H * 0.215), (x + W * 0.02, H * 0.215), (x + W * 0.02, H * 0.23), (x - W * 0.02, H * 0.23)], GOLD, 3)
            g = cairo.RadialGradient(x, H * 0.18, 5, x, H * 0.18, W * 0.2); g.add_color_stop_rgba(0, 1, 0.75, 0.3, 0.35); g.add_color_stop_rgba(1, 1, 0.6, 0.2, 0); c.set_source(g); c.paint()
        poly(c, [(W * 0.3, H * 0.3), (W * 0.7, H * 0.3), (W * 0.7, H * 0.5), (W * 0.3, H * 0.5)], (0.95, 0.85, 0.55), 6)    # gold dragon panel
        c.set_source_rgb(0.85, 0.6, 0.15); c.set_line_width(14); c.new_path(); c.move_to(W * 0.34, H * 0.45)
        c.curve_to(W * 0.42, H * 0.3, W * 0.5, H * 0.5, W * 0.58, H * 0.34); c.curve_to(W * 0.62, H * 0.3, W * 0.66, H * 0.38, W * 0.66, H * 0.42); c.stroke()
        ellipse(c, W * 0.66, H * 0.42, W * 0.025, W * 0.02, (0.85, 0.6, 0.15), 4)
        _floor(c, W, H, H * 0.68, (0.55, 0.5, 0.45), "tiles")
        g = cairo.RadialGradient(W * 0.5, H * 0.45, 50, W * 0.5, H * 0.5, H); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.12); g.add_color_stop_rgba(1, 0.05, 0.02, 0.02, 0.45)
        c.set_source(g); c.paint()
    elif kind in ("hellespont", "hellespont_storm"):     # narrow strait: far shore with hills, blue water, sandy near beach
        st = kind == "hellespont_storm"
        _vgrad(c, W, 0, H * 0.4, (0.2, 0.22, 0.32) if st else (0.42, 0.66, 0.88), (0.45, 0.48, 0.55) if st else (0.95, 0.9, 0.75))
        for k in range(7 if st else 4): ellipse(c, rnd.uniform(0, W), rnd.uniform(H * 0.04, H * 0.24), W * (0.2 if st else 0.13), H * 0.028, (0.32, 0.34, 0.42) if st else (1, 0.99, 0.96), 0, stroke=False)
        blob(c, [(-60, H * 0.43), (-40, H * 0.36), (W * 0.2, H * 0.31), (W * 0.42, H * 0.355), (W * 0.7, H * 0.30), (W + 60, H * 0.35), (W + 80, H * 0.43)], (0.35, 0.4, 0.36) if st else (0.6, 0.66, 0.42), 5, 0.5)
        _vgrad(c, W, H * 0.41, H, (0.2, 0.36, 0.46) if st else (0.22, 0.56, 0.74), (0.08, 0.2, 0.3) if st else (0.12, 0.36, 0.55))
        c.set_source_rgba(1, 1, 1, 0.45); c.set_line_width(5)
        for k in range(30):
            x0 = rnd.uniform(0, W); yy = rnd.uniform(H * 0.43, H * 0.8); ww = rnd.uniform(40, 120) * (0.5 + yy / H)
            c.new_path(); c.move_to(x0, yy); c.curve_to(x0 + ww * 0.3, yy - (26 if st else 12), x0 + ww * 0.6, yy - (26 if st else 12), x0 + ww, yy); c.stroke()
        blob(c, [(-80, H * 1.1), (-80, H * 0.83), (W * 0.3, H * 0.8), (W * 0.7, H * 0.825), (W + 80, H * 0.79), (W + 80, H * 1.1)], (0.6, 0.55, 0.42) if st else (0.93, 0.82, 0.58), 6, 0.5)
        if st:
            c.set_source_rgba(0.8, 0.88, 1, 0.4); c.set_line_width(4)
            for k in range(70): x0 = rnd.uniform(0, W * 1.1); yy = rnd.uniform(0, H); c.new_path(); c.move_to(x0, yy); c.line_to(x0 - 24, yy + 70); c.stroke()
    elif kind == "edo_street":       # wooden Edo townhouses, tiled roofs, paper lanterns, Mount Fuji
        _vgrad(c, W, 0, H * 0.6, (0.5, 0.74, 0.92), (0.98, 0.9, 0.78))
        poly(c, [(W * 0.18, H * 0.5), (W * 0.42, H * 0.2), (W * 0.47, H * 0.205), (W * 0.52, H * 0.2), (W * 0.8, H * 0.5)], (0.45, 0.55, 0.72), 5)
        poly(c, [(W * 0.34, H * 0.3), (W * 0.42, H * 0.2), (W * 0.47, H * 0.205), (W * 0.52, H * 0.2), (W * 0.612, H * 0.3), (W * 0.55, H * 0.28), (W * 0.49, H * 0.31), (W * 0.43, H * 0.28)], (0.99, 0.99, 1), 4)
        for sx in (0, 1):
            for k in range(2):
                w0 = W * (0.36 - k * 0.1); top = H * (0.3 + k * 0.08); x0 = 0 if sx == 0 else W - w0
                off = (W * 0.0 if k == 0 else W * 0.26) * (1 if sx == 0 else -1)
                if k == 0: continue
                poly(c, [(x0 + off, H * 0.68), (x0 + off + w0, H * 0.68), (x0 + off + w0, top), (x0 + off, top)], (0.6, 0.44, 0.29), 5)
                poly(c, [(x0 + off - 26, top), (x0 + off + w0 + 26, top), (x0 + off + w0 - 20, top - H * 0.035), (x0 + off + 20, top - H * 0.035)], (0.35, 0.38, 0.46), 5)
            w0 = W * 0.33; top = H * 0.27; x0 = 0 if sx == 0 else W - w0
            poly(c, [(x0, H * 0.68), (x0 + w0, H * 0.68), (x0 + w0, top), (x0, top)], (0.68, 0.5, 0.32), 6)
            for j in range(4):      # shoji lattice
                wx = x0 + w0 * 0.1 + j * w0 * 0.2; poly(c, [(wx, H * 0.64), (wx + w0 * 0.18, H * 0.64), (wx + w0 * 0.18, H * 0.43), (wx, H * 0.43)], (0.98, 0.94, 0.82), 4)
                c.set_source_rgb(0.4, 0.27, 0.16); c.set_line_width(4)
                for q in range(1, 5): c.new_path(); c.move_to(wx, H * (0.43 + q * 0.042)); c.line_to(wx + w0 * 0.18, H * (0.43 + q * 0.042)); c.stroke()
            poly(c, [(x0 - 30, top + 6), (x0 + w0 + 30, top + 6), (x0 + w0 - 10, top - H * 0.055), (x0 + 10, top - H * 0.055)], (0.3, 0.33, 0.42), 6)
            c.set_source_rgb(0.2, 0.22, 0.3); c.set_line_width(6)
            for j in range(9): c.new_path(); c.move_to(x0 + 10 + j * (w0 - 20) / 8, top - H * 0.052); c.line_to(x0 - 20 + j * (w0 + 40) / 8, top + 2); c.stroke()
            lx = x0 + w0 * (0.9 if sx == 0 else 0.1)
            c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(lx, top); c.line_to(lx, top + H * 0.025); c.stroke()
            ellipse(c, lx, top + H * 0.052, W * 0.035, H * 0.028, (0.9, 0.25, 0.18), 5)
        _floor(c, W, H, H * 0.66, (0.82, 0.72, 0.54), "sand")
    elif kind == "edo_farm":         # fields outside Edo with Mount Fuji and a thatched hut
        _vgrad(c, W, 0, H * 0.5, (0.5, 0.74, 0.92), (0.98, 0.92, 0.8))
        poly(c, [(W * 0.3, H * 0.46), (W * 0.6, H * 0.2), (W * 0.65, H * 0.205), (W * 0.7, H * 0.2), (W * 1.02, H * 0.46)], (0.45, 0.55, 0.72), 5)
        poly(c, [(W * 0.49, H * 0.295), (W * 0.6, H * 0.2), (W * 0.65, H * 0.205), (W * 0.7, H * 0.2), (W * 0.815, H * 0.295), (W * 0.73, H * 0.275), (W * 0.66, H * 0.305), (W * 0.58, H * 0.275)], (0.99, 0.99, 1), 4)
        c.set_source_rgb(0.5, 0.66, 0.36); c.rectangle(0, H * 0.44, W, H * 0.56); c.fill()
        poly(c, [(W * 0.04, H * 0.5), (W * 0.3, H * 0.5), (W * 0.3, H * 0.43), (W * 0.04, H * 0.43)], (0.66, 0.5, 0.32), 5); poly(c, [(-W * 0.02, H * 0.435), (W * 0.36, H * 0.435), (W * 0.27, H * 0.355), (W * 0.07, H * 0.355)], (0.8, 0.66, 0.36), 5)
        for k in range(8):
            yy = H * (0.52 + k * 0.065); c.set_source_rgb(*((0.5, 0.36, 0.22) if k % 2 else (0.56, 0.41, 0.26))); c.rectangle(0, yy, W, H * 0.07); c.fill()
            c.set_source_rgba(*INK, 0.35); c.set_line_width(4); c.new_path(); c.move_to(0, yy); c.line_to(W, yy + 6); c.stroke()
    elif kind == "modern_bathroom":
        _vgrad(c, W, 0, fl, (0.78, 0.9, 0.93), (0.68, 0.83, 0.88))
        c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(5)
        for k in range(13): c.new_path(); c.move_to(0, k * fl / 12); c.line_to(W, k * fl / 12); c.stroke()
        for k in range(9): c.new_path(); c.move_to(k * W / 8, 0); c.line_to(k * W / 8, fl); c.stroke()
        poly(c, [(W * 0.64, H * 0.16), (W * 0.9, H * 0.16), (W * 0.9, H * 0.34), (W * 0.64, H * 0.34)], (0.9, 0.97, 1), 6)
        _floor(c, W, H, fl, (0.6, 0.66, 0.72), "tiles")
    elif kind in ("sea", "east_sea", "ocean"):                          # open sea under a dramatic sky
        _vgrad(c, W, 0, H * 0.55, (0.45, 0.6, 0.78), (0.85, 0.85, 0.8))
        for k in range(5): ellipse(c, rnd.uniform(0, W), rnd.uniform(H * 0.05, H * 0.35), W * 0.12, H * 0.025, (0.97, 0.96, 0.93), 0, stroke=False)
        poly(c, [(W * 0.6, H * 0.55), (W * 0.72, H * 0.47), (W * 0.8, H * 0.5), (W * 0.9, H * 0.45), (W * 1.0, H * 0.55)], (0.45, 0.55, 0.6), 4)
        _vgrad(c, W, H * 0.55, H, (0.2, 0.45, 0.62), (0.1, 0.28, 0.42))
        c.set_source_rgba(1, 1, 1, 0.45); c.set_line_width(5)
        for k in range(26):
            x0 = rnd.uniform(0, W); yy = rnd.uniform(H * 0.57, H * 0.98); ww = rnd.uniform(40, 120) * (0.6 + yy / H)
            c.new_path(); c.move_to(x0, yy); c.curve_to(x0 + ww * 0.3, yy - 12, x0 + ww * 0.6, yy - 12, x0 + ww, yy); c.stroke()
    elif kind in ("aztec", "tenochtitlan", "aztec_market"):           # Tenochtitlan: stepped temple, lake, market awnings
        _vgrad(c, W, 0, H * 0.62, (0.55, 0.75, 0.92), (0.95, 0.88, 0.7))
        for k in range(3): ellipse(c, rnd.uniform(0, W), rnd.uniform(H * 0.05, H * 0.2), W * 0.1, H * 0.02, (1, 1, 1), 0, stroke=False)
        poly(c, [(0, H * 0.5), (W * 0.15, H * 0.36), (W * 0.3, H * 0.47), (W * 0.45, H * 0.4), (W * 0.6, H * 0.5)], (0.45, 0.55, 0.5), 4)
        bx = W * 0.62; bw = W * 0.5
        for k in range(5):
            ww = bw * (1 - k * 0.16); yy = H * 0.6 - k * H * 0.045
            poly(c, [(bx - ww / 2, yy), (bx + ww / 2, yy), (bx + ww / 2, yy - H * 0.045), (bx - ww / 2, yy - H * 0.045)], (0.85, 0.75, 0.6), 4)
        poly(c, [(bx - W * 0.03, H * 0.6), (bx + W * 0.03, H * 0.6), (bx + W * 0.03, H * 0.42), (bx - W * 0.03, H * 0.42)], (0.75, 0.62, 0.48), 3)
        for sx, colr in ((bx - W * 0.08, (0.75, 0.2, 0.15)), (bx + W * 0.08, (0.2, 0.45, 0.7))):
            poly(c, [(sx - W * 0.06, H * 0.375), (sx + W * 0.06, H * 0.375), (sx + W * 0.06, H * 0.32), (sx - W * 0.06, H * 0.32)], colr, 4)
            poly(c, [(sx - W * 0.07, H * 0.32), (sx, H * 0.29), (sx + W * 0.07, H * 0.32)], (0.9, 0.85, 0.75), 4)
        _vgrad(c, W, H * 0.6, H * 0.64, (0.35, 0.6, 0.65), (0.3, 0.55, 0.6))
        _floor(c, W, H, H * 0.64, (0.82, 0.7, 0.5), "sand")
        for k, (ax, colr) in enumerate(((W * 0.12, (0.9, 0.5, 0.2)), (W * 0.88, (0.85, 0.25, 0.3)))):
            poly(c, [(ax - W * 0.16, H * 0.56), (ax + W * 0.16, H * 0.56), (ax + W * 0.13, H * 0.6), (ax - W * 0.13, H * 0.6)], colr, 4)
            for px in (ax - W * 0.12, ax + W * 0.12): c.set_source_rgb(*INK); c.set_line_width(6); c.new_path(); c.move_to(px, H * 0.6); c.line_to(px, H * 0.68); c.stroke()
        g = cairo.RadialGradient(W * 0.5, H * 0.4, 50, W * 0.5, H * 0.5, H); g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.1); g.add_color_stop_rgba(1, 0.1, 0.05, 0.02, 0.35); c.set_source(g); c.paint()
    elif kind in ("bean_field",):                                       # field of bean plants under a blue sky
        _vgrad(c, W, 0, H * 0.55, (0.5, 0.75, 0.95), (0.92, 0.92, 0.82))
        poly(c, [(0, H * 0.5), (W * 0.3, H * 0.42), (W * 0.6, H * 0.46), (W, H * 0.4), (W, H * 0.56), (0, H * 0.56)], (0.55, 0.62, 0.45), 4)
        _floor(c, W, H, H * 0.56, (0.62, 0.5, 0.32), "sand")
        for row in range(5):
            yy = H * (0.6 + row * 0.085); sc2 = W / 1920 * (0.55 + row * 0.22)
            for k in range(12 - row):
                thing(c, "bean_plant", (k + 0.5 + (row % 2) * 0.5) * W / (12 - row), yy, sc2, t)
    elif kind in ("pnyx",):                                             # Pnyx hill: stone speaker's platform, Acropolis behind
        _vgrad(c, W, 0, H * 0.6, (0.45, 0.7, 0.95), (0.92, 0.9, 0.85))
        poly(c, [(0, H * 0.45), (W * 0.2, H * 0.38), (W * 0.35, H * 0.37), (W * 0.42, H * 0.45)], (0.7, 0.65, 0.5), 4)
        tx = W * 0.28
        for k in range(6): poly(c, [(tx - W * 0.08 + k * W * 0.032, H * 0.37), (tx - W * 0.08 + k * W * 0.032 + 6, H * 0.37), (tx - W * 0.08 + k * W * 0.032 + 6, H * 0.33), (tx - W * 0.08 + k * W * 0.032, H * 0.33)], (0.95, 0.93, 0.85), 2)
        poly(c, [(tx - W * 0.09, H * 0.33), (tx, H * 0.305), (tx + W * 0.09, H * 0.33)], (0.95, 0.93, 0.85), 3)
        c.new_path(); c.move_to(0, H * 0.62); c.curve_to(W * 0.3, H * 0.5, W * 0.7, H * 0.5, W, H * 0.6); c.line_to(W, H); c.line_to(0, H); c.close_path(); fill_stroke(c, (0.68, 0.62, 0.45), 4)
        poly(c, [(W * 0.42, H * 0.6), (W * 0.58, H * 0.6), (W * 0.56, H * 0.5), (W * 0.44, H * 0.5)], (0.82, 0.78, 0.7), 5)   # bema
        for k in range(3): poly(c, [(W * (0.46 + k * 0.0), H * (0.6 - k * 0.033)), (W * 0.54, H * (0.6 - k * 0.033)), (W * 0.54, H * (0.6 - k * 0.033) - 4), (W * 0.46, H * (0.6 - k * 0.033) - 4)], (0.7, 0.66, 0.58), 2)
        rnd2 = random.Random(9)
        for _ in range(60):
            xx = rnd2.uniform(0, W); yy = rnd2.uniform(H * 0.66, H * 0.95)
            if abs(xx - W * 0.5) < W * 0.12 and yy < H * 0.75: continue
            ellipse(c, xx, yy, 10, 10, rnd2.choice([(0.85, 0.65, 0.5), (0.75, 0.55, 0.4)]), 2); poly(c, [(xx - 12, yy + 10), (xx + 12, yy + 10), (xx + 14, yy + 36), (xx - 14, yy + 36)], rnd2.choice([(0.95, 0.93, 0.88), (0.85, 0.75, 0.6), (0.6, 0.45, 0.35)]), 2)
    elif kind in ("mess_hall", "sparta"):                               # Spartan mess hall: plain stone, long table, shields on the wall
        _stone_wall(c, W, 0, H * 0.66, (0.72, 0.62, 0.5), rnd)
        for k in range(4): thing(c, "greek_shield", W * (0.15 + k * 0.23), H * 0.45, W / 1920 * 1.1, t)
        _floor(c, W, H, H * 0.66, (0.6, 0.5, 0.38), "planks")
        g = cairo.RadialGradient(W * 0.5, H * 0.4, 50, W * 0.5, H * 0.5, H); g.add_color_stop_rgba(0, 1, 0.8, 0.5, 0.12); g.add_color_stop_rgba(1, 0.1, 0.05, 0.02, 0.35); c.set_source(g); c.paint()
    elif kind in ("thermopylae", "mountain_pass"):                      # narrow pass: cliffs left, sea right, stone wall
        _vgrad(c, W, 0, H * 0.6, (0.95, 0.72, 0.45), (0.98, 0.9, 0.7))
        poly(c, [(0, 0), (W * 0.32, 0), (W * 0.38, H * 0.3), (W * 0.3, H * 0.66), (0, H * 0.66)], (0.55, 0.45, 0.38), 5)
        poly(c, [(W * 0.05, H * 0.1), (W * 0.25, H * 0.15), (W * 0.2, H * 0.4)], (0.62, 0.52, 0.42), 3)
        _vgrad(c, W, H * 0.48, H * 0.66, (0.3, 0.5, 0.7), (0.4, 0.6, 0.75))
        c.set_source_rgb(0.55, 0.45, 0.38); c.new_path(); c.move_to(0, 0); c.line_to(W * 0.32, 0); c.line_to(W * 0.38, H * 0.3); c.line_to(W * 0.3, H * 0.66); c.line_to(0, H * 0.66); c.close_path(); c.fill()
        poly(c, [(W * 0.55, H * 0.48), (W * 0.75, H * 0.44), (W, H * 0.47), (W, H * 0.5), (W * 0.55, H * 0.5)], (0.5, 0.48, 0.55), 3)
        for k in range(6): poly(c, [(W * (0.3 + k * 0.05), H * 0.66), (W * (0.35 + k * 0.05), H * 0.66), (W * (0.35 + k * 0.05), H * 0.6), (W * (0.3 + k * 0.05), H * 0.6)], (0.72, 0.66, 0.56), 3)
        _floor(c, W, H, H * 0.66, (0.75, 0.62, 0.42), "sand")
    elif kind in ("symposium", "greek_room"):                          # Greek dining room: painted red walls, meander band, couches
        _vgrad(c, W, 0, H * 0.66, (0.72, 0.25, 0.18), (0.6, 0.2, 0.15))
        c.set_source_rgb(0.95, 0.85, 0.6); c.rectangle(0, H * 0.18, W, H * 0.05); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(5)
        for k in range(int(W / 60) + 1):
            x0 = k * 60; c.new_path(); c.move_to(x0, H * 0.225); c.line_to(x0, H * 0.19); c.line_to(x0 + 40, H * 0.19); c.line_to(x0 + 40, H * 0.21); c.line_to(x0 + 20, H * 0.21); c.stroke()
        for x in (W * 0.08, W * 0.92): _column(c, x, H * 0.05, H * 0.66, W * 0.05, (0.95, 0.92, 0.84), cap="plain")
        for k in range(3): thing(c, "couch", W * (0.22 + k * 0.28), H * 0.66, W / 1920 * 1.0, t)
        for k in range(2): thing(c, "amphora", W * (0.36 + k * 0.28), H * 0.66, W / 1920 * 0.8, t)
        _floor(c, W, H, H * 0.66, (0.85, 0.75, 0.58), "tiles")
        g = cairo.RadialGradient(W * 0.5, H * 0.4, 50, W * 0.5, H * 0.5, H); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.15); g.add_color_stop_rgba(1, 0.1, 0.03, 0.02, 0.4); c.set_source(g); c.paint()
    elif kind in ("olympia", "stadium"):                                # Olympia: earth banks of the stadium, temple of Zeus, track
        _vgrad(c, W, 0, H * 0.5, (0.45, 0.72, 0.95), (0.95, 0.92, 0.82))
        tx = W * 0.7; tw = W * 0.3
        poly(c, [(tx - tw / 2, H * 0.4), (tx + tw / 2, H * 0.4), (tx + tw / 2, H * 0.39), (tx - tw / 2, H * 0.39)], (0.95, 0.9, 0.8), 3)
        for k in range(8): poly(c, [(tx - tw / 2 + k * tw / 7.4, H * 0.39), (tx - tw / 2 + k * tw / 7.4 + 10, H * 0.39), (tx - tw / 2 + k * tw / 7.4 + 10, H * 0.3), (tx - tw / 2 + k * tw / 7.4, H * 0.3)], (0.95, 0.9, 0.8), 2)
        poly(c, [(tx - tw / 2 - 8, H * 0.3), (tx, H * 0.25), (tx + tw / 2 + 8, H * 0.3)], (0.95, 0.9, 0.8), 3)
        for k in range(5): ellipse(c, W * (0.05 + k * 0.09), H * 0.38, W * 0.05, H * 0.06, (0.35, 0.55, 0.3), 3)
        c.new_path(); c.move_to(0, H * 0.45); c.curve_to(W * 0.3, H * 0.4, W * 0.7, H * 0.4, W, H * 0.45); c.line_to(W, H * 0.6); c.line_to(0, H * 0.6); c.close_path(); fill_stroke(c, (0.55, 0.65, 0.38), 4)
        _floor(c, W, H, H * 0.6, (0.85, 0.72, 0.5), "sand")
        c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(6)
        for k in range(3): c.new_path(); c.move_to(0, H * (0.7 + k * 0.1)); c.line_to(W, H * (0.7 + k * 0.1)); c.stroke()
    elif kind in ("olympia_tunnel",):                                  # vaulted stone entrance to the stadium
        _vgrad(c, W, 0, H, (0.75, 0.68, 0.55), (0.6, 0.52, 0.42))
        _stone_wall(c, W, 0, H * 0.7, (0.78, 0.7, 0.56), rnd)
        c.new_path(); c.move_to(W * 0.35, H * 0.7); c.line_to(W * 0.35, H * 0.35); c.arc(W * 0.5, H * 0.35, W * 0.15, math.pi, 0); c.line_to(W * 0.65, H * 0.7); c.close_path(); fill_stroke(c, (0.2, 0.16, 0.13), 6)
        c.new_path(); c.move_to(W * 0.42, H * 0.7); c.line_to(W * 0.42, H * 0.45); c.arc(W * 0.5, H * 0.45, W * 0.08, math.pi, 0); c.line_to(W * 0.58, H * 0.7); c.close_path(); c.set_source_rgb(0.95, 0.85, 0.55); c.fill()
        _floor(c, W, H, H * 0.7, (0.72, 0.6, 0.45), "sand")
    elif kind in ("greek_theatre", "theatre"):                          # open-air theatre: curved stone seats, stage building
        _vgrad(c, W, 0, H * 0.5, (0.45, 0.7, 0.95), (0.95, 0.92, 0.85))
        for k in range(9):
            yy = H * (0.12 + k * 0.05); c.new_path(); c.move_to(-W * 0.05, yy + H * 0.08); c.curve_to(W * 0.25, yy, W * 0.75, yy, W * 1.05, yy + H * 0.08)
            c.set_source_rgb(*shade((0.85, 0.8, 0.7), 0.9 + 0.02 * (k % 2))); c.set_line_width(H * 0.045); c.stroke()
            c.new_path(); c.move_to(-W * 0.05, yy + H * 0.08 + H * 0.022); c.curve_to(W * 0.25, yy + H * 0.022, W * 0.75, yy + H * 0.022, W * 1.05, yy + H * 0.08 + H * 0.022); c.set_source_rgba(*INK, 0.35); c.set_line_width(3); c.stroke()
        poly(c, [(W * 0.2, H * 0.66), (W * 0.8, H * 0.66), (W * 0.8, H * 0.55), (W * 0.2, H * 0.55)], (0.8, 0.72, 0.6), 5)
        for k in range(5): poly(c, [(W * (0.26 + k * 0.12), H * 0.62), (W * (0.3 + k * 0.12), H * 0.62), (W * (0.3 + k * 0.12), H * 0.57), (W * (0.26 + k * 0.12), H * 0.57)], (0.3, 0.22, 0.18), 3)
        _floor(c, W, H, H * 0.66, (0.88, 0.8, 0.62), "sand")
        ellipse(c, W * 0.5, H * 0.82, W * 0.35, H * 0.1, None, 4)
    elif kind in ("agora", "athens", "greek_street"):                 # Athens agora: columns, temple on a hill, blue sky
        _vgrad(c, W, 0, H * 0.64, (0.45, 0.7, 0.95), (0.9, 0.92, 0.9))
        poly(c, [(0, H * 0.52), (W * 0.25, H * 0.42), (W * 0.55, H * 0.4), (W * 0.8, H * 0.45), (W, H * 0.5), (W, H * 0.64), (0, H * 0.64)], (0.65, 0.6, 0.45), 4)
        tx = W * 0.55; tw = W * 0.34
        poly(c, [(tx - tw / 2, H * 0.41), (tx + tw / 2, H * 0.41), (tx + tw / 2, H * 0.4), (tx - tw / 2, H * 0.4)], (0.95, 0.93, 0.85), 3)
        for k in range(7): poly(c, [(tx - tw / 2 + k * tw / 6.4, H * 0.4), (tx - tw / 2 + k * tw / 6.4 + 8, H * 0.4), (tx - tw / 2 + k * tw / 6.4 + 8, H * 0.35), (tx - tw / 2 + k * tw / 6.4, H * 0.35)], (0.95, 0.93, 0.85), 2)
        poly(c, [(tx - tw / 2 - 6, H * 0.35), (tx, H * 0.32), (tx + tw / 2 + 6, H * 0.35)], (0.95, 0.93, 0.85), 3)
        for x in (W * 0.06, W * 0.94):
            poly(c, [(x - W * 0.045, H * 0.1), (x + W * 0.045, H * 0.1), (x + W * 0.045, H * 0.66), (x - W * 0.045, H * 0.66)], (0.95, 0.92, 0.84), 5)
            c.set_source_rgba(*INK, 0.3); c.set_line_width(3)
            for j in (-1, 0, 1): c.new_path(); c.move_to(x + j * W * 0.02, H * 0.12); c.line_to(x + j * W * 0.02, H * 0.65); c.stroke()
            poly(c, [(x - W * 0.065, H * 0.08), (x + W * 0.065, H * 0.08), (x + W * 0.065, H * 0.1), (x - W * 0.065, H * 0.1)], (0.9, 0.86, 0.76), 4)
        _floor(c, W, H, H * 0.64, (0.85, 0.8, 0.68), "tiles")
        g = cairo.RadialGradient(W * 0.5, H * 0.4, 50, W * 0.5, H * 0.5, H); g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.1); g.add_color_stop_rgba(1, 0.1, 0.05, 0.02, 0.35); c.set_source(g); c.paint()
    elif kind in ("thames", "victorian_river"):
        _vgrad(c, W, 0, H * 0.5, (0.62, 0.6, 0.45), (0.85, 0.78, 0.55))             # hazy, sickly summer sky
        rnd3 = random.Random(7)
        x = 0
        while x < W:                                                               # riverside buildings
            bw = rnd3.uniform(W * 0.08, W * 0.16); bh = rnd3.uniform(H * 0.1, H * 0.22)
            poly(c, [(x, H * 0.5), (x, H * 0.5 - bh), (x + bw, H * 0.5 - bh), (x + bw, H * 0.5)], rnd3.choice([(0.55, 0.45, 0.38), (0.48, 0.42, 0.38), (0.6, 0.5, 0.4)]), 4)
            for wy in range(2):
                for wx in range(2): poly(c, [(x + bw * (0.2 + wx * 0.4), H * 0.5 - bh + 30 + wy * 60), (x + bw * (0.38 + wx * 0.4), H * 0.5 - bh + 30 + wy * 60), (x + bw * (0.38 + wx * 0.4), H * 0.5 - bh + 70 + wy * 60), (x + bw * (0.2 + wx * 0.4), H * 0.5 - bh + 70 + wy * 60)], (0.95, 0.85, 0.55), 2)
            c.set_source_rgb(0.3, 0.27, 0.25); c.rectangle(x + bw * 0.7, H * 0.5 - bh - 50, 22, 50); c.fill()
            x += bw
        for k in range(4): c.set_source_rgba(0.55, 0.55, 0.5, 0.35); c.new_path(); c.arc(W * (0.15 + k * 0.25), H * (0.18 + 0.03 * k), W * 0.12, 0, 7); c.fill()   # chimney smoke
        poly(c, [(0, H * 0.5), (W, H * 0.5), (W, H * 0.53), (0, H * 0.53)], (0.62, 0.58, 0.5), 4)                # embankment
        _vgrad(c, W, H * 0.53, H, (0.42, 0.4, 0.2), (0.3, 0.28, 0.14))             # brown-green river
        for _ in range(60):
            yy = rnd3.uniform(H * 0.55, H); xx = rnd3.uniform(0, W)
            c.set_source_rgba(0.55, 0.5, 0.25, 0.5); c.set_line_width(4); c.new_path(); c.move_to(xx, yy); c.curve_to(xx + 20, yy - 8, xx + 40, yy + 8, xx + 60, yy); c.stroke()
        for _ in range(18): c.set_source_rgba(0.6, 0.55, 0.3, 0.7); c.new_path(); c.arc(rnd3.uniform(0, W), rnd3.uniform(H * 0.56, H), rnd3.uniform(6, 14), 0, 7); c.fill()  # scum bubbles
        for k in range(5): stink_lines(c, W * (0.1 + k * 0.2), H * 0.62, H * 0.16, t + k)
    elif kind in ("parliament", "commons"):
        _vgrad(c, W, 0, H * 0.66, (0.62, 0.5, 0.36), (0.48, 0.38, 0.27))           # oak-panelled chamber
        for x in (W * 0.2, W * 0.5, W * 0.8): _arch_window(c, x, H * 0.06, W * 0.2, H * 0.28, (0.7, 0.75, 0.55), stained=True)
        for k in range(10): c.set_source_rgba(*INK, 0.25); c.set_line_width(4); c.new_path(); c.move_to(W * k / 9, H * 0.4); c.line_to(W * k / 9, H * 0.66); c.stroke()
        for r in range(3):                                                         # green benches
            yy = H * (0.5 + r * 0.05)
            poly(c, [(0, yy), (W, yy), (W, yy + H * 0.035), (0, yy + H * 0.035)], (0.2, 0.45, 0.28), 4)
        _floor(c, W, H, H * 0.66, (0.42, 0.3, 0.2), "planks")
        g = cairo.RadialGradient(W * 0.5, H * 0.3, 50, W * 0.5, H * 0.4, H); g.add_color_stop_rgba(0, 0.9, 0.95, 0.5, 0.08); g.add_color_stop_rgba(1, 0.2, 0.25, 0.05, 0.3); c.set_source(g); c.paint()
    elif kind in ("sewer", "sewer_tunnel"):
        _vgrad(c, W, 0, H, (0.35, 0.2, 0.15), (0.2, 0.12, 0.08))
        cx, cy, R = W * 0.5, H * 0.45, W * 0.62
        for k in range(26):                                                        # brick arch rings
            a = math.pi + k * math.pi / 25
            for rr in (R, R * 0.92, R * 0.84):
                c.set_source_rgba(0.72, 0.34, 0.22, 0.95); c.new_path(); c.arc(cx + rr * math.cos(a), cy + rr * math.sin(a), 26, 0, 7); c.fill()
                c.set_source_rgba(*INK, 0.4); c.set_line_width(3); c.new_path(); c.arc(cx + rr * math.cos(a), cy + rr * math.sin(a), 26, 0, 7); c.stroke()
        for row in range(14):
            yy = cy + row * 70
            for k in range(-1, 10):
                xx = k * 140 + (row % 2) * 70
                for x0 in (xx * 0.25, W - xx * 0.25 - 60):
                    poly(c, [(x0, yy), (x0 + 60, yy), (x0 + 60, yy + 64), (x0, yy + 64)], (0.68, 0.32, 0.2), 2)
        ellipse(c, cx, cy + H * 0.05, R * 0.7, R * 0.55, (0.08, 0.06, 0.05), 0, stroke=False)   # dark tunnel mouth
        _floor(c, W, H, H * 0.7, (0.5, 0.42, 0.3), "planks")
        for k in range(4):
            g = cairo.RadialGradient(W * (0.15 + k * 0.23), H * 0.3, 5, W * (0.15 + k * 0.23), H * 0.3, W * 0.22); g.add_color_stop_rgba(0, 1, 0.8, 0.4, 0.35); g.add_color_stop_rgba(1, 1, 0.8, 0.4, 0); c.set_source(g); c.paint()
    elif kind in ("heian_palace", "japan_palace", "japanese_room"):
        _vgrad(c, W, 0, H * 0.68, (0.92, 0.86, 0.72), (0.84, 0.76, 0.6))
        for k in range(5):                                                         # shoji screens
            x0 = W * (0.02 + k * 0.196)
            poly(c, [(x0, H * 0.08), (x0 + W * 0.18, H * 0.08), (x0 + W * 0.18, H * 0.66), (x0, H * 0.66)], (0.97, 0.94, 0.86), 5)
            for i in range(1, 4): c.set_source_rgba(0.45, 0.3, 0.18, 0.8); c.set_line_width(5); c.new_path(); c.move_to(x0 + W * 0.18 * i / 4, H * 0.08); c.line_to(x0 + W * 0.18 * i / 4, H * 0.66); c.stroke()
            for i in range(1, 7): c.new_path(); c.move_to(x0, H * (0.08 + 0.58 * i / 7)); c.line_to(x0 + W * 0.18, H * (0.08 + 0.58 * i / 7)); c.stroke()
        poly(c, [(0, 0), (W, 0), (W, H * 0.08), (0, H * 0.08)], (0.45, 0.28, 0.16), 5)
        c.set_source_rgba(0.75, 0.25, 0.4, 0.85)                                    # plum blossom branch
        c.set_line_width(10); c.set_source_rgb(0.3, 0.2, 0.12); c.new_path(); c.move_to(W * 0.05, H * 0.2); c.curve_to(W * 0.3, H * 0.25, W * 0.5, H * 0.12, W * 0.75, H * 0.18); c.stroke()
        rnd4 = random.Random(5)
        for _ in range(20): ellipse(c, rnd4.uniform(W * 0.08, W * 0.75), H * 0.18 + rnd4.uniform(-H * 0.04, H * 0.05), 14, 14, (0.95, 0.6, 0.7), 2)
        _floor(c, W, H, H * 0.68, (0.78, 0.74, 0.48), "planks")                     # tatami
        for k in range(5): c.set_source_rgba(0.2, 0.3, 0.15, 0.6); c.set_line_width(8); c.new_path(); c.move_to(W * k / 4, H * 0.68); c.line_to(W * (k / 4 - 0.5) * 1.6 + W * 0.5, H); c.stroke()
    elif kind in ("abbey", "medieval_river"):
        _vgrad(c, W, 0, H * 0.55, (0.62, 0.75, 0.88), (0.88, 0.86, 0.78))
        poly(c, [(W * 0.55, H * 0.5), (W * 0.55, H * 0.25), (W * 0.95, H * 0.25), (W * 0.95, H * 0.5)], (0.8, 0.74, 0.6), 5)   # abbey
        poly(c, [(W * 0.52, H * 0.26), (W * 0.75, H * 0.14), (W * 0.98, H * 0.26)], (0.5, 0.32, 0.25), 5)
        poly(c, [(W * 0.6, H * 0.25), (W * 0.6, H * 0.06), (W * 0.68, H * 0.06), (W * 0.68, H * 0.25)], (0.78, 0.72, 0.58), 5)
        poly(c, [(W * 0.58, H * 0.07), (W * 0.64, H * 0.0), (W * 0.7, H * 0.07)], (0.5, 0.32, 0.25), 4)
        for x in (W * 0.72, W * 0.84): _arch_window(c, x, H * 0.3, W * 0.07, H * 0.09, (0.35, 0.45, 0.7))
        for k in range(3):
            c.set_source_rgb(*[(0.45, 0.6, 0.38), (0.4, 0.55, 0.32), (0.36, 0.5, 0.28)][k]); c.new_path(); c.move_to(0, H * (0.5 + k * 0.02)); c.line_to(W * 0.5, H * (0.48 + k * 0.02)); c.line_to(W, H * (0.5 + k * 0.02)); c.line_to(W, H * 0.6); c.line_to(0, H * 0.6); c.close_path(); c.fill()
        _vgrad(c, W, H * 0.58, H * 0.66, (0.35, 0.55, 0.7), (0.25, 0.45, 0.6))   # river band
        for k in range(10): c.set_source_rgba(1, 1, 1, 0.4); c.set_line_width(4); c.new_path(); c.move_to(W * k / 10, H * 0.62); c.curve_to(W * k / 10 + 20, H * 0.61, W * k / 10 + 40, H * 0.63, W * k / 10 + 60, H * 0.62); c.stroke()
        _floor(c, W, H, H * 0.66, (0.45, 0.58, 0.3), "sand")
    elif kind in ("lab", "laboratory"):   # modern university lab
        _vgrad(c, W, 0, H * 0.66, (0.86, 0.92, 0.95), (0.76, 0.84, 0.88))
        poly(c, [(W * 0.62, H * 0.08), (W * 0.92, H * 0.08), (W * 0.92, H * 0.42), (W * 0.62, H * 0.42)], (0.7, 0.85, 0.95), 5)
        c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.move_to(W * 0.77, H * 0.08); c.line_to(W * 0.77, H * 0.42); c.stroke()
        for k in range(2):
            yy = H * (0.18 + k * 0.17)
            poly(c, [(W * 0.04, yy), (W * 0.55, yy), (W * 0.55, yy + 12), (W * 0.04, yy + 12)], (0.8, 0.82, 0.85), 4)
            for j in range(6): thing(c, "potion", W * (0.08 + j * 0.08), yy, 0.32, colr=rnd.choice([(0.45, 0.65, 0.85), (0.5, 0.8, 0.55), (0.9, 0.7, 0.3)]))
        poly(c, [(0, H * 0.58), (W, H * 0.58), (W, H * 0.66), (0, H * 0.66)], (0.3, 0.32, 0.36), 5)       # bench
        _floor(c, W, H, H * 0.66, (0.78, 0.8, 0.82), "tiles")
    elif kind in ("victorian_street", "victorian_night", "terrace"):
        night = kind == "victorian_night"
        _vgrad(c, W, 0, H * 0.6, (0.1, 0.12, 0.25) if night else (0.68, 0.66, 0.6), (0.25, 0.25, 0.38) if night else (0.85, 0.8, 0.7))
        if night:
            ellipse(c, W * 0.85, H * 0.12, H * 0.06, H * 0.06, (0.98, 0.95, 0.8), 4)
            for _ in range(30): c.set_source_rgba(1, 1, 0.9, rnd.uniform(0.3, 0.9)); c.new_path(); c.arc(rnd.uniform(0, W), rnd.uniform(0, H * 0.25), 2, 0, 7); c.fill()
        x = -30
        while x < W:                                                     # brick terraced houses
            bw = W * 0.24; top = H * rnd.uniform(0.08, 0.14)
            base = rnd.choice([(0.62, 0.32, 0.22), (0.55, 0.3, 0.22), (0.66, 0.4, 0.28)])
            if night: base = shade(base, 0.55)
            poly(c, [(x, H * 0.64), (x, top), (x + bw, top), (x + bw, H * 0.64)], base, 5)
            for wy in (0.2, 0.4):
                for wx in (0.15, 0.6):
                    lit = night and rnd.random() < 0.3
                    poly(c, [(x + bw * wx, H * wy), (x + bw * (wx + 0.25), H * wy), (x + bw * (wx + 0.25), H * (wy + 0.13)), (x + bw * wx, H * (wy + 0.13))], (0.98, 0.85, 0.45) if lit else ((0.15, 0.17, 0.28) if night else (0.55, 0.62, 0.7)), 3)
            poly(c, [(x + bw * 0.38, H * 0.64), (x + bw * 0.38, H * 0.5), (x + bw * 0.58, H * 0.5), (x + bw * 0.58, H * 0.64)], (0.2, 0.25, 0.35), 4)
            c.set_source_rgb(0.3, 0.27, 0.25); c.rectangle(x + bw * 0.75, top - H * 0.05, bw * 0.1, H * 0.05); c.fill()
            x += bw
        # gas lamp
        lx = W * 0.08
        c.set_source_rgb(*INK); c.set_line_width(12); c.new_path(); c.move_to(lx, H * 0.66); c.line_to(lx, H * 0.36); c.stroke()
        poly(c, [(lx - 28, H * 0.36), (lx + 28, H * 0.36), (lx + 20, H * 0.29), (lx - 20, H * 0.29)], (1, 0.88, 0.5) if night else (0.9, 0.9, 0.8), 4)
        if night:
            g = cairo.RadialGradient(lx, H * 0.33, 5, lx, H * 0.33, H * 0.3); g.add_color_stop_rgba(0, 1, 0.85, 0.45, 0.45); g.add_color_stop_rgba(1, 1, 0.85, 0.45, 0); c.set_source(g); c.paint()
        _floor(c, W, H, H * 0.64, (0.32, 0.3, 0.3) if night else (0.5, 0.47, 0.44), "tiles")
    elif kind in ("foreshore", "thames_mud"):                           # Thames at low tide: mud, stones, barges
        _vgrad(c, W, 0, H * 0.42, (0.7, 0.68, 0.6), (0.85, 0.8, 0.68))
        for k in range(6): poly(c, [(W * k / 6, H * 0.42), (W * k / 6, H * (0.26 + 0.04 * (k % 3))), (W * (k + 1) / 6, H * (0.26 + 0.04 * (k % 3))), (W * (k + 1) / 6, H * 0.42)], (0.5, 0.44, 0.4), 3)
        _vgrad(c, W, H * 0.42, H * 0.52, (0.45, 0.48, 0.4), (0.4, 0.42, 0.33))      # strip of river
        poly(c, [(W * 0.6, H * 0.47), (W * 0.9, H * 0.47), (W * 0.86, H * 0.52), (W * 0.64, H * 0.52)], (0.4, 0.28, 0.16), 4)   # barge
        _vgrad(c, W, H * 0.52, H, (0.45, 0.36, 0.25), (0.33, 0.26, 0.18))          # mud
        for _ in range(70):
            c.set_source_rgba(*rnd.choice([(0.6, 0.55, 0.5), (0.25, 0.2, 0.15), (0.55, 0.45, 0.3)]), 0.8); c.new_path(); c.arc(rnd.uniform(0, W), rnd.uniform(H * 0.55, H), rnd.uniform(5, 16), 0, 7); c.fill()
        for _ in range(12): c.set_source_rgba(0.6, 0.6, 0.55, 0.5); c.set_line_width(4); xx = rnd.uniform(0, W); yy = rnd.uniform(H * 0.6, H); c.new_path(); c.move_to(xx, yy); c.curve_to(xx + 30, yy - 10, xx + 60, yy + 10, xx + 90, yy); c.stroke()
    elif kind in ("tannery", "tanyard"):                               # Bermondsey tan-yard: vats, hanging hides
        _stone_wall(c, W, 0, H * 0.62, (0.6, 0.5, 0.42), rnd, 160, 66)
        c.set_source_rgb(0.4, 0.26, 0.14); c.set_line_width(10); c.new_path(); c.move_to(0, H * 0.12); c.line_to(W, H * 0.12); c.stroke()
        for k in range(7):
            hx_ = W * (0.06 + k * 0.145)
            blob(c, [(hx_ - 60, H * 0.12), (hx_ + 60, H * 0.12), (hx_ + 70, H * 0.3), (hx_ + 40, H * 0.42), (hx_ - 40, H * 0.42), (hx_ - 70, H * 0.3)], rnd.choice([(0.85, 0.7, 0.5), (0.7, 0.5, 0.3), (0.8, 0.62, 0.42)]), 4, 0.4)
        _floor(c, W, H, H * 0.62, (0.42, 0.33, 0.24), "planks")
        for k in range(3):
            vx = W * (0.15 + k * 0.35)
            ellipse(c, vx, H * 0.66, W * 0.12, H * 0.035, (0.45, 0.32, 0.16), 5); ellipse(c, vx, H * 0.66, W * 0.1, H * 0.025, (0.5, 0.36, 0.12), 3)
        for k in range(3): stink_lines(c, W * (0.15 + k * 0.35), H * 0.62, H * 0.14, t + k)
    elif kind in ("longhouse", "viking_hall"):                          # Viking longhouse: timber walls, central hearth, shields
        _vgrad(c, W, 0, fl, (0.5, 0.34, 0.2), (0.4, 0.27, 0.16))
        for k in range(9): poly(c, [(W * k / 8 - 14, 0), (W * k / 8 + 14, 0), (W * k / 8 + 14, fl), (W * k / 8 - 14, fl)], (0.33, 0.21, 0.12), 3)
        poly(c, [(0, 0), (W * 0.5, -H * 0.05), (W, 0), (W, H * 0.07), (0, H * 0.07)], (0.3, 0.19, 0.1), 4)
        for k in range(4): thing(c, "round_shield", W * (0.14 + k * 0.24), H * 0.42, W / 1920 * 0.75, t, [(0.75, 0.18, 0.15), (0.2, 0.35, 0.6), (0.85, 0.68, 0.2), (0.25, 0.45, 0.3)][k])
        _floor(c, W, H, fl, (0.42, 0.32, 0.2), "planks")
        poly(c, [(W * 0.38, fl + H * 0.02), (W * 0.62, fl + H * 0.02), (W * 0.6, fl + H * 0.06), (W * 0.4, fl + H * 0.06)], (0.55, 0.52, 0.5), 4)
        thing(c, "flame", W * 0.5, fl + H * 0.03, H / 1000 * 1.1, t)
    elif kind in ("fjord", "viking_shore"):                             # Norwegian fjord: steep mountains, water, wooden huts
        _vgrad(c, W, 0, H * 0.55, (0.55, 0.72, 0.88), (0.9, 0.9, 0.85))
        for k, (x0, x1, top, colr) in enumerate([(-0.1, 0.45, 0.18, (0.42, 0.5, 0.48)), (0.35, 0.8, 0.25, (0.36, 0.45, 0.42)), (0.65, 1.15, 0.15, (0.45, 0.52, 0.5))]):
            poly(c, [(W * x0, H * 0.58), (W * (x0 + x1) / 2, H * top), (W * x1, H * 0.58)], colr, 4)
            poly(c, [(W * ((x0 + x1) / 2 - 0.04), H * (top + 0.07)), (W * (x0 + x1) / 2, H * top), (W * ((x0 + x1) / 2 + 0.04), H * (top + 0.07))], (0.97, 0.97, 0.97), 3)
        _vgrad(c, W, H * 0.58, H * 0.7, (0.25, 0.48, 0.62), (0.18, 0.38, 0.52))
        _vgrad(c, W, H * 0.7, H, (0.55, 0.62, 0.38), (0.45, 0.52, 0.3))
        for k in range(2):
            hx_ = W * (0.08 + k * 0.8); poly(c, [(hx_ - 90, H * 0.72), (hx_ + 90, H * 0.72), (hx_ + 90, H * 0.62), (hx_ - 90, H * 0.62)], (0.5, 0.33, 0.18), 4)
            poly(c, [(hx_ - 110, H * 0.62), (hx_, H * 0.53), (hx_ + 110, H * 0.62)], (0.4, 0.55, 0.3), 4)
    elif kind in ("opera", "opera_stage"):                              # 1870s opera stage: red curtains, footlights, painted rocks
        _vgrad(c, W, 0, H, (0.2, 0.12, 0.15), (0.12, 0.06, 0.08))
        poly(c, [(W * 0.1, H * 0.12), (W * 0.9, H * 0.12), (W * 0.9, H * 0.7), (W * 0.1, H * 0.7)], (0.45, 0.55, 0.7), 4)
        poly(c, [(W * 0.1, H * 0.7), (W * 0.3, H * 0.4), (W * 0.45, H * 0.52), (W * 0.62, H * 0.35), (W * 0.9, H * 0.7)], (0.45, 0.42, 0.4), 4)
        for sd in (0, 1):
            x0 = 0 if sd == 0 else W * 0.82; x1 = W * 0.18 if sd == 0 else W
            poly(c, [(x0, 0), (x1, 0), (x1 - (W * 0.06 if sd == 0 else -W * 0.06), H * 0.75), (x0, H * 0.75)], (0.7, 0.1, 0.12), 5)
            for k in range(4): c.set_source_rgba(0.4, 0.04, 0.06, 0.6); c.set_line_width(6); xx = x0 + (x1 - x0) * (k + 0.5) / 4; c.new_path(); c.move_to(xx, 0); c.line_to(xx, H * 0.75); c.stroke()
        poly(c, [(0, 0), (W, 0), (W, H * 0.1), (0, H * 0.1)], (0.75, 0.12, 0.14), 5)
        for k in range(9): poly(c, [(W * k / 8 - 40, H * 0.1), (W * k / 8 + 40, H * 0.1), (W * k / 8, H * 0.15)], GOLD, 3)
        _floor(c, W, H, H * 0.7, (0.5, 0.35, 0.22), "planks")
        for k in range(10): ellipse(c, W * (0.05 + k * 0.1), H * 0.72, 18, 10, (1, 0.9, 0.5), 3)
    elif kind in ("volga", "trading_camp"):                             # Volga river trading camp: wooden houses on a riverbank
        _vgrad(c, W, 0, H * 0.5, (0.6, 0.75, 0.88), (0.92, 0.88, 0.78))
        _vgrad(c, W, H * 0.5, H * 0.67, (0.3, 0.5, 0.6), (0.25, 0.42, 0.52))
        for k in range(4):
            hx_ = W * (0.12 + k * 0.26); poly(c, [(hx_ - 130, H * 0.66), (hx_ + 130, H * 0.66), (hx_ + 130, H * 0.42), (hx_ - 130, H * 0.42)], (0.55, 0.38, 0.22), 4)
            for r_ in range(5): c.set_source_rgba(*INK, 0.35); c.set_line_width(3); c.new_path(); c.move_to(hx_ - 130, H * (0.46 + r_ * 0.04)); c.line_to(hx_ + 130, H * (0.46 + r_ * 0.04)); c.stroke()
            poly(c, [(hx_ - 155, H * 0.42), (hx_, H * 0.3), (hx_ + 155, H * 0.42)], (0.42, 0.3, 0.18), 4)
        _floor(c, W, H, H * 0.66, (0.55, 0.45, 0.3), "planks")
    else:  # plain parchment
        _vgrad(c, W, 0, H, (0.95, 0.9, 0.8), (0.85, 0.78, 0.65))
    # paper grain + vignette (shared look)
    rnd2 = random.Random(seed + 99)
    for _ in range(int(W * H / 2500)):
        c.set_source_rgba(0.3, 0.2, 0.1, rnd2.uniform(0.01, 0.04)); c.new_path(); c.arc(rnd2.uniform(0, W), rnd2.uniform(0, H), rnd2.uniform(1, 3), 0, 7); c.fill()


LOOKS.update({
    "napoleon": dict(outfit="victorian", cloth="navy", cloth2="white", skin="fair", hair="short", haircol="brown", head="bicorne", female=False),
    "berthier": dict(outfit="victorian", cloth="blue", cloth2="white", skin="fair", hair="short_curly", haircol="brown", female=False),
    "french_officer": dict(outfit="victorian", cloth=(0.3, 0.35, 0.6), cloth2="white", skin="light", hair="short", haircol="black", beard="black", female=False),
    "thiebault": dict(outfit="victorian", cloth="navy", cloth2="gold", skin="light", hair="receding", haircol="grey", female=False),
    "dutch_merchant": dict(outfit="victorian", cloth="black", cloth2="white", skin="fair", hair="long", haircol="brown", beard="brown", head="tophat", female=False),
    "dutch_lady": dict(outfit="gown", cloth="black", cloth2="white", skin="fair", hair="bun", haircol="blonde", head="cap", headcloth="white", female=True),
    "dutch_sailor": dict(outfit="peasant", cloth="blue", cloth2="brown", skin="tan", hair="short_curly", haircol="brown", beard="brown", head="cap", headcloth="red", female=False),
    "shogun": dict(outfit="robe", cloth=(0.45, 0.15, 0.35), cloth2="gold", skin="light", hair="bun", haircol="black", head="eboshi", female=False),
    "buddhist_monk": dict(outfit="robe", cloth=(0.55, 0.5, 0.45), cloth2="orange", skin="light", hair="bald", haircol="black", female=False),
    "edo_townsman": dict(outfit="robe", cloth=(0.3, 0.38, 0.5), cloth2="brown", skin="light", hair="bun", haircol="black", female=False),
    "edo_official": dict(outfit="robe", cloth="black", cloth2="grey", skin="light", hair="bun", haircol="black", female=False),
})


LOOKS.update({
    "viking_man": dict(outfit="tunic", cloth=(0.35, 0.45, 0.6), cloth2="brown", skin="fair", hair="long", haircol="blonde", beard="blonde", female=False),
    "viking_warrior": dict(outfit="tunic", cloth="red", cloth2="brown", skin="fair", hair="long", haircol="brown", beard="brown", head="viking_helmet", female=False),
    "viking_redbeard": dict(outfit="tunic", cloth="green", cloth2="brown", skin="light", hair="braids", haircol="red", beard="red", female=False),
    "viking_woman": dict(outfit="peasant", cloth=(0.3, 0.5, 0.45), cloth2="cream", skin="light", hair="braids", haircol="blonde", jewel="pearls", female=True),
    "viking_king": dict(outfit="royal_robe", cloth="blue", cloth2="gold", skin="fair", hair="long", haircol="brown", beard="brown", head="crown", female=False),
    "berserker": dict(outfit="tunic", cloth=(0.4, 0.27, 0.16), cloth2="brown", skin="fair", hair="long", haircol="red", beard="red", head="bear_hood", female=False),
    "varangian": dict(outfit="soldier", cloth="red", cloth2="gold", skin="fair", hair="long", haircol="blonde", beard="blonde", head="viking_helmet", female=False),
    "opera_singer": dict(outfit="gown", cloth="white", cloth2="gold", skin="light", hair="braids", haircol="blonde", head="horned_helmet", female=True),
    "opera_viking": dict(outfit="tunic", cloth="red", cloth2="gold", skin="fair", hair="long", haircol="blonde", beard="blonde", head="horned_helmet", female=False),
    "costume_designer": dict(outfit="victorian", cloth="black", cloth2="white", skin="fair", hair="receding", haircol="grey", beard="grey", female=False),
    "ibn_fadlan": dict(outfit="robe", cloth=(0.3, 0.45, 0.4), cloth2="cream", skin="olive", hair="short", haircol="black", beard="black", head="turban", female=False),
    "viking_servant": dict(outfit="peasant", cloth="grey", cloth2="linen", skin="fair", hair="braids", haircol="brown", female=True),
    "tech_engineer": dict(outfit="victorian", cloth="blue", cloth2="white", skin="light", hair="short", haircol="brown", female=False),
})


# Roman emperors (The Weirdest Habits of Roman Emperors, 16 Dec 2026)
LOOKS.update({
    "augustus": dict(outfit="toga", cloth="white", skin="fair", hair="short_curly", haircol="blonde", head="laurel", female=False),
    "augustus_wrapped": dict(outfit="robe", cloth=(0.55, 0.5, 0.42), skin="fair", hair="short_curly", haircol="blonde", head="laurel", female=False, body="round"),
    "tiberius": dict(outfit="toga", cloth=(0.88, 0.85, 0.92), skin="light", hair="short", haircol="grey", head="laurel", female=False),
    "domitian": dict(outfit="robe", cloth=(0.28, 0.2, 0.4), skin="fair", hair="receding", haircol="brown", head="laurel", female=False),
    "nero": dict(outfit="robe", cloth="purple", skin="light", hair="short_curly", haircol="auburn", head="laurel", beard="auburn", female=False, body="round"),
    "nero_red": dict(outfit="robe", cloth=(0.8, 0.2, 0.2), skin="light", hair="short_curly", haircol="auburn", head="laurel", beard="auburn", female=False, body="round"),
    "commodus": dict(outfit="tunic", cloth=(0.95, 0.9, 0.8), cloth2="brown", skin="tan", hair="short_curly", haircol="blonde", head="lion_hood", beard="blonde", female=False, body="broad"),
    "commodus_gold": dict(outfit="robe", cloth="purple", skin="tan", hair="short_curly", haircol="blonde", head="crown", beard="blonde", female=False, body="broad"),
    "cassius_dio": dict(outfit="toga", cloth="white", skin="olive", hair="short_curly", haircol="brown", beard="brown", head="laurel", female=False),
    "suetonius": dict(outfit="toga", cloth="cream", skin="olive", hair="receding", haircol="grey", female=False),
    "senator_2": dict(outfit="toga", cloth="white", skin="tan", hair="bald", haircol="grey", female=False, body="round"),
    "senator_3": dict(outfit="toga", cloth="white", skin="olive", hair="short", haircol="black", beard="black", female=False),
    "elagabalus": dict(outfit="robe", cloth=(0.62, 0.16, 0.5), skin="olive", hair="short_curly", haircol="black", head="crown", jewel="collar", female=False),
    "praetorian": dict(outfit="soldier", cloth=(0.75, 0.62, 0.35), cloth2="red", skin="fair", hair="short", haircol="brown", head="helmet", female=False),
    "praetorian_2": dict(outfit="soldier", cloth=(0.68, 0.68, 0.72), cloth2="red", skin="olive", hair="short", haircol="black", head="helmet", beard="black", female=False),
    "julianus": dict(outfit="toga", cloth=(0.96, 0.88, 0.7), skin="fair", hair="receding", haircol="grey", beard="grey", jewel="pearls", female=False, body="round"),
    "sulpicianus": dict(outfit="toga", cloth="white", skin="tan", hair="short", haircol="white", beard="white", female=False),
    "honorius": dict(outfit="royal_robe", cloth="purple", skin="light", hair="bob", haircol="brown", head="crown", jewel="pearls", female=False),
    "poultry_keeper": dict(outfit="tunic", cloth=(0.55, 0.62, 0.4), cloth2="brown", skin="fair", hair="short", haircol="brown", female=False),
    "alaric": dict(outfit="tunic", cloth=(0.35, 0.3, 0.25), cloth2="brown", skin="fair", hair="long", haircol="blonde", beard="blonde", head="helmet", female=False, body="broad"),
    "diocletian": dict(outfit="royal_robe", cloth="purple", skin="tan", hair="short", haircol="grey", beard="grey", head="crown", female=False),
    "diocletian_gardener": dict(outfit="peasant", cloth=(0.5, 0.58, 0.36), cloth2="brown", skin="tan", hair="short", haircol="grey", beard="grey", female=False),
    "maximian": dict(outfit="royal_robe", cloth="red", skin="fair", hair="short", haircol="brown", beard="brown", head="laurel", female=False, body="round"),
    "procopius": dict(outfit="robe", cloth="cream", skin="olive", hair="short", haircol="black", beard="black", female=False),
    "modern_woman": dict(outfit="gown", cloth="teal", cloth2="white", skin="fair", hair="long", haircol="brown", female=True),
})


LOOKS.update({   # 16 Dec 2026 Shorts: William Buckland
    "buckland": dict(outfit="robe", cloth=(0.13, 0.13, 0.17), cloth2="white", skin="light", hair="receding", haircol="grey", jewel=None, female=False),
    "archbishop_harcourt": dict(outfit="victorian", cloth=(0.35, 0.16, 0.38), cloth2="black", skin="fair", hair="receding", haircol="white", female=False),
    "regency_lady": dict(outfit="gown", cloth="teal", cloth2="cream", skin="fair", hair="bun", haircol="auburn", jewel="pearls", female=True),
    "regency_man": dict(outfit="victorian", cloth="navy", cloth2="cream", skin="fair", hair="short_curly", haircol="brown", female=False),
})

LOOKS.update({   # 16 Dec 2026 Shorts: Edo night soil, Xerxes and the sea
    "edo_farmer": dict(outfit="peasant", cloth=(0.35, 0.45, 0.6), cloth2=(0.3, 0.3, 0.36), skin="tan", hair="bun", haircol="black", head="headband", female=False),
    "edo_farmer_2": dict(outfit="peasant", cloth=(0.6, 0.36, 0.24), cloth2=(0.3, 0.26, 0.2), skin="tan", hair="bun", haircol="black", head="headband", female=False),
    "edo_landlord": dict(outfit="robe", cloth=(0.28, 0.4, 0.3), cloth2="gold", skin="light", hair="bun", haircol="grey", body="round", female=False),
    "edo_woman": dict(outfit="robe", cloth=(0.8, 0.42, 0.42), cloth2="cream", skin="light", hair="bun", haircol="black", female=True),
    "daimyo": dict(outfit="robe", cloth=(0.2, 0.22, 0.42), cloth2="gold", skin="light", hair="bun", haircol="black", head="eboshi", female=False),
    "persian_soldier": dict(outfit="tunic", cloth=(0.75, 0.52, 0.2), cloth2=(0.5, 0.2, 0.4), skin="tan", hair="short", haircol="black", beard="black", head="turban", headcloth="cream", female=False),
    "persian_soldier_2": dict(outfit="tunic", cloth=(0.3, 0.45, 0.6), cloth2=(0.6, 0.3, 0.2), skin="olive", hair="short", haircol="brown", beard="brown", head="turban", headcloth="orange", female=False),
})

LOOKS.update({   # pirates, 17 Dec 2026
    "colonial_child": dict(outfit="peasant", cloth=(0.75, 0.35, 0.3), cloth2="cream", skin="light", hair="short_curly", haircol="auburn", female=False, body="child"),
    "pirate_patch": dict(outfit="peasant", cloth=(0.6, 0.45, 0.6), cloth2="navy", skin="tan", hair="short", haircol="black", beard="black", head="bandana_patch", headcloth="teal", female=False),
    "blackbeard": dict(outfit="victorian", cloth=(0.17, 0.17, 0.22), cloth2=(0.25, 0.18, 0.14), skin="tan", hair="long", haircol="black", beard="black", head="blackbeard", female=False, body="broad"),
    "blackbeard_fuses": dict(outfit="victorian", cloth=(0.17, 0.17, 0.22), cloth2=(0.25, 0.18, 0.14), skin="tan", hair="long", haircol="black", beard="black", head="blackbeard_fuses", female=False, body="broad"),
    "pirate_red": dict(outfit="peasant", cloth="cream", cloth2="brown", skin="tan", hair="short", haircol="brown", beard="brown", head="bandana", headcloth="red", female=False),
    "pirate_blue": dict(outfit="peasant", cloth=(0.72, 0.3, 0.24), cloth2="navy", skin="brown", hair="short", haircol="black", head="bandana_spots", headcloth="blue", female=False),
    "pirate_green": dict(outfit="peasant", cloth=(0.35, 0.5, 0.36), cloth2=(0.4, 0.3, 0.2), skin="fair", hair="short", haircol="red", beard="red", head="bandana", headcloth=(0.9, 0.72, 0.25), female=False, body="round"),
    "pirate_dark": dict(outfit="peasant", cloth=(0.3, 0.45, 0.62), cloth2="brown", skin="dark", hair="short", haircol="black", head="bandana", headcloth="white", female=False),
    "pirate_hatless": dict(outfit="peasant", cloth=(0.8, 0.7, 0.5), cloth2="brown", skin="fair", hair="receding", haircol="brown", beard="brown", female=False),
    "pirate_hatless_2": dict(outfit="peasant", cloth=(0.45, 0.55, 0.7), cloth2="brown", skin="tan", hair="short_curly", haircol="black", female=False),
    "pirate_hat": dict(outfit="peasant", cloth=(0.8, 0.7, 0.5), cloth2="brown", skin="fair", hair="receding", haircol="brown", beard="brown", head="cocked_hat", female=False),
    "hornigold": dict(outfit="victorian", cloth=(0.5, 0.2, 0.18), cloth2="brown", skin="tan", hair="long", haircol="auburn", beard="auburn", female=False, body="broad"),
    "hornigold_hat": dict(outfit="victorian", cloth=(0.5, 0.2, 0.18), cloth2="brown", skin="tan", hair="long", haircol="auburn", beard="auburn", head="cocked_hat", female=False, body="broad"),
    "passenger": dict(outfit="victorian", cloth="teal", cloth2="cream", skin="light", hair="receding", haircol="brown", female=False),
    "passenger_hat": dict(outfit="victorian", cloth="teal", cloth2="cream", skin="light", hair="receding", haircol="brown", head="cocked_hat", female=False),
    "roberts": dict(outfit="victorian", cloth=(0.75, 0.1, 0.18), cloth2=(0.75, 0.1, 0.18), skin="tan", hair="long", haircol="black", head="tricorne_feather", jewel="cross", female=False),
    "bonnet": dict(outfit="victorian", cloth=(0.3, 0.5, 0.55), cloth2="cream", skin="light", hair="short", haircol="brown", head="tricorne_wig", female=False, body="round"),
    "bonnet_gown": dict(outfit="robe", cloth=(0.6, 0.3, 0.5), cloth2="gold", skin="light", hair="short", haircol="brown", head="cap", headcloth="cream", female=False, body="round"),
    "bonnet_wife": dict(outfit="gown", cloth=(0.75, 0.55, 0.3), cloth2="cream", skin="light", hair="bun", haircol="auburn", head="cap", headcloth="white", female=True),
    "henry_morgan": dict(outfit="victorian", cloth=(0.55, 0.35, 0.15), cloth2="brown", skin="tan", hair="long", haircol="brown", beard="brown", head="tricorne_feather", female=False, body="broad"),
    "ship_surgeon": dict(outfit="victorian", cloth=(0.25, 0.3, 0.3), cloth2="black", skin="light", hair="receding", haircol="grey", female=False),
    "pirate_judge": dict(outfit="robe", cloth=(0.45, 0.42, 0.36), cloth2="brown", skin="tan", hair="bald", haircol="brown", beard="grey", head="judge_cap", female=False),
    "captain_kidd": dict(outfit="victorian", cloth="blue", cloth2="cream", skin="fair", hair="long", haircol="brown", head="cocked_hat", female=False),
    "colonial_governor": dict(outfit="victorian", cloth="maroon", cloth2="cream", skin="light", hair="short", haircol="grey", head="wig_white", female=False, body="round"),
    "navy_officer": dict(outfit="victorian", cloth="navy", cloth2="white", skin="fair", hair="short", haircol="brown", head="tricorne_wig", female=False),
    "newton_actor": dict(outfit="victorian", cloth=(0.3, 0.35, 0.5), cloth2="brown", skin="fair", hair="short_curly", haircol="brown", head="cocked_hat", female=False, body="broad"),
    "stevenson": dict(outfit="victorian", cloth=(0.35, 0.28, 0.25), cloth2="black", skin="light", hair="long", haircol="brown", female=False),
})


# ================= added 17 Dec 2026 Shorts: glass king (Charles VI), Tyrian purple, Pepys' Parmesan
PURP = (0.55, 0.12, 0.45)


def _glint(c, x, y, r, a=0.85):
    c.set_source_rgba(1, 1, 1, a); c.set_line_width(r * 0.35); c.set_line_cap(cairo.LINE_CAP_ROUND); c.new_path(); c.move_to(x - r, y + r); c.line_to(x + r, y - r); c.stroke()
    c.set_line_width(r * 0.2); c.new_path(); c.move_to(x - r * 0.2, y + r * 1.2); c.line_to(x + r * 1.1, y - r * 0.1); c.stroke()


def _glass_goblet(c, t, lab):      # clear Venetian-style glass
    c.new_path(); c.move_to(-70, -290); c.curve_to(-75, -150, 75, -150, 70, -290); c.close_path(); fill_stroke(c, (0.78, 0.92, 0.97), 6)
    ellipse(c, 0, -290, 70, 16, (0.9, 0.97, 1), 5); poly(c, [(-9, -186), (9, -186), (9, -30), (-9, -30)], (0.78, 0.92, 0.97), 5); ellipse(c, 0, -120, 22, 18, (0.6, 0.85, 0.95), 5)
    ellipse(c, 0, -18, 70, 18, (0.78, 0.92, 0.97), 6); _glint(c, -32, -240, 20); _glint(c, 35, -225, 10)


def _glass_cracks(c, t, lab):      # crack lines (front layer) spreading from the base point
    for wd, cc in ((11, (0.25, 0.45, 0.6)), (5, (1, 1, 1))):
        c.set_source_rgb(*cc); c.set_line_width(wd); c.set_line_join(cairo.LINE_JOIN_MITER)
        for pts in ([(0, 0), (-30, -50), (-20, -90), (-60, -150)], [(0, 0), (40, -40), (45, -90), (85, -120)], [(0, 0), (50, 25), (70, 65), (110, 80)], [(0, 0), (-45, 20), (-60, 70), (-105, 85)], [(0, 0), (5, 60), (-12, 110)], [(-30, -50), (-75, -60), (-110, -45)], [(45, -90), (25, -125)]):
            c.new_path(); c.move_to(*pts[0])
            for p in pts[1:]: c.line_to(*p)
            c.stroke()


def _iron_robe(c, t, lab):         # red royal robe, open to show iron rods sewn inside
    blob(c, [(-60, -330), (-130, -300), (-190, -150), (-140, -130), (-105, -200), (-135, 0), (135, 0), (105, -200), (140, -130), (190, -150), (130, -300), (60, -330), (0, -305)], (0.72, 0.16, 0.14), 7, 0.25)
    poly(c, [(-62, -285), (62, -285), (95, -22), (-95, -22)], (0.95, 0.88, 0.72), 5)
    for k in range(5):
        x = -60 + k * 30; b = x * 1.35
        for wd, cc in ((19, INK), (12, (0.5, 0.53, 0.58))): c.set_source_rgb(*cc); c.set_line_width(wd); c.set_line_cap(cairo.LINE_CAP_ROUND); c.new_path(); c.move_to(x * 0.85, -268); c.line_to(b, -40); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(3); c.new_path(); c.move_to(x * 0.85 - 2, -262); c.line_to(b - 3, -90); c.stroke()
        for j in range(3): yy = -220 + j * 70; xx = x * 0.85 + (b - x * 0.85) * (yy + 268) / 228; c.set_source_rgb(0.72, 0.16, 0.14); c.set_line_width(6); c.new_path(); c.move_to(xx - 12, yy - 5); c.line_to(xx + 12, yy + 5); c.stroke()
    for k in range(-4, 5): ellipse(c, k * 30, -4, 15, 11, (0.98, 0.98, 0.98), 4)
    for sx in (-1, 1): ellipse(c, sx * 165, -138, 28, 14, (0.98, 0.98, 0.98), 4)


def _blanket_wrap(c, t, lab):      # thick blankets bundled round a sitting person (front layer; neck at about -330)
    for (w, top, cc) in ((250, -335, (0.35, 0.45, 0.65)), (270, -220, (0.75, 0.55, 0.3)), (290, -110, (0.45, 0.58, 0.42))):
        blob(c, [(-w * 0.62, top), (0, top + 26), (w * 0.62, top), (w * 0.95, top + 90), (w, top + 150), (0, top + 178), (-w, top + 150), (-w * 0.95, top + 90)], cc, 7, 0.4)
        c.set_source_rgba(*shade(cc, 0.7), 1); c.set_line_width(6)
        for k in (-0.5, -0.05, 0.4): c.new_path(); c.move_to(k * w, top + 45); c.curve_to(k * w * 1.1, top + 80, k * w * 1.15, top + 110, k * w * 1.3, top + 150); c.stroke()


def _pillow(c, t, lab):
    blob(c, [(-130, -20), (-110, -90), (-130, -165), (0, -148), (130, -165), (110, -90), (130, -20), (0, -36)], (0.97, 0.95, 0.9), 7, 0.5)
    for sx in (-1, 1):
        for yy in (-165, -20): ellipse(c, sx * 130, yy, 13, 13, GOLD, 4)
    c.set_source_rgba(0.6, 0.55, 0.5, 0.8); c.set_line_width(5); c.new_path(); c.move_to(-60, -110); c.curve_to(-20, -90, 20, -90, 60, -115); c.stroke()


def _pillow_tied(c, t, lab):       # pillow strapped on with a rope belt (front layer, centred on the hips)
    _pillow(c, t, lab)
    for wd, cc in ((24, INK), (15, (0.72, 0.5, 0.25))): c.set_source_rgb(*cc); c.set_line_width(wd); c.new_path(); c.move_to(-128, -95); c.curve_to(-40, -78, 40, -78, 128, -95); c.stroke()


def _paddle(c, t, lab):
    poly(c, [(-12, 0), (12, 0), (14, -90), (-14, -90)], (0.6, 0.4, 0.22), 5); blob(c, [(-45, -90), (-55, -200), (0, -235), (55, -200), (45, -90)], (0.78, 0.58, 0.34), 6, 0.4)


def _stool(c, t, lab):
    for sx in (-90, 90): poly(c, [(sx - 13, 0), (sx + 13, 0), (sx * 0.85 + 13, -150), (sx * 0.85 - 13, -150)], (0.5, 0.32, 0.17), 6)
    poly(c, [(-130, -150), (130, -150), (122, -185), (-122, -185)], (0.66, 0.44, 0.24), 6)


def _murex(c, t, lab):             # spiny murex sea snail crawling, with eyes
    w = math.sin(t * 3) * 5
    blob(c, [(-150, 0), (-130, -38), (40, -50), (130, -60), (185 + w, -105), (235 + w, -80), (215, 0)], (0.86, 0.72, 0.55), 6, 0.45)
    for dx in (188, 226):
        c.set_source_rgb(*INK); c.set_line_width(9); c.new_path(); c.move_to(dx + w - 6, -90); c.line_to(dx + w + 6, -160); c.stroke(); ellipse(c, dx + w + 6, -170, 19, 19, (1, 1, 1), 4); ellipse(c, dx + w + 11, -170, 8, 9, INK, 0, stroke=False)
    for (x0, y0, x1, y1) in ((-120, -110, -180, -160), (-70, -170, -110, -245), (0, -205, -5, -285), (65, -180, 100, -245), (105, -110, 165, -165)):
        dx, dy = (y1 - y0) * 0.22, -(x1 - x0) * 0.22; poly(c, [(x0 - dx, y0 - dy), (x1, y1), (x0 + dx, y0 + dy)], (0.9, 0.82, 0.68), 5)
    blob(c, [(-160, -38), (-135, -140), (-45, -205), (60, -200), (125, -120), (120, -45), (0, -28)], (0.8, 0.66, 0.5), 7, 0.5)
    c.set_source_rgb(0.5, 0.33, 0.25); c.set_line_width(8); c.new_path()
    for k in range(50): a = k * 0.27; r = 88 - k * 1.65; (c.line_to if k else c.move_to)(0 + math.cos(a) * r, -115 + math.sin(a) * r * 0.82)
    c.stroke(); ellipse(c, 92, -55, 20, 11, PURP, 4)


def _murex_held(c, t, lab): c.scale(0.5, 0.5); _murex(c, t, lab)


def _snail_pile(c, t, lab):        # mountain of sea snails
    rr = random.Random(3)
    for row in range(7):
        n = 8 - row
        for k in range(n):
            c.save(); c.translate((k - (n - 1) / 2) * 78 + rr.uniform(-8, 8), -row * 52); c.scale(0.33 * rr.choice((-1, 1)), 0.33); c.rotate(rr.uniform(-0.25, 0.25)); _murex(c, t + k, lab); c.restore()


def _dye_gram(c, t, lab):          # tiny speck of purple dye on a dish
    ellipse(c, 0, -22, 115, 24, (0.96, 0.92, 0.84), 6); blob(c, [(-28, -26), (-10, -50), (12, -48), (30, -26)], PURP, 5, 0.5)


def _snail_trap(c, t, lab):        # wicker trap full of snails, with rope and bait fish
    c.set_source_rgb(*INK); c.set_line_width(13); c.new_path(); c.move_to(0, -270); c.curve_to(20, -340, -20, -400, 10, -520); c.stroke(); c.set_source_rgb(0.75, 0.58, 0.35); c.set_line_width(7); c.stroke()
    blob(c, [(-170, 0), (-190, -130), (-110, -250), (110, -250), (190, -130), (170, 0)], (0.35, 0.24, 0.15), 7, 0.35)
    for (dx, dy, f) in ((-85, -10, 1), (80, -14, -1), (0, -100, 1), (-95, -120, -1), (95, -125, 1)): c.save(); c.translate(dx, dy); c.scale(0.4 * f, 0.4); _murex(c, t + dx, lab); c.restore()
    for wd, cc in ((12, INK), (7, (0.8, 0.62, 0.36))):
        c.set_source_rgb(*cc); c.set_line_width(wd)
        for k in range(-3, 4): c.new_path(); c.move_to(k * 34, -250); c.curve_to(k * 60, -160, k * 62, -90, k * 54, 0); c.stroke()
        for yy, ww in ((-60, 182), (-175, 168)): c.new_path(); c.move_to(-ww, yy); c.curve_to(-60, yy + 18, 60, yy + 18, ww, yy); c.stroke()


def _purple_vat(c, t, lab):        # lead/tin cauldron of bubbling purple dye over a fire
    for dx in (-85, 0, 85): c.save(); c.translate(dx, 8); c.scale(0.55, 0.45); thing(c, "flame", 0, 0, 1.0, t + dx); c.restore()
    blob(c, [(-190, -210), (-175, -90), (-90, -40), (90, -40), (175, -90), (190, -210)], (0.5, 0.52, 0.57), 7, 0.35)
    ellipse(c, 0, -210, 195, 42, (0.42, 0.44, 0.5), 7); ellipse(c, 0, -206, 172, 32, PURP, 4)
    for k in range(6): ph = (t * 0.8 + k * 0.17) % 1; r = 8 + 16 * ph; c.new_path(); c.arc(-120 + k * 48, -206 - ph * 14, r, 0, 7); c.set_source_rgba(0.75, 0.3, 0.65, 1 - ph * 0.7); c.fill_preserve(); c.set_source_rgba(*INK, 1 - ph); c.set_line_width(3); c.stroke()


def _dog_purple(c, t, lab):        # the dog who bit a sea snail: purple muzzle, snail at its feet
    thing(c, "dog", 0, 0, 1.0, t); blob(c, [(52, -205), (95, -232), (132, -222), (128, -175), (85, -158), (54, -175)], PURP, 5, 0.5); ellipse(c, 121, -206, 18, 13, INK, 0, stroke=False)
    c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.arc(88, -192, 18, 0.2, 2.2); c.stroke()
    for dx, l in ((72, 22), (98, 14)): ellipse(c, dx, -155 + l * abs(math.sin(t * 2)), 6, 10, PURP, 3)
    c.save(); c.translate(150, 0); c.scale(0.36, 0.36); _murex(c, t, lab); c.restore()


def _purple_dress(c, t, lab):
    blob(c, [(-55, -330), (-110, -300), (-150, -190), (-105, -170), (-70, -225), (-140, 0), (140, 0), (70, -225), (105, -170), (150, -190), (110, -300), (55, -330), (0, -295)], PURP, 7, 0.25)
    c.set_source_rgb(*GOLD); c.set_line_width(13); c.new_path(); c.move_to(-72, -215); c.line_to(72, -215); c.stroke(); c.new_path(); c.move_to(-132, -16); c.line_to(132, -16); c.stroke()
    c.set_source_rgba(*shade(PURP, 0.65), 1); c.set_line_width(6)
    for k in (-0.5, 0, 0.5): c.new_path(); c.move_to(k * 90, -190); c.line_to(k * 170, -32); c.stroke()


def _dye_scales(c, t, lab):        # one lump of purple dye balanced by three gold bars
    poly(c, [(-95, 0), (95, 0), (70, -32), (-70, -32)], (0.5, 0.32, 0.16), 6); poly(c, [(-10, -30), (10, -30), (10, -330), (-10, -330)], GOLD, 5); tl = math.sin(t * 2) * 8
    c.set_source_rgb(*INK); c.set_line_width(11); c.new_path(); c.move_to(-165, -320 + tl); c.line_to(165, -320 - tl); c.stroke(); ellipse(c, 0, -334, 19, 19, GOLD, 5)
    for sx, dy in ((-165, tl), (165, -tl)):
        if sx < 0: blob(c, [(sx - 48, -120 + dy), (sx - 34, -165 + dy), (sx, -185 + dy), (sx + 36, -162 + dy), (sx + 48, -120 + dy)], PURP, 6, 0.5)
        else:
            for (bx, by) in ((-32, 0), (32, 0), (0, -32)): poly(c, [(sx + bx - 34, -120 + dy + by), (sx + bx + 34, -120 + dy + by), (sx + bx + 25, -150 + dy + by), (sx + bx - 25, -150 + dy + by)], GOLD, 5)
        c.set_source_rgb(*INK); c.set_line_width(4)
        for q in (-72, 72): c.new_path(); c.move_to(sx, -320 + dy); c.line_to(sx + q, -122 + dy); c.stroke()
        c.new_path(); c.move_to(sx - 82, -122 + dy); c.curve_to(sx - 60, -72 + dy, sx + 60, -72 + dy, sx + 82, -122 + dy); c.close_path(); fill_stroke(c, (0.85, 0.65, 0.2), 6)


def _parmesan(c, t, lab):          # big tan Parmesan wheel with dotted rind and a cut wedge
    c.new_path(); c.move_to(-150, -45); c.line_to(-150, -165); c.curve_to(-115, -210, 115, -210, 150, -165); c.line_to(150, -45); c.curve_to(115, 0, -115, 0, -150, -45); c.close_path(); fill_stroke(c, (0.87, 0.62, 0.28), 6)
    ellipse(c, 0, -165, 150, 40, (0.95, 0.76, 0.42), 6)
    poly(c, [(0, -165), (70, -129), (70, -20), (0, -60)], (0.99, 0.92, 0.66), 5); poly(c, [(0, -165), (120, -141), (120, -28), (0, -60)], (0.98, 0.89, 0.6), 5); poly(c, [(0, -165), (70, -129), (120, -141)], (0.62, 0.42, 0.22), 4)
    for (x, y) in ((30, -110), (55, -70), (92, -95), (88, -55), (25, -80)): ellipse(c, x, y, 5, 3, (0.85, 0.7, 0.4), 0, stroke=False)
    c.set_source_rgba(0.5, 0.3, 0.12, 0.8)
    for r in range(4):
        for k in range(7): c.new_path(); c.arc(-135 + k * 19, -135 + r * 24 + k * 2.6, 3.5, 0, 7); c.fill()


def _parmesan_held(c, t, lab): c.translate(0, 40); _parmesan(c, t, lab)


def _parmesan_stack(c, t, lab):
    for (dx, dy) in ((-165, 0), (165, 0), (0, 0), (-85, -135), (85, -135), (0, -270)): c.save(); c.translate(dx, dy); c.scale(0.95, 0.95); _parmesan(c, t, lab); c.restore()


def _dirt_rim(c, w, h, inner):
    blob(c, [(-w, 0), (-w * 0.9, -h * 0.55), (-w * 0.45, -h), (0, -h * 0.9), (w * 0.45, -h), (w * 0.9, -h * 0.55), (w, 0), (w * 0.5, h * 0.45), (-w * 0.5, h * 0.45)], (0.5, 0.35, 0.2), 7, 0.45)
    ellipse(c, 0, -h * 0.28, w * 0.76, h * 0.46, inner, 6)


def _pit(c, t, lab):               # hole in the ground; label: "wine", "cheese", "both", "empty"
    _dirt_rim(c, 300, 130, (0.2, 0.12, 0.07)); lab = lab or "empty"
    c.save(); c.rectangle(-400, -600, 800, 596); c.clip()
    if lab in ("wine", "both"):
        for k, dx in enumerate((-160, -95, 110, 165) if lab == "both" else (-140, -70, 0, 70, 140)): c.save(); c.translate(dx, 22); c.rotate(0.12 * (-1) ** k); c.scale(0.72, 0.72); thing(c, "wine_bottle", 0, 0, 1.0, t); c.restore()
    if lab in ("cheese", "both"): c.save(); c.translate(5, 8); c.scale(0.72, 0.72); _parmesan(c, t, None); c.restore()
    c.restore()
    blob(c, [(-285, 22), (-225, -18), (-120, 8), (0, 14), (120, 8), (225, -18), (285, 22), (150, 66), (-150, 66)], (0.56, 0.4, 0.23), 7, 0.45)
    rr = random.Random(1)
    for _ in range(14): ellipse(c, rr.uniform(-210, 210), rr.uniform(18, 46), 9, 6, (0.42, 0.29, 0.16), 3)


def _buried_cheese(c, t, lab):     # cross-section: grass, soil layers, mouldy old Parmesan deep below
    poly(c, [(-190, 10), (190, 10), (190, -350), (-190, -350)], (0.48, 0.33, 0.2), 7); poly(c, [(-190, 10), (190, 10), (190, -110), (-190, -90)], (0.38, 0.26, 0.16), 4)
    blob(c, [(-195, -330), (-195, -372), (-100, -364), (0, -376), (100, -364), (195, -372), (195, -330), (95, -322), (0, -334), (-95, -322)], (0.36, 0.6, 0.3), 6, 0.4)
    rr = random.Random(6)
    for _ in range(16): ellipse(c, rr.uniform(-170, 170), rr.choice((rr.uniform(-300, -225), rr.uniform(-25, -8))), 12, 8, (0.62, 0.55, 0.47), 4)
    c.save(); c.translate(0, -50); c.scale(0.92, 0.92); _parmesan(c, t, None)
    for (x, y, r) in ((-95, -75, 24), (-40, -165, 22), (95, -100, 15), (-60, -110, 14), (45, -175, 17)): ellipse(c, x, y, r, r * 0.65, (0.45, 0.62, 0.42), 4)
    c.restore()


def _cart_side(c, t, lab):         # open wooden cart loaded with a money chest and silver plates (rider stands behind it)
    for k, (dx, r) in enumerate(((-165, 62), (-100, 50), (190, 56))): ellipse(c, dx, -262, r, r, (0.82, 0.85, 0.9), 6); ellipse(c, dx, -262, r * 0.62, r * 0.62, (0.92, 0.94, 0.97), 4)
    c.save(); c.translate(95, -205); thing(c, "chest", 0, 0, 1.0, t); c.restore()
    poly(c, [(-270, -110), (270, -110), (290, -225), (-290, -225)], (0.62, 0.42, 0.24), 7)
    for yy in (-150, -188): c.set_source_rgba(*INK, 0.6); c.set_line_width(5); c.new_path(); c.move_to(-280, yy); c.line_to(280, yy); c.stroke()
    limb(c, [(270, -130), (430, -110)], 20, (0.5, 0.33, 0.18))
    for dx in (-165, 165):
        ellipse(c, dx, -72, 76, 76, (0.45, 0.3, 0.17), 8); ellipse(c, dx, -72, 56, 56, (0.72, 0.6, 0.45), 5)
        for k in range(6): a = t * 2 + k * math.pi / 3; c.set_source_rgb(0.4, 0.26, 0.14); c.set_line_width(10); c.new_path(); c.move_to(dx, -72); c.line_to(dx + math.cos(a) * 58, -72 + math.sin(a) * 58); c.stroke()
        ellipse(c, dx, -72, 14, 14, GOLD, 4)


def _pigeon(c, t, lab):            # singed pigeon tumbling
    c.save(); c.rotate(0.25 * math.sin(t * 5))
    for (x0, sx) in ((-30, -1), (30, 1)): f = math.sin(t * 12) * 30; blob(c, [(x0, -100), (x0 + sx * 90, -170 - f), (x0 + sx * 150, -120 - f), (x0 + sx * 80, -60)], (0.55, 0.58, 0.66), 6, 0.45)
    blob(c, [(-50, -60), (-45, -130), (0, -160), (45, -130), (50, -60), (0, -20)], (0.66, 0.69, 0.76), 6, 0.5); ellipse(c, 0, -185, 40, 38, (0.4, 0.55, 0.55), 6)
    for sx in (-15, 15): ellipse(c, sx, -193, 12, 13, (1, 1, 1), 3); ellipse(c, sx, -191, 5, 6, INK, 0, stroke=False)
    poly(c, [(-9, -178), (9, -178), (0, -158)], (0.95, 0.7, 0.25), 4); c.restore()
    for k in range(3): ph = (t * 0.7 + k / 3) % 1; c.set_source_rgba(0.3, 0.28, 0.28, 0.5 * (1 - ph)); c.new_path(); c.arc(-60 + k * 60, -190 - ph * 130, 14 + ph * 28, 0, 7); c.fill()


def _house_1666(c, t, lab):        # small timber-framed London house; label "ruin" = burnt shell
    if lab == "ruin":
        poly(c, [(-140, 0), (-140, -190), (-100, -240), (-70, -170), (-20, -210), (30, -130), (80, -220), (140, -150), (140, 0)], (0.25, 0.22, 0.21), 6)
        for dx in (-85, 60): poly(c, [(dx - 26, -50), (dx + 26, -50), (dx + 26, -110), (dx - 26, -110)], (0.75, 0.35, 0.15), 5)
        return
    poly(c, [(-140, 0), (140, 0), (140, -260), (-140, -260)], (0.95, 0.9, 0.78), 7); poly(c, [(-170, -260), (0, -420), (170, -260)], (0.68, 0.3, 0.2), 7)
    for p in (((-140, -130), (140, -130)), ((-70, -260), (-70, 0)), ((70, -260), (70, 0))): c.set_source_rgb(0.35, 0.22, 0.13); c.set_line_width(14); c.new_path(); c.move_to(*p[0]); c.line_to(*p[1]); c.stroke()
    for dx in (-105, 0, 105): poly(c, [(dx - 22, -165), (dx + 22, -165), (dx + 22, -225), (dx - 22, -225)], (0.98, 0.85, 0.45), 5)
    poly(c, [(-32, 0), (32, 0), (32, -105), (-32, -105)], (0.45, 0.28, 0.15), 6)


def _bakery(c, t, lab):            # brick oven with fire bursting out, loaves on top
    poly(c, [(-190, 0), (190, 0), (190, -250), (110, -330), (-110, -330), (-190, -250)], (0.72, 0.4, 0.3), 7)
    for r in range(5):
        for k in range(6): c.set_source_rgba(*INK, 0.25); c.set_line_width(4); c.rectangle(-180 + k * 62 - (r % 2) * 25, -50 - r * 50, 60, 48); c.stroke()
    c.new_path(); c.move_to(-110, -20); c.line_to(-110, -130); c.curve_to(-100, -230, 100, -230, 110, -130); c.line_to(110, -20); c.close_path(); fill_stroke(c, (0.15, 0.08, 0.06), 7)
    for (dx, sc) in ((-60, 0.7), (50, 0.8), (0, 1.25)): c.save(); c.translate(dx, 0); thing(c, "flame", 0, 0, sc * (1 + 0.06 * math.sin(t * 9 + dx)), t); c.restore()
    for dx in (-95, 0, 95): blob(c, [(dx - 42, -335), (dx - 34, -372), (dx, -384), (dx + 34, -372), (dx + 42, -335)], (0.88, 0.62, 0.3), 5, 0.5)


EXTRA_THINGS = {"glass_goblet": _glass_goblet, "glass_cracks": _glass_cracks, "iron_robe": _iron_robe, "blanket_wrap": _blanket_wrap, "pillow": _pillow, "pillow_tied": _pillow_tied,
    "paddle": _paddle, "stool": _stool, "murex": _murex, "murex_held": _murex_held, "snail_pile": _snail_pile, "dye_gram": _dye_gram, "snail_trap": _snail_trap, "purple_vat": _purple_vat,
    "dog_purple": _dog_purple, "purple_dress": _purple_dress, "dye_scales": _dye_scales, "parmesan": _parmesan, "parmesan_held": _parmesan_held, "parmesan_stack": _parmesan_stack, "pit": _pit, "buried_cheese": _buried_cheese,
    "cart_side": _cart_side, "pigeon": _pigeon, "house_1666": _house_1666, "bakery": _bakery}


def _bg_london(c, W, H, rnd, t, mode):
    fire, ruin = mode == "fire", mode == "ruin"
    _vgrad(c, W, 0, H * 0.66, (0.22, 0.08, 0.1) if fire else (0.5, 0.5, 0.55), (0.98, 0.55, 0.15) if fire else (0.85, 0.78, 0.7))
    if not ruin:
        for k in range(8): c.set_source_rgba(0.12, 0.08, 0.1, 0.5); c.new_path(); c.arc(W * rnd.uniform(0, 1), H * rnd.uniform(0.03, 0.22), W * rnd.uniform(0.1, 0.22), 0, 7); c.fill()
    n = 5 if H > W else 9
    for row, (yy, sc) in enumerate(((0.6, 0.78), (0.68, 1.0))):
        for k in range(n + 1):
            x = W * (k + (row % 2) * 0.5) / n; s = W / n / 290 * sc * 1.15
            if fire: thing(c, "flame", x + W * 0.04, H * yy - 300 * s, s * 2.3, t)
            thing(c, "house_1666", x, H * yy, s, t, "ruin" if ruin else None)
            if fire: thing(c, "flame", x - W * 0.03, H * yy, s * 0.95, t)
    _floor(c, W, H, H * 0.68, (0.5, 0.32, 0.22) if fire else (0.5, 0.46, 0.42), "sand")


def _bg_pepys_garden(c, W, H, rnd, t):     # night garden, brick wall, orange fire glow behind the roofs
    _vgrad(c, W, 0, H * 0.6, (0.1, 0.08, 0.2), (0.95, 0.5, 0.18)); n = 5 if H > W else 9
    for k in range(n + 1):
        x = W * k / n; s = W / n / 290 * 1.1; thing(c, "flame", x + W * 0.08, H * 0.36, s * 1.7, t)
        poly(c, [(x - 150 * s, H * 0.6), (x - 150 * s, H * 0.4), (x, H * 0.33), (x + 150 * s, H * 0.4), (x + 150 * s, H * 0.6)], (0.16, 0.12, 0.18), 4)
    _stone_wall(c, W, H * 0.5, H * 0.66, (0.6, 0.34, 0.27), rnd, bw=110, bh=46); _floor(c, W, H, H * 0.66, (0.33, 0.46, 0.26), "sand")


def _bg_pepys_bedroom(c, W, H, rnd, t):    # timbered bedroom, big window with a far orange glow
    _vgrad(c, W, 0, H * 0.66, (0.42, 0.34, 0.34), (0.55, 0.42, 0.36)); x0, x1, y0, y1 = W * 0.52, W * 0.95, H * 0.12, H * 0.42
    for k in range(5): c.set_source_rgb(0.3, 0.19, 0.12); c.set_line_width(W * 0.02); c.new_path(); c.move_to(W * k / 4, 0); c.line_to(W * k / 4, H * 0.66); c.stroke()
    poly(c, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], (0.1, 0.1, 0.25), 10); c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip(); _vgrad(c, W, y0 + (y1 - y0) * 0.35, y1, (0.15, 0.1, 0.25), (1, 0.55, 0.15))
    for k in range(6): xx = x0 + (x1 - x0) * k / 5; poly(c, [(xx - 60, y1), (xx - 60, y1 - 90), (xx, y1 - 140), (xx + 60, y1 - 90), (xx + 60, y1)], (0.13, 0.1, 0.15), 3)
    thing(c, "flame", x0 + (x1 - x0) * 0.7, y1 - 110, 0.5, t); c.restore()
    for f in (0.0, 0.5, 1.0): c.set_source_rgb(0.85, 0.75, 0.6); c.set_line_width(14); c.new_path(); c.move_to(x0 + (x1 - x0) * f, y0); c.line_to(x0 + (x1 - x0) * f, y1); c.move_to(x0, y0 + (y1 - y0) * f); c.line_to(x1, y0 + (y1 - y0) * f); c.stroke()
    _floor(c, W, H, H * 0.66, (0.45, 0.3, 0.2), "planks")


EXTRA_BGS = {"london_fire": lambda c, W, H, r, t: _bg_london(c, W, H, r, t, "fire"), "london_1666": lambda c, W, H, r, t: _bg_london(c, W, H, r, t, "day"), "london_ruins": lambda c, W, H, r, t: _bg_london(c, W, H, r, t, "ruin"),
    "pepys_garden": _bg_pepys_garden, "pepys_bedroom": _bg_pepys_bedroom}

_GL = (0.74, 0.9, 0.96)
LOOKS.update({
    "glass_king": dict(outfit="royal_robe", cloth=_GL, skin=(0.83, 0.94, 0.98), hair="short", haircol=(0.62, 0.82, 0.9), head="crown", female=False),
    "glass_man": dict(outfit="tunic", cloth=_GL, cloth2=(0.66, 0.85, 0.93), skin=(0.83, 0.94, 0.98), hair="short", haircol=(0.62, 0.82, 0.9), female=False),
    "glass_lady": dict(outfit="gown", cloth=_GL, cloth2=(0.66, 0.85, 0.93), skin=(0.83, 0.94, 0.98), hair="long_wavy", haircol=(0.62, 0.82, 0.9), female=True),
    "charles_vi": dict(outfit="royal_robe", cloth=(0.2, 0.32, 0.66), skin="fair", hair="bob", haircol="blonde", head="crown", female=False),
    "charles_vi_nocrown": dict(outfit="royal_robe", cloth=(0.2, 0.32, 0.66), skin="fair", hair="bob", haircol="blonde", female=False),
    "charles_vi_child": dict(outfit="royal_robe", cloth=(0.2, 0.32, 0.66), skin="fair", hair="bob", haircol="blonde", head="crown", female=False, body="child"),
    "charles_vi_old": dict(outfit="royal_robe", cloth=(0.2, 0.32, 0.66), skin="fair", hair="bob", haircol="grey", beard="grey", head="crown", female=False),
    "isabeau": dict(outfit="gown", cloth=(0.75, 0.2, 0.3), cloth2="gold", skin="light", hair="braids", haircol="brown", head="crown", jewel="pearls", female=True),
    "pius_ii": dict(outfit="robe", cloth=(0.95, 0.93, 0.88), skin="fair", hair="short", haircol="grey", head="cap", headcloth="red", jewel="cross", female=False),
    "purple_lady": dict(outfit="gown", cloth=PURP, cloth2=PURP, skin="fair", hair="bun", haircol="black", jewel="pearls", female=True),
    "purple_lady_plain": dict(outfit="gown", cloth="linen", cloth2="cream", skin="fair", hair="bun", haircol="black", female=True),
    "purple_senator": dict(outfit="robe", cloth=PURP, skin="tan", hair="receding", haircol="grey", jewel="collar", female=False, body="round"),
    "dye_worker": dict(outfit="peasant", cloth=(0.8, 0.7, 0.5), cloth2=(0.55, 0.2, 0.45), skin="olive", hair="short_curly", haircol="black", beard="black", female=False),
    "pepys": dict(outfit="victorian", cloth=(0.5, 0.33, 0.2), cloth2="cream", skin="fair", hair="periwig", haircol="brown", female=False),
    "pepys_nightgown": dict(outfit="robe", cloth=(0.95, 0.94, 0.9), skin="fair", hair="short", haircol="brown", head="nightcap", female=False),
    "admiral_penn": dict(outfit="victorian", cloth="navy", cloth2="white", skin="fair", hair="long", haircol="grey", female=False, body="broad"),
    "batten": dict(outfit="victorian", cloth="maroon", cloth2="brown", skin="fair", hair="periwig", haircol="grey", female=False, body="round"),
    "baker_1666": dict(outfit="peasant", cloth="white", cloth2="brown", skin="fair", hair="short", haircol="brown", head="cap", headcloth="white", female=False, body="round"),
    "henry_viii_plain": dict(outfit="royal_robe", cloth=(0.7, 0.15, 0.15), skin="fair", hair="short", haircol="red", beard="red", head="crown", female=False, body="round"),
})


# ================================================================== added 18 Dec 2026: Henry VIII's court (Tudor England)
def _h_tudor_cap(c, cx, cy, r, lw, cloth):      # flat black velvet cap with jewels and a white feather
    blob(c, [(cx - r * 0.9, cy - r * 0.95), (cx - r * 1.75, cy - r * 1.25), (cx - r * 1.7, cy - r * 1.6), (cx - r * 0.8, cy - r * 1.35), (cx + r * 0.1, cy - r * 1.25)], (0.97, 0.96, 0.92), lw * .8, 0.5)
    blob(c, [(cx - r * 1.3, cy - r * 0.62), (cx - r * 1.15, cy - r * 1.05), (cx, cy - r * 1.32), (cx + r * 1.15, cy - r * 1.05), (cx + r * 1.3, cy - r * 0.62), (cx, cy - r * 0.78)], col(cloth, (0.13, 0.12, 0.15)), lw, 0.45)
    blob(c, [(cx - r * 1.22, cy - r * 0.42), (cx - r * 1.2, cy - r * 0.72), (cx, cy - r * 0.9), (cx + r * 1.2, cy - r * 0.72), (cx + r * 1.22, cy - r * 0.42), (cx, cy - r * 0.6)], shade(col(cloth, (0.13, 0.12, 0.15)), 1.5), lw * .8, 0.45)
    for k in range(5): x = cx + (k - 2) * r * 0.45; ellipse(c, x, cy - r * (0.75 - 0.035 * (k - 2) ** 2), r * 0.08, r * 0.08, GOLD if k % 2 == 0 else (0.85, 0.15, 0.2), lw * .5)


def _h_plain_cap(c, cx, cy, r, lw, cloth):      # plain Tudor flat cap
    cc = col(cloth, (0.2, 0.16, 0.14))
    blob(c, [(cx - r * 1.2, cy - r * 0.6), (cx - r * 1.05, cy - r * 1.05), (cx, cy - r * 1.28), (cx + r * 1.05, cy - r * 1.05), (cx + r * 1.2, cy - r * 0.6), (cx, cy - r * 0.78)], cc, lw, 0.45)
    blob(c, [(cx - r * 1.1, cy - r * 0.42), (cx - r * 1.1, cy - r * 0.7), (cx, cy - r * 0.88), (cx + r * 1.1, cy - r * 0.7), (cx + r * 1.1, cy - r * 0.42), (cx, cy - r * 0.6)], shade(cc, 1.4), lw * .8, 0.45)


def _h_gable(c, cx, cy, r, lw, cloth):          # English gable hood (Katherine of Aragon)
    for sd in (-1, 1): poly(c, [(cx + sd * r * 0.78, cy - r * 0.75), (cx + sd * r * 1.2, cy - r * 0.5), (cx + sd * r * 1.22, cy + r * 1.05), (cx + sd * r * 0.88, cy + r * 1.05)], (0.16, 0.14, 0.18), lw)
    poly(c, [(cx - r * 1.2, cy - r * 0.42), (cx - r * 1.05, cy - r * 0.85), (cx, cy - r * 1.5), (cx + r * 1.05, cy - r * 0.85), (cx + r * 1.2, cy - r * 0.42), (cx, cy - r * 0.95)], (0.16, 0.14, 0.18), lw)
    poly(c, [(cx - r * 1.08, cy - r * 0.3), (cx - r * 0.98, cy - r * 0.56), (cx, cy - r * 1.14), (cx + r * 0.98, cy - r * 0.56), (cx + r * 1.08, cy - r * 0.3), (cx, cy - r * 0.8)], GOLD, lw * .8)
    for k in (-.7, -.35, 0, .35, .7): ellipse(c, cx + k * r, cy - r * (0.97 - abs(k) * 0.56), r * 0.06, r * 0.06, (0.98, 0.97, 0.93), lw * .4)


def _h_french(c, cx, cy, r, lw, cloth):         # round French hood with pearls (Anne Boleyn, Louise of Savoy)
    blob(c, [(cx - r * 1.12, cy - r * 0.1), (cx - r * 1.02, cy - r * 0.95), (cx, cy - r * 1.38), (cx + r * 1.02, cy - r * 0.95), (cx + r * 1.12, cy - r * 0.1), (cx + r * 0.85, cy - r * 0.6), (cx, cy - r * 0.95), (cx - r * 0.85, cy - r * 0.6)], col(cloth, (0.16, 0.14, 0.18)), lw, 0.45)
    for k in range(9): a = math.pi * (1.1 + k * 0.1); ellipse(c, cx + math.cos(a) * r * 0.97, cy - r * 0.12 + math.sin(a) * r * 0.9, r * 0.07, r * 0.07, (0.98, 0.97, 0.93), lw * .5)


def _h_hood(c, cx, cy, r, lw, cloth):           # outlaw hood (Robin Hood) with a feather
    cc = col(cloth, (0.28, 0.48, 0.25)); poly(c, [(cx + r * 0.5, cy - r * 1.0), (cx + r * 1.45, cy - r * 1.95), (cx + r * 0.75, cy - r * 0.85)], (0.85, 0.2, 0.15), lw * .8)
    blob(c, [(cx - r * 1.15, cy + r * 0.95), (cx - r * 1.22, cy - r * 0.3), (cx - r * 0.75, cy - r * 1.15), (cx - r * 0.1, cy - r * 1.4), (cx + r * 0.75, cy - r * 1.1), (cx + r * 1.2, cy - r * 0.3), (cx + r * 1.12, cy + r * 0.95), (cx + r * 0.86, cy - r * 0.1), (cx, cy - r * 0.72), (cx - r * 0.86, cy - r * 0.1)], cc, lw, 0.45)


def _h_cardinal(c, cx, cy, r, lw, cloth):       # cardinal's red biretta
    poly(c, [(cx - r * 0.88, cy - r * 0.5), (cx - r * 1.0, cy - r * 1.2), (cx - r * 0.35, cy - r * 1.08), (cx, cy - r * 1.35), (cx + r * 0.35, cy - r * 1.08), (cx + r * 1.0, cy - r * 1.2), (cx + r * 0.88, cy - r * 0.5), (cx, cy - r * 0.72)], (0.78, 0.1, 0.14), lw)


def _h_wet_mud(c, cx, cy, r, lw, cloth):        # mud dripping down the head
    blob(c, [(cx - r * 1.05, cy + r * 0.2), (cx - r * 1.0, cy - r * 0.8), (cx, cy - r * 1.25), (cx + r * 1.0, cy - r * 0.8), (cx + r * 1.08, cy + r * 0.5), (cx + r * 0.8, cy - r * 0.2), (cx + r * 0.45, cy - r * 0.05), (cx + r * 0.2, cy - r * 0.45), (cx - r * 0.2, cy - r * 0.25), (cx - r * 0.5, cy - r * 0.5), (cx - r * 0.75, cy + r * 0.05)], (0.42, 0.29, 0.17), lw, 0.5)
    blob(c, [(cx + r * 0.55, cy + r * 0.45), (cx + r * 0.8, cy + r * 0.4), (cx + r * 0.78, cy + r * 0.7), (cx + r * 0.58, cy + r * 0.72)], (0.42, 0.29, 0.17), lw * .6, 0.5)


EXTRA_HEADS = {"tudor_cap": _h_tudor_cap, "plain_cap": _h_plain_cap, "gable_hood": _h_gable, "french_hood": _h_french, "outlaw_hood": _h_hood, "cardinal_hat": _h_cardinal, "wet_mud": _h_wet_mud}

_RED, _WOOD, _DWOOD, _WHITE = (0.72, 0.13, 0.14), (0.55, 0.36, 0.2), (0.38, 0.24, 0.13), (0.96, 0.94, 0.89)


def _line(c, pts, w, cc=INK):
    c.set_source_rgb(*cc); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.stroke()


def _txt(c, s, x, y, fs, cc=INK, font="Bebas Neue", maxw=None):
    c.select_font_face(font); c.set_font_size(fs); tw = c.text_extents(s).x_advance
    if maxw and tw > maxw: c.set_font_size(fs * maxw / tw); tw = maxw
    c.set_source_rgb(*cc); c.move_to(x - tw / 2, y); c.show_text(s)


def _dagger(c, t, lab):            # dagger pointing down (tip at base)
    poly(c, [(0, 0), (-20, -60), (-17, -190), (17, -190), (20, -60)], (0.82, 0.86, 0.9), 6); _line(c, [(0, -30), (0, -180)], 4, (0.6, 0.64, 0.7))
    poly(c, [(-62, -190), (62, -190), (56, -214), (-56, -214)], GOLD, 6); poly(c, [(-14, -214), (14, -214), (12, -290), (-12, -290)], (0.45, 0.16, 0.16), 6); ellipse(c, 0, -300, 22, 22, (0.85, 0.15, 0.2), 6)


def _tudor_bed(c, t, lab):         # grand four-poster seen from the side. label: straw | feather | made | stab
    for x in (-330, 330): poly(c, [(x - 16, 0), (x + 16, 0), (x + 16, -520), (x - 16, -520)], _DWOOD, 6)
    if lab != "sit": poly(c, [(-330, -300), (330, -300), (330, -130), (-330, -130)], (0.45, 0.12, 0.2), 4)
    for k in range(9 if lab != "sit" else 0): _line(c, [(-300 + k * 75, -300), (-300 + k * 75, -130)], 4, (0.36, 0.08, 0.16))
    for sx in (-1, 1): blob(c, [(sx * 345, -520), (sx * 230, -520), (sx * 262, -330), (sx * 300, -120), (sx * 352, -120)], _RED, 6, 0.35); _line(c, [(sx * 350, -300), (sx * 270, -300)], 12, GOLD)
    poly(c, [(-365, -500), (365, -500), (365, -580), (-365, -580)], _RED, 7)
    for k in range(13): poly(c, [(-365 + k * 56.2, -500), (-365 + (k + 1) * 56.2, -500), (-365 + (k + .5) * 56.2, -468)], GOLD, 4)
    poly(c, [(-345, -20), (345, -20), (345, -95), (-345, -95)], _WOOD, 7)
    if lab in ("straw", "stab"):
        blob(c, [(-325, -92), (-330, -165), (0, -182), (330, -165), (325, -92)], (0.9, 0.76, 0.42), 6, 0.3); rr = random.Random(3)
        for _ in range(60): x, y = rr.uniform(-310, 310), rr.uniform(-165, -98); _line(c, [(x, y), (x + rr.uniform(-22, 22), y + rr.uniform(-12, 12))], 4, (0.7, 0.54, 0.24))
        if lab == "stab": yy = -120 - abs(math.sin(t * 5)) * 110; c.save(); c.translate(30, yy); _dagger(c, t, None); c.restore()
    elif lab == "sit":             # covers pulled up: put a person behind it (front thing)
        poly(c, [(-322, 60), (322, 60), (330, -60), (-330, -60)], (0.4, 0.1, 0.24), 6)
        blob(c, [(-322, -60), (-315, -235), (-160, -290), (0, -300), (160, -290), (315, -235), (322, -60)], (0.5, 0.14, 0.3), 7, 0.35)
        blob(c, [(-300, -225), (-160, -305), (0, -318), (160, -305), (300, -225), (150, -262), (0, -274), (-150, -262)], (0.98, 0.98, 0.96), 6, 0.4)
        for k in range(5): ellipse(c, -190 + k * 95, -165, 17, 17, GOLD, 4)
    else:
        blob(c, [(-325, -92), (-335, -180), (-160, -215), (0, -200), (160, -215), (335, -180), (325, -92)], _WHITE, 6, 0.4)
        if lab != "feather":
            blob(c, [(-190, -92), (-190, -205), (0, -222), (200, -212), (340, -185), (332, -60), (70, -52), (-180, -60)], (0.5, 0.14, 0.3), 6, 0.3)
            for k in range(5): ellipse(c, -110 + k * 95, -135, 17, 17, GOLD, 4)
            blob(c, [(-322, -180), (-310, -250), (-250, -262), (-195, -240), (-200, -180)], (1, 1, 1), 6, 0.5)
            poly(c, [(-190, -210), (-150, -216), (-140, -60), (-180, -60)], (0.98, 0.98, 0.96), 4)
            for k in range(4): ellipse(c, -165, -190 + k * 38, 4, 8, INK, 0, stroke=False)


def _red_cross_wall(c, t, lab):    # brick garden wall with two big red crosses
    poly(c, [(-430, 0), (430, 0), (430, -330), (-430, -330)], (0.72, 0.4, 0.3), 7)
    for r in range(8):
        y = -r * 41; _line(c, [(-428, y), (428, y)], 3, (0.5, 0.26, 0.2))
        for k in range(10): x = -430 + k * 95 + (r % 2) * 47; (x < 428) and _line(c, [(x, y), (x, y - 41)], 3, (0.5, 0.26, 0.2))
    poly(c, [(-445, -325), (445, -325), (445, -358), (-445, -358)], (0.82, 0.76, 0.66), 6)
    if lab == "plain": return
    for x in (-215, 215):
        for a, b in (((-80, -250), (80, -90)), ((80, -250), (-80, -90))): _line(c, [(x + a[0], a[1]), (x + b[0], b[1])], 44, (0.45, 0.05, 0.05)); _line(c, [(x + a[0], a[1]), (x + b[0], b[1])], 32, (0.9, 0.1, 0.1))
        for d in (-30, 25): _line(c, [(x + d, -110), (x + d, -60)], 10, (0.9, 0.1, 0.1))


def _easement(c, t, lab):          # the Great House of Easement: two storeys of plank seats, no walls
    poly(c, [(-470, 0), (470, 0), (470, -520), (-470, -520)], (0.62, 0.38, 0.28), 7); poly(c, [(-510, -515), (0, -660), (510, -515)], (0.42, 0.26, 0.2), 7)
    for y in (-20, -265):
        poly(c, [(-440, y), (440, y), (440, y - 215), (-440, y - 215)], (0.28, 0.19, 0.14), 5); poly(c, [(-440, y), (440, y), (440, y - 75), (-440, y - 75)], _WOOD, 6)
        poly(c, [(-440, y - 75), (440, y - 75), (425, y - 105), (-425, y - 105)], (0.7, 0.5, 0.3), 5)
        for k in range(14): ellipse(c, -403 + k * 62, y - 90, 23, 9, (0.1, 0.07, 0.05), 4)


def _waste_chamber(c, t, lab):     # brick chamber filled head-high with muck (family friendly brown sludge)
    poly(c, [(-260, 0), (260, 0), (260, -470), (-260, -470)], (0.6, 0.34, 0.26), 8)
    for r in range(11):
        y = -r * 43; _line(c, [(-256, y), (256, y)], 3, (0.42, 0.22, 0.17))
        for k in range(6): x = -260 + k * 95 + (r % 2) * 47; (x < 256) and _line(c, [(x, y), (x, y - 43)], 3, (0.42, 0.22, 0.17))
    blob(c, [(-215, -8), (-215, -345), (-120, -372), (-20, -345), (90, -375), (215, -345), (215, -8)], (0.36, 0.25, 0.13), 7, 0.4)
    for k in range(7): b = (t * .5 + k / 7) % 1; ellipse(c, -170 + k * 56, -60 - b * 250, 10 + 12 * b, 10 + 12 * b, (0.45, 0.33, 0.18), 4)
    _line(c, [(305, 0), (305, -375)], 8, (0.95, 0.85, 0.2)); _line(c, [(288, -375), (322, -375)], 8, (0.95, 0.85, 0.2)); _line(c, [(288, 0), (322, 0)], 8, (0.95, 0.85, 0.2))


def _gong_bucket(c, t, lab):       # scrubbing brush and bucket
    thing(c, "bucket", -60, 0, 1.2, t); poly(c, [(30, -20), (190, -20), (190, -60), (30, -60)], _WOOD, 6)
    for k in range(12): _line(c, [(38 + k * 13, -18), (36 + k * 13, 8)], 6, (0.85, 0.75, 0.5))


def _cockentrice(c, t, lab):       # front half piglet, back half rooster, on a golden platter. label "raw" adds needle and gap
    raw = lab == "raw"; ellipse(c, 0, -14, 290, 32, GOLD, 7); ellipse(c, 0, -20, 240, 22, shade(GOLD, 0.85), 4)
    if not raw:
        for k in range(9): ellipse(c, -230 + k * 57, -26, 30, 18, (0.35, 0.6, 0.28), 4)
    g = 22 if raw else 0
    cc1, cc2 = ((0.97, 0.72, 0.68), (0.95, 0.82, 0.66)) if raw else ((0.85, 0.5, 0.22), (0.93, 0.68, 0.25))
    for k in range(5): a = 0.2 + k * 0.28; c.save(); c.translate(170 + g, -150); c.rotate(a); blob(c, [(-18, 0), (-30, -120), (0, -180), (26, -110), (16, 0)], [(0.15, 0.4, 0.35), (0.8, 0.25, 0.15), (0.2, 0.3, 0.55), (0.95, 0.65, 0.2), (0.15, 0.4, 0.35)][k], 6, 0.5); c.restore()
    limb(c, [(110 + g, -60), (150 + g, -35), (200 + g, -30)], 24, (0.95, 0.75, 0.25))
    blob(c, [(0 + g, -45), (0 + g, -205), (90 + g, -215), (190 + g, -170), (195 + g, -100), (110 + g, -45)], cc2, 7, 0.45)
    limb(c, [(-110 - g, -70), (-150 - g, -35), (-190 - g, -32)], 34, cc1)
    blob(c, [(0 - g, -45), (0 - g, -205), (-90 - g, -205), (-165 - g, -170), (-165 - g, -90), (-90 - g, -45)], cc1, 7, 0.45)
    ellipse(c, -190 - g, -190, 78, 70, cc1, 7)
    for dx in (-35, 35): poly(c, [(-190 - g + dx - 24, -245), (-190 - g + dx + 24, -245), (-190 - g + dx * 1.5, -300)], shade(cc1, 0.88), 6)
    ellipse(c, -235 - g, -178, 34, 26, shade(cc1, 0.9), 6)
    for dx in (-10, 10): ellipse(c, -235 - g + dx, -178, 5, 8, INK, 0, stroke=False)
    ellipse(c, -195 - g, -208, 9, 11, INK, 0, stroke=False); ellipse(c, -240 - g, -140, 22, 22, (0.85, 0.15, 0.12), 5)
    for k in range(6): y = -62 - k * 26; _line(c, [(-g - 14, y), (g + 14, y - 12)], 7 if raw else 6, (0.2, 0.12, 0.1))
    if raw: _line(c, [(40, -205), (110, -300)], 9, (0.75, 0.78, 0.84)); c.set_source_rgb(0.2, 0.12, 0.1); c.set_line_width(5); c.new_path(); c.move_to(110, -300); c.curve_to(200, -400, 60, -400, 20, -205); c.stroke()


def _spit_roast(c, t, lab):        # joints of beef turning over a fire
    for dx in (-150, 0, 150): c.save(); c.translate(dx, 0); thing(c, "flame", 0, 0, 1.0, t + dx); c.restore()
    for x in (-250, 250): _line(c, [(x, 0), (x, -215)], 20, (0.3, 0.3, 0.33)); _line(c, [(x - 22, -235), (x, -212), (x + 22, -235)], 12, (0.3, 0.3, 0.33))
    _line(c, [(-290, -215), (320, -215)], 14, (0.45, 0.46, 0.5)); _line(c, [(320, -215), (320, -215 + 50 * math.cos(t * 4))], 12, (0.45, 0.46, 0.5))
    w = 8 * math.sin(t * 4)
    for x in (-150, 0, 150): blob(c, [(x - 68, -215 + w), (x - 45, -265 + w), (x + 45, -265 - w), (x + 68, -215 - w), (x + 45, -165 - w), (x - 45, -165 + w)], (0.6, 0.3, 0.15), 7, 0.5); _line(c, [(x - 25, -250), (x - 15, -182)], 6, (0.85, 0.6, 0.4)); _line(c, [(x + 20, -250), (x + 28, -182)], 6, (0.85, 0.6, 0.4))


def _wine_fountain(c, t, lab):     # gilded fountain pouring red wine (label BEER = amber)
    wc = (0.85, 0.6, 0.15) if lab == "BEER" else (0.6, 0.06, 0.16)
    poly(c, [(-190, 0), (190, 0), (170, -40), (-170, -40)], (0.8, 0.76, 0.68), 7); blob(c, [(-200, -120), (-150, -40), (150, -40), (200, -120)], (0.88, 0.84, 0.75), 7, 0.2); ellipse(c, 0, -120, 200, 30, wc, 7)
    poly(c, [(-30, -115), (30, -115), (22, -330), (-22, -330)], GOLD, 7); blob(c, [(-105, -335), (-70, -280), (70, -280), (105, -335)], GOLD, 7, 0.2); ellipse(c, 0, -335, 105, 18, wc, 6)
    poly(c, [(-14, -335), (14, -335), (10, -420), (-10, -420)], GOLD, 6); ellipse(c, 0, -440, 34, 34, GOLD, 6); thing(c, "crown", 0, -468, 0.7)
    for sx in (-1, 1):
        for k, q in enumerate((1.0, 0.65)):
            c.set_source_rgb(*wc); c.set_line_width(15); c.new_path(); c.move_to(sx * 95 * q, -330); c.curve_to(sx * 170 * q, -330, sx * 160 * q, -220, sx * 155 * q, -115 + 4 * math.sin(t * 9 + k)); c.stroke()
        for k in range(3): p = (t * 1.5 + k / 3) % 1; ellipse(c, sx * (148 + 8 * k), -122 - 26 * math.sin(p * math.pi), 8, 8, wc, 2)


def _gold_monkey(c, t, lab):       # monkey covered in gold leaf
    g, gd = (0.98, 0.8, 0.25), (0.86, 0.62, 0.15); w = math.sin(t * 4) * 12
    c.set_source_rgb(*INK); c.set_line_width(28); c.new_path(); c.move_to(55, -40); c.curve_to(190, -20, 190, -190, 120 + w, -200); c.stroke(); c.set_source_rgb(*gd); c.set_line_width(17); c.new_path(); c.move_to(55, -40); c.curve_to(190, -20, 190, -190, 120 + w, -200); c.stroke()
    blob(c, [(-70, 0), (-75, -90), (-45, -170), (45, -170), (75, -90), (70, 0)], g, 7, 0.5); ellipse(c, 0, -70, 40, 52, (1, 0.92, 0.6), 4)
    for sx in (-1, 1): limb(c, [(sx * 48, -150), (sx * 105, -120 + sx * w), (sx * 98, -190 + sx * w)], 28, g); ellipse(c, sx * 45, -8, 38, 18, gd, 6); ellipse(c, sx * 88, -250, 30, 32, g, 6); ellipse(c, sx * 88, -250, 15, 17, (1, 0.9, 0.6), 3)
    ellipse(c, 0, -250, 82, 78, g, 7); blob(c, [(-55, -262), (-30, -292), (0, -275), (30, -292), (55, -262), (45, -205), (0, -188), (-45, -205)], (1, 0.92, 0.65), 5, 0.5)
    for sx in (-22, 22): ellipse(c, sx, -258, 11, 14, (1, 1, 1), 4); ellipse(c, sx + 2, -256, 5, 7, INK, 0, stroke=False)
    c.set_source_rgb(*INK); c.set_line_width(6); c.new_path(); c.arc(0, -222, 22, 0.2, math.pi - 0.2); c.stroke()
    for k in range(4): a = math.sin(((t * 1.1 + k / 4) % 1) * math.pi); star(c, (-70, 75, -30, 110)[k], (-300, -90, -60, -300)[k], 18 + 18 * a, (1, 1, 0.85), a)


def _dragon_kite(c, t, lab):       # canvas dragon firework pulled on a rope
    _line(c, [(-420, -330), (420, -400)], 5, (0.4, 0.3, 0.2)); w = math.sin(t * 3) * 14; G = (0.3, 0.6, 0.32)
    c.save(); c.translate(0, w)
    blob(c, [(-190, -210), (-60, -270), (90, -260), (230, -200), (360, -240), (330, -170), (220, -140), (80, -160), (-70, -150)], G, 8, 0.5)
    for (x, sg) in ((-20, 1), (90, 1)): poly(c, [(x, -255), (x + 10, -420 + w), (x + 70, -360), (x + 120, -400 + w), (x + 110, -250)], (0.92, 0.6, 0.2), 7)
    blob(c, [(-330, -215), (-300, -275), (-215, -290), (-160, -240), (-180, -170), (-260, -165), (-325, -180)], G, 8, 0.45); poly(c, [(-225, -285), (-195, -335), (-185, -275)], (0.92, 0.6, 0.2), 6)
    ellipse(c, -235, -245, 18, 18, (1, 1, 0.7), 5); ellipse(c, -238, -244, 7, 10, INK, 0, stroke=False)
    f = 1 + 0.2 * math.sin(t * 15); blob(c, [(-325, -200), (-420 * f, -250), (-400, -205), (-470 * f, -185), (-400, -175), (-420 * f, -130)], (1, 0.5, 0.1), 6, 0.4); blob(c, [(-328, -197), (-385 * f, -215), (-400 * f, -188), (-380 * f, -165)], (1, 0.88, 0.35), 0, 0.4)
    c.restore()


def _broken_pole(c, t, lab):       # snapped vaulting pole
    for sg, a in ((-1, -0.5), (1, 0.55)):
        c.save(); c.translate(sg * 45, -90); c.rotate(a); poly(c, [(sg * 10, -14), (sg * 260, -14), (sg * 260, 14), (sg * 0, 14), (sg * 28, 4), (sg * -8, -4)], (0.72, 0.52, 0.3), 7); c.restore()
    for k in range(5): a = -math.pi * (0.2 + 0.15 * k); _line(c, [(math.cos(a) * 70, -90 + math.sin(a) * 70), (math.cos(a) * 110, -90 + math.sin(a) * 110)], 9, (0.95, 0.75, 0.15))


def _legs_in_mud(c, t, lab):       # the king upside down in a muddy ditch: only his legs stick out, kicking
    for sx in (-1, 1):
        k = math.sin(t * 9 + sx) * 24; limb(c, [(sx * 34, -40), (sx * 52, -170), (sx * 45 + k, -300)], [62, 52, 42], (0.97, 0.95, 0.9)); _line(c, [(sx * 35, -135), (sx * 68, -135)], 12, GOLD)
        blob(c, [(sx * 45 + k - 28, -290), (sx * 45 + k - 26, -330), (sx * 45 + k + 30, -345), (sx * 45 + k + 70, -320), (sx * 45 + k + 25, -292)], (0.2, 0.15, 0.13), 6, 0.45)
    blob(c, [(-110, -20), (-85, -85), (0, -100), (85, -85), (110, -20)], _RED, 7, 0.45); _line(c, [(-80, -62), (80, -62)], 12, GOLD)
    blob(c, [(-260, 10), (-230, -38), (-120, -46), (0, -34), (120, -46), (230, -38), (260, 10)], (0.42, 0.29, 0.17), 7, 0.45)
    for k in range(5): p = (t * 1.1 + k / 5) % 1; ellipse(c, -190 + k * 95, -40 - 110 * math.sin(p * math.pi), 11, 14, (0.42, 0.29, 0.17), 4)


def _mud_front(c, t, lab):         # strip of wet mud (front layer; hides the feet)
    blob(c, [(-560, 60), (-560, -20), (-360, -42), (-160, -22), (40, -44), (240, -22), (420, -42), (560, -18), (560, 60)], (0.42, 0.29, 0.17), 7, 0.45)
    for k in range(5): ellipse(c, -420 + k * 210, 10, 60, 10, (0.52, 0.38, 0.23), 0, stroke=False)


def _hawk(c, t, lab):              # hunting hawk with spread wings
    f = math.sin(t * 8) * 30
    for sx in (-1, 1): blob(c, [(sx * 25, -150), (sx * 150, -240 - f), (sx * 270, -210 - f), (sx * 210, -160 - f * .6), (sx * 140, -120), (sx * 40, -95)], (0.5, 0.35, 0.22), 7, 0.45)
    blob(c, [(-48, -60), (-45, -160), (0, -205), (45, -160), (48, -60), (20, 0), (-20, 0)], (0.85, 0.75, 0.58), 7, 0.5)
    for k in range(6): _line(c, [(-20 + (k % 3) * 20, -130 + (k // 3) * 35), (-14 + (k % 3) * 20, -118 + (k // 3) * 35)], 6, (0.5, 0.35, 0.22))
    ellipse(c, 0, -215, 42, 40, (0.5, 0.35, 0.22), 7); poly(c, [(28, -225), (66, -205), (30, -198)], (0.98, 0.78, 0.2), 5); ellipse(c, 14, -226, 9, 9, (1, 0.9, 0.3), 4); ellipse(c, 15, -226, 4, 4, INK, 0, stroke=False)


def _unicorn_horn(c, t, lab):      # long spiral horn on a velvet cushion
    blob(c, [(-210, 0), (-225, -60), (0, -78), (225, -60), (210, 0)], (0.45, 0.15, 0.45), 7, 0.35)
    c.save(); c.translate(-190, -88); c.rotate(-0.42); poly(c, [(0, -32), (430, -3), (430, 3), (0, 32)], (0.97, 0.93, 0.82), 7)
    for k in range(9): x = 20 + k * 43; h = 32 * (1 - x / 430); _line(c, [(x, h), (x + 24, -h)], 6, (0.75, 0.66, 0.48))
    c.restore()


def _ointment(c, t, lab):          # apothecary pot of the king's ointment
    poly(c, [(-95, 0), (95, 0), (105, -135), (-105, -135)], (0.95, 0.95, 0.97), 7); poly(c, [(-95, -40), (97, -40), (101, -100), (-101, -100)], (0.22, 0.38, 0.68), 5); _txt(c, lab or "BY THE KING", 0, -56, 44, (1, 1, 1), maxw=180)
    blob(c, [(-100, -138), (-60, -185), (0, -200), (60, -185), (100, -138)], (0.85, 0.9, 0.7), 6, 0.45); ellipse(c, 25, -172, 12, 12, (0.98, 0.98, 1), 4); ellipse(c, -35, -165, 10, 10, (0.9, 0.35, 0.3), 4)


def _coral_pearls(c, t, lab):      # red coral branch, pearls and gold powder
    for p, w in ((((-110, 0), (-115, -90), (-165, -170)), 26), (((-115, -80), (-70, -150), (-80, -220)), 22), (((-74, -150), (-30, -190)), 18), (((-135, -125), (-190, -130)), 16)): limb(c, p, w, (0.88, 0.25, 0.22), 6)
    for k, (x, y) in enumerate(((30, -22), (75, -22), (120, -22), (52, -60), (98, -60), (75, -98))): ellipse(c, x, y, 24, 24, (0.97, 0.96, 0.94), 5); ellipse(c, x - 7, y - 8, 6, 6, (1, 1, 1), 0, stroke=False)
    blob(c, [(150, 0), (190, -50), (225, -62), (265, -45), (300, 0)], GOLD, 6, 0.45)


def _worms(c, t, lab):             # wriggling earthworms on a dish
    ellipse(c, 0, -16, 210, 34, (0.9, 0.9, 0.93), 7)
    for k in range(5):
        x = -135 + k * 65; w = math.sin(t * 5 + k) * 14
        for wd, cc in ((32, INK), (22, (0.86, 0.5, 0.48))): c.set_source_rgb(*cc); c.set_line_width(wd); c.set_line_cap(cairo.LINE_CAP_ROUND); c.new_path(); c.move_to(x - 35, -25); c.curve_to(x - 20, -110 - w, x + 25, 10, x + 35 + w, -95 - (k % 2) * 35); c.stroke()


def _football_boots(c, t, lab):    # Henry's leather football boots (ankle high, laced)
    for dx, dy in ((70, -35), (-60, 0)):
        c.save(); c.translate(dx, dy)
        blob(c, [(-75, -10), (-80, -150), (-70, -215), (15, -215), (20, -120), (110, -85), (135, -30), (125, -8)], (0.5, 0.3, 0.17), 8, 0.35); poly(c, [(-82, -12), (135, -12), (130, 8), (-80, 8)], (0.25, 0.15, 0.1), 6)
        for k in range(4): _line(c, [(-5, -200 + k * 28), (28 + k * 8, -188 + k * 28)], 7, (0.95, 0.88, 0.7))
        poly(c, [(-78, -215), (20, -215), (20, -190), (-78, -190)], (0.72, 0.48, 0.28), 6); c.restore()


def _church_bell(c, t, lab):       # big bronze bell swinging
    c.save(); c.translate(0, -300); c.rotate(math.sin(t * 4) * 0.16); c.translate(0, 300)
    poly(c, [(-70, -300), (70, -300), (70, -332), (-70, -332)], _DWOOD, 7); ellipse(c, 0, -22, 22, 22, (0.35, 0.3, 0.25), 6)
    blob(c, [(-150, -30), (-125, -70), (-95, -190), (-60, -285), (0, -302), (60, -285), (95, -190), (125, -70), (150, -30), (0, -18)], (0.82, 0.6, 0.25), 8, 0.35)
    _line(c, [(-112, -95), (112, -95)], 7, (0.55, 0.38, 0.14)); _line(c, [(-72, -240), (72, -240)], 7, (0.55, 0.38, 0.14)); c.set_source_rgba(1, 1, 1, 0.4); c.set_line_width(14); c.new_path(); c.move_to(-60, -220); c.line_to(-85, -120); c.stroke(); c.restore()


def _bell_tower(c, t, lab):        # church bell tower with a lead spire; label "gone" = rubble
    if lab == "gone":
        rr = random.Random(8)
        for r, n in ((0, 8), (1, 6), (2, 4), (3, 2)):
            for k in range(n): x = (k - (n - 1) / 2) * 72 + rr.uniform(-8, 8); poly(c, [(x - 36, -r * 44), (x + 34, -r * 44 + 4), (x + 36, -44 - r * 44), (x - 34, -46 - r * 44)], shade((0.72, 0.68, 0.6), rr.uniform(.85, 1.1)), 6)
        c.save(); c.translate(150, -60); c.rotate(0.9); c.scale(0.55, 0.55); _church_bell(c, 0, None); c.restore(); return
    poly(c, [(-105, 0), (105, 0), (105, -380), (-105, -380)], (0.75, 0.71, 0.63), 8); poly(c, [(-125, -380), (0, -620), (125, -380)], (0.45, 0.5, 0.56), 8)
    for y in range(1, 9): _line(c, [(-102, -y * 42), (102, -y * 42)], 3, (0.55, 0.51, 0.44))
    poly(c, [(-65, -215), (-65, -320), (0, -362), (65, -320), (65, -215)], (0.15, 0.12, 0.12), 6); c.save(); c.translate(0, -218); c.scale(0.36, 0.36); _church_bell(c, t, None); c.restore()
    poly(c, [(-32, 0), (-32, -95), (0, -125), (32, -95), (32, 0)], _DWOOD, 6); _line(c, [(0, -620), (0, -670)], 7, GOLD); _line(c, [(-18, -650), (18, -650)], 7, GOLD)


def _black_tomb(c, t, lab):        # black marble sarcophagus; label: a coronet name plate, or "dust"
    poly(c, [(-300, 0), (300, 0), (300, -70), (-300, -70)], (0.78, 0.74, 0.68), 7); blob(c, [(-230, -70), (-285, -190), (285, -190), (230, -70)], (0.13, 0.13, 0.16), 8, 0.1)
    poly(c, [(-310, -190), (310, -190), (290, -232), (-290, -232)], (0.2, 0.2, 0.24), 7); c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(12); c.new_path(); c.move_to(-240, -165); c.line_to(-60, -165); c.stroke()
    if lab == "dust": c.save(); c.translate(150, -232); c.scale(0.8, 0.8); thing(c, "spider_web", 0, 0, 1.0); c.restore()
    elif lab: _txt(c, lab, 0, -108, 62, GOLD, "DM Serif Display", 400)


def _dream_tomb(c, t, lab):        # Henry's dream monument: horse statue on an arch, golden king and queen, rows of statues
    poly(c, [(-330, 0), (330, 0), (330, -60), (-330, -60)], (0.9, 0.86, 0.78), 7)
    for x in (-280, -170, 170, 280): poly(c, [(x - 20, -60), (x + 20, -60), (x + 20, -330), (x - 20, -330)], (0.92, 0.88, 0.8), 6)
    poly(c, [(-320, -330), (320, -330), (320, -380), (-320, -380)], GOLD, 7)
    for x in (-225, 225): blob(c, [(x - 28, -60), (x - 30, -200), (x, -235), (x + 30, -200), (x + 28, -60)], GOLD, 6, 0.4); ellipse(c, x, -250, 24, 26, GOLD, 6)
    for x in (-70, 70): blob(c, [(x - 60, -62), (x - 60, -115), (x + 60, -115), (x + 60, -62)], GOLD, 6, 0.4); ellipse(c, x - 48, -118, 22, 22, GOLD, 5)
    c.save(); c.translate(0, -378); c.scale(0.62, 0.62)
    for x in (-70, -35, 50, 82): poly(c, [(x - 12, 0), (x + 12, 0), (x + 12, -95), (x - 12, -95)], GOLD, 7)
    blob(c, [(-100, -80), (-95, -165), (70, -165), (105, -80)], GOLD, 8, 0.45); blob(c, [(55, -130), (110, -240), (165, -235), (175, -195), (125, -190), (100, -95)], GOLD, 8, 0.4)
    blob(c, [(-35, -150), (-35, -265), (35, -265), (35, -150)], shade(GOLD, 1.1), 8, 0.35); ellipse(c, 0, -300, 34, 36, shade(GOLD, 1.1), 8); thing(c, "crown", 0, -328, 0.75); c.restore()
    for k in range(4): a = math.sin(((t + k / 4) % 1) * math.pi); star(c, (-250, 240, -90, 120)[k], (-400, -300, -560, -470)[k], 16 + 16 * a, (1, 1, 0.8), a)


def _floor_slab(c, t, lab):        # plain black slab in a checkered chapel floor
    for r in range(4):
        y0, y1 = -r * 55, -(r + 1) * 55
        for k in range(-5, 5):
            f0, f1 = 1 - r * 0.07, 1 - (r + 1) * 0.07; poly(c, [(k * 90 * f0, y0), ((k + 1) * 90 * f0, y0), ((k + 1) * 90 * f1, y1), (k * 90 * f1, y1)], (0.9, 0.87, 0.8) if (k + r) % 2 else (0.62, 0.58, 0.54), 3)
    poly(c, [(-260, -18), (260, -18), (225, -200), (-225, -200)], (0.12, 0.12, 0.14), 8)
    for k, ln in enumerate((lab or "JANE SEYMOUR|HENRY VIII|CHARLES I").split("|")): _txt(c, ln, 0, -150 + k * 52, 46, (0.9, 0.85, 0.7), "DM Serif Display", 360)


def _gold_fork(c, t, lab):         # big sweetmeat fork (insert)
    poly(c, [(-14, 0), (14, 0), (9, -210), (-9, -210)], GOLD, 7); ellipse(c, 0, 0, 22, 22, (0.85, 0.15, 0.2), 6)
    blob(c, [(-9, -205), (-42, -235), (-42, -255), (42, -255), (42, -235), (9, -205)], GOLD, 7, 0.3)
    for sx in (-34, 34): poly(c, [(sx - 9, -250), (sx + 9, -250), (sx, -370)], GOLD, 6)


def _sugar_castle(c, t, lab):      # sugar sculpture ("subtlety")
    ellipse(c, 0, -12, 220, 30, (0.85, 0.87, 0.92), 7); P, Q = (1, 0.93, 0.95), (0.97, 0.75, 0.82)
    poly(c, [(-150, -20), (150, -20), (150, -150), (-150, -150)], P, 7)
    for x in (-150, 150, 0):
        h = -290 if x == 0 else -220; poly(c, [(x - 42, -20), (x + 42, -20), (x + 42, h), (x - 42, h)], P, 7); poly(c, [(x - 54, h), (x + 54, h), (x, h - 95)], Q, 7); ellipse(c, x, h + 55, 12, 18, Q, 4)
        _line(c, [(x, h - 95), (x, h - 135)], 5); poly(c, [(x, h - 135), (x + 38, h - 122), (x, h - 108)], (0.85, 0.15, 0.2), 4)
    blob(c, [(-24, -20), (-24, -70), (0, -92), (24, -70), (24, -20)], Q, 5, 0.4)


def _egg_mountain(c, t, lab):
    for r in range(7):
        n = 9 - r
        for k in range(n): ellipse(c, (k - (n - 1) / 2) * 64, -34 - r * 52, 30, 38, [(0.98, 0.94, 0.86), (0.93, 0.8, 0.64)][(k * 3 + r) % 2], 5)


def _log_pile(c, t, lab):
    for r in range(6):
        n = 7 - r
        for k in range(n): x, y = (k - (n - 1) / 2) * 84, -40 - r * 70; ellipse(c, x, y, 41, 39, (0.85, 0.66, 0.42), 6); ellipse(c, x, y, 24, 22, (0.92, 0.76, 0.52), 4); ellipse(c, x, y, 8, 8, (0.7, 0.5, 0.3), 3)


def _tapestry_hand(c, t, lab):     # the king's tapestry with greasy hand prints
    _line(c, [(-250, -420), (250, -420)], 16, _DWOOD); poly(c, [(-225, -10), (225, -10), (225, -415), (-225, -415)], (0.22, 0.36, 0.3), 7); poly(c, [(-200, -35), (200, -35), (200, -390), (-200, -390)], (0.75, 0.62, 0.35), 5); poly(c, [(-182, -52), (182, -52), (182, -372), (-182, -372)], (0.28, 0.45, 0.5), 5)
    c.save(); c.translate(-60, -90); c.scale(0.85, 0.85); thing(c, "dog", 0, 0, 1.1); c.restore(); thing(c, "flowers", 130, -62, 0.5)
    for (x, y, a) in ((60, -250, 0.2), (-110, -290, -0.3), (120, -130, 0.5)):
        c.save(); c.translate(x, y); c.rotate(a); c.set_source_rgba(0.35, 0.22, 0.08, 0.85); c.new_path(); c.arc(0, 0, 28, 0, 7); c.fill(); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(4): c.new_path(); c.move_to(-20 + k * 13, -15); c.line_to(-28 + k * 19, -62); c.stroke()
        c.new_path(); c.move_to(22, 5); c.line_to(48, -18); c.stroke(); c.restore()


def _red_beard(c, t, lab):         # Henry's red-gold beard fallen on the floor
    blob(c, [(-110, -165), (-120, -90), (-70, -25), (0, 0), (70, -25), (120, -90), (110, -165), (50, -135), (0, -128), (-50, -135)], (0.86, 0.42, 0.14), 8, 0.45)
    for k in range(7): _line(c, [(-75 + k * 25, -120), (-52 + k * 17, -45 + abs(k - 3) * -8)], 5, (0.66, 0.28, 0.08))
    blob(c, [(-75, -178), (0, -200), (75, -178), (110, -192), (60, -158), (0, -168), (-60, -158), (-110, -192)], (0.86, 0.42, 0.14), 7, 0.45)


def _love_letter(c, t, lab):
    poly(c, [(-190, 0), (190, 0), (190, -250), (-190, -250)], (0.97, 0.92, 0.78), 7); _line(c, [(-188, -248), (0, -105), (188, -248)], 7); ellipse(c, 0, -110, 46, 46, (0.8, 0.12, 0.15), 6); thing(c, "heart", 0, -78, 0.42)


def _pill_box(c, t, lab):          # box of big round pills
    poly(c, [(-170, 0), (170, 0), (170, -95), (-170, -95)], _WOOD, 7); _txt(c, lab or "ONCE A WEEK", 0, -30, 56, (1, 0.95, 0.8), maxw=300)
    for r in range(2):
        for k in range(6 - r): ellipse(c, -125 + r * 25 + k * 50, -112 - r * 40, 26, 26, (0.4, 0.55, 0.3), 5); ellipse(c, -133 + r * 25 + k * 50, -120 - r * 40, 6, 6, (0.7, 0.82, 0.6), 0, stroke=False)


def _tower(c, t, lab):             # lonely Tudor brick tower; a worried little king in the window
    B = (0.7, 0.36, 0.28); poly(c, [(-120, 0), (120, 0), (110, -480), (-110, -480)], B, 8)
    for y in range(1, 15): _line(c, [(-114, -y * 33), (114, -y * 33)], 3, (0.52, 0.25, 0.2))
    for k in range(5): x = -120 + k * 60; poly(c, [(x - 22, -480), (x + 22, -480), (x + 22, -525), (x - 22, -525)], B, 6)
    poly(c, [(-58, -270), (58, -270), (58, -410), (-58, -410)], (0.98, 0.85, 0.45), 8); c.save(); c.translate(0, -2); c.rectangle(-56, -408, 112, 138); c.clip()
    person(c, 0, -90, 0.5, look="henry_big", emo="scared", pose="shock", t=t); c.restore()
    poly(c, [(-38, 0), (-38, -100), (0, -140), (38, -100), (38, 0)], _DWOOD, 7)
    for (a, b) in (((-60, -110), (60, -20)), ((60, -110), (-60, -20))): _line(c, [a, b], 22, INK); _line(c, [a, b], 13, (0.75, 0.56, 0.34))


def _gold_collar(c, t, lab):
    for k in range(13): a = math.pi * (0.02 + k * 0.08); x, y = math.cos(a) * 170, -210 + math.sin(a) * 170; ellipse(c, x, y, 26, 26, GOLD, 6); ellipse(c, x, y, 12, 12, (0.85, 0.12, 0.2) if k % 2 else (0.2, 0.4, 0.8), 4)
    ellipse(c, 0, -10, 40, 44, GOLD, 7); ellipse(c, 0, -10, 20, 24, (0.2, 0.65, 0.4), 4)


def _outlaw_kit(c, t, lab):        # bow, arrow and hood on the wall
    c.set_source_rgb(*INK); c.set_line_width(24); c.new_path(); c.arc(-60, -170, 170, -1.25, 1.25); c.stroke(); c.set_source_rgb(0.62, 0.42, 0.22); c.set_line_width(13); c.new_path(); c.arc(-60, -170, 170, -1.25, 1.25); c.stroke()
    _line(c, [(-6, -331), (-6, -9)], 5, (0.9, 0.88, 0.8)); _line(c, [(-150, -170), (170, -170)], 10, _WOOD); poly(c, [(165, -190), (215, -170), (165, -150)], (0.7, 0.73, 0.78), 6)
    for dx in (-150, -128): poly(c, [(dx, -170), (dx - 28, -196), (dx - 6, -196), (dx + 18, -170), (dx - 6, -144), (dx - 28, -144)], (0.85, 0.2, 0.15), 5)


EXTRA_THINGS.update({"dagger": _dagger, "tudor_bed": _tudor_bed, "red_cross_wall": _red_cross_wall, "easement": _easement, "waste_chamber": _waste_chamber, "scrub_bucket": _gong_bucket, "cockentrice": _cockentrice,
    "spit_roast": _spit_roast, "wine_fountain": _wine_fountain, "gold_monkey": _gold_monkey, "dragon_kite": _dragon_kite, "broken_pole": _broken_pole, "legs_in_mud": _legs_in_mud, "mud_front": _mud_front, "hawk": _hawk,
    "unicorn_horn": _unicorn_horn, "ointment": _ointment, "coral_pearls": _coral_pearls, "worms": _worms, "football_boots": _football_boots, "church_bell": _church_bell, "bell_tower": _bell_tower, "black_tomb": _black_tomb,
    "dream_tomb": _dream_tomb, "floor_slab": _floor_slab, "gold_fork": _gold_fork, "sugar_castle": _sugar_castle, "egg_mountain": _egg_mountain, "log_pile": _log_pile, "tapestry_hand": _tapestry_hand, "red_beard": _red_beard,
    "love_letter": _love_letter, "pill_box": _pill_box, "brick_tower": _tower, "gold_collar": _gold_collar, "outlaw_kit": _outlaw_kit})


def _bg_hampton(c, W, H, rnd, t):  # red-brick Tudor palace (gatehouse, towers, chimneys) behind a lawn
    _vgrad(c, W, 0, H * .66, (0.5, 0.74, 0.92), (0.92, 0.92, 0.84)); B, u = (0.72, 0.36, 0.27), H / 1080
    for k in range(4): c.set_source_rgba(1, 1, 1, .75); c.new_path(); c.save(); c.translate(W * (.1 + k * .27), H * (.1 + .05 * (k % 2))); c.scale(120 * u, 26 * u); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill()
    for k in range(9): x = W * (.06 + k * .11); poly(c, [(x - 12 * u, H * .4), (x + 12 * u, H * .4), (x + 12 * u, H * .24), (x - 12 * u, H * .24)], shade(B, .85), 4); poly(c, [(x - 18 * u, H * .24), (x + 18 * u, H * .24), (x + 18 * u, H * .225), (x - 18 * u, H * .225)], (0.85, 0.78, 0.68), 4)
    poly(c, [(0, H * .68), (W, H * .68), (W, H * .34), (0, H * .34)], B, 6); _line(c, [(0, H * .34), (W, H * .34)], 16 * u, (0.85, 0.78, 0.68))
    for k in range(12):
        x = W * (.04 + k * .084)
        for y in (.41, .53): poly(c, [(x - 26 * u, H * (y + .075)), (x + 26 * u, H * (y + .075)), (x + 26 * u, H * y), (x - 26 * u, H * y)], (0.75, 0.86, 0.92), 5); _line(c, [(x, H * y), (x, H * (y + .075))], 4, (0.9, 0.85, 0.75))
    for x in (W * .39, W * .61): poly(c, [(x - 60 * u, H * .68), (x + 60 * u, H * .68), (x + 60 * u, H * .16), (x - 60 * u, H * .16)], shade(B, 1.08), 6); blob(c, [(x - 66 * u, H * .165), (x - 40 * u, H * .1), (x, H * .06), (x + 40 * u, H * .1), (x + 66 * u, H * .165)], (0.35, 0.42, 0.5), 6, .45)
    poly(c, [(W * .42, H * .68), (W * .58, H * .68), (W * .58, H * .25), (W * .42, H * .25)], shade(B, 1.02), 6); blob(c, [(W * .46, H * .68), (W * .46, H * .52), (W * .5, H * .46), (W * .54, H * .52), (W * .54, H * .68)], (0.2, 0.13, 0.1), 6, .3)
    poly(c, [(W * .465, H * .42), (W * .535, H * .42), (W * .535, H * .31), (W * .465, H * .31)], (0.75, 0.86, 0.92), 5); _floor(c, W, H, H * .68, (0.47, 0.64, 0.36), "sand")


def _bg_tudor_room(c, W, H, rnd, t, mode="hall"):   # oak linenfold panels, tapestry / window; mode hall | bedroom | gallery
    u = H / 1080; _vgrad(c, W, 0, H * .66, (0.56, 0.37, 0.22), (0.45, 0.28, 0.16))
    for k in range(13): x = W * k / 12; _line(c, [(x, H * .3), (x, H * .66)], 8 * u, (0.3, 0.18, 0.1)); [(_line(c, [(x + W / 12 * f, H * .35), (x + W / 12 * f, H * .61)], 4 * u, (0.38, 0.23, 0.13))) for f in (.3, .5, .7)]
    for y in (.3, .66): _line(c, [(0, H * y), (W, H * y)], 14 * u, (0.3, 0.18, 0.1))
    c.set_source_rgb(0.93, 0.88, 0.77); c.rectangle(0, 0, W, H * .295); c.fill(); _line(c, [(0, H * .295), (W, H * .295)], 12 * u, (0.3, 0.18, 0.1))
    for k in range(7): x = W * (k + .5) / 7; _line(c, [(x, 0), (x, H * .06)], 20 * u, (0.35, 0.22, 0.12))
    def rose(x, y, r):
        for k in range(5): a = k * 1.2566 - 1.57; ellipse(c, x + math.cos(a) * r * .6, y + math.sin(a) * r * .6, r * .5, r * .5, _RED, 4)
        for k in range(5): a = k * 1.2566 - 1.57; ellipse(c, x + math.cos(a) * r * .3, y + math.sin(a) * r * .3, r * .28, r * .28, (1, 1, 1), 3)
        ellipse(c, x, y, r * .17, r * .17, GOLD, 3)
    if mode == "gallery": xs = (.2, .5, .8)
    else: xs = (.5,) if mode == "bedroom" else (.16, .84)
    for x in xs:
        x0, x1 = W * x - 130 * u, W * x + 130 * u; poly(c, [(x0, H * .5), (x1, H * .5), (x1, H * .1), (x0, H * .1)], (0.78, 0.89, 0.94) if mode != "bedroom" else (0.14, 0.17, 0.36), 12 * u)
        for f in (.33, .66): _line(c, [(x0 + (x1 - x0) * f, H * .1), (x0 + (x1 - x0) * f, H * .5)], 9 * u, (0.85, 0.78, 0.66))
        _line(c, [(x0, H * .3), (x1, H * .3)], 9 * u, (0.85, 0.78, 0.66))
    if mode == "hall": poly(c, [(W * .33, H * .56), (W * .67, H * .56), (W * .67, H * .09), (W * .33, H * .09)], (0.2, 0.34, 0.3), 8 * u); poly(c, [(W * .345, H * .535), (W * .655, H * .535), (W * .655, H * .115), (W * .345, H * .115)], (0.3, 0.46, 0.42), 5 * u); [rose(W * q, H * r, 46 * u) for q, r in ((.42, .23), (.58, .23), (.5, .34), (.42, .45), (.58, .45))]
    else: [rose(W * q, H * .2, 40 * u) for q in ((.35, .65) if mode == "gallery" else (.12, .88))]
    _floor(c, W, H, H * .66, (0.66, 0.52, 0.34), "planks")


def _bg_tudor_kitchen(c, W, H, rnd, t):  # whitewashed kitchen with two huge fire arches and spits
    u = H / 1080; _stone_wall(c, W, 0, H * .66, (0.9, 0.85, 0.74), rnd, 190, 90)
    for x in (.22, .78):
        X = W * x; blob(c, [(X - 270 * u, H * .67), (X - 270 * u, H * .36), (X, H * .22), (X + 270 * u, H * .36), (X + 270 * u, H * .67)], (0.2, 0.13, 0.11), 12 * u, .3)
        for d in (-120, 0, 120): thing(c, "flame", X + d * u, H * .67, 1.5 * u, d)
        _line(c, [(X - 250 * u, H * .5), (X + 250 * u, H * .5)], 11 * u, (0.45, 0.46, 0.5))
        for d in (-110, 60): blob(c, [(X + (d - 70) * u, H * .5), (X + (d - 30) * u, H * .455), (X + (d + 50) * u, H * .455), (X + (d + 75) * u, H * .5), (X + (d + 40) * u, H * .55), (X + (d - 40) * u, H * .55)], (0.6, 0.3, 0.15), 6, .5)
    _line(c, [(W * .42, H * .25), (W * .58, H * .25)], 10 * u, _DWOOD)
    for k in range(4): x = W * (.435 + k * .043); _line(c, [(x, H * .25), (x, H * .3)], 5 * u); ellipse(c, x, H * .34, 32 * u, 30 * u, (0.75, 0.45, 0.2), 5)
    _floor(c, W, H, H * .66, (0.62, 0.55, 0.47), "tiles")


def _bg_tudor_garden(c, W, H, rnd, t):  # palace garden with a brick wall carrying big red crosses
    u = H / 1080; _vgrad(c, W, 0, H * .5, (0.5, 0.74, 0.92), (0.9, 0.93, 0.86))
    for k in range(5): x = W * (.1 + k * .2); ellipse(c, x, H * .2, 120 * u, 95 * u, (0.33, 0.55, 0.3), 5)
    _stone_wall(c, W, H * .24, H * .66, (0.73, 0.4, 0.3), rnd, 110, 46); poly(c, [(-9, H * .24), (W + 9, H * .24), (W + 9, H * .205), (-9, H * .205)], (0.84, 0.78, 0.68), 6)
    for x in (.2, .5, .8):
        X, Y = W * x, H * .43
        for a in (1, -1): _line(c, [(X - 75 * u, Y - a * 75 * u), (X + 75 * u, Y + a * 75 * u)], 46 * u, (0.45, 0.05, 0.05)); _line(c, [(X - 75 * u, Y - a * 75 * u), (X + 75 * u, Y + a * 75 * u)], 34 * u, (0.9, 0.1, 0.1))
    _floor(c, W, H, H * .66, (0.45, 0.62, 0.35), "sand")


def _bg_cloth_of_gold(c, W, H, rnd, t):  # field of golden and striped tents with a canvas palace
    u = H / 1080; _vgrad(c, W, 0, H * .6, (0.45, 0.72, 0.93), (0.95, 0.93, 0.82)); c.set_source_rgb(0.5, 0.67, 0.38); c.rectangle(0, H * .5, W, H * .5); c.fill()
    poly(c, [(W * .36, H * .56), (W * .64, H * .56), (W * .64, H * .27), (W * .36, H * .27)], (0.93, 0.87, 0.73), 6)
    for k in range(9): x = W * (.36 + k * .035); poly(c, [(x - 14 * u, H * .27), (x + 14 * u, H * .27), (x + 14 * u, H * .245), (x - 14 * u, H * .245)], (0.93, 0.87, 0.73), 4)
    for k in range(5): x = W * (.4 + k * .05); poly(c, [(x - 22 * u, H * .45), (x + 22 * u, H * .45), (x + 22 * u, H * .32), (x - 22 * u, H * .32)], (0.7, 0.85, 0.92), 5)
    def tent(x, y, s, a, b):
        poly(c, [(x - 120 * s, y), (x + 120 * s, y), (x + 135 * s, y - 130 * s), (x - 135 * s, y - 130 * s)], a, 5)
        for k in (-2, 0, 2): poly(c, [(x + (k * 27 - 13) * s, y), (x + (k * 27 + 13) * s, y), (x + (k * 30 + 15) * s, y - 130 * s), (x + (k * 30 - 15) * s, y - 130 * s)], b, 3)
        poly(c, [(x - 150 * s, y - 126 * s), (x, y - 290 * s), (x + 150 * s, y - 126 * s)], b, 5); poly(c, [(x - 50 * s, y - 126 * s), (x, y - 290 * s), (x + 50 * s, y - 126 * s)], a, 4); _line(c, [(x, y - 290 * s), (x, y - 345 * s)], 5); poly(c, [(x, y - 345 * s), (x + 48 * s, y - 330 * s), (x, y - 312 * s)], _RED, 4)
    Y = (0.97, 0.8, 0.3)
    for x, y, s, a, b in ((.05, .58, .8, _WHITE, _RED), (.28, .58, .75, _WHITE, (0.2, 0.36, 0.66)), (.72, .58, .75, _WHITE, _RED), (.95, .58, .8, _WHITE, (0.2, 0.36, 0.66)), (.15, .65, 1.15, (1, 0.93, 0.65), Y), (.85, .65, 1.15, (1, 0.93, 0.65), Y)): tent(W * x, H * y, s * u, a, b)
    _floor(c, W, H, H * .66, (0.52, 0.68, 0.38), "sand")


def _bg_ditch(c, W, H, rnd, t):    # green fields with a wide muddy ditch across the front
    u = H / 1080; background(c, W, H, "field", 4)
    for x in (.08, .3, .74, .93): ellipse(c, W * x, H * .46, 105 * u, 95 * u, (0.33, 0.55, 0.3), 5); _line(c, [(W * x, H * .54), (W * x, H * .6)], 22 * u, _DWOOD)
    blob(c, [(-60, H * .8), (W * .25, H * .755), (W * .6, H * .78), (W + 60, H * .75), (W + 60, H * 1.1), (-60, H * 1.1)], (0.42, 0.29, 0.17), 8, .4)
    for _ in range(14): ellipse(c, rnd.uniform(0, W), rnd.uniform(H * .83, H), rnd.uniform(50, 120) * u, 10 * u, (0.52, 0.38, 0.23), 0, stroke=False)
    for k in range(22): x = W * k / 21; [_line(c, [(x + d * u, H * .775), (x + d * 2 * u, H * .735)], 5 * u, (0.28, 0.48, 0.25)) for d in (-9, 0, 9)]


EXTRA_BGS.update({"hampton_court": _bg_hampton, "tudor_hall": lambda c, W, H, r, t: _bg_tudor_room(c, W, H, r, t, "hall"), "tudor_bedroom": lambda c, W, H, r, t: _bg_tudor_room(c, W, H, r, t, "bedroom"),
    "tudor_gallery": lambda c, W, H, r, t: _bg_tudor_room(c, W, H, r, t, "gallery"), "tudor_kitchen": _bg_tudor_kitchen, "tudor_garden": _bg_tudor_garden, "cloth_of_gold": _bg_cloth_of_gold, "ditch_field": _bg_ditch})

_HB = dict(skin="fair", hair="short", haircol="red", female=False)
LOOKS.update({
    "henry_young": dict(_HB, outfit="tunic", cloth=(0.75, 0.15, 0.17), cloth2="cream", head="tudor_cap", jewel="collar", body="broad"),
    "henry_beard": dict(_HB, outfit="tunic", cloth=(0.75, 0.15, 0.17), cloth2="cream", head="tudor_cap", jewel="collar", body="broad", beard="red"),
    "henry_big": dict(_HB, outfit="royal_robe", cloth=(0.72, 0.15, 0.16), head="tudor_cap", jewel="collar", body="round", beard="red"),
    "henry_night": dict(_HB, outfit="robe", cloth="cream", head="nightcap", body="round", beard="red"),
    "henry_muddy": dict(_HB, outfit="tunic", cloth=(0.5, 0.3, 0.18), cloth2=(0.45, 0.32, 0.2), head="wet_mud", body="broad", beard="red"),
    "henry_outlaw": dict(_HB, outfit="tunic", cloth=(0.28, 0.48, 0.25), cloth2="brown", head="outlaw_hood", body="broad"),
    "outlaw": dict(outfit="tunic", cloth=(0.35, 0.5, 0.28), cloth2="brown", skin="fair", hair="short", haircol="brown", beard="brown", head="outlaw_hood", headcloth=(0.35, 0.5, 0.28), female=False),
    "henry_sport": dict(_HB, outfit="tunic", cloth="white", cloth2="cream", head=None, body="broad", beard="red"),
    "katherine": dict(outfit="gown", cloth=(0.2, 0.28, 0.5), cloth2="gold", skin="light", hair="bun", haircol="auburn", head="gable_hood", jewel="pearls", female=True),
    "anne_boleyn": dict(outfit="gown", cloth=(0.2, 0.42, 0.3), cloth2="cream", skin="light", hair="long", haircol="black", head="french_hood", jewel="pearls", female=True),
    "tudor_lady": dict(outfit="gown", cloth="maroon", cloth2="cream", skin="light", hair="bun", haircol="blonde", head="french_hood", headcloth="maroon", jewel="pearls", female=True),
    "louise_savoy": dict(outfit="gown", cloth="black", cloth2="white", skin="light", hair="bun", haircol="brown", head="french_hood", jewel="cross", female=True),
    "francis_i": dict(outfit="tunic", cloth=(0.2, 0.35, 0.7), cloth2="white", skin="fair", hair="bob", haircol="brown", head="tudor_cap", headcloth=(0.2, 0.3, 0.55), jewel="collar", beard="brown", female=False),
    "wolsey": dict(outfit="robe", cloth=(0.78, 0.1, 0.14), skin="fair", hair="short", haircol="grey", head="cardinal_hat", jewel="cross", body="round", female=False),
    "thomas_boleyn": dict(outfit="robe", cloth=(0.3, 0.22, 0.35), skin="fair", hair="short", haircol="brown", head="plain_cap", beard="brown", female=False),
    "tudor_courtier": dict(outfit="tunic", cloth="navy", cloth2="grey", skin="fair", hair="short", haircol="blonde", head="plain_cap", female=False),
    "tudor_courtier_2": dict(outfit="tunic", cloth="green", cloth2="cream", skin="fair", hair="bob", haircol="brown", head="plain_cap", headcloth="maroon", beard="brown", female=False),
    "tudor_courtier_3": dict(outfit="tunic", cloth="orange", cloth2="brown", skin="tan", hair="short", haircol="black", head="plain_cap", female=False),
    "yeoman": dict(outfit="tunic", cloth=(0.8, 0.12, 0.14), cloth2=(0.8, 0.12, 0.14), skin="fair", hair="short", haircol="brown", head="plain_cap", beard="brown", female=False, body="broad"),
    "yeoman_2": dict(outfit="tunic", cloth=(0.8, 0.12, 0.14), cloth2=(0.8, 0.12, 0.14), skin="tan", hair="short", haircol="black", head="plain_cap", female=False),
    "tudor_cook": dict(outfit="peasant", cloth="white", cloth2="brown", skin="fair", hair="short", haircol="brown", head="plain_cap", headcloth="white", body="round", female=False),
    "scullion": dict(outfit="egypt_kilt", cloth="white", skin="fair", hair="short_curly", haircol="brown", female=False),
    "scullion_2": dict(outfit="egypt_kilt", cloth="white", skin="tan", hair="short", haircol="black", female=False, body="round"),
    "partridge": dict(outfit="tunic", cloth=(0.25, 0.4, 0.45), cloth2="brown", skin="fair", hair="bob", haircol="auburn", head="plain_cap", headcloth="black", beard="auburn", female=False),
    "moody": dict(outfit="tunic", cloth=(0.3, 0.45, 0.65), cloth2="brown", skin="fair", hair="short_curly", haircol="brown", female=False),
    "butts": dict(outfit="robe", cloth="black", skin="fair", hair="short", haircol="grey", head="plain_cap", headcloth="black", jewel="cross", female=False),
    "gong_scourer": dict(outfit="peasant", cloth=(0.45, 0.38, 0.28), cloth2=(0.35, 0.28, 0.2), skin="fair", hair="short", haircol="brown", female=False),
    "will_sleepy": dict(outfit="robe", cloth="white", skin="fair", hair="short", haircol="brown", head="nightcap", female=False),
    "nelson": dict(outfit="victorian", cloth="navy", cloth2="white", skin="light", hair="short", haircol="grey", head="cocked_hat", jewel="cross", female=False),
})


def _legs_flat(c, t, lab):         # king flat on his back on the grass, dizzy stars, cap flying off
    blob(c, [(-280, 5), (280, 5), (240, -18), (-240, -18)], (0.36, 0.52, 0.26), 0, 0.4)
    for sx in (0, 1): limb(c, [(60, -50 - sx * 22), (170, -60 - sx * 40), (255, -120 - sx * 45)], [50, 44, 36], (0.95, 0.90, 0.76)); blob(c, [(240, -118 - sx * 45), (275, -110 - sx * 45), (292, -180 - sx * 45), (262, -190 - sx * 45)], (0.35, 0.22, 0.14), 5, 0.4)
    blob(c, [(-110, -12), (-120, -90), (0, -135), (90, -100), (95, -15)], (0.75, 0.15, 0.17), 7, 0.45); limb(c, [(-70, -85), (-85, -165), (-140, -205)], 34, (0.75, 0.15, 0.17)); ellipse(c, -145, -212, 17, 16, SKINS["fair"], 4)
    c.save(); c.translate(-185, -72); c.rotate(-1.25); ellipse(c, 0, 0, 64, 68, SKINS["fair"], 6)
    blob(c, [(-60, 5), (-48, 65), (0, 98), (48, 65), (60, 5), (32, 40), (0, 47), (-32, 40)], HAIRS["red"], 6, 0.45); blob(c, [(-64, -5), (-58, -55), (0, -80), (58, -55), (64, -5), (30, -42), (-30, -42)], HAIRS["red"], 6, 0.45)
    face(c, 0, 0, 64, "shock", False, SKINS["fair"], t=t); c.restore()
    for k in range(4): a = t * 3 + k * 1.57; star(c, -200 + math.cos(a) * 95, -190 + math.sin(a) * 26, 22, (1, 0.9, 0.3), 1)
    c.save(); c.translate(-40, -260 + 14 * math.sin(t * 4)); c.rotate(0.4); _h_tudor_cap(c, 0, 60, 62, 5, None); c.restore()


def _narwhal(c, t, lab):           # smiling narwhal with a spiral tusk
    w = math.sin(t * 3) * 14; B = (0.55, 0.64, 0.74)
    blob(c, [(210, -110), (290, -190 + w), (340, -180 + w), (310, -125 + w), (345, -70 + w), (290, -70 + w)], B, 7, 0.45)
    blob(c, [(-230, -90), (-200, -175), (-90, -215), (80, -190), (220, -125), (210, -95), (60, -30), (-120, -25)], B, 8, 0.5); blob(c, [(-215, -75), (-90, -70), (90, -60), (60, -32), (-120, -27)], (0.9, 0.93, 0.95), 0, 0.5)
    for k in range(9): ellipse(c, -70 + (k * 67) % 250, -175 + (k * 41) % 70, 10, 7, (0.4, 0.48, 0.58), 0, stroke=False)
    poly(c, [(-222, -128), (-228, -152), (-520, -225)], (0.97, 0.93, 0.82), 7)
    for k in range(7): x = -250 - k * 36; y = -147 - k * 9.5; _line(c, [(x, y + 9 - k), (x - 14, y - 12 + k)], 5, (0.75, 0.66, 0.48))
    ellipse(c, -165, -125, 13, 15, INK, 0, stroke=False); ellipse(c, -169, -130, 4, 5, (1, 1, 1), 0, stroke=False); c.set_source_rgb(*INK); c.set_line_width(6); c.new_path(); c.arc(-190, -98, 26, 0.3, 1.8); c.stroke()
    blob(c, [(-60, -40), (-20, -45), (10, 20 + w), (-40, 10 + w)], shade(B, 0.85), 6, 0.45)


EXTRA_THINGS.update({"legs_flat": _legs_flat, "narwhal": _narwhal})


# ================================================================== added 18 Dec 2026 Shorts: London smoke kits 1774, Yongle's giraffe 1414, Sweden's bun king 1771
def _puff(c, x, y, r, a=0.8, cc=(0.86, 0.86, 0.84)):
    c.set_source_rgba(*cc, a); c.new_path(); c.arc(x, y, r, 0, 7); c.fill()
    c.set_source_rgba(0.45, 0.45, 0.46, a); c.set_line_width(max(2, r * .12)); c.new_path(); c.arc(x, y, r, 2.6, 5.9); c.stroke()


def _clay_pipe(c, t, lab):         # long white clay tobacco pipe with smoke (held in the hand at the stem)
    c.save(); c.rotate(-0.25)
    c.set_source_rgb(*INK); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(24); c.new_path(); c.move_to(-110, 8); c.line_to(150, 0); c.stroke()
    c.set_source_rgb(0.96, 0.94, 0.88); c.set_line_width(14); c.new_path(); c.move_to(-110, 8); c.line_to(150, 0); c.stroke()
    blob(c, [(128, 12), (118, -70), (190, -78), (196, -10), (165, 22)], (0.96, 0.94, 0.88), 6, 0.4); ellipse(c, 154, -74, 35, 11, (0.9, 0.42, 0.12), 5); c.restore()
    for k in range(4): ph = (t * .5 + k / 4) % 1; _puff(c, 128 + math.sin(ph * 6 + k) * 22, -125 - ph * 170, 18 + ph * 34, .85 * (1 - ph))


def _broken_pipe(c, t, lab):
    for a, b, r in (((-150, -12), (-20, -30), 1), ((15, -8), (110, -22), 0)):
        _line(c, [a, b], 24); _line(c, [a, b], 14, (0.96, 0.94, 0.88))
    blob(c, [(92, -8), (90, -90), (162, -92), (160, -22), (130, 2)], (0.96, 0.94, 0.88), 6, 0.4); ellipse(c, 126, -90, 35, 11, (0.35, 0.3, 0.28), 5)
    for x, y in ((-5, -8), (4, -36), (-12, -50)): poly(c, [(x, y), (x + 12, y - 5), (x + 7, y + 9)], (0.96, 0.94, 0.88), 3)


def _smoke_bellows(c, t, lab):     # hand bellows with a glowing tobacco bowl and a leather tube
    sq = math.sin(t * 5) * 16
    _line(c, [(105, -110), (165, -105), (190, -50), (150, -10), (60, -5), (-40, -8)], 26); _line(c, [(105, -110), (165, -105), (190, -50), (150, -10), (60, -5), (-40, -8)], 15, (0.62, 0.4, 0.22))
    poly(c, [(-40, -20), (-40, 4), (-85, 0), (-85, -16)], (0.95, 0.92, 0.82), 5)
    blob(c, [(60, -110), (-40, -175 - sq), (-165, -160 - sq), (-165, -60 + sq), (-40, -45 + sq)], (0.5, 0.28, 0.17), 6, 0.35)
    for k in range(3): _line(c, [(-150 + k * 40, -150 - sq * .8), (-150 + k * 40, -70 + sq * .8)], 4, (0.33, 0.18, 0.1))
    blob(c, [(70, -118), (-40, -195 - sq), (-180, -180 - sq), (-260, -172 - sq), (-260, -150 - sq), (-180, -152 - sq), (-40, -165 - sq)], _WOOD, 6, 0.3)
    blob(c, [(70, -102), (-40, -25 + sq), (-180, -40 + sq), (-260, -48 + sq), (-260, -70 + sq), (-180, -68 + sq), (-40, -55 + sq)], _WOOD, 6, 0.3)
    for k in range(5): ellipse(c, -150 + k * 42, -178 - sq + abs(k - 2) * 3, 5, 5, GOLD, 3)
    poly(c, [(60, -125), (115, -120), (115, -98), (60, -93)], GOLD, 5); poly(c, [(72, -125), (108, -125), (116, -185), (64, -185)], (0.78, 0.55, 0.2), 6); ellipse(c, 90, -186, 27, 9, (0.95, 0.4, 0.1), 5)
    for k in range(4): ph = (t * .6 + k / 4) % 1; _puff(c, 90 + math.sin(ph * 6 + k) * 18, -205 - ph * 110, 12 + ph * 26, .8 * (1 - ph))


def _patient(c, t, lab):           # soaked person flat on a plank table under a blanket, head on the left. label: out | smoke | warm | wife | wife_awake
    lab = lab or "out"; wife = lab.startswith("wife"); awake = lab == "wife_awake"; up = -8 * abs(math.sin(t * 6)) if awake else 0
    for x in (-190, 190): poly(c, [(x - 14, -70), (x + 14, -70), (x + 18, 0), (x - 18, 0)], _DWOOD, 6)
    poly(c, [(-250, -92), (250, -92), (250, -66), (-250, -66)], _WOOD, 6)
    for x in (-210, -150): ph = (t * .9 + x) % 1; ellipse(c, x, -60 + ph * 60, 6, 9, (0.55, 0.8, 0.95), 3)
    sk = (0.97, 0.8, 0.69) if awake else (0.74, 0.83, 0.86); hc = (0.45, 0.22, 0.12) if wife else (0.33, 0.22, 0.13)
    c.save(); c.translate(0, up)
    if wife: blob(c, [(-225, -150), (-250, -120), (-262, -60), (-240, -20), (-222, -60), (-205, -25), (-195, -80), (-170, -110)], hc, 5, 0.5)
    ellipse(c, -175, -138, 54, 50, sk, 6); blob(c, [(-228, -130), (-232, -175), (-190, -200), (-140, -192), (-150, -175), (-195, -168), (-212, -140)], hc, 5, 0.5)
    c.set_source_rgb(*INK); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(5)
    if awake:
        for x in (-182, -152): ellipse(c, x, -150, 12, 14, (1, 1, 1), 4); ellipse(c, x, -152, 5, 6, INK, 0, stroke=False)
        ellipse(c, -160, -118, 12, 14, (0.45, 0.1, 0.1), 5)
    else:
        for x in (-184, -152): c.new_path(); c.arc(x, -150, 10, 0.2, 2.94); c.stroke()
        c.new_path(); c.move_to(-178, -116); c.curve_to(-170, -123, -160, -109, -150, -117); c.stroke()
    blob(c, [(-128, -96), (-120, -165), (-40, -188), (40, -208), (90, -205), (130, -150), (215, -138), (245, -98), (60, -94)], (0.72, 0.3, 0.25) if not wife else (0.36, 0.5, 0.62), 7, 0.45)
    c.restore(); cc = (0.5, 0.18, 0.16) if not wife else (0.24, 0.35, 0.45)
    for x in (-70, 0, 150): _line(c, [(x, -105), (x + 8, -150)], 4, cc)
    if lab in ("smoke", "warm", "wife_awake"):
        if lab != "wife_awake":
            _line(c, [(290, -60), (200, -35), (170, -105), (128, -135)], 24); _line(c, [(290, -60), (200, -35), (170, -105), (128, -135)], 14, (0.62, 0.4, 0.22))
        if lab == "warm":
            for k in range(3):
                c.set_source_rgba(0.95, 0.45, 0.12, 0.9); c.set_line_width(9); c.new_path(); c.move_to(-40 + k * 60, -215); c.curve_to(-65 + k * 60, -245, -15 + k * 60, -265, -40 + k * 60, -300 + math.sin(t * 4 + k) * 8); c.stroke()
        for k in range(5):
            ph = (t * .7 + k / 5) % 1
            if lab == "smoke": _puff(c, 95 + ph * 130 + k * 4, -205 - ph * 120, 16 + ph * 36, .9 * (1 - ph))
            _puff(c, -235 - ph * 45, -150 - ph * 60, 9 + ph * 20, .9 * (1 - ph))
    if lab == "smoke":
        c.save(); c.translate(330, -20); c.scale(-.6, .6); c.restore()


def _rescue_kit(c, t, lab):        # open wooden kit: bellows, tubes, nozzles, tobacco; lid painted with the Society's purpose
    poly(c, [(-170, -150), (170, -150), (150, -290), (-150, -290)], _WOOD, 7); poly(c, [(-145, -163), (145, -163), (130, -277), (-130, -277)], (0.95, 0.9, 0.76), 5)
    _txt(c, "FOR THE", 0, -240, 34); _txt(c, "DROWNED", 0, -185, 60, _RED, maxw=240)
    poly(c, [(-185, -150), (185, -150), (185, 0), (-185, 0)], _WOOD, 8); poly(c, [(-165, -132), (165, -132), (165, -18), (-165, -18)], (0.45, 0.14, 0.16), 5)
    c.save(); c.translate(-48, -22); c.scale(.46, .46); thing(c, "smoke_bellows", 0, 0, 1, 0); c.restore()
    for k in range(3): y = -110 + k * 30; _line(c, [(60, y), (140, y)], 16); _line(c, [(60, y), (140, y)], 9, (0.95, 0.92, 0.82)); ellipse(c, 146, y, 8, 11, (0.95, 0.92, 0.82), 4)
    poly(c, [(-185, -18), (185, -18), (185, 4), (-185, 4)], shade(_WOOD, .8), 6); ellipse(c, 0, -8, 12, 12, GOLD, 4)


def _kiss_sign(c, t, lab):         # two heads, mouth to mouth, crossed out
    ellipse(c, 0, -170, 165, 165, (0.97, 0.95, 0.9), 8)
    for s in (-1, 1):
        ellipse(c, s * 68, -165, 60, 66, (0.96, 0.8, 0.68), 6); blob(c, [(s * 30, -215), (s * 70, -245), (s * 125, -215), (s * 132, -160), (s * 108, -190)], (0.35, 0.22, 0.12) if s < 0 else (0.62, 0.4, 0.18), 5, .5)
        ellipse(c, s * 9, -148, 11, 13, (0.85, 0.4, 0.4), 4); _line(c, [(s * 45, -178), (s * 62, -178)], 6)
    c.set_source_rgb(0.85, 0.12, 0.12); c.set_line_width(22); c.new_path(); c.arc(0, -170, 160, 0, 7); c.stroke(); c.new_path(); c.move_to(-112, -282); c.line_to(112, -58); c.stroke()


def _nicotine(c, t, lab):          # tobacco leaves behind a green poison bottle with a skull label
    for a in (-.75, -.35, .35, .75):
        c.save(); c.translate(0, -30); c.rotate(a); blob(c, [(0, 0), (-55, -120), (-35, -240), (0, -300), (35, -240), (55, -120)], (0.52, 0.5, 0.2) if abs(a) > .5 else (0.45, 0.55, 0.22), 6, .5); _line(c, [(0, -10), (0, -275)], 5, (0.3, 0.33, 0.12)); c.restore()
    poly(c, [(-28, -275), (28, -275), (28, -215), (-28, -215)], (0.5, 0.8, 0.45), 6); poly(c, [(-34, -300), (34, -300), (30, -268), (-30, -268)], (0.6, 0.42, 0.25), 6)
    blob(c, [(-30, -220), (-95, -170), (-98, -10), (0, 0), (98, -10), (95, -170), (30, -220)], (0.45, 0.78, 0.4), 8, .35); poly(c, [(-74, -158), (74, -158), (74, -24), (-74, -24)], (0.97, 0.94, 0.84), 5)
    ellipse(c, 0, -112, 36, 33, (1, 1, 1), 5); poly(c, [(-18, -88), (18, -88), (15, -66), (-15, -66)], (1, 1, 1), 5)
    for s in (-1, 1): ellipse(c, s * 14, -112, 9, 10, INK, 0, stroke=False)
    _txt(c, "POISON", 0, -32, 34, _RED)
    for k in range(3): ph = (t * .6 + k / 3) % 1; _puff(c, math.sin(k * 2 + ph * 5) * 16, -310 - ph * 80, 8 + 16 * ph, .7 * (1 - ph), (0.7, 0.9, 0.5))


def _life_ring(c, t, lab):
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    for w, cc in ((66, INK), (54, (0.97, 0.97, 0.95))): c.set_source_rgb(*cc); c.set_line_width(w); c.new_path(); c.arc(0, -110, 88, 0, 7); c.stroke()
    for k in range(4): a = k * math.pi / 2 + .5; c.set_source_rgb(0.88, 0.2, 0.15); c.set_line_width(54); c.new_path(); c.arc(0, -110, 88, a, a + .6); c.stroke()


def _bg_thames_1700s(c, W, H, rnd, t):     # Georgian Thames: St Paul's dome, brick houses, sailing boats, wooden jetty in front
    u = H / 1920 if H > W else H / 1080; _vgrad(c, W, 0, H * .46, (0.5, 0.7, 0.86), (0.95, 0.9, 0.78))
    for k in range(4):
        x, y = rnd.uniform(0, W), rnd.uniform(H * .05, H * .2)
        for j in range(3): ellipse(c, x + j * 45 * u, y - (j % 2) * 18 * u, 55 * u, 30 * u, (1, 0.99, 0.96), 0, stroke=False)
    S = (0.82, 0.79, 0.74); x = W * .5; b = H * .42
    poly(c, [(x - 170 * u, b), (x - 170 * u, b - 130 * u), (x + 170 * u, b - 130 * u), (x + 170 * u, b)], S, 5); poly(c, [(x - 95 * u, b - 130 * u), (x - 95 * u, b - 215 * u), (x + 95 * u, b - 215 * u), (x + 95 * u, b - 130 * u)], S, 5)
    for k in range(6): _line(c, [(x + (k - 2.5) * 32 * u, b - 138 * u), (x + (k - 2.5) * 32 * u, b - 208 * u)], 5 * u, (0.6, 0.57, 0.53))
    blob(c, [(x - 108 * u, b - 212 * u), (x - 88 * u, b - 300 * u), (x, b - 345 * u), (x + 88 * u, b - 300 * u), (x + 108 * u, b - 212 * u)], (0.55, 0.62, 0.66), 5, .5); poly(c, [(x - 18 * u, b - 340 * u), (x + 18 * u, b - 340 * u), (x + 12 * u, b - 400 * u), (x - 12 * u, b - 400 * u)], S, 4); _line(c, [(x, b - 400 * u), (x, b - 445 * u)], 6 * u, GOLD); _line(c, [(x - 12 * u, b - 428 * u), (x + 12 * u, b - 428 * u)], 6 * u, GOLD)
    x = -30 * u
    while x < W:
        bw = rnd.uniform(90, 140) * u; bh = rnd.uniform(110, 200) * u
        if not (W * .34 < x + bw / 2 < W * .66): pass
        else: bh = rnd.uniform(55, 80) * u
        poly(c, [(x, H * .455), (x, H * .455 - bh), (x + bw / 2, H * .455 - bh - 45 * u), (x + bw, H * .455 - bh), (x + bw, H * .455)], rnd.choice([(0.68, 0.4, 0.31), (0.76, 0.55, 0.42), (0.6, 0.36, 0.3)]), 4)
        for wy in range(int(bh // (60 * u))):
            for wx in (.25, .62): poly(c, [(x + bw * wx, H * .455 - bh + (14 + wy * 58) * u), (x + bw * (wx + .18), H * .455 - bh + (14 + wy * 58) * u), (x + bw * (wx + .18), H * .455 - bh + (48 + wy * 58) * u), (x + bw * wx, H * .455 - bh + (48 + wy * 58) * u)], (0.88, 0.92, 0.9), 3)
        x += bw
    _vgrad(c, W, H * .455, H, (0.36, 0.56, 0.62), (0.2, 0.38, 0.46))
    for k in range(34): x = rnd.uniform(0, W); y = rnd.uniform(H * .47, H * .74); c.set_source_rgba(1, 1, 1, .4); c.set_line_width(5 * u); c.new_path(); c.move_to(x, y); c.curve_to(x + 25 * u, y - 12 * u, x + 50 * u, y - 12 * u, x + 75 * u, y); c.stroke()
    for x, y, s in ((.14, .53, .8), (.86, .55, .95)):
        x *= W; y *= H; s *= u; _line(c, [(x, y), (x, y - 220 * s)], 9 * s); poly(c, [(x + 8 * s, y - 210 * s), (x + 110 * s, y - 50 * s), (x + 8 * s, y - 40 * s)], (0.95, 0.9, 0.78), 5); poly(c, [(x - 8 * s, y - 180 * s), (x - 70 * s, y - 45 * s), (x - 8 * s, y - 40 * s)], (0.85, 0.5, 0.35), 5); poly(c, [(x - 100 * s, y - 32 * s), (x + 115 * s, y - 32 * s), (x + 85 * s, y + 18 * s), (x - 75 * s, y + 18 * s)], _DWOOD, 5)
    _floor(c, W, H, H * .74, (0.58, 0.42, 0.27), "planks")
    for x in (.04, .96): poly(c, [(W * x - 28 * u, H * .8), (W * x + 28 * u, H * .8), (W * x + 28 * u, H * .67), (W * x - 28 * u, H * .67)], _DWOOD, 6)


EXTRA_THINGS.update({"clay_pipe": _clay_pipe, "broken_pipe": _broken_pipe, "smoke_bellows": _smoke_bellows, "patient": _patient, "rescue_kit": _rescue_kit, "kiss_sign": _kiss_sign, "nicotine": _nicotine, "life_ring": _life_ring})
EXTRA_BGS.update({"thames_1700s": _bg_thames_1700s})
LOOKS.update({
    "georgian_doctor": dict(outfit="victorian", cloth="black", cloth2="white", skin="light", hair="short", haircol="white", head="wig_white", female=False),
    "hawes": dict(outfit="victorian", cloth=(0.5, 0.33, 0.22), cloth2="cream", skin="light", hair="short", haircol="white", head="wig_white", female=False, body="round"),
    "cogan": dict(outfit="victorian", cloth=(0.22, 0.4, 0.36), cloth2="white", skin="fair", hair="short", haircol="white", head="wig_white", female=False),
    "hunter": dict(outfit="victorian", cloth="maroon", cloth2="white", skin="light", hair="short", haircol="white", head="wig_white", female=False),
    "husband_1746": dict(outfit="peasant", cloth=(0.45, 0.5, 0.35), cloth2="brown", skin="fair", hair="short", haircol="brown", female=False),
    "sailor_1746": dict(outfit="tunic", cloth="navy", cloth2="cream", skin="tan", hair="long", haircol="black", head="bandana", beard="black", female=False),
    "lifeguard": dict(outfit="tunic", cloth=(0.9, 0.2, 0.16), cloth2=(0.95, 0.8, 0.2), skin="tan", hair="short", haircol="blonde", female=False),
})


# ---- Yongle's giraffe (Ming China)
_GIR, _GSP = (0.95, 0.78, 0.45), (0.62, 0.36, 0.17)
def _giraffe(c, t, lab):           # smiling giraffe, about 520 tall; label "scales" = spots drawn as fish scales
    sw = math.sin(t * 1.6) * 6
    c.save(); c.translate(-30, 0)
    for x in (60, 120): poly(c, [(x - 13, -190), (x + 13, -190), (x + 10, -8), (x - 10, -8)], shade(_GIR, .85), 6); poly(c, [(x - 13, -18), (x + 13, -18), (x + 15, 0), (x - 15, 0)], _DWOOD, 5)
    _line(c, [(140, -235), (168, -190 + sw), (162, -140 + sw)], 9, INK); blob(c, [(150, -145 + sw), (172, -145 + sw), (176, -105 + sw), (160, -92 + sw), (148, -108 + sw)], _DWOOD, 4)
    blob(c, [(-85, -185), (-75, -290), (40, -275), (135, -240), (145, -180), (60, -160), (-40, -158)], _GIR, 7, .5)
    blob(c, [(-88, -205), (-118, -340), (-128, -452), (-72, -462), (-52, -350), (-10, -262)], _GIR, 7, .4)
    for k in range(8): x, y = -70 + k * 5.5, -452 + k * 25; poly(c, [(x - 4, y), (x + 17, y + 6), (x + 3, y + 24)], (0.5, 0.27, 0.13), 4)
    for x in (-60, 10): poly(c, [(x - 14, -190), (x + 14, -190), (x + 11, -8), (x - 11, -8)], _GIR, 6); poly(c, [(x - 14, -18), (x + 14, -18), (x + 16, 0), (x - 16, 0)], _DWOOD, 5)
    if lab == "scales":
        for r, (y, x0, x1) in enumerate(((-262, -60, 40), (-236, -70, 110), (-210, -62, 118), (-184, -56, 112), (-300, -88, -52), (-330, -98, -62), (-360, -105, -70), (-390, -110, -76), (-420, -112, -80))):
            x = x0 + (r % 2) * 10
            while x < x1: c.set_source_rgb(0.2, 0.5, 0.42); c.set_line_width(6); c.new_path(); c.arc(x, y, 13, 0, math.pi); c.stroke(); x += 25
    else:
        for x, y, r in ((-45, -245, 20), (5, -235, 22), (55, -235, 20), (100, -215, 17), (-25, -195, 17), (30, -190, 19), (82, -182, 15), (-70, -290, 14), (-84, -325, 14), (-92, -360, 13), (-98, -395, 12), (-70, -345, 10), (-60, -265, 12)): blob(c, [(x - r, y - r * .4), (x - r * .2, y - r * .8), (x + r, y - r * .5), (x + r * .8, y + r * .6), (x - r * .3, y + r * .8)], _GSP, 0.1, .3)
    for x, y in ((-118, -500), (-84, -504)): _line(c, [(x, y + 25), (x - 3, y - 14)], 14); _line(c, [(x, y + 25), (x - 3, y - 14)], 7, _GIR); ellipse(c, x - 3, y - 18, 10, 9, _DWOOD, 4)
    blob(c, [(-62, -478), (-28, -498), (-20, -482), (-50, -460)], _GIR, 5, .5)
    blob(c, [(-58, -455), (-70, -495), (-125, -498), (-160, -465), (-200, -440), (-204, -412), (-165, -402), (-100, -420)], _GIR, 7, .5); blob(c, [(-170, -455), (-203, -438), (-206, -412), (-168, -403), (-152, -425)], (0.98, 0.88, 0.68), 4, .5)
    ellipse(c, -118, -468, 15, 17, (1, 1, 1), 4); ellipse(c, -122, -466, 7, 9, INK, 0, stroke=False); ellipse(c, -192, -432, 4, 5, INK, 0, stroke=False)
    c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.move_to(-195, -418); c.curve_to(-180, -408, -165, -412, -155, -424); c.stroke(); c.restore()


def _qilin(c, t, lab):             # green-scaled Chinese unicorn with a golden mane and one horn; label "dream" = thought cloud, "labels" = name tags
    if lab == "dream":
        for x, y, r in ((-130, -120, 80), (-60, -210, 95), (60, -215, 95), (135, -130, 82), (50, -60, 85), (-60, -55, 80)): ellipse(c, x, y, r, r * .85, (1, 1, 1), 7)
        ellipse(c, 0, -130, 160, 110, (1, 1, 1), 0, stroke=False); ellipse(c, 170, -15, 24, 20, (1, 1, 1), 5); ellipse(c, 205, 25, 14, 12, (1, 1, 1), 5); c.save(); c.translate(5, -45); c.scale(.72, .72)
    G = (0.3, 0.62, 0.5); Y = (0.96, 0.7, 0.2)
    for x in (50, 95): poly(c, [(x - 12, -100), (x + 12, -100), (x + 10, 0), (x - 10, 0)], shade(G, .8), 5); poly(c, [(x - 13, -16), (x + 13, -16), (x + 15, 0), (x - 15, 0)], _DWOOD, 4)
    blob(c, [(100, -165), (150, -215), (190, -195), (175, -150), (205, -120), (160, -95), (135, -125), (105, -130)], Y, 6, .6)
    blob(c, [(-75, -110), (-70, -175), (20, -180), (105, -170), (115, -110), (40, -82), (-40, -82)], G, 7, .5)
    for r in range(3):
        for k in range(7): c.set_source_rgb(0.16, 0.42, 0.34); c.set_line_width(4); c.new_path(); c.arc(-55 + k * 25 + (r % 2) * 12, -160 + r * 24, 11, 0, math.pi); c.stroke()
    blob(c, [(-30, -175), (-35, -250), (-75, -280), (-115, -190), (-70, -135)], Y, 6, .6)
    for x in (-55, -8): poly(c, [(x - 12, -100), (x + 12, -100), (x + 10, 0), (x - 10, 0)], G, 5); poly(c, [(x - 13, -16), (x + 13, -16), (x + 15, 0), (x - 15, 0)], _DWOOD, 4)
    blob(c, [(-65, -195), (-65, -255), (-110, -268), (-150, -235), (-180, -205), (-160, -178), (-100, -180)], G, 7, .5); poly(c, [(-124, -258), (-88, -262), (-128, -355)], (0.98, 0.93, 0.76), 5)
    for k in range(3): _line(c, [(-119 - k * 2, -276 - k * 17), (-101 - k * 6, -282 - k * 17)], 4, (0.8, 0.6, 0.25))
    ellipse(c, -118, -226, 12, 14, (1, 1, 1), 4); ellipse(c, -121, -225, 5, 7, INK, 0, stroke=False); ellipse(c, -168, -203, 4, 4, INK, 0, stroke=False); c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.arc(-145, -200, 18, .4, 1.9); c.stroke()
    _line(c, [(-160, -180), (-172, -150 + math.sin(t * 3) * 6), (-160, -130)], 6, Y)
    if lab == "dream": c.restore()
    if lab == "labels":
        for s, x, y, a, b in (("HORN", -30, -335, -97, -335), ("DEER BODY", 30, -225, 30, -180), ("OX TAIL", 140, -268, 160, -205), ("HORSE HOOVES", -128, -78, -72, -14)):
            _line(c, [(a if s == "HORN" else x, b if s == "HORN" else y), (a - 20 if s == "HORN" else a, b)], 5); c.select_font_face("Bebas Neue"); c.set_font_size(34); w = c.text_extents(s).x_advance / 2 + 9
            poly(c, [(x - w, y - 20), (x + w, y - 20), (x + w, y + 19), (x - w, y + 19)], (0.98, 0.93, 0.78), 4); _txt(c, s, x, y + 12, 34, _RED)


def _giraffe_ship(c, t, lab):      # treasure junk with a giraffe's neck sticking out above the rail
    c.save(); c.translate(20, -60); c.scale(.62, .62); _giraffe(c, t, None); c.restore()
    for x, h, w in ((-150, 270, 80), (130, 320, 95)):
        poly(c, [(x - 7, -60), (x + 7, -60), (x + 7, -h - 20), (x - 7, -h - 20)], _DWOOD, 5); poly(c, [(x - w * .55, -h), (x + w * .5, -h + 12), (x + w * .75, -125), (x - w * .75, -125)], (0.8, 0.25, 0.18), 6)
        for k in range(1, 4): y = -h + k * (h - 125) / 4; _line(c, [(x - w * .6, y), (x + w * .62, y + 6)], 5, (0.45, 0.1, 0.1))
    blob(c, [(-250, -150), (-190, -100), (150, -100), (225, -165), (250, -160), (200, 0), (-190, 0)], _WOOD, 8, .25); poly(c, [(-205, -78), (205, -78), (200, -58), (-203, -58)], (0.78, 0.2, 0.16), 5)
    for k in range(5): ellipse(c, -130 + k * 65, -32, 11, 11, GOLD, 4)
    for k in range(5): x = -260 + k * 120; c.set_source_rgba(1, 1, 1, .85); c.set_line_width(10); c.new_path(); c.arc(x + math.sin(t * 2) * 10, 22, 42, 3.5, 5.9); c.stroke()


def _giraffe_scroll(c, t, lab):    # hanging silk painting of the giraffe with scale-like spots
    poly(c, [(-130, -440), (130, -440), (130, 0), (-130, 0)], (0.72, 0.58, 0.36), 7); poly(c, [(-108, -400), (108, -400), (108, -40), (-108, -40)], (0.97, 0.92, 0.78), 5)
    for y in (-445, 0): poly(c, [(-155, y - 12), (155, y - 12), (155, y + 12), (-155, y + 12)], _DWOOD, 6)
    c.save(); c.translate(22, -55); c.scale(.62, .62); _giraffe(c, 0, "scales"); c.restore()
    for k in range(5): _line(c, [(78, -382 + k * 17), (92, -384 + k * 17)], 5)
    _line(c, [(85, -386), (85, -312)], 4)
    poly(c, [(72, -295), (98, -295), (98, -270), (72, -270)], _RED, 3)


def _zebra(c, t, lab):
    W_ = (0.97, 0.96, 0.93)
    for x in (45, 90): poly(c, [(x - 13, -110), (x + 13, -110), (x + 10, 0), (x - 10, 0)], shade(W_, .85), 5)
    _line(c, [(115, -165), (140, -120)], 10); ellipse(c, 142, -108, 9, 16, INK, 3)
    blob(c, [(-80, -120), (-75, -185), (20, -185), (110, -180), (120, -115), (40, -88), (-40, -88)], W_, 7, .5); blob(c, [(-85, -140), (-125, -240), (-80, -275), (-25, -180)], W_, 7, .4)
    for x in (-55, -12): poly(c, [(x - 13, -110), (x + 13, -110), (x + 10, 0), (x - 10, 0)], W_, 5)
    for k in range(6): x = -45 + k * 28; _line(c, [(x, -180), (x + 9, -145), (x + 2, -108)], 9)
    for k in range(3): _line(c, [(-100 + k * 12, -225 + k * 24), (-62 + k * 12, -232 + k * 24)], 8)
    for x in (-55, -12, 45, 90):
        for y in (-78, -55, -32): _line(c, [(x - 8, y), (x + 8, y)], 6)
        poly(c, [(x - 12, -14), (x + 12, -14), (x + 14, 0), (x - 14, 0)], INK, 4)
    blob(c, [(-70, -285), (-95, -310), (-105, -280), (-35, -195), (-25, -215)], INK, 4, .3); blob(c, [(-75, -262), (-90, -290), (-130, -290), (-175, -245), (-182, -215), (-150, -205), (-105, -222)], W_, 7, .5); blob(c, [(-158, -252), (-180, -232), (-182, -212), (-152, -206), (-140, -228)], (0.3, 0.28, 0.3), 4, .5)
    ellipse(c, -118, -258, 10, 12, (1, 1, 1), 4); ellipse(c, -120, -257, 5, 6, INK, 0, stroke=False); poly(c, [(-98, -285), (-85, -320), (-72, -280)], W_, 5)


def _ink_brush(c, t, lab): _line(c, [(-10, 60), (25, -110)], 18); _line(c, [(-10, 60), (25, -110)], 10, (0.75, 0.55, 0.3)); blob(c, [(14, -105), (38, -100), (46, -145), (40, -175), (20, -140)], INK, 4, .5)


def _bg_zoo(c, W, H, rnd, t):      # sunny modern zoo: fence, trees, city far away
    background(c, W, H, "field", 4); _vgrad(c, W, 0, H * .4, (0.45, 0.75, 0.95), (0.9, 0.95, 0.95))
    for k in range(7): x = W * k / 6; h = rnd.uniform(.06, .15) * H; poly(c, [(x - W * .06, H * .42), (x - W * .06, H * .42 - h), (x + W * .06, H * .42 - h), (x + W * .06, H * .42)], (0.75, 0.82, 0.88), 3)
    for x in (.02, .35, .7, .98): ellipse(c, W * x, H * .4, W * .15, H * .07, (0.36, 0.6, 0.32), 5)
    _floor(c, W, H, H * .47, (0.6, 0.76, 0.42), "sand")
    for y in (.6, .65): poly(c, [(0, H * y), (W, H * y), (W, H * y + H * .012), (0, H * y + H * .012)], (0.8, 0.62, 0.4), 5)
    for k in range(6): x = W * (k + .5) / 6; poly(c, [(x - 16, H * .7), (x + 16, H * .7), (x + 16, H * .57), (x - 16, H * .57)], (0.72, 0.54, 0.34), 5)


# ---- Sweden's bun king 1771
_BUN = (0.86, 0.58, 0.28)
def _semla(c, t, lab):             # cream bun with a sugared lid. label: suspect (mugshot board) | milk (in a bowl) | scared | happy
    if lab == "suspect":
        poly(c, [(-185, -330), (185, -330), (185, 10), (-185, 10)], (0.82, 0.82, 0.8), 6)
        for k in range(6): _line(c, [(-182, -285 + k * 52), (182, -285 + k * 52)], 3, (0.55, 0.55, 0.55))
        poly(c, [(-105, -62), (105, -62), (105, 0), (-105, 0)], INK, 5); _txt(c, "SUSPECT NO. 1", 0, -18, 42, (1, 1, 1), maxw=190); c.save(); c.translate(0, -58)
    if lab == "milk":
        c.save(); c.translate(0, -70)
    blob(c, [(-112, -70), (-100, -18), (0, -4), (100, -18), (112, -70), (0, -92)], _BUN, 7, .5)
    for k in range(6): ellipse(c, -92 + k * 37, -92 - (k % 2) * 8, 27, 24, (1, 0.98, 0.93), 5)
    poly(c, [(-95, -100), (95, -100), (90, -82), (-90, -82)], (1, 0.98, 0.93), 0.1)
    blob(c, [(-88, -108), (-62, -168), (0, -192), (62, -168), (88, -108), (0, -98)], shade(_BUN, .93), 7, .5); c.set_source_rgba(1, 1, 1, .9)
    for k in range(16): c.new_path(); c.arc(-60 + (k * 37) % 122, -160 + abs(-60 + (k * 37) % 122) * .35 + (k * 13) % 34, 4.5, 0, 7); c.fill()
    if lab in ("suspect", "scared", "happy"):
        for x in (-30, 30): ellipse(c, x, -52, 13, 15, (1, 1, 1), 4); ellipse(c, x + 2, -50, 6, 7, INK, 0, stroke=False)
        c.set_source_rgb(*INK); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.new_path()
        if lab == "happy": c.arc(0, -42, 17, .3, 2.84)
        else: c.arc(0, -14, 13, 3.5, 5.9)
        c.stroke()
        if lab == "scared": ellipse(c, 78, -58, 7, 11, (0.55, 0.8, 0.95), 3)
    if lab == "suspect": c.restore()
    if lab == "milk":
        c.restore(); ellipse(c, 0, -88, 178, 24, (0.99, 0.98, 0.95), 6); c.save(); c.rectangle(-112, -200, 224, 108); c.clip(); c.translate(0, -70); blob(c, [(-112, -70), (-100, -18), (0, -4), (100, -18), (112, -70), (0, -92)], _BUN, 7, .5); c.restore()
        c.new_path(); c.move_to(-180, -88); c.curve_to(-165, 25, 165, 25, 180, -88); c.curve_to(120, -58, -120, -58, -180, -88); c.close_path(); fill_stroke(c, (0.93, 0.95, 0.98), 7)
        for k in range(5): ellipse(c, -100 + k * 50, -36 + abs(k - 2) * -5, 9, 9, (0.25, 0.4, 0.7), 0, stroke=False)
        for k in range(3):
            x = -130 + k * 130; c.set_source_rgba(1, 1, 1, .75); c.set_line_width(8); c.new_path(); c.move_to(x, -270); c.curve_to(x - 22, -300, x + 22, -320 + math.sin(t * 3 + k) * 8, x, -355); c.stroke()


def _semla_held(c, t, lab): c.save(); c.translate(0, 45); c.scale(.75, .75); _semla(c, t, None); c.restore()


def _semla_many(c, rows):
    for x, y in rows: c.save(); c.translate(x, y); c.scale(.42, .42); _semla(c, 0, None); c.restore()


def _semla_pile(c, t, lab): _semla_many(c, [(-150 + k * 100, -2) for k in range(4)] + [(-100 + k * 100, -68) for k in range(3)] + [(-50 + k * 100, -134) for k in range(2)] + [(0, -200)])


def _semla_tower(c, t, lab):       # exactly fourteen buns
    poly(c, [(-150, -14), (150, -14), (110, 6), (-110, 6)], (0.93, 0.95, 0.98), 6); _semla_many(c, [(-100 + k * 66, -14) for k in range(4)] + [(-100 + k * 66, -80) for k in range(4)] + [(-67 + k * 66, -146) for k in range(3)] + [(-34 + k * 66, -212) for k in range(2)] + [(0, -278)])


def _semla_exile(c, t, lab):       # weeping bun in a little rowing boat with a bundle on a stick
    c.save(); c.translate(-10, -48); c.scale(.9, .9); _semla(c, t, "scared"); c.restore()
    _line(c, [(95, -60), (150, -215)], 11, _DWOOD); blob(c, [(125, -215), (118, -265), (155, -290), (190, -262), (180, -215)], (0.8, 0.2, 0.2), 6, .5)
    for x, y in ((140, -245), (165, -262), (160, -232)): ellipse(c, x, y, 6, 6, (1, 1, 1), 0, stroke=False)
    blob(c, [(-210, -85), (0, -62), (215, -85), (165, 0), (-165, 0)], _WOOD, 8, .25); _line(c, [(-175, -40), (178, -40)], 5, _DWOOD)
    for k in range(4): x = -210 + k * 135; c.set_source_rgba(1, 1, 1, .85); c.set_line_width(9); c.new_path(); c.arc(x + math.sin(t * 2) * 8, 24, 40, 3.5, 5.9); c.stroke()


def _lobster_plate(c, t, lab):     # silver platter with a red lobster and a bowl of caviar
    ellipse(c, 0, -40, 190, 46, (0.84, 0.86, 0.9), 7); ellipse(c, 0, -46, 160, 34, (0.93, 0.94, 0.97), 4); R = (0.88, 0.24, 0.16)
    c.save(); c.translate(-45, -55)
    for k in range(4): _line(c, [(-5 + k * 22, -30), (-18 + k * 24, 18)], 7, R)
    for s, yy in ((1, 0), (-1, -14)):
        _line(c, [(-35, -55 + yy), (-85, -115 + yy), (-70, -160 + yy)], 18); _line(c, [(-35, -55 + yy), (-85, -115 + yy), (-70, -160 + yy)], 10, R)
    for x, y in ((-82, -170), (-40, -160)): blob(c, [(x - 8, y + 10), (x - 38, y - 35), (x - 12, y - 78), (x - 6, y - 42), (x + 12, y - 72), (x + 24, y - 30)], R, 6, .5)
    blob(c, [(-60, -30), (-40, -75), (30, -72), (45, -35), (20, -5), (-40, -5)], R, 7, .5)
    for k in range(4): ellipse(c, 60 + k * 22, -38 + k * 5, 22 - k * 2, 30 - k * 4, shade(R, .95 + .05 * (k % 2)), 5)
    for a in (-1, 0, 1): blob(c, [(132, -20), (160, -35 + a * 22), (172, -18 + a * 24), (145, -8)], R, 5, .5)
    for x in (-46, -24): ellipse(c, x, -82, 8, 10, (1, 1, 1), 4); ellipse(c, x, -83, 4, 5, INK, 0, stroke=False)
    for s in (0, 1): c.set_source_rgb(0.6, 0.12, 0.08); c.set_line_width(5); c.new_path(); c.move_to(-30 + s * 14, -80); c.curve_to(-10 + s * 30, -170, 60 + s * 30, -190, 80 + s * 35, -150); c.stroke()
    c.restore(); c.new_path(); c.move_to(80, -70); c.curve_to(85, 5, 185, 5, 190, -70); c.close_path(); fill_stroke(c, (0.8, 0.9, 0.96), 6); ellipse(c, 135, -72, 55, 16, (0.12, 0.12, 0.16), 5)
    for k in range(22): ellipse(c, 92 + (k * 17) % 88, -80 + (k * 7) % 16 - (k % 3) * 4, 7, 7, (0.16, 0.16, 0.22), 2); c.set_source_rgba(1, 1, 1, .6); c.new_path(); c.arc(90 + (k * 17) % 88, -83 + (k * 7) % 16 - (k % 3) * 4, 2, 0, 7); c.fill()


def _kraut_bowl(c, t, lab):        # sauerkraut heaped in a blue and white bowl
    rr = random.Random(3); blob(c, [(-100, -85), (-70, -140), (0, -165), (70, -140), (100, -85), (0, -75)], (0.9, 0.88, 0.6), 6, .5)
    for k in range(26): x, y = rr.uniform(-75, 75), rr.uniform(-140, -95); c.set_source_rgb(*rr.choice([(0.78, 0.76, 0.42), (0.98, 0.96, 0.76), (0.68, 0.7, 0.4)])); c.set_line_width(5); c.new_path(); c.move_to(x - 16, y); c.curve_to(x - 5, y - 14, x + 8, y + 12, x + 18, y - 2); c.stroke()
    c.new_path(); c.move_to(-120, -92); c.curve_to(-105, 18, 105, 18, 120, -92); c.close_path(); fill_stroke(c, (0.93, 0.95, 0.98), 7); _line(c, [(-100, -58), (100, -58)], 7, (0.25, 0.4, 0.7))


def _kippers(c, t, lab):           # two smoked herrings on a plate
    ellipse(c, 0, -22, 140, 28, (0.93, 0.95, 0.98), 6)
    for y, s in ((-38, 1), (-66, .9)):
        c.save(); c.translate(0, y); c.scale(s, s); poly(c, [(75, 0), (122, -26), (112, 0), (122, 26)], (0.66, 0.4, 0.16), 5); blob(c, [(-110, 0), (-60, -26), (30, -24), (85, 0), (30, 22), (-60, 22)], (0.8, 0.52, 0.2), 6, .5); ellipse(c, -82, -5, 6, 6, (1, 1, 1), 3)
        for k in range(4): _line(c, [(-45 + k * 28, -14), (-37 + k * 28, 12)], 4, (0.55, 0.32, 0.12))
        c.restore()


def _champagne(c, t, lab):         # tall glass of champagne with bubbles
    poly(c, [(-26, -175), (26, -175), (14, -50), (-14, -50)], (0.97, 0.85, 0.45), 6); poly(c, [(-28, -195), (28, -195), (26, -172), (-26, -172)], (1, 0.99, 0.93), 5); _line(c, [(0, -48), (0, 0)], 8); ellipse(c, 0, 2, 34, 8, (0.9, 0.95, 0.98), 5)
    for k in range(6): ph = (t * .6 + k / 6) % 1; c.set_source_rgba(1, 1, 1, .9); c.new_path(); c.arc(math.sin(k * 2.3) * 10, -60 - ph * 100, 4, 0, 7); c.fill()


def _king_bed(c, t, lab):          # grand bed: the king under a blue and gold blanket, eyes closed, bun crumbs on the cover
    poly(c, [(-250, 0), (-250, -290), (-222, -290), (-222, 0)], GOLD, 6); blob(c, [(-236, -285), (-262, -315), (-236, -345), (-210, -315)], GOLD, 5, .5); poly(c, [(230, 0), (230, -150), (256, -150), (256, 0)], GOLD, 6)
    poly(c, [(-225, -20), (-225, -90), (235, -90), (235, -20)], (0.97, 0.95, 0.9), 6); blob(c, [(-215, -90), (-222, -150), (-110, -155), (-100, -90)], (1, 1, 1), 6, .4)
    ellipse(c, -150, -145, 50, 52, (0.86, 0.84, 0.82), 6)
    for s in (-1, 1):
        for k in range(2): ellipse(c, -150 + s * 55, -150 + k * 32, 18, 15, (0.95, 0.94, 0.92), 4)
    blob(c, [(-202, -155), (-195, -200), (-150, -215), (-105, -200), (-98, -155), (-150, -178)], (0.95, 0.94, 0.92), 5, .5)
    c.set_source_rgb(*INK); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for x in (-170, -130): c.new_path(); c.arc(x, -148, 10, .2, 2.94); c.stroke()
    c.new_path(); c.arc(-150, -122, 12, .4, 2.7); c.stroke()
    blob(c, [(-110, -15), (-118, -100), (-60, -165), (30, -215), (115, -165), (200, -110), (238, -95), (238, -15)], (0.2, 0.32, 0.6), 7, .45)
    for x, y in ((-60, -110), (0, -150), (60, -110), (120, -130), (170, -70), (-20, -60), (90, -55)): star(c, x, y, 12, (0.96, 0.78, 0.25), 1)


def _tally14(c, t, lab):           # parchment with 14 bun doodles and a big question mark
    poly(c, [(-150, -330), (150, -330), (150, 0), (-150, 0)], (0.97, 0.91, 0.74), 7); _txt(c, "14 BUNS?", 0, -268, 62, _RED)
    for k in range(14): c.save(); c.translate(-110 + (k % 5) * 55, -190 + (k // 5) * 66); c.scale(.22, .22); _semla(c, 0, None); c.restore()
    _txt(c, "?", 92, -20, 110, _RED)


def _bg_bakery(c, W, H, rnd, t):   # cosy Swedish bakery: shelves of buns, blue and yellow bunting
    _vgrad(c, W, 0, H * .68, (0.98, 0.93, 0.82), (0.93, 0.83, 0.68))
    for y in (.22, .34, .46):
        for k in range(7): c.save(); c.translate(W * (k + .5) / 7, H * y); s = W / 7 / 260; c.scale(s, s); _semla(c, 0, None); c.restore()
        poly(c, [(0, H * y), (W, H * y), (W, H * y + H * .014), (0, H * y + H * .014)], _WOOD, 5)
    for k in range(9): x = W * k / 8; poly(c, [(x - W * .055, H * .015), (x + W * .055, H * .015), (x, H * .07)], (0.1, 0.4, 0.7) if k % 2 else (0.98, 0.8, 0.15), 4)
    _floor(c, W, H, H * .68, (0.8, 0.62, 0.42), "planks")


EXTRA_THINGS.update({"giraffe": _giraffe, "qilin": _qilin, "giraffe_ship": _giraffe_ship, "giraffe_scroll": _giraffe_scroll, "zebra": _zebra, "ink_brush": _ink_brush, "semla": _semla, "semla_held": _semla_held, "semla_pile": _semla_pile,
    "semla_tower": _semla_tower, "semla_exile": _semla_exile, "lobster_plate": _lobster_plate, "kraut_bowl": _kraut_bowl, "kippers": _kippers, "champagne": _champagne, "king_bed": _king_bed, "tally14": _tally14})
EXTRA_BGS.update({"zoo": _bg_zoo, "stockholm_bakery": _bg_bakery})
LOOKS.update({
    "yongle": dict(outfit="robe", cloth=(0.95, 0.76, 0.2), skin="light", hair="short", haircol="black", head="ming_crown", beard="black", jewel="collar", female=False),
    "jianwen": dict(outfit="robe", cloth=(0.85, 0.7, 0.4), skin="light", hair="short", haircol="black", head="ming_crown", female=False),
    "zheng_he": dict(outfit="robe", cloth=(0.72, 0.16, 0.16), skin="light", hair="short", haircol="black", head="ming_hat", female=False, body="broad"),
    "ming_scholar": dict(outfit="robe", cloth=(0.2, 0.35, 0.55), skin="light", hair="short", haircol="grey", head="ming_hat", beard="grey", female=False),
    "ming_painter": dict(outfit="robe", cloth=(0.35, 0.5, 0.38), skin="light", hair="bun", haircol="black", beard="black", female=False),
    "malindi_envoy": dict(outfit="robe", cloth="white", skin="dark", hair="short", haircol="black", head="turban", headcloth="orange", jewel="collar", female=False),
    "japan_kid": dict(outfit="tunic", cloth=(0.95, 0.55, 0.2), cloth2="navy", skin="light", hair="short", haircol="black", body="child", female=False),
    "adolf_frederick": dict(outfit="royal_robe", cloth=(0.2, 0.32, 0.6), skin="light", hair="short", haircol="white", head="wig_crown", female=False, body="round"),
    "oxenstierna": dict(outfit="victorian", cloth=(0.35, 0.18, 0.4), cloth2="white", skin="light", hair="short", haircol="white", head="wig_white", female=False),
    "servant_1771": dict(outfit="victorian", cloth=(0.95, 0.78, 0.25), cloth2="white", skin="fair", hair="short", haircol="white", head="wig_white", female=False),
    "baker_se": dict(outfit="peasant", cloth="white", cloth2="navy", skin="light", hair="short", haircol="blonde", head="cap", headcloth="white", beard="blonde", female=False, body="round"),
})


def _h_wig_crown(c, cx, cy, r, lw, cloth):      # white 18th-century wig with a crown on top
    headwear(c, cx, cy, r, "wig_white", lw); headwear(c, cx, cy - r * .42, r * .8, "crown", lw)


EXTRA_HEADS["wig_crown"] = _h_wig_crown


# ---- 19 Dec 2026 long video: The Weirdest Habits of Napoleon ----
_GREENWALL = (0.36, 0.6, 0.42)


def _cologne_vial(c, t, lab):      # long narrow eau de Cologne vial (rouleau) with cork and paper label
    poly(c, [(-34, 0), (34, 0), (34, -300), (-34, -300)], (0.78, 0.92, 0.86), 6)
    poly(c, [(-30, -10), (30, -10), (30, -150), (-30, -150)], (0.98, 0.86, 0.45), 0)
    poly(c, [(-34, 0), (34, 0), (34, -300), (-34, -300)], None if False else (0.78, 0.92, 0.86), 0)
    c.set_source_rgba(0.98, 0.82, 0.35, 0.75); c.rectangle(-30, -170, 60, 165); c.fill()
    poly(c, [(-34, 0), (34, 0), (34, -300), (-34, -300)], (0.78, 0.92, 0.86), 6); c.set_source_rgba(0.98, 0.82, 0.35, 0.8); c.rectangle(-29, -170, 58, 165); c.fill()
    poly(c, [(-15, -300), (15, -300), (15, -345), (-15, -345)], (0.6, 0.42, 0.25), 5)
    poly(c, [(-34, -230), (34, -230), (34, -190), (-34, -190)], (0.98, 0.96, 0.88), 4)
    _txt(c, lab or "COLOGNE", 0, -200, 30, _RED, maxw=60)
    _line(c, [(-25, -280), (-25, -240)], 5, (1, 1, 1)); _line(c, [(-25, -180), (-25, -40)], 5, (1, 1, 1))


def _boot_vial(c, t, lab):         # tall black riding boot with a cologne vial poking out of a hidden pocket
    poly(c, [(-70, -470), (60, -470), (60, -120), (150, -90), (160, 0), (-80, 0), (-80, -120)], (0.12, 0.11, 0.12), 6)
    poly(c, [(-78, -470), (68, -470), (68, -420), (-78, -420)], (0.55, 0.35, 0.2), 6)
    _line(c, [(30, -460), (30, -60)], 4, (0.3, 0.3, 0.32))
    c.save(); c.translate(-20, -330); c.rotate(-0.25); c.scale(0.7, 0.7); _cologne_vial(c, t, None); c.restore()
    for k in range(3): star(c, -60 + k * 40, -600 - 10 * math.sin(t * 3 + k), 12, (1, 0.95, 0.6), 0.9)


def _pug(c, t, lab):               # fawn pug with black mask, curly tail; label "angry" bares teeth, "bite" jumps
    jy = -abs(math.sin(t * 6)) * 40 if lab == "bite" else 0
    c.save(); c.translate(0, jy)
    for x in (-70, -30, 50, 85): poly(c, [(x - 13, -70), (x + 13, -70), (x + 11, 0), (x - 11, 0)], (0.86, 0.72, 0.5), 5)
    blob(c, [(-110, -60), (-115, -150), (20, -170), (110, -140), (110, -60), (0, -45)], (0.9, 0.76, 0.54), 6, .5)
    c.set_source_rgb(*INK); c.set_line_width(8); c.new_path(); c.arc(-115, -150, 22, 0.5, 5.5); c.stroke()
    ellipse(c, 115, -175, 78, 70, (0.9, 0.76, 0.54), 6)
    ellipse(c, 135, -150, 48, 36, (0.22, 0.18, 0.17), 5)
    for ex in (60, 175): blob(c, [(ex - 18, -230), (ex - 30, -200), (ex, -190), (ex + 14, -225)], (0.25, 0.2, 0.18), 4, .5)
    for ex in (95, 160): ellipse(c, ex, -195, 15, 15, (1, 1, 1), 4); ellipse(c, ex + 3, -195, 7, 7, INK, 0, stroke=False)
    if lab in ("angry", "bite"):
        _line(c, [(78, -222), (110, -210)], 6); _line(c, [(178, -222), (146, -210)], 6)
        poly(c, [(108, -138), (162, -138), (156, -122), (114, -122)], (1, 1, 1), 3)
        for k in range(4): poly(c, [(112 + k * 13, -138), (125 + k * 13, -138), (118 + k * 13, -126)], (1, 1, 1), 2)
    else:
        ellipse(c, 135, -158, 12, 8, INK, 0, stroke=False)
    poly(c, [(60, -125), (165, -125), (160, -112), (65, -112)], (0.75, 0.12, 0.15), 3)
    c.restore()


def _kangaroo(c, t, lab):          # standing kangaroo on its big feet and tail, hopping a little
    hy = -abs(math.sin(t * 4)) * 35; c.save(); c.translate(0, hy); B = (0.78, 0.55, 0.36)
    _line(c, [(-40, -60), (-200, 0)], 30, INK); _line(c, [(-40, -60), (-200, 0)], 20, B)
    blob(c, [(-80, -40), (-90, -230), (-20, -330), (50, -260), (60, -60), (0, -10)], B, 6, .5)
    ellipse(c, 0, -170, 45, 90, (0.93, 0.82, 0.66), 0, stroke=False)
    poly(c, [(-60, -20), (80, -20), (90, 0), (-60, 0)], shade(B, .8), 5)
    _line(c, [(30, -230), (80, -200)], 14, INK); _line(c, [(30, -230), (80, -200)], 8, B)
    blob(c, [(-30, -330), (-10, -400), (60, -410), (95, -370), (40, -340)], B, 6, .5)
    for ex in (-15, 15): blob(c, [(ex - 10, -390), (ex - 20, -470), (ex + 5, -480), (ex + 15, -395)], B, 5, .5)
    ellipse(c, 30, -385, 8, 8, INK, 0, stroke=False); ellipse(c, 93, -375, 9, 7, INK, 0, stroke=False)
    c.restore()


def _black_swan(c, t, lab):        # black swan with red beak, floating (base = waterline)
    bob = math.sin(t * 2) * 6; c.save(); c.translate(0, bob)
    blob(c, [(-150, -20), (-170, -110), (-60, -130), (80, -100), (120, -40), (0, 0)], (0.13, 0.12, 0.15), 6, .5)
    for k in range(4): _line(c, [(-140 + k * 40, -100), (-110 + k * 40, -70)], 4, (0.35, 0.33, 0.38))
    c.set_source_rgb(*INK); c.set_line_width(34); c.new_path(); c.move_to(80, -90); c.curve_to(120, -180, 40, -240, 90, -290); c.stroke()
    c.set_source_rgb(0.13, 0.12, 0.15); c.set_line_width(24); c.new_path(); c.move_to(80, -90); c.curve_to(120, -180, 40, -240, 90, -290); c.stroke()
    ellipse(c, 100, -295, 30, 24, (0.13, 0.12, 0.15), 5); poly(c, [(120, -305), (175, -290), (120, -282)], (0.85, 0.15, 0.15), 4)
    ellipse(c, 105, -302, 6, 6, (1, 1, 1), 0, stroke=False)
    c.restore(); c.set_source_rgba(1, 1, 1, .6); c.set_line_width(5)
    for k in range(3): c.new_path(); c.arc(-20, 8, 120 + k * 40, math.pi * 1.05, math.pi * 1.25); c.stroke()


def _mule(c, t, lab):              # sturdy brown mule with a saddle, facing right
    B = (0.55, 0.4, 0.3)
    for lx in (-110, -60, 70, 120): poly(c, [(lx - 14, -150), (lx + 14, -150), (lx + 12, 0), (lx - 12, 0)], shade(B, .9), 4)
    blob(c, [(-160, -150), (-150, -260), (130, -265), (170, -160), (120, -130), (-120, -125)], B, 5, 0.5)
    blob(c, [(110, -230), (170, -330), (230, -330), (280, -260), (250, -230), (170, -210)], B, 5, 0.5)
    ellipse(c, 265, -250, 32, 26, (0.85, 0.78, 0.7), 4)
    for ex in (165, 200): blob(c, [(ex - 12, -320), (ex - 20, -430), (ex, -450), (ex + 14, -330)], shade(B, .9), 4, 0.5)
    ellipse(c, 220, -300, 9, 9, INK, 0, stroke=False)
    poly(c, [(-80, -265), (60, -265), (70, -180), (-90, -180)], (0.6, 0.15, 0.15), 5)
    _line(c, [(-160, -230), (-200, -120 + 8 * math.sin(t * 4))], 7, (0.3, 0.22, 0.18))


def _painting(c, t, lab):          # gold frame. label "horse" = David's hero on a rearing white horse; "mule" = the real mule in the snow
    poly(c, [(-260, 0), (260, 0), (260, -560), (-260, -560)], GOLD, 8); poly(c, [(-225, -35), (225, -35), (225, -525), (-225, -525)], (0.55, 0.62, 0.72) if lab == "horse" else (0.8, 0.85, 0.92), 6)
    c.save(); c.rectangle(-225, -525, 450, 490); c.clip()
    if lab in ("landscape", "torn", "ship"):   # plain green landscape (or a ship at sea); "torn" adds a big rip
        if lab == "ship":
            poly(c, [(-225, -200), (225, -200), (225, -35), (-225, -35)], (0.3, 0.5, 0.75), 4); thing(c, "small_ship", 0, -150, 0.9, t)
        else:
            poly(c, [(-225, -230), (-80, -330), (60, -250), (225, -340), (225, -35), (-225, -35)], (0.45, 0.65, 0.35), 4)
            ellipse(c, 120, -420, 45, 45, (1, 0.85, 0.35), 4)
        if lab == "torn":
            blob(c, [(-40, -525), (10, -400), (-30, -300), (30, -180), (0, -35), (70, -35), (90, -200), (50, -310), (90, -420), (40, -525)], (0.35, 0.25, 0.18), 5, 0.2)
            _line(c, [(-225, -300), (-120, -280), (-60, -320)], 5)
    elif lab == "horse":
        poly(c, [(-225, -200), (-120, -420), (-20, -260), (80, -470), (225, -230), (225, -35), (-225, -35)], (0.4, 0.4, 0.45), 4)
        c.save(); c.translate(-20, -60); c.rotate(-0.45); c.scale(0.75, 0.75); thing(c, "horse", 0, 0, 1.0, 0, (0.96, 0.95, 0.92)); c.restore()
        person(c, 40, -260, 0.42, outfit="victorian", cloth="navy", cloth2="white", skin="fair", hair="short", haircol="brown", head="bicorne", emo="proud", pose="point")
        blob(c, [(-80, -420), (-200, -470), (-160, -380)], (0.85, 0.15, 0.15), 4, .5)
    else:
        poly(c, [(-225, -260), (-100, -440), (20, -300), (130, -470), (225, -280), (225, -35), (-225, -35)], (0.95, 0.96, 0.98), 4)
        thing(c, "mule", -30, -60, 0.55, t)
        person(c, -40, -150, 0.42, outfit="victorian", cloth=(0.45, 0.45, 0.48), cloth2="white", skin="fair", hair="short", haircol="brown", head="bicorne", emo="neutral", pose="stand")
        person(c, 150, -60, 0.4, outfit="peasant", cloth=(0.5, 0.35, 0.25), skin="tan", hair="short", haircol="grey", emo="neutral", pose="stand")
    c.restore()


def _raft_house(c, t, lab):        # log raft with a little white pavilion and two eagle flags, floating
    bob = math.sin(t * 1.5) * 5; c.save(); c.translate(0, bob)
    for k in range(9): ellipse(c, -360 + k * 90, -20, 48, 28, (0.6, 0.42, 0.26), 5)
    poly(c, [(-260, -40), (260, -40), (260, -260), (-260, -260)], (0.97, 0.95, 0.9), 6)
    poly(c, [(-290, -260), (290, -260), (0, -380)], (0.55, 0.4, 0.6), 6)
    for x in (-150, 150): poly(c, [(x - 45, -40), (x + 45, -40), (x + 45, -190), (x - 45, -190)], (0.45, 0.3, 0.2), 5)
    _txt(c, "N", -150, -205, 40, GOLD); _txt(c, "A", 150, -205, 40, GOLD)
    for sx, colr in ((-1, (0.15, 0.25, 0.6)), (1, (0.9, 0.85, 0.2))):
        _line(c, [(sx * 120, -330), (sx * 120, -470)], 6); poly(c, [(sx * 120, -470), (sx * 120 + sx * 90, -450), (sx * 120, -420)], colr, 4)
    c.restore()


def _chessboard(c, t, lab):        # chessboard in perspective with a few pieces; label "flip" = pieces flying
    pts = [(-260, 0), (260, 0), (200, -150), (-200, -150)]; poly(c, pts, (0.45, 0.3, 0.18), 6)
    for i in range(8):
        for j in range(8):
            if (i + j) % 2: continue
            y0, y1 = -j * 150 / 8, -(j + 1) * 150 / 8; w0, w1 = 260 - j * 60 / 8, 260 - (j + 1) * 60 / 8
            x00, x01 = -w0 + i * 2 * w0 / 8, -w0 + (i + 1) * 2 * w0 / 8; x10, x11 = -w1 + i * 2 * w1 / 8, -w1 + (i + 1) * 2 * w1 / 8
            poly(c, [(x00, y0), (x01, y0), (x11, y1), (x10, y1)], (0.95, 0.9, 0.78), 0)
    poly(c, pts, None, 6) if False else None
    for k, (x, y) in enumerate(((-120, -40), (60, -80), (150, -30), (-40, -110))):
        yy = y - (abs(math.sin(t * 5 + k)) * 120 if lab == "flip" else 0)
        cc = (0.96, 0.94, 0.88) if k % 2 else (0.15, 0.14, 0.15)
        poly(c, [(x - 20, yy), (x + 20, yy), (x + 12, yy - 50), (x - 12, yy - 50)], cc, 4); ellipse(c, x, yy - 62, 16, 16, cc, 4)


def _cards(c, t, lab):             # fan of playing cards, one ace sliding out of a sleeve (label "cheat")
    for k in range(5):
        c.save(); c.rotate(-0.5 + k * 0.25); poly(c, [(-55, 0), (55, 0), (55, -170), (-55, -170)], (1, 1, 1), 5)
        _txt(c, ["7", "K", "A", "10", "Q"][k], -30, -130, 40, _RED if k % 2 else INK); c.restore()
    if lab == "cheat":
        c.save(); c.translate(160, -40 - abs(math.sin(t * 3)) * 40); c.rotate(0.3); poly(c, [(-55, 0), (55, 0), (55, -170), (-55, -170)], (1, 1, 0.92), 5); _txt(c, "A", 0, -60, 90, _RED); c.restore()


def _snuff_box(c, t, lab):         # small gold snuff box, open, brown snuff inside, a pinch puffing up
    poly(c, [(-110, 0), (110, 0), (110, -70), (-110, -70)], GOLD, 6); poly(c, [(-100, -70), (100, -70), (90, -90), (-90, -90)], (0.45, 0.28, 0.15), 4)
    poly(c, [(-110, -70), (110, -70), (130, -210), (-90, -210)], GOLD, 6); ellipse(c, 20, -140, 40, 30, (0.95, 0.85, 0.4), 4); _txt(c, "N", 20, -125, 44, _RED)
    for k in range(5): ph = (t * .7 + k / 5) % 1; c.set_source_rgba(0.5, 0.33, 0.2, 1 - ph); c.new_path(); c.arc(-40 + k * 20, -100 - ph * 120, 8 + ph * 10, 0, 7); c.fill()


def _licorice(c, t, lab):          # bundle of black licorice sticks with a twist of brown sugar paper
    for k in range(6): c.save(); c.rotate(-0.25 + k * 0.1); poly(c, [(-12, 0), (12, 0), (12, -230), (-12, -230)], (0.1, 0.08, 0.08), 4); c.restore()
    poly(c, [(-90, -60), (-20, -60), (-20, -120), (-90, -120)], (0.85, 0.75, 0.55), 4)
    blob(c, [(40, 0), (40, -60), (110, -80), (160, -40), (150, 0)], (0.75, 0.5, 0.25), 5, .5)
    for k in range(6): ellipse(c, 70 + k * 14, -30 - (k % 2) * 15, 5, 5, (0.55, 0.32, 0.15), 0, stroke=False)


def _gavel(c, t, lab):             # auction hammer coming down on a block (animated)
    poly(c, [(-120, 0), (120, 0), (120, -40), (-120, -40)], (0.42, 0.26, 0.15), 6)
    a = 0.15 + abs(math.sin(t * 3)) * 0.55; c.save(); c.translate(140, -60); c.rotate(a)
    poly(c, [(-260, -12), (-20, -12), (-20, 12), (-260, 12)], (0.55, 0.36, 0.2), 5); poly(c, [(-330, -55), (-230, -55), (-230, 55), (-330, 55)], (0.48, 0.3, 0.17), 6)
    c.restore()


def _bicorne_hat(c, t, lab):       # big black two-cornered hat (worn sideways), with cockade; label "sideways" adds arrows
    blob(c, [(-260, 0), (-200, -70), (-60, -150), (60, -150), (200, -70), (260, 0), (0, -40)], (0.1, 0.1, 0.12), 7, .4)
    _line(c, [(-230, -20), (0, -55), (230, -20)], 6, GOLD)
    ellipse(c, 70, -95, 30, 30, (0.15, 0.3, 0.75), 5); ellipse(c, 70, -95, 20, 20, (1, 1, 1), 0, stroke=False); ellipse(c, 70, -95, 10, 10, (0.85, 0.15, 0.15), 0, stroke=False)
    if lab == "price": _txt(c, "1.9 MILLION EUROS", 0, 80, 70, GOLD)


def _hat_boxes(c, t, lab):         # stack of round hat boxes, one bicorne on top; label = text on the front box
    for k in range(4): poly(c, [(-130 + k * 6, -k * 110), (130 - k * 6, -k * 110), (130 - k * 6, -(k + 1) * 110 + 10), (-130 + k * 6, -(k + 1) * 110 + 10)], [(0.6, 0.75, 0.9), (0.95, 0.85, 0.6), (0.85, 0.6, 0.65), (0.7, 0.85, 0.7)][k], 5)
    if lab: _txt(c, lab, 0, -30, 60, _RED, maxw=230)
    c.save(); c.translate(0, -440); c.scale(0.55, 0.55); _bicorne_hat(c, t, None); c.restore()


def _ghost_sheet(c, t, lab):       # someone under a white sheet pretending to be a ghost
    sw = math.sin(t * 3) * 12
    blob(c, [(-120, 0), (-110, -250), (-60, -380), (0, -400), (60, -380), (110, -250), (120 + sw, 0), (60, -30), (0, 10), (-60, -30)], (0.98, 0.98, 0.98), 6, .45)
    for ex in (-35, 35): ellipse(c, ex, -300, 16, 24, INK, 0, stroke=False)
    ellipse(c, 0, -240, 22, 28, INK, 0, stroke=False)
    for sx in (-1, 1): blob(c, [(sx * 110, -230), (sx * 190, -260 + sw), (sx * 200, -220), (sx * 115, -190)], (0.98, 0.98, 0.98), 5, .4)


def _wallpaper(c, t, lab):         # scrapbook page with a scrap of green patterned wallpaper; label "mold" adds mould spots + green gas
    poly(c, [(-220, 0), (220, 0), (220, -380), (-220, -380)], (0.94, 0.9, 0.78), 6)
    poly(c, [(-150, -60), (160, -80), (150, -320), (-160, -300)], _GREENWALL, 5)
    for i in range(4):
        for j in range(3): star(c, -100 + i * 70, -120 - j * 70, 14, (0.95, 0.9, 0.6), 0.9)
    if lab == "mold":
        rr = random.Random(5)
        for _ in range(20): ellipse(c, rr.uniform(-140, 140), rr.uniform(-300, -80), rr.uniform(6, 16), rr.uniform(5, 12), (0.25, 0.3, 0.2), 0, stroke=False)
        for k in range(4): ph = (t * .4 + k / 4) % 1; c.set_source_rgba(0.5, 0.85, 0.35, 0.5 * (1 - ph)); c.new_path(); c.arc(-90 + k * 60, -320 - ph * 200, 30 + ph * 40, 0, 7); c.fill()


def _radio(c, t, lab):             # 1980 transistor radio with sound waves
    poly(c, [(-170, 0), (170, 0), (170, -200), (-170, -200)], (0.55, 0.35, 0.22), 6); ellipse(c, -70, -100, 65, 65, (0.25, 0.22, 0.2), 5)
    for k in range(4): ellipse(c, -70, -100, 50 - k * 12, 50 - k * 12, None, 3) if False else None
    poly(c, [(20, -160), (140, -160), (140, -110), (20, -110)], (0.95, 0.9, 0.7), 4); _txt(c, "BBC", 80, -40, 50, (1, 1, 1))
    _line(c, [(120, -200), (200, -340)], 6, (0.7, 0.7, 0.72))
    c.set_source_rgba(*INK, 0.7); c.set_line_width(6)
    for k in range(3): r = 60 + k * 40 + (t * 40) % 40; c.new_path(); c.arc(170, -120, r, -0.6, 0.6); c.stroke()


def _green_mist(c, t, lab):        # drifting greenish poisonous mist
    for k in range(7): ph = (t * .25 + k / 7) % 1; c.set_source_rgba(0.45, 0.8, 0.3, 0.35 * math.sin(ph * math.pi)); c.new_path(); c.arc(-250 + k * 85, -60 - ph * 260, 60 + ph * 50, 0, 7); c.fill()


def _bg_alps(c, W, H, rnd, t):     # snowy Great St Bernard pass: grey sky, white peaks, falling snow
    _vgrad(c, W, 0, H * .66, (0.55, 0.6, 0.7), (0.85, 0.88, 0.92))
    for k in range(6):
        x = W * (k - .3) / 4.5; hh = H * rnd.uniform(.35, .55); poly(c, [(x - W * .2, H * .66), (x, H * .66 - hh), (x + W * .2, H * .66)], (0.55, 0.58, 0.65), 4)
        poly(c, [(x - W * .06, H * .66 - hh * .7), (x, H * .66 - hh), (x + W * .06, H * .66 - hh * .7), (x, H * .66 - hh * .78)], (0.98, 0.98, 1), 3)
    _floor(c, W, H, H * .66, (0.93, 0.94, 0.97), "sand")
    for k in range(70): x = (rnd.uniform(0, W) + t * 30) % W; y = (rnd.uniform(0, H) + t * 90) % H; c.set_source_rgba(1, 1, 1, .85); c.new_path(); c.arc(x, y, rnd.uniform(3, 7), 0, 7); c.fill()


def _bg_neman(c, W, H, rnd, t):    # wide river with two green banks, blue sky
    _vgrad(c, W, 0, H * .45, (0.5, 0.72, 0.92), (0.9, 0.92, 0.85))
    c.set_source_rgb(0.42, 0.6, 0.35); c.rectangle(0, H * .4, W, H * .1); c.fill()
    for k in range(10): ellipse(c, W * k / 9, H * .4, W * .05, H * .04, (0.3, 0.5, 0.28), 3)
    _vgrad(c, W, H * .48, H, (0.35, 0.58, 0.8), (0.22, 0.42, 0.66))
    c.set_source_rgba(1, 1, 1, .45); c.set_line_width(4)
    for k in range(18): x = rnd.uniform(0, W); y = rnd.uniform(H * .52, H); c.new_path(); c.move_to(x + math.sin(t + k) * 20, y); c.line_to(x + 60 + math.sin(t + k) * 20, y); c.stroke()


def _bg_longwood(c, W, H, rnd, t):  # damp little room at Longwood, St Helena: green patterned wallpaper, damp stains, small window
    _vgrad(c, W, 0, H * .66, _GREENWALL, shade(_GREENWALL, .8))
    for i in range(14):
        for j in range(6): star(c, W * (i + .5 * (j % 2)) / 13, H * (.06 + j * .1), W * .008, (0.85, 0.85, 0.55), 0.55)
    for k in range(5): c.set_source_rgba(0.2, 0.22, 0.15, .35); c.new_path(); c.arc(rnd.uniform(0, W), rnd.uniform(0, H * .3), rnd.uniform(W * .02, W * .05), 0, 7); c.fill()
    x0, x1, y0, y1 = W * .62, W * .82, H * .14, H * .4; poly(c, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], (0.6, 0.66, 0.72), 10)
    _line(c, [((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], 8, (0.9, 0.88, 0.8)); _line(c, [(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], 8, (0.9, 0.88, 0.8))
    _floor(c, W, H, H * .66, (0.48, 0.34, 0.22), "planks")


def _bg_auction(c, W, H, rnd, t):  # modern auction room: red walls, framed pictures, rows of chairs
    _vgrad(c, W, 0, H * .66, (0.62, 0.15, 0.18), (0.5, 0.12, 0.15))
    n = 4 if H > W else 6
    for k in range(n): x = W * (k + .5) / n; poly(c, [(x - W * .05, H * .12), (x + W * .05, H * .12), (x + W * .05, H * .3), (x - W * .05, H * .3)], GOLD, 5); poly(c, [(x - W * .04, H * .135), (x + W * .04, H * .135), (x + W * .04, H * .285), (x - W * .04, H * .285)], (0.4, 0.45, 0.5), 3)
    _floor(c, W, H, H * .66, (0.3, 0.3, 0.35), "tiles")


def _bg_tuileries(c, W, H, rnd, t):  # Empire-style palace room: blue walls, gold bees, tall windows
    _vgrad(c, W, 0, H * .66, (0.22, 0.32, 0.58), (0.17, 0.25, 0.48))
    n = 3 if H > W else 5
    for k in range(n): x = W * (k + .5) / n; _arch_window(c, x, H * .1, W * .09, H * .38)
    for i in range(12):
        for j in range(3): star(c, W * (i + .5) / 12, H * (.08 + j * .17), W * .006, (0.95, 0.8, 0.3), .8)
    poly(c, [(0, H * .6), (W, H * .6), (W, H * .66), (0, H * .66)], GOLD, 4)
    _floor(c, W, H, H * .66, (0.6, 0.42, 0.28), "planks")


EXTRA_THINGS.update({"cologne_vial": _cologne_vial, "boot_vial": _boot_vial, "pug": _pug, "kangaroo": _kangaroo, "black_swan": _black_swan, "mule": _mule, "painting": _painting, "raft_house": _raft_house,
    "chessboard": _chessboard, "cards": _cards, "snuff_box": _snuff_box, "licorice": _licorice, "gavel": _gavel, "bicorne_hat": _bicorne_hat, "hat_boxes": _hat_boxes, "ghost_sheet": _ghost_sheet,
    "wallpaper": _wallpaper, "radio": _radio, "green_mist": _green_mist})
EXTRA_BGS.update({"alps": _bg_alps, "neman": _bg_neman, "longwood": _bg_longwood, "auction": _bg_auction, "tuileries": _bg_tuileries})
LOOKS.update({
    "napoleon_bath": dict(outfit="victorian", cloth="white", cloth2="white", skin="fair", hair="short", haircol="brown", female=False),
    "napoleon_old": dict(outfit="victorian", cloth=(0.25, 0.4, 0.3), cloth2="white", skin="fair", hair="receding", haircol="brown", head="bicorne", female=False, body="round"),
    "josephine": dict(outfit="gown", cloth="white", skin="fair", hair="short_curly", haircol="black", head="tiara", jewel="pearls", female=True),
    "constant": dict(outfit="victorian", cloth=(0.2, 0.45, 0.3), cloth2="white", skin="fair", hair="short", haircol="black", female=False),
    "bourrienne": dict(outfit="victorian", cloth="black", cloth2="white", skin="fair", hair="receding", haircol="grey", female=False),
    "jl_david": dict(outfit="victorian", cloth=(0.5, 0.3, 0.2), cloth2="white", skin="fair", hair="short_curly", haircol="grey", female=False),
    "tsar_alexander": dict(outfit="victorian", cloth="green", cloth2="white", skin="fair", hair="receding", haircol="blonde", jewel="collar", female=False),
    "french_soldier": dict(outfit="soldier", cloth="navy", cloth2="white", skin="fair", hair="short", haircol="brown", head="bicorne", female=False),
    "betsy": dict(outfit="gown", cloth=(0.95, 0.7, 0.75), skin="fair", hair="long_wavy", haircol="brown", female=True),
    "french_cook": dict(outfit="peasant", cloth="white", cloth2="white", skin="fair", hair="short", haircol="black", head="cap", headcloth="white", female=False, body="round"),
    "mountain_guide": dict(outfit="peasant", cloth=(0.5, 0.35, 0.25), skin="tan", hair="short", haircol="grey", beard="grey", female=False),
    "scientist_1980": dict(outfit="victorian", cloth=(0.55, 0.45, 0.35), cloth2="white", skin="fair", hair="receding", haircol="grey", female=False),
    "auctioneer": dict(outfit="victorian", cloth="black", cloth2="white", skin="tan", hair="short", haircol="black", female=False),
    "shirley": dict(outfit="gown", cloth=(0.5, 0.6, 0.8), skin="fair", hair="bob", haircol="grey", female=True),
})


def _french_flag(c, t, lab):       # French tricolour on a pole, waving
    _line(c, [(0, 0), (0, -420)], 10, (0.45, 0.3, 0.18)); w = math.sin(t * 3) * 10
    for k, cc in enumerate(((0.15, 0.25, 0.65), (0.98, 0.98, 0.96), (0.85, 0.15, 0.18))):
        x0 = 5 + k * 70; poly(c, [(x0, -410 + (w if k else 0) * 0.3 * k), (x0 + 70, -410 + w * 0.3 * (k + 1)), (x0 + 70, -270 + w * 0.3 * (k + 1)), (x0, -270 + w * 0.3 * k)], cc, 5)


EXTRA_THINGS["french_flag"] = _french_flag
LOOKS["french_soldier"] = dict(outfit="victorian", cloth="navy", cloth2="white", skin="fair", hair="short", haircol="brown", head="bicorne", female=False)


# ---- 19 Dec 2026 Shorts: dancing plague of 1518 ----
def _red_shoes(c, t, lab):         # pair of red medieval shoes with small oil crosses on top
    for dx in (-70, 75):
        blob(c, [(dx - 85, -5), (dx - 90, -55), (dx - 50, -85), (dx + 20, -80), (dx + 80, -40), (dx + 95, -8)], (0.85, 0.12, 0.15), 5, 0.4)
        c.set_source_rgb(0.98, 0.9, 0.55); c.set_line_width(5); c.new_path()
        c.move_to(dx - 20, -70); c.line_to(dx - 20, -40); c.move_to(dx - 34, -56); c.line_to(dx - 6, -56); c.stroke()
    if lab: _line(c, [(-180, 5), (180, 5)], 6)


def _dance_stage(c, t, lab):       # wooden platform with steps and a little banner
    poly(c, [(-260, 0), (-260, -120), (260, -120), (260, 0)], (0.62, 0.42, 0.24), 5)
    for k in range(5): _line(c, [(-260 + k * 130, -120), (-260 + k * 130, 0)], 4)
    poly(c, [(-280, -120), (280, -120), (280, -145), (-280, -145)], (0.75, 0.52, 0.3), 5)
    for k, cc in enumerate(((0.85, 0.2, 0.2), (0.95, 0.8, 0.2), (0.2, 0.45, 0.8), (0.3, 0.65, 0.3))):
        x0 = -240 + k * 130; poly(c, [(x0, -145), (x0 + 100, -145), (x0 + 50, -95)], cc, 4)


def _chronicle(c, t, lab):         # open old chronicle with a big number written on the page
    poly(c, [(-220, 0), (-220, -300), (0, -280), (220, -300), (220, 0), (0, 20)], (0.96, 0.9, 0.74), 5)
    _line(c, [(0, -280), (0, 20)], 4)
    c.set_source_rgb(0.25, 0.18, 0.12); c.set_line_width(4)
    for k in range(6):
        y = -245 + k * 38; c.new_path(); c.move_to(-195, y); c.line_to(-25, y + 3); c.stroke()
    c.select_font_face("Serif", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(90)
    txt = lab or "400"; e = c.text_extents(txt); c.set_source_rgb(0.7, 0.1, 0.1); c.move_to(110 - e.width / 2, -110); c.show_text(txt)


EXTRA_THINGS.update({"red_shoes": _red_shoes, "dance_stage": _dance_stage, "chronicle": _chronicle})
LOOKS.update({
    "troffea": dict(outfit="gown", cloth=(0.75, 0.25, 0.2), cloth2="cream", skin="fair", hair="long", haircol="brown", head="headscarf", headcloth="white", female=True),
    "troffea_husband": dict(outfit="peasant", cloth=(0.35, 0.45, 0.6), skin="fair", hair="short", haircol="brown", beard="brown", female=False),
    "dancer_1518": dict(outfit="peasant", cloth=(0.3, 0.55, 0.35), skin="fair", hair="short_curly", haircol="blonde", female=False),
    "dancer_1518b": dict(outfit="gown", cloth=(0.85, 0.7, 0.3), cloth2="white", skin="fair", hair="braids", haircol="red", female=True),
    "town_doctor": dict(outfit="robe", cloth="black", cloth2="red", skin="fair", hair="short", haircol="grey", head="cap", headcloth="black", beard="grey", female=False),
    "councillor_1518": dict(outfit="robe", cloth=(0.55, 0.15, 0.2), skin="fair", hair="receding", haircol="grey", head="cap", headcloth="black", jewel="collar", female=False),
    "minstrel": dict(outfit="tunic", cloth=(0.9, 0.55, 0.15), cloth2="green", skin="fair", hair="short", haircol="black", head="cap", headcloth="green", female=False),
})


# ---- 19 Dec 2026 Shorts: dinner inside the Crystal Palace Iguanodon ----
def _iguanodon(c, t, lab):         # Crystal Palace style Iguanodon, facing right. label: "" (horn on nose), "thumb" (no horn, thumb spikes),
    lab = lab or ""                 # "mould" (open-top half shell: draw as a FRONT thing so diners stand behind it), "stone" (grey statue)
    g = (0.55, 0.6, 0.6) if lab == "stone" else (0.35, 0.6, 0.3); gd = shade(g, 0.75)
    for lx, ph in ((-170, 0), (150, 1.5)):              # far legs
        limb(c, [(lx + 20, -200), (lx + 10, -110), (lx + 25, -5)], [60, 50, 42], gd)
    blob(c, [(-230, -250), (-420, -200), (-620, -120), (-650, -105), (-560, -150), (-300, -150)], g, 5, 0.4)   # tail
    if lab == "mould":
        blob(c, [(-310, -250), (-300, -150), (-150, -95), (150, -95), (300, -150), (320, -250)], g, 5, 0.3)
        poly(c, [(-310, -250), (320, -250), (320, -262), (-310, -262)], (0.5, 0.36, 0.22), 4)
    else:
        blob(c, [(-310, -230), (-200, -370), (100, -380), (300, -300), (300, -150), (0, -95), (-250, -130)], g, 5, 0.45)
        for k in range(7): ellipse(c, -200 + k * 60, -365 + abs(k - 3) * 6, 14, 10, gd, 3)
    blob(c, [(250, -250), (330, -340), (400, -380), (470, -370), (500, -335), (440, -300), (350, -230)], g, 5, 0.4)   # neck + head
    ellipse(c, 440, -355, 9, 9, (1, 1, 1), 3); ellipse(c, 442, -355, 4, 4, INK, 0, stroke=False)
    _line(c, [(470, -322), (500, -328)], 4)
    if lab in ("", "stone", "mould"): poly(c, [(470, -372), (488, -430), (500, -368)], (0.95, 0.9, 0.75), 4)          # the famous nose horn
    for lx in (-140, 180):                              # near legs
        limb(c, [(lx, -190), (lx - 15, -100), (lx + 5, 0)], [72, 60, 50], g)
        blob(c, [(lx - 40, 0), (lx - 35, -22), (lx + 45, -22), (lx + 55, 0)], gd, 4, 0.3)
    if lab == "thumb":
        for sx in (150, 205): poly(c, [(sx, -120), (sx + 18, -190), (sx + 30, -118)], (0.95, 0.9, 0.75), 4)


def _thumb_spike(c, t, lab):       # big Iguanodon hand with the conical thumb spike (insert)
    blob(c, [(-150, 0), (-170, -150), (-90, -230), (60, -230), (150, -150), (130, 0)], (0.35, 0.6, 0.3), 5, 0.4)
    for k in range(3): blob(c, [(-60 + k * 60, -225), (-70 + k * 60, -300), (-30 + k * 60, -310), (-20 + k * 60, -228)], (0.35, 0.6, 0.3), 4, 0.4)
    poly(c, [(-160, -160), (-290, -420), (-110, -215)], (0.96, 0.92, 0.78), 6)
    if lab: _line(c, [(-300, -440), (-230, -330)], 0)


def _ptero_invite(c, t, lab):      # hand-drawn invitation card: a pterodactyl whose spread wing carries the text
    poly(c, [(-260, 0), (-260, -360), (260, -360), (260, 0)], (0.97, 0.93, 0.82), 5)
    f = math.sin(t * 3) * 6
    blob(c, [(-230, -150 + f), (-120, -300), (0, -220), (120, -300), (230, -150 + f), (60, -170), (0, -140), (-60, -170)], (0.6, 0.45, 0.35), 4, 0.3)
    blob(c, [(-20, -220), (20, -260), (70, -250), (25, -215)], (0.6, 0.45, 0.35), 4, 0.3)
    c.select_font_face("Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); c.set_font_size(30); c.set_source_rgb(0.2, 0.12, 0.08)
    for k, s_ in enumerate(["Dinner in the", "Iguanodon"]):
        e = c.text_extents(s_); c.move_to(-e.width / 2, -95 + k * 38); c.show_text(s_)
    c.set_font_size(22); s_ = "31 Dec 1853 - 5 o'clock"; e = c.text_extents(s_); c.move_to(-e.width / 2, -25); c.show_text(s_)


def _menu_card(c, t, lab):         # Victorian bill of fare
    poly(c, [(-190, 0), (-190, -440), (190, -440), (190, 0)], (0.98, 0.95, 0.86), 5)
    _line(c, [(-170, -20), (-170, -420), (170, -420), (170, -20), (-170, -20)], 2)
    c.select_font_face("Serif", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_source_rgb(0.5, 0.1, 0.1); c.set_font_size(34)
    e = c.text_extents("BILL OF FARE"); c.move_to(-e.width / 2, -380); c.show_text("BILL OF FARE")
    c.set_source_rgb(0.2, 0.15, 0.1); c.set_font_size(26)
    for k, s_ in enumerate(["Mock Turtle Soup", "Fish", "Removes", "Entrees", "Game", "Sweets", "Dessert", "Wines"]):
        e = c.text_extents(s_); c.move_to(-e.width / 2, -330 + k * 38); c.show_text(s_)


EXTRA_THINGS.update({"iguanodon": _iguanodon, "thumb_spike": _thumb_spike, "ptero_invite": _ptero_invite, "menu_card": _menu_card})
LOOKS.update({
    "hawkins": dict(outfit="victorian", cloth=(0.3, 0.3, 0.45), cloth2="white", skin="fair", hair="short", haircol="brown", beard="brown", female=False),
    "richard_owen": dict(outfit="victorian", cloth="black", cloth2="white", skin="fair", hair="receding", haircol="grey", female=False),
    "guest_1853": dict(outfit="victorian", cloth="black", cloth2="white", skin="fair", hair="short", haircol="black", head="tophat", female=False),
    "guest_1853b": dict(outfit="victorian", cloth=(0.35, 0.25, 0.2), cloth2="white", skin="fair", hair="short_curly", haircol="brown", beard="brown", female=False),
    "miner_1878": dict(outfit="peasant", cloth=(0.35, 0.33, 0.3), skin="fair", hair="short", haircol="black", head="cap", headcloth="grey", female=False),
})


# ---- 19 Dec 2026 Shorts: Caligula's seashells ----
def _one_shell(c, x, y, r, cc, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    blob(c, [(-r, 0), (-r * 0.9, -r * 0.7), (0, -r * 1.05), (r * 0.9, -r * 0.7), (r, 0), (0, r * 0.25)], cc, 4, 0.35)
    c.set_source_rgb(*shade(cc, 0.7)); c.set_line_width(3)
    for k in range(-2, 3): c.new_path(); c.move_to(0, r * 0.15); c.line_to(k * r * 0.42, -r * 0.9); c.stroke()
    c.restore()


SHELL_COLS = [(0.98, 0.78, 0.7), (0.96, 0.9, 0.75), (0.95, 0.65, 0.5), (0.9, 0.85, 0.95), (0.99, 0.95, 0.88)]


def _seashells(c, t, lab):         # little heap of pink/cream scallop shells
    rnd = random.Random(7)
    for k in range(int(lab) if lab and lab.isdigit() else 14):
        _one_shell(c, rnd.uniform(-170, 170) * (1 - k / 30), -20 - rnd.uniform(0, 90) * (k / 14), rnd.uniform(28, 44), SHELL_COLS[k % 5], rnd.uniform(-0.6, 0.6))


def _big_shell(c, t, lab):         # one big scallop shell (insert)
    _one_shell(c, 0, -60, 170, (0.98, 0.78, 0.7), 0.05 * math.sin(t * 2))


def _helmet_shells(c, t, lab):     # Roman legionary helmet upside down, overflowing with shells
    blob(c, [(-150, -150), (-140, -40), (-80, 0), (80, 0), (140, -40), (150, -150)], (0.75, 0.6, 0.3), 5, 0.4)
    poly(c, [(-170, -150), (170, -150), (170, -170), (-170, -170)], (0.6, 0.45, 0.2), 4)
    for sx in (-1, 1): blob(c, [(sx * 140, -120), (sx * 215, -110), (sx * 205, -20), (sx * 150, -40)], (0.7, 0.55, 0.28), 4, 0.3)   # cheek guards
    blob(c, [(-60, -10), (-120, 60), (0, 95), (120, 60), (60, -10)], (0.85, 0.15, 0.15), 4, 0.4)                                    # red crest
    rnd = random.Random(3)
    for k in range(9): _one_shell(c, -120 + k * 30, -175 - rnd.uniform(0, 50), rnd.uniform(28, 38), SHELL_COLS[k % 5], rnd.uniform(-0.5, 0.5))


def _ballista(c, t, lab):          # Roman bolt-thrower on a wooden stand, aimed right (at the sea)
    wood = (0.6, 0.4, 0.22)
    poly(c, [(-120, 0), (-60, -170), (-40, -170), (-90, 0)], wood, 5); poly(c, [(120, 0), (60, -170), (40, -170), (90, 0)], wood, 5)
    poly(c, [(-200, -160), (220, -200), (222, -230), (-198, -190)], wood, 5)
    for sx in (40, 120):
        poly(c, [(sx - 15, -260), (sx + 15, -260), (sx + 15, -130), (sx - 15, -130)], (0.45, 0.3, 0.18), 4)
    _line(c, [(30, -255), (-170, -200), (130, -255)], 4, (0.9, 0.85, 0.7))
    _line(c, [(-120, -210), (260, -245)], 8, (0.4, 0.28, 0.16)); poly(c, [(260, -258), (300, -247), (260, -233)], (0.6, 0.6, 0.62), 4)


def _lighthouse(c, t, lab):        # tall stone lighthouse tower with a fire on top
    for k in range(3):
        w0, w1, y0 = 170 - k * 40, 140 - k * 40, -k * 230
        poly(c, [(-w0, y0), (-w1, y0 - 230), (w1, y0 - 230), (w0, y0)], (0.88, 0.82, 0.7) if k % 2 == 0 else (0.82, 0.75, 0.62), 5)
        _arch = (0.25, 0.2, 0.18); poly(c, [(-18, y0 - 150), (-18, y0 - 200), (18, y0 - 200), (18, y0 - 150)], _arch, 3)
    poly(c, [(-70, -690), (70, -690), (70, -720), (-70, -720)], (0.6, 0.5, 0.4), 4)
    f = 1 + 0.12 * math.sin(t * 9)
    blob(c, [(-60, -720), (-40, -800 * f + 0), (0, -760 - 120 * f), (40, -810 * f), (60, -720)], (0.98, 0.55, 0.12), 4, 0.4)
    blob(c, [(-30, -722), (0, -790 * f), (30, -722)], (1, 0.9, 0.3), 0, 0.4)


EXTRA_THINGS.update({"seashells": _seashells, "big_shell": _big_shell, "helmet_shells": _helmet_shells, "ballista": _ballista, "lighthouse": _lighthouse})
LOOKS.update({
    "caligula": dict(outfit="toga", cloth="white", cloth2=(0.5, 0.15, 0.45), skin="fair", hair="short", haircol="brown", head="laurel", female=False),
    "legionary": dict(outfit="soldier", cloth=(0.75, 0.15, 0.15), skin="tan", hair="short", haircol="black", head="helmet", female=False),
    "legionary_2": dict(outfit="soldier", cloth=(0.75, 0.15, 0.15), skin="fair", hair="short", haircol="brown", head="helmet", female=False),
    "legionary_nohelm": dict(outfit="soldier", cloth=(0.75, 0.15, 0.15), skin="olive", hair="short_curly", haircol="black", female=False),
})

# ---- 31 Dec 2026 long: The Weirdest Habits of Peter the Great ----
def _wheelbarrow(c, t, lab):        # wooden wheelbarrow, wheel on the right; label "broken" = cracked, wheel off
    wood = (0.62, 0.42, 0.24); broke = lab == "broken"
    rot = 0.25 if broke else 0.0
    c.save(); c.rotate(rot)
    poly(c, [(-170, -150), (120, -150), (90, -40), (-140, -40)], wood, 5)
    for k in range(3): _line(c, [(-150 + k * 5, -115 + k * 30), (110 - k * 8, -115 + k * 30)], 3, shade(wood, .7))
    _line(c, [(-140, -60), (-300, -110)], 10, shade(wood, .8)); _line(c, [(-100, -45), (-270, -80)], 10, shade(wood, .8))
    _line(c, [(-120, -40), (-130, 0)], 9, shade(wood, .8))
    if broke: _line(c, [(-40, -150), (-10, -100), (-50, -70), (-20, -40)], 5)
    c.restore()
    wx, wy = (150, -20) if broke else (130, -45)
    ellipse(c, wx, wy, 45, 45, (0.4, 0.28, 0.16), 5)
    ellipse(c, wx, wy, 10, 10, (0.2, 0.2, 0.2), 3)
    for a in range(6): _line(c, [(wx, wy), (wx + 40 * math.cos(a + t * (0 if broke else 3)), wy + 40 * math.sin(a + t * (0 if broke else 3)))], 3)


def _peter_cabin(c, t, lab):        # small log cabin painted like brick (red lines on white), Dutch-style steep roof; label "stone" = inside a stone pavilion
    if lab == "stone":
        poly(c, [(-420, 0), (-420, -520), (420, -520), (420, 0)], (0.78, 0.76, 0.72), 6)
        for j in range(1, 9): _line(c, [(-418, -j * 58), (418, -j * 58)], 3, (0.6, 0.58, 0.55))
        poly(c, [(-460, -520), (0, -640), (460, -520)], (0.55, 0.55, 0.6), 6)
        poly(c, [(-330, -20), (-330, -470), (330, -470), (330, -20)], (0.82, 0.9, 0.95), 5)
        c.save(); c.translate(0, -22); c.scale(0.95, 0.95); _peter_cabin(c, t, None); c.restore()
        c.set_source_rgba(1, 1, 1, .25); c.rectangle(-320, -460, 60, 430); c.fill()
        return
    w = 260
    poly(c, [(-w, 0), (-w, -230), (w, -230), (w, 0)], (0.96, 0.93, 0.88), 5)
    c.set_source_rgb(0.8, 0.2, 0.15); c.set_line_width(4)
    for j in range(1, 8):
        y = -j * 28; c.new_path(); c.move_to(-w + 3, y); c.line_to(w - 3, y); c.stroke()
        for i in range(-5, 6):
            x = i * 48 + (24 if j % 2 else 0)
            if -w < x < w: c.new_path(); c.move_to(x, y); c.line_to(x, y + 28); c.stroke()
    poly(c, [(-w - 40, -230), (0, -430), (w + 40, -230)], (0.45, 0.3, 0.2), 5)
    poly(c, [(-30, 0), (-30, -130), (30, -130), (30, 0)], (0.5, 0.33, 0.2), 4)
    for sx in (-1, 1):
        poly(c, [(sx * 150 - 45, -110), (sx * 150 + 45, -110), (sx * 150 + 45, -180), (sx * 150 - 45, -180)], (0.55, 0.7, 0.82), 4)
        _line(c, [(sx * 150, -110), (sx * 150, -180)], 3)


def _eagle_cup(c, t, lab):          # huge gold goblet with an eagle on the lid (the "Great Eagle" penalty cup)
    poly(c, [(-130, -420), (130, -420), (95, -190), (-95, -190)], GOLD, 6)
    poly(c, [(-20, -190), (20, -190), (25, -60), (-25, -60)], shade(GOLD, .85), 5)
    blob(c, [(-110, 0), (-90, -70), (90, -70), (110, 0)], shade(GOLD, .8), 5, 0.3)
    c.set_source_rgba(0.6, 0.15, 0.2, .9); c.new_path(); c.arc(0, -420, 120, 3.14, 6.28); c.fill()
    blob(c, [(-70, -425), (-30, -470), (30, -470), (70, -425)], shade(GOLD, .9), 4, 0.4)
    for sx in (-1, 1): blob(c, [(0, -470), (sx * 60, -560), (sx * 110, -520), (sx * 40, -480)], (0.35, 0.3, 0.25), 4, 0.4)
    ellipse(c, 0, -500, 24, 28, (0.35, 0.3, 0.25), 4); poly(c, [(18, -505), (45, -495), (18, -488)], (0.95, 0.75, 0.2), 3)


def _specimen_jar(c, t, lab):       # tall glass jar of greenish alcohol with something odd floating; label sheep = two-headed sheep, rooster, tooth
    poly(c, [(-95, 0), (-95, -330), (95, -330), (95, 0)], (0.72, 0.86, 0.62), 5)
    poly(c, [(-105, -330), (105, -330), (105, -370), (-105, -370)], (0.55, 0.4, 0.28), 5)
    bob = 8 * math.sin(t * 1.5)
    if lab == "rooster":
        ellipse(c, 0, -150 + bob, 55, 45, (0.95, 0.9, 0.8), 4); ellipse(c, 40, -210 + bob, 22, 22, (0.95, 0.9, 0.8), 4)
        poly(c, [(35, -232 + bob), (45, -255 + bob), (55, -230 + bob)], (0.85, 0.15, 0.15), 3)
        for k in range(4): _line(c, [(-30 + k * 20, -110 + bob), (-35 + k * 22, -50 + bob)], 4, (0.9, 0.6, 0.2))
    elif lab == "tooth":
        blob(c, [(-45, -210 + bob), (45, -210 + bob), (35, -140 + bob), (15, -100 + bob), (0, -140 + bob), (-15, -100 + bob), (-35, -140 + bob)], (0.98, 0.97, 0.92), 4, 0.4)
    else:   # two-headed sheep (cute, woolly)
        for k in range(7): ellipse(c, -40 + (k % 4) * 27, -140 - (k // 4) * 30 + bob, 28, 26, (0.97, 0.97, 0.95), 3)
        for sx in (-1, 1): ellipse(c, sx * 55, -215 + bob, 22, 26, (0.3, 0.28, 0.28), 3); ellipse(c, sx * 58, -220 + bob, 4, 4, (1, 1, 1), 0)
    c.set_source_rgba(1, 1, 1, .35); c.rectangle(-80, -320, 18, 300); c.fill()


def _bg_shipyard(c, W, H, rnd, t):  # Dutch shipyard: grey-blue sky, windmill, a ship's ribs on the slipway, timber
    _vgrad(c, W, 0, H * .62, (0.55, 0.7, 0.88), (0.88, 0.9, 0.88))
    mx = W * .85; poly(c, [(mx - W * .03, H * .62), (mx - W * .02, H * .3), (mx + W * .02, H * .3), (mx + W * .03, H * .62)], (0.55, 0.42, 0.3), 4)
    for k in range(4):
        a = t * .6 + k * 1.57; _line(c, [(mx, H * .3), (mx + math.cos(a) * W * .08, H * .3 + math.sin(a) * W * .08)], 10, (0.9, 0.88, 0.8))
    cx, cy = W * .38, H * .62
    poly(c, [(cx - W * .3, cy - H * .04), (cx + W * .3, cy - H * .04), (cx + W * .3, cy), (cx - W * .3, cy)], (0.5, 0.36, 0.22), 4)
    for k in range(9):
        x = cx - W * .26 + k * W * .065; hh = H * (.22 - abs(k - 4) * .02)
        c.set_source_rgb(0.45, 0.3, 0.18); c.set_line_width(14); c.new_path(); c.move_to(x - W * .02, cy - H * .04 - hh); c.curve_to(x - W * .02, cy - H * .04, x + W * .02, cy - H * .04, x + W * .02, cy - H * .04 - hh); c.stroke()
    _floor(c, W, H, H * .62, (0.62, 0.48, 0.3), "planks")


def _bg_kunstkamera(c, W, H, rnd, t):   # 1700s cabinet of curiosities: green walls, shelves of jars, arched window
    _vgrad(c, W, 0, H * .66, (0.42, 0.55, 0.45), (0.33, 0.45, 0.36))
    n = 3 if H > W else 5
    for k in range(n):
        x0 = W * (k + .1) / n; x1 = W * (k + .9) / n
        if k == n // 2: _arch_window(c, (x0 + x1) / 2, H * .1, W * .07, H * .38); continue
        poly(c, [(x0, H * .08), (x1, H * .08), (x1, H * .6), (x0, H * .6)], (0.45, 0.3, 0.18), 5)
        for j in range(3):
            y = H * (.25 + j * .17); _line(c, [(x0, y), (x1, y)], 8, (0.3, 0.2, 0.12))
            for i in range(3):
                jx = x0 + (x1 - x0) * (i + .5) / 3
                poly(c, [(jx - W * .018, y - 4), (jx - W * .018, y - H * .1), (jx + W * .018, y - H * .1), (jx + W * .018, y - 4)], (0.7, 0.85, 0.6), 3)
    _floor(c, W, H, H * .66, (0.55, 0.38, 0.25), "planks")


EXTRA_THINGS.update({"wheelbarrow": _wheelbarrow, "peter_cabin": _peter_cabin, "eagle_cup": _eagle_cup, "specimen_jar": _specimen_jar})
def _bg_neva(c, W, H, rnd, t):     # Neva riverbank: sky, far green bank, river band, muddy-grass bank in front
    _vgrad(c, W, 0, H * .36, (0.5, 0.72, 0.92), (0.88, 0.9, 0.86))
    c.set_source_rgb(0.42, 0.6, 0.35); c.rectangle(0, H * .33, W, H * .06); c.fill()
    for k in range(12): ellipse(c, W * k / 11, H * .34, W * .045, H * .035, (0.3, 0.5, 0.28), 3)
    _vgrad(c, W, H * .38, H * .56, (0.4, 0.62, 0.82), (0.3, 0.5, 0.72))
    c.set_source_rgba(1, 1, 1, .45); c.set_line_width(4)
    for k in range(10): x = rnd.uniform(0, W); y = rnd.uniform(H * .41, H * .54); c.new_path(); c.move_to(x + math.sin(t + k) * 20, y); c.line_to(x + 60 + math.sin(t + k) * 20, y); c.stroke()
    _vgrad(c, W, H * .56, H, (0.5, 0.62, 0.32), (0.42, 0.5, 0.26))
    c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.move_to(0, H * .56); c.line_to(W, H * .56); c.stroke()
    for k in range(40): x = rnd.uniform(0, W); y = rnd.uniform(H * .6, H); _line(c, [(x, y), (x + 6, y - 16)], 3, (0.3, 0.42, 0.2))


EXTRA_BGS.update({"shipyard": _bg_shipyard, "kunstkamera": _bg_kunstkamera, "neva": _bg_neva})
LOOKS.update({
    "peter_tsar": dict(outfit="victorian", cloth=(0.15, 0.4, 0.25), cloth2="white", skin="fair", hair="short_curly", haircol="brown", female=False),
    "peter_worker": dict(outfit="peasant", cloth=(0.75, 0.2, 0.18), cloth2="brown", skin="fair", hair="short_curly", haircol="brown", head="cap", headcloth=(0.3, 0.3, 0.35), female=False),
    "peter_old": dict(outfit="victorian", cloth=(0.15, 0.4, 0.25), cloth2="white", skin="fair", hair="short_curly", haircol=(0.35, 0.33, 0.32), female=False),
    "witsen": dict(outfit="victorian", cloth="black", cloth2="white", skin="light", hair="periwig", haircol="brown", female=False),
    "evelyn": dict(outfit="victorian", cloth=(0.35, 0.25, 0.2), cloth2="white", skin="light", hair="periwig", haircol="grey", female=False),
    "strickland": dict(outfit="peasant", cloth=(0.45, 0.5, 0.35), cloth2="brown", skin="light", hair="short", haircol="brown", female=False),
    "wren": dict(outfit="victorian", cloth="navy", cloth2="white", skin="light", hair="periwig", haircol="white", female=False),
    "swede_soldier": dict(outfit="soldier", cloth=(0.2, 0.3, 0.65), skin="fair", hair="short", haircol="blonde", head="cocked_hat", female=False),
    "russian_noble": dict(outfit="victorian", cloth="maroon", cloth2="white", skin="fair", hair="periwig", haircol="brown", female=False),
    "russian_lady": dict(outfit="gown", cloth=(0.55, 0.75, 0.9), cloth2="cream", skin="light", hair="bun", haircol="brown", jewel="pearls", female=True),
    "russian_bishop": dict(outfit="robe", cloth="black", skin="fair", hair="long", haircol="grey", beard="grey", female=False),
    "messenger": dict(outfit="tunic", cloth=(0.8, 0.5, 0.15), cloth2="brown", skin="fair", hair="short", haircol="black", head="cap", headcloth=(0.2, 0.3, 0.6), female=False),
    "bourgeois": dict(outfit="victorian", cloth=(0.6, 0.35, 0.2), cloth2="white", skin="fair", hair="short", haircol="black", female=False),
    "ruysch": dict(outfit="robe", cloth="black", skin="light", hair="periwig", haircol="white", female=False),
    "workman_ru": dict(outfit="peasant", cloth=(0.6, 0.55, 0.45), cloth2="brown", skin="fair", hair="short", haircol="blonde", beard="blonde", female=False),
})


# ---- 31 Dec 2026 Shorts: Empress Anna's Ice Palace (1740) ----
ICE = (0.72, 0.88, 0.97); ICE2 = (0.55, 0.76, 0.92)


def _ice_shine(c, x0, y0, x1, y1):
    c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(7); c.new_path(); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()


def _ice_palace_bld(c, W, H, base, w, h):      # the ice palace facade: blocks, windows, balustrade, statues
    x0 = W / 2 - w / 2
    poly(c, [(x0, base), (x0 + w, base), (x0 + w, base - h), (x0, base - h)], ICE, 6)
    for j in range(1, 6):
        y = base - h * j / 6; c.set_source_rgba(0.4, 0.6, 0.8, .6); c.set_line_width(3); c.new_path(); c.move_to(x0, y); c.line_to(x0 + w, y); c.stroke()
    poly(c, [(x0 - w * .04, base - h), (x0 + w * 1.04, base - h), (x0 + w * 1.04, base - h * 1.07), (x0 - w * .04, base - h * 1.07)], ICE2, 5)
    for k in range(9): ellipse(c, x0 + w * (k + .5) / 9, base - h * 1.12, w * .018, h * .05, ICE, 3)
    for k in range(5):
        wx = x0 + w * (k + .5) / 5
        poly(c, [(wx - w * .045, base - h * .2), (wx + w * .045, base - h * .2), (wx + w * .045, base - h * .62), (wx - w * .045, base - h * .62)], (0.35, 0.55, 0.78), 4)
        if k == 2: poly(c, [(wx - w * .06, base), (wx + w * .06, base), (wx + w * .06, base - h * .45), (wx - w * .06, base - h * .45)], (0.3, 0.5, 0.72), 5)
    _ice_shine(c, x0 + w * .05, base - h * .9, x0 + w * .2, base - h * .7)
    _ice_shine(c, x0 + w * .7, base - h * .8, x0 + w * .85, base - h * .6)


def _bg_ice_palace(c, W, H, rnd, t):       # winter night: dark blue sky, stars, ice palace, frozen Neva, snowy ground
    _vgrad(c, W, 0, H * .6, (0.12, 0.18, 0.38), (0.38, 0.5, 0.72))
    for k in range(40): ellipse(c, rnd.uniform(0, W), rnd.uniform(0, H * .3), 3, 3, (1, 1, 0.9), 0, stroke=False)
    poly(c, [(0, H * .48), (W * .1, H * .44), (W * .9, H * .44), (W, H * .48), (W, H * .6), (0, H * .6)], (0.6, 0.72, 0.85), 4)
    _ice_palace_bld(c, W, H, H * .58, W * (0.8 if H > W else 0.5), H * (0.2 if H > W else 0.36))
    _vgrad(c, W, H * .58, H, (0.9, 0.94, 1.0), (0.78, 0.86, 0.95))
    c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.move_to(0, H * .58); c.line_to(W, H * .58); c.stroke()
    c.set_source_rgba(1, 1, 1, .85)
    for k in range(60):
        x = (rnd.uniform(0, W) + t * 25) % W; y = (rnd.uniform(0, H) + t * rnd.uniform(40, 90)) % H
        c.new_path(); c.arc(x, y, rnd.uniform(3, 7), 0, 6.3); c.fill()


def _bg_ice_room(c, W, H, rnd, t):         # inside the ice palace: translucent blue block walls, ice floor
    _vgrad(c, W, 0, H * .66, (0.62, 0.8, 0.94), (0.5, 0.7, 0.88))
    bw, bh = W / 6, H * .07
    for j in range(10):
        y = j * bh
        if y > H * .66: break
        off = (j % 2) * bw / 2
        for k in range(-1, 8):
            x = k * bw + off; c.set_source_rgba(0.35, 0.55, 0.78, .55); c.set_line_width(3); c.rectangle(x, y, bw, bh); c.stroke()
    _arch_window(c, W * .5, H * .1, W * .12, H * .3, glass=(0.82, 0.92, 1.0))
    for k in range(5): _ice_shine(c, W * (.08 + k * .2), H * .15, W * (.14 + k * .2), H * .05)
    _vgrad(c, W, H * .66, H, (0.8, 0.9, 0.98), (0.68, 0.82, 0.94))
    c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.move_to(0, H * .66); c.line_to(W, H * .66); c.stroke()
    for k in range(8): _ice_shine(c, rnd.uniform(0, W), rnd.uniform(H * .7, H), rnd.uniform(0, W), rnd.uniform(H * .7, H))


def _ice_bed(c, t, lab):                   # bed carved from ice, ice pillows, ice curtains
    poly(c, [(-260, 0), (-240, 0), (-240, -120), (-260, -120)], ICE2, 5); poly(c, [(240, 0), (260, 0), (260, -120), (240, -120)], ICE2, 5)
    poly(c, [(-280, -110), (280, -110), (280, -190), (-280, -190)], ICE, 6)
    poly(c, [(-280, -190), (-250, -190), (-250, -480), (-280, -480)], ICE2, 5)
    blob(c, [(-250, -470), (-120, -500), (0, -470), (-60, -300), (-200, -260), (-250, -300)], (0.8, 0.92, 1.0), 4, .4)
    for px in (-170, -60): poly(c, [(px - 50, -190), (px + 50, -190), (px + 45, -235), (px - 45, -235)], (0.86, 0.95, 1.0), 4)
    _ice_shine(c, -200, -170, -120, -130); _ice_shine(c, 100, -175, 200, -130)


def _ice_elephant(c, t, lab):              # life-size elephant of ice, water spraying from its trunk
    for lx in (-110, -50, 50, 110): poly(c, [(lx - 30, -150), (lx + 30, -150), (lx + 28, 0), (lx - 28, 0)], ICE2, 5)
    blob(c, [(-190, -180), (-160, -320), (0, -370), (150, -320), (180, -190), (110, -120), (-120, -120)], ICE, 6, 0.45)
    limb(c, [(250, -290), (320, -260), (350, -330), (370, -420)], [80, 62, 46, 36], ICE)
    ellipse(c, 205, -320, 95, 90, ICE, 6); blob(c, [(130, -390), (60, -370), (50, -260), (110, -210), (165, -260)], ICE2, 6)
    ellipse(c, 232, -345, 10, 12, (0.2, 0.35, 0.55), 0, stroke=False)
    _ice_shine(c, -120, -320, -40, -350); _ice_shine(c, 180, -380, 230, -390)
    c.set_source_rgba(0.6, 0.85, 1.0, .9)
    for k in range(14):
        ph = (t * 1.3 + k / 14) % 1; a = -1.3 + k * .07
        x = 370 + math.cos(a) * 260 * ph; y = -430 - math.sin(-a) * 260 * ph + 500 * ph * ph
        c.new_path(); c.arc(x, y, 10 - 5 * ph, 0, 6.3); c.fill()
    if lab == "cage":                      # cage on its back with the couple inside
        poly(c, [(-130, -360), (110, -360), (110, -560), (-130, -560)], None, 0) if False else None
        c.set_source_rgb(*INK); c.set_line_width(7)
        for k in range(7): x = -130 + k * 40; c.new_path(); c.move_to(x, -365); c.line_to(x, -560); c.stroke()
        c.new_path(); c.move_to(-140, -560); c.line_to(120, -560); c.move_to(-140, -365); c.line_to(120, -365); c.stroke()


def _cage_top(c, t, lab):                  # cage strapped on an elephant: draw at the elephant's back
    c.set_source_rgb(0.55, 0.38, 0.2); c.set_line_width(9)
    for k in range(7): x = -150 + k * 50; c.new_path(); c.move_to(x, 0); c.line_to(x, -260); c.stroke()
    c.set_line_width(12); c.new_path(); c.move_to(-165, 0); c.line_to(165, 0); c.move_to(-165, -260); c.line_to(165, -260); c.stroke()
    poly(c, [(-180, -260), (180, -260), (0, -330)], (0.8, 0.2, 0.2), 5)


def _ice_fireplace(c, t, lab):             # fireplace of ice with ice logs
    poly(c, [(-200, 0), (200, 0), (200, -320), (-200, -320)], ICE, 6)
    poly(c, [(-220, -320), (220, -320), (220, -360), (-220, -360)], ICE2, 5)
    poly(c, [(-130, 0), (130, 0), (130, -210), (-130, -210)], (0.35, 0.55, 0.78), 5)
    for k, (lx, ly) in enumerate(((-60, -25), (60, -25), (0, -70))):
        ellipse(c, lx, ly, 70, 22, (0.82, 0.94, 1.0), 4); ellipse(c, lx + 62, ly, 12, 18, (0.65, 0.85, 0.98), 3)
    _ice_shine(c, -170, -290, -110, -250)


def _ice_cupboard(c, t, lab):              # ice cupboard with ice glasses and plates
    poly(c, [(-180, 0), (180, 0), (180, -420), (-180, -420)], ICE, 6)
    for j in range(3):
        y = -110 - j * 110; _line(c, [(-170, y), (170, y)], 6, ICE2)
        for k in range(4):
            x = -120 + k * 80
            if j == 1: ellipse(c, x, y - 40, 32, 32, (0.88, 0.96, 1.0), 4)
            else: poly(c, [(x - 18, y - 80), (x + 18, y - 80), (x + 6, y - 35), (x + 6, y), (x - 6, y), (x - 6, y - 35)], (0.88, 0.96, 1.0), 3)
    _ice_shine(c, -150, -400, -100, -330)


def _ice_block(c, t, lab):                 # one big block of river ice
    poly(c, [(-120, 0), (120, 0), (140, -150), (-100, -160)], ICE, 6); poly(c, [(-100, -160), (140, -150), (110, -190), (-130, -195)], (0.85, 0.95, 1.0), 5)
    _ice_shine(c, -80, -120, -20, -60)


def _sheepskin(c, t, lab):                 # warm sheepskin coat
    blob(c, [(-150, 0), (-170, -260), (-90, -380), (0, -350), (90, -380), (170, -260), (150, 0)], (0.85, 0.72, 0.52), 6, .4)
    for k in range(14): ellipse(c, -120 + (k % 5) * 60, -60 - (k // 5) * 90, 26, 20, (0.95, 0.9, 0.8), 3)
    _line(c, [(0, -350), (0, 0)], 6)


def _pearl_necklace(c, t, lab):            # string of pearls
    for k in range(17):
        a = math.pi * (0.1 + 0.8 * k / 16); ellipse(c, math.cos(a) * 140, -math.sin(a) * -120 - 140, 18, 18, (0.97, 0.95, 0.9), 3)
    c.set_source_rgba(1, 1, 1, .8); c.new_path(); c.arc(-60, -60, 6, 0, 6.3); c.fill()


def _reindeer(c, t, lab):                  # reindeer pulling a sledge
    for lx in (-80, -40, 50, 90): poly(c, [(lx - 10, -140), (lx + 10, -140), (lx + 9, 0), (lx - 9, 0)], (0.5, 0.36, 0.24), 4)
    ellipse(c, 0, -170, 120, 55, (0.6, 0.45, 0.3), 5)
    limb(c, [(100, -190), (140, -260)], [40, 34], (0.6, 0.45, 0.3)); ellipse(c, 165, -275, 45, 30, (0.6, 0.45, 0.3), 5)
    ellipse(c, 182, -285, 6, 6, INK, 0, stroke=False)
    for sx in (-1, 1): _line(c, [(140, -300), (120 + sx * 30, -380), (100 + sx * 60, -420)], 8, (0.45, 0.32, 0.2)); _line(c, [(125 + sx * 20, -350), (160 + sx * 30, -380)], 6, (0.45, 0.32, 0.2))
    poly(c, [(-330, -20), (-130, -20), (-110, -80), (-330, -80)], (0.7, 0.2, 0.2), 5); _line(c, [(-110, -60), (-60, -150)], 4)


def _goat(c, t, lab):
    for lx in (-60, -30, 40, 70): poly(c, [(lx - 8, -100), (lx + 8, -100), (lx + 7, 0), (lx - 7, 0)], (0.85, 0.82, 0.76), 4)
    ellipse(c, 0, -125, 95, 45, (0.93, 0.9, 0.84), 5); ellipse(c, 105, -175, 38, 30, (0.93, 0.9, 0.84), 5)
    _line(c, [(95, -200), (70, -240), (45, -240)], 7, (0.55, 0.45, 0.35)); ellipse(c, 118, -180, 5, 5, INK, 0, stroke=False)
    poly(c, [(110, -150), (120, -120), (100, -125)], (0.85, 0.82, 0.76), 3)


def _h_jester(c, cx, cy, r, lw, cloth):     # jester's cap with two bells
    for sx, cc in ((-1, (0.85, 0.2, 0.2)), (1, (0.95, 0.78, 0.15))):
        blob(c, [(cx, cy - r * 1.0), (cx + sx * r * 0.9, cy - r * 0.6), (cx + sx * r * 1.6, cy - r * 1.6), (cx + sx * r * 0.6, cy - r * 1.4)], cc, lw, .4)
        ellipse(c, cx + sx * r * 1.62, cy - r * 1.62, r * .16, r * .16, (0.98, 0.85, 0.2), lw * .6)
    poly(c, [(cx - r * 1.0, cy - r * 0.45), (cx + r * 1.0, cy - r * 0.45), (cx + r * 0.9, cy - r * 0.8), (cx - r * 0.9, cy - r * 0.8)], (0.25, 0.45, 0.8), lw)


EXTRA_HEADS["jester"] = _h_jester
EXTRA_BGS.update({"ice_palace": _bg_ice_palace, "ice_room": _bg_ice_room})
EXTRA_THINGS.update({"ice_bed": _ice_bed, "ice_elephant": _ice_elephant, "cage_top": _cage_top, "ice_fireplace": _ice_fireplace,
                     "ice_cupboard": _ice_cupboard, "ice_block": _ice_block, "sheepskin": _sheepskin, "pearl_necklace": _pearl_necklace,
                     "reindeer": _reindeer, "goat": _goat})
LOOKS.update({
    "empress_anna": dict(outfit="gown", cloth=(0.55, 0.12, 0.2), cloth2="gold", skin="light", hair="bun", haircol="black", head="crown", jewel="pearls", female=True),
    "golitsyn": dict(outfit="tunic", cloth=(0.85, 0.2, 0.2), cloth2=(0.95, 0.78, 0.15), skin="fair", hair="short", haircol="grey", head="jester", female=False),
    "avdotya": dict(outfit="peasant", cloth=(0.3, 0.5, 0.75), cloth2="cream", skin="tan", hair="braids", haircol="black", jewel="pearls", female=True),
    "avdotya_plain": dict(outfit="peasant", cloth=(0.3, 0.5, 0.75), cloth2="cream", skin="tan", hair="braids", haircol="black", female=True),
    "ru_guard": dict(outfit="victorian", cloth=(0.15, 0.4, 0.25), cloth2="white", skin="fair", hair="short", haircol="brown", head="cocked_hat", female=False),
    "ru_worker": dict(outfit="peasant", cloth=(0.5, 0.35, 0.25), cloth2="brown", skin="fair", hair="short", haircol="blonde", beard="blonde", head="cap", headcloth=(0.3, 0.3, 0.35), female=False),
})


# ---- 31 Dec 2026 Shorts: Deir el-Medina absence register (EA 5634) ----
def _ostracon(c, t, lab):                  # limestone flake with hieratic columns; red notes above black dates; label "case" = in a museum case
    blob(c, [(-230, -20), (-250, -250), (-170, -400), (40, -430), (220, -360), (250, -120), (190, 0)], (0.93, 0.88, 0.76), 6, .35)
    rr = random.Random(5)
    for col_ in range(6):
        x = -170 + col_ * 65
        for k in range(9):
            y = -360 + k * 36
            if y > -50: break
            red = k % 3 == 0
            c.set_source_rgb(*((0.78, 0.15, 0.1) if red else (0.15, 0.12, 0.1))); c.set_line_width(5)
            c.new_path(); c.move_to(x + rr.uniform(-6, 6), y); c.curve_to(x + 20, y - 10, x + 25, y + 10, x + 40 + rr.uniform(-8, 8), y + 4); c.stroke()
    if lab == "case":
        c.set_source_rgba(0.75, 0.9, 1.0, .25); c.rectangle(-300, -480, 600, 480); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(6); c.rectangle(-300, -480, 600, 480); c.stroke()
        poly(c, [(-330, 0), (330, 0), (330, 60), (-330, 60)], (0.35, 0.25, 0.2), 5)
        _line(c, [(-260, -450), (-200, -380)], 8, (1, 1, 1))


def _scorpion(c, t, lab):                  # cartoon scorpion with a curled tail
    col_ = (0.75, 0.45, 0.15)
    for sx in (-1, 1):
        for k in range(3): _line(c, [(sx * 40, -30 - k * 18), (sx * 90, -10 - k * 22), (sx * 110, 0 - k * 10)], 7, shade(col_, .8))
        limb(c, [(sx * 30, -80), (sx * 90, -120), (sx * 130, -150)], [22, 18, 16], col_)
        blob(c, [(sx * 120, -150), (sx * 170, -190), (sx * 175, -150), (sx * 150, -135)], col_, 4, .4)
    ellipse(c, 0, -50, 50, 70, col_, 5)
    wig = math.sin(t * 5) * 8
    limb(c, [(0, 10), (10, 60), (70, 75), (120, 20), (125 + wig, -70)], [34, 30, 26, 22, 18], col_)
    poly(c, [(115 + wig, -70), (128 + wig, -115), (140 + wig, -68)], (0.3, 0.15, 0.08), 4)
    for sx in (-14, 14): ellipse(c, sx, -95, 7, 7, INK, 0, stroke=False)


def _sore_eye(c, t, lab):                  # big red, watering eye
    blob(c, [(-220, -150), (-100, -250), (100, -250), (220, -150), (100, -50), (-100, -50)], (0.98, 0.85, 0.82), 6, .45)
    for k in range(6):
        a = k * 1.05; c.set_source_rgb(0.85, 0.2, 0.2); c.set_line_width(4); c.new_path(); c.move_to(math.cos(a) * 190, -150 + math.sin(a) * 70); c.line_to(math.cos(a) * 110, -150 + math.sin(a) * 50); c.stroke()
    ellipse(c, 0, -150, 75, 75, (0.45, 0.3, 0.15), 5); ellipse(c, 0, -150, 35, 35, INK, 0, stroke=False); ellipse(c, -20, -170, 12, 12, (1, 1, 1), 0, stroke=False)
    ph = (t * .8) % 1; blob(c, [(200, -130 + ph * 160), (215, -100 + ph * 160), (200, -85 + ph * 160), (185, -100 + ph * 160)], (0.6, 0.85, 1.0), 3, .5)


def _bg_valley_kings(c, W, H, rnd, t):     # Valley of the Kings: hot sky, golden cliffs, tomb doorway cut in the rock
    _vgrad(c, W, 0, H * .5, (0.98, 0.78, 0.45), (1.0, 0.9, 0.7))
    blob(c, [(-50, H * .62), (-30, H * .3), (W * .2, H * .22), (W * .4, H * .3), (W * .6, H * .2), (W * .85, H * .28), (W + 50, H * .25), (W + 50, H * .62)], (0.85, 0.62, 0.35), 6, .35)
    for k in range(8): _line(c, [(W * k / 7, H * .3), (W * k / 7 + 30, H * .55)], 4, (0.7, 0.48, 0.25))
    poly(c, [(W * .42, H * .62), (W * .58, H * .62), (W * .58, H * .44), (W * .42, H * .44)], (0.2, 0.13, 0.08), 6)
    poly(c, [(W * .4, H * .44), (W * .6, H * .44), (W * .6, H * .41), (W * .4, H * .41)], (0.8, 0.58, 0.32), 5)
    _vgrad(c, W, H * .62, H, (0.92, 0.78, 0.52), (0.85, 0.7, 0.45))
    c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.move_to(0, H * .62); c.line_to(W, H * .62); c.stroke()
    for k in range(25): ellipse(c, rnd.uniform(0, W), rnd.uniform(H * .66, H), rnd.uniform(8, 20), rnd.uniform(5, 10), (0.78, 0.62, 0.4), 3)


def _bg_egypt_village(c, W, H, rnd, t):    # Deir el-Medina: walled village street of mud-brick houses
    _vgrad(c, W, 0, H * .45, (0.55, 0.78, 0.95), (0.95, 0.88, 0.7))
    blob(c, [(-50, H * .4), (W * .3, H * .3), (W * .7, H * .33), (W + 50, H * .28), (W + 50, H * .45), (-50, H * .45)], (0.85, 0.62, 0.35), 5, .4)
    n = 3 if H > W else 5
    for k in range(n):
        x0 = W * k / n + 6; x1 = W * (k + 1) / n - 6; top = H * (.36 + (k % 2) * .03)
        poly(c, [(x0, H * .62), (x1, H * .62), (x1, top), (x0, top)], (0.88, 0.75, 0.55) if k % 2 else (0.92, 0.82, 0.62), 5)
        poly(c, [((x0 + x1) / 2 - W * .04, H * .62), ((x0 + x1) / 2 + W * .04, H * .62), ((x0 + x1) / 2 + W * .04, H * .5), ((x0 + x1) / 2 - W * .04, H * .5)], (0.45, 0.3, 0.18), 5)
        poly(c, [(x0 + W * .03, top + H * .04), (x0 + W * .08, top + H * .04), (x0 + W * .08, top + H * .07), (x0 + W * .03, top + H * .07)], (0.3, 0.2, 0.12), 4)
    _vgrad(c, W, H * .62, H, (0.9, 0.78, 0.55), (0.82, 0.68, 0.45))
    c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.move_to(0, H * .62); c.line_to(W, H * .62); c.stroke()


EXTRA_THINGS.update({"ostracon": _ostracon, "scorpion": _scorpion, "sore_eye": _sore_eye})
EXTRA_BGS.update({"valley_kings": _bg_valley_kings, "egypt_village": _bg_egypt_village})
LOOKS.update({
    "egypt_scribe": dict(outfit="egypt_kilt", cloth="white", skin="brown", hair="egypt_bob", haircol="black", female=False),
    "egypt_worker": dict(outfit="egypt_kilt", cloth=(0.92, 0.88, 0.78), skin="brown", hair="short", haircol="black", female=False),
    "egypt_worker2": dict(outfit="egypt_kilt", cloth=(0.92, 0.88, 0.78), skin="tan", hair="short_curly", haircol="black", female=False),
    "egypt_foreman": dict(outfit="egypt_kilt", cloth="white", skin="brown", hair="egypt_bob", haircol="black", jewel="collar", female=False),
})


# ---- 31 Dec 2026 Shorts: Lord Uxbridge's leg (Waterloo 1815) ----
def _willow(c, t, lab):                    # weeping willow tree
    poly(c, [(-35, 0), (35, 0), (25, -330), (-25, -330)], (0.45, 0.32, 0.2), 5)
    blob(c, [(-260, -120), (-280, -380), (-120, -560), (120, -560), (280, -380), (260, -120), (150, -220), (0, -180), (-150, -220)], (0.45, 0.65, 0.3), 6, .4)
    for k in range(14):
        x = -230 + k * 35; sw = math.sin(t * 1.5 + k) * 6
        _line(c, [(x, -400 + abs(k - 7) * 15), (x + sw, -150 + abs(k - 7) * 8)], 5, (0.32, 0.5, 0.22))


def _wood_chair(c, t, lab):                # plain wooden chair
    wd = (0.55, 0.36, 0.2)
    for lx in (-80, 80): poly(c, [(lx - 10, 0), (lx + 10, 0), (lx + 10, -170), (lx - 10, -170)], wd, 4)
    poly(c, [(-100, -170), (100, -170), (100, -200), (-100, -200)], wd, 5)
    for lx in (-80, 80): poly(c, [(lx - 10, -200), (lx + 10, -200), (lx + 10, -420), (lx - 10, -420)], wd, 4)
    for y in (-300, -400): poly(c, [(-90, y), (90, y), (90, y + 25), (-90, y + 25)], wd, 4)


def _furnace(c, t, lab):                   # cast-iron heating furnace with fire inside
    poly(c, [(-170, 0), (170, 0), (170, -380), (-170, -380)], (0.25, 0.25, 0.28), 6)
    poly(c, [(-40, -380), (40, -380), (40, -560), (-40, -560)], (0.3, 0.3, 0.33), 5)
    poly(c, [(-110, -60), (110, -60), (110, -250), (-110, -250)], (0.12, 0.08, 0.06), 5)
    for k in range(5):
        fx_ = -80 + k * 40; h = 90 + 40 * math.sin(t * 6 + k)
        blob(c, [(fx_ - 25, -70), (fx_, -70 - h), (fx_ + 25, -70)], (1.0, 0.55 + 0.1 * (k % 2), 0.1), 3, .5)
    for k in range(4): ellipse(c, -120 + k * 80, -320, 18, 18, (0.45, 0.45, 0.5), 3)


EXTRA_THINGS.update({"willow": _willow, "wood_chair": _wood_chair, "furnace": _furnace})
LOOKS.update({
    "uxbridge": dict(outfit="victorian", cloth=(0.15, 0.2, 0.5), cloth2="gold", skin="light", hair="short_curly", haircol="brown", female=False),
    "uxbridge_old": dict(outfit="victorian", cloth="navy", cloth2="white", skin="light", hair="short", haircol="white", female=False),
    "wellington": dict(outfit="victorian", cloth=(0.12, 0.12, 0.16), cloth2="white", skin="light", hair="short", haircol="grey", head="cocked_hat", female=False),
    "monsieur_paris": dict(outfit="victorian", cloth=(0.5, 0.35, 0.2), cloth2="white", skin="light", hair="receding", haircol="black", female=False),
    "madame_paris": dict(outfit="gown", cloth=(0.25, 0.25, 0.3), cloth2="white", skin="light", hair="bun", haircol="grey", female=True),
    "king_prussia": dict(outfit="victorian", cloth=(0.15, 0.15, 0.3), cloth2="gold", skin="light", hair="short", haircol="brown", head="crown", female=False),
    "army_surgeon": dict(outfit="victorian", cloth=(0.3, 0.3, 0.3), cloth2="white", skin="light", hair="short", haircol="brown", female=False),
})


# ---- 1 Jan 2027: The Weirdest Habits of Elizabeth I ----
def _virginals(c, t, lab):                 # Tudor virginals: box keyboard on a table stand, painted lid open
    wd = (0.5, 0.3, 0.16)
    for lx in (-200, 200): poly(c, [(lx - 12, 0), (lx + 12, 0), (lx + 10, -220), (lx - 10, -220)], wd, 4)
    poly(c, [(-260, -220), (260, -220), (260, -330), (-260, -330)], (0.62, 0.38, 0.2), 6)
    poly(c, [(-260, -330), (260, -330), (230, -560), (-230, -560)], (0.2, 0.42, 0.35), 6)
    poly(c, [(-215, -360), (215, -360), (195, -530), (-195, -530)], (0.85, 0.75, 0.5), 4)
    for k in range(3): blob(c, [(-150 + k * 140, -400), (-110 + k * 140, -480), (-70 + k * 140, -400)], (0.35, 0.55, 0.3), 3, .5)
    poly(c, [(-220, -300), (220, -300), (220, -255), (-220, -255)], (0.96, 0.94, 0.88), 4)
    for k in range(22):
        x = -210 + k * 20
        c.set_source_rgb(*INK); c.set_line_width(2); c.new_path(); c.move_to(x, -300); c.line_to(x, -255); c.stroke()
        if k % 7 not in (2, 6): poly(c, [(x + 6, -300), (x + 15, -300), (x + 15, -278), (x + 6, -278)], INK, 1)
    for k in range(3):   # floating music notes
        y = -620 - ((t * 60 + k * 70) % 200); x = -120 + k * 120 + math.sin(t * 2 + k) * 20
        ellipse(c, x, y, 14, 10, INK, 0, stroke=False); _line(c, [(x + 12, y), (x + 12, y - 45)], 4)


def _holly_bush(c, t, lab):                # actor dressed as a holly bush ("Deep Desire"), face peeking out
    blob(c, [(-170, 0), (-210, -200), (-150, -420), (0, -500), (150, -420), (210, -200), (170, 0)], (0.15, 0.42, 0.2), 6, .4)
    rnd = random.Random(7)
    for k in range(26):
        x = rnd.uniform(-160, 160); y = rnd.uniform(-460, -40)
        blob(c, [(x - 22, y), (x, y - 12), (x + 22, y), (x, y + 12)], (0.2, 0.55, 0.25), 2, .3)
        if k % 3 == 0: ellipse(c, x + 8, y + 8, 9, 9, (0.85, 0.12, 0.12), 2)
    ellipse(c, 0, -330, 55, 60, SKINS["fair"], 5)
    for sx in (-1, 1): ellipse(c, sx * 20, -340, 7, 9, INK, 0, stroke=False)
    c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.arc(0, -320, 22, 0.2, math.pi - 0.2); c.stroke()


def _mermaid(c, t, lab):                   # giant mermaid float on the lake with Triton riding it
    w = math.sin(t * 2) * 8
    c.set_source_rgba(0.3, 0.55, 0.8, 0.9); c.new_path(); c.rectangle(-420, -40, 840, 60); c.fill()
    blob(c, [(-380, -30 + w), (-200, -150 + w), (60, -170 + w), (250, -110 + w), (380, -60 + w), (250, -20), (-300, -10)], (0.25, 0.6, 0.55), 6, .4)
    for k in range(8): c.set_source_rgba(0.15, 0.4, 0.38, 0.7); c.new_path(); c.arc(-250 + k * 70, -60 + w, 22, math.pi, 2 * math.pi); c.set_line_width(4); c.stroke()
    blob(c, [(-380, -30 + w), (-470, -140 + w), (-430, -60 + w), (-480, 10 + w)], (0.25, 0.6, 0.55), 5, .4)
    poly(c, [(220, -110 + w), (300, -110 + w), (290, -260 + w), (230, -260 + w)], SKINS["fair"], 5)
    ellipse(c, 262, -300 + w, 45, 45, SKINS["fair"], 5); blob(c, [(215, -310 + w), (262, -360 + w), (310, -310 + w), (330, -200 + w), (200, -200 + w)], HAIRS["blonde"], 4, .4)
    ellipse(c, 262, -300 + w, 40, 40, SKINS["fair"], 0, stroke=False)
    for sx in (-1, 1): ellipse(c, 262 + sx * 14, -305 + w, 5, 6, INK, 0, stroke=False)
    # Triton with a trident on the back
    poly(c, [(-60, -160 + w), (0, -160 + w), (-5, -290 + w), (-55, -290 + w)], (0.4, 0.62, 0.75), 5)
    ellipse(c, -30, -325 + w, 38, 38, SKINS["tan"], 5); blob(c, [(-60, -310 + w), (-30, -270 + w), (0, -310 + w), (-30, -295 + w)], HAIRS["grey"], 3, .4)
    _line(c, [(10, -150 + w), (40, -420 + w)], 7, GOLD)
    for dx in (-18, 0, 18): _line(c, [(40 + dx, -420 + w), (40 + dx * 1.2, -460 + w)], 5, GOLD)


def _cushions(c, t, lab):                  # heap of embroidered floor cushions
    for (x, y, w, cc) in ((-150, -40, 130, (0.7, 0.15, 0.2)), (120, -40, 140, (0.2, 0.3, 0.6)), (-20, -100, 150, (0.85, 0.65, 0.2)), (-130, -150, 110, (0.4, 0.2, 0.45))):
        blob(c, [(x - w, y + 30), (x - w - 10, y - 30), (x, y - 50), (x + w + 10, y - 30), (x + w, y + 30), (x, y + 45)], cc, 5, .4)
        ellipse(c, x, y, 10, 10, GOLD, 2)


EXTRA_THINGS.update({"virginals": _virginals, "holly_bush": _holly_bush, "mermaid": _mermaid, "cushions": _cushions})
LOOKS.update({
    "elizabeth": dict(outfit="gown", cloth="white", cloth2="gold", skin="white", hair="short_curly", haircol="red", head="crown", jewel="ruff_pearls", female=True),
    "elizabeth_plain": dict(outfit="gown", cloth=(0.15, 0.12, 0.18), cloth2="gold", skin="white", hair="short_curly", haircol="red", jewel="ruff_pearls", female=True),
    "elizabeth_young": dict(outfit="gown", cloth=(0.55, 0.1, 0.15), cloth2="gold", skin="light", hair="long", haircol="red", head="french_hood", headcloth="black", jewel="pearls", female=True),
    "elizabeth_wigless": dict(outfit="gown", cloth=(0.95, 0.93, 0.88), cloth2="cream", skin="fair", hair="short", haircol="grey", female=True),
    "elizabeth_old": dict(outfit="gown", cloth=(0.15, 0.12, 0.18), cloth2="grey", skin="fair", hair="short", haircol="grey", jewel="pearls", female=True),
    "melville": dict(outfit="tunic", cloth=(0.18, 0.18, 0.22), cloth2="grey", skin="fair", hair="short", haircol="brown", head="tudor_cap", beard="brown", jewel="ruff", female=False),
    "aylmer": dict(outfit="robe", cloth="white", cloth2="black", skin="fair", hair="short", haircol="grey", beard="grey", head="plain_cap", headcloth="black", female=False),
    "fenotus": dict(outfit="robe", cloth=(0.2, 0.15, 0.3), skin="fair", hair="short", haircol="black", beard="black", head="plain_cap", headcloth="black", female=False),
    "oxford": dict(outfit="tunic", cloth=(0.3, 0.12, 0.35), cloth2="gold", skin="fair", hair="short_curly", haircol="brown", head="tudor_cap", jewel="ruff", female=False),
    "essex": dict(outfit="tunic", cloth=(0.85, 0.85, 0.82), cloth2="gold", skin="fair", hair="short", haircol="auburn", beard="auburn", jewel="ruff", female=False),
    "essex_muddy": dict(outfit="tunic", cloth=(0.45, 0.38, 0.28), cloth2="brown", skin="fair", hair="short", haircol="auburn", beard="auburn", head="wet_mud", female=False),
    "cecil": dict(outfit="robe", cloth="black", cloth2="black", skin="fair", hair="short", haircol="brown", beard="brown", head="tudor_cap", jewel="ruff", female=False),
    "dudley": dict(outfit="tunic", cloth=(0.15, 0.3, 0.5), cloth2="gold", skin="fair", hair="short", haircol="grey", beard="grey", head="tudor_cap", jewel="ruff", female=False),
    "egerton": dict(outfit="robe", cloth=(0.2, 0.2, 0.2), cloth2="black", skin="fair", hair="receding", haircol="grey", beard="grey", jewel="ruff", female=False),
    "hentzner": dict(outfit="tunic", cloth=(0.35, 0.3, 0.22), cloth2="brown", skin="fair", hair="short", haircol="blonde", head="plain_cap", female=False),
    "lady_in_waiting": dict(outfit="gown", cloth=(0.25, 0.3, 0.5), cloth2="cream", skin="light", hair="bun", haircol="brown", head="french_hood", headcloth="black", jewel="ruff", female=True),
    "lady_in_waiting_2": dict(outfit="gown", cloth=(0.45, 0.15, 0.2), cloth2="cream", skin="light", hair="bun", haircol="blonde", head="french_hood", headcloth="black", jewel="ruff", female=True),
    "mary_scots": dict(outfit="gown", cloth="black", cloth2="white", skin="light", hair="long_wavy", haircol="auburn", head="tiara", jewel="pearls", female=True),
    "jonson": dict(outfit="tunic", cloth=(0.3, 0.25, 0.2), cloth2="brown", skin="fair", hair="short", haircol="brown", beard="brown", female=False),
    "aubrey": dict(outfit="victorian", cloth=(0.25, 0.2, 0.15), cloth2="white", skin="fair", hair="short", haircol="brown", female=False),
})


def _portrait_queen(c, t, lab):            # framed royal portrait of Elizabeth: label "young" (Mask of Youth) or "old" (wrinkled, grey)
    poly(c, [(-230, 0), (230, 0), (230, -600), (-230, -600)], GOLD, 8)
    poly(c, [(-195, -35), (195, -35), (195, -565), (-195, -565)], (0.12, 0.14, 0.2), 6)
    c.save(); c.rectangle(-195, -565, 390, 530); c.clip()
    look = "elizabeth" if lab != "old" else "elizabeth_old"
    person(c, 0, 170, 1.12, look=look, emo="smug" if lab != "old" else "sad", pose="stand", t=0.4)
    if lab == "old":
        for k in range(3): _line(c, [(-48 + k * 6, -390 + k * 14), (-28 + k * 6, -388 + k * 14)], 2.5)
    c.restore()
    for (x, y) in ((-215, -20), (215, -20), (-215, -580), (215, -580)): ellipse(c, x, y, 14, 14, (1, 0.9, 0.4), 3)


EXTRA_THINGS["portrait_queen"] = _portrait_queen


# ================================================================== added 1 Jan 2027 Shorts: Darwin ate his rhea, Coolidge's raccoon, Great Wall sticky rice
def _rhea(c, t, lab):                    # small grey-brown rhea (ostrich cousin); label "stuffed" = museum specimen on a plinth, "parts" = rescued head/legs/wing on a plate
    if lab == "parts":
        ellipse(c, 0, -30, 250, 50, (0.95, 0.95, 0.92), 6)
        for lx in (-120, -60): _line(c, [(lx, -40), (lx + 40, -150), (lx + 20, -170)], 16, (0.85, 0.68, 0.45))
        blob(c, [(10, -45), (60, -150), (180, -160), (210, -60)], (0.55, 0.5, 0.46), 6, 0.5)
        for k in range(4): _line(c, [(80 + k * 30, -70), (95 + k * 30, -140)], 4, (0.4, 0.36, 0.33))
        limb(c, [(-180, -50), (-200, -120)], [26, 24], (0.62, 0.56, 0.5)); ellipse(c, -200, -140, 34, 30, (0.62, 0.56, 0.5), 5)
        poly(c, [(-170, -148), (-130, -140), (-170, -132)], (0.95, 0.72, 0.25), 4); ellipse(c, -205, -146, 7, 7, INK, 0, stroke=False)
        return
    if lab == "stuffed":
        poly(c, [(-200, 0), (200, 0), (180, -70), (-180, -70)], (0.45, 0.28, 0.15), 6)
        poly(c, [(-130, -18), (130, -18), (130, -52), (-130, -52)], GOLD, 4)
        c.select_font_face("Bebas Neue"); c.set_font_size(34); s_ = "DARWIN'S RHEA"; tw = c.text_extents(s_).x_advance
        c.set_source_rgb(0.25, 0.15, 0.05); c.move_to(-tw / 2, -23); c.show_text(s_)
        c.translate(0, -70); t = 0.0
    for lx in (-28, 28):
        _line(c, [(lx, -150), (lx + 8, -80), (lx, -6), (lx + 26, -2)], 20, INK); _line(c, [(lx, -150), (lx + 8, -80), (lx, -6), (lx + 26, -2)], 12, (0.85, 0.68, 0.45))
    blob(c, [(-110, -190), (-95, -280), (10, -300), (100, -260), (105, -180), (30, -135), (-70, -140)], (0.58, 0.52, 0.46), 6, 0.45)
    for k in range(5): ellipse(c, -60 + k * 30, -215 + (k % 2) * 18, 9, 7, (0.95, 0.93, 0.9), 2)
    nx = 8 * math.sin(t * 3)
    limb(c, [(75, -250), (110, -330), (100 + nx, -420), (112 + nx, -480)], [40, 32, 28, 28], (0.62, 0.56, 0.5))
    ellipse(c, 120 + nx, -500, 38, 32, (0.62, 0.56, 0.5), 5)
    poly(c, [(150 + nx, -510), (200 + nx, -495), (150 + nx, -484)], (0.95, 0.72, 0.25), 4)
    ellipse(c, 128 + nx, -508, 13, 14, (1, 1, 1), 3); ellipse(c, 131 + nx, -506, 6, 7, INK, 0, stroke=False)


def _owl(c, t, lab):                     # brown owl (label "plate" = roasted owl on a plate)
    if lab == "plate":
        ellipse(c, 0, -30, 230, 46, (0.95, 0.95, 0.92), 6)
        blob(c, [(-120, -40), (-100, -150), (0, -180), (100, -150), (120, -40)], (0.62, 0.38, 0.18), 6, 0.5)
        for k in range(3): _line(c, [(-60 + k * 50, -150), (-40 + k * 50, -70)], 5, (0.45, 0.25, 0.1))
        for sx in (-1, 1): ellipse(c, sx * 40, -175, 22, 22, (0.95, 0.9, 0.7), 4); _line(c, [(sx * 52, -186), (sx * 28, -164)], 5); _line(c, [(sx * 28, -186), (sx * 52, -164)], 5)
        for k in range(3): _line(c, [(-40 + k * 40, -200), (-50 + k * 40 + 10 * math.sin(t * 4 + k), -260)], 5, (0.55, 0.55, 0.55))
        return
    blob(c, [(-90, 0), (-110, -140), (-80, -260), (80, -260), (110, -140), (90, 0)], (0.55, 0.36, 0.2), 6, 0.5)
    blob(c, [(-55, -20), (-65, -130), (65, -130), (55, -20)], (0.85, 0.72, 0.5), 4, 0.5)
    for k in range(6): _line(c, [(-30 + (k % 3) * 30, -110 + (k // 3) * 40), (-22 + (k % 3) * 30, -96 + (k // 3) * 40)], 5, (0.5, 0.33, 0.18))
    for sx in (-1, 1):
        poly(c, [(sx * 60, -250), (sx * 95, -310), (sx * 30, -262)], (0.55, 0.36, 0.2), 5)
        ellipse(c, sx * 40, -205, 34, 34, (0.98, 0.95, 0.85), 5); ellipse(c, sx * 40, -205, 18, 18, (0.98, 0.75, 0.15), 3); ellipse(c, sx * 40, -205, 9, 9, INK, 0, stroke=False)
    poly(c, [(-12, -180), (12, -180), (0, -150)], (0.95, 0.72, 0.25), 4)


def _puma(c, t, lab):                    # tawny puma (no mane), sitting; label = sign text above
    blob(c, [(-110, 0), (-130, -140), (-70, -240), (70, -240), (130, -140), (110, 0)], (0.78, 0.6, 0.4), 6, 0.45)
    c.set_source_rgb(*INK); c.set_line_width(22); c.new_path(); c.move_to(110, -20); c.curve_to(220, -20, 220, -120 + 20 * math.sin(t * 3), 190, -160); c.stroke()
    c.set_source_rgb(0.78, 0.6, 0.4); c.set_line_width(12); c.new_path(); c.move_to(110, -20); c.curve_to(220, -20, 220, -120 + 20 * math.sin(t * 3), 190, -160); c.stroke()
    for sx in (-1, 1): ellipse(c, sx * 55, -14, 46, 24, (0.86, 0.7, 0.5), 5)
    for sx in (-1, 1): poly(c, [(sx * 40, -350), (sx * 85, -400), (sx * 85, -330)], (0.78, 0.6, 0.4), 5)
    ellipse(c, 0, -300, 92, 82, (0.8, 0.62, 0.42), 5)
    ellipse(c, 0, -265, 48, 32, (0.98, 0.92, 0.82), 4)
    for sx in (-1, 1): ellipse(c, sx * 36, -318, 15, 17, (0.95, 0.85, 0.3), 4); ellipse(c, sx * 36, -316, 5, 12, INK, 0, stroke=False)
    poly(c, [(-16, -285), (16, -285), (0, -268)], (0.4, 0.2, 0.15), 4)
    for sx in (-1, 1):
        for k in range(2): _line(c, [(sx * 30, -262 + k * 10), (sx * 95, -272 + k * 18)], 3)


EXTRA_THINGS.update({"rhea": _rhea, "owl": _owl, "puma": _puma})
LOOKS.update({
    "darwin_young": dict(outfit="victorian", cloth=(0.22, 0.25, 0.35), cloth2="white", skin="fair", hair="short", haircol="brown", female=False),
    "cambridge_student": dict(outfit="victorian", cloth="black", cloth2="white", skin="light", hair="short_curly", haircol="blonde", female=False),
    "cambridge_student_2": dict(outfit="victorian", cloth=(0.35, 0.2, 0.15), cloth2="white", skin="fair", hair="short", haircol="black", female=False),
    "martens": dict(outfit="victorian", cloth=(0.3, 0.35, 0.25), cloth2="cream", skin="fair", hair="short", haircol="brown", beard="brown", female=False),
    "beagle_sailor": dict(outfit="tunic", cloth=(0.2, 0.25, 0.5), cloth2="white", skin="tan", hair="short", haircol="black", female=False),
})


# ---- Coolidge's raccoon Rebecca, 1926
_RAC = (0.55, 0.55, 0.58)
def _raccoon_body(c, t, lab):
    tw_ = 10 * math.sin(t * 3)
    for k in range(5):        # ringed tail
        cc = (0.25, 0.25, 0.28) if k % 2 else (0.7, 0.7, 0.72)
        ellipse(c, 110 + k * 28, -40 - k * 22 + tw_ * k / 4, 34, 30, cc, 5)
    blob(c, [(-90, 0), (-105, -110), (-60, -190), (60, -190), (105, -110), (90, 0)], _RAC, 6, 0.45)
    blob(c, [(-45, -10), (-55, -100), (55, -100), (45, -10)], (0.82, 0.82, 0.84), 4, 0.5)
    for sx in (-1, 1): ellipse(c, sx * 50, -8, 34, 18, (0.3, 0.3, 0.32), 4)
    for sx in (-1, 1): poly(c, [(sx * 35, -285), (sx * 80, -330), (sx * 85, -260)], _RAC, 5)
    ellipse(c, 0, -240, 88, 72, _RAC, 5)
    blob(c, [(-80, -250), (-40, -275), (0, -250), (40, -275), (80, -250), (60, -220), (0, -235), (-60, -220)], (0.15, 0.15, 0.18), 3, 0.5)   # bandit mask
    for sx in (-1, 1): ellipse(c, sx * 40, -250, 15, 16, (1, 1, 1), 3); ellipse(c, sx * 40, -248, 7, 9, INK, 0, stroke=False)
    ellipse(c, 0, -205, 40, 26, (0.95, 0.95, 0.95), 4); ellipse(c, 0, -218, 11, 8, INK, 0, stroke=False)
    c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.arc(0, -206, 14, 0.3, math.pi - 0.3); c.stroke()


def _raccoon(c, t, lab):          # label: collar ("REBECCA") | leash | bath | crown | plate | crate | bulb | lap
    if lab == "crate":
        poly(c, [(-180, 0), (180, 0), (180, -200), (-180, -200)], (0.75, 0.55, 0.3), 7)
        for k in range(4): _line(c, [(-180, -40 - k * 45), (180, -40 - k * 45)], 4, (0.5, 0.35, 0.18))
        c.save(); c.translate(0, -120); c.scale(0.8, 0.8); _raccoon_body(c, t, lab); c.restore()
        poly(c, [(-180, -110), (180, -110), (180, 0), (-180, 0)], (0.75, 0.55, 0.3), 7); _txt(c, "FOR THANKSGIVING", 0, -40, 44, (0.6, 0.1, 0.1), maxw=330)
        return
    if lab == "plate":
        ellipse(c, 0, -20, 250, 50, (0.95, 0.95, 0.92), 7); ellipse(c, 0, -26, 200, 34, (0.88, 0.88, 0.86), 3)
        c.save(); c.translate(0, -30); _raccoon_body(c, t, lab); c.restore(); return
    if lab == "bath":
        c.save(); c.translate(0, -120); _raccoon_body(c, t, lab); c.restore()
        blob(c, [(-260, -170), (260, -170), (240, -20), (-240, -20)], (1, 1, 1), 7, 0.3)
        ellipse(c, 0, -170, 255, 30, (0.55, 0.8, 0.95), 5)
        for k in range(5): ellipse(c, -150 + k * 75, -205 - 18 * abs(math.sin(t * 4 + k)), 14, 14, (0.6, 0.85, 1), 3)
        for sx in (-1, 1): _line(c, [(sx * 200, -20), (sx * 210, 0)], 14)
        return
    if lab == "bulb":
        _raccoon_body(c, t, lab)
        c.save(); c.translate(-95, -150); c.rotate(-0.3); ellipse(c, 0, -40, 34, 40, (1, 0.95, 0.6), 5); poly(c, [(-16, -4), (16, -4), (14, 22), (-14, 22)], (0.7, 0.7, 0.72), 4); c.restore()
        return
    _raccoon_body(c, t, lab)
    if lab in ("collar", "leash", "crown", "lap"):
        poly(c, [(-62, -170), (62, -170), (58, -150), (-58, -150)], (0.75, 0.12, 0.15), 4)
        if lab == "collar":
            poly(c, [(-230, -145), (230, -145), (230, -85), (-230, -85)], (0.75, 0.12, 0.15), 5)
            _txt(c, "REBECCA", 0, -100, 56, (1, 0.9, 0.4), maxw=430)
    if lab == "leash": c.set_source_rgb(0.75, 0.12, 0.15); c.set_line_width(12); c.new_path(); c.move_to(-40, -160); c.curve_to(-150, -130, -250, -300, -330, -420); c.stroke()
    if lab == "crown": poly(c, [(-50, -300), (-50, -360), (-25, -330), (0, -375), (25, -330), (50, -360), (50, -300)], GOLD, 5)


def _lightbulb(c, t, lab):       # old light bulb; label "loose" = unscrewed, hanging
    _line(c, [(0, -420), (0, -260)], 5)
    poly(c, [(-22, -260), (22, -260), (20, -220), (-20, -220)], (0.7, 0.7, 0.72), 4)
    a = 0.15 * math.sin(t * 5) if lab == "loose" else 0
    c.save(); c.translate(0, -220); c.rotate(a); ellipse(c, 0, 50, 48, 58, (1, 0.95, 0.65) if lab != "loose" else (0.85, 0.85, 0.8), 5); c.restore()


def _houseplant(c, t, lab):      # potted plant; label "spilled" = knocked over with soil everywhere
    if lab == "spilled":
        blob(c, [(-200, 0), (-120, -40), (60, -35), (200, 0)], (0.4, 0.26, 0.14), 5, 0.5)
        c.save(); c.translate(-60, -50); c.rotate(-1.4)
        poly(c, [(-60, 0), (60, 0), (45, -110), (-45, -110)], (0.8, 0.42, 0.25), 6); c.restore()
        for k in range(5): blob(c, [(40 + k * 30, -20), (70 + k * 30, -90 - k * 10), (100 + k * 30, -30)], (0.3, 0.6, 0.3), 4, 0.5)
        return
    for k in range(6):
        a = -1.2 + k * 0.48; blob(c, [(0, -120), (math.sin(a) * 150, -150 - math.cos(a) * 160), (math.sin(a) * 60, -130)], (0.3, 0.62, 0.3), 4, 0.5)
    poly(c, [(-70, 0), (70, 0), (85, -130), (-85, -130)], (0.8, 0.42, 0.25), 6)


def _rac_meal(c, t, lab):        # plate of eggs, shrimp and persimmons
    ellipse(c, 0, -30, 250, 52, (0.95, 0.95, 0.92), 7)
    for k in range(2): ellipse(c, -140 + k * 70, -70, 48, 38, (1, 1, 1), 5); ellipse(c, -140 + k * 70, -72, 18, 16, (1, 0.8, 0.2), 3)
    for k in range(3): c.save(); c.translate(10 + k * 35, -70); c.rotate(0.4); c.set_source_rgb(*INK); c.set_line_width(26); c.new_path(); c.arc(0, 0, 26, 0.5, 4.8); c.stroke(); c.set_source_rgb(1, 0.55, 0.4); c.set_line_width(16); c.new_path(); c.arc(0, 0, 26, 0.5, 4.8); c.stroke(); c.restore()
    for k in range(2): ellipse(c, 150 + k * 50, -80 - k * 30, 40, 36, (0.98, 0.5, 0.1), 5); poly(c, [(130 + k * 50, -115 - k * 30), (170 + k * 50, -115 - k * 30), (150 + k * 50, -100 - k * 30)], (0.3, 0.55, 0.25), 3)


def _bg_white_house(c, W, H, rnd, t):  # White House north front: lawn, columns, fountain
    _vgrad(c, W, 0, H * .5, (0.5, 0.75, 0.95), (0.88, 0.94, 0.98))
    x0, x1, y0, y1 = W * -.1, W * 1.1, H * .2, H * .5
    poly(c, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], (0.97, 0.96, 0.93), 6)
    for k in range(9): xx = W * (k + .5) / 9; poly(c, [(xx - W * .025, y0 + H * .05), (xx + W * .025, y0 + H * .05), (xx + W * .025, y0 + H * .12), (xx - W * .025, y0 + H * .12)], (0.55, 0.65, 0.78), 4)
    poly(c, [(W * .2, y0 - H * .08), (W * .8, y0 - H * .08), (W * .5, y0 - H * .15)], (0.97, 0.96, 0.93), 6)
    for k in range(6): xx = W * (.25 + k * .1); poly(c, [(xx - W * .015, y0 - H * .08), (xx + W * .015, y0 - H * .08), (xx + W * .015, y1), (xx - W * .015, y1)], (1, 1, 0.98), 4)
    poly(c, [(W * .45, y1 - H * .1), (W * .55, y1 - H * .1), (W * .55, y1), (W * .45, y1)], (0.4, 0.3, 0.2), 4)
    _line(c, [(W * .5, y0 - H * .15), (W * .5, y0 - H * .22)], 5); poly(c, [(W * .5, y0 - H * .22), (W * .58, y0 - H * .205), (W * .5, y0 - H * .19)], (0.8, 0.15, 0.2), 3)
    _floor(c, W, H, H * .5, (0.45, 0.7, 0.35), "sand")
    for x in (.05, .95): ellipse(c, W * x, H * .48, W * .12, H * .06, (0.3, 0.55, 0.28), 5)


def _bg_coolidge_room(c, W, H, rnd, t):  # 1920s White House family room: striped wallpaper, fireplace, window, cabinet
    _vgrad(c, W, 0, H * .66, (0.85, 0.8, 0.62), (0.75, 0.7, 0.55))
    for k in range(16): xx = W * k / 15; poly(c, [(xx, 0), (xx + W * .015, 0), (xx + W * .015, H * .66), (xx, H * .66)], (0.8, 0.74, 0.56), 0.1)
    x0, x1, y0, y1 = W * .06, W * .3, H * .12, H * .38; poly(c, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], (0.6, 0.78, 0.92), 8)
    _line(c, [((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], 6, (0.95, 0.93, 0.88)); _line(c, [(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], 6, (0.95, 0.93, 0.88))
    fx0, fx1 = W * .62, W * .95
    poly(c, [(fx0, H * .4), (fx1, H * .4), (fx1, H * .66), (fx0, H * .66)], (0.95, 0.93, 0.88), 6)
    poly(c, [(fx0 + W * .05, H * .47), (fx1 - W * .05, H * .47), (fx1 - W * .05, H * .66), (fx0 + W * .05, H * .66)], (0.15, 0.1, 0.1), 5)
    for k in range(3): blob(c, [((fx0 + fx1) / 2 - W * .06 + k * W * .06, H * .66), ((fx0 + fx1) / 2 - W * .05 + k * W * .06, H * (.58 - .01 * math.sin(t * 6 + k))), ((fx0 + fx1) / 2 - W * .02 + k * W * .06, H * .66)], (1, 0.6, 0.15), 3, 0.5)
    poly(c, [(fx0 - W * .02, H * .385), (fx1 + W * .02, H * .385), (fx1 + W * .02, H * .4), (fx0 - W * .02, H * .4)], (0.5, 0.32, 0.18), 5)
    _floor(c, W, H, H * .66, (0.5, 0.3, 0.2), "planks")


EXTRA_THINGS.update({"raccoon": _raccoon, "lightbulb": _lightbulb, "houseplant": _houseplant, "rac_meal": _rac_meal})
EXTRA_BGS.update({"white_house": _bg_white_house, "coolidge_room": _bg_coolidge_room})
LOOKS.update({
    "coolidge": dict(outfit="victorian", cloth=(0.25, 0.25, 0.28), cloth2="white", skin="fair", hair="receding", haircol="auburn", female=False),
    "grace_coolidge": dict(outfit="gown", cloth=(0.75, 0.2, 0.3), cloth2="white", skin="fair", hair="bob", haircol="black", jewel="pearls", female=True),
    "ms_farmer": dict(outfit="peasant", cloth=(0.35, 0.45, 0.65), cloth2="brown", skin="tan", hair="short", haircol="brown", head="cap", female=False),
})


# ---- Great Wall sticky rice mortar (Ming dynasty)
def _rice_pot(c, t, lab):          # big iron cauldron of bubbling white sticky rice soup over a fire
    for k in range(3): blob(c, [(-90 + k * 70, 0), (-70 + k * 70, -60 - 15 * math.sin(t * 7 + k)), (-40 + k * 70, 0)], (1, 0.6, 0.15), 3, 0.5)
    blob(c, [(-190, -60), (-200, -200), (200, -200), (190, -60), (0, -20)], (0.25, 0.25, 0.28), 7, 0.4)
    ellipse(c, 0, -200, 205, 42, (0.97, 0.96, 0.9), 6)
    for k in range(7): ellipse(c, -150 + k * 50, -205 + (k % 2) * 10, 16 + 4 * math.sin(t * 5 + k), 10, (1, 1, 1), 3)
    for k in range(3): c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(10); c.new_path(); x = -80 + k * 80; c.move_to(x, -250); c.curve_to(x - 30, -300, x + 30, -340, x, -390 - 10 * math.sin(t * 2 + k)); c.stroke()


def _rice_bowl(c, t, lab):         # blue-and-white bowl heaped with sticky rice, chopsticks
    for k in range(2): _line(c, [(60 + k * 30, -230), (150 + k * 25, -330)], 10, (0.6, 0.4, 0.2))
    blob(c, [(-150, -150), (-120, -230), (0, -260), (120, -230), (150, -150)], (1, 1, 0.97), 6, 0.5)
    for k in range(12): ellipse(c, -110 + (k * 37) % 220, -170 - (k * 23) % 70, 10, 6, (0.92, 0.92, 0.88), 2)
    blob(c, [(-170, -150), (170, -150), (120, -20), (60, 0), (-60, 0), (-120, -20)], (0.92, 0.95, 1), 7, 0.4)
    for k in range(4): ellipse(c, -105 + k * 70, -85, 18, 18, (0.2, 0.35, 0.75), 4)
    _line(c, [(-150, -125), (150, -125)], 6, (0.2, 0.35, 0.75))


def _mortar_tub(c, t, lab):        # wooden tub of white lime mortar with rice grains, trowel stuck in it
    poly(c, [(-180, 0), (180, 0), (200, -150), (-200, -150)], (0.6, 0.42, 0.25), 7)
    for k in range(3): _line(c, [(-190, -40 - k * 45), (190, -40 - k * 45)], 5, (0.4, 0.28, 0.15))
    ellipse(c, 0, -150, 200, 34, (0.95, 0.95, 0.92), 6)
    for k in range(9): ellipse(c, -150 + k * 38, -152 + (k % 2) * 8, 9, 5, (0.85, 0.85, 0.8), 2)
    c.save(); c.translate(60, -160); c.rotate(0.5); poly(c, [(-40, 0), (40, 0), (0, 70)], (0.7, 0.72, 0.75), 5); _line(c, [(0, 0), (0, -110)], 14, (0.5, 0.32, 0.18)); c.restore()


def _stone_bridge(c, t, lab):      # old Chinese stone arch bridge over water
    poly(c, [(-330, 0), (330, 0), (330, -40), (-330, -40)], (0.45, 0.65, 0.85), 4)
    c.new_path(); c.move_to(-330, -40); c.line_to(-330, -150); c.curve_to(-150, -300, 150, -300, 330, -150); c.line_to(330, -40); c.line_to(200, -40)
    c.curve_to(150, -190, -150, -190, -200, -40); c.close_path(); fill_stroke(c, (0.68, 0.66, 0.6), 7)
    for k in range(9): x = -300 + k * 75; _line(c, [(x, -150 - 120 * math.cos(x / 420)), (x, -170 - 120 * math.cos(x / 420))], 5, (0.5, 0.48, 0.44))


def _crystals(c, t, lab):          # tightly packed crystals (rice-lime mortar) with water drops bouncing off
    for i in range(7):
        for j in range(5):
            x = -240 + i * 80 + (j % 2) * 40; y = -60 - j * 70
            pts = [(x + 38 * math.cos(a), y + 38 * math.sin(a)) for a in [k * math.pi / 3 for k in range(6)]]
            poly(c, pts, (0.92, 0.94, 0.98) if (i + j) % 2 else (0.85, 0.9, 0.96), 4)
    for k in range(4):
        x = -200 + k * 130; y = -420 - 40 * abs(math.sin(t * 3 + k))
        blob(c, [(x, y - 40), (x + 22, y), (x, y + 18), (x - 22, y)], (0.4, 0.7, 1), 4, 0.5)


def _brick_weed(c, t, lab):        # wall bricks with tight white mortar; a sad little weed that cannot get in
    for j in range(5):
        for i in range(4):
            x = -330 + i * 170 + (j % 2) * 85; y = -40 - j * 85
            poly(c, [(x, y), (x + 160, y), (x + 160, y - 75), (x, y - 75)], (0.62, 0.6, 0.56), 6)
    for j in range(6): _line(c, [(-340, -38 - j * 85), (340, -38 - j * 85)], 9, (0.97, 0.97, 0.94))
    x, y = 60, -470
    _line(c, [(x, y), (x, y - 90)], 8, (0.3, 0.55, 0.25))
    for sx in (-1, 1): blob(c, [(x, y - 60), (x + sx * 70, y - 80), (x + sx * 50, y - 40)], (0.35, 0.65, 0.3), 4, 0.5)
    ellipse(c, x, y - 105, 30, 26, (0.4, 0.7, 0.35), 4)
    for sx in (-1, 1): ellipse(c, x + sx * 10, y - 110, 4, 5, INK, 0, stroke=False)
    c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.arc(x, y - 88, 10, math.pi + 0.4, 2 * math.pi - 0.4); c.stroke()


def _bulldozer(c, t, lab):         # yellow bulldozer pushing (facing left), smoke puffs, wheels spinning
    jit = 4 * math.sin(t * 30)
    c.save(); c.translate(jit, 0)
    poly(c, [(-260, -10), (-200, -10), (-200, -200), (-260, -230)], (0.85, 0.72, 0.2), 7)
    _line(c, [(-200, -120), (-120, -120)], 20)
    poly(c, [(-130, -40), (220, -40), (220, -190), (-130, -190)], (0.98, 0.78, 0.15), 7)
    poly(c, [(20, -190), (200, -190), (200, -330), (20, -330)], (0.98, 0.78, 0.15), 7)
    poly(c, [(45, -210), (180, -210), (180, -310), (45, -310)], (0.65, 0.82, 0.95), 5)
    blob(c, [(-150, 10), (-170, -45), (-120, -70), (220, -70), (260, -45), (240, 10)], (0.25, 0.25, 0.28), 7, 0.3)
    for k in range(5): ellipse(c, -110 + k * 80, -30, 30, 30, (0.5, 0.5, 0.52), 4)
    _line(c, [(-60, -190), (-60, -290)], 20)
    c.restore()
    for k in range(3): c.set_source_rgba(0.4, 0.4, 0.42, 0.6); c.new_path(); c.arc(-60 + k * 25, -320 - k * 50 - 20 * ((t * 2 + k * .3) % 1), 25 + k * 10, 0, 7); c.fill()


def _ming_tomb(c, t, lab):         # grey stone tomb mound with a stone door, untouched
    blob(c, [(-280, 0), (-250, -200), (0, -300), (250, -200), (280, 0)], (0.62, 0.6, 0.56), 7, 0.45)
    for k in range(6): _line(c, [(-230 + k * 90, -40), (-210 + k * 90, -150 + abs(k - 2.5) * 20)], 4, (0.48, 0.46, 0.42))
    poly(c, [(-70, 0), (70, 0), (70, -170), (-70, -170)], (0.5, 0.48, 0.44), 6); _line(c, [(0, 0), (0, -170)], 4)


def _bg_great_wall(c, W, H, rnd, t):  # Great Wall winding over green mountains, watchtowers
    _vgrad(c, W, 0, H * .55, (0.5, 0.75, 0.95), (0.9, 0.94, 0.96))
    for k, (col, yb) in enumerate((((0.55, 0.7, 0.6), .42), ((0.4, 0.6, 0.38), .5))):
        pts = [(0, H * .66)] + [(W * i / 8, H * (yb - .1 * abs(math.sin(i * 1.3 + k)))) for i in range(9)] + [(W, H * .66)]
        blob(c, pts, col, 4, 0.4)
    wp = [(W * i / 10, H * (.47 - .08 * math.sin(i * .9))) for i in range(-1, 12)]
    c.set_source_rgb(*INK); c.set_line_width(W * .055); c.new_path(); c.move_to(*wp[0])
    for p in wp[1:]: c.line_to(*p)
    c.stroke(); c.set_source_rgb(0.78, 0.74, 0.65); c.set_line_width(W * .045); c.new_path(); c.move_to(*wp[0])
    for p in wp[1:]: c.line_to(*p)
    c.stroke()
    for i in (2, 6, 10):
        x, y = wp[i]; poly(c, [(x - W * .05, y + H * .01), (x + W * .05, y + H * .01), (x + W * .045, y - H * .07), (x - W * .045, y - H * .07)], (0.75, 0.7, 0.6), 5)
        for k in range(3): poly(c, [(x - W * .045 + k * W * .035, y - H * .07), (x - W * .025 + k * W * .035, y - H * .07), (x - W * .025 + k * W * .035, y - H * .085), (x - W * .045 + k * W * .035, y - H * .085)], (0.75, 0.7, 0.6), 4)
        poly(c, [(x - W * .012, y), (x + W * .012, y), (x + W * .012, y - H * .03), (x - W * .012, y - H * .03)], (0.25, 0.2, 0.15), 3)
    _floor(c, W, H, H * .66, (0.72, 0.68, 0.58), "tiles")


def _bg_lab_modern(c, W, H, rnd, t):  # modern lab: white tiles, shelves with flasks, bench
    _vgrad(c, W, 0, H * .66, (0.88, 0.92, 0.95), (0.8, 0.85, 0.9))
    for y in (.2, .36):
        poly(c, [(W * .05, H * y), (W * .95, H * y), (W * .95, H * y + H * .012), (W * .05, H * y + H * .012)], (0.6, 0.5, 0.4), 4)
        for k in range(6): x = W * (.12 + k * .15); blob(c, [(x - W * .02, H * y), (x - W * .025, H * y - H * .05), (x, H * y - H * .07), (x + W * .025, H * y - H * .05), (x + W * .02, H * y)], [(0.5, 0.8, 0.95), (0.95, 0.6, 0.6), (0.6, 0.9, 0.6)][k % 3], 4, 0.5)
    _floor(c, W, H, H * .66, (0.75, 0.78, 0.8), "tiles")


EXTRA_THINGS.update({"rice_pot": _rice_pot, "rice_bowl": _rice_bowl, "mortar_tub": _mortar_tub, "stone_bridge": _stone_bridge, "crystals": _crystals, "brick_weed": _brick_weed, "bulldozer": _bulldozer, "ming_tomb": _ming_tomb})
EXTRA_BGS.update({"great_wall": _bg_great_wall, "lab_modern": _bg_lab_modern})
LOOKS.update({
    "ming_worker": dict(outfit="peasant", cloth=(0.35, 0.45, 0.6), cloth2="brown", skin="tan", hair="bun", haircol="black", head="headband", female=False),
    "ming_worker_2": dict(outfit="peasant", cloth=(0.55, 0.4, 0.25), cloth2="brown", skin="tan", hair="short", haircol="black", female=False),
    "rice_farmer": dict(outfit="peasant", cloth=(0.45, 0.55, 0.4), cloth2="brown", skin="tan", hair="bun", haircol="black", female=False),
    "zhang": dict(outfit="tunic", cloth="white", cloth2="white", skin="tan", hair="short", haircol="black", female=False),
    "restorer": dict(outfit="peasant", cloth=(0.95, 0.5, 0.15), cloth2="blue", skin="tan", hair="short", haircol="black", head="cap", female=False),
})


# ---------------------------------------------------------------- Added 2 Jan 2027 (Weird Things Victorians Did Every Day)
def _frond(c, x0, y0, ang, L, colr=(0.3, 0.62, 0.25), curl=0.25, lw=4):
    """one fern frond from (x0,y0) at angle ang (radians, 0 = right, -pi/2 = up), length L, with leaflets"""
    pts = []
    for k in range(13):
        u = k / 12; a = ang + curl * u * u
        pts.append((x0 + math.cos(a) * L * u, y0 + math.sin(a) * L * u))
    c.set_source_rgb(*INK); c.set_line_width(lw + 3); c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.stroke()
    for k in range(1, 12):
        u = k / 12; (px, py) = pts[k]; a = ang + curl * u * u; ll = L * 0.2 * (1 - u * 0.75)
        for sd in (1, -1):
            b = a + sd * 1.05
            tip = (px + math.cos(b) * ll, py + math.sin(b) * ll)
            mid = (px + math.cos(b) * ll * 0.5 + math.cos(a) * ll * 0.22, py + math.sin(b) * ll * 0.5 + math.sin(a) * ll * 0.22)
            c.new_path(); c.move_to(px, py); c.curve_to(mid[0], mid[1], tip[0], tip[1], tip[0], tip[1])
            c.curve_to(tip[0], tip[1], mid[0] - math.cos(a) * ll * 0.4, mid[1] - math.sin(a) * ll * 0.4, px, py); c.close_path()
            fill_stroke(c, colr, 2)
    c.set_source_rgb(*shade(colr, 0.6)); c.set_line_width(lw); c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.stroke()


def _fern(c, t, lab):              # potted fern; label "wild" = clump on the ground, "rare" = golden-tipped prize fern
    sway = math.sin(t * 1.6) * 0.04
    colr = (0.3, 0.62, 0.25) if lab != "rare" else (0.45, 0.72, 0.28)
    base_y = -120 if lab != "wild" else -10
    for k, a in enumerate((-2.6, -2.25, -1.9, -1.57, -1.25, -0.9, -0.55)):
        _frond(c, 0, base_y, a + sway, 230 + 40 * math.cos(k), colr, 0.35 if a < -1.57 else -0.35)
    if lab == "rare":
        for k in range(5): star(c, -150 + k * 75, -320 + (k % 2) * 60, 16, (1, 0.9, 0.4), 0.9)
    if lab != "wild":
        poly(c, [(-95, -130), (95, -130), (70, 0), (-70, 0)], (0.78, 0.42, 0.25), 6)
        poly(c, [(-105, -150), (105, -150), (105, -120), (-105, -120)], (0.82, 0.48, 0.3), 6)


def _wardian_case(c, t, lab):      # glass case on a wooden stand, ferns inside
    poly(c, [(-230, -90), (230, -90), (230, 0), (-230, 0)], (0.5, 0.3, 0.16), 6)
    for x in (-200, 200): poly(c, [(x - 14, 0), (x + 14, 0), (x + 10, 60), (x - 10, 60)], (0.45, 0.27, 0.14), 5)
    c.save(); c.translate(-90, -95); c.scale(0.7, 0.7); _fern(c, t, "wild"); c.restore()
    c.save(); c.translate(80, -95); c.scale(0.8, 0.8); _fern(c, t + 1, "wild"); c.restore()
    c.set_source_rgba(0.75, 0.92, 0.98, 0.35); c.new_path(); c.move_to(-220, -90); c.line_to(-220, -360); c.line_to(0, -470); c.line_to(220, -360); c.line_to(220, -90); c.close_path(); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.set_line_width(5)
    for x in (-110, 0, 110): c.new_path(); c.move_to(x, -90); c.line_to(x, -360 if x else -470); c.stroke()
    c.new_path(); c.move_to(-220, -360); c.line_to(220, -360); c.stroke()
    _glint(c, -170, -300, 22); _glint(c, 150, -250, 14)
    ellipse(c, 0, -485, 16, 16, GOLD, 4)


def _chrysalis_bottle(c, t, lab):  # Ward's sealed bottle: soil, a moth chrysalis and a tiny fern sprouting
    c.new_path(); c.move_to(-120, 0); c.line_to(-120, -260); c.curve_to(-120, -330, -45, -330, -45, -380); c.line_to(-45, -430); c.line_to(45, -430); c.line_to(45, -380)
    c.curve_to(45, -330, 120, -330, 120, -260); c.line_to(120, 0); c.close_path()
    c.set_source_rgba(0.8, 0.93, 0.98, 0.45); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    poly(c, [(-116, -80), (116, -80), (116, -4), (-116, -4)], (0.42, 0.28, 0.16), 4)
    poly(c, [(-52, -470), (52, -470), (48, -430), (-48, -430)], (0.75, 0.6, 0.4), 5)
    c.save(); c.translate(-30, -80); c.scale(0.42, 0.42); _fern(c, t, "wild"); c.restore()
    blob(c, [(55, -190), (75, -170), (80, -130), (62, -100), (45, -130), (45, -170)], (0.6, 0.45, 0.25), 4, 0.5)
    c.set_source_rgb(*INK); c.set_line_width(3); c.new_path(); c.move_to(60, -190); c.line_to(60, -240); c.stroke()
    _glint(c, -80, -220, 20)


def _fern_china(c, t, lab):        # fern pattern everywhere: label "tea" cup+teapot, "pot" chamber pot, "biscuit" custard cream, "bench" iron garden bench
    if lab == "pot":
        c.new_path(); c.move_to(-170, -200); c.curve_to(-180, -20, 180, -20, 170, -200); c.close_path(); fill_stroke(c, (0.97, 0.97, 0.95), 7)
        ellipse(c, 0, -200, 185, 35, (0.97, 0.97, 0.95), 7); ellipse(c, 0, -200, 150, 24, (0.85, 0.85, 0.82), 4)
        c.set_source_rgb(*INK); c.set_line_width(18); c.new_path(); c.arc(190, -120, 55, -1.6, 1.6); c.stroke()
        c.set_source_rgb(0.97, 0.97, 0.95); c.set_line_width(9); c.new_path(); c.arc(190, -120, 55, -1.6, 1.6); c.stroke()
        for k in range(3): _frond(c, -100 + k * 90, -40, -1.3 - k * 0.15, 120, (0.3, 0.55, 0.3), 0.3, 2)
    elif lab == "biscuit":
        for dy in (0, -55):
            poly(c, [(-190, dy - 45), (190, dy - 45), (190, dy), (-190, dy)], (0.92, 0.75, 0.45), 6)
        poly(c, [(-185, -60), (185, -60), (185, -45), (-185, -45)], (1, 0.96, 0.85), 3)
        poly(c, [(-190, -145), (190, -145), (190, -100), (-190, -100)], (0.92, 0.75, 0.45), 6)
        _frond(c, -140, -123, 0.0, 280, (0.75, 0.55, 0.3), 0.0, 2)
    elif lab == "bench":
        c.set_source_rgb(*INK); c.set_line_width(14)
        for x in (-220, 220): c.new_path(); c.move_to(x, 0); c.line_to(x, -320); c.stroke()
        poly(c, [(-240, -150), (240, -150), (240, -125), (-240, -125)], (0.22, 0.22, 0.24), 5)
        for k in range(4): _frond(c, -180 + k * 120, -150, -1.57, 160, (0.25, 0.3, 0.28), 0.2, 3)
    else:
        thing(c, "teapot", -120, 0, 1.2, t, (0.97, 0.97, 0.95))
        c.new_path(); c.move_to(120, -140); c.curve_to(120, -20, 250, -20, 250, -140); c.close_path(); fill_stroke(c, (0.97, 0.97, 0.95), 6)
        ellipse(c, 185, -10, 100, 18, (0.97, 0.97, 0.95), 5)
        _frond(c, -200, -90, -0.2, 150, (0.3, 0.55, 0.3), 0.2, 2); _frond(c, 140, -60, -0.6, 90, (0.3, 0.55, 0.3), 0.2, 2)


def _moustache_cup(c, t, lab):     # cup with the little ledge across the rim; label "left" = handle on the other side, "steam"
    if lab == "left": c.scale(-1, 1)
    ellipse(c, 0, -10, 190, 30, (0.97, 0.95, 0.9), 6)
    c.new_path(); c.move_to(-140, -250); c.curve_to(-150, -40, 150, -40, 140, -250); c.close_path(); fill_stroke(c, (0.97, 0.95, 0.9), 7)
    ellipse(c, 0, -250, 140, 32, (0.55, 0.35, 0.2), 7)
    c.new_path(); c.move_to(-138, -255); c.curve_to(-60, -300, 60, -300, 138, -255); c.curve_to(60, -270, -60, -270, -138, -255); c.close_path(); fill_stroke(c, (0.97, 0.95, 0.9), 5)
    c.set_source_rgb(*INK); c.set_line_width(20); c.new_path(); c.arc(150, -160, 60, -1.5, 1.5); c.stroke()
    c.set_source_rgb(0.97, 0.95, 0.9); c.set_line_width(10); c.new_path(); c.arc(150, -160, 60, -1.5, 1.5); c.stroke()
    for k in range(4): ellipse(c, -90 + k * 55, -140, 12, 12, (0.85, 0.3, 0.4), 3)
    c.set_source_rgb(*GOLD); c.set_line_width(6); c.new_path(); c.move_to(-130, -205); c.curve_to(-40, -185, 40, -185, 130, -205); c.stroke()
    if lab == "steam" or lab == "left":
        for k in range(3):
            c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(8); x = -50 + k * 50; ph = t * 2 + k
            c.new_path(); c.move_to(x, -310); c.curve_to(x + 20 * math.sin(ph), -360, x - 20 * math.sin(ph), -400, x, -440); c.stroke()


def _wax_tin(c, t, lab):           # round tin of moustache wax
    poly(c, [(-130, -110), (130, -110), (130, 0), (-130, 0)], (0.75, 0.2, 0.18), 6)
    ellipse(c, 0, -110, 130, 30, (0.85, 0.7, 0.3), 6); ellipse(c, 0, -115, 95, 18, (0.92, 0.82, 0.5), 3)
    c.select_font_face("Bebas Neue"); c.set_font_size(44); c.set_source_rgb(1, 0.95, 0.8); tw = c.text_extents("MOUSTACHE WAX").x_advance
    c.move_to(-tw / 2, -40); c.show_text("MOUSTACHE WAX")


def _cracker(c, t, lab):           # Christmas cracker; label "snap" = pulled apart with a bang, "bonbon" = sugared almond in twisted tissue
    if lab == "bonbon":
        ellipse(c, 0, -90, 80, 60, (0.98, 0.9, 0.95), 6)
        for sd in (1, -1): poly(c, [(sd * 70, -90), (sd * 160, -140), (sd * 150, -90), (sd * 160, -40)], (0.98, 0.75, 0.85), 5)
        ellipse(c, 0, -90, 40, 28, (0.98, 0.97, 0.92), 4); return
    gap = 0 if lab != "snap" else 60 + 10 * math.sin(t * 20)
    for sd in (1, -1):
        cx = sd * (gap / 2)
        poly(c, [(cx, -120), (cx + sd * 150, -120), (cx + sd * 150, -40), (cx, -40)], (0.78, 0.12, 0.15), 6)
        poly(c, [(cx + sd * 150, -110), (cx + sd * 185, -100), (cx + sd * 185, -60), (cx + sd * 150, -50)], (0.7, 0.1, 0.12), 5)
        poly(c, [(cx + sd * 185, -100), (cx + sd * 260, -135), (cx + sd * 260, -25), (cx + sd * 185, -60)], (0.78, 0.12, 0.15), 6)
        c.set_source_rgb(*GOLD); c.set_line_width(8); c.new_path(); c.move_to(cx + sd * 60, -120); c.line_to(cx + sd * 60, -40); c.stroke()
    if lab == "snap":
        for k in range(10):
            a = k * 0.628 + t; r0, r1 = 20, 110 + 20 * math.sin(t * 15 + k)
            c.set_source_rgb(1, 0.85, 0.2); c.set_line_width(9); c.new_path(); c.move_to(math.cos(a) * r0, -80 + math.sin(a) * r0); c.line_to(math.cos(a) * r1, -80 + math.sin(a) * r1); c.stroke()
        c.select_font_face("Bebas Neue"); c.set_font_size(90); c.set_source_rgb(1, 0.95, 0.3); tw = c.text_extents("BANG!").x_advance
        c.move_to(-tw / 2, -220); c.text_path("BANG!"); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke_preserve(); c.set_source_rgb(1, 0.9, 0.2); c.fill()


def _snap_strips(c, t, lab):       # the cracker "snap": two paper strips pulled apart with a spark
    for sd in (1, -1):
        c.save(); c.rotate(sd * 0.06); poly(c, [(sd * 10, -115 + sd * 12), (sd * 300, -115 + sd * 12), (sd * 300, -85 + sd * 12), (sd * 10, -85 + sd * 12)], (0.95, 0.9, 0.75), 5); c.restore()
    ellipse(c, 0, -100, 40, 40, (1, 0.85, 0.3), 4)
    for k in range(8):
        a = k * 0.785 + t * 3; c.set_source_rgb(1, 0.7, 0.1); c.set_line_width(7)
        c.new_path(); c.move_to(math.cos(a) * 45, -100 + math.sin(a) * 45); c.line_to(math.cos(a) * 95, -100 + math.sin(a) * 95); c.stroke()


def _love_note(c, t, lab):         # small paper slip with a heart and a line of text (label = text)
    poly(c, [(-220, -180), (220, -180), (220, 0), (-220, 0)], (0.98, 0.95, 0.85), 6)
    thing(c, "heart", -150, -50, 0.35)
    txt = (lab or "BE MINE").upper(); c.select_font_face("Special Elite"); c.set_font_size(40); c.set_source_rgb(0.55, 0.12, 0.12)
    words = txt.split("|")
    for k, w in enumerate(words): c.move_to(-90, -110 + k * 55); c.show_text(w)


def _paper_hat(c, t, lab):         # tissue paper crown
    colr = (0.95, 0.8, 0.2) if lab != "red" else (0.9, 0.25, 0.3)
    c.new_path(); c.move_to(-150, 0); c.line_to(-150, -90)
    for k in range(5): c.line_to(-150 + k * 75 + 37, -150); c.line_to(-150 + (k + 1) * 75, -90)
    c.line_to(150, 0); c.close_path(); fill_stroke(c, colr, 6)


def _bathing_machine(c, t, lab):   # wooden hut on wheels; label "hood" canvas hood at the sea end, "royal" verandah + curtains, "hut" beach hut (no wheels), "coop" chicken coop, "flag" with flag
    wheels = lab not in ("hut", "coop")
    y0 = -110 if wheels else 0
    body = (0.92, 0.9, 0.82) if lab != "royal" else (0.95, 0.93, 0.88)
    poly(c, [(-170, y0), (170, y0), (170, y0 - 330), (-170, y0 - 330)], body, 7)
    for k in range(1, 6):
        colr = (0.2, 0.45, 0.7) if lab != "hut" else (0.85, 0.3, 0.3)
        poly(c, [(-170 + k * 56 - 18, y0), (-170 + k * 56 + 18, y0), (-170 + k * 56 + 18, y0 - 330), (-170 + k * 56 - 18, y0 - 330)], colr, 0)
    poly(c, [(-170, y0), (170, y0), (170, y0 - 330), (-170, y0 - 330)], None, 7) if False else None
    c.set_source_rgb(*INK); c.set_line_width(7); c.rectangle(-170, y0 - 330, 340, 330); c.stroke()
    poly(c, [(-200, y0 - 325), (0, y0 - 440), (200, y0 - 325)], (0.55, 0.32, 0.18), 7)
    poly(c, [(-55, y0), (55, y0), (55, y0 - 200), (-55, y0 - 200)], (0.55, 0.35, 0.2), 6)
    ellipse(c, 35, y0 - 100, 8, 8, GOLD, 3)
    if wheels:
        for x in (-120, 120):
            ellipse(c, x, -55, 55, 55, (0.5, 0.32, 0.18), 7); ellipse(c, x, -55, 12, 12, INK, 2)
            c.set_source_rgb(*INK); c.set_line_width(5)
            for k in range(4): a = k * 0.785 + t * 0.3; c.new_path(); c.move_to(x + math.cos(a) * 50, -55 + math.sin(a) * 50); c.line_to(x - math.cos(a) * 50, -55 - math.sin(a) * 50); c.stroke()
    if lab == "hood":
        c.new_path(); c.move_to(170, y0 - 330); c.curve_to(330, y0 - 330, 360, y0 - 150, 360, y0 + 20); c.line_to(170, y0 + 20); c.close_path(); fill_stroke(c, (0.9, 0.85, 0.7), 7)
        c.set_source_rgb(*shade((0.9, 0.85, 0.7), 0.7)); c.set_line_width(5)
        for k in range(1, 4): c.new_path(); c.move_to(170, y0 - 330 + k * 20); c.curve_to(170 + k * 50, y0 - 300, 200 + k * 50, y0 - 100, 200 + k * 50, y0 + 20); c.stroke()
    if lab == "royal":
        poly(c, [(-230, y0 - 250), (230, y0 - 250), (230, y0 - 225), (-230, y0 - 225)], GOLD, 5)
        for x in (-220, 220): poly(c, [(x - 8, y0 - 225), (x + 8, y0 - 225), (x + 8, y0), (x - 8, y0)], GOLD, 4)
        for sd in (1, -1): c.new_path(); c.move_to(sd * 60, y0 - 225); c.curve_to(sd * 90, y0 - 150, sd * 80, y0 - 60, sd * 150, y0); c.line_to(sd * 215, y0); c.line_to(sd * 215, y0 - 225); c.close_path(); fill_stroke(c, (0.8, 0.2, 0.25), 5)
        thing(c, "crown", 0, y0 - 440, 0.3)
    if lab in ("flag", "hood", "royal"):
        c.set_source_rgb(*INK); c.set_line_width(6); c.new_path(); c.move_to(0, y0 - 440); c.line_to(0, y0 - 560); c.stroke()
        w = math.sin(t * 5) * 10; poly(c, [(0, y0 - 560), (90, y0 - 545 + w), (0, y0 - 510)], (0.85, 0.15, 0.15), 4)
    if lab == "coop":
        for k in range(2): thing(c, "chicken", -80 + k * 160, 0, 0.5, t + k)


def _green_dress(c, t, lab):       # bright arsenic-green crinoline ball gown on a dress form
    g = (0.22, 0.78, 0.35)
    c.new_path(); c.move_to(-60, -430); c.curve_to(-70, -330, -90, -290, -100, -270); c.curve_to(-260, -120, -280, -40, -280, 0); c.line_to(280, 0)
    c.curve_to(280, -40, 260, -120, 100, -270); c.curve_to(90, -290, 70, -330, 60, -430); c.close_path(); fill_stroke(c, g, 7)
    for k in range(3): c.set_source_rgb(*shade(g, 0.75)); c.set_line_width(6); c.new_path(); c.move_to(-250 + k * 20, -40 - k * 60); c.curve_to(-80, -20 - k * 60, 80, -20 - k * 60, 250 - k * 20, -40 - k * 60); c.stroke()
    blob(c, [(-60, -430), (0, -470), (60, -430), (40, -400), (-40, -400)], g, 6, 0.5)
    poly(c, [(-8, -470), (8, -470), (8, -520), (-8, -520)], (0.5, 0.35, 0.2), 4); ellipse(c, 0, -530, 30, 20, (0.5, 0.35, 0.2), 4)
    for k in range(6): star(c, -200 + k * 80, -100 - (k % 3) * 90, 10, (0.8, 1, 0.8), 0.8)


def _green_paper(c, t, lab):       # roll of green leafy wallpaper; label "flowers" = artificial green leaf wreath
    g = (0.2, 0.7, 0.35)
    if lab == "flowers":
        for k in range(12):
            a = k * 0.52; x, y = math.cos(a) * 150, -170 + math.sin(a) * 110
            blob(c, [(x, y - 40), (x + 30, y), (x, y + 40), (x - 30, y)], g, 4, 0.6)
        for k in range(5): ellipse(c, math.cos(k * 1.25) * 120, -170 + math.sin(k * 1.25) * 85, 22, 22, (0.95, 0.95, 0.9), 4)
        return
    poly(c, [(-120, -420), (120, -420), (120, 0), (-120, 0)], g, 6)
    for r in range(4):
        for k in range(2):
            x, y = -60 + k * 120, -360 + r * 100
            blob(c, [(x, y - 35), (x + 25, y), (x, y + 35), (x - 25, y)], (0.1, 0.5, 0.25), 3, 0.6)
    ellipse(c, 0, -420, 120, 26, (0.15, 0.6, 0.3), 6)
    c.new_path(); c.move_to(120, -40); c.curve_to(220, -20, 280, -30, 330, 0); c.line_to(120, 0); c.close_path(); fill_stroke(c, g, 5)


def _skeleton(c, x, y, s, t, dress=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    bone = (0.97, 0.95, 0.88)
    if dress:
        c.new_path(); c.move_to(-25, -200); c.curve_to(-40, -120, -130, -40, -140, 0); c.line_to(140, 0); c.curve_to(130, -40, 40, -120, 25, -200); c.close_path(); fill_stroke(c, (0.22, 0.78, 0.35), 5)
    else:
        for sd in (1, -1):
            c.set_source_rgb(*INK); c.set_line_width(20); c.new_path(); c.move_to(sd * 15, -150); c.line_to(sd * 30, 0); c.stroke()
            c.set_source_rgb(*bone); c.set_line_width(10); c.new_path(); c.move_to(sd * 15, -150); c.line_to(sd * 30, 0); c.stroke()
        poly(c, [(-45, -220), (45, -220), (40, -140), (-40, -140)], (0.15, 0.15, 0.18), 5)
    for k in range(4):
        c.set_source_rgb(*INK); c.set_line_width(14); c.new_path(); c.move_to(-30, -330 + k * 30); c.line_to(30, -330 + k * 30); c.stroke()
        c.set_source_rgb(*bone); c.set_line_width(7); c.new_path(); c.move_to(-30, -330 + k * 30); c.line_to(30, -330 + k * 30); c.stroke()
    for sd in (1, -1):
        a = math.sin(t * 4) * 0.3
        c.set_source_rgb(*INK); c.set_line_width(18); c.new_path(); c.move_to(sd * 30, -330); c.line_to(sd * 90, -260 + sd * a * 60); c.line_to(sd * 110, -380); c.stroke()
        c.set_source_rgb(*bone); c.set_line_width(9); c.new_path(); c.move_to(sd * 30, -330); c.line_to(sd * 90, -260 + sd * a * 60); c.line_to(sd * 110, -380); c.stroke()
    ellipse(c, 0, -400, 52, 56, bone, 6)
    for sd in (1, -1): ellipse(c, sd * 20, -405, 14, 16, INK, 2)
    c.set_source_rgb(*INK); c.set_line_width(4)
    for k in range(5): c.new_path(); c.move_to(-20 + k * 10, -372); c.line_to(-20 + k * 10, -360); c.stroke()
    c.restore()


def _waltz_print(c, t, lab):       # framed "Arsenic Waltz" print: two skeletons in evening dress dancing
    poly(c, [(-280, 0), (280, 0), (280, -560), (-280, -560)], GOLD, 8)
    poly(c, [(-245, -35), (245, -35), (245, -525), (-245, -525)], (0.93, 0.9, 0.8), 6)
    c.save(); c.rectangle(-245, -525, 490, 490); c.clip()
    _skeleton(c, -70, -60, 0.95, t, False); _skeleton(c, 80, -60, 0.9, t + 1, True)
    c.restore()


def _monkey_closet(c, t, lab):     # Victorian flush toilet: mahogany seat box, blue-and-white bowl, high cistern with a pull chain
    poly(c, [(-190, -230), (190, -230), (190, 0), (-190, 0)], (0.5, 0.26, 0.14), 7)
    ellipse(c, 0, -232, 170, 40, (0.55, 0.3, 0.16), 7); ellipse(c, 0, -236, 110, 24, (0.95, 0.96, 0.98), 5)
    for k in range(5): ellipse(c, -70 + k * 35, -236, 8, 5, (0.2, 0.35, 0.75), 2)
    poly(c, [(-150, -700), (150, -700), (150, -600), (-150, -600)], (0.55, 0.55, 0.58), 6)
    c.set_source_rgb(*INK); c.set_line_width(14); c.new_path(); c.move_to(-120, -600); c.line_to(-120, -250); c.stroke()
    c.set_source_rgb(0.75, 0.75, 0.78); c.set_line_width(7); c.new_path(); c.move_to(-120, -600); c.line_to(-120, -250); c.stroke()
    sw = math.sin(t * 2) * 8
    c.set_source_rgb(0.6, 0.6, 0.62); c.set_line_width(5); c.new_path(); c.move_to(120, -600); c.line_to(120 + sw, -420); c.stroke()
    ellipse(c, 120 + sw, -410, 16, 22, (0.55, 0.3, 0.16), 4)


def _penny_kit(c, t, lab):         # what a penny bought: towel on a hook, a comb, a shoe-shine brush
    poly(c, [(-260, -330), (-100, -330), (-100, -60), (-260, -60)], (0.97, 0.97, 0.95), 6)
    for k in range(3): c.set_source_rgb(0.75, 0.2, 0.2); c.set_line_width(8); c.new_path(); c.move_to(-260, -110 - k * 20); c.line_to(-100, -110 - k * 20); c.stroke()
    ellipse(c, -180, -345, 14, 14, GOLD, 4)
    thing(c, "comb", 20, -40, 0.9)
    poly(c, [(120, -90), (290, -90), (290, -40), (120, -40)], (0.5, 0.3, 0.16), 5)
    c.set_source_rgb(*INK); c.set_line_width(4)
    for k in range(12): c.new_path(); c.move_to(128 + k * 14, -40); c.line_to(128 + k * 14, -5); c.stroke()


def _penny(c, t, lab):             # big copper penny; label "1d" default
    ellipse(c, 0, -150, 150, 150, (0.78, 0.45, 0.25), 8); ellipse(c, 0, -150, 122, 122, (0.85, 0.52, 0.3), 4)
    blob(c, [(-30, -230), (30, -235), (55, -170), (40, -100), (-35, -95), (-55, -160)], (0.7, 0.38, 0.2), 4, 0.5)
    c.select_font_face("DM Serif Display"); c.set_font_size(60); c.set_source_rgb(0.35, 0.17, 0.08); txt = lab or "ONE PENNY"
    tw = c.text_extents(txt).x_advance
    if tw > 220: c.set_font_size(60 * 220 / tw); tw = 220
    c.move_to(-tw / 2, -50); c.show_text(txt)
    _glint(c, -80, -220, 18)


def _penny_lick(c, t, lab):        # thick conical penny-lick glass on a foot; label "empty", "dirty" (germs), "lick" (smeared), "" with a scoop
    gl = (0.82, 0.93, 0.98)
    if lab not in ("empty", "dirty", "lick"):
        ellipse(c, 0, -255, 95, 70, (0.98, 0.94, 0.82), 6); ellipse(c, -30, -280, 25, 15, (1, 1, 0.95), 0)
    c.new_path(); c.move_to(-120, -230); c.line_to(120, -230); c.line_to(45, -90); c.line_to(-45, -90); c.close_path()
    c.set_source_rgba(*gl, 0.85); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.new_path(); c.move_to(-70, -225); c.line_to(70, -225); c.line_to(20, -190); c.line_to(-20, -190); c.close_path(); c.set_source_rgba(0.98, 0.94, 0.82, 0.9 if lab != "empty" else 0); c.fill()
    poly(c, [(-45, -90), (45, -90), (55, -30), (-55, -30)], gl, 6)
    ellipse(c, 0, -20, 110, 24, gl, 6)
    _glint(c, -70, -200, 16)
    if lab == "lick":
        c.set_source_rgba(0.98, 0.92, 0.75, 0.9); c.set_line_width(14); c.new_path(); c.move_to(-60, -215); c.curve_to(-20, -200, 10, -235, 55, -210); c.stroke()
    if lab == "dirty":
        for k in range(6):
            x, y = -90 + k * 36, -260 - (k % 2) * 50 + math.sin(t * 3 + k) * 10
            blob(c, [(x - 20, y), (x, y - 22), (x + 22, y), (x, y + 20)], (0.45, 0.75, 0.3), 4, 0.6)
            ellipse(c, x - 6, y - 4, 4, 4, INK, 0); ellipse(c, x + 6, y - 4, 4, 4, INK, 0)


def _ice_cart(c, t, lab):          # hokey-pokey ice cream barrow with a striped canopy and tubs
    poly(c, [(-260, -260), (260, -260), (260, -90), (-260, -90)], (0.85, 0.75, 0.55), 7)
    for k in range(3): ellipse(c, -150 + k * 150, -270, 55, 18, (0.75, 0.75, 0.8), 5)
    for x in (-230, 230): c.set_source_rgb(*INK); c.set_line_width(10); c.new_path(); c.move_to(x, -260); c.line_to(x, -520); c.stroke()
    for k in range(6):
        colr = (0.85, 0.2, 0.2) if k % 2 == 0 else (0.98, 0.96, 0.9)
        poly(c, [(-280 + k * 93, -520), (-280 + (k + 1) * 93, -520), (-280 + (k + 1) * 93, -470), (-280 + k * 93, -470)], colr, 5)
    poly(c, [(-300, -520), (300, -520), (250, -590), (-250, -590)], (0.85, 0.2, 0.2), 6)
    c.select_font_face("Bebas Neue"); c.set_font_size(62); c.set_source_rgb(0.6, 0.15, 0.1); txt = lab or "ICES 1d"; tw = c.text_extents(txt).x_advance
    c.move_to(-tw / 2, -150); c.show_text(txt)
    for x in (-180, 180): ellipse(c, x, -60, 60, 60, (0.5, 0.32, 0.18), 7); ellipse(c, x, -60, 12, 12, INK, 2)


def _waffle_cone(c, t, lab):       # modern ice cream cone
    poly(c, [(-90, -250), (90, -250), (0, 0)], (0.88, 0.65, 0.35), 7)
    c.save(); c.new_path(); c.move_to(-86, -248); c.line_to(86, -248); c.line_to(0, -6); c.close_path(); c.clip()
    c.set_source_rgb(*shade((0.88, 0.65, 0.35), 0.7)); c.set_line_width(4)
    for k in range(-3, 4): c.new_path(); c.move_to(k * 30 - 40, -250); c.line_to(k * 15 + 20, -60); c.stroke()
    for k in range(-3, 4): c.new_path(); c.move_to(k * 30 + 40, -250); c.line_to(k * 15 - 20, -60); c.stroke()
    c.restore()
    ellipse(c, 0, -300, 110, 85, (0.98, 0.75, 0.8), 7); ellipse(c, -35, -330, 28, 16, (1, 0.9, 0.92), 0)


def _germs(c, t, lab):             # cartoon germs (label "tb" = red-ish)
    colr = (0.45, 0.75, 0.3) if lab != "tb" else (0.85, 0.4, 0.4)
    for k, (x, y, r) in enumerate(((-150, -150, 60), (40, -230, 75), (170, -110, 55), (-30, -60, 45))):
        y += math.sin(t * 3 + k) * 12; pts = [(x + math.cos(a * 0.785) * r * (1.15 if a % 2 else 0.9), y + math.sin(a * 0.785) * r * (1.15 if a % 2 else 0.9)) for a in range(8)]
        blob(c, pts, colr, 5, 0.6)
        ellipse(c, x - r * 0.3, y - r * 0.15, r * 0.14, r * 0.18, (1, 1, 1), 3); ellipse(c, x + r * 0.3, y - r * 0.15, r * 0.14, r * 0.18, (1, 1, 1), 3)
        ellipse(c, x - r * 0.3, y - r * 0.12, r * 0.06, r * 0.08, INK, 0); ellipse(c, x + r * 0.3, y - r * 0.12, r * 0.06, r * 0.08, INK, 0)
        c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.arc(x, y + r * 0.2, r * 0.3, 0.3, math.pi - 0.3); c.stroke()


def _rinse_bucket(c, t, lab):      # bucket of murky water with a grey rag hanging over the rim
    thing(c, "bucket", 0, 0, 1.0)
    ellipse(c, 0, -205, 120, 22, (0.55, 0.5, 0.35), 4)
    blob(c, [(60, -230), (130, -225), (150, -150), (120, -80), (95, -140), (70, -200)], (0.6, 0.6, 0.58), 5, 0.5)


def _crystal_hall(c, W, H, rnd, t):  # inside the Crystal Palace, 1851: glass and iron vault, elm tree, fountain, flags
    _vgrad(c, W, 0, H * 0.66, (0.78, 0.9, 0.98), (0.92, 0.96, 0.98))
    c.set_source_rgb(*INK); c.set_line_width(6)
    for k in range(-2, 14):
        c.new_path(); c.arc(W * 0.5, H * 0.66, W * 0.62, math.pi, 2 * math.pi); c.stroke() if k == -2 else None
        x = W * k / 12; c.new_path(); c.move_to(x, 0); c.line_to(x, H * 0.66); c.set_line_width(4); c.stroke()
    for k in range(1, 6): c.new_path(); c.move_to(0, H * 0.66 * k / 6); c.line_to(W, H * 0.66 * k / 6); c.set_line_width(3); c.stroke()
    c.set_source_rgba(0.2, 0.4, 0.75, 1); c.set_line_width(14)
    for x in (W * 0.1, W * 0.9): c.new_path(); c.move_to(x, H * 0.66); c.line_to(x, H * 0.05); c.stroke()
    for k in range(5):
        colr = [(0.8, 0.15, 0.15), (0.15, 0.3, 0.7), (0.95, 0.8, 0.2), (0.2, 0.6, 0.3), (0.95, 0.95, 0.95)][k]
        w = math.sin(t * 2 + k) * 6; poly(c, [(W * (0.2 + k * 0.15), H * 0.08), (W * (0.26 + k * 0.15), H * 0.08 + w), (W * (0.26 + k * 0.15), H * 0.16 + w), (W * (0.2 + k * 0.15), H * 0.16)], colr, 3)
    ellipse(c, W * 0.5, H * 0.3, W * 0.12, H * 0.16, (0.35, 0.6, 0.3), 5); poly(c, [(W * 0.49, H * 0.42), (W * 0.51, H * 0.42), (W * 0.515, H * 0.66), (W * 0.485, H * 0.66)], (0.45, 0.3, 0.18), 4)
    _light_rays(c, W, H, W * 0.3, 0, 4, 0.12, t)
    _floor(c, W, H, H * 0.66, (0.75, 0.62, 0.45), "planks")


def _seaside(c, W, H, rnd, t):     # Victorian beach: sky, sea, sand, distant bathing machines, pier
    _vgrad(c, W, 0, H * 0.45, (0.55, 0.78, 0.95), (0.85, 0.92, 0.97))
    for k in range(3): ellipse(c, W * (0.2 + k * 0.3) + math.sin(t * 0.3 + k) * 20, H * (0.12 + 0.04 * k), W * 0.07, H * 0.035, (1, 1, 1), 3)
    poly(c, [(0, H * 0.45), (W, H * 0.45), (W, H * 0.66), (0, H * 0.66)], (0.25, 0.55, 0.75), 4)
    c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(5)
    for k in range(8):
        y = H * (0.5 + 0.02 * k); x0 = ((k * 211 + t * 30) % W)
        c.new_path(); c.move_to(x0, y); c.curve_to(x0 + 30, y - 8, x0 + 60, y - 8, x0 + 90, y); c.stroke()
    poly(c, [(W * 0.7, H * 0.43), (W, H * 0.43), (W, H * 0.45), (W * 0.7, H * 0.45)], (0.5, 0.35, 0.22), 3)
    for k in range(8): poly(c, [(W * (0.71 + k * 0.04), H * 0.45), (W * (0.715 + k * 0.04), H * 0.45), (W * (0.715 + k * 0.04), H * 0.52), (W * (0.71 + k * 0.04), H * 0.52)], (0.45, 0.3, 0.2), 2)
    for k in range(3):
        c.save(); c.translate(W * (0.15 + k * 0.17), H * 0.58); c.scale(H / 4200, H / 4200); _bathing_machine(c, t, "flag"); c.restore()
    c.new_path(); c.move_to(0, H * 0.64)
    for k in range(9): c.line_to(W * k / 8, H * (0.63 + 0.01 * math.sin(k * 1.7)))
    c.line_to(W, H); c.line_to(0, H); c.close_path(); fill_stroke(c, (0.93, 0.83, 0.6), 4)
    for _ in range(40): c.set_source_rgba(0.75, 0.62, 0.4, 0.6); c.new_path(); c.arc(rnd.uniform(0, W), rnd.uniform(H * 0.68, H), 3, 0, 7); c.fill()


def _fern_dell(c, W, H, rnd, t):   # Devon: mossy rocky cliff on the left, ferny valley, stream
    _vgrad(c, W, 0, H * 0.6, (0.62, 0.8, 0.92), (0.88, 0.93, 0.9))
    for k in range(3):
        c.new_path(); c.move_to(0, H * (0.5 + 0.05 * k))
        for j in range(9): c.line_to(W * j / 8, H * (0.45 + 0.05 * k + 0.04 * math.sin(j * 1.3 + k)))
        c.line_to(W, H); c.line_to(0, H); c.close_path(); fill_stroke(c, [(0.5, 0.7, 0.45), (0.4, 0.62, 0.35), (0.32, 0.55, 0.3)][k], 4)
    poly(c, [(0, 0), (W * 0.22, 0), (W * 0.28, H * 0.3), (W * 0.24, H * 0.55), (W * 0.3, H * 0.75), (0, H * 0.75)], (0.55, 0.52, 0.48), 6)
    c.set_source_rgb(*INK); c.set_line_width(4)
    for k in range(6): c.new_path(); c.move_to(W * 0.02, H * (0.1 + k * 0.11)); c.line_to(W * (0.15 + 0.04 * (k % 2)), H * (0.13 + k * 0.11)); c.stroke()
    for k in range(5): c.save(); c.translate(W * (0.05 + k * 0.05), H * (0.2 + k * 0.12)); c.scale(H / 3000, H / 3000); _fern(c, t + k, "wild"); c.restore()
    blob(c, [(W * 0.35, H), (W * 0.5, H * 0.7), (W * 0.62, H * 0.66), (W * 0.58, H * 0.75), (W * 0.5, H)], (0.45, 0.7, 0.85), 4, 0.4)
    for k in range(4): c.save(); c.translate(W * (0.7 + k * 0.08), H * (0.9 + (k % 2) * 0.05)); c.scale(H / 2200, H / 2200); _fern(c, t + k, "wild"); c.restore()


EXTRA_THINGS.update({"fern": _fern, "wardian_case": _wardian_case, "chrysalis_bottle": _chrysalis_bottle, "fern_china": _fern_china, "moustache_cup": _moustache_cup,
                     "wax_tin": _wax_tin, "cracker": _cracker, "snap_strips": _snap_strips, "love_note": _love_note, "paper_hat": _paper_hat, "bathing_machine": _bathing_machine,
                     "green_dress": _green_dress, "green_paper": _green_paper, "waltz_print": _waltz_print, "monkey_closet": _monkey_closet, "penny_kit": _penny_kit,
                     "penny": _penny, "penny_lick": _penny_lick, "ice_cart": _ice_cart, "waffle_cone": _waffle_cone, "germs": _germs, "rinse_bucket": _rinse_bucket})
EXTRA_BGS.update({"crystal_hall": _crystal_hall, "seaside": _seaside, "fern_dell": _fern_dell})
LOOKS.update({
    "kingsley": dict(outfit="victorian", cloth="black", cloth2="white", skin="light", hair="receding", haircol="brown", beard="brown", female=False),
    "nathaniel_ward": dict(outfit="victorian", cloth=(0.35, 0.3, 0.25), cloth2="cream", skin="light", hair="short", haircol="grey", female=False),
    "fern_lady": dict(outfit="gown", cloth=(0.55, 0.25, 0.45), cloth2="cream", skin="light", hair="bun", haircol="brown", female=True),
    "fern_lady_2": dict(outfit="gown", cloth=(0.3, 0.45, 0.65), cloth2="cream", skin="fair", hair="bun", haircol="auburn", female=True),
    "fern_lady_3": dict(outfit="gown", cloth=(0.75, 0.55, 0.25), cloth2="cream", skin="light", hair="bun", haircol="blonde", female=True),
    "victoria_young": dict(outfit="gown", cloth=(0.3, 0.4, 0.7), cloth2="cream", skin="light", hair="bun", haircol="brown", head="tiara", jewel="pearls", female=True),
    "victoria_bathing": dict(outfit="gown", cloth=(0.2, 0.25, 0.45), cloth2=(0.2, 0.25, 0.45), skin="light", hair="bun", haircol="brown", head="cap", headcloth=(0.2, 0.25, 0.45), female=True),
    "martha_gunn": dict(outfit="gown", cloth=(0.25, 0.25, 0.3), cloth2="cream", skin="tan", hair="bun", haircol="grey", head="cap", female=True, body="broad"),
    "dipper": dict(outfit="gown", cloth=(0.45, 0.3, 0.25), cloth2="cream", skin="tan", hair="bun", haircol="brown", head="cap", female=True, body="broad"),
    "harvey_adams": dict(outfit="victorian", cloth=(0.45, 0.35, 0.25), cloth2="white", skin="light", hair="short", haircol="brown", beard="brown", female=False),
    "moustache_man": dict(outfit="victorian", cloth="navy", cloth2="white", skin="light", hair="short", haircol="black", beard="black", head="tophat", female=False),
    "moustache_man_2": dict(outfit="victorian", cloth=(0.5, 0.2, 0.2), cloth2="white", skin="fair", hair="receding", haircol="auburn", beard="auburn", female=False),
    "tom_smith": dict(outfit="victorian", cloth=(0.35, 0.2, 0.15), cloth2="white", skin="light", hair="short_curly", haircol="brown", beard="brown", female=False),
    "walter_smith": dict(outfit="victorian", cloth=(0.2, 0.35, 0.3), cloth2="white", skin="light", hair="short", haircol="brown", female=False),
    "matilda": dict(outfit="gown", cloth="grey", cloth2="white", skin="fair", hair="bun", haircol="brown", head="cap", female=True),
    "william_morris": dict(outfit="victorian", cloth=(0.25, 0.3, 0.5), cloth2="white", skin="light", hair="short_curly", haircol="grey", beard="grey", female=False),
    "jennings": dict(outfit="victorian", cloth="black", cloth2="white", skin="light", hair="receding", haircol="black", beard="black", head="tophat", female=False),
    "visitor_1851": dict(outfit="victorian", cloth=(0.4, 0.35, 0.2), cloth2="cream", skin="fair", hair="short", haircol="brown", head="tophat", female=False),
    "visitor_1851b": dict(outfit="gown", cloth=(0.7, 0.3, 0.3), cloth2="cream", skin="light", hair="bun", haircol="black", female=True),
    "ice_jack": dict(outfit="peasant", cloth="white", cloth2=(0.3, 0.3, 0.35), skin="olive", hair="short", haircol="black", beard="black", head="flat_cap", female=False),
    "street_kid": dict(outfit="peasant", cloth=(0.5, 0.4, 0.3), cloth2="brown", skin="light", hair="short", haircol="brown", head="flat_cap", female=False),
    "street_kid_2": dict(outfit="gown", cloth=(0.45, 0.5, 0.6), cloth2="cream", skin="fair", hair="braids", haircol="blonde", female=True),
    "carlo_gatti": dict(outfit="victorian", cloth=(0.3, 0.2, 0.15), cloth2="white", skin="olive", hair="short", haircol="black", beard="black", female=False),
    "agnes_marshall": dict(outfit="gown", cloth=(0.35, 0.15, 0.3), cloth2="cream", skin="light", hair="bun", haircol="black", jewel="pearls", female=True),
})
def _cone_held(c, t, lab): c.scale(0.45, 0.45); c.translate(0, 120); _waffle_cone(c, t, lab)
def _lick_held(c, t, lab): c.scale(0.6, 0.6); c.translate(0, 60); _penny_lick(c, t, lab)
EXTRA_THINGS.update({"cone_held": _cone_held, "lick_held": _lick_held})


# ---- Added 2 Jan 2027 Shorts (Montgolfier balloon animals, Versailles 1783) ----
def _sheep(c, t, lab):              # fluffy sheep; label "kick" = back leg kicking out, "hero" = medal ribbon, "scared"
    kick = lab == "kick"
    for k, lx in enumerate((-70, -35, 45, 75)):
        if kick and k == 0: poly(c, [(-80, -95), (-66, -105), (-170, -60), (-180, -75)], (0.25, 0.22, 0.2), 4)
        else: poly(c, [(lx - 9, -100), (lx + 9, -100), (lx + 8, 0), (lx - 8, 0)], (0.25, 0.22, 0.2), 4)
    for k in range(9):
        a = k / 9 * 2 * math.pi; ellipse(c, 95 * math.cos(a) * 0.95, -140 + 48 * math.sin(a), 46, 40, (0.97, 0.96, 0.92), 5)
    ellipse(c, 0, -140, 100, 52, (0.97, 0.96, 0.92), 0, stroke=False)
    ellipse(c, 120, -190, 42, 36, (0.25, 0.22, 0.2), 5)
    ellipse(c, 95, -222, 16, 9, (0.25, 0.22, 0.2), 4)
    for ex in (112, 135):
        ellipse(c, ex, -198, 9 if lab != "scared" else 12, 10 if lab != "scared" else 13, (1, 1, 1), 3); ellipse(c, ex + 2, -197, 4, 4, INK, 0, stroke=False)
    for k in range(3): ellipse(c, 95 + k * 20, -232, 18, 14, (0.97, 0.96, 0.92), 4)
    if lab == "hero":
        poly(c, [(60, -150), (80, -150), (90, -95), (70, -105), (50, -95)], (0.2, 0.35, 0.8), 3)
        ellipse(c, 70, -85, 22, 22, (0.98, 0.8, 0.2), 4)


def _duck(c, t, lab):               # white farm duck
    c.set_source_rgb(0.95, 0.6, 0.15); c.set_line_width(8)
    for lx in (-15, 20): c.new_path(); c.move_to(lx, -40); c.line_to(lx, -4); c.move_to(lx - 18, 0); c.line_to(lx + 20, 0); c.stroke()
    blob(c, [(-110, -110), (-60, -150), (40, -150), (90, -110), (60, -45), (-40, -40), (-100, -70)], (0.97, 0.97, 0.95), 6, 0.45)
    blob(c, [(-70, -110), (0, -130), (40, -100), (-10, -75)], (0.9, 0.9, 0.88), 4)
    blob(c, [(40, -140), (50, -230), (110, -240), (120, -170), (80, -130)], (0.97, 0.97, 0.95), 6, 0.45)
    poly(c, [(112, -215), (170, -205), (165, -190), (112, -192)], (0.96, 0.62, 0.15), 4)
    ellipse(c, 92, -212, 10, 11, (1, 1, 1), 3); ellipse(c, 94, -211, 5, 5, INK, 0, stroke=False)


def _wicker_cage(c, t, lab, w=150, h=170):   # round wicker basket-cage; label "animals" = sheep/duck/rooster inside, "broken" = smashed open
    if lab == "animals":
        c.save(); c.translate(-45, -10); c.scale(0.6, 0.6); _sheep(c, t, "scared"); c.restore()
        c.save(); c.translate(75, -12); c.scale(0.42, 0.42); _duck(c, t, None); c.restore()
        c.save(); c.translate(10, -12); c.scale(0.38, 0.38); thing(c, "rooster", 0, 0, 1.0, t); c.restore()
    if lab == "broken":
        poly(c, [(-w, 0), (w, 0), (w * 0.9, -h * 0.45), (-w * 0.95, -h * 0.5)], (0.78, 0.6, 0.32), 6)
        for k in range(6): _line(c, [(-w + k * w * 0.38, -8), (-w + k * w * 0.38 + 25, -h * 0.48 - (k % 2) * 30)], 5, (0.55, 0.4, 0.2))
        return
    ellipse(c, 0, -h, w, 28, (0.75, 0.58, 0.3), 6)
    c.set_source_rgb(0.5, 0.36, 0.18); c.set_line_width(6)
    for k in range(9):
        x = -w + k * w / 4; c.new_path(); c.move_to(x, -h); c.line_to(x * 0.97, -4); c.stroke()
    _line(c, [(-w, -h * 0.5), (w, -h * 0.5)], 6, (0.5, 0.36, 0.18))
    _line(c, [(-w, -4), (w, -4)], 10, (0.55, 0.4, 0.2))


def _balloon(c, t, lab):            # Montgolfier "Reveillon" balloon: blue with gold decorations, cage hanging below
    sw = 6 * math.sin(t * 1.3)
    c.save(); c.translate(sw, 0)
    _line(c, [(-140, -175), (-120, -330)], 4, INK); _line(c, [(140, -175), (120, -330)], 4, INK); _line(c, [(0, -175), (0, -330)], 4, INK)
    _wicker_cage(c, t, "animals")
    if lab == "rip": poly(c, [(-130, -330), (130, -330), (160, -420), (-160, -420)], (0.2, 0.25, 0.55), 6)
    else:
        poly(c, [(-120, -330), (120, -330), (150, -420), (-150, -420)], (0.2, 0.25, 0.55), 6)
    blob(c, [(-150, -420), (-330, -620), (-380, -900), (-280, -1130), (0, -1210), (280, -1130), (380, -900), (330, -620), (150, -420)], (0.18, 0.3, 0.72), 8, 0.42)
    for k, yy in enumerate((-520, -700, -900, -1080)):
        wd = [230, 340, 370, 250][k]
        c.set_source_rgb(0.96, 0.78, 0.22); c.set_line_width(16); c.new_path(); c.move_to(-wd, yy); c.curve_to(-wd / 2, yy + 30, wd / 2, yy + 30, wd, yy); c.stroke()
    for k in range(5):
        a = -0.9 + k * 0.45; ellipse(c, 250 * math.sin(a), -800 + 40 * math.cos(a * 2), 26, 26, (0.96, 0.78, 0.22), 4)
    c.select_font_face("Bebas Neue"); c.set_font_size(70); c.set_source_rgb(0.96, 0.78, 0.22)
    ellipse(c, 0, -960, 70, 70, (0.96, 0.78, 0.22), 5); ellipse(c, 0, -960, 40, 40, (0.88, 0.5, 0.15), 4)
    if lab == "rip":
        blob(c, [(180, -950), (290, -990), (270, -860), (200, -880)], (0.12, 0.12, 0.2), 5)
    c.restore()


def _bonfire(c, t, lab):            # smoky bonfire of straw, wool, old shoes and rotten meat
    for k in range(7):
        poly(c, [(-180 + k * 55, 0), (-160 + k * 55, -120 - (k % 3) * 20), (-130 + k * 55, 0)], (0.9, 0.78, 0.35), 3)
    c.save(); c.translate(-90, -50); c.rotate(-0.3); _shoe(c); c.restore()
    c.save(); c.translate(100, -60); c.rotate(0.4); _shoe(c); c.restore()
    blob(c, [(-20, -60), (50, -90), (90, -50), (40, -20), (-30, -25)], (0.6, 0.45, 0.35), 5)
    ellipse(c, 20, -55, 14, 10, (0.85, 0.8, 0.7), 3)
    for k in range(3):
        fl = 30 * math.sin(t * 6 + k)
        blob(c, [(-120 + k * 90, -60), (-90 + k * 90, -220 - fl), (-40 + k * 90, -320 + fl), (-10 + k * 90, -200), (20 + k * 90, -60)], (0.98, 0.55 + k * 0.1, 0.15), 5, 0.4)
    for k in range(4):
        ellipse(c, -40 + 30 * math.sin(t + k), -380 - k * 130, 110 + k * 30, 70 + k * 20, (0.45, 0.43, 0.42), 0, stroke=False)


def _shoe(c):
    blob(c, [(-70, 0), (-70, -50), (-20, -55), (10, -30), (70, -25), (80, 0)], (0.35, 0.22, 0.12), 5)
    ellipse(c, -45, -50, 18, 6, (0.2, 0.12, 0.06), 0, stroke=False)


def _old_shoes(c, t, lab):
    c.save(); c.translate(-70, 0); c.scale(1.4, 1.4); _shoe(c); c.restore()
    c.save(); c.translate(80, -10); c.rotate(0.2); c.scale(1.3, 1.3); _shoe(c); c.restore()


def _rotten_meat(c, t, lab):
    blob(c, [(-150, 0), (-130, -90), (0, -130), (140, -80), (160, 0)], (0.55, 0.5, 0.35), 6)
    blob(c, [(-90, -50), (-40, -100), (60, -95), (100, -40)], (0.6, 0.35, 0.3), 5)
    ellipse(c, 60, -60, 26, 20, (0.92, 0.88, 0.78), 4)
    for k in range(3): ellipse(c, -60 + k * 60, -40, 10, 7, (0.35, 0.5, 0.2), 0, stroke=False)


def _bg_balloon_sky(c, W, H, rnd, t):   # open sky over Versailles, clouds, tiny palace far below
    _vgrad(c, W, 0, H, (0.45, 0.72, 0.95), (0.85, 0.93, 0.98))
    for k in range(6):
        cx, cy = rnd.uniform(0, W), rnd.uniform(H * 0.05, H * 0.7)
        for j in range(4): ellipse(c, cx + j * W * 0.05 + 20 * math.sin(t * 0.3), cy + (j % 2) * 20, W * 0.07, W * 0.045, (1, 1, 1), 0, stroke=False)
    poly(c, [(0, H * 0.88), (W, H * 0.86), (W, H), (0, H)], (0.45, 0.65, 0.35), 4)
    for k in range(5): poly(c, [(W * (0.3 + k * 0.08), H * 0.87), (W * (0.34 + k * 0.08), H * 0.87), (W * (0.34 + k * 0.08), H * 0.85), (W * (0.3 + k * 0.08), H * 0.85)], (0.95, 0.88, 0.7), 2)


def _bg_woods(c, W, H, rnd, t):         # Wood of Vaucresson clearing
    _vgrad(c, W, 0, H * 0.7, (0.6, 0.8, 0.95), (0.85, 0.92, 0.9))
    for k in range(9):
        x = rnd.uniform(0, W); h = rnd.uniform(H * 0.35, H * 0.6)
        poly(c, [(x - 18, H * 0.75), (x + 18, H * 0.75), (x + 12, H * 0.75 - h * 0.5), (x - 12, H * 0.75 - h * 0.5)], (0.45, 0.3, 0.18), 3)
        for j in range(3): ellipse(c, x + (j - 1) * 60, H * 0.75 - h * 0.6 - (j % 2) * 60, 110, 90, (0.25 + rnd.uniform(0, 0.1), 0.5 + rnd.uniform(0, 0.15), 0.25), 4)
    poly(c, [(0, H * 0.72), (W, H * 0.7), (W, H), (0, H)], (0.42, 0.62, 0.3), 4)
    for k in range(30): ellipse(c, rnd.uniform(0, W), rnd.uniform(H * 0.74, H), 14, 6, (0.35, 0.55, 0.25), 0, stroke=False)


EXTRA_THINGS.update({"sheep": _sheep, "duck": _duck, "wicker_cage": _wicker_cage, "balloon": _balloon, "bonfire": _bonfire,
                     "old_shoes": _old_shoes, "rotten_meat": _rotten_meat})
EXTRA_BGS.update({"balloon_sky": _bg_balloon_sky, "woods": _bg_woods})
LOOKS.update({
    "montgolfier_joseph": dict(outfit="victorian", cloth=(0.35, 0.25, 0.2), cloth2="white", skin="light", hair="receding", haircol="brown", head="wig_white", female=False),
    "montgolfier_etienne": dict(outfit="victorian", cloth=(0.2, 0.3, 0.45), cloth2="white", skin="light", hair="short", haircol="brown", head="wig_white", female=False),
    "pilatre": dict(outfit="victorian", cloth=(0.55, 0.2, 0.2), cloth2="white", skin="light", hair="short", haircol="brown", female=False),
})


# ---- Added 2 Jan 2027 Shorts (Edison's "hello", Beethoven's 60 coffee beans) ----
def _old_phone(c, t, lab):          # 1870s wooden wall telephone: box, crank, bells, earpiece on a cord; label "ring" = ringing
    sh = 6 * math.sin(t * 40) if lab == "ring" else 0
    c.save(); c.translate(sh, 0)
    poly(c, [(-110, 0), (110, 0), (110, -330), (-110, -330)], (0.55, 0.32, 0.16), 7)
    poly(c, [(-85, -30), (85, -30), (85, -300), (-85, -300)], (0.62, 0.38, 0.2), 4)
    for bx in (-45, 45): ellipse(c, bx, -270, 34, 30, (0.85, 0.7, 0.3), 5); ellipse(c, bx, -270, 10, 9, (0.5, 0.4, 0.2), 0, stroke=False)
    ellipse(c, 0, -150, 40, 40, (0.2, 0.18, 0.18), 5); ellipse(c, 0, -150, 18, 18, (0.4, 0.38, 0.36), 0, stroke=False)
    _line(c, [(110, -200), (150, -200), (150, -150)], 8, (0.3, 0.3, 0.3)); ellipse(c, 150, -145, 12, 12, (0.15, 0.12, 0.1), 3)
    c.set_source_rgb(0.1, 0.1, 0.1); c.set_line_width(5); c.new_path(); c.move_to(-110, -120); c.curve_to(-180, -80, -200, -200, -170, -230); c.stroke()
    poly(c, [(-185, -230), (-155, -230), (-150, -290), (-190, -290)], (0.15, 0.13, 0.12), 4)
    c.restore()
    if lab == "ring":
        c.set_source_rgb(0.95, 0.75, 0.15); c.set_line_width(8)
        for k in range(3):
            for sx in (-1, 1): c.new_path(); c.arc(sx * 150, -270, 40 + k * 30, -0.6 if sx > 0 else math.pi - 0.6, 0.6 if sx > 0 else math.pi + 0.6); c.stroke()


def _phone_book(c, t, lab):         # thin 1878 directory card/booklet; label = lines separated by |
    poly(c, [(-170, 0), (170, 0), (170, -420), (-170, -420)], (0.93, 0.88, 0.75), 6)
    poly(c, [(-170, -420), (170, -420), (170, -370), (-170, -370)], (0.55, 0.25, 0.2), 4)
    lines = (lab or "DIRECTORY|50 NAMES").split("|")
    c.select_font_face("Bebas Neue")
    for k, ln in enumerate(lines):
        fs = 64 if k == 0 else 50; c.set_font_size(fs); tw = c.text_extents(ln).x_advance
        if tw > 300: c.set_font_size(fs * 300 / tw); tw = 300
        c.set_source_rgb(0.2, 0.15, 0.12); c.move_to(-tw / 2, -300 + k * 75); c.show_text(ln)


def _coffee_beans(c, t, lab):       # beans counted in neat rows on a dish; label = number shown (e.g. "60")
    ellipse(c, 0, -30, 250, 50, (0.95, 0.95, 0.92), 6)
    n = 0
    for r in range(5):
        for k in range(12):
            if n >= 60: break
            x = -200 + k * 36 + (r % 2) * 10; y = -55 + r * 13 - 30
            ellipse(c, x, y, 15, 10, (0.42, 0.24, 0.12), 2.5); n += 1
    if lab:
        c.select_font_face("Bebas Neue"); c.set_font_size(150); tw = c.text_extents(lab).x_advance
        c.move_to(-tw / 2, -140); c.text_path(lab); c.set_source_rgb(0, 0, 0); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(1, 0.86, 0.2); c.fill()


def _coffee_bean(c, t, lab):        # one big coffee bean (for counting close-ups)
    ellipse(c, 0, -110, 85, 110, (0.45, 0.26, 0.13), 7)
    c.set_source_rgb(0.2, 0.1, 0.05); c.set_line_width(9); c.new_path(); c.move_to(0, -210); c.curve_to(30, -150, -30, -70, 0, -10); c.stroke()


def _glass_coffee_maker(c, t, lab):  # glass coffee machine: flask over a spirit flame, glass globe on top
    poly(c, [(-120, 0), (120, 0), (100, -40), (-100, -40)], (0.5, 0.35, 0.2), 5)
    blob(c, [(-50, -40), (-20, -80), (20, -80), (50, -40)], (0.98, 0.6, 0.2), 3)
    ellipse(c, 0, -160, 95, 85, (0.75, 0.88, 0.95), 5); ellipse(c, 0, -135, 80, 50, (0.3, 0.15, 0.07), 0, stroke=False)
    poly(c, [(-18, -245), (18, -245), (18, -300), (-18, -300)], (0.75, 0.88, 0.95), 4)
    ellipse(c, 0, -370, 70, 75, (0.78, 0.9, 0.96), 5)
    for k in range(3): ellipse(c, -20 + k * 20, -200 - k * 25 - (t * 60 % 40), 7, 7, (1, 1, 1), 2)
    _glint(c, -40, -390, 14)


def _piano(c, t, lab):              # grand piano with music notes; label "coffee" = coffee spilled on it, "paper" = music sheets scattered
    poly(c, [(-300, -180), (220, -180), (320, -260), (300, -330), (-300, -330)], (0.12, 0.1, 0.1), 7)
    poly(c, [(-300, -180), (220, -180), (220, -130), (-300, -130)], (0.18, 0.15, 0.15), 5)
    poly(c, [(-290, -180), (100, -180), (100, -215), (-290, -215)], (0.97, 0.97, 0.95), 4)
    for k in range(14): _line(c, [(-290 + k * 28, -180), (-290 + k * 28, -215)], 2, INK)
    for k in range(10): poly(c, [(-275 + k * 38, -200), (-262 + k * 38, -200), (-262 + k * 38, -215), (-275 + k * 38, -215)], (0.1, 0.1, 0.1), 0)
    for lx in (-270, 190): poly(c, [(lx, -130), (lx + 30, -130), (lx + 22, 0), (lx + 8, 0)], (0.12, 0.1, 0.1), 5)
    poly(c, [(-80, -330), (60, -330), (50, -420), (-70, -420)], (0.95, 0.93, 0.85), 4)
    if lab == "coffee":
        blob(c, [(-150, -330), (-60, -340), (-20, -300), (-90, -280), (-170, -300)], (0.35, 0.18, 0.08), 3)
        c.save(); c.translate(-40, -335); c.rotate(1.3); thing(c, "cup", 0, 0, 0.5, t); c.restore()
    for k in range(3):
        y = -460 - k * 70 - 20 * math.sin(t * 2 + k); x = -160 + k * 150
        ellipse(c, x, y, 20, 15, INK, 0, stroke=False); _line(c, [(x + 18, y), (x + 18, y - 60)], 5, INK)


def _bg_beethoven_room(c, W, H, rnd, t):   # messy Vienna lodging: green walls, window, papers on the floor
    _vgrad(c, W, 0, H * 0.72, (0.55, 0.62, 0.45), (0.45, 0.5, 0.36))
    poly(c, [(W * 0.6, H * 0.12), (W * 0.9, H * 0.12), (W * 0.9, H * 0.45), (W * 0.6, H * 0.45)], (0.7, 0.82, 0.92), 6)
    _line(c, [(W * 0.75, H * 0.12), (W * 0.75, H * 0.45)], 5); _line(c, [(W * 0.6, H * 0.285), (W * 0.9, H * 0.285)], 5)
    poly(c, [(W * 0.08, H * 0.15), (W * 0.3, H * 0.15), (W * 0.3, H * 0.32), (W * 0.08, H * 0.32)], (0.75, 0.6, 0.35), 6)
    poly(c, [(W * 0.1, H * 0.17), (W * 0.28, H * 0.17), (W * 0.28, H * 0.3), (W * 0.1, H * 0.3)], (0.55, 0.65, 0.5), 3)
    _floor(c, W, H, H * 0.72, (0.6, 0.45, 0.3), "planks")
    for k in range(10):
        x, y = rnd.uniform(0, W), rnd.uniform(H * 0.76, H * 0.98)
        c.save(); c.translate(x, y); c.rotate(rnd.uniform(-0.5, 0.5)); poly(c, [(-40, -28), (40, -28), (40, 28), (-40, 28)], (0.97, 0.95, 0.88), 3)
        for j in range(3): _line(c, [(-30, -12 + j * 12), (30, -12 + j * 12)], 2, (0.3, 0.3, 0.3))
        c.restore()


def _bg_telegraph_office(c, W, H, rnd, t):  # 1870s office: brick wall, wires, desk with telegraph key
    _vgrad(c, W, 0, H * 0.7, (0.72, 0.48, 0.38), (0.62, 0.4, 0.3))
    for r in range(14):
        for k in range(8):
            x = k * W / 7 + (r % 2) * W / 14; y = r * H * 0.05
            c.set_source_rgba(0.45, 0.25, 0.18, 0.5); c.rectangle(x, y, W / 7 - 6, H * 0.05 - 6); c.stroke()
    c.set_source_rgb(0.15, 0.15, 0.15); c.set_line_width(4)
    for k in range(3): c.new_path(); c.move_to(0, H * (0.08 + k * 0.03)); c.curve_to(W * 0.3, H * (0.12 + k * 0.03), W * 0.7, H * (0.12 + k * 0.03), W, H * (0.08 + k * 0.03)); c.stroke()
    poly(c, [(W * 0.62, H * 0.2), (W * 0.92, H * 0.2), (W * 0.92, H * 0.42), (W * 0.62, H * 0.42)], (0.8, 0.88, 0.92), 6)
    _floor(c, W, H, H * 0.7, (0.5, 0.38, 0.26), "planks")


EXTRA_THINGS.update({"old_phone": _old_phone, "phone_book": _phone_book, "coffee_beans": _coffee_beans, "coffee_bean": _coffee_bean,
                     "glass_coffee_maker": _glass_coffee_maker, "piano": _piano})
EXTRA_BGS.update({"beethoven_room": _bg_beethoven_room, "telegraph_office": _bg_telegraph_office})
LOOKS.update({
    "bell": dict(outfit="victorian", cloth=(0.2, 0.2, 0.25), cloth2="white", skin="light", hair="short_curly", haircol="black", beard="black", female=False),
    "bell_old": dict(outfit="victorian", cloth=(0.25, 0.25, 0.3), cloth2="white", skin="light", hair="short_curly", haircol="white", beard="white", female=False),
    "edison": dict(outfit="victorian", cloth=(0.3, 0.28, 0.25), cloth2="white", skin="light", hair="short", haircol="brown", female=False),
    "telegraph_boss": dict(outfit="victorian", cloth="navy", cloth2="white", skin="fair", hair="receding", haircol="grey", beard="grey", female=False),
    "phone_lady": dict(outfit="gown", cloth=(0.45, 0.2, 0.35), cloth2="cream", skin="light", hair="bun", haircol="brown", female=True),
    "beethoven": dict(outfit="victorian", cloth=(0.2, 0.3, 0.25), cloth2="white", skin="light", hair="wild", haircol=(0.3, 0.28, 0.27), jewel="cravat", female=False),
    "beethoven_cook": dict(outfit="gown", cloth=(0.5, 0.35, 0.3), cloth2="white", skin="light", hair="bun", haircol="brown", head="cap", female=True),
    "schindler": dict(outfit="victorian", cloth=(0.3, 0.25, 0.35), cloth2="white", skin="light", hair="short", haircol="brown", female=False),
})
