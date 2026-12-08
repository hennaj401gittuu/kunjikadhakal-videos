"""9:16 TRY IT Short for Kandupidi (8 Dec 2026, run A): A TINY FINGER WILL FLOAT IN THE AIR (floating finger /
'Frankfurter' / sausage illusion). Hold both index fingers tip to tip ~20-30 cm in front of the eyes, look PAST them at
the far wall: a small finger with a tip at both ends appears between them; pull the fingers ~1 cm apart and it floats.
Why: the two eyes see the fingers from two places; fixating far, the near fingers fall on non-matching retinal spots
(crossed double images) and the brain overlaps the two pictures, the two fingertips joining into a 'sausage'.
(michaelbach.de/ot/sze-Frankfurter). ALL on-screen text Malayalam (mlpatch + mltext); only the small scientific
sub-line + Follow button stay English. Reuses tryit_short.py / mae_short.py / foot_short.py helpers.
New: POV fingers (fist + index finger, nail, double/ghost images, soft blur), floating 'sausage' finger, kid with raised
fingers (own arm drawing), top-down eyes/gaze diagram, left-eye / right-eye picture panels + combine.
python3 finger_short.py stills | render"""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/tryit'); sys.path.insert(0, '/home/claude/pz')
import mlpatch
import wd
from wd import text, text_w
import tryit_short as T
import mae_short as MS
import foot_short as FS
from pz import clamp, prog, sprog, back, hexc, rrect, lerp, smooth

W, H = 1080, 1920
NAME = 'KP_Tiny_Floating_Finger_Mini'
OUT = T.OUT
T.CD_LEN = 10.0
CD = 10.0
otext, tag, cap2, grad, badge, check, sparkles = MS.otext, MS.tag, MS.cap2, T.grad, T.badge, T.check, T.sparkles
SK0, SK1, SKD, NAIL = '#ffd9b8', '#e9a77a', '#c98058', '#ffc4c0'

# ------------------------------------------------------------------ POV hand: fist + index finger pointing to centre
def finger(ctx, side, tx, y, s=1.0, alpha=1.0, flen=330):
    """side -1 = left hand (finger points right, tip at tx). s scale about the tip."""
    if alpha <= 0: return
    ctx.save(); ctx.translate(tx, y); ctx.scale(-side*s, s)       # local: finger points to -x ... flip so tip at 0
    ctx.push_group()
    fw = 76
    # fist
    fx = flen + 40
    rrect(ctx, flen - 30, -70, 250, 200, 70); ctx.set_source(grad(-70, 130, SK0, SK1)); ctx.fill()
    for k in range(3):                                          # curled fingers knuckles
        yy = 38 + k*30
        rrect(ctx, flen - 40, yy - 4, 120, 34, 17); ctx.set_source(grad(yy - 4, yy + 30, '#f6c49c', SKD)); ctx.fill()
    ctx.set_source_rgba(*hexc(SKD, 0.7)); ctx.set_line_width(4)
    for k in range(3):
        yy = 38 + k*30; ctx.move_to(flen - 30, yy + 30); ctx.line_to(flen + 70, yy + 30); ctx.stroke()
    # thumb on top
    rrect(ctx, flen - 10, -98, 170, 56, 28); ctx.set_source(grad(-98, -42, '#ffe0c6', SK1)); ctx.fill()
    rrect(ctx, flen - 4, -92, 46, 40, 14); ctx.set_source_rgba(*hexc(NAIL, 0.9)); ctx.fill()
    # index finger (capsule from tip 0 to flen)
    rrect(ctx, 0, -fw/2, flen + 40, fw, fw/2); ctx.set_source(grad(-fw/2, fw/2, '#ffe3c8', SK1)); ctx.fill()
    ctx.set_source_rgba(*hexc(SKD, 0.55)); ctx.set_line_width(4)
    for kx in (120, 235):                                       # joint creases
        ctx.move_to(kx, -fw/2 + 10); ctx.curve_to(kx - 6, -6, kx - 6, 6, kx, fw/2 - 12); ctx.stroke()
    rrect(ctx, 10, -fw/2 + 8, 62, fw - 26, 22); ctx.set_source(grad(-fw/2, fw/2, '#ffe4e2', NAIL)); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.5); rrect(ctx, 20, -fw/2 + 14, 30, 10, 5); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
    ctx.restore()

