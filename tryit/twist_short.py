"""9:16 TRY IT Short for Kandupidi (18 Dec 2026, run A): YOUR FINGER WON'T OBEY YOU (twisted hands illusion /
hand-reversal 'Japanese' illusion; Hong, Xu, Kang & Tong 2012, Front. Integr. Neurosci.).
STEP 1: arms forward, thumbs down, backs of the hands together; cross one over the other, palms together, interlock
the fingers.  STEP 2: turn the clasped hands down, in towards the chest and up under the chin (gently).
TEST: the video points at a finger (no touch) - move only that one, fast: people often move the matching finger of the
OTHER hand, or freeze. Why: the hands are on the opposite sides now, sight and body sense disagree.
New reusable art: hand2d() palm-view hand, clasp() POV twisted clasp (8 interleaved fingers, per-hand tint, pointer,
wiggle), step panels, rotate arrow.   python3 twist_short.py stills | render"""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/tryit'); sys.path.insert(0, '/home/claude/pz')
import mlpatch
import wd
from wd import text, text_w
import tryit_short as T
import mae_short as M
import ring_short as R
from memory_short import rays, cross, tick
from pz import clamp, prog, sprog, back, hexc, rrect, lerp, smooth

W, H = 1080, 1920
NAME = 'KP_Your_Finger_Wont_Obey_Mini'
OUT = T.OUT
otext, tag, cap2, comment_box, dark = M.otext, M.tag, M.cap2, M.comment_box, M.dark
badge, check, sparkles = T.badge, T.check, T.sparkles
COL_O, COL_G, COL_B, COL_R, COL_Y = T.COL_O, T.COL_G, T.COL_B, T.COL_R, T.COL_Y
SK0, SK1, SK2 = '#ffd9b8', '#f0b48a', '#c98260'
BLUE, ORNG = '#1f7bff', '#ff7a10'          # left hand / right hand tints

