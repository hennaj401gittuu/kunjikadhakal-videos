"""9:16 WHICH DOOR Short (Kandupidi): Detective Arjun must pick 1 of 4 doors.
1 roaring fire, 2 hungry crocodile pool, 3 dark room of king cobras, 4 angry tusker in musth chained (3 m unbreakable
chain) to the centre pillar of a 40 m hall, exit path along the wall.  SAFE = door 4 (max reach ~10 m < 20 m to the wall).
Scenes: corridor with 4 numbered doors + Arjun (detective/chars.py), full-frame rooms, side-view hall with chain,
top-down plan with reach circle, red timer bar + 5 s clock, reveal walk, comment box + Follow.
Clear female narrator (pz.NARR) + light suspense bed (tryit_short.build_mix: bed high-passed, -20 dB under voice, ducked).
python3 door_tusker.py stills | render"""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/tryit'); sys.path.insert(0, '/home/claude/detective'); sys.path.insert(0, '/home/claude/ml')
import wd
wd.W, wd.H = 1080, 1920
from wd import text, text_w
from pz import Timeline, NARR, clamp, prog, sprog, back, hexc, rrect, lerp, smooth, SR, A
import tryit_short as T
from chars import human, ARJUN
import numpy as np
W, H = 1080, 1920
OUT = '/home/claude/pz/outs'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Which_Door_Is_Safe_Tusker_Mini'
THINK = 5.0
otext = T.otext

# ------------------------------------------------------------------ the riddle (checked before rendering)
HALL, CHAIN, MAX_REACH = 40.0, 3.0, 10.0   # metres; reach = chain 3 + hind leg->trunk tip of a big tusker (~6.5 m) < 10
DOORS = {1: ('fire', True), 2: ('crocodiles', True), 3: ('king cobras', True), 4: ('chained tusker', None)}
def verify():
    path_dist = HALL/2 - 0.8                  # path hugs the wall, 0.8 m from it
    safe4 = MAX_REACH < path_dist
    safe = [k for k, (n, deadly) in DOORS.items() if (not deadly) and (deadly is not None or safe4)]
    assert safe == [4], safe
    print('SAFE DOOR:', safe, 'reach', MAX_REACH, 'path', path_dist)
    return 4

# ------------------------------------------------------------------ beats (Malayalam voice / English caption)
BEATS = [
 dict(id='h1', sc='hook', ml='ഏതു വാതിലാണ് സുരക്ഷിതം? മിക്കവരും തെറ്റിക്കും!', en='Which door is *SAFE?* *99%* get it WRONG!'),
 dict(id='i1', sc='trap', ml='അർജുൻ ഒരു കോട്ടയിൽ കുടുങ്ങി. ഒരു വാതിൽ മാത്രം തുറക്കാം.', en='Arjun is *TRAPPED.* He can open only *ONE* door.'),
 dict(id='d1', sc='fire', ml='ഒന്ന്. ആളിക്കത്തുന്ന തീ.', en='Door 1: *ROARING FIRE*'),
 dict(id='d2', sc='crocs', ml='രണ്ട്. ഒരു മാസം പട്ടിണി കിടന്ന മുതലകളുടെ കുളം.', en='Door 2: crocodiles *STARVING* for a month'),
 dict(id='d3', sc='cobras', ml='മൂന്ന്. ഇരുട്ടിൽ, അൻപതു രാജവെമ്പാലകൾ.', en='Door 3: *50 KING COBRAS* in the dark'),
 dict(id='d4', sc='tusker', ml='നാല്. മദപ്പാടുള്ള ഒരു കൊമ്പനാന!', en='Door 4: an *ANGRY TUSKER* in musth!'),
 dict(id='d5', sc='hall', ml='നാൽപ്പതു മീറ്റർ ഹാളിന്റെ നടുവിലെ തൂണിൽ, മൂന്നു മീറ്റർ ചങ്ങലയിൽ കെട്ടിയിട്ടുണ്ട്.', en='Chained to the *CENTRE* pillar of a *40 m* hall, *3 m* chain'),
 dict(id='d6', sc='plan', ml='ചങ്ങല പൊട്ടില്ല. പുറത്തേക്കുള്ള വഴി, ചുമരിനോടു ചേർന്ന്.', en='The chain *CAN\'T BREAK.* The exit path runs along the *WALL.*'),
 dict(id='q', sc='question', pre=0.3, ml='ഏതു വാതിൽ തുറക്കണം? അഞ്ചു സെക്കൻഡ്!', en='Which door should he open? *5 SECONDS!*', think=True),
 dict(id='a1', sc='answer', ml='ഉത്തരം, നാലാം വാതിൽ!', en='The answer is *DOOR 4!*'),
 dict(id='a2', sc='reach', ml='ചങ്ങലയും ആനയുടെ നീളവും ചേർത്താലും, പത്തു മീറ്റർ വരെയേ എത്തൂ.', en='Chain + tusker: it can reach only about *10 m*'),
 dict(id='a3', sc='walk', ml='വഴി, ഇരുപതു മീറ്റർ അകലെ. അർജുൻ സുരക്ഷിതൻ!', en='The wall path is *20 m* away. Arjun is *SAFE!*'),
 dict(id='e1', sc='end', ml='നിങ്ങൾ ശരിയാക്കിയോ? കമന്റിൽ പറയൂ!', en='Did you get it *RIGHT?* Comment below!'),
 dict(id='e2', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', en='Follow for more *MYSTERIES!*', post=1.0),
]

def P(ctx, col, a=1.0): ctx.set_source_rgba(*hexc(col, a))
def lg(y0, y1, c0, c1, x0=0, x1=0):
    g = cairo.LinearGradient(x0, y0, x1, y1); g.add_color_stop_rgba(0, *hexc(c0)); g.add_color_stop_rgba(1, *hexc(c1)); return g
def glow(ctx, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 1, x, y, r); g.add_color_stop_rgba(0, *hexc(col, a)); g.add_color_stop_rgba(1, *hexc(col, 0))
    ctx.set_source(g); ctx.paint()
def ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2*math.pi); ctx.restore()
def stroke(ctx, col, w, a=1.0): P(ctx, col, a); ctx.set_line_width(w); ctx.stroke()
def fs(ctx, col, w=4, oc='#140e0c', a=1.0): P(ctx, col, a); ctx.fill_preserve(); P(ctx, oc, 0.85*a); ctx.set_line_width(w); ctx.stroke()

