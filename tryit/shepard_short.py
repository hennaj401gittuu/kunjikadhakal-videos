"""9:16 TRY IT Short for Kandupidi (2 Jan 2027, run A): WHICH TABLE IS LONGER? (Shepard tables illusion, Roger Shepard 1990).
Two table tops that are EXACTLY the same parallelogram (table 2 = table 1 rotated by 60 deg). Most people say table 1 is
longer and thinner. Reveal: table 1's top lifts off, rotates 60 deg and fits table 2 exactly. TRY IT: two fingertips on the
long edge of table 1, keep the gap, move them onto table 2's long edge -> same. Why: the brain reads the drawing as real 3D
tables; an edge going away into depth looks short in a picture, so the brain stretches it (size constancy).
Structure = muller_short.py (mlpatch, mae_short cap2/tag/comment box).   python3 shepard_short.py stills | render"""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/tryit'); sys.path.insert(0, '/home/claude/pz')
import mlpatch
import wd
import tryit_short as T
import mae_short as M
from pz import clamp, prog, sprog, back, hexc, rrect, lerp, smooth

W, H = 1080, 1920
NAME = 'KP_Which_Table_Is_Longer_Mini'
OUT = T.OUT
T.CD_LEN = 5.0
CD = 5.0
otext, tag, cap2, comment_box, dark = M.otext, M.tag, M.cap2, M.comment_box, M.dark
_tw = M.text_w
M.text_w = lambda ctx, s, size, *a, **k: _tw(ctx, s.replace('*', ''), size, *a, **k)
badge, check, sparkles = T.badge, T.check, T.sparkles

# ------------------------------------------------------------------ the figure: two congruent table tops
L, S = 380, 200
ROT = math.radians(60)
def dirv(deg, n): return (n*math.cos(math.radians(deg)), n*math.sin(math.radians(deg)))
U1, V1 = dirv(-72, L), dirv(-12, S)
def rot(p, a): return (p[0]*math.cos(a) - p[1]*math.sin(a), p[0]*math.sin(a) + p[1]*math.cos(a))
U2, V2 = rot(U1, ROT), rot(V1, ROT)
C1, C2 = (262, 840), (724, 880)          # centroids of the two tops
CARD = (60, 520, 960, 720)
LEG = 175

def corners(c, u, v):
    p0 = (c[0] - (u[0] + v[0])/2, c[1] - (u[1] + v[1])/2)
    return [p0, (p0[0] + u[0], p0[1] + u[1]), (p0[0] + u[0] + v[0], p0[1] + u[1] + v[1]), (p0[0] + v[0], p0[1] + v[1])]

P1, P2 = corners(C1, U1, V1), corners(C2, U2, V2)
# proof that the tops are congruent: same side lengths and same angle
def _len(a, b): return math.hypot(b[0] - a[0], b[1] - a[1])
assert abs(_len(P1[0], P1[1]) - _len(P2[0], P2[1])) < 1e-6 and abs(_len(P1[1], P1[2]) - _len(P2[1], P2[2])) < 1e-6
assert abs(_len(P1[0], P1[2]) - _len(P2[0], P2[2])) < 1e-6
for P in (P1, P2):
    xs = [p[0] for p in P]; ys = [p[1] for p in P]
    assert min(xs) > CARD[0] + 20 and max(xs) < CARD[0] + CARD[2] - 20 and min(ys) > CARD[1] + 80, (xs, ys)