def sausage(ctx, x, y, L, s=1.0, alpha=1.0, glow=0.0):
    """floating mini finger with a nail-less tip at both ends"""
    if alpha <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if glow > 0:
        g = cairo.RadialGradient(0, 0, 10, 0, 0, L*0.9); g.add_color_stop_rgba(0, 1, 0.95, 0.5, 0.55*glow*alpha); g.add_color_stop_rgba(1, 1, 0.95, 0.5, 0)
        ctx.set_source(g); ctx.arc(0, 0, L*0.9, 0, 2*math.pi); ctx.fill()
    ctx.push_group()
    fw = 76
    rrect(ctx, -L/2, -fw/2, L, fw, fw/2); ctx.set_source(grad(-fw/2, fw/2, '#ffe3c8', SK1)); ctx.fill()
    for sd in (-1, 1):
        nx = sd*(L/2 - 40) - 31
        rrect(ctx, nx, -fw/2 + 8, 62, fw - 26, 22); ctx.set_source(grad(-fw/2, fw/2, '#ffe4e2', NAIL)); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.45); rrect(ctx, -L/2 + 30, -fw/2 + 10, L - 60, 10, 5); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
    ctx.set_source_rgba(*hexc('#8a4a2a', 0.8*alpha)); ctx.set_line_width(4); rrect(ctx, -L/2, -38, L, 76, 38); ctx.stroke()
    ctx.restore()

FS_ = 1.35
def pov(ctx, t, gap=0.0, ghost=0.0, saus=0.0, sL=170, sS=1.0, blur=0.0, y=1000, glow=0.0, wall_star=True):
    """first-person view: blurred far wall + two fingers. gap = distance between the tips (px).
    ghost 0..1: double images of the fingers (looking far). saus 0..1: floating finger alpha."""
    ctx.set_source_surface(T.blur_room()); ctx.paint()
    ctx.set_source_rgba(0.05, 0.04, 0.12, 0.25); ctx.paint()
    if wall_star:                                                # the far point on the wall
        a = 0.6 + 0.4*math.sin(t*3)
        g = cairo.RadialGradient(540, 640, 4, 540, 640, 60); g.add_color_stop_rgba(0, 1, 0.95, 0.4, a); g.add_color_stop_rgba(1, 1, 0.95, 0.4, 0)
        ctx.set_source(g); ctx.arc(540, 640, 60, 0, 2*math.pi); ctx.fill()
        ctx.arc(540, 640, 12, 0, 2*math.pi); ctx.set_source_rgba(1, 0.9, 0.3, 1); ctx.fill()
    D = 85*ghost
    base = 1.0 - 0.35*ghost
    for side in (-1, 1):
        tx = 540 + side*gap/2
        if ghost > 0.01:
            for o in (-D, D):
                if blur > 0:
                    for bx in (-6, 0, 6): finger(ctx, side, tx + o + bx*blur, y, FS_, 0.22*base)
                else: finger(ctx, side, tx + o, y, FS_, 0.55*base)
        else:
            if blur > 0:
                for bx in (-6, 0, 6): finger(ctx, side, tx + bx*blur, y, FS_, 0.36)
            else: finger(ctx, side, tx, y, FS_, 1.0)
    if saus > 0:
        sausage(ctx, 540, y + 2*math.sin(t*2.2)*saus, sL, sS*FS_, saus, glow)

def kid_fingers(ctx, x, s, t, mood='smile', look_far=False):
    """kid in the room holding both index fingers tip to tip in front of the face"""
    orig = T.arm
    T.arm = lambda ctx, side, a, glow=0.0: (side*118, -300)
    T.kid(ctx, x, T.FEET, s, t, mood=mood, bob=False)
    T.arm = orig
    ctx.save(); ctx.translate(x, T.FEET); ctx.scale(s, s)
    for side in (-1, 1):
        sx, sy = side*118, -540; ex, ey = side*235, -610; hx, hy = side*95, -735
        T.limb(ctx, sx, sy, ex, ey, 78, '#ffe066', '#e0a800')
        T.limb(ctx, ex, ey, hx, hy, 58, '#f8d2ae', T.SKIN_D)
    ctx.restore()
    # hands + fingers on top (screen coords), small scale
    for side in (-1, 1):
        finger(ctx, side, x + side*3*s, T.FEET - 745*s, 0.42*s, 1.0)
    if look_far:
        pass

