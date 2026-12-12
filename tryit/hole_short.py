"""9:16 TRY IT Short for Kandupidi (12 Dec 2026, run B): A HOLE WILL APPEAR IN YOUR HAND (hole-in-the-hand illusion).
Roll a sheet of paper into a tube, hold it to the RIGHT eye, keep BOTH eyes open and look at something far away through it,
then put the open LEFT palm (facing you) against the side of the tube about halfway along: a hole appears in the palm.
Why: the two eyes send two different pictures (left eye: the palm, right eye: the far view through the tube) and the
brain merges them into one picture (binocular vision / fusion), so the round tube view lands on the palm.
(Scientific American 'Can You See a Hole in Your Hand?', AAO Museum of the Eye, NEI 'Cool eye tricks').
ALL on-screen text Malayalam (mlpatch + mltext); only the small scientific sub-line + Follow button stay English.
New: paper sheet rolling into a tube, open palm `palm()` with a see-through hole, POV fused view, kid holding the
tube + palm, top-down eyes/tube/palm diagram, left-eye / right-eye panels + brain merge.
python3 hole_short.py stills | render"""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/tryit'); sys.path.insert(0, '/home/claude/pz')
import mlpatch
import wd
from wd import text, text_w
import tryit_short as T
import mae_short as MS
from pz import clamp, prog, sprog, back, hexc, rrect, lerp, smooth

W, H = 1080, 1920
NAME = 'KP_Hole_In_Your_Hand_Mini'
OUT = T.OUT
T.CD_LEN = 10.0
CD = 10.0
otext, tag, cap2, grad, badge, check, sparkles = MS.otext, MS.tag, MS.cap2, T.grad, T.badge, T.check, T.sparkles
SK0, SK1, SKD = '#ffd9b8', '#e9a77a', '#c98058'

# ------------------------------------------------------------------ props
def palm(ctx, x, y, s=1.0, hole=0.0, alpha=1.0, hr=95, hx=0, hy=40, glow=0.0):
    """open palm facing the viewer, fingers up. hole 0..1 shows the sharp room through a circle in the palm."""
    if alpha <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.push_group()
    # wrist / forearm
    rrect(ctx, -110, 150, 220, 420, 90); ctx.set_source(grad(150, 570, SK1, SKD)); ctx.fill()
    # fingers
    for k, (fx, fl, fa) in enumerate(((-120, 230, -0.12), (-42, 285, -0.03), (40, 290, 0.03), (118, 245, 0.12))):
        ctx.save(); ctx.translate(fx, -120); ctx.rotate(fa)
        rrect(ctx, -36, -fl, 72, fl + 60, 36); ctx.set_source(grad(-fl, 60, '#ffe3c8', SK1, -36, 36)); ctx.fill()
        ctx.set_source_rgba(*hexc(SKD, 0.5)); ctx.set_line_width(4)
        for cy in (-fl*0.36, -fl*0.66):
            ctx.move_to(-24, cy); ctx.curve_to(-8, cy + 8, 8, cy + 8, 24, cy); ctx.stroke()
        ctx.restore()
    # thumb (to the right, viewer's side)
    ctx.save(); ctx.translate(170, 60); ctx.rotate(0.85)
    rrect(ctx, -38, -210, 76, 230, 38); ctx.set_source(grad(-210, 20, '#ffe3c8', SK1, -38, 38)); ctx.fill()
    ctx.restore()
    # palm
    rrect(ctx, -175, -170, 350, 360, 120); ctx.set_source(grad(-170, 190, SK0, SK1)); ctx.fill()
    g = cairo.RadialGradient(-30, 0, 10, 0, 20, 200); g.add_color_stop_rgba(0, 1, 0.9, 0.8, 0.5); g.add_color_stop_rgba(1, 1, 0.9, 0.8, 0)
    ctx.set_source(g); ctx.arc(0, 20, 200, 0, 2*math.pi); ctx.fill()
    ctx.set_source_rgba(*hexc(SKD, 0.55)); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-150, -60); ctx.curve_to(-60, -30, 40, -60, 150, -110); ctx.stroke()       # heart line
    ctx.move_to(-150, 10); ctx.curve_to(-60, 20, 20, 0, 90, -20); ctx.stroke()            # head line
    ctx.move_to(-60, -20); ctx.curve_to(-110, 60, -90, 130, -40, 175); ctx.stroke()       # life line
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
    if hole > 0:
        # the far view inside the hole: the bright barred window of the room, centred on the hole (device coords)
        dx, dy = ctx.user_to_device(hx, hy); dr = ctx.user_to_device_distance(hr, 0)[0]
        ctx.save(); ctx.arc(hx, hy, hr, 0, 2*math.pi); ctx.clip()
        m = ctx.get_matrix(); ctx.identity_matrix()
        k = max(0.35, dr/115.0); ctx.translate(dx, dy); ctx.scale(k, k)
        ctx.set_source_surface(T.room(), -155, -725); ctx.paint_with_alpha(alpha*hole)
        ctx.set_matrix(m); ctx.restore()
        rg = cairo.RadialGradient(hx, hy, hr*0.75, hx, hy, hr*1.12)
        rg.add_color_stop_rgba(0, 0.3, 0.15, 0.1, 0); rg.add_color_stop_rgba(0.75, 0.35, 0.18, 0.1, 0.35*hole*alpha); rg.add_color_stop_rgba(1, 0.35, 0.18, 0.1, 0)
        ctx.set_source(rg); ctx.arc(hx, hy, hr*1.12, 0, 2*math.pi); ctx.fill()
        if glow > 0:
            ctx.set_source_rgba(1, 0.9, 0.3, 0.9*glow*alpha); ctx.set_line_width(8); ctx.arc(hx, hy, hr + 10, 0, 2*math.pi); ctx.stroke()
    ctx.restore()

