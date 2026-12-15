"""Doodle thumbnail (1280x720 for long videos, or 1080x1920 cover with --vertical).
Reads thumb.json: {"bg": ..., "people": [{look, x, emo, pose, held, s, y, ...}], "things": [{kind, x, y, s, label}],
"words": ["THEY DRANK", "THIS?"], "focus": [x, y]} and writes thumb.png."""
import cairo, json, sys, os
ENG = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ENG)
import doodle as d

J = json.load(open("thumb.json"))
vertical = "--vertical" in sys.argv
W, H = (1080, 1920) if vertical else (1920, 1080)
sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf)
d.background(c, W, H, J.get("bg", "plain"), 5)
ps = H / 1920 * (1.0 if vertical else 1.6)
for th in J.get("things", []):
    if not th.get("front"): d.thing(c, th["kind"], th.get("x", 0.5) * W, th.get("y", 0.85) * H, th.get("s", 1) * ps, 0, th.get("label"))
base = H / 1000.0 if vertical else H / 560.0 * 0.55
for i, pe in enumerate(J.get("people", [])):
    kw = {k: v for k, v in pe.items() if k not in ("x", "s", "y", "facing")}
    x = pe.get("x", 0.3) * W
    d.person(c, x, H * pe.get("y", 1.12), 1.45 * base * pe.get("s", 1.0), facing=pe.get("facing", 1 if x < W / 2 else -1), t=0.4, **kw)
for th in J.get("things", []):
    if th.get("front"):
        d.thing(c, th["kind"], th.get("x", 0.5) * W, th.get("y", 0.85) * H, th.get("s", 1) * ps, 0, th.get("label"))
        if th.get("stink"): d.stink_lines(c, th["x"] * W, th["y"] * H - th.get("stink_h", 175) * th.get("s", 1) * ps, 120 * th.get("s", 1) * ps, 0.3)
# big words, right side (landscape) or top (vertical)
words = J.get("words", [])
fs = H * J.get("fs", 0.17 if not vertical else 0.085)
for k, wd in enumerate(words[:3]):
    c.select_font_face("Bebas Neue"); c.set_font_size(fs); tw = c.text_extents(wd).x_advance
    lim = W * (0.9 if vertical else 0.48); size = fs if tw < lim else fs * lim / tw
    if vertical and tw > W * 0.9: size = fs * W * 0.9 / tw
    c.set_font_size(size); tw = c.text_extents(wd).x_advance
    x = (W * 0.74 - tw / 2) if not vertical else (W / 2 - tw / 2)
    y = H * (0.3 + k * J.get("gap", 0.2)) if not vertical else H * (J.get("top", 0.12) + k * J.get("vgap", 0.08))
    c.move_to(x, y); c.text_path(wd); c.set_source_rgb(0, 0, 0); c.set_line_width(size * 0.14); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgb(*((1, 0.86, 0.2) if k == len(words) - 1 else (1, 1, 1))); c.fill()
sf.write_to_png("thumb.png")
print("THUMB doodle ok")