# ------------------------------------------------------------------ diagrams
def dark(ctx):
    g = cairo.RadialGradient(540, 900, 50, 540, 900, 1100); g.add_color_stop_rgba(0, *hexc('#221c48')); g.add_color_stop_rgba(1, *hexc('#0e0c22'))
    ctx.set_source(g); ctx.paint()

def eyeball(ctx, x, y, r, look=(0, -1), lab=None, p=1.0):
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

def topdown(ctx, t, t0, mode):
    dark(ctx); sparkles(ctx, t, n=8, ymin=450, ymax=1450, col=(0.6, 0.7, 1))
    # wall
    rrect(ctx, 90, 470, 900, 70, 14); ctx.set_source(grad(470, 540, '#8a7a6a', '#5a4a3e')); ctx.fill()
    tag(ctx, 540, 600 - 8, 'ദൂരെ ചുമര്', prog(t, t0 + 0.2, 0.3), col='#ffd23f', bg='#2a1a50', size=34)
    star = (540, 505)
    a = 0.6 + 0.4*math.sin(t*3)
    ctx.arc(*star, 16, 0, 2*math.pi); ctx.set_source_rgba(1, 0.9, 0.3, a); ctx.fill()
    eL, eR, ey = 430, 650, 1380
    # head (top-down) behind the eyes
    ctx.save(); ctx.translate(540, ey + 150); ctx.scale(1.0, 0.8); ctx.arc(0, 0, 230, 0, 2*math.pi); ctx.restore()
    ctx.set_source(grad(ey, ey + 330, '#4a2e1e', '#20120a')); ctx.fill()
    for ex in (eL, eR): eyeball(ctx, ex, ey, 52, look=((540 - ex)/600, -1), p=prog(t, t0, 0.3))
    # fingers seen from above
    fy = 1040
    pa = prog(t, t0 + 0.4, 0.3)
    if pa > 0:
        for sd in (-1, 1):
            rrect(ctx, 540 + (0 if sd > 0 else -230), fy - 22, 230, 44, 22); ctx.set_source_rgba(*hexc('#f3c39a', pa)); ctx.fill()
            rrect(ctx, 540 + sd*230 - (90 if sd < 0 else 0) + (0 if sd < 0 else 0) - (0 if sd < 0 else 0), fy - 50, 90, 100, 36)
            ctx.set_source_rgba(*hexc('#e9a77a', pa)); ctx.fill()
        tag(ctx, 830, fy + 110, 'വിരലുകൾ', pa, col='#ffffff', bg='#c06a2a', size=34)
    ph = -t*40
    if mode == 'far':
        a = prog(t, t0 + 0.8, 0.4)
        for ex in (eL, eR): dash(ctx, ex, ey - 50, star[0], star[1] + 20, '#3fe08a', a, phase=ph)
        q = prog(t, t0 + 1.6, 0.4)
        if q > 0:
            ctx.set_source_rgba(*hexc('#ff4a4a', q)); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            for ex in (eL, eR):
                dash(ctx, ex, ey - 50, 540, fy + 30, '#ff4a4a', 0.5*q, w=6)
            ctx.move_to(250, fy - 110); ctx.line_to(330, fy - 190); ctx.move_to(330, fy - 110); ctx.line_to(250, fy - 190); ctx.stroke()
            tag(ctx, 290, fy - 240, 'ഇങ്ങോട്ട് അല്ല', q, col='#ffffff', bg='#c0392b', size=34)
            check(ctx, 860, 720, prog(t, t0 + 2.2, 0.35))
    else:   # two eyes, two places
        a = prog(t, t0 + 0.8, 0.4)
        dash(ctx, eL, ey - 50, 540, fy + 25, '#4fb4ff', a, phase=ph)
        dash(ctx, eR, ey - 50, 540, fy + 25, '#ff9a2a', a, phase=ph)
        tag(ctx, eL - 170, ey + 10, 'ഇടതു കണ്ണ്', prog(t, t0 + 0.6, 0.3), col='#ffffff', bg='#2f6fd0', size=34)
        tag(ctx, eR + 170, ey + 10, 'വലതു കണ്ണ്', prog(t, t0 + 0.9, 0.3), col='#ffffff', bg='#d0702a', size=34)
        q = prog(t, t0 + 2.0, 0.4)
        if q > 0:
            ctx.save(); ctx.translate(540, ey - 150); ctx.scale(back(q), back(q))
            rrect(ctx, -170, -40, 340, 80, 40); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
            text(ctx, '2 സ്ഥലം', 0, 16, 46, '#2a1a50'); ctx.restore()

