"""9:16 STORY RIDDLE Short for Kandupidi (17 Dec 2026, run A). All on-screen text Malayalam.
Riddle: Vadakara. Sudhakaran opens a coconut shop: buys at Rs 20, sells at Rs 10, thousands every day, only losses. No lottery, loan,
gift or other income. Exactly one year later he IS a lakshaprabhu (man worth lakhs). How?
ANSWER (hidden, crore_verify.py): he started as a kodeeswaran (crorepati) and lost most of it.
python3 crore_short.py stills | fake stills | audio | render"""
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
OUT = '/home/claude/money/outs_crore'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Only_Loss_Yet_Rich_Mini'
grad, palm, bokeh, sunburst, chip, nosign, glowq, sweat, cheeks = B.grad, B.palm, B.bokeh, B.sunburst, B.chip, B.nosign, B.glowq, B.sweat, B.cheeks
CAP_Y = 1250
FLOOR = 1150
TB_Y = 935
CR, CB = '#1f8a5a', '#2f6fd0'      # Raghavan green, Basheer blue

_bgc = {}
SHIRT, MUNDU = '#e07a2a', '#fbf6e6'

def coconut(ctx, x, y, r=30, husk=False):
    ctx.save(); ctx.translate(x, y)
    g = cairo.RadialGradient(-r*0.35, -r*0.4, r*0.1, 0, 0, r)
    a, b = ('#b7cf5a', '#5f8a2c') if husk else ('#a86e3a', '#5a3216')
    g.add_color_stop_rgba(0, *hexc(a)); g.add_color_stop_rgba(1, *hexc(b)); ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source(g); ctx.fill_preserve()
    ctx.set_source_rgba(0.2, 0.1, 0.04, 0.7); ctx.set_line_width(max(1.5, r*0.05)); ctx.stroke()
    for k in range(5):
        q = -r*0.6 + k*r*0.3; ctx.move_to(q, -math.sqrt(max(0, r*r - q*q))*0.8); ctx.curve_to(q*1.25, -r*0.2, q*1.25, r*0.2, q, math.sqrt(max(0, r*r - q*q))*0.8)
        ctx.set_source_rgba(0.25, 0.13, 0.05, 0.35); ctx.set_line_width(r*0.05); ctx.stroke()
    if not husk:
        for k in (-0.6, 0.0, 0.6): ctx.arc(k*r*0.42, -r*0.42 + abs(k)*r*0.3 - r*0.05, r*0.085, 0, 2*math.pi); ctx.set_source_rgba(0.16, 0.08, 0.03, 1); ctx.fill()
    ctx.restore()

def heap(ctx, x, y, rows=5, r=34, n0=7, husk=0.0):
    rnd = random.Random(int(x) + rows)
    for ri in range(rows):
        k = n0 - ri
        for j in range(k): coconut(ctx, x + (j - (k-1)/2)*r*1.86, y - r - ri*r*1.55, r, rnd.random() < husk)