def caption(ctx, s, t, t0, t1, y=230, size=64, maxw=960):
    """outlined top caption, *word* = yellow, words revealed while spoken"""
    words = [(w_.replace('*', ''), '*' in w_) for w_ in s.split()]
    ctx.select_font_face('Poppins ExtraBold', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    sp = ctx.text_extents(' ')[4]; lines, cur, cw = [], [], 0
    for wd_, hl in words:
        ww = ctx.text_extents(wd_)[4]
        if cur and cw + sp + ww > maxw: lines.append(cur); cur, cw = [], 0
        cur.append((wd_, hl, ww)); cw += (sp if cw else 0) + ww
    if cur: lines.append(cur)
    n = len(words); dur = max(0.5, (t1 - t0)*0.85); i = 0
    y0 = y - (len(lines) - 1)*size*0.55 + 20
    for li, line in enumerate(lines):
        tw = sum(w for _, _, w in line) + sp*(len(line) - 1); x = W/2 - tw/2; yy = y0 + li*size*1.18
        for wd_, hl, ww in line:
            rev = clamp((t - t0 - dur*i/n)/0.12)
            ctx.save(); sc = 0.85 + 0.15*back(rev) if rev < 1 else 1.0
            ctx.translate(x + ww/2, yy - size*0.35); ctx.scale(sc, sc); ctx.translate(-(x + ww/2), -(yy - size*0.35))
            otext(ctx, wd_, x, yy, size, '#ffd23f' if hl else '#ffffff', lw=14, align='l', alpha=0.25 + 0.75*rev)
            ctx.restore(); x += ww + sp; i += 1

def top_shade(ctx):
    g = cairo.LinearGradient(0, 0, 0, 470); g.add_color_stop_rgba(0, 0.02, 0.02, 0.06, 0.85); g.add_color_stop_rgba(1, 0.02, 0.02, 0.06, 0)
    ctx.set_source(g); ctx.rectangle(0, 0, W, 470); ctx.fill()

def cnum(ctx, x, y, n, r=40, col='#ffffff', tcol='#111111', p=1.0):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); s = back(p); ctx.scale(s, s)
    ctx.arc(0, 4, r, 0, 2*math.pi); P(ctx, '#000000', 0.35); ctx.fill()
    ctx.arc(0, 0, r, 0, 2*math.pi); P(ctx, col); ctx.fill_preserve(); P(ctx, '#111111'); ctx.set_line_width(5); ctx.stroke()
    text(ctx, str(n), 0, r*0.42, r*1.2, tcol); ctx.restore()

def label(ctx, x, y, s, p=1.0, bg='#e8283c', size=46, fg='#ffffff'):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    w = text_w(ctx, s, size) + 70; h = size*1.7
    rrect(ctx, -w/2, -h/2 + 7, w, h, h/2); P(ctx, '#000000', 0.35); ctx.fill()
    rrect(ctx, -w/2, -h/2, w, h, h/2); P(ctx, bg); ctx.fill_preserve(); P(ctx, '#ffffff', 0.9); ctx.set_line_width(4); ctx.stroke()
    text(ctx, s, 0, size*0.36, size, fg); ctx.restore()

def bigx(ctx, x, y, p, r=80):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); s = back(p); ctx.scale(s, s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for col, w in (('#ffffff', 44), ('#e8283c', 30)):
        ctx.move_to(-r, -r); ctx.line_to(r, r); ctx.move_to(r, -r); ctx.line_to(-r, r); stroke(ctx, col, w)
    ctx.restore()

def tick_mark(ctx, x, y, p, r=70):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); s = back(p); ctx.scale(s, s)
    ctx.arc(0, 0, r, 0, 2*math.pi); P(ctx, '#2fbf5a'); ctx.fill_preserve(); stroke(ctx, '#ffffff', 6)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(-r*0.45, 0); ctx.line_to(-r*0.1, r*0.35); ctx.line_to(r*0.5, -r*0.35); stroke(ctx, '#ffffff', 16)
    ctx.restore()

# ------------------------------------------------------------------ fort corridor with 4 doors
DX = [150, 410, 670, 930]; DW, DT, DH = 200, 560, 420; FLOOR = 1000
def torch(ctx, x, y, t, s=1.0):
    glow(ctx, x, y - 40*s, 260*s, '#ffb347', 0.22 + 0.04*math.sin(t*11 + x))
    ctx.move_to(x - 10*s, y); ctx.line_to(x + 10*s, y); ctx.line_to(x + 6*s, y + 70*s); ctx.line_to(x - 6*s, y + 70*s); ctx.close_path(); fs(ctx, '#5a3a22', 3)
    flame(ctx, x, y, 0.42*s, t, x)

def flame(ctx, x, y, s, t, ph=0.0):
    f = 1 + 0.12*math.sin(t*13 + ph) + 0.05*math.sin(t*23 + ph*2)
    ctx.save(); ctx.translate(x, y); ctx.scale(s*f, s/f)
    for col, k in (('#e8401c', 1.0), ('#ff9a1e', 0.72), ('#ffe27a', 0.42)):
        sw = 8*math.sin(t*9 + ph)*k
        ctx.move_to(sw, -130*k); ctx.curve_to(62*k, -50*k, 52*k, 20*k, 0, 24*k); ctx.curve_to(-52*k, 20*k, -62*k, -50*k, sw, -130*k); P(ctx, col); ctx.fill()
    ctx.restore()

def stone_wall(ctx, y0, y1, base='#3a3550', line='#2a2640', bw=150, bh=70, seed=0):
    ctx.rectangle(0, y0, W, y1 - y0); ctx.set_source(lg(y0, y1, base, '#24203a')); ctx.fill()
    P(ctx, line, 0.9); ctx.set_line_width(3)
    r = 0
    for yy in range(int(y0), int(y1), bh):
        ctx.move_to(0, yy); ctx.line_to(W, yy); ctx.stroke()
        off = (bw/2) if r % 2 else 0
        for xx in np.arange(-off, W, bw):
            ctx.move_to(xx, yy); ctx.line_to(xx, min(yy + bh, y1)); ctx.stroke()
        r += 1

