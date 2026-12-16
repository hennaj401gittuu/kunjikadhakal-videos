"""9:16 TRY IT Short for Kandupidi (16 Dec 2026, run C): ONE FINGER STOPS YOU STANDING UP (centre of gravity).
Sit back in a chair, hands in the lap, feet flat; a friend rests ONE finger on the forehead so the head can't come
forward -> you can't stand up.  Why: seated, the body's centre of gravity is over the seat; to stand you must lean
forward to bring it over the feet, and very little force is enough to stop the head moving.
ALL text Malayalam (mlpatch + mltext).  Reuses mae_short (cap2, otext, tag, comment box) and tryit_short (badge,
countdown, brain, follow, mix).  New: side/3-4 view jointed `person()` (rise 0 seated..1 standing, lean, 2-bone IK legs
and arms, pointing finger, boy / girl looks), `chair()`, `room2()` (no door), `xscene()` x-ray with computed centre of
gravity ball `com()`, plumb line and green foot zone.   python3 stand_short.py stills | render"""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/tryit'); sys.path.insert(0, '/home/claude/pz')
import mlpatch
import wd
import mae_short as M
import tryit_short as T
from pz import clamp, prog, sprog, back, hexc, rrect, lerp, smooth
W, H = 1080, 1920
NAME = 'KP_One_Finger_Stops_You_Mini'
OUT = T.OUT; CD = 10.0; T.CD_LEN = CD
otext, tag, cap2, grad, badge, limb = M.otext, M.tag, M.cap2, T.grad, T.badge, T.limb
FL = 1470; S = 0.86; KX = 410; FX = 815
SK, SKD = T.SKIN, T.SKIN_D
BOY = dict(shirt=('#ffe066', '#e0a000'), pants=('#5b8fd8', '#2f5aa0'), hair='boy')
GIRL = dict(shirt=('#5fd6c4', '#1d8f86'), pants=('#a884d8', '#6a4aa0'), hair='girl')

# ------------------------------------------------------------------ room without a door
_r = {}
def room2():
    if 'r' in _r: return _r['r']
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_source(grad(0, 1300, '#cfe6ea', '#a9cfd2')); c.paint()
    for x in range(0, W, 90): c.rectangle(x, 0, 36, 1300); c.set_source_rgba(1, 1, 1, 0.10); c.fill()
    rrect(c, 60, 520, 270, 380, 14); c.set_source(grad(520, 900, '#8fd0f5', '#fff3d6')); c.fill()
    c.save(); rrect(c, 60, 520, 270, 380, 14); c.clip()
    c.arc(250, 610, 42, 0, 2*math.pi); c.set_source_rgba(1, 0.9, 0.5, 1); c.fill()
    c.move_to(60, 850); c.curve_to(140, 780, 240, 800, 330, 840); c.line_to(330, 900); c.line_to(60, 900); c.close_path(); c.set_source_rgba(*hexc('#5fae72')); c.fill()
    c.set_line_width(12); c.set_source_rgba(*hexc('#7a5a3a')); c.move_to(130, 880); c.curve_to(140, 800, 130, 730, 160, 690); c.stroke()
    for k in range(7):
        a = math.pi*(0.95 + 0.18*k); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*hexc('#2f8f5a'))
        c.move_to(160, 690); c.curve_to(160 + 40*math.cos(a), 690 + 40*math.sin(a), 160 + 80*math.cos(a), 690 + 50*math.sin(a), 160 + 95*math.cos(a), 715 + 50*math.sin(a)); c.stroke()
    c.restore()
    c.set_source_rgba(*hexc('#8a5a3a')); c.set_line_width(18); rrect(c, 60, 520, 270, 380, 14); c.stroke()
    c.set_line_width(7)
    for k in range(1, 4): c.move_to(60 + k*67, 520); c.line_to(60 + k*67, 900); c.stroke()
    rrect(c, 560, 560, 230, 180, 8); c.set_source_rgba(0, 0, 0, 0.15); c.fill()
    rrect(c, 550, 548, 230, 180, 8); c.set_source_rgba(*hexc('#6a4224')); c.fill()
    c.rectangle(570, 568, 190, 140); c.set_source(grad(568, 708, '#ffb36b', '#ffe3b0')); c.fill()
    c.move_to(570, 708); c.line_to(630, 620); c.line_to(680, 670); c.line_to(760, 600); c.line_to(760, 708); c.close_path(); c.set_source_rgba(*hexc('#2f6d5e')); c.fill()
    c.rectangle(0, 1290, W, H - 1290); c.set_source(grad(1290, H, '#c98e5a', '#8a5632')); c.fill()
    for k in range(8): c.rectangle(0, 1300 + k*k*12 + k*20, W, 3); c.set_source_rgba(0, 0, 0, 0.12); c.fill()
    c.rectangle(0, 1272, W, 26); c.set_source_rgba(*hexc('#f7efe2')); c.fill()
    c.save(); c.translate(560, 1478); c.scale(1, 0.17); c.arc(0, 0, 480, 0, 2*math.pi); c.restore(); c.set_source_rgba(*hexc('#d8654a', 0.75)); c.fill()
    c.save(); c.translate(560, 1478); c.scale(1, 0.17); c.arc(0, 0, 420, 0, 2*math.pi); c.restore(); c.set_source_rgba(*hexc('#ffe2b8', 0.8)); c.set_line_width(14); c.stroke()
    c.move_to(945, 1230); c.line_to(1065, 1230); c.line_to(1048, 1330); c.line_to(962, 1330); c.close_path(); c.set_source(grad(1230, 1330, '#e0784a', '#b0502a')); c.fill()
    for k in range(7):
        a = (k - 3)*0.38; c.save(); c.translate(1005, 1232); c.rotate(a); c.move_to(0, 0); c.curve_to(-42, -80, -28, -160, 0, -215); c.curve_to(28, -160, 42, -80, 0, 0); c.restore()
        c.set_source_rgba(*hexc('#2f8f5a' if k % 2 else '#3fae6a')); c.fill()
    g = cairo.RadialGradient(200, 600, 20, 200, 600, 900); g.add_color_stop_rgba(0, 1, 0.97, 0.85, 0.35); g.add_color_stop_rgba(1, 1, 0.9, 0.7, 0); c.set_source(g); c.paint()
    _r['r'] = s; return s