def paper(ctx, x, y, p, s=1.0, alpha=1.0):
    """sheet of paper rolling into a tube (p 0 flat sheet -> 1 tube). y = centre."""
    if alpha <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    w = lerp(460, 130, smooth(p)); h = 620
    g = cairo.LinearGradient(-w/2, 0, w/2, 0)
    e = 0.15 + 0.55*p
    g.add_color_stop_rgba(0, 1 - e, 1 - e, 1 - e*0.9, alpha); g.add_color_stop_rgba(0.35, 1, 1, 1, alpha)
    g.add_color_stop_rgba(0.6, 0.97, 0.97, 1, alpha); g.add_color_stop_rgba(1, 1 - e*0.8, 1 - e*0.8, 1 - e*0.7, alpha)
    rrect(ctx, -w/2 + 8, -h/2 + 12, w, h, 18); ctx.set_source_rgba(0, 0, 0, 0.25*alpha); ctx.fill()
    rrect(ctx, -w/2, -h/2, w, h, 18 + 40*p); ctx.set_source(g); ctx.fill()
    if p < 0.6:
        ctx.set_source_rgba(0.55, 0.7, 0.95, (0.6 - p)*alpha); ctx.set_line_width(3)
        for k in range(10):
            yy = -h/2 + 80 + k*52; ctx.move_to(-w/2 + 30, yy); ctx.line_to(w/2 - 30, yy); ctx.stroke()
    if p > 0.6:
        a = (p - 0.6)/0.4*alpha
        ctx.save(); ctx.translate(0, -h/2); ctx.scale(1, 0.35)
        ctx.arc(0, 0, w/2, 0, 2*math.pi); ctx.set_source_rgba(0.85, 0.85, 0.9, a); ctx.fill()
        ctx.arc(0, 0, w/2 - 14, 0, 2*math.pi); ctx.set_source_rgba(0.25, 0.22, 0.3, a); ctx.fill()
        ctx.restore()
    ctx.restore()

def tube_view(ctx, cx, cy, r, alpha=1.0):
    """what the right eye sees: dark tube wall around a round sharp view of the room"""
    if alpha <= 0: return
    ctx.save()
    ctx.set_source_rgba(0.12, 0.1, 0.16, 0.92*alpha); ctx.paint()
    g = cairo.RadialGradient(cx, cy, r, cx, cy, r*2.6)
    g.add_color_stop_rgba(0, 0.95, 0.95, 0.98, 0.85*alpha); g.add_color_stop_rgba(0.35, 0.6, 0.6, 0.66, 0.6*alpha); g.add_color_stop_rgba(1, 0.1, 0.1, 0.14, 0)
    ctx.set_source(g); ctx.arc(cx, cy, r*2.6, 0, 2*math.pi); ctx.fill()
    ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.clip()
    ctx.translate(cx, cy); k = r/115.0; ctx.scale(k, k)
    ctx.set_source_surface(T.room(), -155, -725); ctx.paint_with_alpha(alpha)
    ctx.restore()

def pov(ctx, t, m=0.0, hole=None, py=1020, glow=0.0):
    """first-person: m 0 = two separate pictures (palm left, tube view right), 1 = fused (hole in the palm)."""
    ctx.set_source_surface(T.blur_room()); ctx.paint()
    hx = lerp(330, 540, smooth(m)); vx = lerp(760, 540, smooth(m))
    hr = 100
    if m < 0.999:
        a = 1 - smooth(m)
        ctx.save(); ctx.rectangle(540, 0, 540, H); ctx.clip(); ctx.restore()
        ctx.save(); tube_view(ctx, vx, py + 40, hr, alpha=0.55*a); ctx.restore()
    palm(ctx, hx, py, 1.25, hole=smooth(m) if hole is None else hole, hr=hr/1.25, hx=0, hy=32, glow=glow)