def door(ctx, i, t, state='closed', p=1.0, icon=None):
    x = DX[i]; x0, y0 = x - DW/2, DT
    ctx.rectangle(x0 - 16, y0 - 16, DW + 32, DH + 16); P(ctx, '#2a1c14'); ctx.fill()
    ctx.move_to(x0 - 16, y0 - 16); ctx.curve_to(x0 - 16, y0 - 110, x0 + DW + 16, y0 - 110, x0 + DW + 16, y0 - 16); ctx.close_path(); P(ctx, '#2a1c14'); ctx.fill()
    if state in ('open', 'safe'):
        col = '#bff5c8' if state == 'safe' else '#fff2c8'
        ctx.rectangle(x0, y0, DW, DH); ctx.set_source(lg(y0, y0 + DH, col, '#ffd27a' if state != 'safe' else '#5fe08a')); ctx.fill()
        ctx.move_to(x0, y0); ctx.line_to(x0 - 70*p, y0 + 26*p); ctx.line_to(x0 - 70*p, y0 + DH - 20*p); ctx.line_to(x0, y0 + DH); ctx.close_path(); fs(ctx, '#7a4a2a', 4)
        if state == 'safe': glow(ctx, x, y0 + DH*0.6, 360, '#5fe08a', 0.35*p)
    else:
        ctx.rectangle(x0, y0, DW, DH); ctx.set_source(lg(0, 0, '#8a5634', '#6a3e24', x0, x0 + DW)); ctx.fill_preserve(); P(ctx, '#1a100a'); ctx.set_line_width(5); ctx.stroke()
        P(ctx, '#000000', 0.22); ctx.set_line_width(3)
        for k in range(1, 4): ctx.move_to(x0 + k*DW/4, y0); ctx.line_to(x0 + k*DW/4, y0 + DH); ctx.stroke()
        for yy in (y0 + 70, y0 + DH - 80):
            ctx.rectangle(x0 + 8, yy, DW - 16, 16); P(ctx, '#2a2a2e'); ctx.fill()
            for k in range(4): ctx.arc(x0 + 22 + k*(DW - 44)/3, yy + 8, 5, 0, 2*math.pi); P(ctx, '#8a8a90'); ctx.fill()
        ctx.arc(x0 + DW - 32, y0 + DH/2 + 20, 12, 0, 2*math.pi); fs(ctx, '#e0b040', 3)
    if icon: label(ctx, x, y0 + DH - 70, icon, 1.0, bg='#141826', size=27)
    cnum(ctx, x, y0 - 120, i + 1, r=42)
    if state == 'wrong': bigx(ctx, x, y0 + DH/2, p, r=70)

def corridor(ctx, t, states=('closed',)*4, ps=(1,)*4, icons=None):
    ctx.set_source(lg(0, H, '#141228', '#07060e')); ctx.paint()
    stone_wall(ctx, 300, FLOOR)
    for x in (280, 540, 800): torch(ctx, x, 470, t, 0.8)
    ctx.rectangle(0, FLOOR, W, H - FLOOR); ctx.set_source(lg(FLOOR, H, '#2a221c', '#0e0b09')); ctx.fill()
    P(ctx, '#ffffff', 0.05); ctx.set_line_width(3)
    for k in range(-12, 13): ctx.move_to(540 + k*45, FLOOR); ctx.line_to(540 + k*220, H); ctx.stroke()
    for k, yy in enumerate((1060, 1150, 1270, 1430, 1640)): ctx.move_to(0, yy); ctx.line_to(W, yy); ctx.stroke()
    for i in range(4): door(ctx, i, t, states[i], ps[i], icons[i] if icons else None)
    for (cx, col, ph) in ((0, '#ff2d55', 0), (W, '#2d6bff', math.pi)):
        glow(ctx, cx, 760, 520, col, 0.16 + 0.08*math.sin(t*4 + ph))

def arjun(ctx, x, y, s, t, **pose):
    pose.setdefault('expr', 'neutral'); human(ctx, x, y, s, ARJUN, pose, t)

# ------------------------------------------------------------------ rooms
def frame(ctx, n):
    """door-frame vignette + circled room number"""
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ctx.rectangle(0, 0, W, H); rrect(ctx, 40, 330, W - 80, 1200, 30)
    P(ctx, '#1d130d'); ctx.fill(); ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    rrect(ctx, 40, 330, W - 80, 1200, 30); stroke(ctx, '#6a4426', 14)
    cnum(ctx, 120, 410, n, r=52)

def room_fire(ctx, t):
    ctx.set_source(lg(330, 1530, '#3a140c', '#120604')); ctx.paint()
    stone_wall(ctx, 330, 1020, base='#4a1e14', line='#2e100a', bw=170, bh=80)
    ctx.rectangle(0, 1020, W, 520); ctx.set_source(lg(1020, 1530, '#5a1a08', '#2a0a04')); ctx.fill()
    glow(ctx, 540, 1150, 700, '#ff6a1e', 0.45 + 0.06*math.sin(t*9))
    for k in range(40):   # glowing coals
        x = (k*137) % 1040 + 20; y = 1060 + (k*71) % 440
        ell(ctx, x, y, 26, 11); P(ctx, '#ff7a1e' if k % 3 else '#ffd23f', 0.55 + 0.3*math.sin(t*6 + k)); ctx.fill()
    for row, (y, s, n) in enumerate(((1040, 0.8, 7), (1230, 1.15, 6), (1460, 1.6, 5))):
        for k in range(n):
            x = 70 + k*(940/(n - 1)) + (40 if row == 1 else 0)
            flame(ctx, x, y, s, t, k*1.7 + row)
    for k in range(26):  # embers
        ph = (t*0.6 + k*0.137) % 1.0
        x = (k*211) % 1000 + 40 + 30*math.sin(t*2 + k); y = 1450 - ph*1000
        ctx.arc(x, y, 4 + (k % 3), 0, 2*math.pi); P(ctx, '#ffd27a', 0.9*(1 - ph)); ctx.fill()

def croc(ctx, x, y, s, t, face=1, jaw=0.0):
    ctx.save(); ctx.translate(x, y + 6*math.sin(t*2 + x)); ctx.scale(s*face, s)
    ctx.move_to(-300, 0); ctx.curve_to(-180, -60, 120, -66, 200, -34); ctx.line_to(330, -26 - 60*jaw); ctx.line_to(330, -6 - 60*jaw); ctx.line_to(200, 0)
    ctx.curve_to(100, 26, -170, 26, -300, 0); ctx.set_source(lg(-60, 20, '#5a9a4a', '#2c5a28')); ctx.fill_preserve(); P(ctx, '#132a12'); ctx.set_line_width(5); ctx.stroke()
    if jaw > 0:  # lower jaw
        ctx.move_to(200, 2); ctx.line_to(330, 12); ctx.line_to(330, 30); ctx.line_to(200, 22); ctx.close_path(); fs(ctx, '#3f7a3a', 4, '#132a12')
        ctx.move_to(205, 2); ctx.line_to(325, -4 - 50*jaw); ctx.line_to(325, 10); ctx.close_path(); P(ctx, '#c0485a'); ctx.fill()
    P(ctx, '#ffffff')
    for k in range(8): ctx.move_to(212 + k*14, -4 - 40*jaw*(k/8)); ctx.line_to(219 + k*14, 10); ctx.line_to(226 + k*14, -4 - 40*jaw*(k/8)); ctx.close_path(); ctx.fill()
    for k in range(8): ctx.move_to(-190 + k*45, -42); ctx.line_to(-175 + k*45, -68); ctx.line_to(-160 + k*45, -44); P(ctx, '#244a20'); ctx.fill()
    ell(ctx, 190, -54, 20, 17); fs(ctx, '#4a8a42', 4, '#132a12')
    ctx.arc(194, -57, 9, 0, 2*math.pi); P(ctx, '#ffd23f'); ctx.fill(); ell(ctx, 194, -57, 2.5, 8); P(ctx, '#111111'); ctx.fill()
    ctx.restore()
    ell(ctx, x, y + 14*s, 300*s, 18*s); P(ctx, '#ffffff', 0.12); ctx.fill()