def basket(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k, (dx, dy) in enumerate(((-58, -92), (0, -100), (58, -92), (-30, -128), (30, -128))): coconut(ctx, dx, dy, 34)
    ctx.move_to(-110, -90); ctx.line_to(110, -90); ctx.line_to(82, 0); ctx.line_to(-82, 0); ctx.close_path(); ctx.set_source(grad(ctx, -90, 0, '#d9a95c', '#9c6a2c')); ctx.fill()
    ctx.save(); ctx.move_to(-110, -90); ctx.line_to(110, -90); ctx.line_to(82, 0); ctx.line_to(-82, 0); ctx.close_path(); ctx.clip()
    for k in range(-6, 12):
        ctx.move_to(-130 + k*24, -90); ctx.line_to(-90 + k*24, 0); ctx.move_to(130 - k*24, -90); ctx.line_to(90 - k*24, 0)
    ctx.set_source_rgba(0.35, 0.2, 0.05, 0.35); ctx.set_line_width(5); ctx.stroke(); ctx.restore()
    rrect(ctx, -116, -100, 232, 18, 9); ctx.set_source_rgba(*hexc('#b9833c')); ctx.fill(); ctx.restore()

def market():
    """Vadakara coconut shop: sea, palms, tiled roof, Malayalam board, dark store with sacks, coconut heaps."""
    if 'm' in _bgc: return _bgc['m']
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ctx.set_source(grad(ctx, 0, 760, '#39a7d8', '#ffeec6')); ctx.paint()
    ctx.arc(210, 250, 88, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fffbe0')); ctx.fill()
    ctx.arc(210, 250, 140, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 0.85, 0.3); ctx.fill()
    for cx, cy, s in ((760, 200, 1.0), (520, 300, 0.7)):
        for dx, dy, r in ((0, 0, 44), (52, -18, 54), (108, 0, 44)): ctx.arc(cx + dx*s, cy + dy*s, r*s, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
    for k, (y0, c) in enumerate(((600, '#6cc0a0'), (660, '#3f9a78'))):
        ctx.move_to(0, H)
        for xx in range(0, W + 40, 20): ctx.line_to(xx, y0 + 30*math.sin(xx/150 + k*2))
        ctx.line_to(W, H); ctx.close_path(); ctx.set_source_rgba(*hexc(c)); ctx.fill()
    for (px, py, s) in ((40, 900, 1.15), (1010, 900, 1.2), (180, 760, 0.7), (930, 740, 0.65)): palm(ctx, px, py, s, '#1f6a3a')
    ctx.rectangle(110, 560, W - 220, FLOOR - 560); ctx.set_source(grad(ctx, 560, FLOOR, '#fbe7b8', '#e8c27c')); ctx.fill()
    ctx.move_to(50, 600); ctx.line_to(170, 440); ctx.line_to(W - 170, 440); ctx.line_to(W - 50, 600); ctx.close_path(); ctx.set_source(grad(ctx, 440, 600, '#cc5f34', '#8e3a1e')); ctx.fill()
    for k in range(7):
        yy = 458 + k*21; q = (600 - yy)*0.75; ctx.move_to(54 + q, yy); ctx.line_to(W - 54 - q, yy); ctx.set_source_rgba(0.3, 0.1, 0.04, 0.35); ctx.set_line_width(3); ctx.stroke()
        for j in range(22):
            xx = 70 + q + j*(W - 140 - 2*q)/21; ctx.move_to(xx, yy); ctx.line_to(xx - 2, yy + 20); ctx.set_source_rgba(0.3, 0.1, 0.04, 0.2); ctx.stroke()
    rrect(ctx, 190, 612, W - 380, 104, 14); ctx.set_source_rgba(*hexc('#1f6a3a')); ctx.fill()
    rrect(ctx, 200, 622, W - 400, 84, 10); ctx.set_source_rgba(1, 0.88, 0.45, 1); ctx.set_line_width(5); ctx.stroke()
    mltext.draw(ctx, 'സുധാകരൻ തേങ്ങാക്കട', W/2, 664, 52, color=(1, 0.97, 0.88), stroke=None, max_w=W - 440)
    ctx.rectangle(160, 736, W - 320, FLOOR - 736); ctx.set_source(grad(ctx, 736, FLOOR, '#4a3122', '#6e4a30')); ctx.fill()
    for k in range(9): ctx.rectangle(160 + k*85, 736, 3, FLOOR - 736); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
    ctx.arc(W/2, 800, 26, 0, 2*math.pi); ctx.set_source_rgba(1, 0.9, 0.55, 1); ctx.fill()
    g = cairo.RadialGradient(W/2, 800, 10, W/2, 800, 330); g.add_color_stop_rgba(0, 1, 0.8, 0.4, 0.55); g.add_color_stop_rgba(1, 1, 0.8, 0.4, 0); ctx.set_source(g); ctx.rectangle(160, 736, W - 320, FLOOR - 736); ctx.fill()
    ctx.rectangle(0, FLOOR - 4, W, H); ctx.set_source(grad(ctx, FLOOR, H, '#dcb078', '#a4744a')); ctx.fill()
    rnd = random.Random(3)
    for k in range(60): ctx.save(); ctx.translate(rnd.uniform(0, W), rnd.uniform(FLOOR + 10, H)); ctx.scale(2.5, 1); ctx.arc(0, 0, rnd.uniform(2, 6), 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(0.35, 0.2, 0.1, 0.22); ctx.fill()
    heap(ctx, 300, FLOOR + 6, 4, 30, 5, 0.25); heap(ctx, 800, FLOOR + 6, 5, 30, 6, 0.2)
    _bgc['m'] = surf; return surf

def sudhakaran(ctx, x, y, s, t, talk=0.0, arm=0.0, face=1, walk=0.0, gold=False):
    M.person(ctx, x, y, s, SHIRT if not gold else '#f6f0dc', MUNDU, False, talk, arm, face, None, t*(1 + 3*walk)); cheeks(ctx, x, y, s, face)
    if not gold: HS.towel(ctx, x, y + 3*s*math.sin(t*(1 + 3*walk)*3 + x), s, face)
    else:   # gold chain
        ctx.save(); ctx.translate(x, y + 3*s*math.sin(t*3 + x)); ctx.scale(s, s)
        ctx.arc(0, -352, 40, 0.15, math.pi - 0.15); ctx.set_source_rgba(*hexc('#e0a020')); ctx.set_line_width(9); ctx.stroke()
        ctx.arc(0, -308, 13, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill(); ctx.restore()

def price(ctx, x, y, lab, amt, p, col, s=1.0):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p)*s; ctx.scale(sc, sc); ctx.rotate(-0.03)
    rrect(ctx, -185, -125, 380, 260, 28); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    rrect(ctx, -190, -135, 380, 260, 28); ctx.set_source_rgba(*hexc('#fffaf0')); ctx.fill()
    rrect(ctx, -190, -135, 380, 92, 28); ctx.set_source_rgba(*hexc(col)); ctx.fill(); ctx.rectangle(-190, -75, 380, 32); ctx.fill()
    text(ctx, lab, 0, -68, 58, '#ffffff'); text(ctx, amt, 0, 88, 130, col); ctx.restore()

def lossgraph(ctx, x, y, w, h, p):
    rrect(ctx, x - 30, y - 30, w + 60, h + 60, 26); ctx.set_source_rgba(*hexc('#fffaf0')); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#2b2622')); ctx.set_line_width(6); ctx.stroke()
    for k in range(1, 5): ctx.move_to(x, y + h*k/5); ctx.line_to(x + w, y + h*k/5); ctx.set_source_rgba(0, 0, 0, 0.1); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(x, y); ctx.line_to(x, y + h); ctx.line_to(x + w, y + h); ctx.set_source_rgba(*hexc('#2b2622')); ctx.set_line_width(7); ctx.stroke()
    n = 60; m = max(1, int(n*p))
    pts = [(x + 14 + (w - 70)*k/n, y + 24 + (h - 70)*(k/n) + 16*math.sin(k*0.9)) for k in range(m + 1)]
    ctx.move_to(*pts[0]); [ctx.line_to(*q) for q in pts]; ctx.set_source_rgba(*hexc('#d9283b')); ctx.set_line_width(16); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ex, ey = pts[-1]; ctx.save(); ctx.translate(ex, ey); ctx.rotate(0.45); ctx.move_to(44, 0); ctx.line_to(-12, -32); ctx.line_to(-12, 32); ctx.close_path(); ctx.set_source_rgba(*hexc('#d9283b')); ctx.fill(); ctx.restore()

def crown_rays(ctx, t): sunburst(ctx, W/2, 640, t*2, '#ffe27a', '#ffb84a', a=0.55)

# ------------------------------------------------------------------ beats
BEATS = [
 dict(id='h1', sc='road', ml='ബുദ്ധിയുള്ളവർ മാത്രം ഇത് കാണുക!', cap='*ബുദ്ധിയുള്ളവർ* മാത്രം ഇത് *കാണുക!*'),
 dict(id='s1', sc='shop', ml='വടകരയിൽ, സുധാകരൻ ഒരു തേങ്ങാക്കട തുടങ്ങി.', cap='വടകരയിൽ സുധാകരൻ ഒരു *തേങ്ങാക്കട* തുടങ്ങി'),
 dict(id='s2', sc='price', ml='ഇരുപത് രൂപയ്ക്ക് തേങ്ങ വാങ്ങും. എന്നിട്ട്, പത്ത് രൂപയ്ക്ക് വിൽക്കും!', cap='*₹20*-ന് വാങ്ങും, *₹10*-ന് വിൽക്കും!'),
 dict(id='s3', sc='loss', ml='ഓരോ തേങ്ങയിലും, പത്ത് രൂപ നഷ്ടം!', cap='ഓരോ തേങ്ങയിലും *₹10 നഷ്ടം!*'),
 dict(id='s4', sc='graph', ml='ദിവസവും ആയിരക്കണക്കിന് തേങ്ങ വിറ്റു. നഷ്ടം കൂടിക്കൂടി വന്നു.', cap='ദിവസവും *ആയിരക്കണക്കിന്* തേങ്ങ... *നഷ്ടം* കൂടി!'),
 dict(id='s5', sc='laugh', ml='നാട്ടുകാർ കളിയാക്കി ചിരിച്ചു. ഇതെന്ത് മണ്ടത്തരം!', cap='നാട്ടുകാർ ചിരിച്ചു: *ഇതെന്ത് മണ്ടത്തരം!*'),
 dict(id='s6', sc='rich', ml='പക്ഷേ, കൃത്യം ഒരു വർഷം കഴിഞ്ഞപ്പോൾ, സുധാകരൻ ഒരു ലക്ഷപ്രഭുവായി!', cap='ഒരു വർഷം കഴിഞ്ഞപ്പോൾ അയാൾ *ലക്ഷപ്രഭുവായി!*'),
 dict(id='s7', sc='no', ml='ലോട്ടറി അടിച്ചില്ല. കടം വാങ്ങിയില്ല. ആരും പണം കൊടുത്തില്ല. വേറെ വരുമാനവുമില്ല.', cap='ലോട്ടറിയില്ല. കടമില്ല. *വേറെ വരുമാനമില്ല!*'),
 dict(id='q1', sc='night', pre=0.3, ml='അപ്പോൾ, നഷ്ടം മാത്രമുള്ള കച്ചവടം കൊണ്ട്, എങ്ങനെ ലക്ഷപ്രഭുവായി?', cap='നഷ്ടം മാത്രം! പിന്നെ *എങ്ങനെ ലക്ഷപ്രഭുവായി?*'),
 dict(id='th', sc='think', ml='ഉത്തരം ആലോചിക്കൂ!', cap='ഉത്തരം *ആലോചിക്കൂ...*', post=4.3),
 dict(id='c1', sc='cta', ml='നിങ്ങളുടെ ഉത്തരം കമന്റ് ചെയ്യൂ!', cap='*ഉത്തരം* കമന്റ് ചെയ്യൂ!'),
 dict(id='c2', sc='share', ml='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന കൂട്ടുകാരന് അയക്കൂ!', cap='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന *കൂട്ടുകാരന്* അയക്കൂ!'),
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
            ctx.set_source_surface(market()); ctx.paint(); ctx.set_source_rgba(0.1, 0.05, 0.2, 0.35); ctx.paint(); bokeh(ctx, t)
            MS.bulb(ctx, W/2, 420, prog(t, t0+0.05, 0.35), t)
            sudhakaran(ctx, W/2, FLOOR + 50, 1.15, t, arm=0.8)
            for k, (qx, qy) in enumerate(((150, 360), (930, 340), (180, 760), (900, 760))):
                text(ctx, '?', qx, qy + 12*math.sin(t*4+k), 150, '#ffd23f', alpha=prog(t, t0+0.2+k*0.08, 0.2))
        elif sc == 'shop':
            ctx.set_source_surface(market()); ctx.paint(); ps = sprog(t, t0, d*0.5)
            sudhakaran(ctx, lerp(-120, W/2, ps), FLOOR + 40, 1.2, t, walk=1 - ps, arm=0.9 if ps > 0.95 else 0.2, talk=0.5*abs(math.sin(t*9)) if ps > 0.95 else 0)
            basket(ctx, 860, FLOOR + 80, 1.15)
            chip(ctx, 250, 170, 'വടകര', prog(t, t0 + 0.15, 0.3), '#d9283b', size=62); chip(ctx, 740, 320, 'സുധാകരൻ', prog(t, t0 + d*0.35, 0.3), '#1f6a3a', size=62)
        elif sc == 'price':
            ctx.set_source_surface(market()); ctx.paint()
            sudhakaran(ctx, W/2, FLOOR + 50, 1.1, t, talk=0.6*abs(math.sin(t*10)), arm=0.8)
            price(ctx, 260, 300, 'വാങ്ങും', '₹20', prog(t, t0 + 0.15, 0.3), '#2f6fd0'); price(ctx, 820, 300, 'വിൽക്കും', '₹10', prog(t, t0 + d*0.55, 0.3), '#d9283b')
            coconut(ctx, 170, 1010 - 30*abs(math.sin(t*5)), 78)
            if t > t0 + d*0.55: coconut(ctx, 910, 1010 - 30*abs(math.sin(t*5 + 1)), 78)
        elif sc == 'loss':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); sunburst(ctx, W/2, 640, t*2, '#5a2a6a', '#2a1450', a=0.6)
            coconut(ctx, W/2, 700, 250*back(prog(t, t0, 0.35)) + 1)
            price(ctx, 230, 280, 'വാങ്ങും', '₹20', 1.0, '#2f6fd0', 0.8); price(ctx, 850, 280, 'വിൽക്കും', '₹10', 1.0, '#d9283b', 0.8)
            chip(ctx, W/2, 760, '₹10 നഷ്ടം', prog(t, t0 + d*0.5, 0.25), '#d9283b', size=130)
        elif sc == 'graph':
            ctx.set_source_surface(market()); ctx.paint(); ctx.set_source_rgba(0.05, 0.05, 0.15, 0.25); ctx.paint()
            lossgraph(ctx, 110, 190, 860, 480, prog(t, t0 + 0.2, d*0.85))
            n = 2 + int(prog(t, t0, d*0.8)*4)
            heap(ctx, 270, FLOOR + 70, n, 40, 6, 0.15); heap(ctx, 830, FLOOR + 70, max(1, n - 1), 40, 6, 0.15)
            chip(ctx, 680, 290, 'നഷ്ടം', prog(t, t0 + d*0.55, 0.3), '#d9283b', size=86)
            sudhakaran(ctx, W/2, FLOOR + 90, 1.0, t)
        elif sc == 'laugh':
            ctx.set_source_surface(market()); ctx.paint()
            hj = lambda k: 14*abs(math.sin(t*9 + k))
            sudhakaran(ctx, W/2, FLOOR - 10, 1.0, t)
            M.person(ctx, 190, FLOOR + 90 - hj(0), 1.2, '#2f6fd0', '#e8d9b8', False, 0.9*abs(math.sin(t*9)), 0.9, 1, None, t); cheeks(ctx, 190, FLOOR + 90 - hj(0), 1.2, 1)
            M.person(ctx, 890, FLOOR + 90 - hj(1), 1.2, '#f2b632', '#c2307a', True, 0.9*abs(math.sin(t*9 + 1)), 0.9, -1, None, t); cheeks(ctx, 890, FLOOR + 90 - hj(1), 1.2, -1)
            HS.bubble_talk(ctx, 270, 330, 'ഹ ഹ ഹ!', prog(t, t0 + 0.1, 0.25), size=84, tail=1); HS.bubble_talk(ctx, 750, 190, 'മണ്ടത്തരം!', prog(t, t0 + d*0.5, 0.25), col='#d9283b', tc='#ffffff', size=84, tail=-1)
        elif sc == 'rich':
            ctx.set_source_surface(market()); ctx.paint()
            early = t < t0 + d*0.5
            if early:
                ctx.set_source_rgba(0.05, 0.05, 0.2, 0.35); ctx.paint()
                q = prog(t, t0, d*0.45); mon = min(12, 1 + int(q*12))
                ctx.save(); ctx.translate(W/2, 560); ctx.rotate(0.03*math.sin(t*9)); rrect(ctx, -270, -290, 540, 580, 30); ctx.set_source_rgba(*hexc('#fffaf0')); ctx.fill()
                rrect(ctx, -270, -290, 540, 160, 30); ctx.set_source_rgba(*hexc('#d9483b')); ctx.fill(); ctx.rectangle(-270, -170, 540, 40); ctx.fill()
                text(ctx, 'മാസം', 0, -185, 88, '#ffffff'); text(ctx, str(mon), 0, 160, 290, '#2b2622'); ctx.restore()
            else:
                crown_rays(ctx, t); jy = -26*abs(math.sin(t*5))
                for k in range(16):
                    ph = (k*0.37 + t*0.45) % 1; M.note(ctx, 60 + (k*197) % 960, 80 + ph*1050, '₹500', 0.75, math.sin(t*2 + k)*0.6)
                sudhakaran(ctx, W/2, 1190 + jy, 1.5, t, talk=0.0, arm=1.0, gold=True)
                chip(ctx, W/2, 270, 'ലക്ഷപ്രഭു!', prog(t, t0 + d*0.62, 0.3), '#c0302a', size=116)
        elif sc == 'no':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.9, 1))
            for k, (lab, yy, tv) in enumerate((('ലോട്ടറി', 230, 0.0), ('കടം', 450, 0.27), ('ആരും തന്ന പണം', 670, 0.49), ('വേറെ വരുമാനം', 890, 0.75))):
                chip(ctx, W/2 - 70, yy, lab, prog(t, t0 + d*tv, 0.3), '#5a4a8a', size=80); nosign(ctx, 930, yy, 78, prog(t, t0 + d*tv + 0.45, 0.3))
        elif sc == 'night':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.8, 1))
            glowq(ctx, W/2, 660, t, prog(t, t0+0.1, 0.45)); sudhakaran(ctx, 190, 1180, 0.95, t); sudhakaran(ctx, 890, 1180, 0.95, t, face=-1, gold=True)
            chip(ctx, 205, 590, 'നഷ്ടം', prog(t, t0 + 0.6, 0.3), '#d9283b', size=64); chip(ctx, 865, 590, 'ലക്ഷപ്രഭു', prog(t, t0 + d*0.6, 0.3), '#2fa86a', size=64)
            ctx.move_to(420, 960); ctx.line_to(620, 960); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.set_line_width(16); ctx.stroke(); ctx.move_to(670, 960); ctx.line_to(615, 925); ctx.line_to(615, 995); ctx.close_path(); ctx.fill()
        elif sc == 'think':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); ctx.set_source_rgba(0.03, 0.03, 0.1, 0.3); ctx.paint()
            M.bubble(ctx, W/2, 220, 'എങ്ങനെ ലക്ഷപ്രഭുവായി?', 1.0, size=64)
            M.clock5(ctx, W/2, 590, t, b['t1'] + 0.1, r=170)
            price(ctx, 270, 980, 'വാങ്ങും', '₹20', 1.0, '#2f6fd0', 0.9); price(ctx, 810, 980, 'വിൽക്കും', '₹10', 1.0, '#d9283b', 0.9)
        elif sc in ('cta', 'follow'):
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.9, 0.7, 1))
            B.brain(ctx, W/2, 180, 0.8, t)
            PS.comment_box(ctx, 330, 'ഉത്തരം', t, tl.by['c1']['t0'])
            if sc == 'follow':
                PS.follow_btn(ctx, W/2, 820, t, following=(t - t0) > 1.8)
                text(ctx, 'എല്ലാ ദിവസവും പുതിയ കടങ്കഥകൾ', W/2, 1020, 54, '#ffd23f')
            else:
                pill(ctx, W/2, 760, 760, 100, '#2fa86a', 'ഉത്തരം കമന്റ് ചെയ്യൂ!', size=54, p=prog(t, t0+0.2, 0.3)); basket(ctx, W/2, 1120, 1.5)
        elif sc == 'share':
            ctx.set_source_surface(market()); ctx.paint(); bokeh(ctx, t)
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
        if sc == 'shop': sfx += [(t0+0.15, 'pop', 0.4), (t0+d*0.35, 'pop', 0.4)]
        if sc == 'price': sfx += [(t0+0.15, 'coin', 0.5), (t0+d*0.55, 'coin', 0.5)]
        if sc == 'loss': sfx += [(t0+d*0.5, 'thud', 0.6), (t0+d*0.5+0.1, 'wrong', 0.35)]
        if sc == 'graph': sfx += [(t0+d*0.55, 'wrong', 0.35)]
        if sc == 'laugh': sfx += [(t0+0.1, 'pop', 0.5), (t0+d*0.5, 'pop', 0.5)]
        if sc == 'rich':
            for k in range(12): sfx.append((t0 + d*0.45*k/12, 'tick', 0.35))
            sfx += [(t0+d*0.5, 'register', 0.6), (t0+d*0.62, 'right', 0.5)]
        if sc == 'no':
            for tv in (0.0, 0.27, 0.49, 0.75): sfx += [(t0+d*tv+0.02, 'pop', 0.5), (t0+d*tv+0.45, 'wrong', 0.28)]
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
