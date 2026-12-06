"""Import FIRST (before money/wd-based scene modules): routes wd.text / wd.text_w (and the
outlined `otext` helpers of riddles/rv*.py) through mltext so every caption, label, bubble
and card is shaped Malayalam (Manjari Bold). Added 6 Dec 2026 for the Malayalam on-screen rule.
Usage: import mlpatch  (then import wd, money, ...)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mltext, wd, cairo
from pz import hexc

_rc = {}
def _surf(s, size, col, stroke=None, sw=None):
    key = (s, round(size, 1), col, stroke, sw)
    if key not in _rc:
        if len(_rc) > 800: _rc.clear()
        c = hexc(col) if isinstance(col, str) else col
        st = (hexc(stroke) if isinstance(stroke, str) else stroke) if stroke else None
        surf, W, H = mltext.render(s, size, color=c[:3], stroke=st[:3] if st else None, stroke_w=sw, max_w=None)
        f = mltext.font(size); asc, desc = f.getmetrics()
        _rc[key] = (surf, W, H, asc)
    return _rc[key]

def text(ctx, s, x, y, size, col='#ffffff', align='c', weight=None, alpha=1.0, font=None, stroke=None, sw=None):
    """same contract as wd.text: (x, y) = anchor on the BASELINE; returns the width"""
    s = str(s)
    if not s.strip(): return text_w(ctx, s, size)
    surf, W, H, asc = _surf(s, size, col if isinstance(col, str) else tuple(col), stroke, sw)
    pad = 4 + (int(round(sw if sw is not None else max(2, size * 0.09))) if stroke else 0)
    w = W - 2 * pad
    x0 = x - w / 2 if align == 'c' else (x - w if align == 'r' else x)
    m = ctx.get_matrix()
    if abs(m.xx * m.yy - m.xy * m.yx) < 1e-6 or alpha <= 0: return w   # zero-scale (pop-in start): nothing visible
    ctx.save()
    try:
        ctx.set_source_surface(surf, x0 - pad, y - pad - asc); ctx.paint_with_alpha(alpha)
    except cairo.Error:
        pass
    ctx.restore()
    ctx.new_path()
    return w

def text_w(ctx, s, size, font=None):
    return mltext.font(size).getlength(str(s), language='ml')

wd.text = text; wd.text_w = text_w