def room_crocs(ctx, t):
    ctx.set_source(lg(330, 1530, '#1d3036', '#0a1416')); ctx.paint()
    stone_wall(ctx, 330, 900, base='#34484c', line='#1e2e30', bw=160, bh=75)
    ctx.rectangle(0, 900, W, 640); ctx.set_source(lg(900, 1530, '#2a7a7a', '#0e3a40')); ctx.fill()
    ctx.rectangle(0, 890, W, 26); P(ctx, '#6a7a7a'); ctx.fill()
    for k in range(14):
        xx = (k*190 + t*50*(1 if k % 2 else -1)) % 1200 - 60; yy = 960 + (k*53) % 520
        ell(ctx, xx, yy, 70, 5); P(ctx, '#ffffff', 0.16); ctx.fill()
    croc(ctx, 330, 1010, 0.62, t, 1)
    croc(ctx, 760, 1170, 0.82, t, -1)
    croc(ctx, 420, 1400, 1.05, t, 1, jaw=0.5 + 0.5*abs(math.sin(t*2.2)))
    for k in range(5):  # bubbles
        ph = (t*0.8 + k*0.23) % 1; ctx.arc(850 + 40*k, 1460 - 120*ph, 7, 0, 2*math.pi); stroke(ctx, '#ffffff', 2, 0.5*(1 - ph))

def cobra(ctx, x, y, s, t, face=1, ph=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*face, s)
    pts = [(-260 + k*13, 14*math.sin(k*0.45 + t*3 + ph)) for k in range(21)]
    for w_, c in ((46, '#141008'), (36, '#5a4a2a')):
        ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.set_line_width(w_); ctx.set_line_cap(cairo.LINE_CAP_ROUND); P(ctx, c); ctx.stroke()
    P(ctx, '#d8c890', 0.5); ctx.set_line_width(4)
    for k in range(2, 20, 3): ctx.move_to(pts[k][0], pts[k][1] - 14); ctx.line_to(pts[k][0] + 4, pts[k][1] + 14); ctx.stroke()
    hx, hy = pts[-1]; sway = 10*math.sin(t*2.4 + ph)
    ctx.move_to(hx, hy); ctx.curve_to(hx + 40, hy - 40, hx + 20 + sway, hy - 120, hx + 10 + sway, hy - 170)
    ctx.set_line_width(46); P(ctx, '#141008'); ctx.stroke_preserve(); ctx.set_line_width(36); P(ctx, '#5a4a2a'); ctx.stroke()
    cx, cy = hx + 10 + sway, hy - 200
    ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 1.35); ctx.arc(0, 0, 52, 0, 2*math.pi); ctx.restore(); fs(ctx, '#6a5832', 5, '#141008')
    ctx.save(); ctx.translate(cx, cy + 8); ctx.scale(1, 1.3); ctx.arc(0, 0, 30, 0, 2*math.pi); ctx.restore(); P(ctx, '#d8c890', 0.6); ctx.fill()
    ell(ctx, cx, cy - 50, 26, 20); fs(ctx, '#6a5832', 4, '#141008')
    for ex in (-11, 11): ctx.arc(cx + ex, cy - 54, 6, 0, 2*math.pi); P(ctx, '#ff3b30'); ctx.fill()
    tg = 0.5 + 0.5*math.sin(t*14 + ph)
    ctx.move_to(cx, cy - 32); ctx.line_to(cx, cy - 10 + 14*tg); stroke(ctx, '#e8283c', 4)
    ctx.restore()

def room_cobras(ctx, t):
    ctx.set_source(lg(330, 1530, '#14160e', '#050604')); ctx.paint()
    stone_wall(ctx, 330, 980, base='#22241a', line='#14160e', bw=160, bh=75)
    ctx.rectangle(0, 980, W, 560); ctx.set_source(lg(980, 1530, '#2a2618', '#0c0a06')); ctx.fill()
    for k in range(18):  # eyes in the dark
        x = (k*173) % 980 + 50; y = 420 + (k*97) % 520; bl = 1 if (t*0.7 + k*0.31) % 1 > 0.08 else 0
        if bl:
            for ex in (-9, 9): ctx.arc(x + ex, y, 4.5, 0, 2*math.pi); P(ctx, '#ff4a3a', 0.8); ctx.fill()
    g = cairo.RadialGradient(540, 1250, 10, 540, 1250, 620); g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.32); g.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
    ctx.set_source(g); ctx.paint()
    for k, (x, y, s, f) in enumerate(((300, 1080, 0.55, 1), (790, 1100, 0.55, -1), (180, 1300, 0.8, 1), (900, 1330, 0.8, -1), (560, 1480, 1.0, 1))):
        cobra(ctx, x, y, s, t, f, k*1.3)

