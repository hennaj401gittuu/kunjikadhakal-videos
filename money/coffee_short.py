"""9:16 STORY RIDDLE Short for Kandupidi (12 Dec 2026, run A). All on-screen text Malayalam.
Riddle: Kozhikode coffee shop. Coffee comes WITHOUT sugar; Shaji puts two spoons of sugar in himself and stirs.
Before he drinks he finds a fly in it. Waiter Babu takes the cup inside and brings back "a new coffee". Shaji sips once
and says "This is my OLD coffee! You only took out the fly!" He was right. All cups identical, no mark, still hot,
Shaji never saw the kitchen. How did he know?
ANSWER (hidden, coffee_verify.py): it was already sweet - a new coffee would have come without sugar.
python3 coffee_short.py stills | fake stills | audio | render"""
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
import hiccup_short as HS
from wd import text, text_w, pill, render_raw
from pz import NARR, MALE, Timeline, clamp, prog, sprog, back, hexc, rrect, lerp, SR, voice, wav_dur
import numpy as np, soundfile as sf
W, H = 1080, 1920
OUT = '/home/claude/money/outs_coffee'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_The_Same_Coffee_Mini'
grad, palm, bokeh, sunburst, chip, nosign, glowq, sweat, cheeks = B.grad, B.palm, B.bokeh, B.sunburst, B.chip, B.nosign, B.glowq, B.sweat, B.cheeks
SHAJI = ('#2f6fd0', '#3a3a50')      # blue shirt, dark trousers
BABU = ('#f4f1e8', '#7a1f2a')       # white shirt + maroon mundu
CAP_Y = 1250
FLOOR = 1150
CT_X0, CT_X1, CT_Y = 60, 700, 930   # cafe table (Shaji stands behind its right end)
SX, BX = 470, 860
_bgc = {}