# ------------------------------------------------------------------ simple palm-view hand (fingers along -y)
def hand2d(ctx, x, y, s, rot=0.0, mirror=False, tint=None, ta=0.0, sleeve='#ffd23f', arm=380, tdown=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(-s if mirror else s, s)
    ctx.push_group()
    R.capsule(ctx, 0, 120, 0, 120 + arm, 150, SK1, SK2)                          # forearm
    rrect(ctx, -88, 120 + arm - 60, 176, 140, 40); ctx.set_source(T.grad(0, 0, sleeve, '#d09a00', -90, 90)); ctx.fill()
    rrect(ctx, -100, -70, 200, 220, 80)
    g = cairo.RadialGradient(-20, 0, 20, 0, 30, 190); g.add_color_stop_rgba(0, *hexc(SK0)); g.add_color_stop_rgba(1, *hexc(SK1)); ctx.set_source(g); ctx.fill()
    for (bx, L, w) in ((-66, 150, 44), (-22, 185, 48), (24, 175, 47), (66, 135, 42)):
        R.capsule(ctx, bx, -40, bx*1.08, -40 - L, w, SK0, SK2)
        ctx.save(); ctx.translate(bx*1.08, -40 - L + w*0.32); rrect(ctx, -w*0.27, -w*0.3, w*0.54, w*0.5, w*0.2)
        ctx.set_source_rgba(*hexc('#f7c9c0')); ctx.fill(); ctx.restore()
    R.capsule(ctx, 90, lerp(90, 40, tdown), lerp(165, 120, tdown), lerp(-10, 190, tdown), 52, SK0, SK2)   # thumb (+x side; tdown=1 points down)
    pat = ctx.pop_group(); ctx.set_source(pat); ctx.paint()
    if tint and ta > 0: ctx.set_source_rgba(*hexc(tint, 0.5*ta)); ctx.mask(pat)
    ctx.restore()

# ------------------------------------------------------------------ POV: twisted clasp seen from above (under the chin)
NF = 8
def ftip(k, s=1.0):
    x = -217 + k*62; L = (205, 235, 250, 225)[[0, 1, 2, 3, 3, 2, 1, 0][k]]
    return x, -40 - L
def owner(k): return 'L' if k % 2 == 0 else 'R'          # interleaved: L R L R ...

def clasp(ctx, x, y, s, t, hi=None, hp=0.0, wig=None, wa=0.0, tint=0.0, arms=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # crossed forearms: LEFT arm comes from the bottom-left and ends on the RIGHT (and vice versa)
    if arms:
        for side, col in ((1, ORNG), (-1, BLUE)):                                 # right arm first, left arm on top
            x0, y0, x1, y1 = -side*-470, 760, side*-150, 90
            x0 = 470*side; x1 = -150*side
            if side == -1: x0, x1 = -470, 150
            R.capsule(ctx, x0, y0, x1, y1, 175, SK1, SK2)
            if tint > 0:
                ctx.set_line_width(175); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc(col, 0.7*tint))
                ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.stroke()
            ux, uy = (x0 - x1), (y0 - y1); L = math.hypot(ux, uy); ux, uy = ux/L, uy/L
            sx, sy = x1 + ux*560, y1 + uy*560
            ctx.set_line_width(190); ctx.set_line_cap(cairo.LINE_CAP_BUTT); ctx.set_source_rgba(*hexc('#f2c230'))
            ctx.move_to(sx, sy); ctx.line_to(sx + ux*400, sy + uy*400); ctx.stroke()
    # back of the clasp (knuckles)
    rrect(ctx, -290, -110, 580, 250, 110)
    g = cairo.RadialGradient(-60, -40, 30, 0, 20, 330); g.add_color_stop_rgba(0, *hexc(SK0)); g.add_color_stop_rgba(1, *hexc(SK1)); ctx.set_source(g); ctx.fill()
    if tint > 0:
        for side, col in ((-1, ORNG), (1, BLUE)):
            ctx.save(); ctx.rectangle(0 if side == 1 else -300, -120, 300, 270); ctx.clip()
            rrect(ctx, -290, -110, 580, 250, 110); ctx.set_source_rgba(*hexc(col, 0.55*tint)); ctx.fill(); ctx.restore()
    for k in range(-3, 4):
        ctx.arc(k*70, 40, 26, math.pi*1.1, math.pi*1.9); ctx.set_source_rgba(*hexc(SK2, 0.5)); ctx.set_line_width(5); ctx.stroke()
    # thumbs crossing at the bottom
    R.capsule(ctx, -120, 110, 70, 190, 56, SK0, SK2); R.capsule(ctx, 120, 120, -60, 200, 56, SK0, SK2)
    # the 8 interleaved fingers
    for k in range(NF):
        bx = -217 + k*62; tx, ty = ftip(k)
        dx = 0
        if wig == k and wa > 0: dx = 26*wa*math.sin(t*22)
        col = BLUE if owner(k) == 'L' else ORNG
        R.capsule(ctx, bx, -30, tx + dx, ty, 56, SK0, SK2)
        if tint > 0:
            ctx.set_line_width(56); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc(col, 0.7*tint))
            ctx.move_to(bx, -30); ctx.line_to(tx + dx, ty); ctx.stroke()
        for q in (0.35, 0.65):
            ky = lerp(-30, ty, q); ctx.move_to(bx + dx*q - 14, ky); ctx.curve_to(bx + dx*q - 5, ky + 5, bx + dx*q + 5, ky + 5, bx + dx*q + 14, ky)
            ctx.set_source_rgba(*hexc(SK2, 0.7)); ctx.set_line_width(4); ctx.stroke()
        rrect(ctx, tx + dx - 15, ty + 4, 30, 30, 11); ctx.set_source_rgba(*hexc('#f7c9c0')); ctx.fill()
    # pointer (no touch): glowing ring + bouncing arrow above the chosen fingertip
    if hi is not None and hp > 0:
        tx, ty = ftip(hi); p = back(hp)
        g = cairo.RadialGradient(tx, ty + 40, 5, tx, ty + 40, 120); g.add_color_stop_rgba(0, 1, 0.9, 0.2, 0.75*hp); g.add_color_stop_rgba(1, 1, 0.9, 0.2, 0)
        ctx.set_source(g); ctx.arc(tx, ty + 40, 120, 0, 2*math.pi); ctx.fill()
        ctx.set_source_rgba(1, 0.85, 0.15, hp); ctx.set_line_width(9); ctx.arc(tx, ty + 30, 52*p, 0, 2*math.pi); ctx.stroke()
        ay = ty - 90 - 22*abs(math.sin(t*6))
        ctx.save(); ctx.translate(tx, ay); ctx.scale(p, p)
        ctx.move_to(-34, -120); ctx.line_to(34, -120); ctx.line_to(34, -40); ctx.line_to(66, -40); ctx.line_to(0, 30); ctx.line_to(-66, -40); ctx.line_to(-34, -40); ctx.close_path()
        ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#100c1e')); ctx.set_line_width(7); ctx.stroke(); ctx.restore()
    ctx.restore()

