"""9:16 TRY IT Short for Kandupidi (6 Dec 2026, run C): the picture SHRINKS (motion aftereffect / waterfall illusion).
Stare at the red dot in the centre of a slowly turning, outward-flowing spiral for 20 s, then the screen switches to a
perfectly still Kerala backwater picture: it seems to shrink / pull inward, and so does your hand.
Why: direction-selective motion cells in the visual brain that respond to OUTWARD motion adapt (tire) during the stare;
on a still picture the INWARD cells win the balance, so still things seem to move the opposite way.
ALL on-screen text is Malayalam (mlpatch + mltext, Manjari Bold); only the small scientific sub-line and the app's
Follow button stay in English letters.  Reuses tryit_short.py (room, kid, badge, tag, countdown, mix) and
afterimage_short.py (picture(), cell(), eye()).  New: spiral_surf() numpy log-spiral, cap2() Malayalam chunk captions,
motion-cell icons, waterfall scene, Malayalam comment box.   python3 mae_short.py stills | render"""
import sys, math, os, cairo
import numpy as np
sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/tryit'); sys.path.insert(0, '/home/claude/pz')
import mlpatch                      # FIRST: Malayalam-safe wd.text
import wd
from wd import text, text_w, pill
import tryit_short as T
from pz import clamp, prog, sprog, back, hexc, rrect, lerp, smooth

W, H = 1080, 1920
NAME = 'KP_This_Picture_Will_Shrink_Mini'
OUT = T.OUT
T.CD_LEN = 20.0
CD = 20.0
OUTL = '#100c1e'

def otext(ctx, s, x, y, size, col, lw=12, align='c', alpha=1.0, font=None):
    return mlpatch.text(ctx, s, x, y, size, col, align=align, alpha=alpha, stroke=OUTL, sw=max(4, lw*0.6))
T.otext = otext
import afterimage_short as AI
AI.otext = otext
IX, IY, IS = AI.IX, AI.IY, AI.IS
CX, CY = IX + IS/2, IY + IS/2
grad, badge, check, sparkles = T.grad, T.badge, T.check, T.sparkles
def tag(ctx, x, y, s, p, col='#ffffff', bg='#1b1440', size=40):
    return T.tag(ctx, x, y, s, p, col=col, bg=bg, size=size*1.3)

# ------------------------------------------------------------------ Malayalam captions (chunks of 1-3 words)
def cap2(ctx, l1, l2, col, t, t0, t1, y=228):
    lines = [(l1, '#ffffff', 72), (l2, col, 86)]
    words = []
    for li, (ln, c, s) in enumerate(lines):
        for w_ in ln.split(): words.append((li, w_))
    chunks = []; k = 0
    while k < len(words):                       # 2 words per chunk (last may be 1-3)
        n = 3 if len(words) - k == 3 else 2
        chunks.append(words[k:k + n]); k += n
    dur = max(0.5, (t1 - t0)*0.8)
    rev_t = {}
    for ci, ch in enumerate(chunks):
        for wi in ch: rev_t[id(wi)] = t0 + dur*ci/len(chunks)
    for li, (ln, c, size) in enumerate(lines):
        ws = [w for w in words if w[0] == li]
        if not ws: continue
        while True:
            sp = size*0.3; tw = sum(text_w(ctx, w[1], size) for w in ws) + sp*(len(ws) - 1)
            if tw <= 980 or size < 40: break
            size -= 2
        x = W/2 - tw/2; yy = y + li*108
        for w in ws:
            r = clamp((t - rev_t[id(w)])/0.14)
            ww = text_w(ctx, w[1], size)
            if r > 0:
                sc = 0.8 + 0.2*back(r)
                ctx.save(); ctx.translate(x + ww/2, yy - size*0.35); ctx.scale(sc, sc); ctx.translate(-(x + ww/2), -(yy - size*0.35))
                mlpatch.text(ctx, w[1], x, yy, size, c, align='l', alpha=r, stroke=OUTL, sw=size*0.15)
                ctx.restore()
            x += ww + sp