# ------------------------------------------------------------------ tusker
def elephant(ctx, x, y, s, t, face=-1, rage=1.0, trunk_up=0.6, strain=0.0, chain_to=None):
    """side view tusker, feet on y, facing face (-1 = left). chain_to: world (x, y) of the pillar ring."""
    sh = 6*rage*math.sin(t*17) if rage > 0.5 else 0
    ctx.save(); ctx.translate(x + sh*0.4, y); ctx.scale(s*face, s)
    G1, G2, OC = '#8d8a90', '#5d5a62', '#26242a'
    # legs (back legs darker)
    for lx, d in ((150, 1), (-70, 1), (110, 0), (-110, 0)):
        lift = (strain*18 if lx < 0 else 0)
        col = '#6a676e' if d else G1
        ctx.move_to(lx - 44, -300); ctx.line_to(lx + 44, -300); ctx.line_to(lx + 40, -lift); ctx.line_to(lx - 40, -lift); ctx.close_path()
        ctx.set_source(lg(0, 0, col, '#4a474e', lx - 44, lx + 44)); ctx.fill_preserve(); P(ctx, OC); ctx.set_line_width(5); ctx.stroke()
        for k in range(3): ell(ctx, lx - 22 + k*22, -lift - 6, 10, 7); P(ctx, '#e8e2d6'); ctx.fill()
    # tail
    ctx.move_to(240, -420); ctx.curve_to(290, -360, 280, -280, 268 + 8*math.sin(t*3), -230); stroke(ctx, OC, 10)
    # body
    ctx.move_to(-200, -470); ctx.curve_to(-120, -600, 180, -590, 250, -470); ctx.curve_to(290, -380, 250, -270, 170, -250)
    ctx.line_to(-170, -250); ctx.curve_to(-240, -280, -260, -400, -200, -470); ctx.close_path()
    ctx.set_source(lg(-600, -240, G1, G2)); ctx.fill_preserve(); P(ctx, OC); ctx.set_line_width(6); ctx.stroke()
    P(ctx, '#ffffff', 0.08); ell(ctx, 0, -520, 160, 40); ctx.fill()
    # head
    hx, hy = -230, -470
    ctx.arc(hx, hy, 120, 0, 2*math.pi); ctx.set_source(lg(hy - 120, hy + 120, '#9a97a0', G2)); ctx.fill_preserve(); P(ctx, OC); ctx.set_line_width(6); ctx.stroke()
    ctx.arc(hx - 40, hy - 100, 50, 0, 2*math.pi); ctx.arc(hx + 30, hy - 112, 50, 0, 2*math.pi); P(ctx, '#9a97a0'); ctx.fill()
    # ear
    flap = 0.12*math.sin(t*(6 if rage > 0.5 else 2))
    ctx.save(); ctx.translate(hx + 70, hy - 30); ctx.rotate(flap)
    ctx.move_to(0, -80); ctx.curve_to(120, -110, 150, 40, 90, 120); ctx.curve_to(50, 160, 0, 120, 0, 60); ctx.close_path()
    ctx.set_source(lg(-80, 140, '#8a8790', '#6a6770')); ctx.fill_preserve(); P(ctx, OC); ctx.set_line_width(5); ctx.stroke()
    P(ctx, '#d8a0a0', 0.35); ctx.move_to(20, -40); ctx.curve_to(90, -60, 110, 40, 70, 100); ctx.line_to(20, 70); ctx.close_path(); ctx.fill()
    ctx.restore()
    # musth streak
    ctx.move_to(hx - 10, hy - 6); ctx.curve_to(hx - 4, hy + 30, hx + 6, hy + 60, hx - 4, hy + 90); stroke(ctx, '#2a2024', 9, 0.7)
    # trunk (raised when angry)
    up = trunk_up + 0.15*math.sin(t*3.2)
    ctx.move_to(hx - 90, hy + 30)
    tipx = hx - 160 - 80*up; tipy = hy + 260 - 420*up
    ctx.curve_to(hx - 160, hy + 120, tipx + 40, tipy + 120*up + 60, tipx, tipy)
    ctx.set_line_width(64); ctx.set_line_cap(cairo.LINE_CAP_ROUND); P(ctx, OC); ctx.stroke_preserve(); ctx.set_line_width(52); P(ctx, '#86838c'); ctx.stroke()
    ctx.move_to(hx - 90, hy + 30); ctx.curve_to(hx - 160, hy + 120, tipx + 40, tipy + 120*up + 60, tipx, tipy)
    ctx.set_dash([6, 22]); stroke(ctx, '#5a5760', 34, 0.6); ctx.set_dash([])
    # tusks
    for dx in (0, 26):
        ctx.move_to(hx - 50 + dx, hy + 60); ctx.curve_to(hx - 120 + dx, hy + 150, hx - 210 + dx, hy + 140, hx - 250 + dx, hy + 60)
        ctx.set_line_width(24 - dx*0.3); P(ctx, OC); ctx.stroke_preserve(); ctx.set_line_width(16 - dx*0.2); P(ctx, '#fbf4e2'); ctx.stroke()
    # eye: angry
    ell(ctx, hx - 40, hy - 10, 16, 11); P(ctx, '#ffffff'); ctx.fill(); ctx.arc(hx - 44, hy - 9, 7, 0, 2*math.pi); P(ctx, '#c0201a' if rage > 0.5 else '#2a1a10'); ctx.fill()
    ctx.move_to(hx - 72, hy - 40 + (0 if rage > 0.5 else 10)); ctx.line_to(hx - 12, hy - 26); stroke(ctx, OC, 8)
    # leg chain shackle on the front leg
    ctx.rectangle(-150, -60, 80, 20); P(ctx, '#3a3a40'); ctx.fill()
    ctx.restore()
    if chain_to:
        ax, ay = x + (-110)*s*face, y - 50*s
        chain(ctx, ax, ay, chain_to[0], chain_to[1], s, taut=strain)

def chain(ctx, x0, y0, x1, y1, s, taut=0.0):
    L = math.hypot(x1 - x0, y1 - y0); n = max(4, int(L/(26*s)))
    sag = (1 - taut)*60*s
    for k in range(n + 1):
        u = k/n; x = lerp(x0, x1, u); y = lerp(y0, y1, u) + sag*4*u*(1 - u)
        ctx.save(); ctx.translate(x, y); ctx.rotate(math.atan2(y1 - y0, x1 - x0) + (math.pi/2 if k % 2 else 0))
        ell(ctx, 0, 0, 16*s, 9*s); stroke(ctx, '#1a1a1e', 9*s); ell(ctx, 0, 0, 16*s, 9*s); stroke(ctx, '#9a9aa4', 5*s); ctx.restore()

def pillar(ctx, x, floor_y, top_y, w=110):
    ctx.rectangle(x - w/2, top_y, w, floor_y - top_y); ctx.set_source(lg(0, 0, '#c8b89a', '#7a6a52', x - w/2, x + w/2)); ctx.fill_preserve(); stroke(ctx, '#2a2218', 5)
    for yy in (top_y, floor_y - 40):
        ctx.rectangle(x - w/2 - 18, yy, w + 36, 40); ctx.set_source(lg(0, 0, '#d8c8a8', '#8a7a62', x - w/2, x + w/2)); ctx.fill_preserve(); stroke(ctx, '#2a2218', 4)
    P(ctx, '#000000', 0.15); ctx.set_line_width(4)
    for k in (-25, 0, 25): ctx.move_to(x + k, top_y + 50); ctx.line_to(x + k, floor_y - 50); ctx.stroke()
    ctx.arc(x, floor_y - 70, 16, 0, 2*math.pi); stroke(ctx, '#2a2a30', 8)