def curve_arrow(ctx, cx, cy, r, a0, a1, p, col='#ffd23f'):
    if p <= 0.02: return
    a = lerp(a0, a1, p)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for w, al in ((30, 0.25), (16, 1.0)):
        ctx.set_line_width(w); ctx.set_source_rgba(*hexc(col, al)); ctx.new_path()
        (ctx.arc if a1 > a0 else ctx.arc_negative)(cx, cy, r, a0, a); ctx.stroke()
    ex, ey = cx + r*math.cos(a), cy + r*math.sin(a); d = 1 if a1 > a0 else -1
    tx, ty = -math.sin(a)*d, math.cos(a)*d
    ctx.move_to(ex + tx*40, ey + ty*40); ctx.line_to(ex - ty*32 - tx*10, ey + tx*32 - ty*10); ctx.line_to(ex + ty*32 - tx*10, ey - tx*32 - ty*10); ctx.close_path()
    ctx.set_source_rgba(*hexc(col)); ctx.fill()

def panel_bg(ctx, t):
    ctx.set_source_surface(T.blur_room()); ctx.paint(); ctx.set_source_rgba(0.06, 0.04, 0.18, 0.5); ctx.paint()
    rrect(ctx, 70, 450, 940, 1000, 50); ctx.set_source_rgba(1, 1, 1, 0.93); ctx.fill()

def stepA(ctx, t, t0):
    """arms forward, thumbs DOWN, backs of the hands together"""
    panel_bg(ctx, t); badge(ctx, 540, 520, 'സ്റ്റെപ്പ് 1', prog(t, t0 + 0.2, 0.35), col='#e2362c')
    p = sprog(t, t0 + 0.4, 1.4)
    ang = lerp(0, math.pi, p)                       # thumbs rotate from up to down
    for sd in (-1, 1):
        hand2d(ctx, 540 + sd*lerp(230, 130, sprog(t, t0 + 1.6, 1.0)), 930, 0.95, rot=0, mirror=(sd == 1), sleeve='#ffd23f', arm=300, tdown=p)
    tag(ctx, 540, 1370, 'തള്ളവിരൽ താഴേക്ക്', prog(t, t0 + 1.0, 0.3), col='#ffffff', bg='#e2362c', size=46)
    for sd in (-1, 1):
        curve_arrow(ctx, 540 + sd*230, 820, 120, -math.pi/2 - 1.2*sd, -math.pi/2 + 1.2*sd, prog(t, t0 + 0.4, 1.2), col=COL_B)

def stepB(ctx, t, t0):
    """cross one over the other, palms together, interlock"""
    panel_bg(ctx, t)
    p = sprog(t, t0 + 0.2, 1.6)
    if p < 0.999:
        for sd in (-1, 1):
            hand2d(ctx, 540 + sd*lerp(105, -40, p), 960 - 30*sd*p, 0.95, rot=sd*lerp(0, -0.45, p), mirror=(sd == -1), arm=300, sleeve='#ffd23f')
    q = prog(t, t0 + 1.6, 0.5)
    if q > 0:
        ctx.push_group(); clasp(ctx, 540, 1000, 0.92, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(q)
    tag(ctx, 540, 1370, 'വിരലുകൾ കോർക്കൂ', prog(t, t0 + 1.2, 0.3), col='#ffffff', bg='#2a7ad0', size=46)

def stepC(ctx, t, t0):
    """turn the clasp down, in towards the chest, up under the chin"""
    ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.35)
    badge(ctx, 540, 500, 'സ്റ്റെപ്പ് 2', prog(t, t0 + 0.2, 0.35), col='#e2362c')
    T.kid(ctx, 540, T.FEET + 380, 1.0, t, aR=0.0, aL=0.0, mood='smile')
    p = sprog(t, t0 + 0.6, 2.2)
    ctx.save(); ctx.translate(540, lerp(1480, 1350, p)); ctx.scale(1, lerp(1, 0.75, math.sin(p*math.pi)))
    clasp(ctx, 0, 0, 0.5, t); ctx.restore()
    curve_arrow(ctx, 540, 1330, 230, math.pi*0.15, math.pi*1.25, prog(t, t0 + 0.4, 1.6), col='#ffd23f')
    tag(ctx, 540, 1700, 'പതുക്കെ, വേദനിക്കാതെ', prog(t, t0 + 1.5, 0.3), col='#ffffff', bg='#2fa86a', size=44)