# ------------------------------------------------------------------ the spiral (outward-flowing log spiral)
_g = {}
def _grid(n):
    if n not in _g:
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
        dx, dy = xx - n/2 + 0.5, yy - n/2 + 0.5
        r = np.sqrt(dx*dx + dy*dy) + 1e-3; th = np.arctan2(dy, dx)
        _g[n] = (r, th)
    return _g[n]

C0 = np.array([0.20, 0.07, 0.42]); C1 = np.array([1.0, 0.92, 0.62])
def spiral_surf(t, n=IS, speed=1.0):
    """phase = 3θ + 9 ln r − ωt: stripes flow OUTWARD (≈1.1 Hz per point, smooth, no flashing)"""
    r, th = _grid(n)
    w = 2*math.pi*1.1*speed
    v = np.sin(3*th + 9*np.log(r/(n*0.5)) - w*t)
    a = np.clip(v*2.2, -1, 1)*0.5 + 0.5
    inner = np.clip((r - n*0.03)/(n*0.06), 0, 1)          # calm centre (no aliasing) around the dot
    a = a*inner + 0.5*(1 - inner)
    rgb = C0[None, None, :]*(1 - a[..., None]) + C1[None, None, :]*a[..., None]
    edge = np.clip((n*0.5 - r)/3.0, 0, 1)                 # soft round edge
    out = np.zeros((n, n, 4), np.uint8)
    out[..., 0] = (rgb[..., 2]*edge*255).astype(np.uint8)
    out[..., 1] = (rgb[..., 1]*edge*255).astype(np.uint8)
    out[..., 2] = (rgb[..., 0]*edge*255).astype(np.uint8)
    out[..., 3] = (edge*255).astype(np.uint8)
    return cairo.ImageSurface.create_for_data(bytearray(out.tobytes()), cairo.FORMAT_ARGB32, n, n, n*4)

def red_dot(ctx, x, y, s=1.0, alpha=1.0):
    ctx.arc(x, y, 22*s, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, alpha); ctx.fill()
    ctx.arc(x, y, 15*s, 0, 2*math.pi); ctx.set_source_rgba(0.9, 0.08, 0.08, alpha); ctx.fill()

