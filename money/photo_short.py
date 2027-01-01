"""9:16 STORY RIDDLE Short for Kandupidi (1 Jan 2027, run A). All on-screen text Malayalam.
Riddle: Thrissur village. For 25 years Prakashan has gone to every wedding in the village (300 weddings),
always standing right in front of the bride and groom. Yet he is in not ONE photo of the 300 wedding albums.
Not hiding, not cut out, face not covered. How?
ANSWER (hidden, photo_verify.py): he is the wedding photographer - he takes the photos.
python3 photo_short.py stills | fake stills | audio | render"""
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
from pz import NARR, MALE, clamp, prog, sprog, back, hexc, rrect, lerp, SR, voice, wav_dur
import numpy as np, soundfile as sf
W, H = 1080, 1920
OUT = '/home/claude/money/outs_photo'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Wedding_Photo_Mystery_Mini'
grad, palm, bokeh, sunburst, chip, nosign, glowq, sweat, cheeks = B.grad, B.palm, B.bokeh, B.sunburst, B.chip, B.nosign, B.glowq, B.sweat, B.cheeks
CAP_Y = 1250
FLOOR = 1150
KUN = ('#f2b632', '#c2307a')     # Kunjamma blouse / saree
HAM = ('#2f6fd0', '#fbf6e6')     # Hamsa shirt / mundu
_bgc = {}

from parrot_short import room_bg

# ------------------------------------------------------------------ props
PRA = ('#2f9a8a', '#fbf6e6')     # Prakashan shirt / mundu
ANU = ('#ffd23f', '#6a3fc2')     # Anu top / skirt
BRIDE = ('#d9283b', '#c0142a')
GROOM = ('#fbf1d8', '#fbf6e6')

def moustache(ctx, x, y, s, face):
    bob = 3*s*math.sin(0)  # person() bob is small; ignore
    hy = y + (-430)*s
    ctx.move_to(x + (face*10 - 26)*s, hy + 25*s); ctx.curve_to(x + (face*10 - 8)*s, hy + 14*s, x + (face*10 + 8)*s, hy + 14*s, x + (face*10 + 26)*s, hy + 25*s)
    ctx.set_source_rgba(0.12, 0.08, 0.05, 1); ctx.set_line_width(9*s); ctx.stroke()

def prakashan(ctx, x, t, arm=0.0, talk=0.0, face=1, s=1.0, y=None, walk=0.0):
    y = FLOOR if y is None else y
    M.person(ctx, x, y, s, PRA[0], PRA[1], False, talk, arm, face, None, t*(1 + 3*walk)); cheeks(ctx, x, y, s, face)
    moustache(ctx, x, y, s, face)

def anu(ctx, x, t, arm=0.0, talk=0.0, face=1, s=1.0, y=None):
    y = FLOOR if y is None else y
    M.person(ctx, x, y, s, ANU[0], ANU[1], True, talk, arm, face, None, t); cheeks(ctx, x, y, s, face)