def panel(ctx, x, y, w, h, title, col, shift, t, p, saus=0.0, s=0.42):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    rrect(ctx, -w/2 + 6, -h/2 + 10, w, h, 30); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    rrect(ctx, -w/2, -h/2, w, h, 30); ctx.set_source(grad(-h/2, h/2, '#3a3470', '#221c48')); ctx.fill()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(6); rrect(ctx, -w/2, -h/2, w, h, 30); ctx.stroke()
    ctx.save(); rrect(ctx, -w/2 + 6, -h/2 + 6, w - 12, h - 12, 26); ctx.clip()
    ctx.save(); ctx.scale(s, s)
    for side in (-1, 1):
        finger(ctx, side, shift/s, 30, 1.0, 1.0 if saus <= 0 else 0.55)
        if saus > 0:
            finger(ctx, side, -shift/s, 30, 1.0, 0.55)
    if saus > 0: sausage(ctx, 0, 30, 2*abs(shift)/s + 150, 1.0, saus, glow=1.0)
    ctx.restore(); ctx.restore()
    text(ctx, title, 0, -h/2 - 24, 46, col)
    ctx.restore()

def views(ctx, t, t0, mode):
    dark(ctx); sparkles(ctx, t, n=8, ymin=450, ymax=1450, col=(0.6, 0.7, 1))
    if mode == 'views':
        panel(ctx, 290, 760, 470, 330, 'ഇടതു കണ്ണിൽ', '#4fb4ff', 70, t, prog(t, t0 + 0.2, 0.35), s=0.5)
        panel(ctx, 790, 760, 470, 330, 'വലതു കണ്ണിൽ', '#ff9a2a', -70, t, prog(t, t0 + 0.9, 0.35), s=0.5)
        q = prog(t, t0 + 1.8, 0.4)
        if q > 0:
            for x0, col in ((290, '#4fb4ff'), (790, '#ff9a2a')):
                ctx.set_source_rgba(*hexc(col, q)); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                ctx.move_to(x0, 930); ctx.line_to(lerp(x0, 540, 0.6), 1080); ctx.stroke()
            tag(ctx, 540, 1180, 'ചിത്രം അല്പം മാറി', q, col='#ffd23f', bg='#2a1a50', size=46)
    else:
        T.brain(ctx, 540, 640 + 8*math.sin(t*3), 0.55, t, glow=0.8)
        for x0, col, dl in ((150, '#4fb4ff', 0), (930, '#ff9a2a', 0.2)):
            a = prog(t, t0 + 0.3 + dl, 0.4)
            T.signal(ctx, [(x0, 820), (lerp(x0, 540, 0.5), 760), (540, 700)], t, a)
        panel(ctx, 540, 1120, 760, 380, 'തലച്ചോർ ചേർത്തു വെക്കുമ്പോൾ', '#ffd23f', 60, t, prog(t, t0 + 0.6, 0.4),
              saus=prog(t, t0 + 1.6, 0.6), s=0.6)
        tag(ctx, 540, 1400, 'ഒരു കുഞ്ഞു വിരൽ!', prog(t, t0 + 2.4, 0.3), col='#ffffff', bg='#2fa86a', size=52)

def measure(ctx, x0, x1, y, lab, p):
    if p <= 0: return
    ctx.set_source_rgba(*hexc('#ffd23f', p)); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x0, y); ctx.line_to(x1, y); ctx.stroke()
    for x, sg in ((x0, 1), (x1, -1)):
        ctx.move_to(x, y); ctx.line_to(x + sg*30, y - 18); ctx.move_to(x, y); ctx.line_to(x + sg*30, y + 18); ctx.stroke()
    tag(ctx, (x0 + x1)/2, y - 55, lab, p, col='#2a1a50', bg='#ffd23f', size=40)