def pov_bg(ctx, t):
    ctx.set_source(T.grad(0, H, '#2a1d4a', '#140c26')); ctx.paint()
    g = cairo.RadialGradient(540, 1000, 50, 540, 1000, 800); g.add_color_stop_rgba(0, 1, 0.8, 0.55, 0.22); g.add_color_stop_rgba(1, 1, 0.8, 0.55, 0)
    ctx.set_source(g); ctx.paint()

# ------------------------------------------------------------------ beats
TESTS = {'t1': 2, 't2': 5, 't3': 3}
BEATS = [
 dict(id='h1', sc='hook', ml='നിങ്ങളുടെ വിരലുകൾ, ഇപ്പോൾ നിങ്ങളെ അനുസരിക്കില്ല! കൂടെ ചെയ്യൂ!', l1='നിങ്ങളുടെ വിരലുകൾ', l2='അനുസരിക്കില്ല! കൂടെ ചെയ്യൂ', col=COL_O),
 dict(id='s1', sc='stepA', ml='സ്റ്റെപ്പ് ഒന്ന്. കൈകൾ മുന്നോട്ട് നീട്ടി, തള്ളവിരൽ താഴേക്കാക്കി, പുറംഭാഗം ചേർത്തു വെക്കൂ.', l1='കൈകൾ മുന്നോട്ട് നീട്ടൂ', l2='പുറംഭാഗം ചേർത്തു വെക്കൂ', col=COL_G, badge=1),
 dict(id='s2', sc='stepB', ml='ഇനി, കൈകൾ കുറുകെ വെച്ച്, ഉള്ളംകൈ ചേർത്ത്, വിരലുകൾ കോർത്തു പിടിക്കൂ.', l1='കൈകൾ കുറുകെ വെച്ച്', l2='വിരലുകൾ കോർക്കൂ', col=COL_B),
 dict(id='s3', sc='stepC', ml='സ്റ്റെപ്പ് രണ്ട്. കോർത്ത കൈകൾ, താഴേക്കും ഉള്ളിലേക്കും തിരിച്ച്, താടിക്കു താഴെ കൊണ്ടുവരൂ. പതുക്കെ.', l1='താഴേക്ക് തിരിച്ച്', l2='താടിക്ക് താഴെ കൊണ്ടുവരൂ', col=COL_Y, badge=1),
 dict(id='s4', sc='pov', ml='വിരലിൽ തൊടരുത്. ഞാൻ കാണിക്കുന്ന വിരൽ മാത്രം, വേഗം അനക്കൂ!', l1='തൊടരുത്! കാണിക്കുന്ന', l2='വിരൽ മാത്രം അനക്കൂ', col=COL_R),
 dict(id='t1', sc='test', ml='ഈ വിരൽ!', l1='വേഗം!', l2='ഈ വിരൽ!', col=COL_Y, post=1.5),
 dict(id='t2', sc='test', ml='ഇനി, ഈ വിരൽ!', l1='ഇനി', l2='ഈ വിരൽ!', col=COL_Y, post=1.5),
 dict(id='t3', sc='test', ml='വേഗം, ഇത്!', l1='വേഗം!', l2='ഇത്!', col=COL_Y, post=1.5),
 dict(id='r1', sc='result', ml='മറ്റേ കയ്യിലെ വിരലാണോ അനങ്ങിയത്? അതോ, ഒന്നും അനങ്ങിയില്ലേ?', l1='മറ്റേ കയ്യിലെ', l2='വിരലാണോ അനങ്ങിയത്?', col=COL_R),
 dict(id='x1', sc='tint', ml='കാരണം, കൈകൾ പിണഞ്ഞപ്പോൾ, ഇടതു കൈ വലതുവശത്തും, വലതു കൈ ഇടതുവശത്തും ആയി.', l1='ഇടതു കൈ വലതുവശത്ത്', l2='വലതു കൈ ഇടതുവശത്ത്!', col=COL_B),
 dict(id='x2', sc='brain', ml='കണ്ണ് കാണുന്നതും, തലച്ചോറ് ഓർക്കുന്നതും ചേരുന്നില്ല. സിഗ്നൽ, തെറ്റായ കയ്യിലേക്ക് പോകുന്നു!', l1='സിഗ്നൽ പോകുന്നത്', l2='തെറ്റായ കയ്യിലേക്ക്!', col=COL_O),
 dict(id='n1', sc='name', ml='ഇതാണ്, പിണഞ്ഞ കൈ മായ!', l1='ഇതാണ്', l2='പിണഞ്ഞ കൈ മായ!', col=COL_Y, post=0.6),
 dict(id='e1', sc='end1', ml='നിങ്ങളുടെ വിരൽ അനുസരിച്ചോ? കമന്റ് ചെയ്യൂ!', l1='വിരൽ അനുസരിച്ചോ?', l2='കമന്റ് ചെയ്യൂ!', col=COL_G),
 dict(id='e2', sc='share', ml='കൂട്ടുകാരെക്കൊണ്ടും, ചെയ്യിച്ചു നോക്കൂ!', l1='കൂട്ടുകാരെക്കൊണ്ടും', l2='ചെയ്യിച്ചു നോക്കൂ!', col=COL_O),
 dict(id='e3', sc='follow', ml='കൂടുതൽ ട്രിക്കുകൾക്ക്, ഫോളോ ചെയ്യൂ!', l1='കൂടുതൽ ട്രിക്കുകൾക്ക്', l2='ഫോളോ ചെയ്യൂ!', col=COL_Y, post=0.6),
]