def hall_bg(ctx, t, floor_y=1080):
    ctx.set_source(lg(330, 1530, '#3a2a22', '#120c08')); ctx.paint()
    stone_wall(ctx, 330, floor_y, base='#5a4636', line='#3a2a1e', bw=180, bh=85)
    for x in (110, 970): torch(ctx, x, 560, t, 0.9)
    ctx.rectangle(0, floor_y, W, 1530 - floor_y); ctx.set_source(lg(floor_y, 1530, '#6a5640', '#2a2016')); ctx.fill()
    P(ctx, '#000000', 0.18); ctx.set_line_width(3)
    for k in range(-10, 11): ctx.move_to(540 + k*70, floor_y); ctx.line_to(540 + k*260, 1530); ctx.stroke()
    for yy in (1120, 1190, 1290, 1420): ctx.move_to(0, yy); ctx.line_to(W, yy); ctx.stroke()

def measure(ctx, x0, y0, x1, y1, lab, col='#ffd23f', p=1.0, size=40):
    if p <= 0: return
    xm = lerp(x0, x1, p); ym = lerp(y0, y1, p)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x0, y0); ctx.line_to(xm, ym); stroke(ctx, '#111111', 12); ctx.move_to(x0, y0); ctx.line_to(xm, ym); stroke(ctx, col, 6)
    a = math.atan2(y1 - y0, x1 - x0)
    for (px, py, d) in ((x0, y0, 1), (xm, ym, -1)):
        ctx.move_to(px + d*26*math.cos(a) - 16*math.sin(a), py + d*26*math.sin(a) + 16*math.cos(a)); ctx.line_to(px, py)
        ctx.line_to(px + d*26*math.cos(a) + 16*math.sin(a), py + d*26*math.sin(a) - 16*math.cos(a)); stroke(ctx, col, 6)
    if p > 0.6: label(ctx, (x0 + x1)/2, (y0 + y1)/2 - 46, lab, (p - 0.6)/0.4, bg='#141826', size=size, fg=col)

# top-down plan of the hall
PX0, PY0, PS = 130, 470, 820         # hall square on screen
M = PS/HALL                          # px per metre
PC = (PX0 + PS/2, PY0 + PS/2)
def plan(ctx, t, t0, reach=0.0, walk=0.0, ring20=0.0):
    ctx.set_source(lg(0, H, '#141a2e', '#070910')); ctx.paint()
    P(ctx, '#ffffff', 0.04); ctx.set_line_width(2)
    for k in range(0, W, 60): ctx.move_to(k, 0); ctx.line_to(k, H); ctx.stroke()
    for k in range(0, H, 60): ctx.move_to(0, k); ctx.line_to(W, k); ctx.stroke()
    rrect(ctx, PX0 - 22, PY0 - 22, PS + 44, PS + 44, 10); P(ctx, '#7a6a52'); ctx.fill()
    ctx.rectangle(PX0, PY0, PS, PS); ctx.set_source(lg(PY0, PY0 + PS, '#5a4a38', '#3a2e22')); ctx.fill()
    P(ctx, '#000000', 0.12); ctx.set_line_width(2)
    for k in range(1, 10): ctx.move_to(PX0 + k*PS/10, PY0); ctx.line_to(PX0 + k*PS/10, PY0 + PS); ctx.stroke(); ctx.move_to(PX0, PY0 + k*PS/10); ctx.line_to(PX0 + PS, PY0 + k*PS/10); ctx.stroke()
    # doors: entrance (door 4) bottom-left, exit top-right
    ctx.rectangle(PX0 - 24, PY0 + PS - 130, 28, 100); P(ctx, '#ffd27a'); ctx.fill()
    ctx.rectangle(PX0 + PS - 130, PY0 - 24, 100, 28); P(ctx, '#5fe08a'); ctx.fill()
    label(ctx, PX0 + PS - 80, PY0 - 74, 'EXIT', 1.0, bg='#1f8a44', size=34)
    label(ctx, PX0 + 90, PY0 + PS + 70, 'DOOR 4', 1.0, bg='#8a5634', size=32)
    # green path along the wall
    off = 0.8*M
    pts = [(PX0 + off, PY0 + PS - 80), (PX0 + off, PY0 + off), (PX0 + PS - 80, PY0 + off)]
    ctx.set_dash([22, 16], -t*60); ctx.move_to(*pts[0]); ctx.line_to(*pts[1]); ctx.line_to(*pts[2]); stroke(ctx, '#5fe08a', 12); ctx.set_dash([])
    # reach circle
    if reach > 0:
        r = MAX_REACH*M*smooth(reach)
        ctx.arc(PC[0], PC[1], r, 0, 2*math.pi); P(ctx, '#e8283c', 0.28); ctx.fill_preserve(); ctx.set_dash([18, 12]); stroke(ctx, '#ff4a4a', 6); ctx.set_dash([])
        if reach >= 1:
            measure(ctx, PC[0], PC[1], PC[0] + MAX_REACH*M*0.707, PC[1] + MAX_REACH*M*0.707, 'MAX 10 m', '#ff6a6a', 1.0, 36)
    if ring20 > 0:
        measure(ctx, PC[0], PC[1] - 20, PX0 + off, PC[1] - 20, '20 m', '#5fe08a', ring20, 38)
    # pillar + chain + elephant icon
    ctx.arc(PC[0], PC[1], 30, 0, 2*math.pi); fs(ctx, '#c8b89a', 5, '#2a2218')
    ang = 0.6 + 0.25*math.sin(t*1.7)
    ex, ey = PC[0] + 3*M*math.cos(ang), PC[1] + 3*M*math.sin(ang)
    chain(ctx, PC[0], PC[1], ex, ey, 0.6, taut=1.0)
    ctx.save(); ctx.translate(ex, ey); ctx.rotate(ang)
    ell(ctx, 50, 0, 70, 46); fs(ctx, '#8d8a90', 5, '#26242a')
    ctx.arc(130, 0, 34, 0, 2*math.pi); fs(ctx, '#9a97a0', 5, '#26242a')
    for sd in (-1, 1): ell(ctx, 120, sd*48, 28, 22); fs(ctx, '#7a7780', 4, '#26242a')
    ctx.move_to(160, 0); ctx.curve_to(200, 10, 220, -20, 236 + 8*math.sin(t*4), -10); stroke(ctx, '#26242a', 20); ctx.move_to(160, 0); ctx.curve_to(200, 10, 220, -20, 236 + 8*math.sin(t*4), -10); stroke(ctx, '#86838c', 13)
    for sd in (-1, 1): ctx.move_to(150, sd*16); ctx.line_to(190, sd*24); stroke(ctx, '#fbf4e2', 7)
    ctx.restore()
    measure(ctx, PX0, PY0 + PS + 140, PX0 + PS, PY0 + PS + 140, '40 m HALL', '#ffd23f', 1.0 if reach == 0 and walk == 0 else 0.0, 36) if not reach else None
    # Arjun dot walking the path
    if walk > 0:
        u = smooth(walk); L1 = pts[0][1] - pts[1][1]; L2 = pts[2][0] - pts[1][0]; d = u*(L1 + L2)
        ax, ay = (pts[0][0], pts[0][1] - d) if d < L1 else (pts[1][0] + d - L1, pts[1][1])
        glow(ctx, ax, ay, 70, '#5fe08a', 0.5)
        ctx.arc(ax, ay, 26, 0, 2*math.pi); fs(ctx, '#8a7a3a', 4, '#111111'); ctx.arc(ax, ay, 15, 0, 2*math.pi); P(ctx, '#6a4a2a'); ctx.fill()
        label(ctx, ax + 110 if d < L1 else ax, ay + (0 if d < L1 else 70), 'ARJUN', 1.0, bg='#1f8a44', size=28)