def kid_tube(ctx, x, s, t, mood='smile', hand=0.0, tube=1.0):
    """kid holding the paper tube to his right eye (screen left) and, with hand 0..1, raising the left palm beside it"""
    orig = T.arm
    T.arm = lambda ctx, side, a, glow=0.0: (side*118, -300)
    T.kid(ctx, x, T.FEET, s, t, mood=mood, bob=False)
    T.arm = orig
    ctx.save(); ctx.translate(x, T.FEET); ctx.scale(s, s)
    ey = -795
    # right arm (screen left) to the tube
    T.limb(ctx, -118, -540, -250, -600, 78, '#ffe066', '#e0a800')
    T.limb(ctx, -250, -600, -110, -760, 58, '#f8d2ae', T.SKIN_D)
    # tube pointing at the viewer: rim ring over the eye
    if tube > 0:
        ctx.save(); ctx.translate(-62, ey + 5)
        ctx.arc(0, 0, 66, 0, 2*math.pi); ctx.set_source(grad(-66, 66, '#ffffff', '#c8c8d6')); ctx.fill()
        ctx.arc(0, 0, 46, 0, 2*math.pi); ctx.set_source_rgba(0.25, 0.22, 0.3, 1); ctx.fill()
        ctx.arc(0, 0, 66, 0, 2*math.pi); ctx.set_source_rgba(0.6, 0.6, 0.7, 1); ctx.set_line_width(4); ctx.stroke()
        ctx.restore()
        ctx.arc(-120, -770, 34, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f8d2ae')); ctx.fill()     # fist holding it
    # left arm (screen right): raised palm next to the tube
    hp = smooth(hand)
    if hp > 0:
        hx, hy = lerp(260, 70, hp), lerp(-420, -800, hp)
        T.limb(ctx, 118, -540, 250, lerp(-470, -620, hp), 78, '#ffe066', '#e0a800')
        T.limb(ctx, 250, lerp(-470, -620, hp), hx + 40, hy + 120, 58, '#f8d2ae', T.SKIN_D)
        # back of the hand (palm faces the kid)
        ctx.save(); ctx.translate(hx + 20, hy + 10); ctx.scale(0.36, 0.36)
        for k, fx in enumerate((-120, -42, 40, 118)):
            fl = (230, 285, 290, 245)[k]
            rrect(ctx, fx - 36, -120 - fl, 72, fl + 60, 36); ctx.set_source(grad(-120 - fl, -60, '#f6c49c', SKD)); ctx.fill()
            rrect(ctx, fx - 24, -120 - fl + 8, 48, 50, 18); ctx.set_source_rgba(1, 0.8, 0.78, 0.9); ctx.fill()
        ctx.save(); ctx.translate(-170, 60); ctx.rotate(-0.85); rrect(ctx, -38, -210, 76, 230, 38); ctx.set_source(grad(-210, 20, '#f6c49c', SKD)); ctx.fill(); ctx.restore()
        rrect(ctx, -175, -170, 350, 360, 120); ctx.set_source(grad(-170, 190, '#f6c49c', SK1)); ctx.fill()
        ctx.restore()
    else:
        T.limb(ctx, 118, -540, 140, -300, 78, '#ffe066', '#e0a800')
    ctx.restore()

# ------------------------------------------------------------------ diagrams
def dark(ctx):
    g = cairo.RadialGradient(540, 900, 50, 540, 900, 1100); g.add_color_stop_rgba(0, *hexc('#221c48')); g.add_color_stop_rgba(1, *hexc('#0e0c22'))
    ctx.set_source(g); ctx.paint()

def eyeball(ctx, x, y, r, look=(0, -1), p=1.0):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    g = cairo.RadialGradient(-r*0.3, -r*0.3, 2, 0, 0, r); g.add_color_stop_rgba(0, 1, 1, 1, 1); g.add_color_stop_rgba(1, 0.82, 0.84, 0.92, 1)
    ctx.set_source(g); ctx.arc(0, 0, r, 0, 2*math.pi); ctx.fill()
    ix, iy = look[0]*r*0.5, look[1]*r*0.5
    ctx.arc(ix, iy, r*0.45, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#4a8a3a')); ctx.fill()
    ctx.arc(ix, iy, r*0.22, 0, 2*math.pi); ctx.set_source_rgba(0.05, 0.05, 0.08, 1); ctx.fill()
    ctx.arc(ix + r*0.12, iy - r*0.12, r*0.08, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    ctx.restore()

def dash(ctx, x0, y0, x1, y1, col, a, w=8, phase=0.0):
    if a <= 0: return
    ctx.save(); ctx.set_source_rgba(*hexc(col, a)); ctx.set_line_width(w); ctx.set_dash([26, 18], phase)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.stroke(); ctx.restore()

def topdown(ctx, t, t0):
    """seen from above: left eye looks at the palm, right eye looks through the tube to the far wall"""
    dark(ctx); sparkles(ctx, t, n=8, ymin=450, ymax=1450, col=(0.6, 0.7, 1))
    rrect(ctx, 90, 470, 900, 70, 14); ctx.set_source(grad(470, 540, '#8a7a6a', '#5a4a3e')); ctx.fill()
    tag(ctx, 540, 592, 'ദൂരെ ചുമര്', prog(t, t0 + 0.2, 0.3), col='#ffd23f', bg='#2a1a50', size=34)
    eL, eR, ey = 430, 650, 1380
    ctx.save(); ctx.translate(540, ey + 150); ctx.scale(1.0, 0.8); ctx.arc(0, 0, 230, 0, 2*math.pi); ctx.restore()
    ctx.set_source(grad(ey, ey + 330, '#4a2e1e', '#20120a')); ctx.fill()
    for ex in (eL, eR): eyeball(ctx, ex, ey, 52, look=(0, -1), p=prog(t, t0, 0.3))
    pa = prog(t, t0 + 0.4, 0.3)
    if pa > 0:   # tube from the right eye
        rrect(ctx, eR - 42, 960, 84, ey - 60 - 960, 12); ctx.set_source_rgba(*hexc('#f4f4fa', pa)); ctx.fill()
        ctx.set_source_rgba(*hexc('#9a9ab0', pa)); ctx.set_line_width(4); rrect(ctx, eR - 42, 960, 84, ey - 60 - 960, 12); ctx.stroke()
        tag(ctx, eR + 190, 1080, 'പേപ്പർ കുഴൽ', pa, col='#2a1a50', bg='#ffffff', size=34)
    pb = prog(t, t0 + 0.8, 0.3)
    if pb > 0:   # palm against the tube, halfway, in front of the left eye
        rrect(ctx, eL - 110, 1150, eR - 42 - (eL - 110), 46, 20); ctx.set_source_rgba(*hexc('#f3c39a', pb)); ctx.fill()
        tag(ctx, eL - 120, 1090, 'ഇടതു കൈപ്പത്തി', pb, col='#ffffff', bg='#c06a2a', size=34)
    ph = -t*40
    a = prog(t, t0 + 1.3, 0.4)
    dash(ctx, eL, ey - 50, eL, 1205, '#4fb4ff', a, phase=ph)
    dash(ctx, eR, ey - 70, eR, 545, '#ff9a2a', a, phase=ph)
    tag(ctx, eL - 150, ey + 20, 'ഇടതു കണ്ണ്', prog(t, t0 + 1.1, 0.3), col='#ffffff', bg='#2f6fd0', size=34)
    tag(ctx, eR + 160, ey + 20, 'വലതു കണ്ണ്', prog(t, t0 + 1.3, 0.3), col='#ffffff', bg='#d0702a', size=34)
    q = prog(t, t0 + 2.2, 0.4)
    if q > 0:
        ctx.save(); ctx.translate(540, 760); ctx.scale(back(q), back(q))
        rrect(ctx, -210, -42, 420, 84, 42); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
        text(ctx, '2 ചിത്രങ്ങൾ', 0, 16, 46, '#2a1a50'); ctx.restore()

def panel(ctx, x, y, w, h, title, col, kind, t, p, s=0.5, hole=0.0):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    rrect(ctx, -w/2 + 6, -h/2 + 10, w, h, 30); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    rrect(ctx, -w/2, -h/2, w, h, 30); ctx.set_source(grad(-h/2, h/2, '#3a3470', '#221c48')); ctx.fill()
    ctx.save(); rrect(ctx, -w/2 + 6, -h/2 + 6, w - 12, h - 12, 26); ctx.clip()
    # local mini room picture
    ctx.save(); ctx.scale(w/W, w/W); ctx.translate(-W/2, -H/2 + 80)
    if kind == 'palm':
        ctx.set_source_surface(T.blur_room()); ctx.paint()
        palm(ctx, W/2, H/2 - 60, 1.75, hole=0.0)
    elif kind == 'tube':
        tube_view(ctx, W/2, H/2, 230)
    else:
        ctx.set_source_surface(T.blur_room()); ctx.paint()
        palm(ctx, W/2, H/2 - 60, 1.75, hole=hole, hr=105, hx=0, hy=20, glow=hole)
    ctx.restore(); ctx.restore()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(6); rrect(ctx, -w/2, -h/2, w, h, 30); ctx.stroke()
    text(ctx, title, 0, -h/2 - 24, 46, col)
    ctx.restore()

def views(ctx, t, t0, mode):
    dark(ctx); sparkles(ctx, t, n=8, ymin=450, ymax=1450, col=(0.6, 0.7, 1))
    if mode == 'views':
        panel(ctx, 285, 880, 460, 560, 'ഇടതു കണ്ണിൽ', '#4fb4ff', 'palm', t, prog(t, t0 + 0.2, 0.35))
        panel(ctx, 795, 880, 460, 560, 'വലതു കണ്ണിൽ', '#ff9a2a', 'tube', t, prog(t, t0 + 1.0, 0.35))
        tag(ctx, 285, 1240, 'കൈപ്പത്തി', prog(t, t0 + 0.6, 0.3), col='#ffffff', bg='#2f6fd0', size=42)
        tag(ctx, 795, 1240, 'വട്ടത്തിൽ ദൂരക്കാഴ്ച', prog(t, t0 + 1.4, 0.3), col='#ffffff', bg='#d0702a', size=42)
    else:
        T.brain(ctx, 540, 620 + 8*math.sin(t*3), 0.5, t, glow=0.8)
        for x0, dl in ((150, 0), (930, 0.2)):
            a = prog(t, t0 + 0.3 + dl, 0.4)
            T.signal(ctx, [(x0, 820), (lerp(x0, 540, 0.5), 760), (540, 690)], t, a)
        panel(ctx, 540, 1120, 560, 520, 'ഒറ്റ ചിത്രം', '#ffd23f', 'fused', t, prog(t, t0 + 0.6, 0.4),
              hole=sprog(t, t0 + 1.4, 0.8))
        tag(ctx, 540, 1430, 'കൈയിൽ ദ്വാരം!', prog(t, t0 + 2.2, 0.3), col='#ffffff', bg='#2fa86a', size=52)

def hand_arrows(ctx, t, x, y):
    """small back-and-forth arrows: move the hand along the tube"""
    o = 16*math.sin(t*3)
    ctx.set_source_rgba(*hexc('#ffd23f', 0.95)); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for sd in (-1, 1):
        yy = y + sd*(60 + o)
        ctx.move_to(x, yy); ctx.line_to(x, yy + sd*50); ctx.move_to(x - 22, yy + sd*28); ctx.line_to(x, yy + sd*50); ctx.line_to(x + 22, yy + sd*28); ctx.stroke()

# ------------------------------------------------------------------ beats
COL_O, COL_G, COL_B, COL_R, COL_Y = T.COL_O, T.COL_G, T.COL_B, T.COL_R, T.COL_Y
BEATS = [
 dict(id='h1', sc='hook', ml='നിങ്ങളുടെ കൈയിൽ, ഒരു ദ്വാരം വരും! കൂടെ ചെയ്തു നോക്കൂ!', l1='നിങ്ങളുടെ കൈയിൽ', l2='ഒരു *ദ്വാരം* വരും!', col=COL_O),
 dict(id='s1', sc='paper', ml='സ്റ്റെപ്പ് ഒന്ന്. ഒരു പേപ്പർ എടുത്ത്, ചുരുട്ടി, ഒരു കുഴലാക്കൂ.', l1='ഒരു പേപ്പർ എടുത്ത്', l2='ചുരുട്ടി *കുഴലാക്കൂ*', col=COL_G, badge='സ്റ്റെപ്പ് 1'),
 dict(id='s2', sc='kidtube', ml='സ്റ്റെപ്പ് രണ്ട്. കുഴൽ വലതു കണ്ണിൽ ചേർത്ത്, ദൂരേക്ക് നോക്കൂ.', l1='കുഴൽ *വലതു കണ്ണിൽ*', l2='ദൂരേക്ക് നോക്കൂ', col=COL_B, badge='സ്റ്റെപ്പ് 2'),
 dict(id='s3', sc='kidtube2', ml='രണ്ടു കണ്ണും തുറന്നു തന്നെ വെക്കണം!', l1='*രണ്ടു കണ്ണും*', l2='തുറന്നു വെക്കൂ!', col=COL_Y),
 dict(id='s4', sc='kidhand', ml='സ്റ്റെപ്പ് മൂന്ന്. ഇടതു കൈപ്പത്തി, കുഴലിന്റെ വശത്ത് ചേർത്തു വെക്കൂ.', l1='*ഇടതു കൈപ്പത്തി*', l2='കുഴലിന്റെ വശത്ത് വെക്കൂ', col=COL_O, badge='സ്റ്റെപ്പ് 3'),
 dict(id='s5', sc='cdpov', ml='പത്തു സെക്കൻഡ്, ദൂരേക്ക് തന്നെ നോക്കിക്കൊണ്ടിരിക്കൂ. തുടങ്ങാം!', l1='10 സെക്കൻഡ്', l2='ദൂരേക്ക് തന്നെ നോക്കൂ!', col=COL_G, cd=True),
 dict(id='c1', sc='cdpov', at=0.4, ml='കൈപ്പത്തിയുടെ നടുവിൽ, എന്തോ തെളിഞ്ഞു വരുന്നുണ്ടോ?', l1='കൈപ്പത്തിയുടെ നടുവിൽ', l2='എന്തോ *തെളിയുന്നുണ്ടോ?*', col=COL_Y),
 dict(id='c2', sc='cdpov', at=5.0, ml='കാണുന്നില്ലെങ്കിൽ, കൈ പതുക്കെ, മുന്നോട്ടും പിന്നോട്ടും നീക്കൂ.', l1='കൈ പതുക്കെ', l2='*മുന്നോട്ടും പിന്നോട്ടും*', col=COL_O),
 dict(id='f1', sc='hole', at=10.0, ml='നോക്കൂ! നിങ്ങളുടെ കൈയുടെ നടുവിൽ, ഒരു വലിയ ദ്വാരം!', l1='നോക്കൂ! കൈയുടെ നടുവിൽ', l2='ഒരു വലിയ *ദ്വാരം!*', col=COL_G),
 dict(id='n1', sc='twoeyes', ml='എന്താണ് സംഭവിച്ചത്? ഓരോ കണ്ണും, ഓരോ ചിത്രമാണ് കാണുന്നത്.', l1='ഓരോ കണ്ണും', l2='ഓരോ *ചിത്രം* കാണുന്നു', col=COL_Y),
 dict(id='n2', sc='views', ml='ഇടതു കണ്ണ് കൈപ്പത്തി കാണുന്നു. വലതു കണ്ണ്, കുഴലിലൂടെ ദൂരക്കാഴ്ച കാണുന്നു.', l1='ഇടതു കണ്ണിൽ കൈപ്പത്തി', l2='വലതു കണ്ണിൽ *ദൂരക്കാഴ്ച*', col=COL_B),
 dict(id='n3', sc='combine', ml='തലച്ചോർ, രണ്ടും ചേർത്ത് ഒറ്റ ചിത്രമാക്കുന്നു. അപ്പോൾ കൈയിൽ ദ്വാരം!', l1='രണ്ടും ചേർത്ത് ഒറ്റ ചിത്രം', l2='കൈയിൽ *ദ്വാരം!*', col=COL_G),
 dict(id='n4', sc='name', ml='ഇതാണ്, കൈയിലെ ദ്വാരം എന്ന മായക്കാഴ്ച.', l1='ഇതാണ്', l2='*കൈയിലെ ദ്വാരം*', col=COL_Y),
 dict(id='e1', sc='end1', ml='നിങ്ങളുടെ കൈയിൽ ദ്വാരം കണ്ടോ? കമന്റിൽ പറയൂ!', l1='നിങ്ങൾ ദ്വാരം കണ്ടോ?', l2='*കമന്റിൽ* പറയൂ!', col=COL_G),
 dict(id='e2', sc='share', ml='കൂട്ടുകാർക്കും അയച്ചു കൊടുക്കൂ!', l1='കൂട്ടുകാർക്കും', l2='*അയച്ചു* കൊടുക്കൂ!', col=COL_O),
 dict(id='e3', sc='follow', ml='കൂടുതൽ ട്രിക്കുകൾക്ക്, ഫോളോ ചെയ്യൂ!', l1='കൂടുതൽ ട്രിക്കുകൾക്ക്', l2='*ഫോളോ* ചെയ്യൂ!', col=COL_Y, post=0.8),
]

def draw_factory(tl):
    cd0 = tl.cd0
    def draw(ctx, t):
        i = 0
        for j, b in enumerate(tl.beats):
            if t >= b['t0'] - 0.12: i = j
        b = tl.beats[i]; t0, t1 = b['t0'], b['t1']; sc = b['sc']
        z = 1.0 + 0.07*(1 - sprog(t, t0 - 0.12, 0.35)) + 0.025*prog(t, t0, max(1, t1 - t0 + 0.5))
        ctx.save(); ctx.translate(W/2, H*0.5); ctx.scale(z, z); ctx.translate(-W/2, -H*0.5)
        if sc == 'hook':
            pov(ctx, t, m=1.0, hole=0.4 + 0.6*sprog(t, t0 + 0.3, 0.7), glow=sprog(t, t0 + 0.6, 0.4))
            sparkles(ctx, t, n=10, ymin=780, ymax=1250)
            otext(ctx, '?', 880, 700 + 12*math.sin(t*4), 170, '#ffd23f', alpha=prog(t, t0 + 0.6, 0.2))
            otext(ctx, '!', 200, 700 + 12*math.sin(t*4 + 1), 150, '#ff4a4a', alpha=prog(t, t0 + 0.8, 0.2))
        elif sc == 'paper':
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.35)
            paper(ctx, 540, 930, sprog(t, t0 + 1.4, 1.8))
            badge(ctx, 780, 520, b['badge'], prog(t, t0 + 0.2, 0.35))
            tag(ctx, 540, 1330, 'പേപ്പർ കുഴൽ', prog(t, t0 + 3.0, 0.3), col='#2a1a50', bg='#ffd23f', size=46)
        elif sc in ('kidtube', 'kidtube2', 'kidhand'):
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.3)
            hand = sprog(t, t0 + 1.0, 1.0) if sc == 'kidhand' else 0.0
            kid_tube(ctx, 540, 0.95, t, mood='smile', hand=hand)
            if b.get('badge'): badge(ctx, 830, 520, b['badge'], prog(t, t0 + 0.2, 0.35), col='#2f6fd0' if sc == 'kidtube' else '#2fa86a')
            fy = T.FEET - 795*0.95
            if sc == 'kidtube':
                tag(ctx, 300, fy - 170, 'വലതു കണ്ണ്', prog(t, t0 + 1.2, 0.3), col='#ffffff', bg='#d0702a', size=40)
            elif sc == 'kidtube2':
                for k, x in enumerate((540 - 0.95*62, 540 + 0.95*62)):
                    a = prog(t, t0 + 0.4 + 0.3*k, 0.3)
                    if a > 0:
                        ctx.set_source_rgba(*hexc('#3fe08a', a)); ctx.set_line_width(7); ctx.arc(x, fy + 5, 80, 0, 2*math.pi); ctx.stroke()
                tag(ctx, 540, fy - 190, 'രണ്ടും തുറന്ന്', prog(t, t0 + 1.0, 0.3), col='#2a1a50', bg='#3fe08a', size=42)
            else:
                tag(ctx, 830, fy + 120, 'ഇടതു കൈ', prog(t, t0 + 1.8, 0.3), col='#ffffff', bg='#c06a2a', size=40)
        elif sc in ('cdpov', 'hole'):
            if cd0 is None or t < cd0: m = 0.0
            else: m = sprog(t, cd0 + 1.0, 5.5)
            pov(ctx, t, m=m if sc == 'cdpov' else 1.0, glow=prog(t, t0 + 0.3, 0.4) if sc == 'hole' else 0.0)
            if sc == 'cdpov':
                T.countdown(ctx, 880, 600, 85, t, cd0)
                if cd0 and t > cd0 + 1.0: tag(ctx, 540, 1330, 'രണ്ടു കണ്ണും തുറന്ന്', 1.0, col='#ffffff', bg='#2f6fd0', size=40)
                if cd0 and t > cd0 + 5.0: hand_arrows(ctx, t, 170, 1000)
            else:
                check(ctx, 860, 700, prog(t, t0 + 0.4, 0.35))
                tag(ctx, 540, 1330, 'കൈയിൽ ദ്വാരം!', prog(t, t0 + 0.6, 0.3), col='#ffffff', bg='#2fa86a', size=52)
        elif sc == 'twoeyes':
            topdown(ctx, t, t0)
        elif sc in ('views', 'combine'):
            views(ctx, t, t0, sc)
        elif sc == 'name':
            ctx.set_source_rgba(*hexc('#12103a')); ctx.paint()
            ctx.save(); ctx.translate(540, 900); ctx.rotate(t*0.2)
            for k in range(16):
                ctx.move_to(0, 0); ctx.arc(0, 0, 1600, k*2*math.pi/16, (k + 0.5)*2*math.pi/16); ctx.close_path(); ctx.set_source_rgba(0.35, 0.3, 0.9, 0.18); ctx.fill()
            ctx.restore()
            pp = back(prog(t, t0, 0.4))
            if pp > 0.05:
                ctx.save(); ctx.translate(540, 700); ctx.scale(pp, pp); ctx.translate(-540, -700)
                palm(ctx, 540, 700, 0.75, hole=1.0, hr=95, hx=0, hy=32, glow=1.0)
                ctx.restore()
            p = back(prog(t, t0 + 0.4, 0.4))
            if p > 0.12:
                ctx.save(); ctx.translate(540, 1060); ctx.scale(p, p)
                otext(ctx, 'കൈയിലെ', 0, 0, 120, '#ffd23f', lw=18)
                otext(ctx, 'ദ്വാരം', 0, 150, 130, '#ffffff', lw=18)
                ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(38)
                s = 'Hole-in-the-Hand Illusion (binocular vision)'; xb, yb, w_, h_, xa, ya = ctx.text_extents(s)
                ctx.move_to(-w_/2 - xb, 250); ctx.set_source_rgba(0.8, 0.8, 1, 0.85); ctx.show_text(s)
                ctx.restore()
            sparkles(ctx, t, n=16, ymin=450, ymax=1350)
        elif sc in ('end1', 'share'):
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.3)
            kid_tube(ctx, 540, 0.95, t, mood='wow' if sc == 'share' else 'smile', hand=1.0)
            if sc == 'end1': MS.comment_box(ctx, 1180, ['ക', 'കണ്ടു', 'കണ്ടു!'], t, t0)
            else:
                for k, x in enumerate((180, 900)): otext(ctx, 'ഹ ഹ', x, 640 + 10*math.sin(t*6 + k), 80, '#ffd23f', alpha=prog(t, t0 + 0.3 + 0.2*k, 0.2))
                tag(ctx, 540, 1440, 'കൂട്ടുകാരന് അയക്കൂ', prog(t, t0 + 0.2, 0.3), col='#ffffff', bg='#ff7a2a', size=50)
        elif sc == 'follow':
            ctx.set_source(grad(0, H, '#1a1440', '#3a1a5a')); ctx.paint()
            sparkles(ctx, t, n=18, ymin=420, ymax=1400, col=(0.9, 0.8, 1))
            T.brain(ctx, 540, 640 + 10*math.sin(t*3), 0.8, t)
            T.follow_btn(ctx, 540, 960, t, following=(t - t0) > 2.4)
            T.hand_tap(ctx, 540, 960, t, t0 + 1.8)
            otext(ctx, 'ദിവസവും പുതിയ ട്രിക്കുകൾ', 540, 1190, 60, '#ffd23f', alpha=prog(t, t0 + 0.5, 0.3))
        ctx.restore()
        fl = 1 - prog(t, t0 - 0.12, 0.12)
        if 0 < fl < 1 and i: ctx.set_source_rgba(1, 1, 1, 0.22*fl); ctx.paint()
        g = cairo.LinearGradient(0, 0, 0, 420); g.add_color_stop_rgba(0, 0, 0, 0, 0.45); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.set_source(g); ctx.rectangle(0, 0, W, 420); ctx.fill()
        cap2(ctx, b['l1'], b['l2'], b['col'], t, t0, t1)
    return draw