def brain_scene(ctx, t, t0, t1):
    pov_bg(ctx, t)
    clasp(ctx, 540, 1320, 0.8, t, hi=2, hp=1.0, wig=3, wa=prog(t, t0 + 2.2, 0.3), tint=1.0, arms=True)
    bx, by = 540, 600
    T.brain(ctx, bx, by, 0.9, t)
    tx, ty = 540 + (-217 + 2*62)*0.8, 1320 + ftip(2)[1]*0.8 - 40
    wx, wy = 540 + (-217 + 3*62)*0.8, 1320 + ftip(3)[1]*0.8 - 10
    # intended (dashed green) vs actual (yellow signal into the wrong hand)
    p = prog(t, t0 + 0.4, 0.8)
    if p > 0:
        ctx.set_dash([22, 18]); ctx.set_line_width(9); ctx.set_source_rgba(*hexc('#3fe08a', p))
        ctx.move_to(bx - 40, by + 110); ctx.line_to(lerp(bx - 40, tx, p), lerp(by + 110, ty - 60, p)); ctx.stroke(); ctx.set_dash([])
    T.signal(ctx, [(bx + 40, by + 110), (bx + 140, by + 380), (wx, wy - 60)], t, sprog(t, t0 + 1.2, 1.0), speed=3)
    cross(ctx, tx - 120, ty - 120, 44, prog(t, t1 - 0.8, 0.3))

