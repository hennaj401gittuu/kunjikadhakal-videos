"""9:16 TRY IT Short for Kandupidi (7 Dec 2026, run B): YOUR FOOT WON'T OBEY YOU (hand-foot coupling).
Sit on a chair, lift the RIGHT foot and turn it clockwise; keep it going and write the number 6 in the air with the
RIGHT hand: the foot flips and turns the other way (6 is drawn anticlockwise).  Why: the right hand and right foot are
both run by the LEFT side of the brain, and same-side hand + foot prefer moving in the same direction
(isodirectional hand-foot coupling, Baldissera et al. 1982; Pearce et al., 'Hand-foot coupling').
ALL on-screen text Malayalam (mlpatch + mltext); only the small scientific sub-line + Follow button stay English.
Reuses tryit_short.py (room, kid, badge, tag, countdown, brain, signal, mix) and mae_short.py (cap2, comment box).
New: seated kid on a wooden chair with front-view seated legs, circling foot (cw/ccw, pseudo-3D scale), 2-bone IK
drawing arm (T.arm patched), clock card, animated '6' stroke card with direction arrows, circular-arrow icons,
brain-to-hand/foot crossing signals, coupling card.      python3 foot_short.py stills | render"""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/tryit'); sys.path.insert(0, '/home/claude/pz')
import mlpatch
import wd
from wd import text, text_w
import tryit_short as T
import mae_short as MS
from pz import clamp, prog, sprog, back, hexc, rrect, lerp, smooth

W, H = 1080, 1920
NAME = 'KP_Your_Foot_Wont_Obey_Mini'
OUT = T.OUT
T.CD_LEN = 10.0
CD = 10.0
FLIP = 6.0                     # foot flips this many seconds into the countdown
otext, tag, cap2, grad, badge, check, sparkles = MS.otext, MS.tag, MS.cap2, T.grad, T.badge, T.check, T.sparkles
OUTL = MS.OUTL

# ------------------------------------------------------------------ the number 6 path (unit coords, as the writer sees it)
def six_pt(u):
    """u 0..1: stem from top-right curving down the left (0..0.45), then the loop anticlockwise (0.45..1)"""
    if u < 0.45:
        q = u/0.45
        p0, p1, p2, p3 = (0.55, -1.55), (-0.15, -1.75), (-0.78, -0.9), (-0.72, 0.5)
        mt = 1 - q
        return (mt**3*p0[0] + 3*mt*mt*q*p1[0] + 3*mt*q*q*p2[0] + q**3*p3[0],
                mt**3*p0[1] + 3*mt*mt*q*p1[1] + 3*mt*q*q*p2[1] + q**3*p3[1])
    q = (u - 0.45)/0.55
    a = math.pi - q*2*math.pi*0.97 - 0.15
    return (0.0 + 0.72*math.cos(a), 0.55 + 0.72*math.sin(a))

# ------------------------------------------------------------------ IK arm patch (drawing hand)
HAND = {}                      # side -> local target (x, y)
_orig_arm = T.arm
def arm2(ctx, side, a, glow=0.0):
    if side not in HAND: return _orig_arm(ctx, side, a, glow)
    sx, sy = side*118, -540; L1, L2 = 120, 175
    px, py = HAND[side]; dx, dy = px - sx, py - sy; d = max(30, min(L1 + L2 - 2, math.hypot(dx, dy)))
    base = math.atan2(dy, dx); A = math.acos(clamp((L1*L1 + d*d - L2*L2)/(2*L1*d), -1, 1))
    cands = [(sx + L1*math.cos(base + sg*A), sy + L1*math.sin(base + sg*A)) for sg in (1, -1)]
    ex, ey = max(cands, key=lambda e: e[1] + side*e[0]*0.3)
    hx, hy = sx + d*math.cos(base), sy + d*math.sin(base)
    T.limb(ctx, ex, ey, hx, hy, 58, '#f8d2ae', T.SKIN_D)
    T.limb(ctx, sx, sy, ex, ey, 78, '#ffe066', '#e0a800')
    g = cairo.RadialGradient(hx - 10, hy - 10, 4, hx, hy, 40); g.add_color_stop_rgba(0, *hexc('#ffe0c2')); g.add_color_stop_rgba(1, *hexc(T.SKIN_D))
    ctx.set_source(g); ctx.arc(hx, hy, 38, 0, 2*math.pi); ctx.fill()
    # pointing finger
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(math.atan2(hy - ey, hx - ex))
    rrect(ctx, 20, -11, 52, 22, 11); ctx.set_source_rgba(*hexc('#f3c39a')); ctx.fill(); ctx.restore()
    return hx, hy