def sfx_list(tl):
    sfx = []; cd0 = tl.cd0
    for i, b in enumerate(tl.beats):
        if i: sfx.append((b['t0'] - 0.12, 'whoosh', 0.5))
        if b['id'] == 'h1': sfx.append((b['t0'] + 0.3, 'pop', 0.7))
        if b.get('badge'): sfx.append((b['t0'] + 0.2, 'pop', 0.7))
        if b['sc'] in ('views', 'combine', 'name'): sfx.append((b['t0'] + 0.5, 'pop', 0.5))
        if b['sc'] == 'hole': sfx.append((b['t0'] + 0.4, 'right', 0.5))
        if b['sc'] == 'end1':
            for k in range(4): sfx.append((b['t0'] + 0.35 + k*0.35, 'tick', 0.25))
        if b['sc'] == 'follow': sfx.append((b['t0'] + 2.4, 'pop', 0.6))
    for k in range(int(CD)):
        sfx.append((cd0 + k, 'tick', 0.2 if k < 7 else 0.4))
    sfx.append((cd0 + CD, 'right', 0.5))
    return sfx

if __name__ == '__main__':
    tl = T.TL(BEATS)
    total = tl.end + 0.4
    draw = draw_factory(tl)
    print('TOTAL', round(total, 1), 'cd0', round(tl.cd0, 1))
    for b in tl.beats: print(b['id'], round(b['t0'], 1), round(b['t1'], 1), round(b['t0'] - tl.cd0, 1))
    if 'stills' in sys.argv:
        k = 0
        for b in tl.beats:
            for tt in (b['t0'] + 0.9, b['t1'] - 0.05):
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); draw(ctx, tt)
                surf.write_to_png(f'{OUT}/f{k:02d}.png'); k += 1
    elif 'render' in sys.argv:
        aud = f'{OUT}/{NAME}.wav'; T.build_mix(aud, tl, sfx_list(tl), total)
        wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