def blur2():
    if 'b' not in _r:
        from PIL import Image, ImageFilter
        src = room2(); src.flush()
        im = Image.frombuffer('RGBA', (W, H), bytes(src.get_data()), 'raw', 'BGRA', 0, 1).filter(ImageFilter.GaussianBlur(14))
        _r['bd'] = bytearray(im.tobytes('raw', 'BGRA')); _r['b'] = cairo.ImageSurface.create_for_data(_r['bd'], cairo.FORMAT_ARGB32, W, H)
    return _r['b']

# ------------------------------------------------------------------ jointed person (faces +x; local units, floor y=0)
def ik(ax, ay, bx, by, l1, l2, sgn):
    dx, dy = bx - ax, by - ay; d = math.hypot(dx, dy) or 1
    if d > l1 + l2 - 1: k = (l1 + l2 - 1)/d; bx, by = ax + dx*k, ay + dy*k; dx, dy = bx - ax, by - ay; d = l1 + l2 - 1
    a = (l1*l1 - l2*l2 + d*d)/(2*d); h = math.sqrt(max(0, l1*l1 - a*a))
    return (ax + dx*a/d - sgn*dy*h/d, ay + dy*a/d + sgn*dx*h/d), (bx, by)
SEAT = (-110, -300)
def geom(rise=0.0, lean=0.0, lift=0.0):
    r = rise; hip = (lerp(SEAT[0], 72, smooth(r)), lerp(SEAT[1], -558, r) - lift)
    ank = (80, -45); knee, _ = ik(hip[0], hip[1], ank[0], ank[1], 261, 256, -1)
    u = (math.sin(lean), -math.cos(lean)); sh = (hip[0] + u[0]*262, hip[1] + u[1]*262); nk = (hip[0] + u[0]*300, hip[1] + u[1]*300)
    ha = lean*0.75; hd = (nk[0] + 12*math.cos(ha) + 168*math.sin(ha), nk[1] + 12*math.sin(ha) - 168*math.cos(ha))
    fh = (hd[0] + 128*math.cos(ha) + 84*math.sin(ha), hd[1] + 128*math.sin(ha) - 84*math.cos(ha))
    return dict(hip=hip, knee=knee, ank=ank, sh=sh, nk=nk, hd=hd, ha=ha, fh=fh, u=u)
def com(g):
    """centre of gravity: head+trunk+arms 0.66, thighs 0.24, shins+feet 0.10 (approx. body-segment shares)"""
    tr = (g['hip'][0] + g['u'][0]*215 + 8, g['hip'][1] + g['u'][1]*215)
    th = ((g['hip'][0] + g['knee'][0])/2, (g['hip'][1] + g['knee'][1])/2); sn = ((g['knee'][0] + g['ank'][0])/2, (g['knee'][1] + g['ank'][1])/2)
    return tuple(0.66*tr[i] + 0.24*th[i] + 0.10*sn[i] for i in (0, 1))

def ball(ctx, x, y, r, c0='#ffe2c6', c1=SKD):
    g = cairo.RadialGradient(x - r*.3, y - r*.3, r*.1, x, y, r*1.1); g.add_color_stop_rgba(0, *hexc(c0)); g.add_color_stop_rgba(1, *hexc(c1))
    ctx.set_source(g); ctx.arc(x, y, r, 0, 2*math.pi); ctx.fill()