def draw_factory(tl):
    def draw(ctx, t):
        i = 0
        for j, b in enumerate(tl.beats):
            if t >= b['t0'] - 0.12: i = j
        b = tl.beats[i]; t0, t1 = b['t0'], b['t1']; sc = b['sc']
        cont = sc == 'test' and tl.beats[i-1]['sc'] in ('test', 'pov')
        z = 1.0 if cont else 1.0 + 0.07*(1 - sprog(t, t0 - 0.12, 0.35)) + 0.02*prog(t, t0, max(1, t1 - t0 + 0.5))
        ctx.save(); ctx.translate(W/2, H*0.45); ctx.scale(z, z); ctx.translate(-W/2, -H*0.45)
        if sc == 'hook':
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.35)
            T.kid(ctx, 540, T.FEET + 230, 0.75, t, aR=0.4 + 0.15*math.sin(t*5), aL=0.4 + 0.15*math.sin(t*5 + 1), mood='wow')
            ctx.save(); ctx.translate(540, 640); ctx.rotate(0.06*math.sin(t*3)); clasp(ctx, 0, 0, 0.6*max(0.02, back(prog(t, t0 + 0.15, 0.4))), t, wig=int(t*3) % 8, wa=1.0, arms=False); ctx.restore()
            for k, (x, y, s) in enumerate(((150, 640, 120), (930, 640, 120), (130, 930, 95), (950, 930, 95))):
                otext(ctx, '?', x, y + 14*math.sin(t*4 + k), s, '#ffd23f', alpha=prog(t, t0 + 0.3 + k*0.12, 0.2))
            tag(ctx, 540, 900, 'വിരൽ പരീക്ഷണം', prog(t, t0 + 0.9, 0.3), col='#ffffff', bg='#e2362c', size=56)
        elif sc == 'stepA': stepA(ctx, t, t0)
        elif sc == 'stepB': stepB(ctx, t, t0)
        elif sc == 'stepC': stepC(ctx, t, t0)
        elif sc in ('pov', 'test'):
            pov_bg(ctx, t)
            hi = TESTS.get(b['id']); hp = prog(t, t0 - 0.05, 0.25) if hi is not None else 0
            clasp(ctx, 540, 1250, 1.0, t, hi=hi, hp=hp)
            if sc == 'pov': tag(ctx, 540, 1580, 'തൊടരുത്!', prog(t, t0 + 1.5, 0.3), col='#ffffff', bg='#e2362c', size=56)
            else:
                rem = (t1 + b.get('post', 0)) - t; frac = clamp(rem/(t1 - t0 + b.get('post', 0)))
                ctx.set_line_width(16); ctx.set_source_rgba(1, 1, 1, 0.2); ctx.arc(540, 1640, 70, 0, 2*math.pi); ctx.stroke()
                ctx.set_source_rgba(*hexc('#ffd23f')); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path()
                if frac > 0.01: ctx.arc(540, 1640, 70, -math.pi/2, -math.pi/2 + 2*math.pi*frac); ctx.stroke()
                otext(ctx, f"{list(TESTS).index(b['id']) + 1}/3", 540, 1665, 60, '#ffffff')
        elif sc == 'result':
            pov_bg(ctx, t)
            clasp(ctx, 540, 1250, 1.0, t, hi=3, hp=1.0, wig=4, wa=prog(t, t0 + 0.6, 0.3))
            cross(ctx, 540 + (-217 + 4*62) + 90, 1250 + ftip(4)[1] - 40, 50, prog(t, t0 + 1.0, 0.3))
            otext(ctx, '?', 180, 900 + 12*math.sin(t*4), 150, '#ffd23f', alpha=prog(t, t0 + 1.4, 0.3))
            otext(ctx, '?', 900, 860 + 12*math.sin(t*4 + 1), 150, '#ffd23f', alpha=prog(t, t0 + 1.6, 0.3))
        elif sc == 'tint':
            pov_bg(ctx, t)
            ta = prog(t, t0 + 0.4, 0.8)
            clasp(ctx, 540, 1250, 0.85, t, tint=ta)
            tag(ctx, 270, 1700, 'ഇടതു കൈ', prog(t, t0 + 1.0, 0.3), col='#ffffff', bg=BLUE, size=46)
            tag(ctx, 810, 1700, 'വലതു കൈ', prog(t, t0 + 1.6, 0.3), col='#ffffff', bg=ORNG, size=46)
        elif sc == 'brain': brain_scene(ctx, t, t0, t1)
        elif sc == 'name':
            rays(ctx, t, '#12103a', '#5a4ce0')
            ctx.save(); ctx.translate(540, 640); ctx.rotate(0.05*math.sin(t*2)); clasp(ctx, 0, 0, 0.55*max(0.02, back(prog(t, t0, 0.4))), t, arms=False, tint=0.6); ctx.restore()
            p = back(prog(t, t0 + 0.4, 0.4))
            if p > 0.03:
                ctx.save(); ctx.translate(540, 1030); ctx.scale(p, p)
                otext(ctx, 'പിണഞ്ഞ കൈ മായ', 0, 0, 104, '#ffd23f', lw=20)
                ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(42)
                s = 'Twisted Hands Illusion'; xb, yb, w_, h_, xa, ya = ctx.text_extents(s)
                ctx.move_to(-w_/2 - xb, 100); ctx.set_source_rgba(0.8, 0.8, 1, 0.85); ctx.show_text(s); ctx.restore()
            tag(ctx, 540, 1270, 'കണ്ണും ശരീരവും തമ്മിൽ തർക്കം', prog(t, t0 + 1.0, 0.3), col='#ffffff', bg='#2a2a6a', size=42)
            sparkles(ctx, t, n=16, ymin=450, ymax=1350)
        elif sc in ('end1', 'share'):
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.3)
            T.kid(ctx, 540, T.FEET, 1.0, t, aR=0.9 + 0.1*math.sin(t*3), mood='smile' if sc == 'end1' else 'wow')
            if sc == 'end1': comment_box(ctx, 1230, ['തെ', 'തെറ്റി', 'തെറ്റി!'], t, t0)
            else:
                for k, x in enumerate((180, 900)): otext(ctx, 'ഹ ഹ', x, 660 + 10*math.sin(t*6 + k), 80, '#ffd23f', alpha=prog(t, t0 + 0.3 + 0.2*k, 0.2))
                tag(ctx, 540, 1330, 'കൂട്ടുകാരന് അയക്കൂ', prog(t, t0 + 0.2, 0.3), col='#ffffff', bg='#ff7a2a', size=56)
        elif sc == 'follow':
            ctx.set_source(T.grad(0, H, '#1a1440', '#3a1a5a')); ctx.paint()
            sparkles(ctx, t, n=18, ymin=420, ymax=1400, col=(0.9, 0.8, 1))
            T.brain(ctx, 540, 640 + 10*math.sin(t*3), 0.8, t)
            T.follow_btn(ctx, 540, 960, t, following=(t - t0) > 2.0)
            T.hand_tap(ctx, 540, 960, t, t0 + 1.4)
            otext(ctx, 'ദിവസവും പുതിയ ട്രിക്കുകൾ', 540, 1190, 60, '#ffd23f', alpha=prog(t, t0 + 0.5, 0.3))
        ctx.restore()
        fl = 1 - prog(t, t0 - 0.12, 0.12)
        if 0 < fl < 1 and i and not cont: ctx.set_source_rgba(1, 1, 1, 0.22*fl); ctx.paint()
        g = cairo.LinearGradient(0, 0, 0, 420); g.add_color_stop_rgba(0, 0, 0, 0, 0.45); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.set_source(g); ctx.rectangle(0, 0, W, 420); ctx.fill()
        cap2(ctx, b['l1'], b['l2'], b['col'], t, t0, t1)
    return draw