def garland(ctx, x, y, s):
    """jasmine + rose wedding garland on the chest"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(15):
        a = math.pi*0.1 + k*(math.pi*0.8)/14
        px, py = 62*math.cos(a), -330 + 150*math.sin(a)
        ctx.arc(px, py, 11, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fffdf2' if k % 3 else '#e63a5a')); ctx.fill()
    ctx.restore()

def couple(ctx, x, y, s, t):
    M.person(ctx, x - 85*s, y, s, GROOM[0], GROOM[1], False, 0, 0, 1, None, t); cheeks(ctx, x - 85*s, y, s, 1); moustache(ctx, x - 85*s, y, s, 1)
    M.person(ctx, x + 85*s, y, s, '#e8a020', BRIDE[1], True, 0, 0, -1, None, t); cheeks(ctx, x + 85*s, y, s, -1)
    garland(ctx, x - 85*s, y, s); garland(ctx, x + 85*s, y, s)
    # gold necklace on bride
    ctx.arc(x + 85*s, y - 345*s, 30*s, 0.2, math.pi - 0.2); ctx.set_source_rgba(*hexc('#ffcf3a')); ctx.set_line_width(8*s); ctx.stroke()

def marigold(ctx, x0, x1, y, sag, t, n=14):
    for k in range(n + 1):
        u = k/n; xx = lerp(x0, x1, u); yy = y + sag*4*u*(1 - u)
        ctx.arc(xx, yy, 15, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ff9a1a' if k % 2 else '#ffd23f')); ctx.fill()

def lamp(ctx, x, y, s, t):
    """nilavilakku brass lamp with flames"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, 0); ctx.line_to(60, 0); ctx.line_to(30, -30); ctx.line_to(-30, -30); ctx.close_path(); ctx.set_source(grad(ctx, -30, 0, '#ffd86a', '#b8861e')); ctx.fill()
    ctx.rectangle(-9, -200, 18, 175); ctx.set_source(grad(ctx, -200, 0, '#ffe08a', '#c8921e')); ctx.fill()
    ctx.save(); ctx.translate(0, -205); ctx.scale(1, 0.35); ctx.arc(0, 0, 60, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(*hexc('#e0ac2a')); ctx.fill()
    for fx in (-45, 0, 45):
        fl = 1 + 0.18*math.sin(t*13 + fx)
        g = cairo.RadialGradient(fx, -235, 2, fx, -235, 50); g.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.6); g.add_color_stop_rgba(1, 1, 0.7, 0.2, 0)
        ctx.set_source(g); ctx.arc(fx, -235, 50, 0, 2*math.pi); ctx.fill()
        ctx.save(); ctx.translate(fx, -228); ctx.scale(1, fl); ctx.move_to(0, -30); ctx.curve_to(14, -8, 10, 8, 0, 8); ctx.curve_to(-10, 8, -14, -8, 0, -30); ctx.restore()
        ctx.set_source_rgba(*hexc('#ffb52a')); ctx.fill()
    ctx.restore()

