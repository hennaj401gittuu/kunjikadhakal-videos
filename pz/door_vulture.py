"""9:16 WHICH DOOR Short (Kandupidi): Detective Arjun must pick 1 of 3 doors.
1 a room of 10,000 angry hornets, 2 a spiked ceiling that crushes the room in 10 s, 3 fifty vultures that haven't eaten
for a week.  SAFE = door 3: vultures are scavengers, they eat only dead animals and don't attack a living person.
Scenes: corridor with 3 numbered doors + Arjun (detective/chars.py), full-frame rooms, DEAD vs LIVING card, walk-out,
red timer bar + 5 s clock, comment box + Follow.  Clear female narrator (pz.NARR) + light bed (tryit_short.build_mix).
python3 door_vulture.py stills | render"""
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
NAME = 'KP_Which_Door_Is_Safe_Vultures_Mini'
THINK = 5.0
otext = T.otext

# ------------------------------------------------------------------ the riddle (checked before rendering)
# each door: (hazard, does it kill a LIVING man who walks through?, reason)
DOORS = {1: ('10,000 angry hornets', True, 'hundreds of stings'),
         2: ('spiked ceiling, crushes in 10 s', True, 'no time to cross'),
         3: ('50 vultures, not eaten for a week', False, 'vultures are scavengers: they eat only dead animals')}
def verify():
    safe = [k for k, (n, kills, why) in DOORS.items() if not kills]
    assert safe == [3], safe
    print('SAFE DOOR:', safe, DOORS[3][2]); return 3