WOOD = ('#d9843b', '#b5652a', '#7a3f18')
def table(ctx, P, top_col=WOOD, top_a=1.0, legs=True, outline='#3a1c0a'):
    if legs:
        ys = [p[1] for p in P]; back_i = ys.index(min(ys))
        for i, (x, y) in enumerate(P):
            if i == back_i: continue
            g = cairo.LinearGradient(x - 11, 0, x + 11, 0)
            g.add_color_stop_rgb(0, *hexc(WOOD[2])[:3]); g.add_color_stop_rgb(0.5, *hexc(WOOD[1])[:3]); g.add_color_stop_rgb(1, *hexc(WOOD[2])[:3])
            rrect(ctx, x - 11, y, 22, LEG, 6); ctx.set_source(g); ctx.fill()
            ctx.save(); ctx.translate(x, y + LEG + 6); ctx.scale(1, 0.3); ctx.arc(0, 0, 24, 0, 2*math.pi); ctx.restore()
            ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
    # thickness (apron) under the front edges
    ctx.move_to(*P[0])
    for p in P[1:]: ctx.line_to(*p)
    ctx.close_path(); ctx.save(); ctx.translate(0, 16)
    ctx.move_to(*P[0])
    for p in P[1:]: ctx.line_to(*p)
    ctx.close_path(); ctx.restore()
    ctx.set_source_rgba(*hexc(WOOD[2], top_a)); ctx.fill()
    ctx.move_to(*P[0])
    for p in P[1:]: ctx.line_to(*p)
    ctx.close_path()
    cx = sum(p[0] for p in P)/4; cy = sum(p[1] for p in P)/4
    g = cairo.LinearGradient(cx - 200, cy - 200, cx + 200, cy + 200)
    g.add_color_stop_rgba(0, *hexc(top_col[0], top_a)); g.add_color_stop_rgba(1, *hexc(top_col[1], top_a))
    ctx.set_source(g); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(outline, top_a)); ctx.set_line_width(6); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    # wood grain along the long edge
    ctx.save()
    ctx.move_to(*P[0])
    for p in P[1:]: ctx.line_to(*p)
    ctx.close_path(); ctx.clip()
    ux, uy = P[1][0] - P[0][0], P[1][1] - P[0][1]; vx, vy = P[3][0] - P[0][0], P[3][1] - P[0][1]
    ctx.set_source_rgba(0.35, 0.18, 0.06, 0.22*top_a); ctx.set_line_width(3)
    for k in range(1, 6):
        f = k/6; x0, y0 = P[0][0] + vx*f, P[0][1] + vy*f
        ctx.move_to(x0, y0); ctx.curve_to(x0 + ux*0.3 + 6, y0 + uy*0.3, x0 + ux*0.7 - 6, y0 + uy*0.7, x0 + ux, y0 + uy); ctx.stroke()
    ctx.restore()

def card(ctx, labels=True, hide1=False):
    x, y, w, h = CARD
    rrect(ctx, x + 6, y + 12, w, h, 34); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    rrect(ctx, x, y, w, h, 34); ctx.set_source_rgb(0.98, 0.97, 0.93); ctx.fill()
    table(ctx, P1, legs=True, top_a=0.0 if hide1 else 1.0)
    if hide1:   # empty table 1 frame (legs + dashed outline)
        ctx.set_dash([16, 12]); ctx.move_to(*P1[0])
        for p in P1[1:]: ctx.line_to(*p)
        ctx.close_path(); ctx.set_source_rgba(0.5, 0.4, 0.3, 0.8); ctx.set_line_width(5); ctx.stroke(); ctx.set_dash([])
    table(ctx, P2, legs=True)
    if labels:
        for (cx, cy), n, c in (((130, 590), '1', '#e2362c'), ((950, 590), '2', '#2a6fdb')):
            ctx.arc(cx, cy, 38, 0, 2*math.pi); ctx.set_source_rgba(*hexc(c)); ctx.fill()
            otext(ctx, n, cx, cy + 16, 50, '#ffffff', lw=6)

def xform(p, q):
    """point of table 1 moved q (0..1) along the rotate+slide path onto table 2"""
    a = ROT*sprog(q, 0.15, 0.85); cx = lerp(C1[0], C2[0], smooth(q)); cy = lerp(C1[1], C2[1], smooth(q)) - 120*math.sin(math.pi*q)
    d = rot((p[0] - C1[0], p[1] - C1[1]), a)
    return (cx + d[0], cy + d[1])

