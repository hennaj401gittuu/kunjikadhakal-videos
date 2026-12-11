"""9:16 STORY RIDDLE Short for Kandupidi (11 Dec 2026, run B). All on-screen text Malayalam.
Riddle: in Thalassery, Ravi runs into Moideen's tea shop and asks for a glass of water. Moideen gives no water; he bangs
the table and shouts loudly. Ravi jumps, then smiles, says thank you; when Moideen offers water he says "no need now"
and leaves happy. Strangers, no fight, Moideen not angry, not a joke. Why did Ravi say thanks?
ANSWER (hidden, hiccup_verify.py): Ravi had hiccups; the sudden fright stopped them.
python3 hiccup_short.py stills | fake stills | audio | render"""
import sys, math, os, random, cairo
sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/ml')
import mlpatch, mltext                      # Malayalam text everywhere (must be first)
import money as M
import wd
wd.W, wd.H = 1080, 1920; M.W, M.H = 1080, 1920
import beard_short as B
import money_short as MS
import change_short as CS
import phones_short as PS
from wd import text, text_w, pill, render_raw
from pz import NARR, Timeline, clamp, prog, sprog, back, hexc, rrect, lerp, SR
import numpy as np, soundfile as sf
W, H = 1080, 1920
OUT = '/home/claude/money/outs_hiccup'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Thanks_for_the_Shout_Mini'
grad, palm, bokeh, sunburst, chip, nosign, glowq, sweat, cheeks = B.grad, B.palm, B.bokeh, B.sunburst, B.chip, B.nosign, B.glowq, B.sweat, B.cheeks
RAVI = ('#e0663a', '#3a3a50')       # orange shirt, dark trousers
MOI = ('#f4f1e8', '#f4f1e8')        # white shirt + white mundu
CAP_Y = 1250
FLOOR = 1150
CT_X0, CT_X1, CT_Y = 470, 1060, 905    # counter
MX, RX = 770, 270
_bgc = {}