BEATS = [
 dict(id='h1', sc='hook', ml='ഏതു വാതിലാണ് സുരക്ഷിതം? തൊണ്ണൂറ്റൊൻപതു ശതമാനം പേരും തെറ്റിക്കും!', en='Which door is *SAFE?* *99%* get it WRONG!'),
 dict(id='i1', sc='trap', ml='ഡിറ്റക്ടീവ് അർജുൻ ഒരു പഴയ കൊട്ടാരത്തിൽ കുടുങ്ങി. ഒരു വാതിൽ മാത്രം തുറക്കാം.', en='Arjun is *TRAPPED* in an old palace. Only *ONE* door!'),
 dict(id='d1', sc='hornets', ml='ഒന്ന്. നല്ല ദേഷ്യത്തിലുള്ള, പതിനായിരം കടന്നലുകൾ!', en='Door 1: *10,000 ANGRY HORNETS*'),
 dict(id='d2', sc='spikes', ml='രണ്ട്. മുള്ളുകളുള്ള മേൽക്കൂര. പത്തു സെക്കൻഡിൽ താഴെ വന്ന്, എല്ലാം ചതയ്ക്കും.', en='Door 2: a *SPIKED CEILING* that crushes in *10 SECONDS*'),
 dict(id='d3', sc='vultures', ml='മൂന്ന്. ഒരാഴ്ചയായി ഒന്നും തിന്നാത്ത, അൻപതു കഴുകന്മാർ!', en="Door 3: *50 VULTURES* that haven't eaten for a *WEEK!*"),
 dict(id='q', sc='question', pre=0.3, ml='ഏതു വാതിൽ തുറക്കണം? അഞ്ചു സെക്കൻഡ്!', en='Which door should he open? *5 SECONDS!*', think=True),
 dict(id='a1', sc='answer', ml='ഉത്തരം, മൂന്നാം വാതിൽ!', en='The answer is *DOOR 3!*'),
 dict(id='a2', sc='reason', ml='കഴുകന്മാർ ചത്ത ജീവികളെ മാത്രമേ തിന്നൂ. ജീവനുള്ള മനുഷ്യനെ അവ ആക്രമിക്കില്ല.', en="Vultures eat only *DEAD* animals. They don't attack the *LIVING.*"),
 dict(id='a3', sc='walk', ml='അർജുൻ ജീവനോടെയുണ്ടല്ലോ. അവൻ സുരക്ഷിതനായി പുറത്തിറങ്ങി!', en='Arjun is *ALIVE,* so he walks out *SAFE!*'),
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
DX = [200, 540, 880]; DW, DT, DH = 230, 560, 420; FLOOR = 1000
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

def corridor(ctx, t, states=('closed',)*3, ps=(1,)*3, icons=None):
    ctx.set_source(lg(0, H, '#141228', '#07060e')); ctx.paint()
    stone_wall(ctx, 300, FLOOR)
    for x in (370, 710): torch(ctx, x, 470, t, 0.8)
    ctx.rectangle(0, FLOOR, W, H - FLOOR); ctx.set_source(lg(FLOOR, H, '#2a221c', '#0e0b09')); ctx.fill()
    P(ctx, '#ffffff', 0.05); ctx.set_line_width(3)
    for k in range(-12, 13): ctx.move_to(540 + k*45, FLOOR); ctx.line_to(540 + k*220, H); ctx.stroke()
    for k, yy in enumerate((1060, 1150, 1270, 1430, 1640)): ctx.move_to(0, yy); ctx.line_to(W, yy); ctx.stroke()
    for i in range(3): door(ctx, i, t, states[i], ps[i], icons[i] if icons else None)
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


# ------------------------------------------------------------------ door 1: hornets
def hornet(ctx, x, y, s, ang, t, ph):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    fl = 0.5 + 0.5*math.sin(t*60 + ph)
    for sd in (-1, 1):
        ell(ctx, -2, sd*(10 + 4*fl), 13, 7); P(ctx, '#e8f4ff', 0.55); ctx.fill()
    ell(ctx, -14, 0, 16, 8); P(ctx, '#f0a818'); ctx.fill()
    P(ctx, '#1a1208')
    for k in (-22, -12, -4): ctx.rectangle(k, -8, 4, 16); ctx.fill()
    ctx.arc(8, 0, 8, 0, 2*math.pi); P(ctx, '#3a2408'); ctx.fill()
    ctx.arc(17, 0, 7, 0, 2*math.pi); P(ctx, '#f0a818'); ctx.fill()
    ctx.move_to(-30, 0); ctx.line_to(-38, 0); stroke(ctx, '#1a1208', 2.5)
    ctx.restore()

def nest(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -150); ctx.line_to(0, -80); stroke(ctx, '#3a2a18', 10)
    ell(ctx, 0, 0, 90, 120); ctx.set_source(lg(-120, 120, '#c8b088', '#7a6448')); ctx.fill_preserve(); stroke(ctx, '#3a2a18', 5)
    P(ctx, '#5a4630', 0.55); ctx.set_line_width(5)
    for k in range(-4, 5):
        yy = k*24; hw = 90*math.sqrt(max(0, 1 - (yy/120)**2))
        ctx.move_to(-hw, yy); ctx.curve_to(-hw*0.3, yy + 12, hw*0.3, yy + 12, hw, yy); ctx.stroke()
    ell(ctx, 0, 92, 24, 18); P(ctx, '#140c04'); ctx.fill()
    ctx.restore()

def room_hornets(ctx, t, calm=0.0):
    ctx.set_source(lg(330, 1530, '#3a2c14', '#140e06')); ctx.paint()
    stone_wall(ctx, 330, 1060, base='#4a3a22', line='#2e2412', bw=170, bh=80)
    ctx.rectangle(0, 1060, W, 480); ctx.set_source(lg(1060, 1530, '#4a3a22', '#1a1208')); ctx.fill()
    glow(ctx, 540, 820, 600, '#ffb020', 0.18)
    for (x, y, s) in ((230, 560, 0.95), (560, 520, 1.15), (870, 580, 0.9)): nest(ctx, x, y, s)
    rng = np.random.default_rng(3)
    for k in range(150):
        cx, cy = rng.uniform(80, 1000), rng.uniform(450, 1450); r = rng.uniform(30, 120); sp = rng.uniform(1.5, 4)*(1 if k % 2 else -1)
        a = t*sp + k
        x = cx + r*math.cos(a) + 18*math.sin(t*9 + k); y = cy + 0.6*r*math.sin(a*1.3)
        ang = a + math.pi/2*(1 if sp > 0 else -1)
        hornet(ctx, x, y, rng.uniform(0.6, 1.3), ang, t, k)

# ------------------------------------------------------------------ door 2: spiked ceiling
def room_spikes(ctx, t, drop=0.0):
    ctx.set_source(lg(330, 1530, '#2a2e38', '#0c0e14')); ctx.paint()
    stone_wall(ctx, 330, 1180, base='#3e4250', line='#262a34', bw=160, bh=75)
    ctx.rectangle(0, 1180, W, 360); ctx.set_source(lg(1180, 1530, '#4a4e58', '#1a1c22')); ctx.fill()
    glow(ctx, 540, 1000, 520, '#ff3030', 0.10 + 0.06*math.sin(t*6))
    yb = 520 + drop                     # bottom of the ceiling slab
    ctx.rectangle(0, 330, W, yb - 330); ctx.set_source(lg(330, yb, '#5a5e6a', '#2e3038')); ctx.fill()
    ctx.rectangle(0, yb - 30, W, 30); P(ctx, '#1e2026'); ctx.fill()
    for row, (dy, h, off) in enumerate(((0, 150, 0), (0, 110, 45))):
        for k in range(13):
            x = off + k*90 - 20
            ctx.move_to(x - 22, yb); ctx.line_to(x + 22, yb); ctx.line_to(x, yb + h); ctx.close_path()
            ctx.set_source(lg(0, 0, '#e8ecf4', '#7a808e', x - 22, x + 22)); ctx.fill_preserve(); stroke(ctx, '#1a1c22', 3)
    for x in (130, 950):   # chains holding the slab
        for k in range(int((yb - 330)/30)): ell(ctx, x, 345 + k*30, 9, 15); stroke(ctx, '#8a8e98', 5)
    for x in (300, 780):   # down arrows
        yy = yb + 230 + 20*((t*2) % 1)
        ctx.move_to(x, yy - 90); ctx.line_to(x, yy); stroke(ctx, '#ffd23f', 14)
        ctx.move_to(x - 34, yy - 30); ctx.line_to(x, yy + 8); ctx.line_to(x + 34, yy - 30); stroke(ctx, '#ffd23f', 14)

# ------------------------------------------------------------------ door 3: vultures
def vulture(ctx, x, y, s, t, face=1, spread=0.0, ph=0.0, look=0.0):
    """perched vulture, feet at (x, y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s*face, s)
    OC = '#120c08'
    fl = spread*(0.5 + 0.5*math.sin(t*5 + ph))
    for sd in (-1, 1):  # wings (spread) behind body
        if spread > 0:
            ctx.save(); ctx.scale(sd, 1)
            ctx.move_to(10, -170); ctx.curve_to(140, -260 - 60*fl, 260, -220 - 80*fl, 300, -150 - 60*fl)
            for k in range(5): ctx.line_to(290 - k*40, -120 - 40*fl + k*14); ctx.line_to(270 - k*40, -150 - 40*fl + k*14)
            ctx.line_to(20, -90); ctx.close_path(); ctx.set_source(lg(-260, -80, '#4a3628', '#20160e')); ctx.fill_preserve(); stroke(ctx, OC, 4)
            ctx.restore()
    # body
    ctx.move_to(-60, -200); ctx.curve_to(-90, -120, -70, -40, -30, -10); ctx.line_to(-50, 40); ctx.line_to(10, 10)
    ctx.curve_to(60, -40, 70, -140, 40, -200); ctx.close_path()
    ctx.set_source(lg(-200, 40, '#5a4232', '#2a1e14')); ctx.fill_preserve(); stroke(ctx, OC, 5)
    P(ctx, '#000000', 0.25); ctx.set_line_width(3)
    for k in range(4): ctx.move_to(-50 + k*8, -150 + k*35); ctx.curve_to(-20, -130 + k*35, 10, -140 + k*35, 30, -160 + k*35); ctx.stroke()
    # feet
    for fx in (-20, 15):
        ctx.move_to(fx, -12); ctx.line_to(fx, 4); stroke(ctx, '#8a8a8a', 7)
        for dx in (-12, 0, 12): ctx.move_to(fx, 4); ctx.line_to(fx + dx, 10); stroke(ctx, '#6a6a6a', 5)
    # pale ruff
    ell(ctx, -5, -205, 62, 28); P(ctx, '#e8dcc8'); ctx.fill_preserve(); stroke(ctx, OC, 4)
    # neck + bald head
    hx, hy = 28 + 6*math.sin(t*1.5 + ph), -300 + 4*math.sin(t*2 + ph)
    ctx.move_to(-10, -215); ctx.curve_to(-20, -260, hx - 30, hy + 30, hx - 6, hy + 8); stroke(ctx, OC, 30); ctx.move_to(-10, -215); ctx.curve_to(-20, -260, hx - 30, hy + 30, hx - 6, hy + 8); stroke(ctx, '#c8a8a0', 22)
    ell(ctx, hx, hy, 34, 28); P(ctx, '#d8b4aa'); ctx.fill_preserve(); stroke(ctx, OC, 4)
    # hooked beak
    ctx.move_to(hx + 22, hy - 14); ctx.curve_to(hx + 62, hy - 16, hx + 78, hy + 4, hx + 66, hy + 26); ctx.curve_to(hx + 58, hy + 12, hx + 44, hy + 10, hx + 24, hy + 12); ctx.close_path()
    fs(ctx, '#e8c860', 3, OC)
    ctx.move_to(hx + 22, hy - 12); ctx.curve_to(hx + 34, hy - 16, hx + 40, hy + 0, hx + 26, hy + 10); P(ctx, '#2a2a2a'); ctx.fill()
    ctx.arc(hx + 8 + 3*look, hy - 8, 8, 0, 2*math.pi); P(ctx, '#ffffff'); ctx.fill()
    ctx.arc(hx + 10 + 4*look, hy - 8, 4.5, 0, 2*math.pi); P(ctx, '#7a1a10'); ctx.fill()
    ctx.move_to(hx - 6, hy - 22); ctx.line_to(hx + 20, hy - 16); stroke(ctx, OC, 5)
    ctx.restore()

def branch(ctx, x0, y0, x1, y1, w=26):
    ctx.move_to(x0, y0); ctx.curve_to(lerp(x0, x1, 0.3), y0 - 30, lerp(x0, x1, 0.7), y1 + 30, x1, y1)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); stroke(ctx, '#140c06', w + 8); ctx.move_to(x0, y0); ctx.curve_to(lerp(x0, x1, 0.3), y0 - 30, lerp(x0, x1, 0.7), y1 + 30, x1, y1); stroke(ctx, '#5a4430', w)

PERCH = [(170, 760, 0.55, 1), (380, 740, 0.5, -1), (700, 700, 0.55, 1), (910, 760, 0.5, -1),
         (120, 1050, 0.7, 1), (420, 1080, 0.65, 1), (680, 1060, 0.7, -1), (930, 1080, 0.72, -1)]
def room_vultures(ctx, t, spread=1.0, exit_glow=0.0):
    ctx.set_source(lg(330, 1530, '#3a2a2e', '#120a0c')); ctx.paint()
    stone_wall(ctx, 330, 1240, base='#4a3a3a', line='#2e2222', bw=170, bh=80)
    ctx.rectangle(0, 1240, W, 300); ctx.set_source(lg(1240, 1530, '#5a4630', '#1e140c')); ctx.fill()
    g = cairo.RadialGradient(540, 360, 20, 540, 360, 700); g.add_color_stop_rgba(0, 1, 0.85, 0.6, 0.30); g.add_color_stop_rgba(1, 1, 0.85, 0.6, 0)
    ctx.set_source(g); ctx.paint()
    branch(ctx, 40, 770, 1040, 760, 28); branch(ctx, 40, 1065, 1040 if exit_glow <= 0 else 800, 1085, 32)
    if exit_glow > 0:   # exit door on the right wall
        ctx.rectangle(860, 900, 160, 340); P(ctx, '#bff5c8'); ctx.fill(); glow(ctx, 940, 1080, 300, '#5fe08a', 0.45*exit_glow)
        label(ctx, 940, 860, 'EXIT', exit_glow, bg='#1f8a44', size=34)
    for k in range(5):   # dead twigs
        x = 120 + k*210; ctx.move_to(x, 765); ctx.line_to(x + 40, 690); stroke(ctx, '#3a2a1a', 10)
    for k, (x, y, s, f) in enumerate(PERCH):
        if exit_glow > 0 and k == 7: continue
        vulture(ctx, x, y, s, t, f, spread=spread if k in (2, 5) else 0.0, ph=k*1.3)

def arjun(ctx, x, y, s, t, **pose):
    pose.setdefault('expr', 'neutral'); human(ctx, x, y, s, ARJUN, pose, t)

def card(ctx, x, y, s, ok, p):  # s = text
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    rrect(ctx, -210, -110, 420, 220, 26); P(ctx, '#000000', 0.4); ctx.fill()
    rrect(ctx, -210, -120, 420, 220, 26); P(ctx, '#ffffff'); ctx.fill_preserve(); stroke(ctx, '#1f8a44' if ok else '#e8283c', 10)
    text(ctx, s, 0, -50, 40, '#111111')
    ctx.restore()
    if ok: tick_mark(ctx, x, y + 40, p, r=50)
    else: bigx(ctx, x, y + 40, p, r=42)

# ------------------------------------------------------------------ end card
def end_card(ctx, t, t0, follow_t0=None):
    ctx.set_source(lg(0, H, '#1a1440', '#07060e')); ctx.paint()
    glow(ctx, 540, 820, 600, '#5fe08a', 0.12)
    for i in range(3):
        x = 220 + i*320; y0 = 520
        rrect(ctx, x - 90, y0, 180, 270, 10); P(ctx, '#2fbf5a' if i == 2 else '#7a4a2a'); ctx.fill_preserve(); stroke(ctx, '#111111', 5)
        cnum(ctx, x, y0 - 60, i + 1, r=36)
        if i < 2: bigx(ctx, x, y0 + 135, 1.0, r=46)
        else: tick_mark(ctx, x, y0 + 135, 1.0, r=52)
    T.comment_box(ctx, 1000, 'DOOR 3!', t, t0)
    T.follow_btn(ctx, 540, 1380, t, following=(follow_t0 is not None and t > follow_t0 + 2.2))

# ------------------------------------------------------------------ draw
def draw_factory(tl):
    q = tl['q']; tq0 = q['think_t']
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
            for i in range(3):
                p = prog(t, t0 + 0.4 + i*0.18, 0.3)
                if p > 0: otext(ctx, '?', DX[i], DT + DH/2 + 40, 140*back(p), '#ffd23f', lw=12)
            label(ctx, 540, 1540, '99% FAIL', prog(t, t0 + 1.3, 0.3), bg='#e8283c', size=62)
        elif sc == 'trap':
            corridor(ctx, t)
            arjun(ctx, 540, 1480, 0.56, t, expr='think', arm_l='chin', arm_r='notebook', face=1)
            label(ctx, 540, 1540, 'PICK ONLY 1 DOOR', prog(t, t0 + 1.2, 0.3), bg='#141826', size=44, fg='#ffd23f')
        elif sc == 'hornets':
            room_hornets(ctx, t); frame(ctx, 1)
            label(ctx, 540, 1430, '10,000 ANGRY HORNETS', prog(t, t0 + 0.5, 0.3), size=42)
        elif sc == 'spikes':
            room_spikes(ctx, t, drop=60*sprog(t, t0, t1 - t0 + 0.3)); frame(ctx, 2)
            label(ctx, 540, 1430, 'CRUSHES IN 10 SEC', prog(t, t0 + 0.8, 0.3), size=44)
        elif sc == 'vultures':
            room_vultures(ctx, t); frame(ctx, 3)
            label(ctx, 540, 1430, 'NOT EATEN FOR 7 DAYS', prog(t, t0 + 0.8, 0.3), size=42)
        elif sc == 'question':
            corridor(ctx, t, icons=['HORNETS', 'SPIKES', 'VULTURES'])
            arjun(ctx, 540, 1480, 0.56, t, expr='think', arm_l='chin', arm_r='down')
            if t >= tq0:
                rem = clamp(THINK - (t - tq0), 0, THINK); n = int(math.ceil(rem)) if rem > 0 else 0
                ctx.save(); ctx.translate(880, 1240); s = 1 + 0.12*(1 - ((t - tq0) % 1)); ctx.scale(s, s)
                ctx.arc(0, 0, 95, 0, 2*math.pi); P(ctx, '#ffffff'); ctx.fill_preserve(); stroke(ctx, '#111111', 8)
                ctx.move_to(0, 0); ctx.arc(0, 0, 82, -math.pi/2, -math.pi/2 + 2*math.pi*rem/THINK); ctx.close_path(); P(ctx, '#e8283c', 0.85); ctx.fill()
                otext(ctx, str(max(n, 0)), 0, 42, 120, '#ffffff', lw=12); ctx.restore()
        elif sc == 'answer':
            ps = [prog(t, t0 + 0.2 + k*0.3, 0.3) for k in range(2)] + [prog(t, t0 + 0.9, 0.6)]
            corridor(ctx, t, states=('wrong', 'wrong', 'safe' if ps[2] > 0 else 'closed'), ps=ps)
            wx = lerp(540, 880, sprog(t, t0 + 1.2, 1.4))
            arjun(ctx, wx, 1480, 0.56, t, expr='smile', arm_l='down', arm_r='point' if t < t0 + 1.2 else 'down', walk=1.0 if t0 + 1.2 < t < t0 + 2.6 else 0.0)
            tick_mark(ctx, DX[2], DT - 120, prog(t, t0 + 0.9, 0.4), r=56)
        elif sc == 'reason':
            room_vultures(ctx, t, spread=0.0)
            P(ctx, '#000000', 0.45); ctx.rectangle(0, 330, W, 1200); ctx.fill()
            card(ctx, 300, 1000, 'DEAD ANIMALS', True, prog(t, t0 + 0.6, 0.35))
            card(ctx, 780, 1000, 'LIVING PEOPLE', False, prog(t, t0 + 2.6, 0.35))
            label(ctx, 300, 1200, 'THEY EAT', prog(t, t0 + 0.9, 0.3), bg='#1f8a44', size=32)
            label(ctx, 780, 1200, 'NEVER ATTACK', prog(t, t0 + 2.9, 0.3), bg='#e8283c', size=32)
            label(ctx, 540, 640, 'SCAVENGERS', prog(t, t0 + 0.2, 0.3), bg='#141826', size=50, fg='#ffd23f')
            frame(ctx, 3)
        elif sc == 'walk':
            room_vultures(ctx, t, spread=0.0, exit_glow=prog(t, t0 + 0.2, 0.4))
            wx = lerp(120, 940, sprog(t, t0 + 0.3, max(1.0, t1 - t0 - 0.2)))
            arjun(ctx, wx, 1500, 0.5, t, expr='smile', arm_l='down', arm_r='down', face=1, walk=1.0 if wx < 939 else 0.0)
            frame(ctx, 3)
            label(ctx, 540, 1440, 'SAFE!', prog(t, t1 - 0.8, 0.3), bg='#1f8a44', size=60)
        elif sc in ('end', 'follow'):
            end_card(ctx, t, tl['e1']['t0'] + 0.3, follow_t0=t0 if sc == 'follow' else None)
            if sc == 'follow': text(ctx, 'Follow for more mysteries!', 540, 1530, 40, '#c9c3ff')
        ctx.restore()
        if sc == 'question' and t >= tq0:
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


def sfx_list(tl):
    sfx = []; q = tl['q']
    for i, b in enumerate(tl.beats):
        if i: sfx.append((b['t0'] - 0.12, 'whoosh', 0.5))
        if b['sc'] in ('hornets', 'spikes', 'vultures'): sfx.append((b['t0'] + 0.5, 'pop', 0.6))
        if b['sc'] == 'hook':
            for k in range(3): sfx.append((b['t0'] + 0.4 + k*0.18, 'pop', 0.45))
        if b['sc'] == 'answer':
            for k in range(2): sfx.append((b['t0'] + 0.2 + k*0.3, 'wrong', 0.25))
            sfx.append((b['t0'] + 0.9, 'right', 0.6))
        if b['sc'] == 'reason':
            sfx.append((b['t0'] + 0.6, 'right', 0.4)); sfx.append((b['t0'] + 2.6, 'wrong', 0.3))
        if b['sc'] == 'end':
            for k in range(7): sfx.append((b['t0'] + 0.6 + k*0.17, 'tick', 0.25))
        if b['sc'] == 'follow': sfx.append((b['t0'] + 2.2, 'pop', 0.6))
    for k in range(int(THINK)): sfx.append((q['think_t'] + k, 'tick', 0.45))
    return sfx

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
        aud = f'{OUT}/{NAME}.wav'; T.build_mix(aud, tl, sfx_list(tl), total, bed_fn=bed)
        wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
        print('DONE', f'{OUT}/{NAME}.mp4')
