"""Malayalam on-screen text for the pycairo engine (added 5 Dec 2026).

cairo's toy text API (select_font_face/show_text) does NOT shape Malayalam:
conjuncts like ക്ക, ന്റ, ത്ര break apart. Always draw Malayalam with this
module. It shapes text with Pillow + libraqm (HarfBuzz) and pastes the
result into a cairo context.

Font (in fonts/ next to this file, also copy to ~/.fonts):
  Manjari-Bold.ttf - bold font with proper traditional conjuncts (ന്റ, ത്ത, ണ്ണ, ച്ച).
  Do NOT use Baloo Chettan 2: it draws reformed-script forms (visible ് in ന്റ/ത്ത)
  that look wrong to Kerala viewers.

Usage:
  import mltext
  mltext.draw(ctx, 'ആരാണ് കൊലയാളി?', cx=540, cy=230, size=96,
              color=(1,1,1), stroke=(0,0,0), max_w=980)       # centred, auto-fit
  mltext.draw(ctx, 'രാജുവിന് *എത്ര രൂപ* നഷ്ടമായി?', 540, 400, 90)  # *words* in highlight colour
  w, h = mltext.measure('…', 90, max_w=980)

Rules: keep captions short (max 2 lines). Lines wrap at spaces and shrink to
fit max_w (never cut a word). No emoji inside Malayalam text (the font has
none) – draw icons separately. Digits, ₹, ?, ! are fine.
"""
import os, re
import numpy as np
import cairo
from PIL import Image, ImageDraw, ImageFont, features

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = {'manjari': os.path.join(HERE, 'fonts', 'Manjari-Bold.ttf')}
assert features.check('raqm'), 'Pillow needs libraqm for Malayalam shaping'
_cache = {}


def font(size, face='manjari'):
    key = (face, int(size))
    if key not in _cache:
        _cache[key] = ImageFont.truetype(FONTS[face], int(size), layout_engine=ImageFont.Layout.RAQM)
    return _cache[key]


def _runs(line):
    out, hi = [], False
    for part in re.split(r'(\*)', line):
        if part == '*':
            hi = not hi
        elif part:
            out.append((part, hi))
    return out


def _plain(s):
    return s.replace('*', '')


def _w(f, s):
    return f.getlength(s, language='ml') if s else 0


def _wrap(text, f, max_w):
    lines, cur = [], ''
    for w in text.split(' '):
        t = (cur + ' ' + w).strip()
        if cur and _w(f, _plain(t)) > max_w:
            lines.append(cur)
            cur = w
        else:
            cur = t
    if cur:
        lines.append(cur)
    fixed, open_ = [], False
    for ln in lines:  # keep *highlight* balanced per line
        if open_:
            ln = '*' + ln
        open_ = ln.count('*') % 2 == 1
        if open_:
            ln += '*'
        fixed.append(ln)
    return fixed


def layout(text, size, max_w=None, max_lines=2, face='manjari', min_size=None):
    """(font, lines) fitting max_w within max_lines, shrinking if needed."""
    min_size = min_size or size * 0.55
    s = size
    while True:
        f = font(s, face)
        lines = [text] if not max_w else _wrap(text, f, max_w)
        if not max_w or (len(lines) <= max_lines and all(_w(f, _plain(l)) <= max_w for l in lines)) or s <= min_size:
            return f, lines
        s *= 0.94


def render(text, size, color=(1, 1, 1), stroke=(0, 0, 0), stroke_w=None, hi=(1, 0.84, 0),
           max_w=None, max_lines=2, face='manjari', line_gap=0.95, align='center'):
    """Render to a cairo ImageSurface (premultiplied ARGB32). Returns (surface, w, h)."""
    f, lines = layout(text, size, max_w, max_lines, face)
    sz = f.size
    sw = int(round(stroke_w if stroke_w is not None else max(2, sz * 0.09))) if stroke else 0
    asc, desc = f.getmetrics()
    lh = int((asc + desc) * line_gap)
    widths = [_w(f, _plain(l)) for l in lines]
    W = int(max(widths) + 2 * sw + 8)
    H = int(lh * (len(lines) - 1) + asc + desc + 2 * sw + 8)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c255 = lambda c: tuple(int(round(v * 255)) for v in c[:3]) + ((int(round(c[3] * 255)),) if len(c) > 3 else (255,))
    for i, l in enumerate(lines):
        x = sw + 4 + (0 if align == 'left' else (max(widths) - widths[i]) / 2)
        y = sw + 4 + i * lh
        for part, h in _runs(l):
            d.text((x, y), part, font=f, fill=c255(hi if h else color),
                   stroke_width=sw, stroke_fill=c255(stroke) if stroke else None, language='ml')
            x += _w(f, part)
    a = np.asarray(im).astype(np.float32) / 255.0
    rgb = a[..., :3] * a[..., 3:4]
    bgra = np.dstack([rgb[..., 2], rgb[..., 1], rgb[..., 0], a[..., 3]])
    buf = np.ascontiguousarray((bgra * 255 + 0.5).astype(np.uint8))
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    dst = np.ndarray((H, surf.get_stride()), dtype=np.uint8, buffer=surf.get_data())
    dst[:, :W * 4] = buf.reshape(H, W * 4)
    surf.mark_dirty()
    return surf, W, H


def draw(ctx, text, cx, cy, size, color=(1, 1, 1), stroke=(0, 0, 0), hi=(1, 0.84, 0),
         max_w=None, max_lines=2, face='manjari', alpha=1.0, scale=1.0, anchor='center', stroke_w=None):
    """Draw Malayalam text at (cx, cy); anchor 'center' | 'left' (x=left edge) | 'top' (y=top). Returns (w, h)."""
    surf, W, H = render(text, size, color, stroke, stroke_w, hi, max_w, max_lines, face,
                        align='left' if anchor == 'left' else 'center')
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(scale, scale)
    ox = 0 if anchor == 'left' else -W / 2
    oy = 0 if anchor == 'top' else -H / 2
    ctx.set_source_surface(surf, ox, oy)
    ctx.paint_with_alpha(alpha)
    ctx.restore()
    return W * scale, H * scale


def measure(text, size, max_w=None, max_lines=2, face='manjari'):
    _, W, H = render(text, size, max_w=max_w, max_lines=max_lines, face=face)
    return W, H


if __name__ == '__main__':
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 900)
    c = cairo.Context(s)
    c.set_source_rgb(0.08, 0.1, 0.24); c.paint()
    draw(c, 'ആരാണ് കൊലയാളി?', 540, 90, 100)
    draw(c, 'രാജുവിന് *എത്ര രൂപ* നഷ്ടമായി?', 540, 250, 100, max_w=980)
    draw(c, 'ഒരാൾ മാത്രം സത്യം പറയുന്നു', 540, 450, 80, max_w=980)
    draw(c, 'കമന്റിൽ *ഉത്തരം* എഴുതൂ!', 540, 600, 90, color=(0.5, 1, 0.6), max_w=980)
    draw(c, 'ആര് സ്വർണ്ണം മോഷ്ടിച്ചു? ₹5000', 540, 780, 80, max_w=980)
    s.write_to_png('mltext_test.png')
    print('wrote mltext_test.png')