def samovar(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    g = cairo.LinearGradient(-60, 0, 60, 0)
    for o, c in ((0, '#8a8f98'), (0.35, '#f2f4f8'), (0.6, '#c4c8d0'), (1, '#6a6e78')): g.add_color_stop_rgba(o, *hexc(c))
    ctx.move_to(-55, 0); ctx.line_to(-62, -170); ctx.curve_to(-62, -215, 62, -215, 62, -170); ctx.line_to(55, 0); ctx.close_path(); ctx.set_source(g); ctx.fill()
    ctx.rectangle(-30, -240, 60, 30); ctx.set_source(g); ctx.fill()
    ctx.arc(0, -248, 12, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#5a5e68')); ctx.fill()
    ctx.rectangle(50, -60, 40, 12); ctx.set_source_rgba(*hexc('#b08a3a')); ctx.fill()
    ctx.restore()

def jar(ctx, x, y, col):
    ctx.save(); ctx.translate(x, y)
    rrect(ctx, -38, -100, 76, 100, 14); ctx.set_source_rgba(0.85, 0.95, 1, 0.55); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(3); ctx.stroke()
    rrect(ctx, -32, -60, 64, 56, 10); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    rrect(ctx, -30, -116, 60, 18, 6); ctx.set_source_rgba(*hexc('#d83a2a')); ctx.fill()
    ctx.restore()

def shop_bg():
    """Thalassery street tea shop at noon: tiled roof, Malayalam board, samovar, snack jars, bench, sea glimpse."""
    if 's' in _bgc: return _bgc['s']
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ctx.set_source(grad(ctx, 0, 700, '#ffb978', '#ffeec8')); ctx.paint()
    ctx.arc(170, 200, 90, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff6d8')); ctx.fill()
    ctx.arc(170, 200, 130, 0, 2*math.pi); ctx.set_source_rgba(1, 0.97, 0.86, 0.35); ctx.fill()
    ctx.rectangle(0, 470, W, 60); ctx.set_source(grad(ctx, 470, 530, '#4aa6c8', '#2f86ad')); ctx.fill()   # sea strip
    for (px, py, s) in ((40, 560, 0.85), (1040, 560, 0.9)): palm(ctx, px, py, s, '#2c6a44')
    # shop wall + tiled roof
    ctx.rectangle(80, 520, W - 160, FLOOR - 520); ctx.set_source(grad(ctx, 520, FLOOR, '#f2d9a8', '#e0bf86')); ctx.fill()
    ctx.move_to(30, 560); ctx.line_to(140, 380); ctx.line_to(W - 140, 380); ctx.line_to(W - 30, 560); ctx.close_path()
    ctx.set_source(grad(ctx, 380, 560, '#c0582e', '#8e3a1e')); ctx.fill()
    for k in range(9):
        yy = 395 + k*19; ctx.move_to(30 + (560 - yy)*0.61, yy); ctx.line_to(W - 30 - (560 - yy)*0.61, yy)
        ctx.set_source_rgba(0.35, 0.12, 0.05, 0.35); ctx.set_line_width(3); ctx.stroke()
    # name board
    rrect(ctx, 200, 575, W - 400, 105, 12); ctx.set_source_rgba(*hexc('#1f6a4a')); ctx.fill()
    ctx.set_source_rgba(1, 0.9, 0.5, 1); ctx.set_line_width(5); rrect(ctx, 210, 585, W - 420, 85, 9); ctx.stroke()
    mltext.draw(ctx, 'മൊയ്തീൻ ചായക്കട', W/2, 628, 54, color=(1, 1, 1), stroke=None, max_w=W - 460)
    # dark inside + shelf
    ctx.rectangle(130, 700, W - 260, CT_Y - 700); ctx.set_source(grad(ctx, 700, CT_Y, '#5a3a26', '#3e2818')); ctx.fill()
    ctx.rectangle(130, 790, W - 260, 12); ctx.set_source_rgba(*hexc('#8a5a34')); ctx.fill()
    rnd = random.Random(4)
    for k in range(9):
        gx = 170 + k*88
        rrect(ctx, gx, 742, 34, 48, 5); ctx.set_source_rgba(0.9, 0.95, 1, 0.5); ctx.fill()
    # hanging banana bunch
    for k in range(7):
        ctx.save(); ctx.translate(200 + (k % 4)*16, 720 + k*10); ctx.rotate(0.5)
        ctx.scale(1, 0.4); ctx.arc(0, 0, 26, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(*hexc('#f2c62e')); ctx.fill()
    # bench in front
    ctx.rectangle(110, 1030, 300, 26); ctx.set_source_rgba(*hexc('#7a4a26')); ctx.fill()
    for lx in (130, 380): ctx.rectangle(lx, 1056, 16, FLOOR - 1056); ctx.set_source_rgba(*hexc('#5a3418')); ctx.fill()
    # street
    ctx.rectangle(0, FLOOR, W, H - FLOOR); ctx.set_source(grad(ctx, FLOOR, H, '#b8ae9a', '#7e7464')); ctx.fill()
    _bgc['s'] = surf
    return surf

def counter_front(ctx, shake=0.0):
    ctx.save(); ctx.translate(shake, 0)
    ctx.rectangle(CT_X0, CT_Y, CT_X1 - CT_X0, FLOOR - CT_Y); ctx.set_source(grad(ctx, CT_Y, FLOOR, '#9a6234', '#6e3e1c')); ctx.fill()
    ctx.rectangle(CT_X0 - 15, CT_Y - 18, CT_X1 - CT_X0 + 30, 22); ctx.set_source_rgba(*hexc('#c48a52')); ctx.fill()
    for k in range(4): ctx.rectangle(CT_X0 + 30 + k*145, CT_Y + 30, 110, FLOOR - CT_Y - 60); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()
    samovar(ctx, 980, CT_Y - 18, 0.75)
    jar(ctx, 560, CT_Y - 18, '#e3a23a'); jar(ctx, 650, CT_Y - 18, '#b5602a')
    ctx.restore()

def glass(ctx, x, y, s=1.0, full=True, p=1.0):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p)*s; ctx.scale(sc, sc)
    ctx.move_to(-34, -110); ctx.line_to(34, -110); ctx.line_to(26, 0); ctx.line_to(-26, 0); ctx.close_path()
    ctx.set_source_rgba(0.85, 0.95, 1, 0.45); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(4); ctx.stroke()
    if full:
        ctx.move_to(-31, -80); ctx.line_to(31, -80); ctx.line_to(26, -4); ctx.line_to(-26, -4); ctx.close_path(); ctx.set_source_rgba(0.35, 0.7, 1, 0.75); ctx.fill()
    ctx.move_to(-20, -100); ctx.line_to(-16, -14); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()

def towel(ctx, x, y, s, face):
    """checked thorthu towel on Moideen's shoulder"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    sx = -face*55
    ctx.move_to(sx - 22, -362); ctx.line_to(sx + 22, -362); ctx.line_to(sx + 26, -250); ctx.line_to(sx - 18, -250); ctx.close_path()
    ctx.set_source_rgba(*hexc('#d8483a')); ctx.fill()
    for k in range(4): ctx.rectangle(sx - 20, -350 + k*28, 44, 7); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()
    ctx.restore()

def burst(ctx, x, y, r, p, lab, col='#ffd23f'):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    n = 14
    for k in range(2*n + 1):
        a = k*math.pi/n; rr = r if k % 2 == 0 else r*0.62
        (ctx.move_to if k == 0 else ctx.line_to)(rr*math.cos(a), rr*math.sin(a))
    ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#2b2622')); ctx.set_line_width(6); ctx.stroke()
    text(ctx, lab, 0, 22, int(r*0.55), '#d9283b', stroke='#2b2622', sw=3)
    ctx.restore()

def bubble_talk(ctx, x, y, lab, p, col='#ffffff', size=56, tail=-1, tc='#2b2622'):
    if p <= 0: return
    w = text_w(ctx, lab, size) + 70
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    rrect(ctx, -w/2, -60, w, 110, 40); ctx.set_source_rgba(*hexc(col)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc('#2b2622')); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(-20*tail, 48); ctx.line_to(-50*tail, 100); ctx.line_to(10*tail, 48); ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    text(ctx, lab, 0, 20, size, tc); ctx.restore()

def moideen(ctx, x, t, arm=0.0, talk=0.0, face=-1):
    M.person(ctx, x, FLOOR - 10, 1.0, MOI[0], MOI[1], False, talk, arm, face, None, t, old=False)
    towel(ctx, x, FLOOR - 10, 1.0, face); cheeks(ctx, x, FLOOR - 10, 1.0, face)
    # moustache + light beard line
    hy = FLOOR - 10 - 430
    ctx.move_to(x + face*10 - 26, hy + 25); ctx.curve_to(x + face*10 - 8, hy + 14, x + face*10 + 8, hy + 14, x + face*10 + 26, hy + 25)
    ctx.set_source_rgba(0.12, 0.08, 0.05, 1); ctx.set_line_width(9); ctx.stroke()
    ctx.arc(x, hy - 52, 58, math.pi*1.05, math.pi*1.95); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(0.1); ctx.stroke()
    ctx.save(); ctx.translate(x, hy - 40); ctx.scale(1, 0.55); ctx.arc(0, 0, 62, math.pi, 2*math.pi); ctx.restore()   # white skull cap
    ctx.set_source_rgba(*hexc('#ffffff')); ctx.fill()

def ravi(ctx, x, y, s, t, talk=0.0, arm=0.0, face=1, walk=0.0):
    M.person(ctx, x, y, s, RAVI[0], RAVI[1], False, talk, arm, face, None, t*(1 + 3*walk)); cheeks(ctx, x, y, s, face)

# ------------------------------------------------------------------ beats
BEATS = [
 dict(id='h1', sc='road', ml='ബുദ്ധിയുള്ളവർ മാത്രം ഇത് കാണുക!', cap='*ബുദ്ധിയുള്ളവർ* മാത്രം ഇത് *കാണുക!*'),
 dict(id='s1', sc='town', ml='തലശ്ശേരി. ഉച്ചനേരം. രവി, മൊയ്തീന്റെ ചായക്കടയിലേക്ക് ഓടിക്കയറി.', cap='*തലശ്ശേരി* – രവി ചായക്കടയിലേക്ക് *ഓടിക്കയറി*'),
 dict(id='s2', sc='ask', ml='രവി ചോദിച്ചു, ഒരു ഗ്ലാസ്, വെള്ളം, തരുമോ?', cap='രവി: *ഒരു ഗ്ലാസ് വെള്ളം* തരുമോ?'),
 dict(id='s3', sc='slam', ml='മൊയ്തീൻ വെള്ളം കൊടുത്തില്ല. പകരം, മേശയിൽ ആഞ്ഞടിച്ച്, ഉറക്കെ ഒരു അലർച്ച!', cap='വെള്ളമില്ല! *മേശയിൽ അടി,* ഉറക്കെ *അലർച്ച!*'),
 dict(id='s4', sc='jump', ml='രവി ഞെട്ടിത്തരിച്ചു പോയി!', cap='രവി *ഞെട്ടിത്തരിച്ചു!*'),
 dict(id='s5', sc='thanks', ml='ഒരു നിമിഷം കഴിഞ്ഞ്, രവി ചിരിച്ചു. മൊയ്തീന് നന്ദി പറഞ്ഞു!', cap='രവി *ചിരിച്ചു,* *നന്ദി* പറഞ്ഞു!'),
 dict(id='s6', sc='leave', ml='മൊയ്തീൻ വെള്ളം നീട്ടി. രവി പറഞ്ഞു, ഇനി വേണ്ട! എന്നിട്ട് സന്തോഷത്തോടെ പോയി.', cap='വെള്ളം നീട്ടി – രവി: *ഇനി വേണ്ട!*'),
 dict(id='s7', sc='no', ml='അവർ പരിചയക്കാരല്ല. വഴക്കില്ല. മൊയ്തീന് ദേഷ്യവുമില്ല. ഇത് തമാശയുമല്ല.', cap='*പരിചയമില്ല.* *വഴക്കില്ല.* *ദേഷ്യമില്ല.* *തമാശയല്ല.*'),
 dict(id='q1', sc='night', pre=0.3, ml='എന്തിനാണ് രവി നന്ദി പറഞ്ഞത്?', cap='എന്തിനാണ് രവി *നന്ദി* പറഞ്ഞത്?'),
 dict(id='th', sc='think', ml='ഉത്തരം ആലോചിക്കൂ!', cap='ഉത്തരം *ആലോചിക്കൂ...*', post=4.3),
 dict(id='c1', sc='cta', ml='നിങ്ങളുടെ ഉത്തരം കമന്റ് ചെയ്യൂ!', cap='*ഉത്തരം* കമന്റ് ചെയ്യൂ!'),
 dict(id='c2', sc='share', ml='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന കൂട്ടുകാരന് അയക്കൂ!', cap='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന *കൂട്ടുകാരന്* അയക്കൂ!'),
 dict(id='c3', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', cap='കൂടുതൽ രഹസ്യങ്ങൾക്ക് *ഫോളോ* ചെയ്യൂ!', post=0.5),
]

def draw_factory(tl):
    def draw(ctx, t):
        i = 0
        for j, b in enumerate(tl.beats):
            if t >= b['t0'] - 0.12: i = j
        b = tl.beats[i]; t0, t1 = b['t0'], b['t1']; sc = b['sc']; d = t1 - t0
        z = 1.0 + 0.07*(1 - sprog(t, t0-0.12, 0.35)) + 0.02*prog(t, t0, d+0.5)
        shake = 0.0
        if sc == 'slam':
            ts = t0 + d*0.5
            if ts <= t < ts + 0.45: shake = 18*math.sin((t - ts)*70)*(1 - (t - ts)/0.45)
        ctx.save(); ctx.translate(W/2 + shake, H*0.4); ctx.scale(z, z); ctx.translate(-W/2, -H*0.4)
        if sc == 'road':
            ctx.set_source_surface(B.bg('road')); ctx.paint(); bokeh(ctx, t)
            MS.bulb(ctx, W/2, 420, prog(t, t0+0.1, 0.4), t)
            for k, (qx, qy) in enumerate(((150, 360), (930, 340), (200, 760), (880, 760))):
                text(ctx, '?', qx, qy + 12*math.sin(t*4+k), 130, '#ffffff', alpha=prog(t, t0+0.3+k*0.1, 0.2))
        elif sc == 'town':
            ctx.set_source_surface(shop_bg()); ctx.paint()
            moideen(ctx, MX, t)
            counter_front(ctx)
            ps = sprog(t, t0 + 0.2, d*0.6)
            ravi(ctx, lerp(-220, RX, ps), FLOOR + 40, 1.05, t, arm=0.4*math.sin(t*12)*(1 - ps), walk=1 - ps)
            chip(ctx, W/2, 200, 'തലശ്ശേരി', prog(t, t0 + 0.15, 0.3), '#d9283b', size=58)
            chip(ctx, RX, 430, 'രവി', prog(t, t0 + d*0.55, 0.3), '#c0502a', size=52)
            chip(ctx, MX, 340, 'മൊയ്തീൻ', prog(t, t0 + d*0.35, 0.3), '#1f6a4a', size=52)
            sweat(ctx, lerp(-220, RX, ps) + 70, FLOOR + 40 - 500, prog(t, t0 + 0.3, 1.0))
        elif sc == 'ask':
            ctx.set_source_surface(shop_bg()); ctx.paint()
            ctx.save(); zz = lerp(1.15, 1.25, sprog(t, t0, d)); ctx.translate(600, 820); ctx.scale(zz, zz); ctx.translate(-560, -820)
            moideen(ctx, MX, t)
            counter_front(ctx)
            ravi(ctx, RX + 60, FLOOR + 40, 1.05, t, talk=0.7*abs(math.sin(t*10)) if (t - t0) < d*0.85 else 0.0)
            ctx.restore()
            bubble_talk(ctx, 380, 250, 'ഒരു ഗ്ലാസ് വെള്ളം?', prog(t, t0 + 0.4, 0.3), tail=1)
            glass(ctx, 900, 330, 1.2, True, prog(t, t0 + d*0.5, 0.3))
            text(ctx, '?', 990, 230, 110, '#2b2622', alpha=prog(t, t0 + d*0.6, 0.2))
        elif sc == 'slam':
            ctx.set_source_surface(shop_bg()); ctx.paint()
            ts = t0 + d*0.5
            arm = 1.0 if t < ts else max(0.0, 1 - (t - ts)*6)
            ctx.save(); ctx.translate(620, 860); ctx.scale(1.2, 1.2); ctx.translate(-620, -860)
            moideen(ctx, MX, t, arm=arm, talk=0.9*abs(math.sin(t*12)) if t > ts else 0.0)
            counter_front(ctx, shake=0)
            ravi(ctx, RX + 60, FLOOR + 40, 1.05, t)
            ctx.restore()
            glass(ctx, 220, 300, 1.1, True, prog(t, t0 + 0.1, 0.3)); nosign(ctx, 220, 245, 95, prog(t, t0 + 0.5, 0.3))
            burst(ctx, 600, 905, 130, prog(t, ts, 0.2), 'ഠപ്പ്!')
            bubble_talk(ctx, 740, 260, 'ഹേയ്!!!', prog(t, ts + 0.25, 0.25), col='#d9283b', size=80, tc='#ffffff')
        elif sc == 'jump':
            ctx.set_source_surface(shop_bg()); ctx.paint()
            ctx.save(); zz = 1 + 0.2*sprog(t, t0, 0.5); ctx.translate(W/2, 1100); ctx.scale(zz, zz); ctx.translate(-W/2, -1100)
            sunburst(ctx, W/2, 640, t*3, '#ffcf5a', '#ff8a3c', a=0.45)
            jy = -60*max(0.0, math.sin(min(1.0, (t - t0)/0.5)*math.pi))
            ravi(ctx, W/2, 1180 + jy, 1.45, t, talk=0.9, arm=1.0)
            ctx.restore()
            sweat(ctx, W/2 + 170, 430, prog(t, t0 + 0.3, 1.2))
            for k, (qx, qy) in enumerate(((180, 330), (900, 300))):
                text(ctx, '!', qx, qy + 10*math.sin(t*6 + k), 170, '#2b2622', alpha=prog(t, t0 + 0.1 + k*0.15, 0.2))
        elif sc == 'thanks':
            ctx.set_source_surface(shop_bg()); ctx.paint()
            ctx.save(); ctx.translate(600, 820); ctx.scale(1.18, 1.18); ctx.translate(-600, -820)
            moideen(ctx, MX, t)
            counter_front(ctx)
            ravi(ctx, RX + 60, FLOOR + 40, 1.05, t, talk=0.6*abs(math.sin(t*9)) if (t - t0) > d*0.45 else 0.0, arm=0.6 if (t - t0) > d*0.45 else 0.0)
            ctx.restore()
            chip(ctx, 300, 230, 'ചിരി', prog(t, t0 + d*0.2, 0.3), '#e07a3a', size=56)
            bubble_talk(ctx, 420, 380, 'നന്ദി!', prog(t, t0 + d*0.55, 0.3), col='#2fa86a', size=80, tc='#ffffff', tail=1)
            text(ctx, '?', 880, 330 + 10*math.sin(t*5), 130, '#2b2622', alpha=prog(t, t0 + d*0.7, 0.2))
        elif sc == 'leave':
            ctx.set_source_surface(shop_bg()); ctx.paint()
            moideen(ctx, MX, t, arm=0.55)
            counter_front(ctx)
            glass(ctx, 640, CT_Y - 20, 1.0, True, prog(t, t0 + 0.1, 0.3))
            pw = sprog(t, t0 + d*0.55, d*0.4)
            rx = lerp(RX, -260, pw)
            ravi(ctx, rx, FLOOR + 40, 1.05, t, talk=0.6*abs(math.sin(t*9)) if d*0.25 < (t - t0) < d*0.5 else 0.0, face=1 if pw < 0.05 else -1, walk=pw)
            bubble_talk(ctx, 380, 300, 'ഇനി വേണ്ട!', prog(t, t0 + d*0.3, 0.3) * (1 - prog(t, t0 + d*0.8, 0.2)), tail=1, size=64)
            pill(ctx, 760, 220, 520, 100, '#1f4fa8', 'കുടിച്ചില്ല!', size=58, p=prog(t, t0 + d*0.6, 0.3))
            for k in range(3):
                text(ctx, '♪', rx + 60 + k*40, FLOOR - 560 - k*30 + 8*math.sin(t*5 + k), 60, '#2b2622', alpha=pw*0.9)
        elif sc == 'no':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.9, 1))
            for k, (lab, yy) in enumerate((('പരിചയക്കാരല്ല', 260), ('വഴക്കില്ല', 490), ('ദേഷ്യമില്ല', 720), ('തമാശയല്ല', 950))):
                tv = d*(0.03 + k*0.22)
                chip(ctx, W/2 + 80, yy, lab, prog(t, t0 + tv, 0.3), '#5a4a8a', size=80)
                nosign(ctx, 150, yy, 85, prog(t, t0 + tv + 0.5, 0.3))
        elif sc == 'night':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.8, 1))
            glowq(ctx, W/2, 780, t, prog(t, t0+0.1, 0.45))
        elif sc == 'think':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); ctx.set_source_rgba(0.03, 0.03, 0.1, 0.3); ctx.paint()
            M.bubble(ctx, W/2, 250, 'രവി എന്തിന് നന്ദി പറഞ്ഞു?', 1.0, size=60)
            M.clock5(ctx, W/2, 640, t, b['t1'] + 0.1, r=170)
            pill(ctx, W/2, 960, 640, 100, '#d9483b', 'ആലോചിക്കൂ...', size=58, p=prog(t, t0, 0.3))
        elif sc in ('cta', 'follow'):
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.9, 0.7, 1))
            B.brain(ctx, W/2, 180, 0.8, t)
            PS.comment_box(ctx, 330, 'ഉത്തരം', t, tl.by['c1']['t0'])
            if sc == 'follow':
                PS.follow_btn(ctx, W/2, 820, t, following=(t - t0) > 2.4)
                text(ctx, 'എല്ലാ ദിവസവും പുതിയ കടങ്കഥകൾ', W/2, 1020, 54, '#ffd23f')
            else:
                pill(ctx, W/2, 760, 760, 100, '#2fa86a', 'ഉത്തരം കമന്റ് ചെയ്യൂ!', size=54, p=prog(t, t0+0.2, 0.3))
        elif sc == 'share':
            ctx.set_source_surface(B.bg('road')); ctx.paint(); bokeh(ctx, t)
            for x, (sh, lo), fem in ((300, ('#2fa86a', '#ffd23f'), True), (780, ('#e07a3a', '#f4f1e8'), False)):
                face = 1 if x < W/2 else -1
                M.person(ctx, x, 1090, 1.1, sh, lo, fem, 0, 0.0, face, None, t); cheeks(ctx, x, 1090, 1.1, face)
            for k, x in enumerate((300, 780)): text(ctx, '?', x, 470 + 10*math.sin(t*5+k), 120, '#ffd23f', alpha=prog(t, t0+0.4, 0.2))
        ctx.restore()
        fl = 1 - prog(t, t0 - 0.12, 0.12)
        if 0 < fl < 1 and i: ctx.set_source_rgba(1, 1, 1, 0.25*fl); ctx.paint()
        if b.get('cap'):
            ctx.set_source_rgba(0.02, 0.03, 0.12, 0.5); rrect(ctx, 30, CAP_Y - 85, W - 60, 230, 30); ctx.fill()
            PS.caption(ctx, b['cap'], t, t0, t1, y=CAP_Y, size=76, maxw=980)
    return draw

def sfx_list(tl):
    sfx = []
    for i, b in enumerate(tl.beats):
        t0, d = b['t0'], b['t1'] - b['t0']
        if i: sfx.append((t0-0.12, 'whoosh', 0.5))
        sc = b['sc']
        if b['id'] == 'h1': sfx.append((t0+0.15, 'pop', 0.8))
        if sc == 'town': sfx.append((t0+0.15, 'pop', 0.4)); sfx.append((t0+d*0.35, 'pop', 0.4)); sfx.append((t0+d*0.55, 'pop', 0.4))
        if sc == 'ask': sfx.append((t0+0.4, 'pop', 0.5)); sfx.append((t0+d*0.5, 'pop', 0.4))
        if sc == 'slam': sfx.append((t0+0.5, 'wrong', 0.35)); sfx.append((t0+d*0.5, 'thud', 1.0)); sfx.append((t0+d*0.5+0.25, 'pop', 0.6))
        if sc == 'jump': sfx.append((t0+0.05, 'thud', 0.6))
        if sc == 'thanks': sfx.append((t0+d*0.2, 'pop', 0.4)); sfx.append((t0+d*0.55, 'right', 0.45))
        if sc == 'leave': sfx.append((t0+0.1, 'pop', 0.4)); sfx.append((t0+d*0.3, 'pop', 0.5)); sfx.append((t0+d*0.6, 'pop', 0.5))
        if sc == 'no':
            for k in range(4): sfx.append((t0+d*(0.03+k*0.22), 'pop', 0.5)); sfx.append((t0+d*(0.03+k*0.22)+0.5, 'wrong', 0.4))
        if sc == 'night': sfx.append((t0+0.1, 'thud', 0.6))
        if sc == 'think':
            for k in range(5): sfx.append((b['t1']+0.1+k, 'tick', 0.6))
        if sc == 'cta':
            for k in range(6): sfx.append((t0+0.3+k*0.2, 'tick', 0.25))
        if sc == 'follow': sfx.append((t0+2.4, 'right', 0.5))
    return sfx

if __name__ == '__main__':
    if 'fake' in sys.argv:
        class FT: pass
        tl = FT(); tl.beats = []; tt = 0.15; tl.by = {}
        for b in BEATS:
            b = dict(b); d = 1.5 + len(b['ml'].split())*0.45 + b.get('post', 0)
            b['t0'], b['t1'] = tt, tt + d; tt += d + 0.2; tl.beats.append(b); tl.by[b['id']] = b
        tl.end = tt
    else:
        tl = Timeline(BEATS, lead=0.15, gap=0.2, think=0, spk=NARR)
    total = tl.end + 0.4
    draw = draw_factory(tl)
    print('TOTAL', round(total, 1))
    if 'stills' in sys.argv:
        k = 0
        for b in tl.beats:
            for tt in ((b['t0'] + 0.9, b['t1'] - 0.05) if b['sc'] != 'think' else (b['t1'] + 2.0,)):
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); draw(ctx, tt)
                surf.write_to_png(f'{OUT}/s{k:02d}.png'); k += 1
    else:
        aud = f'{OUT}/{NAME}.wav'; CS.build_mix(aud, tl, sfx_list(tl), total)
        sf.write(f'{OUT}/stem_voice.wav', CS.STEMS[0].astype(np.float32), SR); sf.write(f'{OUT}/stem_bed.wav', CS.STEMS[1].astype(np.float32), SR)
        if 'audio' in sys.argv: sys.exit()
        render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