def spiral(ctx, t, x=IX, y=IY, s=1.0, speed=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(IS/2, IS/2, IS/2 + 14, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    ctx.set_source_surface(spiral_surf(t, speed=speed), 0, 0); ctx.paint()
    red_dot(ctx, IS/2, IS/2, 1/max(s, 0.4) if s < 1 else 1.0)
    ctx.restore()

def dark(ctx):
    g = cairo.RadialGradient(540, 900, 50, 540, 900, 1100); g.add_color_stop_rgba(0, *hexc('#221c48')); g.add_color_stop_rgba(1, *hexc('#0e0c22'))
    ctx.set_source(g); ctx.paint()

def still_pic(ctx, x=IX, y=IY, s=1.0, alpha=1.0, dot=True):
    AI.picture(ctx, 'nat', x, y, s, alpha=alpha, dot=False)
    if dot: red_dot(ctx, x + IS/2*s, y + IS/2*s, alpha=alpha)

# ------------------------------------------------------------------ props / science art
def phone(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.08)
    rrect(ctx, -105, -195, 210, 390, 30); ctx.set_source_rgba(*hexc('#1d1d24')); ctx.fill()
    rrect(ctx, -92, -170, 184, 340, 16); ctx.set_source_rgba(*hexc('#0e0c22')); ctx.fill()
    ctx.save(); ctx.translate(-80, -80); ctx.scale(160/IS, 160/IS); ctx.set_source_surface(spiral_surf(t), 0, 0); ctx.paint(); ctx.restore()
    red_dot(ctx, 0, 0, 0.35)
    ctx.restore()

def flow_icon(ctx, x, y, s, t, outward=True, col='#ff9a2a', alpha=1.0):
    """circle with 4 arrows pointing out (expanding) or in (shrinking)"""
    if alpha <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 34, 0, 2*math.pi); ctx.set_source_rgba(*hexc(col, alpha)); ctx.fill()
    ph = (t*1.2) % 1
    for k in range(4):
        ctx.save(); ctx.rotate(k*math.pi/2 + math.pi/4)
        d = 60 + 26*ph if outward else 86 - 26*ph
        ctx.set_source_rgba(*hexc(col, alpha)); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(d - 22, 0); ctx.line_to(d + 22, 0); ctx.stroke()
        tip = d + 34 if outward else d - 34; base = d + 14 if outward else d - 14
        ctx.move_to(tip, 0); ctx.line_to(base, -18); ctx.line_to(base, 18); ctx.close_path(); ctx.fill()
        ctx.restore()
    ctx.restore()

def cell_group(ctx, x0, col, t, tired=0.0, glow=0.0, alpha=1.0):
    for k in range(3):
        cx = x0 + (k - 1)*120
        if glow > 0:
            g = cairo.RadialGradient(cx, 1110, 10, cx, 1110, 140); g.add_color_stop_rgba(0, *hexc(col, 0.55*glow*alpha)); g.add_color_stop_rgba(1, *hexc(col, 0))
            ctx.set_source(g); ctx.arc(cx, 1110, 140, 0, 2*math.pi); ctx.fill()
        sc = 1.0 + 0.08*glow*math.sin(t*8 + k)
        AI.cell(ctx, cx, 1110, col, t + k, tired=tired, s=sc, alpha=alpha)

def cells_scene(ctx, t, t0, mode):
    dark(ctx)
    sparkles(ctx, t, n=10, ymin=450, ymax=1400, col=(0.6, 0.7, 1))
    T.brain(ctx, 540, 560 + 8*math.sin(t*3), 0.55, t)
    tag(ctx, 540, 790, 'ചലനം അറിയുന്ന കോശങ്ങൾ', prog(t, t0 + 0.3, 0.3) if mode == 'cells' else 1, col='#ffd23f', size=40)
    a = prog(t, t0 + 0.6, 0.3) if mode == 'cells' else 1
    tired = 0.0 if mode == 'cells' else (prog(t, t0 + 1.0, 1.5) if mode == 'tired' else 1.0)
    glow = prog(t, t0 + 0.8, 0.6) if mode == 'win' else 0.0
    flow_icon(ctx, 300, 930, 0.8, t, True, '#ff9a2a', a*(1 - 0.5*tired))
    flow_icon(ctx, 780, 930, 0.8, t, False, '#4fb4ff', a)
    cell_group(ctx, 300, '#ff9a2a', t, tired=tired, alpha=a)
    cell_group(ctx, 780, '#4fb4ff', t, glow=glow, alpha=a)
    otext(ctx, 'പുറത്തേക്ക്', 300, 1300, 56, '#ff9a2a', alpha=a)
    otext(ctx, 'അകത്തേക്ക്', 780, 1300, 56, '#4fb4ff', alpha=a)
    if mode == 'tired':
        tag(ctx, 300, 1400, 'ക്ഷീണിച്ചു!', prog(t, t0 + 2.2, 0.3), col='#ffffff', bg='#c0392b', size=46)
    if mode == 'win':
        tag(ctx, 780, 1400, 'ജയിക്കുന്നു!', prog(t, t0 + 1.0, 0.3), col='#ffffff', bg='#1f6fd0', size=46)

def waterfall(ctx, t, t0):
    ctx.set_source(grad(0, 1500, '#8fd0f0', '#e6f6ff')); ctx.paint()
    # far hills
    for k, (yb, c) in enumerate(((760, '#3f8f5a'), (860, '#2f7a4a'))):
        ctx.move_to(0, yb)
        for x in range(0, W + 60, 60): ctx.line_to(x, yb - 60*math.sin(x/170 + k*2) - 30)
        ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc(c)); ctx.fill()
    # cliff + falls
    ctx.rectangle(0, 620, W, 900); ctx.set_source(grad(620, 1520, '#6b5a4a', '#3e3328')); ctx.fill()
    fx0, fx1 = 330, 750
    ctx.rectangle(fx0, 600, fx1 - fx0, 920); ctx.set_source(grad(600, 1500, '#d8f1ff', '#9fd3f0')); ctx.fill()
    for k in range(26):                         # falling streaks (move DOWN)
        x = fx0 + 16 + k*(fx1 - fx0 - 32)/25
        ph = (t*1.4 + (k*0.37) % 1) % 1
        y0 = 600 + ph*900
        ctx.set_source_rgba(1, 1, 1, 0.75); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(x, y0); ctx.line_to(x, y0 + 110); ctx.stroke()
    # rocks on both sides
    for (rx, ry, rw, rh) in ((120, 980, 200, 150), (230, 1250, 170, 130), (860, 1040, 210, 160), (930, 1300, 160, 120), (90, 760, 150, 110), (930, 760, 160, 110)):
        ctx.save(); ctx.translate(rx, ry); ctx.scale(rw/100, rh/100); ctx.arc(0, 0, 50, 0, 2*math.pi); ctx.restore()
        ctx.set_source(grad(ry - rh/2, ry + rh/2, '#9a9a96', '#5e5e5a')); ctx.fill()
    # pool + mist
    ctx.rectangle(0, 1460, W, 460); ctx.set_source(grad(1460, 1920, '#5fb6df', '#2f7fb0')); ctx.fill()
    for k in range(7):
        mx = fx0 - 60 + k*80 + 20*math.sin(t + k)
        ctx.arc(mx, 1470, 90, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    # arrows: water DOWN (blue), later rocks UP (ghost yellow)
    p = prog(t, t0 + 0.3, 0.4)
    if p > 0:
        ctx.save(); ctx.translate(540, 900 + 30*math.sin(t*4)); ctx.set_source_rgba(*hexc('#1f6fd0', p))
        ctx.move_to(-30, -120); ctx.line_to(30, -120); ctx.line_to(30, 20); ctx.line_to(70, 20); ctx.line_to(0, 110); ctx.line_to(-70, 20); ctx.line_to(-30, 20); ctx.close_path()
        ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, p); ctx.set_line_width(6); ctx.stroke(); ctx.restore()
        tag(ctx, 540, 1100, 'വെള്ളം താഴേക്ക്', p, col='#ffffff', bg='#1f6fd0', size=44)
    q = prog(t, t0 + 2.4, 0.4)
    if q > 0:
        for (ax, ay) in ((150, 1000), (930, 1060)):
            ctx.save(); ctx.translate(ax, ay - 30*((t*1.5) % 1)); ctx.set_source_rgba(*hexc('#ffd23f', q*0.9))
            ctx.move_to(-24, 90); ctx.line_to(24, 90); ctx.line_to(24, 0); ctx.line_to(56, 0); ctx.line_to(0, -80); ctx.line_to(-56, 0); ctx.line_to(-24, 0); ctx.close_path()
            ctx.fill_preserve(); ctx.set_source_rgba(*hexc(OUTL, q)); ctx.set_line_width(5); ctx.stroke(); ctx.restore()
        tag(ctx, 540, 1250, 'പിന്നെ പാറകൾ മുകളിലേക്ക്?', q, col='#ffd23f', bg='#2a1a50', size=44)