def sfx_list(tl):
    sfx = []; prev = None
    for i, b in enumerate(tl.beats):
        if i and b['sc'] != prev: sfx.append((b['t0'] - 0.12, 'whoosh', 0.5))
        prev = b['sc']
        if b['id'] == 'h1': sfx.append((b['t0'] + 0.3, 'pop', 0.7))
        if b.get('badge'): sfx.append((b['t0'] + 0.2, 'pop', 0.7))
        if b['sc'] == 'test':
            sfx.append((b['t0'] - 0.05, 'pop', 0.7))
            for k in range(3): sfx.append((b['t1'] + k*0.5, 'tick', 0.35))
        if b['id'] == 'r1': sfx.append((b['t0'] + 1.0, 'wrong', 0.45))
        if b['sc'] in ('brain', 'name'): sfx.append((b['t0'] + 0.4, 'pop', 0.5))
        if b['sc'] == 'end1':
            for k in range(6): sfx.append((b['t0'] + 0.35 + k*0.25, 'tick', 0.25))
        if b['sc'] == 'follow': sfx.append((b['t0'] + 2.0, 'pop', 0.6))
    return sfx

if __name__ == '__main__':
    tl = T.TL(BEATS, gap=0.2)
    total = tl.end + 0.3
    draw = draw_factory(tl)
    print('TOTAL', round(total, 1))
    for b in tl.beats: print(b['id'], round(b['t0'], 1), round(b['t1'], 1))
    if 'stills' in sys.argv:
        k = 0
        for b in tl.beats:
            for tt in (b['t0'] + 0.9, b['t1'] - 0.05):
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); draw(ctx, tt)
                surf.write_to_png(f'{OUT}/w{k:02d}.png'); k += 1
    elif 'render' in sys.argv:
        aud = f'{OUT}/{NAME}.wav'; T.build_mix(aud, tl, sfx_list(tl), total)
        wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