def moving_top(ctx, q, t):
    P = [xform(p, q) for p in P1]
    ctx.save(); ctx.translate(0, 0)
    ctx.move_to(P[0][0] + 10, P[0][1] + 24)
    for p in P[1:]: ctx.line_to(p[0] + 10, p[1] + 24)
    ctx.close_path(); ctx.set_source_rgba(0, 0, 0, 0.18*math.sin(math.pi*min(1, q))); ctx.fill()
    table(ctx, P, top_col=('#ffd84a', '#f0a81e'), legs=False, top_a=0.88, outline='#8a5200')
    ctx.restore()

def fingertip(ctx, x, y, a=1.0):
    ctx.save(); ctx.translate(x, y)
    ctx.arc(0, 0, 30, 0, 2*math.pi); ctx.set_source_rgba(1, 0.85, 0.2, 0.35*a); ctx.fill()
    ctx.arc(0, 0, 20, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e7a888', a)); ctx.fill_preserve()
    ctx.set_source_rgba(0.4, 0.2, 0.1, a); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def measure(ctx, q, a=1.0, t=0.0):
    """two fingertips on the long edge of table 1, moved (q) onto table 2's long edge"""
    if a <= 0.01: return
    p0, p1 = xform(P1[0], q), xform(P1[1], q)
    ctx.set_dash([18, 12], -(t*40) % 30); ctx.set_line_width(8); ctx.set_source_rgba(*hexc('#e2362c', a))
    ctx.move_to(*p0); ctx.line_to(*p1); ctx.stroke(); ctx.set_dash([])
    fingertip(ctx, *p0, a); fingertip(ctx, *p1, a)

# ------------------------------------------------------------------ science scenes
def mini_tables(ctx, x, y, s, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(-540, -880)
    ctx.push_group(); table(ctx, P1); table(ctx, P2); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()

def brain_scene(ctx, t, t0):
    dark(ctx); sparkles(ctx, t, n=10, ymin=420, ymax=1450, col=(0.6, 0.7, 1))
    T.brain(ctx, 540, 640 + 8*math.sin(t*3), 0.7, t)
    p1 = back(prog(t, t0 + 0.5, 0.4))
    if p1 > 0.02: mini_tables(ctx, 540, 1020, 0.55*p1)
    tag(ctx, 540, 1250, 'പരന്ന ചിത്രമല്ല, ശരിക്കുള്ള മേശ!', prog(t, t0 + 1.4, 0.3), col='#ffd23f', bg='#1b1440', size=44)

def depth_scene(ctx, t, t0):
    """big table 1: its long edge runs AWAY from us -> looks short in a picture -> brain stretches it"""
    ctx.set_source(T.grad(0, H, '#1d2a4a', '#2b1d46')); ctx.paint()
    # floor grid in perspective (depth cue)
    ctx.save(); ctx.set_source_rgba(1, 1, 1, 0.08); ctx.set_line_width(3)
    for k in range(-8, 9):
        ctx.move_to(540 + k*40, 560); ctx.line_to(540 + k*260, 1500); ctx.stroke()
    for k in range(9):
        yy = 560 + 940*(k/8)**1.6; ctx.move_to(0, yy); ctx.line_to(W, yy); ctx.stroke()
    ctx.restore()
    ctx.save(); ctx.translate(540, 980); s = 1.45; ctx.scale(s, s); ctx.translate(-C1[0], -C1[1])
    table(ctx, P1)
    g = sprog(t, t0 + 0.4, 0.5)
    if g > 0:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_line_width(22); ctx.set_source_rgba(1, 0.85, 0.2, 0.35*g*(0.75 + 0.25*math.sin(t*6)))
        ctx.move_to(*P1[0]); ctx.line_to(*P1[1]); ctx.stroke()
        ctx.set_line_width(9); ctx.set_source_rgba(1, 0.85, 0.2, g); ctx.move_to(*P1[0]); ctx.line_to(*P1[1]); ctx.stroke()
    st = sprog(t, t0 + 2.4, 1.0)         # ghost stretched edge
    if st > 0:
        ex = (P1[1][0] + (P1[1][0] - P1[0][0])*0.35*st, P1[1][1] + (P1[1][1] - P1[0][1])*0.35*st)
        ctx.set_dash([14, 10]); ctx.set_line_width(8); ctx.set_source_rgba(0.3, 1, 0.6, 0.9*st)
        ctx.move_to(*P1[1]); ctx.line_to(*ex); ctx.stroke(); ctx.set_dash([])
        ctx.arc(ex[0], ex[1], 12, 0, 2*math.pi); ctx.set_source_rgba(0.3, 1, 0.6, st); ctx.fill()
    ctx.restore()
    tag(ctx, 540, 520, 'ദൂരേക്ക് പോകുന്ന വശം', prog(t, t0 + 0.6, 0.3), col='#ffffff', bg='#2a6fdb', size=44)
    tag(ctx, 540, 1430, 'തലച്ചോർ നീളം കൂട്ടും', prog(t, t0 + 2.6, 0.3), col='#1b1440', bg='#3fe08a', size=46)

def name_scene(ctx, t, t0):
    ctx.set_source_rgba(*hexc('#12103a')); ctx.paint()
    ctx.save(); ctx.translate(540, 900); ctx.rotate(t*0.2)
    for k in range(16):
        ctx.move_to(0, 0); ctx.arc(0, 0, 1600, k*2*math.pi/16, (k + 0.5)*2*math.pi/16); ctx.close_path(); ctx.set_source_rgba(0.35, 0.3, 0.9, 0.18); ctx.fill()
    ctx.restore()
    p0 = back(prog(t, t0, 0.4))
    if p0 > 0.02: mini_tables(ctx, 540, 600, 0.55*p0)
    p = back(prog(t, t0 + 0.5, 0.4))
    if p > 0.05:
        ctx.save(); ctx.translate(540, 960); ctx.scale(p, p)
        otext(ctx, 'ഷെപ്പേർഡ്', 0, 0, 130, '#ffd23f', lw=18)
        otext(ctx, 'മേശകൾ', 0, 160, 120, '#ffffff', lw=18)
        ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(38)
        s = "Shepard tables illusion (1990)"; xb, yb, w_, h_, xa, ya = ctx.text_extents(s)
        ctx.move_to(-w_/2 - xb, 250); ctx.set_source_rgba(0.8, 0.8, 1, 0.85); ctx.show_text(s)
        ctx.restore()
    tag(ctx, 540, 1390, 'കണ്ണല്ല, തലച്ചോറാണ് പറ്റിക്കുന്നത്', prog(t, t0 + 1.4, 0.3), col='#ffffff', bg='#2a2a6a', size=40)
    sparkles(ctx, t, n=16, ymin=450, ymax=1350)

# ------------------------------------------------------------------ beats
COL_O, COL_G, COL_B, COL_R, COL_Y = T.COL_O, T.COL_G, T.COL_B, T.COL_R, T.COL_Y
BEATS = [
 dict(id='h1', sc='hook', ml='ഏത് മേശയ്ക്കാണ് നീളം കൂടുതൽ? എന്റെ കൂടെ നോക്കൂ, നൂറിൽ തൊണ്ണൂറ്റി ഒൻപത് പേരും തെറ്റിക്കും!', l1='ഏത് മേശയ്ക്കാണ് *നീളം* കൂടുതൽ?', l2='99% പേരും തെറ്റിക്കും!', col=COL_O),
  dict(id='s1', sc='fig', ml='സ്റ്റെപ്പ് ഒന്ന്. മേശ ഒന്ന്, അതോ മേശ രണ്ട്?', l1='മേശ *1* അതോ മേശ *2*?', l2='ഏതാണ് നീളം കൂടുതൽ?', col=COL_Y, badge='സ്റ്റെപ്പ് 1'),
 dict(id='s2', sc='fig', ml='അഞ്ചു സെക്കൻഡ് ആലോചിക്കൂ!', l1='ആലോചിക്കൂ...', l2='5 സെക്കൻഡ്!', col=COL_R, cd=True),
 dict(id='c1', sc='figcd', at=0.3, ml='ഉത്തരം മനസ്സിൽ ഉറപ്പിക്കൂ.', l1='ഉത്തരം മനസ്സിൽ', l2='*ഉറപ്പിക്കൂ*', col=COL_B),
 dict(id='r1', sc='fig', at=5.0, ml='മിക്കവരും പറയും, മേശ ഒന്ന്. പക്ഷേ നോക്കൂ!', l1='മിക്കവരും പറയും: മേശ *1*', l2='പക്ഷേ നോക്കൂ!', col=COL_O),
 dict(id='r2', sc='rotate', ml='ഒന്നാമത്തെ മേശയുടെ മുകൾഭാഗം എടുത്ത്, ഒന്നു തിരിച്ചു വെച്ചാൽ,', l1='മുകൾഭാഗം എടുത്ത്', l2='ഒന്നു *തിരിച്ചു* വെച്ചാൽ...', col=COL_Y),
 dict(id='r3', sc='fit', ml='രണ്ടാമത്തെ മേശയിൽ, കൃത്യമായി ചേരും! രണ്ടും ഒരേ വലിപ്പം!', l1='കൃത്യമായി ചേരും!', l2='രണ്ടും *ഒരേ* വലിപ്പം!', col=COL_G),
 dict(id='s3', sc='fingers', ml='സ്റ്റെപ്പ് രണ്ട്. രണ്ടു വിരലുകൾ, മേശ ഒന്നിന്റെ നീളമുള്ള വശത്ത് വെക്കൂ.', l1='രണ്ടു വിരലുകൾ', l2='നീളമുള്ള വശത്ത് *വെക്കൂ*', col=COL_R, badge='സ്റ്റെപ്പ് 2'),
 dict(id='s4', sc='fmove', ml='അകലം മാറ്റാതെ, മേശ രണ്ടിൽ വെക്കൂ. ഒരേ നീളം!', l1='അകലം മാറ്റാതെ മേശ *2*-ൽ', l2='*ഒരേ* നീളം!', col=COL_G),
 dict(id='s5', sc='lift', ml='വിരൽ മാറ്റിയാൽ, വീണ്ടും മേശ ഒന്ന് നീളത്തിൽ തോന്നും!', l1='വിരൽ മാറ്റിയാൽ', l2='വീണ്ടും മേശ *1* നീളത്തിൽ!', col=COL_O),
 dict(id='n1', sc='brain', ml='എന്തുകൊണ്ട്? തലച്ചോർ, ഇതിനെ ശരിക്കുള്ള മേശകളായാണ് കാണുന്നത്.', l1='തലച്ചോർ കാണുന്നത്', l2='*ശരിക്കുള്ള* മേശകൾ!', col=COL_B),
 dict(id='n2', sc='depth', ml='ദൂരേക്ക് പോകുന്ന വശം, തലച്ചോർ നീളം കൂട്ടി കാണിക്കും.', l1='ദൂരേക്ക് പോകുന്ന വശത്തിന്', l2='തലച്ചോർ *നീളം കൂട്ടും*', col=COL_Y),
 dict(id='n3', sc='name', ml='ഇതിന്റെ പേരാണ്, ഷെപ്പേർഡ് മേശകൾ.', l1='ഇതിന്റെ പേര്', l2='ഷെപ്പേർഡ് മേശകൾ', col=COL_Y),
 dict(id='e1', sc='end1', ml='നിങ്ങൾ ആദ്യം ഏത് മേശയാണ് പറഞ്ഞത്? കമന്റ് ചെയ്യൂ!', l1='ആദ്യം ഏത് മേശ പറഞ്ഞു?', l2='കമന്റ് ചെയ്യൂ!', col=COL_G),
 dict(id='e2', sc='share', ml='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന കൂട്ടുകാരന് അയക്കൂ!', l1='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന', l2='കൂട്ടുകാരന് *അയക്കൂ!*', col=COL_O),
 dict(id='e3', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', l1='കൂടുതൽ രഹസ്യങ്ങൾക്ക്', l2='ഫോളോ ചെയ്യൂ!', col=COL_Y, post=0.8),
]
STILL = ('fig', 'figcd', 'fingers', 'lift')

def draw_factory(tl):
    cd0 = tl.cd0
    def draw(ctx, t):
        i = 0
        for j, b in enumerate(tl.beats):
            if t >= b['t0'] - 0.12: i = j
        b = tl.beats[i]; t0, t1 = b['t0'], b['t1']; sc = b['sc']
        still = sc in STILL or sc in ('rotate', 'fit', 'fmove')
        z = 1.0 if still else 1.0 + 0.07*(1 - sprog(t, t0 - 0.12, 0.35)) + 0.025*prog(t, t0, max(1, t1 - t0 + 0.5))
        ctx.save(); ctx.translate(W/2, H*0.45); ctx.scale(z, z); ctx.translate(-W/2, -H*0.45)
        if sc in ('hook', 'hook2'):
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.35)
            T.kid(ctx, 230, T.FEET, 0.85, t, aR=0.9 if sc == 'hook' else 0.3, mood='wow' if sc == 'hook' else 'smile')
            p = back(prog(t, t0 + 0.15, 0.4)) if sc == 'hook' else 1.0
            if p > 0.02:
                ctx.save(); ctx.translate(680, 800); ctx.scale(0.55*p, 0.55*p); ctx.translate(-540, -880); card(ctx); ctx.restore()
            otext(ctx, '?', 680, 1170 + 12*math.sin(t*4), 170, '#ffd23f', alpha=prog(t, t0 + 0.6, 0.2) if sc == 'hook' else 1.0)
            if sc == 'hook': tag(ctx, 680, 1320, '99% തെറ്റിക്കും', prog(t, t0 + 0.9, 0.3), col='#ffffff', bg='#e2362c', size=44)
            else: badge(ctx, 680, 1320, 'കൂടെ ചെയ്യൂ', prog(t, t0 + 0.3, 0.3), col='#2fa86a')
            sparkles(ctx, t, ymin=480, ymax=1250)
        elif sc in ('fig', 'figcd'):
            dark(ctx); card(ctx)
            if b.get('badge'): badge(ctx, 540, 1400, b['badge'], prog(t, t0 + 0.2, 0.35), col='#e2362c')
            if b['id'] == 's2':
                a = back(prog(t, t0 + 0.2, 0.4))
                if a > 0.12: T.countdown(ctx, 540, 1400, 64*a, t, t, label=None)
            elif sc == 'figcd':
                T.countdown(ctx, 540, 1400, 64, t, cd0)
            elif b['id'] == 'r1':
                tag(ctx, 540, 1400, 'മേശ 1 ആണോ?', prog(t, t0 + 0.3, 0.3), col='#ffffff', bg='#e2362c', size=46)
        elif sc in ('rotate', 'fit'):
            dark(ctx)
            q = sprog(t, t0 + 0.3, max(1.2, t1 - t0 - 0.2)) if sc == 'rotate' else 1.0
            card(ctx, hide1=True)
            moving_top(ctx, min(q, 1.0), t)
            if sc == 'rotate':
                tag(ctx, 540, 1400, 'തിരിക്കുന്നു...', prog(t, t0 + 0.4, 0.3), col='#1b1440', bg='#ffd23f', size=46)
            else:
                pp = back(prog(t, t0 + 0.3, 0.35))
                if pp > 0.05: check(ctx, 900, 1130, pp)
                tag(ctx, 540, 1400, 'രണ്ടും 100% ഒരേ വലിപ്പം', prog(t, t0 + 0.6, 0.3), col='#ffffff', bg='#2fa86a', size=46)
        elif sc in ('fingers', 'fmove', 'lift'):
            dark(ctx); card(ctx)
            if sc == 'fingers': measure(ctx, 0.0, sprog(t, t0 + 0.8, 0.5), t); badge(ctx, 540, 1400, b['badge'], prog(t, t0 + 0.2, 0.35), col='#e2362c')
            elif sc == 'fmove':
                q = sprog(t, t0 + 0.4, 2.2); measure(ctx, q, 1.0, t)
                if q >= 0.999: tag(ctx, 540, 1400, 'ഒരേ നീളം!', prog(t, t0 + 2.7, 0.3), col='#ffffff', bg='#2fa86a', size=50)
            else:
                measure(ctx, 1.0, 1 - sprog(t, t0 + 0.3, 0.6), t)
                tag(ctx, 540, 1400, 'മായാജാലം തിരിച്ചു വന്നു!', prog(t, t0 + 1.4, 0.3), col='#ffd23f', bg='#1b1440', size=44)
        elif sc == 'brain': brain_scene(ctx, t, t0)
        elif sc == 'depth': depth_scene(ctx, t, t0)
        elif sc == 'name': name_scene(ctx, t, t0)
        elif sc in ('end1', 'share'):
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.3)
            T.kid(ctx, 540, T.FEET, 1.0, t, aR=0.9 + 0.1*math.sin(t*3), mood='smile' if sc == 'end1' else 'wow')
            if sc == 'end1': comment_box(ctx, 1150, ['1', 'മേശ 1', 'മേശ 1 ആയിരുന്നു!'], t, t0)
            else:
                for k, x in enumerate((200, 880)): otext(ctx, '?', x, 640 + 10*math.sin(t*6 + k), 120, '#ffd23f', alpha=prog(t, t0 + 0.3 + 0.2*k, 0.2))
                tag(ctx, 540, 1330, 'കൂട്ടുകാരന് അയക്കൂ', prog(t, t0 + 0.2, 0.3), col='#ffffff', bg='#ff7a2a', size=50)
        elif sc == 'follow':
            ctx.set_source(T.grad(0, H, '#1a1440', '#3a1a5a')); ctx.paint()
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
        if b['sc'] in ('brain', 'depth', 'name'): sfx.append((b['t0'] + 0.5, 'pop', 0.5))
        if b['id'] == 'r3': sfx.append((b['t0'] + 0.3, 'right', 0.6))
        if b['id'] == 's4': sfx.append((b['t0'] + 2.7, 'right', 0.5))
        if b['sc'] == 'end1':
            for k in range(6): sfx.append((b['t0'] + 0.35 + k*0.25, 'tick', 0.25))
        if b['sc'] == 'follow': sfx.append((b['t0'] + 2.4, 'pop', 0.6))
    for k in range(int(CD)):
        sfx.append((cd0 + k, 'tick', 0.3))
    return sfx

if __name__ == '__main__':
    tl = T.TL(BEATS, gap=0.2)
    total = tl.end + 0.4
    draw = draw_factory(tl)
    print('TOTAL', round(total, 1), 'cd0', round(tl.cd0, 1))
    for b in tl.beats: print(b['id'], round(b['t0'], 1), round(b['t1'], 1))
    if 'stills' in sys.argv:
        k = 0
        for b in tl.beats:
            for tt in (b['t0'] + 0.9, b['t1'] - 0.05):
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); draw(ctx, tt)
                surf.write_to_png(f'{OUT}/s{k:02d}.png'); k += 1
    elif 'render' in sys.argv:
        aud = f'{OUT}/{NAME}.wav'; T.build_mix(aud, tl, sfx_list(tl), total)
        wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