T.arm = arm2

# ------------------------------------------------------------------ seated kid
def chair_back(ctx):
    for sd in (-1, 1):
        rrect(ctx, sd*200 - 18, -760, 36, 520, 14); ctx.set_source(grad(0, 0, '#a8703f', '#6e4320', sd*200 - 18, sd*200 + 18)); ctx.fill()
    rrect(ctx, -220, -770, 440, 70, 24); ctx.set_source(grad(-770, -700, '#b8804a', '#7a4a24')); ctx.fill()
    rrect(ctx, -205, -640, 410, 34, 14); ctx.set_source(grad(-640, -606, '#a8703f', '#6e4320')); ctx.fill()

def chair_front(ctx, floor):
    for sd in (-1, 1):
        rrect(ctx, sd*205 - 16, -250, 32, floor + 250, 12); ctx.set_source(grad(0, 0, '#9a6434', '#5e3818', sd*205 - 16, sd*205 + 16)); ctx.fill()
    rrect(ctx, -235, -285, 470, 58, 18); ctx.set_source(grad(-285, -227, '#c48a52', '#7a4a24')); ctx.fill()
    rrect(ctx, -235, -285, 470, 14, 7); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.fill()

def shoe(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1.35, 0.78); ctx.arc(0, 0, 46, math.pi*0.95, math.pi*2.05); ctx.close_path(); ctx.restore()
    ctx.set_source(grad(-40, 10, '#ffffff', '#c9c9d6')); ctx.fill()
    rrect(ctx, -64, 2, 128, 16, 8); ctx.set_source_rgba(*hexc('#e2362c')); ctx.fill()
    ctx.restore()

def circ_arrow(ctx, x, y, rx, ry, t, cw=True, col='#3fe08a', alpha=1.0, w=12):
    """elliptical circling arrow; cw = clockwise on screen"""
    if alpha <= 0: return
    ph = t*2.2*(1 if cw else -1)
    sg = 1 if cw else -1
    ctx.save(); ctx.translate(x, y); ctx.scale(1, ry/rx)
    ctx.set_line_width(w*rx/rx); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc(col, alpha))
    a0 = ph; a1 = ph + sg*4.6
    if cw: ctx.arc(0, 0, rx, a0, a1)
    else: ctx.arc_negative(0, 0, rx, a0, a1)
    ctx.stroke()
    hx, hy = rx*math.cos(a1), rx*math.sin(a1); tx, ty = -math.sin(a1)*sg, math.cos(a1)*sg
    nx, ny = math.cos(a1), math.sin(a1)
    ctx.move_to(hx + tx*30, hy + ty*30); ctx.line_to(hx + nx*22, hy + ny*22); ctx.line_to(hx - nx*22, hy - ny*22); ctx.close_path(); ctx.fill()
    ctx.restore()