# ------------------------------------------------------------------ beats
COL_O, COL_G, COL_B, COL_R, COL_Y = T.COL_O, T.COL_G, T.COL_B, T.COL_R, T.COL_Y
BEATS = [
 dict(id='h1', sc='hook', ml='രണ്ടു വിരലുകൾക്കിടയിൽ, ഒരു കുഞ്ഞു വിരൽ പൊങ്ങും! കൂടെ ചെയ്യൂ!', l1='രണ്ടു വിരലുകൾക്കിടയിൽ', l2='ഒരു കുഞ്ഞു വിരൽ പൊങ്ങും!', col=COL_O),
 dict(id='s1', sc='kid', ml='സ്റ്റെപ്പ് ഒന്ന്. രണ്ടു കൈയിലെയും ചൂണ്ടുവിരൽ നീട്ടി, മുഖത്തിന് മുന്നിൽ പിടിക്കൂ.', l1='രണ്ടു ചൂണ്ടുവിരലും നീട്ടി', l2='മുഖത്തിന് മുന്നിൽ പിടിക്കൂ', col=COL_G, badge='സ്റ്റെപ്പ് 1'),
 dict(id='s2', sc='touch', ml='വിരൽത്തുമ്പുകൾ തമ്മിൽ മുട്ടിച്ച്, കണ്ണിൽ നിന്ന് ഒരു ചാൺ അകലെ വെക്കൂ.', l1='വിരൽത്തുമ്പുകൾ മുട്ടിച്ച്', l2='ഒരു ചാൺ അകലെ വെക്കൂ', col=COL_Y),
 dict(id='s3', sc='far', ml='സ്റ്റെപ്പ് രണ്ട്. വിരലിലേക്ക് നോക്കരുത്, ദൂരെ ചുമരിലേക്ക് നോക്കൂ.', l1='വിരലിലേക്ക് നോക്കരുത്', l2='ദൂരെ ചുമരിലേക്ക് നോക്കൂ', col=COL_B, badge='സ്റ്റെപ്പ് 2'),
 dict(id='s4', sc='cdpov', ml='പത്തു സെക്കൻഡ്, ദൂരേക്ക് തന്നെ നോക്കിക്കൊണ്ടിരിക്കൂ. തുടങ്ങാം!', l1='10 സെക്കൻഡ്', l2='ദൂരേക്ക് തന്നെ നോക്കൂ!', col=COL_G, cd=True),
 dict(id='c1', sc='cdpov', at=0.4, ml='വിരലുകൾക്കിടയിൽ, എന്തോ ഒന്ന് തെളിഞ്ഞു വരുന്നുണ്ടോ?', l1='വിരലുകൾക്കിടയിൽ', l2='എന്തോ തെളിയുന്നുണ്ടോ?', col=COL_Y),
 dict(id='c2', sc='cdpov', at=5.0, ml='ഇനി വിരലുകൾ, പതുക്കെ, ഒരു സെന്റിമീറ്റർ അകറ്റൂ.', l1='ഇനി വിരലുകൾ പതുക്കെ', l2='1 cm അകറ്റൂ', col=COL_O),
 dict(id='f1', sc='float', at=10.0, ml='നോക്കൂ! രണ്ടു തുമ്പുമുള്ള ഒരു കുഞ്ഞു വിരൽ, വായുവിൽ പൊങ്ങിക്കിടക്കുന്നു!', l1='രണ്ടു തുമ്പുള്ള കുഞ്ഞു വിരൽ', l2='വായുവിൽ പൊങ്ങുന്നു!', col=COL_G),
 dict(id='f2', sc='closer', ml='അടുപ്പിച്ചാൽ അത് വലുതാകും. വിരലിൽ നോക്കിയാൽ, മാഞ്ഞു പോകും!', l1='അടുപ്പിച്ചാൽ വലുതാകും', l2='നോക്കിയാൽ മാഞ്ഞുപോകും!', col=COL_R),
 dict(id='n1', sc='twoeyes', ml='നമ്മുടെ രണ്ടു കണ്ണും, വിരലിനെ രണ്ടു സ്ഥലത്തു നിന്നാണ് കാണുന്നത്.', l1='രണ്ടു കണ്ണും വിരലിനെ', l2='രണ്ടു സ്ഥലത്തു നിന്ന് കാണുന്നു', col=COL_Y),
 dict(id='n2', sc='views', ml='ദൂരേക്ക് നോക്കുമ്പോൾ, ഓരോ കണ്ണിലും ചിത്രം, അല്പം മാറി വീഴുന്നു.', l1='ഓരോ കണ്ണിലും ചിത്രം', l2='അല്പം മാറി വീഴുന്നു', col=COL_B),
 dict(id='n3', sc='combine', ml='തലച്ചോർ രണ്ടും ചേർത്തു വെക്കുമ്പോൾ, രണ്ടു തുമ്പുകൾ ചേർന്ന്, ഒരു കുഞ്ഞു വിരലാകുന്നു!', l1='രണ്ടു തുമ്പുകൾ ചേർന്ന്', l2='ഒരു കുഞ്ഞു വിരൽ!', col=COL_G),
 dict(id='n4', sc='name', ml='ഇതിനെ, ഫ്ലോട്ടിംഗ് ഫിംഗർ ഇല്യൂഷൻ, എന്നു പറയുന്നു.', l1='ഇതിന്റെ പേര്', l2='ഫ്ലോട്ടിംഗ് ഫിംഗർ ഇല്യൂഷൻ', col=COL_Y),
 dict(id='e1', sc='end1', ml='നിങ്ങൾ കുഞ്ഞു വിരൽ കണ്ടോ? കമന്റിൽ പറയൂ!', l1='നിങ്ങൾ കുഞ്ഞു വിരൽ കണ്ടോ?', l2='കമന്റിൽ പറയൂ!', col=COL_G),
 dict(id='e2', sc='share', ml='കൂട്ടുകാർക്കും അയച്ചു കൊടുക്കൂ!', l1='കൂട്ടുകാർക്കും', l2='അയച്ചു കൊടുക്കൂ!', col=COL_O),
 dict(id='e3', sc='follow', ml='കൂടുതൽ ട്രിക്കുകൾക്ക്, ഫോളോ ചെയ്യൂ!', l1='കൂടുതൽ ട്രിക്കുകൾക്ക്', l2='ഫോളോ ചെയ്യൂ!', col=COL_Y, post=0.8),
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
            pov(ctx, t, gap=90, ghost=0.0, saus=0.5 + 0.5*sprog(t, t0 + 0.3, 0.6), sL=200, glow=1.0, blur=0.0)
            sparkles(ctx, t, n=10, ymin=780, ymax=1250)
            otext(ctx, '?', 880, 760 + 12*math.sin(t*4), 170, '#ffd23f', alpha=prog(t, t0 + 0.6, 0.2))
            otext(ctx, '!', 200, 760 + 12*math.sin(t*4 + 1), 150, '#ff4a4a', alpha=prog(t, t0 + 0.8, 0.2))
        elif sc == 'kid':
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.3)
            kid_fingers(ctx, 540, 0.95, t, mood='smile')
            badge(ctx, 780, 560, b['badge'], prog(t, t0 + 0.2, 0.35))
            a = prog(t, t0 + 1.4, 0.3)
            tag(ctx, 540, T.FEET - 745*0.95 + 120, 'ചൂണ്ടുവിരൽ', a, col='#ffd23f', size=40)
        elif sc == 'touch':
            g = 260*(1 - sprog(t, t0 + 0.2, 1.2))
            pov(ctx, t, gap=g, wall_star=False)
            measure(ctx, 140, 940, 1330, '20-30 cm', prog(t, t0 + 1.6, 0.35))
            tag(ctx, 540, 1440, 'കണ്ണിൽ നിന്ന് ഒരു ചാൺ', prog(t, t0 + 2.0, 0.3), col='#ffffff', bg='#2a1a50', size=40)
        elif sc == 'far':
            topdown(ctx, t, t0, 'far')
            badge(ctx, 780, 1240, b['badge'], prog(t, t0 + 0.2, 0.35), col='#2f6fd0')
        elif sc in ('cdpov', 'float'):
            if cd0 is None or t < cd0: gh = 0.0
            else: gh = sprog(t, cd0 + 0.3, 3.0)
            sa = sprog(t, cd0 + 1.5, 2.5) if cd0 and t > cd0 else 0.0
            gp = 0.0 if (cd0 is None or t < cd0 + 5.6) else 90*sprog(t, cd0 + 5.6, 2.0)
            pov(ctx, t, gap=gp, ghost=gh*0.5, saus=sa, sL=170 + 0*gp, glow=1.0 if sc == 'float' else 0.3, blur=1.0)
            if sc == 'cdpov':
                T.countdown(ctx, 880, 560 + 40, 85, t, cd0)
                if cd0 and t > cd0 + 1.5: tag(ctx, 540, 1250, 'ദൂരേക്ക് നോക്കൂ', 1.0, col='#ffffff', bg='#2f6fd0', size=40)
                if cd0 and t > cd0 + 5.6:
                    for sd in (-1, 1):
                        ctx.set_source_rgba(*hexc('#ffd23f', 0.9)); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                        x = 540 + sd*(gp/2 + 330)
                        ctx.move_to(x, 880); ctx.line_to(x + sd*60, 880); ctx.line_to(x + sd*40, 860); ctx.move_to(x + sd*60, 880); ctx.line_to(x + sd*40, 900); ctx.stroke()
            else:
                check(ctx, 860, 700, prog(t, t0 + 0.4, 0.35))
                tag(ctx, 540, 1250, 'പൊങ്ങുന്ന കുഞ്ഞു വിരൽ!', prog(t, t0 + 0.6, 0.3), col='#ffffff', bg='#2fa86a', size=50)
        elif sc == 'closer':
            d = t - t0; half = (t1 - t0)*0.5
            grow = sprog(t, t0 + 0.2, 1.5)
            fade = sprog(t, t0 + half + 0.3, 1.0)
            sS = 1.0 + 0.45*grow
            pov(ctx, t, gap=90*sS, ghost=0.5*(1 - fade), saus=1 - fade, sS=sS, glow=0.6, blur=1.0*(1 - fade))
            if d < half: tag(ctx, 540, 1300, 'അടുപ്പിച്ചാൽ: വലുത്', prog(t, t0 + 0.6, 0.3), col='#ffffff', bg='#2fa86a', size=46)
            else:
                tag(ctx, 540, 1300, 'വിരലിൽ നോക്കിയാൽ: മാഞ്ഞു', prog(t, t0 + half, 0.3), col='#ffffff', bg='#c0392b', size=46)
        elif sc in ('twoeyes',):
            topdown(ctx, t, t0, 'two')
        elif sc in ('views', 'combine'):
            views(ctx, t, t0, sc)
        elif sc == 'name':
            ctx.set_source_rgba(*hexc('#12103a')); ctx.paint()
            ctx.save(); ctx.translate(540, 900); ctx.rotate(t*0.2)
            for k in range(16):
                ctx.move_to(0, 0); ctx.arc(0, 0, 1600, k*2*math.pi/16, (k + 0.5)*2*math.pi/16); ctx.close_path(); ctx.set_source_rgba(0.35, 0.3, 0.9, 0.18); ctx.fill()
            ctx.restore()
            sausage(ctx, 540, 660 + 10*math.sin(t*3), 260, max(0.01, back(prog(t, t0, 0.4))), 1.0, glow=1.0)
            p = back(prog(t, t0 + 0.4, 0.4))
            if p > 0.12:
                ctx.save(); ctx.translate(540, 960); ctx.scale(p, p)
                otext(ctx, 'ഫ്ലോട്ടിംഗ് ഫിംഗർ', 0, 0, 110, '#ffd23f', lw=18)
                otext(ctx, 'ഇല്യൂഷൻ', 0, 150, 120, '#ffffff', lw=18)
                ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(38)
                s = 'Floating Finger (Frankfurter) Illusion'; xb, yb, w_, h_, xa, ya = ctx.text_extents(s)
                ctx.move_to(-w_/2 - xb, 240); ctx.set_source_rgba(0.8, 0.8, 1, 0.85); ctx.show_text(s)
                ctx.restore()
            sparkles(ctx, t, n=16, ymin=450, ymax=1350)
        elif sc in ('end1', 'share'):
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.3)
            kid_fingers(ctx, 540, 0.95, t, mood='wow' if sc == 'share' else 'smile')
            sausage(ctx, 540, T.FEET - 745*0.95 - 150 + 8*math.sin(t*3), 120, 0.8, 0.95, glow=1.0)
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
        if b['sc'] == 'float': sfx.append((b['t0'] + 0.4, 'right', 0.5))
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