def hall_bg():
    """Thrissur village wedding hall: cream walls, marigold strings, red stage with golden arch, brass lamps, chairs."""
    if 'h' in _bgc: return _bgc['h']
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ctx.set_source(grad(ctx, 0, FLOOR, '#fff0d2', '#f3d29a')); ctx.paint()
    for k in range(6): ctx.rectangle(0, 140 + k*150, W, 6); ctx.set_source_rgba(1, 1, 1, 0.3); ctx.fill()
    # board
    rrect(ctx, 170, 120, W - 340, 110, 16); ctx.set_source(grad(ctx, 120, 230, '#c2307a', '#861a52')); ctx.fill()
    rrect(ctx, 182, 132, W - 364, 86, 12); ctx.set_source_rgba(1, 0.86, 0.4, 1); ctx.set_line_width(5); ctx.stroke()
    mltext.draw(ctx, 'കല്യാണ മണ്ഡപം', W/2, 176, 56, color=(1, 0.97, 0.88), stroke=None, max_w=W - 420)
    # stage backdrop
    rrect(ctx, 160, 330, W - 320, 700, 30); ctx.set_source(grad(ctx, 330, 1030, '#c0142a', '#7a0a1a')); ctx.fill()
    for k in range(9):
        xx = 200 + k*85; ctx.move_to(xx, 340); ctx.curve_to(xx + 20, 600, xx - 20, 800, xx, 1020); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.set_line_width(10); ctx.stroke()
    # golden arch
    ctx.move_to(210, 1030); ctx.line_to(210, 560); ctx.curve_to(210, 330, W - 210, 330, W - 210, 560); ctx.line_to(W - 210, 1030)
    ctx.set_source_rgba(*hexc('#ffcf3a')); ctx.set_line_width(26); ctx.stroke()
    ctx.move_to(240, 1030); ctx.line_to(240, 570); ctx.curve_to(240, 370, W - 240, 370, W - 240, 570); ctx.line_to(W - 240, 1030)
    ctx.set_source_rgba(*hexc('#b8861e')); ctx.set_line_width(8); ctx.stroke()
    for k in range(12):
        a = math.pi + k*math.pi/11; ctx.arc(W/2 + 330*math.cos(a), 560 + 200*math.sin(a), 12, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 0.9, 0.9); ctx.fill()
    # marigold strings
    for k in range(4): marigold(ctx, 0 + k*270, 270 + k*270, 250, 60, 0)
    for xx in (120, W - 120):
        for k in range(14): ctx.arc(xx, 280 + k*36, 15, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ff9a1a' if k % 2 else '#ffd23f')); ctx.fill()
    # stage platform
    ctx.rectangle(130, 1030, W - 260, 50); ctx.set_source(grad(ctx, 1030, 1080, '#ffcf3a', '#b8861e')); ctx.fill()
    ctx.rectangle(0, 1080, W, H); ctx.set_source(grad(ctx, 1080, H, '#c86a3a', '#8a3a1e')); ctx.fill()
    for k in range(8): ctx.move_to(0, 1100 + k*k*12); ctx.line_to(W, 1100 + k*k*12); ctx.set_source_rgba(0, 0, 0, 0.1); ctx.set_line_width(3); ctx.stroke()
    _bgc['h'] = surf; return surf

def album(ctx, x, y, s=1.0, ang=0.0, label=True):
    """closed wedding album: maroon velvet cover, gold border, ring motif"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    rrect(ctx, -150, -105, 310, 220, 16); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    rrect(ctx, -160, -115, 310, 220, 16); ctx.set_source(grad(ctx, -115, 105, '#9a1a3a', '#5a0a1e')); ctx.fill()
    rrect(ctx, -145, -100, 280, 190, 10); ctx.set_source_rgba(*hexc('#ffcf3a')); ctx.set_line_width(5); ctx.stroke()
    for dx in (-22, 14):
        ctx.arc(dx - 5, -10, 30, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffcf3a')); ctx.set_line_width(7); ctx.stroke()
    if label: text(ctx, 'വിവാഹം', -5, 80, 34, '#ffe9a8')
    ctx.restore()

def mini_fig(ctx, x, y, s, col, fem, head='#8a5a3a'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -22, -60, 44, 60, 14); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ctx.arc(0, -78, 18, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e8b48a')); ctx.fill()
    ctx.arc(0, -86, 18, math.pi, 2*math.pi); ctx.set_source_rgba(*hexc('#1d140f')); ctx.fill()
    ctx.restore()

def photo(ctx, x, y, w, h, seed, guests=True):
    """a wedding photo: red backdrop, couple in the middle, guests around (never Prakashan)."""
    ctx.save(); rrect(ctx, x - w/2, y - h/2, w, h, 6); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    rrect(ctx, x - w/2 + 8, y - h/2 + 8, w - 16, h - 16, 4); ctx.clip()
    ctx.set_source(grad(ctx, y - h/2, y + h/2, '#d9283b', '#8a0a1e')); ctx.paint()
    ctx.move_to(x - w*0.35, y + h/2); ctx.line_to(x - w*0.35, y - h*0.05); ctx.curve_to(x - w*0.35, y - h*0.45, x + w*0.35, y - h*0.45, x + w*0.35, y - h*0.05); ctx.line_to(x + w*0.35, y + h/2)
    ctx.set_source_rgba(*hexc('#ffcf3a')); ctx.set_line_width(5); ctx.stroke()
    sc = h/260
    rnd = random.Random(seed)
    if guests:
        for k in range(4):
            gx = x + (-0.4 + k*0.27)*w
            if abs(gx - x) < w*0.14: continue
            mini_fig(ctx, gx, y + h*0.46, sc*0.9, rnd.choice(('#2f6fd0', '#2fa86a', '#f2b632', '#c2307a', '#5a4a8a')), False)
    mini_fig(ctx, x - 24*sc, y + h*0.46, sc*1.1, '#fbf1d8', False); mini_fig(ctx, x + 24*sc, y + h*0.46, sc*1.1, '#d9283b', True)
    ctx.restore()

def open_album(ctx, x, y, s, t, t0, flip=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -420, -280, 850, 580, 20); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    rrect(ctx, -430, -290, 860, 580, 20); ctx.set_source_rgba(*hexc('#5a0a1e')); ctx.fill()
    for side in (-1, 1):
        rrect(ctx, (-410 if side < 0 else 10), -270, 400, 540, 10); ctx.set_source_rgba(*hexc('#fffaf0')); ctx.fill()
    ctx.rectangle(-6, -280, 12, 560); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.fill()
    page = int(max(0, t - t0)*2.2) if flip else 0
    for k in range(4):
        px = -210 + (k % 2)*420; py = -130 + (k//2)*260
        photo(ctx, px, py, 340, 210, page*7 + k)
    ctx.restore()

def magnifier(ctx, x, y, r, t):
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(r*0.7, r*0.7); ctx.line_to(r*1.6, r*1.6); ctx.set_source_rgba(*hexc('#5a3820')); ctx.set_line_width(30); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source_rgba(0.8, 0.95, 1, 0.25); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#2b2622')); ctx.set_line_width(14); ctx.stroke()
    ctx.restore()

def counter_bub(ctx, x, y, n, p, lab='കല്യാണം'):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    rrect(ctx, -230, -130, 460, 260, 40); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    rrect(ctx, -240, -140, 460, 260, 40); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    text(ctx, str(n), -10, 30, 150, '#d9283b'); text(ctx, lab, -10, 100, 50, '#2b2622'); ctx.restore()

def zero_card(ctx, x, y, p):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    rrect(ctx, -300, -120, 600, 240, 36); ctx.set_source_rgba(*hexc('#2b2622')); ctx.fill()
    text(ctx, 'പ്രകാശന്റെ ഫോട്ടോ', 0, -40, 54, '#ffd23f')
    text(ctx, '0', 0, 95, 120, '#ff6a5a'); ctx.restore()

# ------------------------------------------------------------------ beats
BEATS = [
 dict(id='h1', sc='road', ml='ബുദ്ധിയുള്ളവർ മാത്രം ഇത് കാണുക!', cap='*ബുദ്ധിയുള്ളവർ* മാത്രം ഇത് *കാണുക!*'),
 dict(id='s1', sc='village', ml='തൃശ്ശൂരിലെ ഒരു ഗ്രാമത്തിൽ, പ്രകാശൻ എന്നൊരാൾ ഉണ്ട്.', cap='തൃശ്ശൂരിലെ ഒരു ഗ്രാമത്തിൽ *പ്രകാശൻ*'),
 dict(id='s2', sc='count', ml='ഇരുപത്തഞ്ചു വർഷമായി, ആ ഗ്രാമത്തിലെ എല്ലാ കല്യാണത്തിനും പ്രകാശൻ പോകും.', cap='25 വർഷമായി *എല്ലാ കല്യാണത്തിനും* പോകും'),
 dict(id='s3', sc='count2', ml='ഇതുവരെ, മുന്നൂറ് കല്യാണം! ഒന്നു പോലും മുടക്കിയിട്ടില്ല.', cap='ഇതുവരെ *300 കല്യാണം!* ഒന്നും മുടക്കിയില്ല'),
 dict(id='s4', sc='front', ml='എല്ലാ കല്യാണത്തിലും, അയാൾ വധൂവരന്മാരുടെ തൊട്ടുമുന്നിൽ തന്നെ നിൽക്കും.', cap='എന്നും *വധൂവരന്മാരുടെ* തൊട്ടുമുന്നിൽ'),
 dict(id='s5', sc='albums', ml='പക്ഷേ, മുന്നൂറു കല്യാണ ആൽബങ്ങളിൽ, ഒരൊറ്റ ഫോട്ടോയിൽ പോലും പ്രകാശൻ ഇല്ല!', cap='പക്ഷേ 300 ആൽബങ്ങളിൽ *ഒരു ഫോട്ടോയിലും* ഇല്ല!'),
 dict(id='s6', sc='shock', ml='മകൾ അനു ഞെട്ടിപ്പോയി! അച്ഛൻ എവിടെ?', cap='മകൾ അനു ഞെട്ടി! *അച്ഛൻ എവിടെ?*'),
 dict(id='s7', sc='no', ml='അയാൾ ഒളിച്ചു നിന്നില്ല. ആരും ഫോട്ടോയിൽ നിന്ന് വെട്ടിമാറ്റിയില്ല. മുഖവും മറച്ചില്ല.', cap='ഒളിച്ചില്ല, *വെട്ടിമാറ്റിയില്ല*, മുഖം മറച്ചില്ല'),
 dict(id='q1', sc='night', pre=0.3, ml='എല്ലാവരുടെയും മുന്നിൽ. പക്ഷേ, ഒരു ഫോട്ടോയിലും ഇല്ല. ഇതെങ്ങനെ സാധിക്കും?', cap='മുന്നിൽ തന്നെ, പക്ഷേ ഫോട്ടോയിൽ ഇല്ല. *ഇതെങ്ങനെ?*'),
 dict(id='th', sc='think', ml='ഉത്തരം ആലോചിക്കൂ!', cap='ഉത്തരം *ആലോചിക്കൂ...*', post=4.3),
 dict(id='c1', sc='cta', ml='നിങ്ങളുടെ ഉത്തരം കമന്റ് ചെയ്യൂ!', cap='*ഉത്തരം* കമന്റ് ചെയ്യൂ!'),
 dict(id='c2', sc='share', ml='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന കൂട്ടുകാരന് അയക്കൂ!', cap='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന *കൂട്ടുകാരന്* അയക്കൂ!'),
 dict(id='c3', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', cap='കൂടുതൽ രഹസ്യങ്ങൾക്ക് *ഫോളോ* ചെയ്യൂ!', post=0.5),
]

class TL:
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
        talk = lambda: 0.6*abs(math.sin(t*10))
        if sc == 'road':
            ctx.set_source_surface(B.bg('road')); ctx.paint(); bokeh(ctx, t)
            MS.bulb(ctx, W/2, 330, prog(t, t0+0.05, 0.35), t)
            album(ctx, W/2, 820, 1.5, 0.05*math.sin(t*2))
            for k, (qx, qy) in enumerate(((150, 360), (930, 340), (170, 1000), (910, 1000))):
                text(ctx, '?', qx, qy + 12*math.sin(t*4+k), 150, '#ffd23f', alpha=prog(t, t0+0.2+k*0.08, 0.2), stroke='#2b2622', sw=8)
        elif sc == 'village':
            ctx.set_source_surface(B.bg('road')); ctx.paint(); bokeh(ctx, t)
            ps = sprog(t, t0, d*0.55)
            prakashan(ctx, lerp(-150, W/2, ps), t, walk=1 - ps, arm=0.8 if ps > 0.97 else 0.0, y=FLOOR + 60, s=1.1)
            chip(ctx, 280, 260, 'തൃശ്ശൂർ', prog(t, t0 + 0.15, 0.3), '#d9283b', size=66)
            chip(ctx, W/2, 480, 'പ്രകാശൻ', prog(t, t0 + d*0.6, 0.3), '#1f4fa8', size=70)
        elif sc in ('count', 'count2'):
            ctx.set_source_surface(hall_bg()); ctx.paint()
            couple(ctx, W/2, 1030, 0.8, t)
            lamp(ctx, 200, 1060, 0.9, t); lamp(ctx, W - 200, 1060, 0.9, t)
            if sc == 'count':
                chip(ctx, W/2, 330, '25 വർഷം', prog(t, t0 + 0.15, 0.3), '#1f6a3a', size=70)
                ps = sprog(t, t0 + d*0.3, d*0.5)
                prakashan(ctx, lerp(-120, 170, ps), t, walk=1 - ps, face=1, y=FLOOR + 90, s=1.05)
            else:
                n = max(1, int(sprog(t, t0, d*0.55)*300))
                counter_bub(ctx, W/2 + 10, 470, n, prog(t, t0, 0.3))
                prakashan(ctx, 170, t, face=1, y=FLOOR + 90, s=1.05, arm=0.6 if t > t0 + d*0.6 else 0)
                if t > t0 + d*0.6: chip(ctx, 820, 760, 'ഒന്നും മുടക്കിയില്ല', prog(t, t0 + d*0.6, 0.3), '#2fa86a', size=50)
        elif sc == 'front':
            ctx.set_source_surface(hall_bg()); ctx.paint()
            couple(ctx, W/2 + 60, 1030, 0.8, t)
            lamp(ctx, 200, 1060, 0.9, t); lamp(ctx, W - 160, 1060, 0.9, t)
            ps = sprog(t, t0, d*0.4)
            prakashan(ctx, lerp(-100, 250, ps), t, walk=1 - ps, face=1, y=FLOOR + 160, s=1.25)
            if t > t0 + d*0.45:
                p = prog(t, t0 + d*0.45, 0.4)
                ctx.set_source_rgba(1, 0.85, 0.2, p); ctx.set_line_width(12); ctx.set_dash([26, 18])
                ctx.move_to(360, 660); ctx.curve_to(420, 560, 470, 560, 520, 620); ctx.stroke(); ctx.set_dash([])
                chip(ctx, 540, 330, 'തൊട്ടുമുന്നിൽ', p, '#c2307a', size=72)
        elif sc == 'albums':
            ctx.set_source_surface(room_bg()); ctx.paint(); ctx.set_source_rgba(0.1, 0.05, 0.1, 0.35); ctx.paint()
            for k in range(7):
                album(ctx, 830 + (k % 2)*12, 1080 - k*48, 0.8, 0.03*(k % 3 - 1), label=False)
            chip(ctx, 830, 660, '300 ആൽബം', prog(t, t0 + 0.1, 0.3), '#5a4a8a', size=56)
            open_album(ctx, 380, 760, 0.78, t, t0)
            magnifier(ctx, 300 + 160*math.sin(t*1.7), 700 + 80*math.cos(t*1.3), 90, t)
            zero_card(ctx, W/2, 270, prog(t, t0 + d*0.55, 0.3))
        elif sc == 'shock':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); sunburst(ctx, W/2, 640, t*2, '#ff8a5a', '#c2307a', a=0.6)
            zz = 1 + 0.25*back(prog(t, t0, 0.35))
            ctx.save(); ctx.translate(W/2, 1150); ctx.scale(zz, zz); ctx.translate(-W/2, -1150)
            anu(ctx, W/2 - 60, t, face=1, arm=1.0, s=1.4, y=1500)
            album(ctx, W/2 + 170, 1130, 0.9, -0.2)
            ctx.restore()
            sweat(ctx, W/2 + 60, 660, prog(t, t0 + 0.3, 0.6))
            HS.bubble_talk(ctx, W/2, 230, 'അച്ഛൻ എവിടെ?', prog(t, t0 + d*0.45, 0.3), col='#d9283b', tc='#ffffff', size=80, tail=1)
        elif sc == 'no':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.9, 1))
            for k, (lab, f) in enumerate((('ഒളിച്ചു നിന്നു', 0.0), ('വെട്ടിമാറ്റി', 0.36), ('മുഖം മറച്ചു', 0.7))):
                yy = 230 + k*190
                chip(ctx, W/2 - 90, yy, lab, prog(t, t0 + d*f, 0.3), '#5a4a8a', size=66)
                nosign(ctx, 900, yy, 70, prog(t, t0 + d*f + 0.45, 0.3))
            prakashan(ctx, W/2, t, face=1, y=1130, s=0.9, arm=0.4)
        elif sc == 'night':
            ctx.set_source_surface(B.bg('night')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.8, 1))
            glowq(ctx, W/2, 640, t, prog(t, t0+0.1, 0.45))
            prakashan(ctx, 220, t, face=1, s=0.9, y=FLOOR); album(ctx, 830, 1020, 0.9, 0.1)
            chip(ctx, 310, 300, 'എല്ലാവരുടെയും മുന്നിൽ', prog(t, t0 + 0.4, 0.3), '#2fa86a', size=44); chip(ctx, 850, 300, '0 ഫോട്ടോ', prog(t, t0 + d*0.4, 0.3), '#d9283b', size=52)
        elif sc == 'think':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); ctx.set_source_rgba(0.03, 0.03, 0.1, 0.3); ctx.paint()
            M.bubble(ctx, W/2, 220, 'എന്തുകൊണ്ട് ഫോട്ടോയിൽ ഇല്ല?', 1.0, size=56)
            M.clock5(ctx, W/2, 590, t, b['t1'] + 0.1, r=170)
            album(ctx, W/2, 1000, 1.0, 0.04*math.sin(t*2))
        elif sc in ('cta', 'follow'):
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.9, 0.7, 1))
            B.brain(ctx, W/2, 180, 0.8, t)
            PS.comment_box(ctx, 330, 'ഉത്തരം', t, tl.by['c1']['t0'])
            if sc == 'follow':
                PS.follow_btn(ctx, W/2, 820, t, following=(t - t0) > 1.8)
                text(ctx, 'എല്ലാ ദിവസവും പുതിയ കടങ്കഥകൾ', W/2, 1020, 54, '#ffd23f')
            else:
                pill(ctx, W/2, 760, 760, 100, '#2fa86a', 'ഉത്തരം കമന്റ് ചെയ്യൂ!', size=54, p=prog(t, t0+0.2, 0.3)); album(ctx, W/2, 1000, 0.8)
        elif sc == 'share':
            ctx.set_source_surface(hall_bg()); ctx.paint(); bokeh(ctx, t)
            for x, (sh, lo), fem in ((300, ('#2fa86a', '#ffd23f'), True), (780, ('#2f6fd0', '#f4f1e8'), False)):
                face = 1 if x < W/2 else -1
                M.person(ctx, x, FLOOR + 40, 1.2, sh, lo, fem, 0.5*abs(math.sin(t*8)) if fem else 0, 0.7 if fem else 0.0, face, None, t); cheeks(ctx, x, FLOOR + 40, 1.2, face)
            for k, x in enumerate((300, 780)): text(ctx, '?', x, 420 + 10*math.sin(t*5+k), 150, '#ffd23f', alpha=prog(t, t0+0.3, 0.2), stroke='#2b2622', sw=8)
        ctx.restore()
        fl = 1 - prog(t, t0 - 0.12, 0.12)
        if 0 < fl < 1 and i: ctx.set_source_rgba(1, 1, 1, 0.25*fl); ctx.paint()
        if b.get('cap'):
            ctx.set_source_rgba(0.02, 0.03, 0.12, 0.55); rrect(ctx, 30, CAP_Y - 85, W - 60, 230, 30); ctx.fill()
            PS.caption(ctx, b['cap'], t, t0, t1, y=CAP_Y, size=76, maxw=980)
    return draw

def sfx_list(tl):
    sfx = []
    for i, b in enumerate(tl.beats):
        t0, d = b['t0'], b['t1'] - b['t0']; sc = b['sc']
        if i: sfx.append((t0-0.12, 'whoosh', 0.5))
        if b['id'] == 'h1': sfx.append((t0+0.1, 'pop', 0.8))
        if sc == 'village': sfx += [(t0+0.15, 'pop', 0.4), (t0+d*0.6, 'pop', 0.4)]
        if sc == 'count': sfx.append((t0+0.15, 'pop', 0.4))
        if sc == 'count2':
            for k in range(10): sfx.append((t0 + d*0.55*k/10, 'tick', 0.3))
            sfx.append((t0+d*0.6, 'right', 0.35))
        if sc == 'front': sfx.append((t0+d*0.45, 'pop', 0.5))
        if sc == 'albums':
            for k in range(6): sfx.append((t0 + 0.3 + k*0.45, 'tick', 0.25))
            sfx.append((t0+d*0.55, 'wrong', 0.35))
        if sc == 'shock': sfx += [(t0+0.05, 'thud', 0.6), (t0+d*0.45, 'pop', 0.5)]
        if sc == 'no':
            for f in (0.0, 0.36, 0.7): sfx += [(t0+d*f+0.05, 'pop', 0.5), (t0+d*f+0.5, 'wrong', 0.28)]
        if sc == 'night': sfx.append((t0+0.1, 'thud', 0.5))
        if sc == 'think':
            for k in range(5): sfx.append((b['t1']+0.1+k, 'tick', 0.6))
        if sc == 'cta':
            for k in range(6): sfx.append((t0+0.3+k*0.2, 'tick', 0.25))
        if sc == 'follow': sfx.append((t0+1.8, "right", 0.5))
    return sfx

if __name__ == '__main__':
    if 'fake' in sys.argv:
        class FT: pass
        tl = FT(); tl.beats = []; tt = 0.15; tl.by = {}
        for b in BEATS:
            b = dict(b); d = 1.5 + len(b['ml'].split())*0.45
            b['t0'], b['t1'] = tt, tt + d; tt += d + 0.2 + b.get('post', 0); tl.beats.append(b); tl.by[b['id']] = b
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