# ------------------------------------------------------------------ end card
def end_card(ctx, t, t0, follow_t0=None):
    ctx.set_source(lg(0, H, '#1a1440', '#07060e')); ctx.paint()
    glow(ctx, 540, 820, 600, '#5fe08a', 0.12)
    corridor_mini(ctx, t)
    T.comment_box(ctx, 1000, 'DOOR 4!', t, t0)
    if follow_t0 is not None:
        T.follow_btn(ctx, 540, 1380, t, following=t > follow_t0 + 2.2)
    else:
        T.follow_btn(ctx, 540, 1380, t)

def corridor_mini(ctx, t):
    for i in range(4):
        x = 180 + i*240; y0 = 520
        rrect(ctx, x - 80, y0, 160, 260, 10); P(ctx, '#2fbf5a' if i == 3 else '#7a4a2a'); ctx.fill_preserve(); stroke(ctx, '#111111', 5)
        cnum(ctx, x, y0 - 60, i + 1, r=34)
        if i < 3: bigx(ctx, x, y0 + 130, 1.0, r=44)
        else: tick_mark(ctx, x, y0 + 130, 1.0, r=50)

# ------------------------------------------------------------------ draw
def draw_factory(tl):
    q = tl['q']; tq0 = q['think_t']; a1 = tl['a1']
    def draw(ctx, t):
        cur = tl.beats[0]
        for b in tl.beats:
            if t >= b['t0'] - 0.12: cur = b
        b = cur; sc = b['sc']; t0, t1 = b['t0'], b['t1']
        if sc == 'question' and t > t1: t1 = tq0 + THINK
        z = 1.0 + 0.06*(1 - sprog(t, t0 - 0.12, 0.35)) + 0.025*prog(t, t0, max(1, t1 - t0 + 0.5))
        ctx.save(); ctx.translate(W/2, H*0.45); ctx.scale(z, z); ctx.translate(-W/2, -H*0.45)
        if sc == 'hook':
            corridor(ctx, t)
            arjun(ctx, 540, 1480, 0.56, t, expr='shock', arm_l='down', arm_r='down', look=(0, -0.3))
            for i in range(4):
                p = prog(t, t0 + 0.4 + i*0.15, 0.3)
                if p > 0: otext(ctx, '?', DX[i], DT + DH/2 + 40, 130*back(p), '#ffd23f', lw=12)
            label(ctx, 540, 930, '99% FAIL', prog(t, t0 + 1.3, 0.3), bg='#e8283c', size=62)
        elif sc == 'trap':
            corridor(ctx, t)
            arjun(ctx, 540, 1480, 0.56, t, expr='think', arm_l='chin', arm_r='notebook', face=1)
            label(ctx, 540, 930, 'PICK ONLY 1 DOOR', prog(t, t0 + 1.2, 0.3), bg='#141826', size=44, fg='#ffd23f')
        elif sc in ('fire', 'crocs', 'cobras'):
            {'fire': room_fire, 'crocs': room_crocs, 'cobras': room_cobras}[sc](ctx, t)
            n = {'fire': 1, 'crocs': 2, 'cobras': 3}[sc]
            frame(ctx, n)
            lab = {'fire': 'ROARING FIRE', 'crocs': 'NOT EATEN IN 30 DAYS', 'cobras': '50 KING COBRAS'}[sc]
            label(ctx, 540, 1430, lab, prog(t, t0 + 0.5, 0.3), size=44)
        elif sc == 'tusker':
            hall_bg(ctx, t)
            elephant(ctx, 480, 1420, 1.0, t, face=-1, rage=1.0, trunk_up=0.75)
            frame(ctx, 4)
            label(ctx, 540, 1460, 'TUSKER IN MUSTH', prog(t, t0 + 0.6, 0.3), size=44)
        elif sc == 'hall':
            hall_bg(ctx, t)
            pillar(ctx, 540, 1250, 520)
            elephant(ctx, 830, 1300, 0.5, t, face=1, rage=1.0, trunk_up=0.5, strain=0.6, chain_to=(540, 1180))
            measure(ctx, 70, 1400, 1010, 1400, '40 m HALL', '#ffd23f', prog(t, t0 + 0.8, 0.8), 38)
            label(ctx, 300, 1130, '3 m IRON CHAIN', prog(t, t0 + 3.5, 0.3), bg='#141826', size=36, fg='#ffd23f')
            label(ctx, 540, 470, 'CENTRE PILLAR', prog(t, t0 + 1.6, 0.3), bg='#141826', size=34)
            frame(ctx, 4)
        elif sc == 'plan':
            plan(ctx, t, t0)
            label(ctx, PC[0], PC[1] + 120, "CHAIN CAN'T BREAK", prog(t, t0 + 0.6, 0.3), bg='#141826', size=32, fg='#ffd23f')
            label(ctx, PX0 + 150, PY0 + 300, 'PATH', prog(t, t0 + 2.8, 0.3), bg='#1f8a44', size=32)
        elif sc == 'question':
            icons = ['FIRE', 'CROCS', 'COBRAS', 'TUSKER']
            corridor(ctx, t, icons=icons)
            arjun(ctx, 540, 1480, 0.56, t, expr='think', arm_l='chin', arm_r='down')
            if t >= tq0:
                rem = clamp(THINK - (t - tq0), 0, THINK); n = int(math.ceil(rem)) if rem > 0 else 0
                ctx.save(); ctx.translate(880, 1240); s = 1 + 0.12*(1 - ((t - tq0) % 1)); ctx.scale(s, s)
                ctx.arc(0, 0, 95, 0, 2*math.pi); P(ctx, '#ffffff'); ctx.fill_preserve(); stroke(ctx, '#111111', 8)
                ctx.move_to(0, 0); ctx.arc(0, 0, 82, -math.pi/2, -math.pi/2 + 2*math.pi*rem/THINK); ctx.close_path(); P(ctx, '#e8283c', 0.85); ctx.fill()
                otext(ctx, str(max(n, 0)), 0, 42, 120, '#ffffff', lw=12); ctx.restore()
        elif sc == 'answer':
            ps = [prog(t, t0 + 0.2 + k*0.25, 0.3) for k in range(3)] + [prog(t, t0 + 1.0, 0.6)]
            corridor(ctx, t, states=('wrong', 'wrong', 'wrong', 'safe' if ps[3] > 0 else 'closed'), ps=ps)
            wx = lerp(540, 930, sprog(t, t0 + 1.2, 1.6))
            arjun(ctx, wx, 1480, 0.56, t, expr='smile', arm_l='down', arm_r='point' if t < t0 + 1.2 else 'down', walk=1.0 if t0 + 1.2 < t < t0 + 2.8 else 0.0)
            tick_mark(ctx, DX[3], DT - 120, prog(t, t0 + 1.0, 0.4), r=56)
        elif sc == 'reach':
            plan(ctx, t, t0, reach=prog(t, t0 + 0.3, 1.2))
            label(ctx, 540, 1470, 'CHAIN 3 m + TUSKER ~7 m = 10 m', prog(t, t0 + 1.8, 0.3), bg='#141826', size=34, fg='#ff8a8a')
        elif sc == 'walk':
            plan(ctx, t, t0, reach=1.0, walk=prog(t, t0 + 0.6, max(1.0, t1 - t0 + 0.4)), ring20=prog(t, t0 + 0.2, 0.7))
            label(ctx, 540, 1460, 'SAFE!', prog(t, t1 - 0.6, 0.3), bg='#1f8a44', size=60)
        elif sc in ('end', 'follow'):
            end_card(ctx, t, tl['e1']['t0'] + 0.3, follow_t0=t0 if sc == 'follow' else None)
            if sc == 'follow': text(ctx, 'Follow for more mysteries!', 540, 1530, 40, '#c9c3ff')
        ctx.restore()
        if sc == 'question' and t >= tq0:   # red timer bar across the top
            frac = clamp(1 - (t - tq0)/THINK)
            rrect(ctx, 60, 70, 960, 34, 17); P(ctx, '#2a2f45'); ctx.fill()
            if frac > 0: rrect(ctx, 60, 70, 960*frac, 34, 17); P(ctx, '#ff2a2a', 0.85 + 0.15*math.sin(t*10)); ctx.fill()
        fl = 1 - prog(t, t0 - 0.12, 0.14)
        if 0 < fl < 1 and b is not tl.beats[0]: ctx.set_source_rgba(1, 1, 1, 0.22*fl); ctx.paint()
        top_shade(ctx)
        caption(ctx, b['en'], t, t0, t1)
    return draw