def comment_box(ctx, y, stages, t, t0):
    rrect(ctx, 80, y + 10, 920, 250, 30); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    rrect(ctx, 70, y, 940, 250, 30); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ctx.arc(150, y + 75, 40, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffb52a')); ctx.fill()
    text(ctx, 'ഒരു കമന്റ് ചേർക്കൂ...', 215, y + 90, 38, '#9a9a9a', align='l')
    n = int(clamp((t - t0 - 0.3)/1.4)*len(stages)); word = stages[n - 1] if n else ''
    if word: text(ctx, word, 215, y + 195, 64, '#2b2622', align='l')
    if (t*2) % 1 < 0.6:
        ctx.rectangle(215 + (text_w(ctx, word, 64) + 8 if word else 0), y + 135, 7, 70); ctx.set_source_rgba(*hexc('#ff4a3c')); ctx.fill()

# ------------------------------------------------------------------ beats
COL_O, COL_G, COL_B, COL_R, COL_Y = T.COL_O, T.COL_G, T.COL_B, T.COL_R, T.COL_Y
BEATS = [
 dict(id='h1', sc='hook', ml='ഈ ചിത്രം, നിങ്ങളുടെ കണ്ണിനെ പറ്റിക്കും! കൂടെ ചെയ്യൂ!', l1='ഈ ചിത്രം കണ്ണിനെ', l2='പറ്റിക്കും! കൂടെ ചെയ്യൂ', col=COL_O),
 dict(id='s2', sc='show', ml='സ്റ്റെപ്പ് ഒന്ന്. ഫോൺ അനക്കാതെ, നടുവിലെ ചുവന്ന പുള്ളിയിൽ മാത്രം നോക്കണം!', l1='ഫോൺ അനക്കാതെ', l2='ചുവന്ന പുള്ളിയിൽ നോക്കൂ!', col=COL_R, badge='സ്റ്റെപ്പ് 1'),
 dict(id='s3', sc='show', ml='സ്റ്റെപ്പ് രണ്ട്. ഇരുപത് സെക്കൻഡ്, കണ്ണ് അനക്കരുത്. തുടങ്ങാം!', l1='20 സെക്കൻഡ്', l2='കണ്ണ് അനക്കരുത്!', col=COL_G, cd=True, badge='സ്റ്റെപ്പ് 2'),
 dict(id='c1', sc='stare', at=0.2, ml='പുള്ളിയിൽ തന്നെ നോക്കൂ. എല്ലാം പുറത്തേക്ക് ഒഴുകുന്നതു പോലെ, അല്ലേ?', l1='പുള്ളിയിൽ തന്നെ നോക്കൂ', l2='എല്ലാം പുറത്തേക്ക് ഒഴുകുന്നു', col=COL_Y),
 dict(id='c3', sc='stare', at=9.0, ml='പത്ത് സെക്കൻഡ് കൂടി. കണ്ണ് മാറ്റരുത്!', l1='10 സെക്കൻഡ് കൂടി', l2='കണ്ണ് മാറ്റരുത്!', col=COL_R),
 dict(id='c4', sc='stare', ml='നിങ്ങളുടെ തലച്ചോറിനുള്ളിൽ, ഇപ്പോൾ ഒരു രഹസ്യം നടക്കുന്നുണ്ട്.', l1='തലച്ചോറിനുള്ളിൽ', l2='ഒരു രഹസ്യം നടക്കുന്നു', col=COL_B),
 dict(id='c6', sc='stare', at=17.3, ml='അഞ്ച്, നാല്, മൂന്ന്, രണ്ട്, ഒന്ന്!', l1='തയ്യാറാകൂ...', l2='5, 4, 3, 2, 1!', col=COL_Y),
 dict(id='g1', sc='still', at=20.0, ml='ഇപ്പോൾ! പുള്ളിയിൽ തന്നെ നോക്കൂ. ചിത്രം ചുരുങ്ങുന്നതു പോലെ തോന്നുന്നുണ്ടോ?', l1='ഇപ്പോൾ പുള്ളിയിൽ നോക്കൂ!', l2='ചിത്രം ചുരുങ്ങുന്നുണ്ടോ?', col=COL_G),
 dict(id='g2', sc='still', ml='പക്ഷേ ചിത്രം അനങ്ങുന്നില്ല! വേഗം, കൈയിലേക്ക് നോക്കൂ!', l1='ചിത്രം അനങ്ങുന്നില്ല!', l2='വേഗം കൈയിലേക്ക് നോക്കൂ!', col=COL_B),
 dict(id='g3', sc='hand', ml='കൈയും, ചുരുങ്ങി ഇളകുന്നതു പോലെ തോന്നുന്നില്ലേ?', l1='കൈയും ചുരുങ്ങുന്നതു', l2='പോലെ തോന്നുന്നില്ലേ?', col=COL_O),
 dict(id='n1', sc='tired', ml='തലച്ചോറിൽ, പുറത്തേക്കുള്ള ചലനം കാണുന്ന കോശങ്ങൾ, ഇരുപത് സെക്കൻഡ് കൊണ്ട് ക്ഷീണിച്ചു.', l1='പുറത്തേക്കുള്ള ചലനം കാണുന്ന', l2='കോശങ്ങൾ ക്ഷീണിച്ചു!', col=COL_O),
 dict(id='n2', sc='win', ml='അപ്പോൾ അകത്തേക്കുള്ള കോശങ്ങൾ ജയിക്കും. എല്ലാം ചുരുങ്ങുന്നതായി തോന്നും!', l1='അകത്തേക്കുള്ള കോശങ്ങൾ', l2='ജയിക്കുന്നു!', col=COL_B),
 dict(id='n3', sc='name', ml='ഇതിന്റെ പേരാണ്, മോഷൻ ആഫ്റ്റർ ഇഫക്റ്റ്.', l1='ഇതിന്റെ പേര്', l2='മോഷൻ ആഫ്റ്റർ ഇഫക്റ്റ്', col=COL_Y),
 dict(id='n4', sc='falls', ml='വെള്ളച്ചാട്ടം നോക്കിയ ശേഷം, പാറകൾ മുകളിലേക്ക് പോകുന്നതായി തോന്നും!', l1='വെള്ളച്ചാട്ടം നോക്കിയാൽ', l2='പാറകൾ മുകളിലേക്ക്!', col=COL_G),
 dict(id='e1', sc='end1', ml='നിങ്ങൾക്ക് ചിത്രം ചുരുങ്ങിയോ? കമന്റിൽ പറയൂ!', l1='നിങ്ങൾക്ക് ചുരുങ്ങിയോ?', l2='കമന്റിൽ പറയൂ!', col=COL_G),
 dict(id='e2', sc='share', ml='കൂട്ടുകാർക്കും അയച്ചു കൊടുക്കൂ!', l1='കൂട്ടുകാർക്കും', l2='അയച്ചു കൊടുക്കൂ!', col=COL_O),
 dict(id='e3', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', l1='കൂടുതൽ രഹസ്യങ്ങൾക്ക്', l2='ഫോളോ ചെയ്യൂ!', col=COL_Y, post=0.8),
]
STILL = ('stare', 'still')

def draw_factory(tl):
    cd0 = tl.cd0
    def draw(ctx, t):
        i = 0
        for j, b in enumerate(tl.beats):
            if t >= b['t0'] - 0.12: i = j
        b = tl.beats[i]; t0, t1 = b['t0'], b['t1']; sc = b['sc']
        if sc == 'stare' and t >= cd0 + CD: sc = 'still'
        if sc == 'still' and t < cd0 + CD: sc = 'stare'
        still = sc in STILL
        z = 1.0 if still else 1.0 + 0.07*(1 - sprog(t, t0 - 0.12, 0.35)) + 0.025*prog(t, t0, max(1, t1 - t0 + 0.5))
        ctx.save(); ctx.translate(W/2, H*0.45); ctx.scale(z, z); ctx.translate(-W/2, -H*0.45)
        if sc == 'hook':
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.35)
            T.kid(ctx, 290, T.FEET, 0.85, t, aR=0.9, mood='wow')
            p = back(prog(t, t0 + 0.2, 0.4))
            spiral(ctx, t, 560, 560, 0.46*max(0.01, p))
            otext(ctx, '?', 780, 1080 + 12*math.sin(t*4), 170, '#ffd23f', alpha=prog(t, t0 + 0.6, 0.2))
            sparkles(ctx, t, ymin=480, ymax=1250)
        elif sc == 'phone':
            ctx.set_source_surface(T.blur_room()); ctx.paint(); T.vignette(ctx, 0.3)
            T.kid(ctx, 360, 1700, 0.75, t, aR=1.0, mood='smile')
            phone(ctx, 760, 980, 1.25, t)
            tag(ctx, 760, 1310, 'കണ്ണിന് നേരെ', prog(t, t0 + 1.0, 0.3), col='#ffd23f')
            badge(ctx, 540, 470, b['badge'], prog(t, t0 + 0.2, 0.35))
        elif sc == 'show':
            dark(ctx); spiral(ctx, t)
            if b['id'] == 's2':
                p = prog(t, t0 + 0.8, 0.3)
                ctx.set_source_rgba(1, 0.85, 0.2, p); ctx.set_line_width(10)
                ctx.arc(CX, CY, 60 + 10*math.sin(t*8), 0, 2*math.pi); ctx.stroke()
                tag(ctx, CX, CY + 150, 'ഇവിടെ മാത്രം നോക്കൂ', p, col='#ffd23f')
                badge(ctx, 540, 1460, b['badge'], prog(t, t0 + 0.2, 0.35), col='#e2362c')
            else:
                a = back(prog(t, t0 + 0.2, 0.4))
                if a > 0.12: T.countdown(ctx, 540, 1422, 64*a, t, t, label=None)
                if b.get('badge'): badge(ctx, 860, 1430, b['badge'], prog(t, t0 + 0.2, 0.35), col='#e2362c')
        elif sc == 'stare':
            dark(ctx); spiral(ctx, t)
            T.countdown(ctx, 540, 1422, 64, t, cd0)
        elif sc == 'still':
            dark(ctx); still_pic(ctx)
            if b['id'] == 'g2': tag(ctx, 540, 1440, 'ചിത്രം 100% നിശ്ചലം', prog(t, t0 + 1.4, 0.3), col='#ffffff', bg='#333344', size=44)
        elif sc == 'hand':
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.3)
            hR, _ = T.kid(ctx, 470, T.FEET, 1.0, t, aR=1.0, mood='wow')
            for k in range(3):                      # rings shrinking toward the hand
                ph = (t*0.8 + k/3) % 1
                ctx.set_source_rgba(1, 0.85, 0.2, 0.8*(ph)); ctx.set_line_width(8); ctx.set_dash([20, 14])
                ctx.arc(hR[0], hR[1], 60 + 160*(1 - ph), 0, 2*math.pi); ctx.stroke(); ctx.set_dash([])
            tag(ctx, 540, 1400, 'കൈ ചുരുങ്ങുന്നു?', prog(t, t0 + 0.6, 0.3), col='#ffd23f', size=46)
            check(ctx, 880, 620, prog(t, t0 + 1.2, 0.35))
        elif sc in ('cells', 'tired', 'win'):
            cells_scene(ctx, t, t0, sc)
        elif sc == 'name':
            ctx.set_source_rgba(*hexc('#12103a')); ctx.paint()
            ctx.save(); ctx.translate(540, 900); ctx.rotate(t*0.2)
            for k in range(16):
                ctx.move_to(0, 0); ctx.arc(0, 0, 1600, k*2*math.pi/16, (k + 0.5)*2*math.pi/16); ctx.close_path(); ctx.set_source_rgba(0.35, 0.3, 0.9, 0.18); ctx.fill()
            ctx.restore()
            T.brain(ctx, 540, 640 + 10*math.sin(t*3), 0.8*max(0.01, back(prog(t, t0, 0.4))), t)
            p = back(prog(t, t0 + 0.5, 0.4))
            if p > 0:
                ctx.save(); ctx.translate(540, 1000); ctx.scale(p, p)
                otext(ctx, 'മോഷൻ', 0, 0, 130, '#ffd23f', lw=18)
                otext(ctx, 'ആഫ്റ്റർ ഇഫക്റ്റ്', 0, 150, 110, '#ffffff', lw=18)
                ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(40)
                s = 'Motion Aftereffect'; xb, yb, w_, h_, xa, ya = ctx.text_extents(s)
                ctx.move_to(-w_/2 - xb, 230); ctx.set_source_rgba(0.8, 0.8, 1, 0.85); ctx.show_text(s)
                ctx.restore()
            tag(ctx, 540, 1330, 'നിർത്തിയാലും തലച്ചോർ ചലനം കാണുന്നു', prog(t, t0 + 1.2, 0.3), col='#ffffff', bg='#2a2a6a', size=38)
            sparkles(ctx, t, n=16, ymin=450, ymax=1350)
        elif sc == 'falls':
            waterfall(ctx, t, t0)
        elif sc in ('end1', 'share'):
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.3)
            T.kid(ctx, 540, T.FEET, 1.0, t, aR=0.9 + 0.1*math.sin(t*3), mood='smile' if sc == 'end1' else 'wow')
            if sc == 'end1': comment_box(ctx, 1230, ['ചു', 'ചുരു', 'ചുരുങ്ങി', 'ചുരുങ്ങി!'], t, t0)
            else:
                for k, x in enumerate((200, 880)): otext(ctx, 'ഹ ഹ', x, 640 + 10*math.sin(t*6 + k), 80, '#ffd23f', alpha=prog(t, t0 + 0.3 + 0.2*k, 0.2))
                tag(ctx, 540, 500, 'കൂട്ടുകാരന് അയക്കൂ', prog(t, t0 + 0.2, 0.3), col='#ffffff', bg='#ff7a2a', size=50)
        elif sc == 'follow':
            ctx.set_source(grad(0, H, '#1a1440', '#3a1a5a')); ctx.paint()
            sparkles(ctx, t, n=18, ymin=420, ymax=1400, col=(0.9, 0.8, 1))
            T.brain(ctx, 540, 640 + 10*math.sin(t*3), 0.8, t)
            T.follow_btn(ctx, 540, 960, t, following=(t - t0) > 2.4)
            T.hand_tap(ctx, 540, 960, t, t0 + 1.8)
            otext(ctx, 'ദിവസവും പുതിയ ട്രിക്കുകൾ', 540, 1190, 60, '#ffd23f', alpha=prog(t, t0 + 0.5, 0.3))
        ctx.restore()
        fl = 1 - prog(t, t0 - 0.12, 0.12)
        if 0 < fl < 1 and i and not still: ctx.set_source_rgba(1, 1, 1, 0.22*fl); ctx.paint()
        g = cairo.LinearGradient(0, 0, 0, 420); g.add_color_stop_rgba(0, 0, 0, 0, 0.45); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.set_source(g); ctx.rectangle(0, 0, W, 420); ctx.fill()
        cap2(ctx, b['l1'], b['l2'], b['col'], t, t0, t1)
    return draw