def cafe_bg():
    """Kozhikode coffee shop, evening: tiled roof, Malayalam board, ceiling fan, coffee machine, framed picture."""
    if 'c' in _bgc: return _bgc['c']
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ctx.set_source(grad(ctx, 0, 700, '#ff9a7a', '#ffe0b8')); ctx.paint()
    ctx.arc(880, 230, 80, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff2d0')); ctx.fill()
    ctx.arc(880, 230, 120, 0, 2*math.pi); ctx.set_source_rgba(1, 0.95, 0.85, 0.3); ctx.fill()
    for (px, py, s) in ((40, 560, 0.85), (1040, 560, 0.9)): palm(ctx, px, py, s, '#2c5a44')
    ctx.rectangle(80, 520, W - 160, FLOOR - 520); ctx.set_source(grad(ctx, 520, FLOOR, '#f4e2c0', '#e2c490')); ctx.fill()
    ctx.move_to(30, 560); ctx.line_to(140, 380); ctx.line_to(W - 140, 380); ctx.line_to(W - 30, 560); ctx.close_path()
    ctx.set_source(grad(ctx, 380, 560, '#b8522c', '#86361c')); ctx.fill()
    for k in range(9):
        yy = 395 + k*19; ctx.move_to(30 + (560 - yy)*0.61, yy); ctx.line_to(W - 30 - (560 - yy)*0.61, yy)
        ctx.set_source_rgba(0.35, 0.12, 0.05, 0.35); ctx.set_line_width(3); ctx.stroke()
    rrect(ctx, 200, 575, W - 400, 105, 12); ctx.set_source_rgba(*hexc('#5a2e1a')); ctx.fill()
    ctx.set_source_rgba(1, 0.85, 0.5, 1); ctx.set_line_width(5); rrect(ctx, 210, 585, W - 420, 85, 9); ctx.stroke()
    mltext.draw(ctx, 'ബാബു കോഫി ഹൗസ്', W/2, 628, 54, color=(1, 0.95, 0.85), stroke=None, max_w=W - 460)
    # interior
    ctx.rectangle(130, 700, W - 260, FLOOR - 700); ctx.set_source(grad(ctx, 700, FLOOR, '#6a4430', '#3e2818')); ctx.fill()
    # kitchen doorway (dark, curtain) on the right
    rrect(ctx, 760, 740, 190, 410, 8); ctx.set_source_rgba(0.12, 0.07, 0.04, 1); ctx.fill()
    for k in range(6):
        ctx.rectangle(764 + k*31, 744, 27, 150); ctx.set_source_rgba(*hexc('#c0392b' if k % 2 else '#e6b040')); ctx.fill()
    mltext.draw(ctx, 'അടുക്കള', 855, 920, 36, color=(1, 0.9, 0.7), stroke=None, max_w=170)
    # framed picture + shelf with steel tumblers
    rrect(ctx, 190, 745, 150, 110, 6); ctx.set_source_rgba(*hexc('#c48a52')); ctx.fill()
    ctx.rectangle(202, 757, 126, 86); ctx.set_source(grad(ctx, 757, 843, '#7cc0e0', '#3a8a5a')); ctx.fill()
    ctx.rectangle(400, 800, 300, 10); ctx.set_source_rgba(*hexc('#8a5a34')); ctx.fill()
    for k in range(6):
        rrect(ctx, 415 + k*48, 760, 30, 40, 4); ctx.set_source_rgba(0.85, 0.88, 0.92, 0.9); ctx.fill()
    # ceiling fan
    ctx.rectangle(W/2 - 4, 690, 8, 30); ctx.set_source_rgba(0.2, 0.2, 0.2, 1); ctx.fill()
    ctx.rectangle(0, FLOOR, W, H - FLOOR); ctx.set_source(grad(ctx, FLOOR, H, '#a89a86', '#6e6454')); ctx.fill()
    for k in range(8):
        ctx.move_to(k*160 - 80, FLOOR); ctx.line_to(k*200 - 300, H); ctx.set_source_rgba(0, 0, 0, 0.08); ctx.set_line_width(4); ctx.stroke()
    _bgc['c'] = surf
    return surf

def fan(ctx, t):
    ctx.save(); ctx.translate(W/2, 722)
    ctx.save(); ctx.scale(1, 0.22)
    for k in range(3):
        a = t*9 + k*2*math.pi/3
        ctx.move_to(0, 0); ctx.line_to(170*math.cos(a - 0.12), 170*math.sin(a - 0.12)); ctx.line_to(170*math.cos(a + 0.12), 170*math.sin(a + 0.12)); ctx.close_path()
        ctx.set_source_rgba(0.85, 0.85, 0.8, 0.8); ctx.fill()
    ctx.restore()
    ctx.arc(0, 0, 16, 0, 2*math.pi); ctx.set_source_rgba(0.3, 0.3, 0.3, 1); ctx.fill(); ctx.restore()

def table_front(ctx, cup=None):
    ctx.rectangle(CT_X0, CT_Y, CT_X1 - CT_X0, FLOOR - CT_Y); ctx.set_source(grad(ctx, CT_Y, FLOOR, '#8a5430', '#5e3418')); ctx.fill()
    ctx.rectangle(CT_X0 - 15, CT_Y - 18, CT_X1 - CT_X0 + 30, 22); ctx.set_source_rgba(*hexc('#c48a52')); ctx.fill()
    for k in range(3): ctx.rectangle(CT_X0 + 40 + k*205, CT_Y + 30, 170, FLOOR - CT_Y - 60); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()
    sugar_pot(ctx, 150, CT_Y - 18, 0.8)

def sugar_pot(ctx, x, y, s=1.0, lid=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    g = cairo.LinearGradient(-55, 0, 55, 0)
    for o, c in ((0, '#9aa0aa'), (0.4, '#f4f6fa'), (1, '#7a7e88')): g.add_color_stop_rgba(o, *hexc(c))
    ctx.move_to(-50, 0); ctx.curve_to(-62, -60, -55, -95, -45, -100); ctx.line_to(45, -100); ctx.curve_to(55, -95, 62, -60, 50, 0); ctx.close_path()
    ctx.set_source(g); ctx.fill()
    if lid:
        ctx.save(); ctx.translate(0, -102); ctx.scale(1, 0.3); ctx.arc(0, 0, 48, 0, 2*math.pi); ctx.restore(); ctx.set_source(g); ctx.fill()
        ctx.arc(0, -112, 9, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#6a6e78')); ctx.fill()
    else:
        ctx.save(); ctx.translate(0, -100); ctx.scale(1, 0.3); ctx.arc(0, 0, 44, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        rnd = random.Random(2)
        for k in range(30): ctx.rectangle(rnd.uniform(-36, 36), -100 + rnd.uniform(-9, 9), 3, 3); ctx.set_source_rgba(0.8, 0.82, 0.85, 1); ctx.fill()
    mltext.draw(ctx, 'പഞ്ചസാര', 0, -45, 24, color=(0.25, 0.25, 0.3), stroke=None, max_w=90)
    ctx.restore()

def cup(ctx, x, y, s=1.0, p=1.0, fly=False, steam=0.0, t=0.0, swirl=0.0, glow=0.0):
    """white coffee cup on a saucer, top-ish 3/4 view. (x,y)=saucer centre bottom."""
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p)*s; ctx.scale(sc, sc)
    if glow > 0:
        rg = cairo.RadialGradient(0, -60, 10, 0, -60, 220); rg.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.6*glow); rg.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
        ctx.set_source(rg); ctx.arc(0, -60, 220, 0, 2*math.pi); ctx.fill()
    ctx.save(); ctx.scale(1, 0.28); ctx.arc(0, -10, 150, 0, 2*math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc('#e8e4dc')); ctx.fill()
    ctx.save(); ctx.scale(1, 0.28); ctx.arc(0, -18, 128, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(*hexc('#f8f6f2')); ctx.fill()
    # body
    g = cairo.LinearGradient(-90, 0, 90, 0)
    for o, c in ((0, '#cfcac0'), (0.35, '#ffffff'), (0.75, '#f0ece4'), (1, '#b8b2a6')): g.add_color_stop_rgba(o, *hexc(c))
    ctx.move_to(-92, -150); ctx.curve_to(-92, -40, -60, -10, 0, -10); ctx.curve_to(60, -10, 92, -40, 92, -150); ctx.close_path()
    ctx.set_source(g); ctx.fill()
    # handle
    ctx.arc(108, -100, 34, -math.pi*0.55, math.pi*0.55); ctx.set_source_rgba(*hexc('#e6e2da')); ctx.set_line_width(16); ctx.stroke()
    # blue band
    ctx.move_to(-90, -122); ctx.curve_to(-50, -112, 50, -112, 90, -122); ctx.set_source_rgba(*hexc('#2f6fd0')); ctx.set_line_width(6); ctx.stroke()
    # rim + coffee
    ctx.save(); ctx.translate(0, -150); ctx.scale(1, 0.3); ctx.arc(0, 0, 92, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(*hexc('#f6f3ee')); ctx.fill()
    ctx.save(); ctx.translate(0, -148); ctx.scale(1, 0.3); ctx.arc(0, 0, 80, 0, 2*math.pi); ctx.restore()
    rg = cairo.RadialGradient(-20, -150, 5, 0, -148, 85); rg.add_color_stop_rgba(0, *hexc('#8a5a32')); rg.add_color_stop_rgba(1, *hexc('#4a2a14'))
    ctx.set_source(rg); ctx.fill()
    if swirl > 0:
        ctx.save(); ctx.translate(0, -148); ctx.scale(1, 0.3)
        for k in range(3):
            a0 = t*8 + k*2.1; ctx.arc(0, 0, 25 + k*17, a0, a0 + 2.2); ctx.set_source_rgba(0.85, 0.65, 0.45, 0.7*swirl); ctx.set_line_width(5); ctx.stroke()
        ctx.restore()
    if fly: draw_fly(ctx, 18, -150, 0.9, t, wet=True)
    if steam > 0:
        for k in range(3):
            ctx.move_to(-40 + k*40, -190)
            for j in range(1, 9):
                yy = -190 - j*16; xx = -40 + k*40 + 14*math.sin(t*3 + j*0.8 + k)
                ctx.line_to(xx, yy)
            ctx.set_source_rgba(1, 1, 1, 0.45*steam); ctx.set_line_width(9); ctx.stroke()
    ctx.restore()

def draw_fly(ctx, x, y, s, t, wet=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    flap = 0.25*math.sin(t*40) if not wet else 0.0
    for side in (-1, 1):
        ctx.save(); ctx.rotate(side*(0.5 + flap)); ctx.scale(1, 0.5)
        ctx.arc(side*22, -10, 20, 0, 2*math.pi); ctx.restore()
        ctx.set_source_rgba(0.85, 0.92, 1, 0.75); ctx.fill_preserve(); ctx.set_source_rgba(0.2, 0.25, 0.3, 0.8); ctx.set_line_width(2); ctx.stroke()
    ctx.save(); ctx.scale(1, 0.7); ctx.arc(0, 0, 15, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(0.1, 0.1, 0.12, 1); ctx.fill()
    ctx.arc(0, -15, 9, 0, 2*math.pi); ctx.fill()
    for side in (-1, 1):
        ctx.arc(side*5, -18, 4, 0, 2*math.pi); ctx.set_source_rgba(0.7, 0.1, 0.1, 1); ctx.fill()
    for side in (-1, 1):
        for k in range(3):
            ctx.move_to(side*8, -4 + k*6); ctx.line_to(side*22, 2 + k*9); ctx.set_source_rgba(0.1, 0.1, 0.12, 1); ctx.set_line_width(2.5); ctx.stroke()
    ctx.restore()

def spoon(ctx, x, y, ang, s=1.0, sugar=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    g = cairo.LinearGradient(0, -10, 0, 10); g.add_color_stop_rgba(0, *hexc('#f2f4f8')); g.add_color_stop_rgba(1, *hexc('#8a8e98'))
    ctx.rectangle(0, -6, 150, 12); ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.translate(-20, 0); ctx.scale(1.4, 1); ctx.arc(0, 0, 22, 0, 2*math.pi); ctx.restore(); ctx.set_source(g); ctx.fill()
    if sugar:
        rnd = random.Random(5)
        ctx.save(); ctx.translate(-20, -6); ctx.scale(1.3, 0.6); ctx.arc(0, 0, 20, math.pi, 2*math.pi); ctx.restore(); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ctx.restore()

def shaji(ctx, x, y, s, t, talk=0.0, arm=0.0, face=1, walk=0.0):
    M.person(ctx, x, y, s, SHAJI[0], SHAJI[1], False, talk, arm, face, None, t*(1 + 3*walk)); cheeks(ctx, x, y, s, face)

def babu(ctx, x, t, arm=0.0, talk=0.0, face=-1, walk=0.0, s=1.0, y=None):
    y = FLOOR - 10 if y is None else y
    M.person(ctx, x, y, s, BABU[0], BABU[1], False, talk, arm, face, None, t*(1 + 3*walk))
    HS.towel(ctx, x, y, s, face); cheeks(ctx, x, y, s, face)
    hy = y - 430*s
    ctx.move_to(x + face*10*s - 26*s, hy + 25*s); ctx.curve_to(x + face*10*s - 8*s, hy + 14*s, x + face*10*s + 8*s, hy + 14*s, x + face*10*s + 26*s, hy + 25*s)
    ctx.set_source_rgba(0.12, 0.08, 0.05, 1); ctx.set_line_width(9*s); ctx.stroke()

def tray_cup(ctx, x, y, p=1.0, t=0.0, fly=False):
    """small cup carried by Babu"""
    cup(ctx, x, y, 0.45, p, fly=fly, steam=1.0, t=t)

# ------------------------------------------------------------------ beats
BEATS = [
 dict(id='h1', sc='road', ml='ബുദ്ധിയുള്ളവർ മാത്രം ഇത് കാണുക!', cap='*ബുദ്ധിയുള്ളവർ* മാത്രം ഇത് *കാണുക!*'),
 dict(id='s1', sc='cafe', ml='കോഴിക്കോട്. ഷാജി, ബാബുവിന്റെ കാപ്പിക്കടയിൽ ഒരു കാപ്പി ചോദിച്ചു.', cap='*കോഴിക്കോട്* – ഷാജി ഒരു *കാപ്പി* ചോദിച്ചു'),
 dict(id='s2', sc='serve', ml='ഇവിടെ, കാപ്പി പഞ്ചസാരയില്ലാതെയാണ് തരുന്നത്.', cap='ഇവിടെ കാപ്പി *പഞ്ചസാരയില്ലാതെ*'),
 dict(id='s3', sc='sugar', ml='ഷാജി തന്നെ, രണ്ട് സ്പൂൺ പഞ്ചസാരയിട്ട്, നന്നായി ഇളക്കി.', cap='ഷാജി *രണ്ട് സ്പൂൺ* പഞ്ചസാരയിട്ട് *ഇളക്കി*'),
 dict(id='s4', sc='fly', ml='കുടിക്കാൻ എടുത്തപ്പോൾ, കാപ്പിയിൽ ഒരു ഈച്ച!', cap='കാപ്പിയിൽ ഒരു *ഈച്ച!*'),
 dict(id='s5', sc='call', ml='ഷാജി ബാബുവിനെ വിളിച്ചു. ബാബു, കപ്പുമായി അടുക്കളയിലേക്ക് പോയി.', cap='ബാബു കപ്പുമായി *അടുക്കളയിലേക്ക്*'),
 dict(id='s6', sc='back', ml='ഉടനെ തിരിച്ചുവന്നു. ഇതാ, പുതിയ കാപ്പി!', cap='ബാബു: ഇതാ, *പുതിയ കാപ്പി!*', spk=MALE),
 dict(id='s7', sc='sip', ml='ഷാജി ഒരു തുള്ളി കുടിച്ചു. എന്നിട്ട് പറഞ്ഞു, ഇത് എന്റെ പഴയ കാപ്പി തന്നെ!', cap='ഇത് എന്റെ *പഴയ കാപ്പി* തന്നെ!'),
 dict(id='s8', sc='shock', ml='ബാബു ഞെട്ടി! അത് സത്യമായിരുന്നു.', cap='ബാബു *ഞെട്ടി!* അത് *സത്യമായിരുന്നു*'),
 dict(id='s9', sc='no', ml='കപ്പുകൾ എല്ലാം ഒരുപോലെ. അടയാളമില്ല. കാപ്പിക്ക് ചൂടുമുണ്ട്. ഷാജി അടുക്കള കണ്ടില്ല.', cap='*ഒരുപോലെ.* *അടയാളമില്ല.* *ചൂടുണ്ട്.* *കണ്ടില്ല.*'),
 dict(id='q1', sc='night', pre=0.3, ml='ഷാജിക്ക് എങ്ങനെ മനസ്സിലായി?', cap='ഷാജിക്ക് എങ്ങനെ *മനസ്സിലായി?*'),
 dict(id='th', sc='think', ml='ഉത്തരം ആലോചിക്കൂ!', cap='ഉത്തരം *ആലോചിക്കൂ...*', post=4.3),
 dict(id='c1', sc='cta', ml='നിങ്ങളുടെ ഉത്തരം കമന്റ് ചെയ്യൂ!', cap='*ഉത്തരം* കമന്റ് ചെയ്യൂ!'),
 dict(id='c3', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', cap='കൂടുതൽ രഹസ്യങ്ങൾക്ക് *ഫോളോ* ചെയ്യൂ!', post=0.5),
]

class TL:
    """Timeline with a per-beat speaker (Babu's line = MALE)."""
    def __init__(self, beats, lead=0.15, gap=0.2):
        t = lead; self.beats = beats; self.by = {}
        for b in beats:
            t += b.get('pre', 0)
            b['wav'] = voice(b['ml'], b.get('spk', NARR)); b['d'] = wav_dur(b['wav'])
            b['t0'] = t; b['t1'] = t + b['d']; t = b['t1'] + gap + b.get('post', 0); self.by[b['id']] = b
        self.end = t

def draw_factory(tl):
    def draw(ctx, t):
        i = 0
        for j, b in enumerate(tl.beats):
            if t >= b['t0'] - 0.12: i = j
        b = tl.beats[i]; t0, t1 = b['t0'], b['t1']; sc = b['sc']; d = t1 - t0
        z = 1.0 + 0.07*(1 - sprog(t, t0-0.12, 0.35)) + 0.02*prog(t, t0, d+0.5)
        ctx.save(); ctx.translate(W/2, H*0.4); ctx.scale(z, z); ctx.translate(-W/2, -H*0.4)
        if sc == 'road':
            ctx.set_source_surface(B.bg('road')); ctx.paint(); bokeh(ctx, t)
            MS.bulb(ctx, W/2, 420, prog(t, t0+0.1, 0.4), t)
            for k, (qx, qy) in enumerate(((150, 360), (930, 340), (200, 760), (880, 760))):
                text(ctx, '?', qx, qy + 12*math.sin(t*4+k), 130, '#ffffff', alpha=prog(t, t0+0.3+k*0.1, 0.2))
        elif sc == 'cafe':
            ctx.set_source_surface(cafe_bg()); ctx.paint(); fan(ctx, t)
            ps = sprog(t, t0 + 0.2, d*0.5)
            shaji(ctx, lerp(-220, SX, ps), FLOOR + 40, 1.05, t, walk=1 - ps, talk=0.6*abs(math.sin(t*9)) if ps >= 1 else 0.0)
            babu(ctx, BX, t)
            table_front(ctx)
            chip(ctx, W/2, 200, 'കോഴിക്കോട്', prog(t, t0 + 0.15, 0.3), '#d9283b', size=58)
            chip(ctx, 300, 330, 'ഷാജി', prog(t, t0 + d*0.5, 0.3), '#2f6fd0', size=52)
            chip(ctx, BX, 330, 'ബാബു', prog(t, t0 + d*0.3, 0.3), '#7a1f2a', size=52)
            HS.bubble_talk(ctx, 560, 470, 'ഒരു കാപ്പി!', prog(t, t0 + d*0.7, 0.3), tail=-1, size=60)
        elif sc == 'serve':
            ctx.set_source_surface(cafe_bg()); ctx.paint(); fan(ctx, t)
            pw = sprog(t, t0, d*0.45)
            bx = lerp(BX, 650, pw)
            shaji(ctx, SX, FLOOR + 40, 1.05, t)
            babu(ctx, bx, t, arm=0.6, walk=pw*(1 - pw)*4)
            table_front(ctx)
            cup(ctx, 300, CT_Y - 16, 0.65, prog(t, t0 + d*0.45, 0.3), steam=1.0, t=t)
            pill(ctx, W/2, 230, 820, 110, '#5a2e1a', 'പഞ്ചസാര ഇല്ലാതെ', size=60, p=prog(t, t0 + d*0.35, 0.3))
            sugar_pot(ctx, 880, 470, 1.4); nosign(ctx, 880, 410, 100, prog(t, t0 + d*0.55, 0.3))
        elif sc == 'sugar':
            # close-up on the cup: two spoons of sugar, then stirring
            ctx.set_source_surface(cafe_bg()); ctx.paint(); ctx.set_source_rgba(0.05, 0.03, 0.02, 0.55); ctx.paint()
            ctx.rectangle(0, 820, W, 400); ctx.set_source(grad(ctx, 820, 1220, '#a8683a', '#6e3e1c')); ctx.fill()
            cup(ctx, W/2, 1000, 1.9, 1.0, steam=1.0, t=t, swirl=prog(t, t0 + d*0.62, 0.3))
            sugar_pot(ctx, 170, 1040, 1.3, lid=False)
            for k in range(2):
                ts = t0 + 0.2 + k*d*0.28
                ph = prog(t, ts, d*0.25)
                if 0 < ph < 1:
                    sx = lerp(190, W/2 - 20, sprog(t, ts, d*0.15)); sy = lerp(880, 660, math.sin(ph*math.pi)) if ph < 0.6 else lerp(660, 690, (ph - 0.6)/0.4)
                    spoon(ctx, sx, sy, -0.5 + ph*0.8, 1.2, sugar=ph < 0.65)
                cnt = 1 + k
                if t >= ts + d*0.2: chip(ctx, 330 + k*170, 300, str(cnt), prog(t, ts + d*0.2, 0.25), '#2fa86a', size=80)
            if t > t0 + d*0.62:
                a = (t - t0)*7
                spoon(ctx, W/2 + 55*math.cos(a), 690 + 16*math.sin(a), -1.2, 1.2, sugar=False)
                chip(ctx, W/2 + 260, 470, 'ഇളക്കി', prog(t, t0 + d*0.62, 0.3), '#e07a3a', size=60)
        elif sc == 'fly':
            ctx.set_source_surface(cafe_bg()); ctx.paint(); ctx.set_source_rgba(0.05, 0.03, 0.02, 0.6); ctx.paint()
            ctx.rectangle(0, 820, W, 400); ctx.set_source(grad(ctx, 820, 1220, '#a8683a', '#6e3e1c')); ctx.fill()
            zz = lerp(1.9, 2.6, sprog(t, t0, d*0.6))
            cup(ctx, W/2, 1000 + (zz - 1.9)*120, zz, 1.0, fly=True, steam=0.7, t=t)
            fy = 1000 + (zz - 1.9)*120 - 150*zz
            ctx.arc(W/2 + 18*zz, fy, 70, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d9283b')); ctx.set_line_width(8)
            if t > t0 + d*0.5: ctx.stroke()
            else: ctx.new_path()
            HS.burst(ctx, 820, 300, 120, prog(t, t0 + d*0.45, 0.2), 'ഈച്ച!')
        elif sc == 'call':
            ctx.set_source_surface(cafe_bg()); ctx.paint(); fan(ctx, t)
            pw = sprog(t, t0 + d*0.45, d*0.5)
            bx = lerp(650, 1000, pw)
            shaji(ctx, SX, FLOOR + 40, 1.05, t, talk=0.8*abs(math.sin(t*11)) if (t - t0) < d*0.45 else 0.0, arm=0.9 if (t - t0) < d*0.45 else 0.0)
            babu(ctx, bx, t, arm=0.6, walk=pw, face=1 if pw > 0.05 else -1, talk=0.0)
            table_front(ctx)
            if pw < 0.05: cup(ctx, 300, CT_Y - 16, 0.65, 1.0, fly=True, steam=0.8, t=t)
            else: tray_cup(ctx, bx + 120, FLOOR - 330, 1.0, t, fly=True)
            HS.bubble_talk(ctx, 360, 360, 'ബാബൂ!!', prog(t, t0 + 0.2, 0.25) * (1 - prog(t, t0 + d*0.5, 0.2)), col='#d9283b', size=76, tc='#ffffff', tail=-1)
            pill(ctx, 860, 640, 330, 90, '#2b2622', 'അടുക്കള', size=50, p=prog(t, t0 + d*0.6, 0.3))
        elif sc == 'back':
            ctx.set_source_surface(cafe_bg()); ctx.paint(); fan(ctx, t)
            pw = sprog(t, t0, d*0.45)
            bx = lerp(1000, 650, pw)
            shaji(ctx, SX, FLOOR + 40, 1.05, t, arm=0.0)
            babu(ctx, bx, t, arm=0.6, walk=pw*(1 - pw)*4, talk=0.7*abs(math.sin(t*10)) if pw >= 1 else 0.0)
            table_front(ctx)
            if pw < 1: tray_cup(ctx, bx - 120, FLOOR - 330, 1.0, t)
            else: cup(ctx, 300, CT_Y - 16, 0.65, 1.0, steam=1.0, t=t)
            HS.bubble_talk(ctx, 700, 380, 'പുതിയ കാപ്പി!', prog(t, t0 + d*0.5, 0.3), col='#2fa86a', size=64, tc='#ffffff', tail=1)
        elif sc == 'sip':
            ctx.set_source_surface(cafe_bg()); ctx.paint()
            ctx.save(); ctx.translate(470, 900); zz = lerp(1.25, 1.4, sprog(t, t0, d)); ctx.scale(zz, zz); ctx.translate(-470, -900)
            sip = (t - t0) < d*0.3
            shaji(ctx, SX, FLOOR + 40, 1.05, t, arm=1.0 if sip else 0.0, talk=0.8*abs(math.sin(t*10)) if (t - t0) > d*0.32 else 0.0)
            babu(ctx, 650, t)
            table_front(ctx)
            if sip: cup(ctx, SX + 70, FLOOR + 40 - 420, 0.42, 1.0, steam=0.8, t=t)
            else: cup(ctx, 330, CT_Y - 16, 0.65, 1.0, steam=1.0, t=t)
            ctx.restore()
            HS.bubble_talk(ctx, W/2, 250, 'ഇത് എന്റെ പഴയ കാപ്പി!', prog(t, t0 + d*0.35, 0.3), col='#ffffff', size=60, tail=-1)
            draw_fly(ctx, 880, 470 + 10*math.sin(t*5), 1.6, t)
            nosign(ctx, 880, 470, 90, prog(t, t0 + d*0.7, 0.3))
        elif sc == 'shock':
            ctx.set_source_surface(cafe_bg()); ctx.paint()
            ctx.save(); zz = 1 + 0.2*sprog(t, t0, 0.5); ctx.translate(W/2, 1100); ctx.scale(zz, zz); ctx.translate(-W/2, -1100)
            sunburst(ctx, W/2, 640, t*3, '#ffcf5a', '#ff8a3c', a=0.45)
            jy = -50*max(0.0, math.sin(min(1.0, (t - t0)/0.5)*math.pi))
            babu(ctx, W/2, t, arm=1.0, talk=0.9, face=1, s=1.4, y=1180 + jy)
            ctx.restore()
            sweat(ctx, W/2 + 170, 430, prog(t, t0 + 0.3, 1.2))
            chip(ctx, W/2, 230, 'സത്യം!', prog(t, t0 + d*0.5, 0.3), '#2fa86a', size=70)
        elif sc == 'no':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.9, 1))
            labs = (('കപ്പുകൾ ഒരുപോലെ', 260, '#5a4a8a', False), ('അടയാളമില്ല', 490, '#5a4a8a', True),
                    ('ഇപ്പോഴും ചൂടുണ്ട്', 720, '#c0502a', False), ('അടുക്കള കണ്ടില്ല', 950, '#5a4a8a', True))
            for k, (lab, yy, col, ns) in enumerate(labs):
                tv = d*(0.03 + k*0.23)
                chip(ctx, W/2 + 90, yy, lab, prog(t, t0 + tv, 0.3), col, size=72)
                if k == 0:
                    for j in range(3): cup(ctx, 70 + j*70, yy + 50, 0.32, prog(t, t0 + tv + 0.2, 0.3))
                elif k == 2: cup(ctx, 150, yy + 55, 0.45, prog(t, t0 + tv + 0.2, 0.3), steam=1.0, t=t)
                else: nosign(ctx, 150, yy, 85, prog(t, t0 + tv + 0.5, 0.3))
        elif sc == 'night':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.8, 1))
            glowq(ctx, W/2, 700, t, prog(t, t0+0.1, 0.45))
            cup(ctx, W/2, 1130, 0.7, prog(t, t0 + 0.3, 0.3), steam=1.0, t=t)
        elif sc == 'think':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); ctx.set_source_rgba(0.03, 0.03, 0.1, 0.3); ctx.paint()
            M.bubble(ctx, W/2, 250, 'ഷാജിക്ക് എങ്ങനെ മനസ്സിലായി?', 1.0, size=60)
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
        if sc == 'cafe': sfx.append((t0+0.15, 'pop', 0.4)); sfx.append((t0+d*0.3, 'pop', 0.4)); sfx.append((t0+d*0.5, 'pop', 0.4)); sfx.append((t0+d*0.7, 'pop', 0.4))
        if sc == 'serve': sfx.append((t0+d*0.35, 'pop', 0.4)); sfx.append((t0+d*0.45, 'pop', 0.5)); sfx.append((t0+d*0.55, 'wrong', 0.35))
        if sc == 'sugar':
            for k in range(2): sfx.append((t0+0.2+k*d*0.28+d*0.2, 'pop', 0.5))
            sfx.append((t0+d*0.62, 'pop', 0.4))
        if sc == 'fly': sfx.append((t0+d*0.45, 'thud', 0.8)); sfx.append((t0+d*0.5, 'wrong', 0.4))
        if sc == 'call': sfx.append((t0+0.2, 'pop', 0.6))
        if sc == 'back': sfx.append((t0+d*0.5, 'pop', 0.5))
        if sc == 'sip': sfx.append((t0+d*0.35, 'pop', 0.6)); sfx.append((t0+d*0.7, 'wrong', 0.4))
        if sc == 'shock': sfx.append((t0+0.05, 'thud', 0.6)); sfx.append((t0+d*0.5, 'right', 0.45))
        if sc == 'no':
            for k in range(4): sfx.append((t0+d*(0.03+k*0.23), 'pop', 0.5)); sfx.append((t0+d*(0.03+k*0.23)+0.5, 'wrong', 0.3))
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
        tl = TL(BEATS)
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