def head(ctx, g, look, mood, t):
    ctx.save(); ctx.translate(*g['hd']); ctx.rotate(g['ha'])
    if look['hair'] == 'girl':                      # ponytail behind
        ctx.move_to(-110, -60); ctx.curve_to(-230, -70, -250, 60, -205 + 10*math.sin(t*2), 160); ctx.curve_to(-160, 110, -130, 60, -100, 20); ctx.close_path()
        ctx.set_source(grad(-80, 160, '#3a2218', '#170c07')); ctx.fill()
        ctx.arc(-128, -38, 24, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ff5fa0')); ctx.fill()
    gr = cairo.RadialGradient(40, -60, 20, 0, 0, 175); gr.add_color_stop_rgba(0, *hexc('#ffe2c6')); gr.add_color_stop_rgba(1, *hexc('#e5a473'))
    ctx.save(); ctx.scale(1, 0.95); ctx.arc(0, 0, 155, 0, 2*math.pi); ctx.restore(); ctx.set_source(gr); ctx.fill()
    ctx.move_to(88, -124); ctx.curve_to(20, -90, -30, -70, -62, -8); ctx.curve_to(-70, 30, -70, 50, -78, 92)
    ctx.curve_to(-120, 112, -150, 62, -160, 8); ctx.curve_to(-175, -150, -20, -205, 60, -165); ctx.curve_to(95, -158, 112, -140, 88, -124); ctx.close_path()
    ctx.set_source(grad(-190, 90, '#4a2e1e', '#1c100a')); ctx.fill()
    ball(ctx, -62, 34, 31); ctx.set_source_rgba(*hexc('#b8704a', .7)); ctx.set_line_width(5); ctx.arc(-62, 34, 15, math.pi*.6, math.pi*1.7); ctx.stroke()
    for ex, sx in ((32, 1.0), (106, 0.78)):
        ctx.save(); ctx.translate(ex, 2); ctx.scale(sx, 1); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(9)
        if mood == 'effort':
            ctx.set_source_rgba(*hexc('#2b1a12')); d = 1 if ex < 60 else -1
            ctx.move_to(-22*d, -14); ctx.line_to(16*d, 2); ctx.line_to(-22*d, 16); ctx.stroke()
            ctx.move_to(-26, -44 if d > 0 else -30); ctx.line_to(26, -30 if d > 0 else -44); ctx.stroke()
        else:
            big = 1.22 if mood == 'wow' else 1.0
            bl = 0.12 if (t % 3.1) < 0.12 and mood != 'wow' else 1.0
            ctx.save(); ctx.scale(big, big*bl); ctx.save(); ctx.scale(1, 1.15); ctx.arc(0, 0, 28, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
            ctx.arc(6, 3, 18, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2b1a12')); ctx.fill(); ctx.arc(12, -5, 6.5, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill(); ctx.restore()
            lf = 14 if mood == 'wow' else 0; ctx.set_source_rgba(*hexc('#3a2216'))
            ctx.move_to(-26, -46 - lf); ctx.curve_to(-10, -58 - lf, 10, -58 - lf, 26, -46 - lf); ctx.stroke()
        ctx.restore()
    for ex in (2, 122):
        q = cairo.RadialGradient(ex, 58, 2, ex, 58, 32); a = .75 if mood == 'effort' else .5; q.add_color_stop_rgba(0, 1, .4, .4, a); q.add_color_stop_rgba(1, 1, .4, .4, 0); ctx.set_source(q); ctx.arc(ex, 58, 32, 0, 2*math.pi); ctx.fill()
    ball(ctx, 82, 38, 17, '#ffd9bb', '#dd9566')
    ctx.set_source_rgba(*hexc('#8a2e2e'))
    if mood == 'wow': ctx.save(); ctx.translate(72, 92); ctx.scale(1, 1.25); ctx.arc(0, 0, 21, 0, 2*math.pi); ctx.restore(); ctx.fill()
    elif mood == 'effort':
        rrect(ctx, 36, 78, 70, 30, 11); ctx.fill(); rrect(ctx, 41, 83, 60, 12, 5); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    else: ctx.move_to(30, 78); ctx.curve_to(50, 118, 92, 118, 108, 78); ctx.curve_to(85, 90, 55, 90, 30, 78); ctx.fill()
    if mood == 'effort':                            # sweat drops
        for k in range(3):
            ph = (t*1.3 + k/3) % 1; x, y = -60 - 70*ph - 20*k, -150 - 60*ph + 90*ph*ph + 24*k
            ctx.save(); ctx.translate(x, y); ctx.move_to(0, -20); ctx.curve_to(16, 4, 12, 16, 0, 16); ctx.curve_to(-12, 16, -16, 4, 0, -20); ctx.restore(); ctx.set_source_rgba(.35, .75, 1, 1 - ph); ctx.fill()
    ctx.restore()

def person(ctx, x, y, s, t, look, rise=0.0, lean=0.0, lift=0.0, mood='smile', flip=False, hand=None, point=None, walk=0.0, jig=0.0, shadow=True):
    """hand = local hand target; point = WORLD fingertip target (index finger). returns geom"""
    g = geom(rise, lean, lift); fx = -1 if flip else 1
    ctx.save(); ctx.translate(x + jig*3*math.sin(t*55), y); ctx.scale(fx*s, s)
    if shadow:
        ctx.save(); ctx.translate(lerp(0, 90, rise), 0); ctx.scale(1, 0.13); ctx.arc(0, 0, lerp(250, 170, rise), 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(0, 0, 0, .22); ctx.fill()
    P0, P1 = look['pants']; C0, C1 = look['shirt']; hip, sh = g['hip'], g['sh']
    def leg(ox, far, sw):
        ank = (g['ank'][0] + ox + sw, g['ank'][1] - max(0, sw)*0.25); hp = (hip[0] + ox*.3, hip[1])
        kn, an = ik(hp[0], hp[1], ank[0], ank[1], 261, 256, -1)
        a, b = (P1, '#24437c' if look['hair'] == 'boy' else '#4a3278') if far else (P0, P1)
        ctx.save(); ctx.translate(an[0] + 34, an[1] + 25); ctx.scale(1.65, .85); ctx.arc(0, 0, 46, math.pi, 2*math.pi); ctx.close_path(); ctx.restore()
        ctx.set_source(grad(an[1] - 10, an[1] + 25, '#e8e8f0' if far else '#ffffff', '#a8a8b8' if far else '#c9c9d6')); ctx.fill()
        rrect(ctx, an[0] - 42, an[1] + 21, 152, 22, 10); ctx.set_source_rgba(*hexc('#e2554a' if look['hair'] == 'boy' else '#f2a0c8')); ctx.fill()
        limb(ctx, kn[0], kn[1], an[0], an[1], 82, a, b); limb(ctx, hp[0], hp[1], kn[0], kn[1], 106, a, b)
    sw = 70*math.sin(t*9)*walk
    leg(46, True, sw)
    # far arm
    hl = (sh[0] + lerp(170, 45, rise), sh[1] + lerp(205, 262, rise)) if hand is None else (hand[0] + 34, hand[1] + 4)
    e, hh = ik(sh[0] + 26, sh[1] + 6, hl[0], hl[1], 132, 138, 1); limb(ctx, e[0], e[1], hh[0], hh[1], 48, '#e8b088', '#c08050'); ball(ctx, hh[0], hh[1], 31, '#f0c09a', '#c08050'); limb(ctx, sh[0] + 26, sh[1] + 6, e[0], e[1], 66, C1, C1)
    leg(0, False, -sw)
    # trunk
    limb(ctx, hip[0], hip[1] - 10, g['nk'][0] - g['u'][0]*62, g['nk'][1] - g['u'][1]*62, 172, C1, C0)
    limb(ctx, hip[0], hip[1] + 2, lerp(hip[0], g['knee'][0], .12), lerp(hip[1], g['knee'][1], .12), 128, P0, P1) if rise < .5 else None
    limb(ctx, g['nk'][0] - g['u'][0]*20, g['nk'][1] - g['u'][1]*20, g['nk'][0] + g['u'][0]*30, g['nk'][1] + g['u'][1]*30, 60, SKD, SK)
    head(ctx, g, look, mood, t)
    # near arm
    sx, sy = sh[0] - 12, sh[1] + 18
    if point is not None:
        tx, ty = (point[0] - x)/(fx*s), (point[1] - y)/s; d = math.hypot(tx - sx, ty - sy); ux, uy = (tx - sx)/d, (ty - sy)/d
        wx, wy = tx - ux*66, ty - uy*66
        e, hh = ik(sx, sy, wx, wy, max(132, (d - 66)*.5 + 2), max(138, (d - 66)*.5 + 4), 1)
        limb(ctx, e[0], e[1], hh[0], hh[1], 54, '#f8d2ae', SKD)
        limb(ctx, hh[0], hh[1], tx - ux*11, ty - uy*11, 22, '#ffe0c2', '#e0a071'); ball(ctx, hh[0], hh[1], 36)
        ctx.set_source_rgba(*hexc('#b8704a', .6)); ctx.set_line_width(4)
        for k in (4, 17): ctx.move_to(hh[0] + ux*14, hh[1] + k - 4); ctx.line_to(hh[0] + ux*30, hh[1] + k - 2); ctx.stroke()
    else:
        hl = (sh[0] + lerp(150, 10, rise), sh[1] + lerp(208, 268, rise)) if hand is None else hand
        e, hh = ik(sx, sy, hl[0], hl[1], 132, 138, 1); limb(ctx, e[0], e[1], hh[0], hh[1], 54, '#f8d2ae', SKD); ball(ctx, hh[0], hh[1], 35)
    limb(ctx, sx, sy, e[0], e[1], 76, C0, C1)
    ctx.restore(); return g

def world(p, x=KX, y=FL, s=S): return x + p[0]*s, y + p[1]*s

def chair(ctx, x=KX, y=FL, s=S, front=False, alpha=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    def bar(x0, y0, x1, y1, w, a='#b0703c', b='#7a4420'):
        limb(ctx, x0, y0, x1, y1, w, a, b)
    bar(-205, -250, -235, -12, 30); bar(20, -235, 38, -12, 30)
    bar(-160, -235, -170, -30, 24, '#8a5228', '#5c3216'); bar(70, -235, 80, -30, 24, '#8a5228', '#5c3216')
    bar(-215, -120, 25, -120, 18, '#8a5228', '#5c3216')
    bar(-212, -250, -232, -640, 30)
    for yy in (-600, -520, -440): bar(-226, yy, -212, yy - 50, 22, '#c98a50', '#8a5228')
    rrect(ctx, -228, -252, 318, 36, 14); ctx.set_source(grad(-252, -216, '#d89a5c', '#8a5228')); ctx.fill()
    ctx.restore()

def duo(ctx, t, kid=None, friend=None, touch=True):
    """chair + boy + (optional) girl with her finger on his forehead"""
    kid = dict(kid or {}); g = geom(kid.get('rise', 0), kid.get('lean', 0), kid.get('lift', 0))
    chair(ctx); person(ctx, KX, FL, S, t, BOY, **kid)
    if friend is not None:
        f = dict(friend); fx = f.pop('x', FX); p = world(g['fh']) if touch else None
        person(ctx, fx, FL, S, t, GIRL, rise=1.0, flip=True, point=p, **f)
    return world(g['fh'])

def ring(ctx, x, y, t, p=1.0, col='#ffd23f'):
    if p <= 0: return
    for k in range(2):
        ph = (t*1.1 + k/2) % 1; ctx.arc(x, y, 26 + 60*ph, 0, 2*math.pi); ctx.set_source_rgba(*hexc(col, p*(1 - ph))); ctx.set_line_width(9); ctx.stroke()

def cross(ctx, x, y, p, r=78):
    if p <= 0: return
    k = back(p); ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e2362c')); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(7); ctx.stroke()
    ctx.set_line_width(20); ctx.set_line_cap(cairo.LINE_CAP_ROUND); q = r*.4
    ctx.move_to(-q, -q); ctx.line_to(q, q); ctx.move_to(q, -q); ctx.line_to(-q, q); ctx.stroke(); ctx.restore()

def line_tag(ctx, s, x, y, tx, ty, p, col='#ffd23f'):
    if p <= 0: return
    ctx.set_source_rgba(*hexc(col, p)); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(x, y); ctx.line_to(lerp(x, tx, p), lerp(y, ty, p)); ctx.stroke(); ctx.arc(tx, ty, 13*p, 0, 2*math.pi); ctx.fill()
    tag(ctx, x, y, s, p, col=col, size=42)

# ------------------------------------------------------------------ x-ray science scene
def xscene(ctx, t, t0, t1, mode):
    ctx.set_source_rgba(*hexc('#0d1030')); ctx.paint()
    g = cairo.RadialGradient(540, 950, 50, 540, 950, 1050); g.add_color_stop_rgba(0, .17, .2, .48, 1); g.add_color_stop_rgba(1, .05, .05, .15, 1); ctx.set_source(g); ctx.paint()
    for k in range(0, W, 60): ctx.rectangle(k, 0, 2, H); ctx.set_source_rgba(.4, .6, 1, .07); ctx.fill()
    for k in range(0, H, 60): ctx.rectangle(0, k, W, 2); ctx.set_source_rgba(.4, .6, 1, .07); ctx.fill()
    rise = lean = lift = 0.0; mood = 'smile'; kx = 470
    if mode == 'stand':
        q = t - t0; lean = 0.95*sprog(t, t0 + 1.2, 1.1)*(1 - sprog(t, t0 + 3.2, 1.2)); rise = sprog(t, t0 + 2.9, 1.3); mood = 'smile'
    if mode == 'block':
        mood = 'effort'; lean = 0.05*max(0, math.sin((t - t0)*5)); kx = 400
    if mode == 'seat': kx = 470
    gg = geom(rise, lean, lift); c = com(gg)
    cx, cy = world(c, kx); over = 40 <= c[0] <= 190
    ctx.rectangle(60, FL + 2, 960, 8); ctx.set_source_rgba(.5, .7, 1, .5); ctx.fill()
    ctx.push_group(); chair(ctx, kx); ctx.pop_group_to_source(); ctx.paint_with_alpha(.65)
    ctx.push_group(); person(ctx, kx, FL, S, t, BOY, rise=rise, lean=lean, mood=mood, shadow=False); ctx.pop_group_to_source(); ctx.paint_with_alpha(.72)
    if mode == 'block':
        ctx.push_group(); person(ctx, kx + FX - KX, FL, S, t, GIRL, rise=1.0, flip=True, point=world(gg['fh'], kx), shadow=False); ctx.pop_group_to_source(); ctx.paint_with_alpha(.72)
        ring(ctx, *world(gg['fh'], kx), t, 1, '#ff5a4a')
    pf = 1.0 if mode != 'com' else 0.0
    if pf:                                          # foot zone
        x0, x1 = world((36, 0), kx)[0], world((236, 0), kx)[0]
        rrect(ctx, x0, FL - 4, x1 - x0, 26, 13); ctx.set_source_rgba(*hexc('#3fe08a')); ctx.fill()
        ctx.rectangle(x0, FL - 560, x1 - x0, 556); lg = cairo.LinearGradient(0, FL - 560, 0, FL); lg.add_color_stop_rgba(0, .25, .9, .55, 0); lg.add_color_stop_rgba(1, .25, .9, .55, .30); ctx.set_source(lg); ctx.fill()
        col = '#3fe08a' if over else '#ff5a4a'
        ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(10); ctx.set_dash([24, 18], -t*60); ctx.move_to(cx, cy); ctx.line_to(cx, FL - 6); ctx.stroke(); ctx.set_dash([])
        ctx.move_to(cx - 24, FL - 34); ctx.line_to(cx + 24, FL - 34); ctx.line_to(cx, FL); ctx.close_path(); ctx.fill()
    p = back(prog(t, t0 + .5, .4)) if mode == 'com' else 1.0
    if p > 0:
        pu = p*(1 + .08*math.sin(t*7)); q = cairo.RadialGradient(cx, cy, 5, cx, cy, 120*pu); q.add_color_stop_rgba(0, 1, .85, .2, .9); q.add_color_stop_rgba(1, 1, .7, .1, 0); ctx.set_source(q); ctx.arc(cx, cy, 120*pu, 0, 2*math.pi); ctx.fill()
        ball(ctx, cx, cy, 42*pu, '#fff6c0', '#ff9a1a'); ctx.arc(cx, cy, 42*pu, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(6); ctx.stroke()
    if mode == 'com':
        line_tag(ctx, 'ഭാരത്തിന്റെ കേന്ദ്രം', 800, 960, cx + 48, cy - 6, prog(t, t0 + 1.6, .35))
    if mode == 'seat':
        tag(ctx, 250, 1380, 'കസേര', prog(t, t0 + .6, .3), col='#ff8a7a', size=44)
        tag(ctx, 800, 1380, 'കാൽ', prog(t, t0 + 1.6, .3), col='#3fe08a', size=44)
        cross(ctx, 860, 800, prog(t, t0 + 2.4, .35))
    if mode == 'stand':
        if lean > .35 and rise < .3 or 0: tag(ctx, 765, 1545, 'ഭാരം കാലിന് മുകളിൽ', 1, col='#3fe08a', size=36)
        T.check(ctx, 860, 640, prog(t, t0 + 4.2, .35))
    if mode == 'block':
        tag(ctx, 250, 560, 'കുടുങ്ങി!', prog(t, t0 + 1.6, .3), col='#ffffff', bg='#c0392b', size=50)

# ------------------------------------------------------------------ beats
O, G, B, R, Y = M.COL_O, M.COL_G, M.COL_B, M.COL_R, M.COL_Y
BEATS = [
 dict(id='h1', sc='hook', ml='ഒറ്റ വിരൽ മതി! നിങ്ങൾക്ക് കസേരയിൽ നിന്ന് എഴുന്നേൽക്കാൻ പറ്റില്ല!', l1='ഒറ്റ വിരൽ മതി!', l2='എഴുന്നേൽക്കാൻ പറ്റില്ല!', col=O),
 dict(id='h2', sc='call', ml='വിശ്വാസം വരുന്നില്ലേ? ഒരാളെ കൂടെ വിളിക്കൂ!', l1='വിശ്വാസം വരുന്നില്ലേ?', l2='ഒരാളെ കൂടെ വിളിക്കൂ!', col=G),
 dict(id='s1', sc='sit', ml='സ്റ്റെപ്പ് ഒന്ന്. കസേരയിൽ ചാരി, നിവർന്ന് ഇരിക്കൂ. കൈകൾ മടിയിൽ വയ്ക്കൂ.', l1='കസേരയിൽ ചാരി ഇരിക്കൂ', l2='കൈകൾ മടിയിൽ വയ്ക്കൂ', col=G, badge='സ്റ്റെപ്പ് 1'),
 dict(id='s2', sc='touch', ml='സ്റ്റെപ്പ് രണ്ട്. കൂടെയുള്ള ആൾ, ഒരു വിരൽ നെറ്റിയിൽ വയ്ക്കണം.', l1='കൂടെയുള്ള ആൾ', l2='ഒരു വിരൽ നെറ്റിയിൽ!', col=O, badge='സ്റ്റെപ്പ് 2'),
 dict(id='s2b', sc='close', ml='തള്ളരുത്! തല മുന്നോട്ട് വരാതെ നോക്കിയാൽ മതി.', l1='തള്ളരുത്!', l2='തല മുന്നോട്ട് വരരുത്', col=R),
 dict(id='s3', sc='ready', ml='സ്റ്റെപ്പ് മൂന്ന്. കൈ കുത്താതെ എഴുന്നേൽക്കൂ! പത്ത് സെക്കൻഡ്, തുടങ്ങാം!', l1='കൈ കുത്താതെ എഴുന്നേൽക്കൂ!', l2='10 സെക്കൻഡ്, തുടങ്ങാം!', col=Y, cd=True, badge='സ്റ്റെപ്പ് 3'),
 dict(id='c1', sc='try', at=0.3, ml='ശ്രമിക്കൂ! കൂടുതൽ ശക്തിയിൽ ശ്രമിക്കൂ!', l1='ശ്രമിക്കൂ!', l2='കൂടുതൽ ശക്തിയിൽ!', col=R),
 dict(id='c2', sc='tryc', at=4.6, ml='പറ്റുന്നുണ്ടോ? അഞ്ച് സെക്കൻഡ് കൂടി!', l1='പറ്റുന്നുണ്ടോ?', l2='5 സെക്കൻഡ് കൂടി!', col=O),
 dict(id='r1', sc='fail', at=10.0, ml='പറ്റുന്നില്ല, അല്ലേ? ഒറ്റ വിരൽ നിങ്ങളെ തോൽപ്പിച്ചു!', l1='പറ്റുന്നില്ല, അല്ലേ?', l2='ഒറ്റ വിരൽ തോൽപ്പിച്ചു!', col=G),
 dict(id='n1', sc='com', ml='രഹസ്യം, വിരലിന്റെ ശക്തിയല്ല. ശരീരഭാരത്തിന്റെ കേന്ദ്രമാണ്!', l1='രഹസ്യം വിരലിന്റെ ശക്തിയല്ല', l2='ശരീരഭാരത്തിന്റെ കേന്ദ്രം!', col=Y),
 dict(id='n2', sc='seat', ml='ഇരിക്കുമ്പോൾ, ആ കേന്ദ്രം കസേരയുടെ മുകളിലാണ്. കാലിന്റെ മുകളിലല്ല.', l1='കേന്ദ്രം കസേരയുടെ മുകളിൽ', l2='കാലിന്റെ മുകളിലല്ല!', col=R),
 dict(id='n3', sc='stand', ml='എഴുന്നേൽക്കാൻ, തല മുന്നോട്ട് ആഞ്ഞ്, ഭാരം കാലിന്റെ മുകളിൽ എത്തിക്കണം.', l1='തല മുന്നോട്ട് ആഞ്ഞാൽ', l2='ഭാരം കാലിന്റെ മുകളിൽ!', col=G),
 dict(id='n4', sc='block', ml='വിരൽ തല തടഞ്ഞാൽ, ഭാരം കസേരയിൽ തന്നെ കുടുങ്ങും!', l1='വിരൽ തല തടഞ്ഞാൽ', l2='ഭാരം കസേരയിൽ കുടുങ്ങും!', col=O),
 dict(id='n5', sc='name', ml='ഇതാണ്, ഗുരുത്വകേന്ദ്രത്തിന്റെ രഹസ്യം!', l1='ഇതാണ്', l2='ഗുരുത്വകേന്ദ്രത്തിന്റെ രഹസ്യം!', col=Y, post=0.5),
 dict(id='e1', sc='end1', ml='നിങ്ങൾക്ക് പറ്റിയോ? കമന്റിൽ പറയൂ!', l1='നിങ്ങൾക്ക് പറ്റിയോ?', l2='കമന്റിൽ പറയൂ!', col=G),
 dict(id='e2', sc='share', ml='ശക്തിമാനാണെന്ന് കരുതുന്ന കൂട്ടുകാരന് അയക്കൂ!', l1='ശക്തിമാനാണെന്ന് കരുതുന്ന', l2='കൂട്ടുകാരന് അയക്കൂ!', col=O),
 dict(id='e3', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', l1='കൂടുതൽ രഹസ്യങ്ങൾക്ക്', l2='ഫോളോ ചെയ്യൂ!', col=Y, post=0.9),
]

def strain(t, t0):
    """small lift-and-drop attempts"""
    k = ((t - t0)*0.9) % 1; return 16*math.sin(math.pi*min(1, k/0.6)) if k < .6 else 0

def draw_factory(tl):
    cd0 = tl.cd0
    def draw(ctx, t):
        i = 0
        for j, b in enumerate(tl.beats):
            if t >= b['t0'] - 0.12: i = j
        b = tl.beats[i]; t0, t1 = b['t0'], b['t1']; sc = b['sc']
        z = 1.0 + 0.07*(1 - sprog(t, t0 - 0.12, 0.35)) + 0.025*prog(t, t0, max(1, t1 - t0 + 0.5))
        ctx.save(); ctx.translate(W/2, H*0.45); ctx.scale(z, z); ctx.translate(-W/2, -H*0.45)
        def rm(blur=False): ctx.set_source_surface(blur2() if blur else room2()); ctx.paint(); T.vignette(ctx, 0.3)
        def closeup(zc, px, py): ctx.translate(W/2, 920); ctx.scale(zc, zc); ctx.translate(-px, -py)
        if sc == 'hook':
            rm(); p = duo(ctx, t, dict(mood='effort', lift=strain(t, 0), jig=1), dict(mood='smile')); ring(ctx, *p, t)
            for k, (qx, qy) in enumerate(((150, 470), (960, 540))): otext(ctx, '?', qx, qy + 14*math.sin(t*4 + k), 150, '#ffd23f', alpha=prog(t, t0 + .4 + k*.2, .2))
        elif sc == 'call':
            rm(); q = sprog(t, t0 + 0.7, 1.2)
            duo(ctx, t, dict(mood='smile' if q > .5 else 'wow'), dict(x=lerp(1400, FX, q), mood='smile', walk=1 - q if q < 1 else 0), touch=False)
            T.sparkles(ctx, t, n=8, ymin=450, ymax=700)
        elif sc == 'sit':
            rm(); duo(ctx, t, dict(mood='smile'))
            g = geom(); badge(ctx, 780, 520, b['badge'], prog(t, t0 + .2, .35))
            line_tag(ctx, 'നിവർന്ന് ഇരിക്കൂ', 800, 720, *world((-70, -470)), prog(t, t0 + 1.2, .35))
            line_tag(ctx, 'കൈ മടിയിൽ', 820, 960, *world((60, -350)), prog(t, t0 + 2.9, .35), '#8affc0')
            line_tag(ctx, 'കാൽ തറയിൽ', 830, 1230, *world((150, -50)), prog(t, t0 + 3.7, .35), '#ffffff')
        elif sc == 'touch':
            rm(); q = sprog(t, t0 + 1.2, .8); g = geom(); f = world(g['fh'])
            chair(ctx); person(ctx, KX, FL, S, t, BOY)
            person(ctx, FX, FL, S, t, GIRL, rise=1.0, flip=True, point=(lerp(f[0] + 110, f[0], q), lerp(f[1] + 190, f[1], q)))
            if q > .95: ring(ctx, *f, t)
            badge(ctx, 270, 500, b['badge'], prog(t, t0 + .2, .35), col='#e2362c')
        elif sc in ('close', 'tryc'):
            g = geom(); f = world(g['fh']); ctx.save(); closeup(1.75, f[0] + 10, f[1] + 60); ctx.set_source_surface(blur2()); ctx.paint()
            tr = sc == 'tryc'
            p = duo(ctx, t, dict(mood='effort' if tr else 'smile', jig=1 if tr else 0, lift=strain(t, t0)*.4 if tr else 0), dict(mood='smile')); ring(ctx, *p, t, 1 if tr else prog(t, t0 + .3, .3)); ctx.restore()
            if sc == 'close': cross(ctx, 190, 540, prog(t, t0 + .25, .3), 72); tag(ctx, 700, 1300, 'തൊട്ടാൽ മതി', prog(t, t0 + 1.2, .3), col='#ffd23f', size=50)
        elif sc == 'ready':
            rm(); p = duo(ctx, t, dict(mood='smile'), dict(mood='smile')); ring(ctx, *p, t)
            badge(ctx, 220, 500, b['badge'], prog(t, t0 + .2, .35), col='#e2362c')
            a = back(prog(t, t0 + 2.6, .4))
            if a > .12: T.countdown(ctx, 482, 556, 78*a, t, t)
        elif sc == 'try':
            rm(); p = duo(ctx, t, dict(mood='effort', lift=strain(t, t0), jig=1), dict(mood='smile')); ring(ctx, *p, t)
            q = .5 + .5*math.sin(t*7); hx, hy = world((-110, -300))
            ctx.save(); ctx.translate(165, 1000 - 30*q); ctx.set_source_rgba(*hexc('#ff4a3c')); ctx.move_to(-22, 90); ctx.line_to(22, 90); ctx.line_to(22, 0); ctx.line_to(56, 0); ctx.line_to(0, -76); ctx.line_to(-56, 0); ctx.line_to(-22, 0); ctx.close_path(); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(6); ctx.stroke(); ctx.restore()
        elif sc == 'fail':
            rm(); p = duo(ctx, t, dict(mood='wow'), dict(mood='smile')); ring(ctx, *p, t); cross(ctx, 200, 560, prog(t, t0 + .5, .35))
            T.sparkles(ctx, t, n=10, ymin=450, ymax=900)
        elif sc in ('com', 'seat', 'stand', 'block'): xscene(ctx, t, t0, t1, sc)
        elif sc == 'name':
            ctx.set_source_rgba(*hexc('#12103a')); ctx.paint(); ctx.save(); ctx.translate(540, 900); ctx.rotate(t*.2)
            for k in range(16): ctx.move_to(0, 0); ctx.arc(0, 0, 1600, k*math.pi/8, (k + .5)*math.pi/8); ctx.close_path(); ctx.set_source_rgba(.35, .3, .9, .18); ctx.fill()
            ctx.restore()
            a = max(.01, back(prog(t, t0, .4))); ctx.save(); ctx.translate(540, 660); ctx.scale(a, a); q = cairo.RadialGradient(0, 0, 5, 0, 0, 230); q.add_color_stop_rgba(0, 1, .85, .2, .8); q.add_color_stop_rgba(1, 1, .7, .1, 0); ctx.set_source(q); ctx.arc(0, 0, 230, 0, 2*math.pi); ctx.fill(); ball(ctx, 0, 0, 92, '#fff6c0', '#ff9a1a')
            ctx.set_source_rgba(*hexc('#3fe08a')); ctx.set_line_width(13); ctx.set_dash([26, 18], -t*70); ctx.move_to(0, 92); ctx.line_to(0, 212); ctx.stroke(); ctx.set_dash([]); ctx.move_to(-30, 200); ctx.line_to(30, 200); ctx.line_to(0, 244); ctx.close_path(); ctx.fill(); ctx.restore()
            p = back(prog(t, t0 + .5, .4))
            if p > .01:
                ctx.save(); ctx.translate(540, 1060); ctx.scale(p, p); otext(ctx, 'ഗുരുത്വകേന്ദ്രം', 0, 0, 140, '#ffd23f', lw=18)
                ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(42); s_ = 'Centre of Gravity'; e = ctx.text_extents(s_); ctx.move_to(-e[2]/2 - e[0], 90); ctx.set_source_rgba(.8, .8, 1, .85); ctx.show_text(s_); ctx.restore()
            tag(ctx, 540, 1290, 'ഭാരം കാലിന് മുകളിൽ വരണം!', prog(t, t0 + 1.2, .3), bg='#2a2a6a', size=44)
            T.sparkles(ctx, t, n=16, ymin=450, ymax=1350)
        elif sc == 'end1':
            rm(); ctx.save(); ctx.translate(0, -60); duo(ctx, t, dict(mood='effort', lift=strain(t, t0), jig=1), dict(mood='smile')); ctx.restore()
            M.comment_box(ctx, 1230, ['പ', 'പറ്റി', 'പറ്റിയി', 'പറ്റിയില്ല', 'പറ്റിയില്ല!'], t, t0)
        elif sc == 'share':
            rm(); person(ctx, KX - 110, FL, S, t, BOY, rise=1.0, mood='wow'); person(ctx, FX + 30, FL, S, t, GIRL, rise=1.0, flip=True, mood='smile')
            for k, x in enumerate((150, 930)): otext(ctx, 'ഹ ഹ', x, 520 + 10*math.sin(t*6 + k), 84, '#ffd23f', alpha=prog(t, t0 + .3 + .2*k, .2))
        elif sc == 'follow':
            ctx.set_source(grad(0, H, '#1a1440', '#3a1a5a')); ctx.paint(); T.sparkles(ctx, t, n=18, ymin=420, ymax=1400, col=(.9, .8, 1))
            T.brain(ctx, 540, 640 + 10*math.sin(t*3), .8, t); T.follow_btn(ctx, 540, 960, t, following=(t - t0) > 2.4); T.hand_tap(ctx, 540, 960, t, t0 + 1.8)
            otext(ctx, 'ദിവസവും പുതിയ ട്രിക്കുകൾ', 540, 1190, 60, '#ffd23f', alpha=prog(t, t0 + .5, .3))
        if sc in ('try', 'tryc') or (sc == 'fail' and 0): T.countdown(ctx, *((482, 556, 78) if sc == 'try' else (170, 540, 100)), t, cd0)
        ctx.restore()
        fl = 1 - prog(t, t0 - .12, .12)
        if 0 < fl < 1 and i: ctx.set_source_rgba(1, 1, 1, .22*fl); ctx.paint()
        g = cairo.LinearGradient(0, 0, 0, 420); g.add_color_stop_rgba(0, 0, 0, 0, .55); g.add_color_stop_rgba(1, 0, 0, 0, 0); ctx.set_source(g); ctx.rectangle(0, 0, W, 420); ctx.fill()
        cap2(ctx, b['l1'], b['l2'], b['col'], t, t0, t1)
    return draw

def sfx_list(tl):
    s = []; cd0 = tl.cd0
    for i, b in enumerate(tl.beats):
        a = b['t0']
        if i: s.append((a - .12, 'whoosh', .5))
        if b.get('badge') or b['sc'] in ('hook', 'com', 'name'): s.append((a + .3, 'pop', .6))
        if b['sc'] == 'sit': s += [(a + x, 'pop', .4) for x in (1.2, 2.9, 3.7)]
        if b['sc'] == 'stand': s.append((a + 4.2, 'right', .5))
        if b['sc'] == 'end1': s += [(a + .35 + k*.28, 'tick', .25) for k in range(5)]
        if b['sc'] == 'follow': s.append((a + 2.4, 'pop', .6))
    s += [(cd0 + k, 'tick', .22 if k < 7 else .4) for k in range(int(CD))] + [(cd0 + CD, 'right', .5)]
    return s

if __name__ == '__main__':
    tl = T.TL(BEATS, gap=0.17); total = tl.end + .3; draw = draw_factory(tl)
    print('TOTAL', round(total, 1), 'cd0', round(tl.cd0, 1))
    for b in tl.beats: print(b['id'], round(b['t0'], 1), round(b['t1'], 1))
    c0, c1 = com(geom()), com(geom(lean=.95)); print('COM x seated', round(c0[0]), 'leaning', round(c1[0]), 'feet 40..190'); assert c0[0] < 20 and 40 <= c1[0] <= 190
    if 'stills' in sys.argv:
        from PIL import Image
        ims = []
        for b in tl.beats:
            for tt in (lerp(b['t0'], b['t1'], .45), b['t1'] - .05):
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); draw(cairo.Context(surf), tt); surf.flush()
                ims.append(Image.frombuffer('RGBA', (W, H), bytes(surf.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB'))
        for n in range(0, len(ims), 12):
            sh = Image.new('RGB', (6*400, 2*711))
            for k, im in enumerate(ims[n:n + 12]): sh.paste(im.resize((400, 711)), (k % 6*400, k//6*711))
            sh.save(f'{OUT}/sheet{n//12}.png')
    elif 'render' in sys.argv:
        aud = f'{OUT}/{NAME}.wav'; T.build_mix(aud, tl, sfx_list(tl), total); wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