def sfx_list(tl):
    sfx = []; cd0 = tl.cd0
    for i, b in enumerate(tl.beats):
        if i and b['sc'] not in STILL: sfx.append((b['t0'] - 0.12, 'whoosh', 0.5))
        if b['id'] == 'h1': sfx.append((b['t0'] + 0.3, 'pop', 0.7))
        if b.get('badge'): sfx.append((b['t0'] + 0.2, 'pop', 0.7))
        if b['sc'] in ('cells', 'name', 'win'): sfx.append((b['t0'] + 0.5, 'pop', 0.5))
        if b['sc'] == 'hand': sfx.append((b['t0'] + 0.6, 'right', 0.5))
        if b['sc'] == 'end1':
            for k in range(6): sfx.append((b['t0'] + 0.35 + k*0.25, 'tick', 0.25))
        if b['sc'] == 'follow': sfx.append((b['t0'] + 2.4, 'pop', 0.6))
    for k in range(int(CD)):
        sfx.append((cd0 + k, 'tick', 0.2 if k < 15 else 0.4))
    sfx.append((cd0 + CD, 'right', 0.5))
    return sfx

if __name__ == '__main__':
    tl = T.TL(BEATS)
    total = tl.end + 0.4
    draw = draw_factory(tl)
    print('TOTAL', round(total, 1), 'cd0', round(tl.cd0, 1))
    for b in tl.beats: print(b['id'], round(b['t0'], 1), round(b['t1'], 1), round(b['t0'] - tl.cd0, 1) if tl.cd0 else '')
    if 'stills' in sys.argv:
        k = 0
        for b in tl.beats:
            for tt in (b['t0'] + 0.9, b['t1'] - 0.05):
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); draw(ctx, tt)
                surf.write_to_png(f'{OUT}/m{k:02d}.png'); k += 1
    elif 'render' in sys.argv:
        aud = f'{OUT}/{NAME}.wav'; T.build_mix(aud, tl, sfx_list(tl), total)
        wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