def seated_kid(ctx, x, s, t, lift=1.0, foot_cw=True, foot_on=True, hand=None, hand_side=-1, mood='smile', rest=0.35):
    """kid sitting on a chair, facing camera. Kid's RIGHT = screen LEFT (sd=-1). lift: 0 foot on floor ..1 raised.
    foot_on: circling. hand: None or (phase) -> hand_side draws a 6 (mirrored, as seen from the front)."""
    seat = T.FEET - 300*s; yK = seat + 260*s; floor = 40
    ctx.save(); ctx.translate(x, yK); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, 0.16); ctx.arc(0, floor*6.2, 300, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.fill()
    chair_back(ctx)
    ctx.restore()
    HAND.clear()
    if hand is not None:
        u = hand % 1.0; px, py = six_pt(u)
        HAND[hand_side] = (hand_side*250 - px*62, -640 + py*62)
    # body (clip off standing legs)
    ctx.save(); ctx.rectangle(0, 0, W, yK - 232*s); ctx.clip()
    aR = aL = rest
    T.kid(ctx, x, yK, s, t, aR=aR, aL=aL, mood=mood, bob=False)
    ctx.restore()
    HAND.clear()
    ctx.save(); ctx.translate(x, yK); ctx.scale(s, s)
    chair_front(ctx, floor)
    foot = None
    for sd in (1, -1):
        lf = lift if sd == -1 else 0.0
        kx, ky = sd*72, -215 - 25*lf
        ctx.save(); ctx.translate(sd*60, -255); ctx.scale(1, 0.75); rrect(ctx, -60, -40, 120, 100, 48); ctx.restore()
        ctx.set_source(grad(0, 0, '#5b8fd8', '#2f5aa0', sd*60 - 60, sd*60 + 60)); ctx.fill()
        if sd == -1 and lf > 0:
            ph = t*2*math.pi*0.75*(1 if foot_cw else -1) if foot_on else math.pi/2
            R, r = 70*lf, 28*lf
            ax, ay = sd*92 + R*math.cos(ph), floor - 22 - 135*lf + r*math.sin(ph)
            fs = 1 + 0.12*math.sin(ph)*lf
        else:
            ax, ay, fs = sd*74, floor - 22, 1.0
        T.limb(ctx, kx, ky, ax, ay, 86, '#5b8fd8', '#2f5aa0')
        ctx.arc(kx, ky, 46, 0, 2*math.pi); ctx.set_source(grad(ky - 46, ky + 46, '#6d9de0', '#3a66ac')); ctx.fill()
        shoe(ctx, ax, ay + 16, fs)
        if sd == -1: foot = (x + ax*s, yK + (ay + 16)*s)
    ctx.restore()
    return foot

# ------------------------------------------------------------------ cards / icons
def card(ctx, x, y, w, h, p, col='#ffffff'):
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    rrect(ctx, -w/2 + 8, -h/2 + 12, w, h, 40); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    rrect(ctx, -w/2, -h/2, w, h, 40); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ctx.restore()

def clock_card(ctx, x, y, s, t, p, t0):
    if p <= 0: return
    card(ctx, x, y, 420*s, 470*s, p)
    ctx.save(); ctx.translate(x, y - 20*s); ctx.scale(s*back(p), s*back(p))
    ctx.arc(0, 0, 160, 0, 2*math.pi); ctx.set_source(grad(-160, 160, '#fff7e0', '#f1dcb0')); ctx.fill()
    ctx.arc(0, 0, 160, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#3a2a1a')); ctx.set_line_width(12); ctx.stroke()
    for k in range(12):
        a = k*math.pi/6; ctx.move_to(135*math.cos(a), 135*math.sin(a)); ctx.line_to(150*math.cos(a), 150*math.sin(a)); ctx.set_line_width(8 if k % 3 == 0 else 4); ctx.stroke()
    for k, num in ((0, '12'), (3, '3'), (6, '6'), (9, '9')):
        a = -math.pi/2 + k*math.pi/6; text(ctx, num, 105*math.cos(a), 105*math.sin(a) + 14, 40, '#3a2a1a')
    ah = -math.pi/2 + (t - t0)*1.6
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc('#e2362c')); ctx.set_line_width(12)
    ctx.move_to(0, 0); ctx.line_to(110*math.cos(ah), 110*math.sin(ah)); ctx.stroke()
    ctx.arc(0, 0, 16, 0, 2*math.pi); ctx.fill()
    ctx.restore()
    circ_arrow(ctx, x, y - 20*s, 205*s*back(p), 205*s*back(p), t, True, '#2fa86a', p, w=14)
    tag(ctx, x, y + 205*s, 'ക്ലോക്ക് ദിശ', p, col='#ffffff', bg='#2fa86a', size=40)

def six_card(ctx, x, y, s, t, t0, p, draw_dur=1.6, loop=False, arrow=False):
    if p <= 0: return
    card(ctx, x, y, 460*s, 560*s, p)
    sc = s*back(p)
    u_end = ((t - t0 - 0.3)/draw_dur) % 1.0 if loop else clamp((t - t0 - 0.3)/draw_dur)
    ctx.save(); ctx.translate(x, y + 30*s); ctx.scale(sc, sc)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    pts = [six_pt(k/120) for k in range(121)]
    ctx.set_source_rgba(0.85, 0.85, 0.9, 1); ctx.set_line_width(46)
    ctx.move_to(pts[0][0]*120, pts[0][1]*120)
    for q in pts[1:]: ctx.line_to(q[0]*120, q[1]*120)
    ctx.stroke()
    n = int(u_end*120)
    if n > 0:
        ctx.set_source_rgba(*hexc('#2f5aa0')); ctx.set_line_width(46)
        ctx.move_to(pts[0][0]*120, pts[0][1]*120)
        for q in pts[1:n + 1]: ctx.line_to(q[0]*120, q[1]*120)
        ctx.stroke()
        fx, fy = pts[n][0]*120, pts[n][1]*120
        ctx.arc(fx, fy, 24, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
    ctx.arc(pts[0][0]*120, pts[0][1]*120, 14, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2fa86a')); ctx.fill()
    ctx.restore()
    if arrow:
        a = prog(t, t0 + 0.6, 0.4)
        circ_arrow(ctx, x, y + 30*s + 66*sc, 150*sc, 150*sc, t, False, '#e2362c', a, w=14)
        tag(ctx, x, y + 330*s, 'എതിർ ദിശ', a, col='#ffffff', bg='#e2362c', size=40)

def dark(ctx):
    g = cairo.RadialGradient(540, 900, 50, 540, 900, 1100); g.add_color_stop_rgba(0, *hexc('#221c48')); g.add_color_stop_rgba(1, *hexc('#0e0c22'))
    ctx.set_source(g); ctx.paint()

def hand_icon(ctx, x, y, s, col='#f3c39a'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -55, -40, 110, 110, 40); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    for k in range(4): rrect(ctx, -52 + k*28, -110 + (abs(k - 1.5)*14), 24, 90, 12); ctx.fill()
    ctx.save(); ctx.translate(-55, 10); ctx.rotate(-0.7); rrect(ctx, -14, -60, 28, 70, 14); ctx.fill(); ctx.restore()
    ctx.restore()

def foot_icon(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -40, -120, 80, 120, 30); ctx.set_source(grad(0, 0, '#5b8fd8', '#2f5aa0', -40, 40)); ctx.fill()
    ctx.restore()
    shoe(ctx, x + 10*s, y + 10*s, s*1.1)

# ------------------------------------------------------------------ beats
COL_O, COL_G, COL_B, COL_R, COL_Y = T.COL_O, T.COL_G, T.COL_B, T.COL_R, T.COL_Y
BEATS = [
 dict(id='h1', sc='hook', ml='നിങ്ങളുടെ കാൽ, നിങ്ങളെ അനുസരിക്കില്ല! എന്റെ കൂടെ ചെയ്തു നോക്കൂ!', l1='നിങ്ങളുടെ കാൽ നിങ്ങളെ', l2='അനുസരിക്കില്ല! കൂടെ ചെയ്യൂ', col=COL_O),
 dict(id='s1', sc='lift', ml='സ്റ്റെപ്പ് ഒന്ന്. കസേരയിൽ ഇരുന്ന്, വലതു കാൽ അൽപം പൊക്കൂ.', l1='കസേരയിൽ ഇരുന്ന്', l2='വലതു കാൽ പൊക്കൂ', col=COL_G, badge='സ്റ്റെപ്പ് 1'),
 dict(id='s2', sc='clock', ml='ഇനി വലതു കാൽ, ക്ലോക്കിന്റെ സൂചി പോലെ, വട്ടത്തിൽ കറക്കൂ.', l1='വലതു കാൽ ക്ലോക്കിന്റെ', l2='സൂചി പോലെ കറക്കൂ', col=COL_Y),
 dict(id='s4', sc='six', ml='സ്റ്റെപ്പ് രണ്ട്. കാൽ നിർത്താതെ, വലതു കൈ കൊണ്ട്, വായുവിൽ ആറ് എഴുതൂ!', l1='കാൽ നിർത്താതെ വലതു കൈ', l2='കൊണ്ട് വായുവിൽ 6 എഴുതൂ!', col=COL_B, badge='സ്റ്റെപ്പ് 2'),
 dict(id='s5', sc='both', ml='പത്തു സെക്കൻഡ്, രണ്ടും ഒരുമിച്ച് ചെയ്യൂ. തുടങ്ങാം!', l1='10 സെക്കൻഡ്', l2='രണ്ടും ഒരുമിച്ച്!', col=COL_G, cd=True),
 dict(id='c1', sc='both', at=0.3, ml='കാൽ ക്ലോക്ക് ദിശയിൽ, കൈ കൊണ്ട് ആറ്!', l1='കാൽ ക്ലോക്ക് ദിശയിൽ', l2='കൈ കൊണ്ട് 6!', col=COL_Y),
 dict(id='c2', sc='both', at=4.8, ml='ശ്രദ്ധിച്ചോ? നിങ്ങളുടെ കാൽ എന്താണ് ചെയ്യുന്നത്?', l1='ശ്രദ്ധിച്ചോ?', l2='കാൽ എന്ത് ചെയ്യുന്നു?', col=COL_R),
 dict(id='f1', sc='flip', at=10.0, ml='കാൽ തിരിഞ്ഞ്, എതിർ ദിശയിൽ കറങ്ങി, അല്ലേ!', l1='കാൽ തിരിഞ്ഞ്', l2='എതിർ ദിശയിൽ കറങ്ങി!', col=COL_R),
 dict(id='f2', sc='flip2', ml='എത്ര ശ്രമിച്ചാലും, കാൽ കൈയുടെ കൂടെ പോകും!', l1='എത്ര ശ്രമിച്ചാലും', l2='കാൽ കൈയുടെ കൂടെ!', col=COL_O),
 dict(id='n1', sc='sixcard', ml='ആറ് എഴുതുമ്പോൾ, നമ്മുടെ കൈ, ക്ലോക്കിന്റെ എതിർ ദിശയിലാണ് കറങ്ങുന്നത്.', l1='6 എഴുതുമ്പോൾ കൈ', l2='എതിർ ദിശയിൽ കറങ്ങുന്നു', col=COL_R),
 dict(id='n2', sc='brain', ml='വലതു കൈയും വലതു കാലും നിയന്ത്രിക്കുന്നത്, തലച്ചോറിന്റെ ഇടതു ഭാഗമാണ്.', l1='വലതു കൈയും കാലും', l2='തലച്ചോറിന്റെ ഇടതു ഭാഗം', col=COL_Y),
 dict(id='n3', sc='couple', ml='ഒരേ വശത്തെ കൈയും കാലും, ഒരേ ദിശയിൽ നീങ്ങാനാണ് തലച്ചോറിന് ഇഷ്ടം. അതാണ് കാൽ തിരിയുന്നത്!', l1='ഒരേ വശത്തെ കൈയും കാലും', l2='ഒരേ ദിശയിൽ നീങ്ങും!', col=COL_G),
 dict(id='n4', sc='name', ml='ഇതിനെ, കൈ കാൽ കപ്ലിംഗ്, എന്നു പറയുന്നു.', l1='ഇതിന്റെ പേര്', l2='കൈ-കാൽ കപ്ലിംഗ്', col=COL_Y),
 dict(id='n5', sc='left', ml='ഇനി ഇടതു കൈ കൊണ്ട് ആറ് എഴുതി നോക്കൂ. ഇത്തവണ എളുപ്പമാണോ?', l1='ഇനി ഇടതു കൈ കൊണ്ട്', l2='എഴുതി നോക്കൂ!', col=COL_B),
 dict(id='e1', sc='end1', ml='നിങ്ങളുടെ കാൽ തിരിഞ്ഞോ? കമന്റിൽ പറയൂ!', l1='നിങ്ങളുടെ കാൽ തിരിഞ്ഞോ?', l2='കമന്റിൽ പറയൂ!', col=COL_G),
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
        ctx.save(); ctx.translate(W/2, H*0.45); ctx.scale(z, z); ctx.translate(-W/2, -H*0.45)
        hph = t/1.6                                   # one '6' every 1.6 s
        if sc == 'hook':
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.35)
            fp = seated_kid(ctx, 540, 0.95, t, 1.0, foot_cw=(t % 3) < 1.5, hand=hph, mood='wow')
            circ_arrow(ctx, fp[0], fp[1] + 10, 120, 46, t, (t % 3) < 1.5, '#ff4a4a', prog(t, t0 + 0.3, 0.3))
            otext(ctx, '?', 860, 760 + 12*math.sin(t*4), 170, '#ffd23f', alpha=prog(t, t0 + 0.6, 0.2))
            otext(ctx, '!', 200, 700 + 12*math.sin(t*4 + 1), 150, '#ff4a4a', alpha=prog(t, t0 + 0.8, 0.2))
        elif sc == 'lift':
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.3)
            lf = sprog(t, t0 + 1.2, 0.8)
            fp = seated_kid(ctx, 540, 0.95, t, lf, foot_on=False, mood='smile')
            a = prog(t, t0 + 1.8, 0.3)
            if a > 0:
                ctx.set_source_rgba(*hexc('#ffd23f', a)); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                ctx.move_to(fp[0] - 170, fp[1] - 230); ctx.line_to(fp[0] - 40, fp[1] - 60); ctx.stroke()
                ctx.move_to(fp[0] - 40, fp[1] - 60); ctx.line_to(fp[0] - 48, fp[1] - 110); ctx.line_to(fp[0] - 88, fp[1] - 80); ctx.close_path(); ctx.fill()
                tag(ctx, fp[0] - 120, fp[1] - 290, 'വലതു കാൽ', a, col='#ffd23f', size=44)
            badge(ctx, 780, 560, b['badge'], prog(t, t0 + 0.2, 0.35))
        elif sc == 'clock':
            ctx.set_source_surface(T.blur_room()); ctx.paint(); T.vignette(ctx, 0.3)
            fp = seated_kid(ctx, 330, 0.72, t, 1.0, mood='smile')
            circ_arrow(ctx, fp[0], fp[1] + 6, 90, 34, t, True, '#3fe08a', prog(t, t0 + 0.4, 0.3))
            clock_card(ctx, 800, 900, 0.9, t, prog(t, t0 + 0.3, 0.4), t0)
        elif sc == 'turn':
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.3)
            fp = seated_kid(ctx, 540, 0.95, t, 1.0, mood='smile')
            circ_arrow(ctx, fp[0], fp[1] + 10, 120, 46, t, True, '#3fe08a', prog(t, t0 + 0.2, 0.3))
            check(ctx, 840, 720, prog(t, t0 + 0.4, 0.35))
        elif sc == 'six':
            ctx.set_source_surface(T.blur_room()); ctx.paint(); T.vignette(ctx, 0.3)
            fp = seated_kid(ctx, 300, 0.72, t, 1.0, hand=hph, mood='smile')
            circ_arrow(ctx, fp[0], fp[1] + 6, 90, 34, t, True, '#3fe08a', 1.0)
            six_card(ctx, 790, 930, 0.95, t, t0, prog(t, t0 + 0.3, 0.4), draw_dur=1.8, loop=True)
            badge(ctx, 540, 520, b['badge'], prog(t, t0 + 0.2, 0.35), col='#2f6fd0')
        elif sc in ('both', 'flip', 'flip2'):
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.3)
            flipped = cd0 is not None and t >= cd0 + FLIP
            mood = 'wow' if sc == 'flip' else ('effort' if sc == 'flip2' else ('effort' if flipped else 'smile'))
            fp = seated_kid(ctx, 540, 0.95, t, 1.0, foot_cw=not flipped, hand=hph, mood=mood)
            circ_arrow(ctx, fp[0], fp[1] + 10, 120, 46, t, not flipped, '#ff4a4a' if flipped else '#3fe08a', 1.0)
            if sc == 'both':
                T.countdown(ctx, 880, 640, 90, t, cd0)
                if flipped: tag(ctx, 820, 1010, 'കാൽ തിരിയുന്നു!', prog(t, cd0 + FLIP + 0.2, 0.3), col='#ffffff', bg='#c0392b', size=46)
            else:
                tag(ctx, 820, 1010, 'തിരിഞ്ഞു!' if sc == 'flip' else 'കൈയുടെ കൂടെ!', prog(t, t0 + 0.3, 0.3), col='#ffffff', bg='#c0392b', size=52)
                if sc == 'flip2':
                    for k in range(2):
                        ctx.save(); ctx.translate(700 + 40*k, 640 + ((t*1.2 + k*0.5) % 1)*60)
                        ctx.move_to(0, -26); ctx.curve_to(18, 0, 14, 22, 0, 22); ctx.curve_to(-14, 22, -18, 0, 0, -26)
                        ctx.set_source_rgba(0.55, 0.8, 1, 0.9); ctx.fill(); ctx.restore()
        elif sc == 'sixcard':
            dark(ctx); sparkles(ctx, t, n=10, ymin=450, ymax=1400, col=(0.6, 0.7, 1))
            six_card(ctx, 540, 860, 1.25, t, t0, prog(t, t0, 0.35), draw_dur=1.8, arrow=True)
        elif sc == 'brain':
            dark(ctx); sparkles(ctx, t, n=10, ymin=450, ymax=1400, col=(0.6, 0.7, 1))
            bx, by = 540, 620
            T.brain(ctx, bx, by + 6*math.sin(t*3), 0.85, t, glow=0.6)
            gl = prog(t, t0 + 0.4, 0.5)
            if gl > 0:
                g = cairo.RadialGradient(bx - 75, by, 10, bx - 75, by, 170); g.add_color_stop_rgba(0, 1, 0.9, 0.2, 0.75*gl); g.add_color_stop_rgba(1, 1, 0.9, 0.2, 0)
                ctx.set_source(g); ctx.arc(bx - 75, by, 170, 0, 2*math.pi); ctx.fill()
            tag(ctx, bx - 250, by - 170, 'ഇടതു ഭാഗം', gl, col='#ffd23f', size=40)
            sp = prog(t, t0 + 1.0, 1.4)
            hx, hy, fx, fy = 820, 1040, 820, 1330
            T.signal(ctx, [(bx - 80, by + 40), (bx - 40, by + 200), (bx + 120, by + 330), (hx - 100, hy - 10)], t, sp)
            T.signal(ctx, [(bx - 80, by + 40), (bx - 60, by + 260), (bx + 120, by + 560), (fx - 100, fy - 30)], t, sp)
            a = prog(t, t0 + 1.6, 0.3)
            if a > 0:
                hand_icon(ctx, hx, hy, 0.9*back(a)); foot_icon(ctx, fx + 10, fy, 0.9*back(a))
                tag(ctx, hx - 20, hy + 120, 'വലതു കൈ', a, col='#ffffff', bg='#2f6fd0', size=38)
                tag(ctx, fx - 20, fy + 105, 'വലതു കാൽ', a, col='#ffffff', bg='#2f6fd0', size=38)
        elif sc == 'couple':
            dark(ctx); sparkles(ctx, t, n=10, ymin=450, ymax=1400, col=(0.6, 0.7, 1))
            a = prog(t, t0, 0.35)
            hand_icon(ctx, 330, 760, 1.1*max(0.01, back(a)))
            circ_arrow(ctx, 330, 740, 170, 170, t, False, '#e2362c', a, w=14)
            fx = prog(t, t0 + 0.6, 0.35)
            foot_icon(ctx, 760, 800, 1.1*max(0.01, back(fx)))
            synced = t > t0 + 2.2
            circ_arrow(ctx, 760, 760, 170, 170, t, not synced, '#e2362c' if synced else '#3fe08a', fx, w=14)
            otext(ctx, '=', 545, 800, 120, '#ffffff', alpha=prog(t, t0 + 2.2, 0.3))
            tag(ctx, 540, 1120, 'ഒരേ ദിശ!', prog(t, t0 + 2.4, 0.3), col='#ffffff', bg='#2fa86a', size=60)
            tag(ctx, 540, 1300, 'അതാണ് കാൽ തിരിയുന്നത്', prog(t, t0 + 3.4, 0.3), col='#ffd23f', bg='#2a1a50', size=44)
        elif sc == 'name':
            ctx.set_source_rgba(*hexc('#12103a')); ctx.paint()
            ctx.save(); ctx.translate(540, 900); ctx.rotate(t*0.2)
            for k in range(16):
                ctx.move_to(0, 0); ctx.arc(0, 0, 1600, k*2*math.pi/16, (k + 0.5)*2*math.pi/16); ctx.close_path(); ctx.set_source_rgba(0.35, 0.3, 0.9, 0.18); ctx.fill()
            ctx.restore()
            T.brain(ctx, 540, 640 + 10*math.sin(t*3), 0.8*max(0.01, back(prog(t, t0, 0.4))), t)
            p = back(prog(t, t0 + 0.4, 0.4))
            if p > 0.12:
                ctx.save(); ctx.translate(540, 1010); ctx.scale(p, p)
                otext(ctx, 'കൈ-കാൽ', 0, 0, 130, '#ffd23f', lw=18)
                otext(ctx, 'കപ്ലിംഗ്', 0, 150, 120, '#ffffff', lw=18)
                ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(40)
                s = 'Hand-Foot Coupling'; xb, yb, w_, h_, xa, ya = ctx.text_extents(s)
                ctx.move_to(-w_/2 - xb, 240); ctx.set_source_rgba(0.8, 0.8, 1, 0.85); ctx.show_text(s)
                ctx.restore()
            sparkles(ctx, t, n=16, ymin=450, ymax=1350)
        elif sc == 'left':
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.3)
            fp = seated_kid(ctx, 540, 0.95, t, 1.0, foot_cw=True, hand=hph, hand_side=1, mood='smile')
            circ_arrow(ctx, fp[0], fp[1] + 10, 120, 46, t, True, '#3fe08a', 1.0)
            tag(ctx, 840, 560, 'ഇടതു കൈ', prog(t, t0 + 0.4, 0.3), col='#ffffff', bg='#2f6fd0', size=44)
            otext(ctx, '?', 200, 760 + 12*math.sin(t*4), 160, '#ffd23f', alpha=prog(t, t0 + 1.2, 0.2))
        elif sc in ('end1', 'share'):
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.3)
            fp = seated_kid(ctx, 540, 0.95, t, 1.0, foot_cw=False, mood='smile' if sc == 'end1' else 'wow')
            if sc == 'end1': MS.comment_box(ctx, 1180, ['തി', 'തിരി', 'തിരിഞ്ഞു', 'തിരിഞ്ഞു!'], t, t0)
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
        if b['sc'] in ('brain', 'name', 'couple'): sfx.append((b['t0'] + 0.5, 'pop', 0.5))
        if b['sc'] == 'flip': sfx.append((b['t0'] + 0.3, 'right', 0.5))
        if b['sc'] == 'end1':
            for k in range(6): sfx.append((b['t0'] + 0.35 + k*0.25, 'tick', 0.25))
        if b['sc'] == 'follow': sfx.append((b['t0'] + 2.4, 'pop', 0.6))
    for k in range(int(CD)):
        sfx.append((cd0 + k, 'tick', 0.2 if k < 7 else 0.4))
    sfx.append((cd0 + FLIP, 'pop', 0.5))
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