# ------------------------------------------------------------------ audio
def bed(dur):
    """light suspense bed: soft high ticks, high string pad, sparse piano notes (no bass)"""
    n = int(dur*SR); y = np.zeros(n)
    chords = [(69, 72, 76), (67, 71, 74), (65, 69, 72), (64, 68, 71)]
    seg = 4.0; k = 0
    while k*seg < dur:
        A.add(y, A.pad([A.mtof(m) for m in chords[k % 4]], seg + 1.2)*0.35, int(k*seg*SR)); k += 1
    rng = np.random.default_rng(11); notes = [81, 76, 79, 77, 76, 74, 72, 76]
    for j in range(int(dur/0.75)):
        if rng.random() < 0.5: A.add(y, A.pluck(A.mtof(notes[j % 8]), 1.0, 5.0)*0.16, int(j*0.75*SR))
    for j in range(int(dur/0.5)):
        m = int(0.02*SR); tt = np.arange(m)/SR
        A.add(y, np.sin(2*np.pi*(2600 if j % 2 else 2100)*tt)*np.exp(-tt*220)*0.08, int(j*0.5*SR))
    return A.lp(y, 5000)

def trumpet():
    d = 0.9; n = int(d*SR); tt = np.arange(n)/SR
    f = 520 + 160*np.minimum(1, tt*5) + 25*np.sin(2*np.pi*7*tt)
    ph = 2*np.pi*np.cumsum(f)/SR
    y = sum(np.sin(k*ph)/k for k in range(1, 7))*np.minimum(1, tt*12)*np.exp(-np.maximum(0, tt - 0.5)*6)
    return A.hp(y, 300)*0.35

def sfx_list(tl):
    sfx = []; q = tl['q']
    for i, b in enumerate(tl.beats):
        if i: sfx.append((b['t0'] - 0.12, 'whoosh', 0.5))
        if b['sc'] in ('fire', 'crocs', 'cobras', 'tusker'): sfx.append((b['t0'] + 0.5, 'pop', 0.6))
        if b['sc'] == 'hook':
            for k in range(4): sfx.append((b['t0'] + 0.4 + k*0.15, 'pop', 0.45))
        if b['sc'] == 'answer':
            for k in range(3): sfx.append((b['t0'] + 0.2 + k*0.25, 'wrong', 0.25))
            sfx.append((b['t0'] + 1.0, 'right', 0.6))
        if b['sc'] in ('end',):
            for k in range(7): sfx.append((b['t0'] + 0.6 + k*0.17, 'tick', 0.25))
        if b['sc'] == 'follow': sfx.append((b['t0'] + 2.2, 'pop', 0.6))
    for k in range(int(THINK)): sfx.append((q['think_t'] + k, 'tick', 0.45))
    return sfx

def mix(path, tl, total):
    import pz
    _orig = pz.sfx2
    def sfx3(kind):
        return trumpet() if kind == 'trumpet' else _orig(kind)
    T.sfx2 = sfx3
    s = sfx_list(tl) + [(tl['d4']['t0'] + 0.3, 'trumpet', 0.5)]
    T.build_mix(path, tl, s, total, bed_fn=bed)

if __name__ == '__main__':
    verify()
    tl = Timeline(BEATS, lead=0.15, gap=0.22, think=THINK, spk=NARR)
    total = tl.end + 0.3
    draw = draw_factory(tl)
    print('TOTAL', round(total, 1))
    for b in tl.beats: print(b['id'], round(b['t0'], 1), round(b['t1'], 1))
    if 'stills' in sys.argv:
        times = []
        for b in tl.beats: times += [b['t0'] + 0.6, b['t1'] - 0.05]
        times += [tl['q']['think_t'] + 2.5]
        for k, tt in enumerate(sorted(times)):
            surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); draw(ctx, tt)
            surf.write_to_png(f'{OUT}/st{k:02d}.png')
    elif 'render' in sys.argv:
        aud = f'{OUT}/{NAME}.wav'; mix(aud, tl, total)
        wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
        print('DONE', f'{OUT}/{NAME}.mp4')
