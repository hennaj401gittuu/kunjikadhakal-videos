"""9:16 STORY RIDDLE Short for Kandupidi (31 Dec 2026, run B). All on-screen text Malayalam.
Riddle: Kozhikode Sunday market. Bird seller Hamsa promises Kunjamma: "this parrot repeats EVERY word it HEARS".
She pays Rs 2000, talks/sings to it daily, TV on. A month later it has not said one word. Hamsa did not lie,
it is a real, healthy parrot (eats, plays). How?
ANSWER (hidden, parrot_verify.py): the parrot is deaf - it hears nothing, so it repeats nothing.
python3 parrot_short.py stills | fake stills | audio | render"""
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
OUT = '/home/claude/money/outs_parrot'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Parrot_Never_Talks_Mini'
grad, palm, bokeh, sunburst, chip, nosign, glowq, sweat, cheeks = B.grad, B.palm, B.bokeh, B.sunburst, B.chip, B.nosign, B.glowq, B.sweat, B.cheeks
CAP_Y = 1250
FLOOR = 1150
KUN = ('#f2b632', '#c2307a')     # Kunjamma blouse / saree
HAM = ('#2f6fd0', '#fbf6e6')     # Hamsa shirt / mundu
_bgc = {}

# ------------------------------------------------------------------ props
def parrot(ctx, x, y, s=1.0, t=0.0, face=1, tilt=0.0, hop=0.0):
    """rose-ringed parakeet perched (feet at x,y). Beak always closed."""
    ctx.save(); ctx.translate(x, y - hop); ctx.scale(s*face, s); ctx.rotate(0.03*math.sin(t*2.2))
    # tail
    ctx.move_to(-18, -40); ctx.curve_to(-60, 30, -80, 110, -95, 170); ctx.line_to(-70, 172); ctx.curve_to(-50, 110, -20, 40, 10, -30); ctx.close_path()
    ctx.set_source(grad(ctx, -40, 170, '#2f9a3a', '#1d6a8a')); ctx.fill()
    # body
    ctx.save(); ctx.translate(0, -85); ctx.rotate(0.25); ctx.scale(1, 1.45); ctx.arc(0, 0, 52, 0, 2*math.pi); ctx.restore()
    g = cairo.LinearGradient(-50, -160, 50, 0); g.add_color_stop_rgba(0, *hexc('#8ee05a')); g.add_color_stop_rgba(1, *hexc('#3fa83a')); ctx.set_source(g); ctx.fill()
    # wing
    ctx.save(); ctx.translate(-12, -80); ctx.rotate(0.35); ctx.scale(0.7, 1.35); ctx.arc(0, 0, 44, 0, 2*math.pi); ctx.restore()
    ctx.set_source(grad(ctx, -140, -20, '#3c9a34', '#22702a')); ctx.fill()
    for k in range(3):
        ctx.move_to(-30 + k*10, -50 + k*8); ctx.curve_to(-20 + k*10, -30, -10 + k*10, -10, -16 + k*10, 10); ctx.set_source_rgba(0, 0.2, 0, 0.3); ctx.set_line_width(4); ctx.stroke()
    # head
    ctx.save(); ctx.translate(14, -170); ctx.rotate(tilt)
    ctx.arc(0, 0, 46, 0, 2*math.pi); ctx.set_source(grad(ctx, -46, 46, '#9be866', '#56b840')); ctx.fill()
    # neck ring
    ctx.arc(-4, 6, 44, 0.35, 1.7); ctx.set_source_rgba(0.1, 0.1, 0.1, 0.9); ctx.set_line_width(6); ctx.stroke()
    ctx.arc(-4, 6, 49, 0.35, 1.7); ctx.set_source_rgba(1, 0.55, 0.65, 0.9); ctx.set_line_width(4); ctx.stroke()
    # eye
    ctx.arc(14, -10, 14, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    blink = abs(math.sin(t*0.9)) > 0.985
    if blink:
        ctx.move_to(2, -10); ctx.line_to(26, -10); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.set_line_width(4); ctx.stroke()
    else:
        ctx.arc(17, -9, 8, 0, 2*math.pi); ctx.set_source_rgba(0.08, 0.06, 0.05, 1); ctx.fill()
        ctx.arc(20, -12, 3, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ctx.arc(14, -10, 17, 0, 2*math.pi); ctx.set_source_rgba(1, 0.7, 0.3, 0.8); ctx.set_line_width(3); ctx.stroke()
    # beak (closed, curved red)
    ctx.move_to(32, 0); ctx.curve_to(62, -6, 74, 22, 58, 42); ctx.curve_to(56, 28, 46, 20, 34, 22); ctx.close_path()
    ctx.set_source(grad(ctx, -6, 42, '#ff4a3a', '#c4201a')); ctx.fill()
    ctx.move_to(34, 22); ctx.curve_to(44, 26, 46, 34, 40, 36); ctx.curve_to(36, 32, 32, 28, 30, 24); ctx.set_source_rgba(*hexc('#3a1410')); ctx.fill()
    ctx.restore()
    # feet
    for fx in (-8, 18):
        ctx.move_to(fx, -18); ctx.line_to(fx, 0); ctx.set_source_rgba(*hexc('#8a7a8a')); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()

def cage(ctx, x, y, s=1.0, t=0.0, bird=True, face=1, tilt=0.0, hop=0.0):
    """round-top bird cage, base at y."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    w, h = 170, 330
    ctx.arc(0, -h - 40, 22, math.pi, 2*math.pi); ctx.set_source_rgba(*hexc('#c99a2e')); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()
    if bird:
        ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
        ctx.move_to(-w + 25, -120); ctx.line_to(w - 25, -120); ctx.set_source_rgba(*hexc('#8a5a2a')); ctx.set_line_width(12); ctx.stroke()
        ctx.restore()
        parrot(ctx, x, y - 120*s, 0.95*s, t, face, tilt, hop*s)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_line_width(6); ctx.set_source_rgba(*hexc('#e0b44a'))
    for k in range(-6, 7):
        xx = k*w/6.5
        top = -h + 10 - math.sqrt(max(0, w*w - xx*xx))*0.55
        ctx.move_to(xx, -20); ctx.line_to(xx, -h + 40); ctx.curve_to(xx, top + 10, xx*0.6, -h - 20, 0, -h - 20); ctx.stroke()
    for yy in (-h + 40, -170, -20):
        ctx.move_to(-w + 6, yy); ctx.line_to(w - 6, yy); ctx.set_line_width(9); ctx.stroke()
    ctx.move_to(-w + 6, -h + 40); ctx.curve_to(-w + 10, -h - 70, w - 10, -h - 70, w - 6, -h + 40); ctx.set_line_width(9); ctx.stroke()
    rrect(ctx, -w - 14, -26, 2*w + 28, 40, 12); ctx.set_source(grad(ctx, -26, 14, '#d06a2a', '#8e3a16')); ctx.fill()
    rrect(ctx, 60, -80, 46, 40, 8); ctx.set_source_rgba(*hexc('#3a7fd0')); ctx.fill()   # water cup
    ctx.restore()

def tv(ctx, x, y, t, on=True):
    ctx.save(); ctx.translate(x, y)
    rrect(ctx, -150, 0, 300, 70, 10); ctx.set_source(grad(ctx, 0, 70, '#8a5a32', '#5a3820')); ctx.fill()
    rrect(ctx, -170, -230, 340, 225, 18); ctx.set_source_rgba(*hexc('#1d1d24')); ctx.fill()
    rrect(ctx, -150, -212, 300, 188, 10)
    if on:
        ph = int(t*1.6) % 3
        cols = (('#5ac8ff', '#ffd25a'), ('#ff7a8a', '#7ae0a0'), ('#b48aff', '#ffb35a'))[ph]
        ctx.set_source(grad(ctx, -212, -24, cols[0], cols[1])); ctx.fill()
        ctx.arc(-40 + 30*math.sin(t*2), -120, 40, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
        ctx.rectangle(-130, -60, 260, 20); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    else:
        ctx.set_source_rgba(*hexc('#2a2a33')); ctx.fill()
    ctx.restore()

def musicnote(ctx, x, y, s, a):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_source_rgba(1, 0.85, 0.2, a)
    ctx.save(); ctx.scale(1.3, 1); ctx.arc(0, 0, 16, 0, 2*math.pi); ctx.restore(); ctx.fill()
    ctx.rectangle(14, -70, 7, 70); ctx.fill(); ctx.move_to(21, -70); ctx.curve_to(40, -60, 46, -40, 34, -26); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()

def hamsa(ctx, x, t, arm=0.0, talk=0.0, face=-1, s=1.0, y=None):
    y = FLOOR if y is None else y
    M.person(ctx, x, y, s, HAM[0], HAM[1], False, talk, arm, face, None, t); cheeks(ctx, x, y, s, face)
    bob = 3*s*math.sin(t*3 + x); hy = y + (-430)*s + bob
    ctx.move_to(x + (face*10 - 26)*s, hy + 25*s); ctx.curve_to(x + (face*10 - 8)*s, hy + 14*s, x + (face*10 + 8)*s, hy + 14*s, x + (face*10 + 26)*s, hy + 25*s)
    ctx.set_source_rgba(0.12, 0.08, 0.05, 1); ctx.set_line_width(9*s); ctx.stroke()
    ctx.save(); ctx.translate(x, hy - 40*s); ctx.scale(s, 0.55*s); ctx.arc(0, 0, 62, math.pi, 2*math.pi); ctx.restore()
    ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()

def kunjamma(ctx, x, t, arm=0.0, talk=0.0, face=1, s=1.0, y=None, walk=0.0):
    y = FLOOR if y is None else y
    M.person(ctx, x, y, s, KUN[0], KUN[1], True, talk, arm, face, None, t*(1 + 3*walk)); cheeks(ctx, x, y, s, face)

def shop_bg():
    """Kozhikode Sunday market bird shop: tiled roof, Malayalam board, hanging cages, crates."""
    if 's' in _bgc: return _bgc['s']
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ctx.set_source(grad(ctx, 0, 760, '#ff9a5c', '#ffe2b0')); ctx.paint()
    ctx.arc(860, 230, 90, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff4cf')); ctx.fill()
    ctx.arc(860, 230, 140, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 0.85, 0.3); ctx.fill()
    for cx, cy, s in ((200, 190, 1.0), (520, 300, 0.7)):
        for dx, dy, r in ((0, 0, 44), (52, -18, 54), (108, 0, 44)): ctx.arc(cx + dx*s, cy + dy*s, r*s, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
    for k, (y0, c) in enumerate(((600, '#5fae8e'), (660, '#2f8a6a'))):
        ctx.move_to(0, H)
        for xx in range(0, W + 40, 20): ctx.line_to(xx, y0 + 30*math.sin(xx/150 + k*2))
        ctx.line_to(W, H); ctx.close_path(); ctx.set_source_rgba(*hexc(c)); ctx.fill()
    for (px, py, s) in ((40, 900, 1.15), (1030, 900, 1.2)): palm(ctx, px, py, s, '#1f6a3a')
    ctx.rectangle(110, 560, W - 220, FLOOR - 560); ctx.set_source(grad(ctx, 560, FLOOR, '#fbe7b8', '#e8c27c')); ctx.fill()
    ctx.move_to(50, 600); ctx.line_to(170, 440); ctx.line_to(W - 170, 440); ctx.line_to(W - 50, 600); ctx.close_path(); ctx.set_source(grad(ctx, 440, 600, '#cc5f34', '#8e3a1e')); ctx.fill()
    for k in range(7):
        yy = 458 + k*21; q = (600 - yy)*0.75; ctx.move_to(54 + q, yy); ctx.line_to(W - 54 - q, yy); ctx.set_source_rgba(0.3, 0.1, 0.04, 0.35); ctx.set_line_width(3); ctx.stroke()
    rrect(ctx, 190, 612, W - 380, 104, 14); ctx.set_source_rgba(*hexc('#1f4fa8')); ctx.fill()
    rrect(ctx, 200, 622, W - 400, 84, 10); ctx.set_source_rgba(1, 0.88, 0.45, 1); ctx.set_line_width(5); ctx.stroke()
    mltext.draw(ctx, 'ഹംസ പക്ഷിക്കട', W/2, 664, 54, color=(1, 0.97, 0.88), stroke=None, max_w=W - 440)
    ctx.rectangle(160, 736, W - 320, FLOOR - 736); ctx.set_source(grad(ctx, 736, FLOOR, '#4a3122', '#6e4a30')); ctx.fill()
    g = cairo.RadialGradient(W/2, 800, 10, W/2, 800, 330); g.add_color_stop_rgba(0, 1, 0.8, 0.4, 0.45); g.add_color_stop_rgba(1, 1, 0.8, 0.4, 0); ctx.set_source(g); ctx.rectangle(160, 736, W - 320, FLOOR - 736); ctx.fill()
    # small hanging cages with birds inside the shop
    for k, cx in enumerate((250, 420, 660, 830)):
        ctx.move_to(cx, 736); ctx.line_to(cx, 790); ctx.set_source_rgba(0.2, 0.15, 0.1, 1); ctx.set_line_width(4); ctx.stroke()
        cage(ctx, cx, 960, 0.42, k*1.3, True, 1 if k % 2 else -1)
    ctx.rectangle(0, FLOOR - 4, W, H); ctx.set_source(grad(ctx, FLOOR, H, '#dcb078', '#a4744a')); ctx.fill()
    rnd = random.Random(3)
    for k in range(60): ctx.save(); ctx.translate(rnd.uniform(0, W), rnd.uniform(FLOOR + 10, H)); ctx.scale(2.5, 1); ctx.arc(0, 0, rnd.uniform(2, 6), 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(0.35, 0.2, 0.1, 0.22); ctx.fill()
    _bgc['s'] = surf; return surf

def room_bg():
    """Kunjamma's home: peach wall, barred window with palms, framed picture, plant, red-oxide floor."""
    if 'r' in _bgc: return _bgc['r']
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ctx.set_source(grad(ctx, 0, FLOOR, '#ffd9b8', '#f5b98e')); ctx.paint()
    rrect(ctx, 90, 300, 380, 400, 14); ctx.set_source(grad(ctx, 300, 700, '#7fd0ff', '#d8f4ff')); ctx.fill()
    palm(ctx, 260, 720, 0.7, '#2c7a44')
    ctx.set_source_rgba(*hexc('#7a4a26')); ctx.set_line_width(16); rrect(ctx, 90, 300, 380, 400, 14); ctx.stroke()
    for k in range(1, 6): ctx.move_to(90 + k*380/6, 300); ctx.line_to(90 + k*380/6, 700); ctx.set_line_width(7); ctx.stroke()
    rrect(ctx, 640, 230, 230, 170, 8); ctx.set_source_rgba(*hexc('#8a5a2a')); ctx.fill()
    rrect(ctx, 656, 246, 198, 138, 4); ctx.set_source(grad(ctx, 246, 384, '#ffb36b', '#6cc0a0')); ctx.fill()
    ctx.arc(760, 290, 22, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 0.8, 1); ctx.fill()
    ctx.rectangle(0, FLOOR - 40, W, 40); ctx.set_source_rgba(*hexc('#e8a070')); ctx.fill()
    ctx.rectangle(0, FLOOR, W, H); ctx.set_source(grad(ctx, FLOOR, H, '#b8503a', '#8a3424')); ctx.fill()
    for k in range(8): ctx.move_to(0, FLOOR + 40 + k*k*12); ctx.line_to(W, FLOOR + 40 + k*k*12); ctx.set_source_rgba(0, 0, 0, 0.1); ctx.set_line_width(3); ctx.stroke()
    # plant
    rrect(ctx, 960, FLOOR - 120, 90, 120, 12); ctx.set_source_rgba(*hexc('#c86a3a')); ctx.fill()
    for k in range(7):
        a = -math.pi/2 + (k - 3)*0.32; ctx.move_to(1005, FLOOR - 120); ctx.curve_to(1005 + math.cos(a)*60, FLOOR - 120 + math.sin(a)*90, 1005 + math.cos(a)*120, FLOOR - 120 + math.sin(a)*150, 1005 + math.cos(a)*130, FLOOR - 120 + math.sin(a)*190)
        ctx.set_source_rgba(*hexc('#2f8a44')); ctx.set_line_width(14); ctx.stroke()
    # cage stand
    ctx.rectangle(220, 870, 120, 16); ctx.set_source_rgba(*hexc('#6a4024')); ctx.fill(); ctx.rectangle(272, 880, 16, FLOOR - 880); ctx.fill()
    ctx.rectangle(220, FLOOR - 14, 120, 14); ctx.fill()
    _bgc['r'] = surf; return surf

def calendar(ctx, x, y, day, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(0.03)
    rrect(ctx, -250, -270, 500, 540, 30); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    rrect(ctx, -260, -280, 500, 540, 30); ctx.set_source_rgba(*hexc('#fffaf0')); ctx.fill()
    rrect(ctx, -260, -280, 500, 150, 30); ctx.set_source_rgba(*hexc('#d9483b')); ctx.fill(); ctx.rectangle(-260, -170, 500, 40); ctx.fill()
    text(ctx, 'ദിവസം', -10, -180, 84, '#ffffff'); text(ctx, str(day), -10, 160, 270, '#2b2622'); ctx.restore()

def word_counter(ctx, x, y, p):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    rrect(ctx, -230, -120, 460, 240, 36); ctx.set_source_rgba(*hexc('#2b2622')); ctx.fill()
    text(ctx, 'തത്ത പറഞ്ഞത്', 0, -40, 54, '#ffd23f')
    text(ctx, '0 വാക്ക്', 0, 80, 96, '#ff6a5a'); ctx.restore()

# ------------------------------------------------------------------ beats
BEATS = [
 dict(id='h1', sc='road', ml='ബുദ്ധിയുള്ളവർ മാത്രം ഇത് കാണുക!', cap='*ബുദ്ധിയുള്ളവർ* മാത്രം ഇത് *കാണുക!*'),
 dict(id='s1', sc='shop', ml='കോഴിക്കോട്ടെ ഞായറാഴ്ച ചന്തയിൽ, കുഞ്ഞമ്മ ഒരു തത്തയെ വാങ്ങാൻ പോയി.', cap='കുഞ്ഞമ്മ ചന്തയിൽ *തത്തയെ* വാങ്ങാൻ പോയി'),
 dict(id='s3', sc='hamsa2', spk=MALE, ml='ഈ തത്ത, കേൾക്കുന്ന എല്ലാ വാക്കും, അതുപോലെ തിരിച്ചു പറയും!', cap='ഹംസ: കേൾക്കുന്ന *എല്ലാ വാക്കും* തിരിച്ചു പറയും!'),
 dict(id='s4', sc='pay', ml='കുഞ്ഞമ്മ സന്തോഷത്തോടെ, രണ്ടായിരം രൂപ കൊടുത്ത്, തത്തയെ വീട്ടിൽ കൊണ്ടുവന്നു.', cap='*₹2000* കൊടുത്ത് തത്തയെ *വീട്ടിൽ* കൊണ്ടുവന്നു'),
 dict(id='s5', sc='home', ml='എല്ലാ ദിവസവും അവൾ തത്തയോട് സംസാരിച്ചു, പാട്ടു പാടി, ടിവിയും വെച്ചു.', cap='ദിവസവും *സംസാരിച്ചു*, പാട്ടു പാടി, *ടിവി* വെച്ചു'),
 dict(id='s6', sc='month', ml='പക്ഷേ, ഒരു മാസം കഴിഞ്ഞിട്ടും, തത്ത ഒരൊറ്റ വാക്കു പോലും പറഞ്ഞില്ല!', cap='ഒരു മാസമായിട്ടും *ഒരു വാക്കു പോലും* പറഞ്ഞില്ല!'),
 dict(id='s7', sc='shock', ml='കുഞ്ഞമ്മ ഞെട്ടിപ്പോയി! ഹംസ പറ്റിച്ചതാണോ?', cap='കുഞ്ഞമ്മ ഞെട്ടി! ഹംസ *പറ്റിച്ചോ?*'),
 dict(id='s8', sc='no', ml='ഇല്ല! ഹംസ കള്ളം പറഞ്ഞില്ല. ശരിക്കുള്ള തത്തയാണ്, നന്നായി തിന്നും, കളിക്കും.', cap='കള്ളമില്ല! *ശരിക്കുള്ള തത്ത*, നന്നായി തിന്നും'),
 dict(id='q1', sc='night', pre=0.3, ml='ഹംസ പറഞ്ഞത് സത്യം. പക്ഷേ, തത്ത ഒന്നും മിണ്ടുന്നില്ല. ഇതെങ്ങനെ സാധിക്കും?', cap='സത്യം! പക്ഷേ മിണ്ടുന്നില്ല. *ഇതെങ്ങനെ സാധിക്കും?*'),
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
            cage(ctx, W/2, 1130, 1.25, t, True, 1, 0.15*math.sin(t*2))
            for k, (qx, qy) in enumerate(((150, 360), (930, 340), (170, 820), (910, 820))):
                text(ctx, '?', qx, qy + 12*math.sin(t*4+k), 150, '#ffd23f', alpha=prog(t, t0+0.2+k*0.08, 0.2), stroke='#2b2622', sw=8)
        elif sc == 'shop':
            ctx.set_source_surface(shop_bg()); ctx.paint(); ps = sprog(t, t0, d*0.5)
            hamsa(ctx, 800, t, face=-1, y=FLOOR + 80)
            kunjamma(ctx, lerp(-120, 330, ps), t, walk=1 - ps, arm=0.8 if ps > 0.95 else 0.0, y=FLOOR + 80)
            chip(ctx, 300, 200, 'കോഴിക്കോട്', prog(t, t0 + 0.15, 0.3), '#d9283b', size=62); chip(ctx, 760, 340, 'ഞായറാഴ്ച ചന്ത', prog(t, t0 + d*0.3, 0.3), '#1f6a3a', size=58)
        elif sc in ('hamsa', 'hamsa2'):
            ctx.set_source_surface(shop_bg()); ctx.paint()
            if sc == 'hamsa':
                hamsa(ctx, 760, t, face=-1, arm=0.6, talk=talk() if t > t0 + d*0.4 else 0)
                kunjamma(ctx, 290, t, face=1)
                chip(ctx, 760, 330, 'ഹംസ', prog(t, t0 + 0.1, 0.3), '#1f4fa8', size=70)
            else:
                ctx.set_source_rgba(0.1, 0.05, 0.2, 0.25); ctx.paint()
                sunburst(ctx, 330, 760, t*1.5, '#ffe27a', '#ffb84a', a=0.35)
                cage(ctx, 330, 1120, 1.25, t, True, 1, 0.1*math.sin(t*2))
                hamsa(ctx, 820, t, face=-1, arm=0.9, talk=talk(), s=1.05, y=FLOOR + 70)
                chip(ctx, 840, 560, 'ഹംസ', prog(t, t0 + 0.1, 0.3), '#1f4fa8', size=60)
                HS.bubble_talk(ctx, 540, 230, 'എല്ലാ വാക്കും!', prog(t, t0 + d*0.35, 0.3), size=80, tail=-1)
                for k, w_ in enumerate(('ഹലോ', 'ചായ', 'അമ്മ')):
                    chip(ctx, 170 + k*230, 430, w_, prog(t, t0 + d*(0.55 + k*0.1), 0.25), ('#2fa86a', '#d9283b', '#1f4fa8')[k], size=50)
        elif sc == 'pay':
            ctx.set_source_surface(shop_bg()); ctx.paint()
            hamsa(ctx, 820, t, face=-1, arm=0.7 if t < t0 + d*0.5 else 0.0, y=FLOOR + 80)
            kunjamma(ctx, 260, t, face=1, arm=0.8, talk=talk() if t < t0 + d*0.3 else 0, y=FLOOR + 80)
            q = sprog(t, t0 + d*0.15, d*0.3)
            if q < 1: M.note(ctx, lerp(380, 700, q), lerp(820, 780, q) - 80*math.sin(q*math.pi), '₹2000', 1.1, 0.2*math.sin(t*3))
            else: M.note(ctx, 720, 860, '₹2000', 0.9, 0.1)
            c = sprog(t, t0 + d*0.5, d*0.3)
            cage(ctx, lerp(640, 470, c), 1110, 0.8, t, True, -1)
            M.bubble(ctx, 540, 260, '₹2000', prog(t, t0 + d*0.12, 0.3), size=90)
        elif sc == 'home':
            ctx.set_source_surface(room_bg()); ctx.paint()
            tv(ctx, 820, 900, t, on=t > t0 + d*0.7)
            cage(ctx, 280, 870, 0.85, t, True, 1, 0.12*math.sin(t*1.7))
            kunjamma(ctx, 560, t, face=-1, arm=0.6, talk=talk())
            HS.bubble_talk(ctx, 560, 220, 'ഹലോ തത്തമ്മേ!', prog(t, t0 + 0.15, 0.3), size=66, tail=1)
            if t > t0 + d*0.4:
                for k in range(5):
                    ph = ((t - t0)*0.5 + k*0.2) % 1
                    musicnote(ctx, 520 + 80*math.sin(k*2 + t), 640 - ph*380, 0.9, 1 - ph)
            if t > t0 + d*0.7:
                chip(ctx, 820, 560, 'ടിവി', prog(t, t0 + d*0.7, 0.25), '#1f4fa8', size=58)
        elif sc == 'month':
            ctx.set_source_surface(room_bg()); ctx.paint(); ctx.set_source_rgba(0.05, 0.05, 0.2, 0.3); ctx.paint()
            day = min(30, 1 + int(prog(t, t0, d*0.6)*29))
            calendar(ctx, 740, 470, day, 0.85)
            cage(ctx, 280, 870, 0.85, t, True, 1)
            HS.bubble_talk(ctx, 330, 300, '. . .', 1.0 if t > t0 + 0.2 else 0, size=80, tail=-1)
            word_counter(ctx, 700, 900, prog(t, t0 + d*0.65, 0.3))
        elif sc == 'shock':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); sunburst(ctx, W/2, 640, t*2, '#ff8a5a', '#c2307a', a=0.6)
            zz = 1 + 0.25*back(prog(t, t0, 0.35))
            ctx.save(); ctx.translate(W/2, 1150); ctx.scale(zz, zz); ctx.translate(-W/2, -1150)
            kunjamma(ctx, W/2, t, face=1, arm=1.0, s=1.5, y=1500)
            ctx.restore()
            sweat(ctx, W/2 + 120, 640, prog(t, t0 + 0.3, 0.6))
            HS.bubble_talk(ctx, W/2, 230, 'ഹംസ പറ്റിച്ചോ?', prog(t, t0 + d*0.45, 0.3), col='#d9283b', tc='#ffffff', size=78, tail=1)
        elif sc == 'no':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.9, 1))
            chip(ctx, W/2 - 80, 230, 'ഹംസയുടെ കള്ളം', prog(t, t0 + 0.05, 0.3), '#5a4a8a', size=74); nosign(ctx, 930, 230, 74, prog(t, t0 + 0.5, 0.3))
            chip(ctx, W/2 - 80, 440, 'കളിപ്പാട്ട തത്ത', prog(t, t0 + d*0.35, 0.3), '#5a4a8a', size=74); nosign(ctx, 930, 440, 74, prog(t, t0 + d*0.35 + 0.45, 0.3))
            cage(ctx, 300, 1110, 0.8, t, True, 1, hop=abs(math.sin(t*5))*20 if t > t0 + d*0.7 else 0)
            chip(ctx, 740, 760, 'നന്നായി തിന്നും', prog(t, t0 + d*0.7, 0.3), '#2fa86a', size=60)
            chip(ctx, 740, 930, 'കളിക്കും', prog(t, t0 + d*0.82, 0.3), '#2fa86a', size=60)
        elif sc == 'night':
            ctx.set_source_surface(B.bg('night')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.8, 1))
            glowq(ctx, W/2, 640, t, prog(t, t0+0.1, 0.45))
            cage(ctx, 230, 1130, 0.75, t, True, 1); kunjamma(ctx, 860, t, face=-1, s=0.95)
            chip(ctx, 240, 300, 'എല്ലാ വാക്കും', prog(t, t0 + 0.5, 0.3), '#2fa86a', size=56); chip(ctx, 830, 300, '0 വാക്ക്', prog(t, t0 + d*0.45, 0.3), '#d9283b', size=56)
        elif sc == 'think':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); ctx.set_source_rgba(0.03, 0.03, 0.1, 0.3); ctx.paint()
            M.bubble(ctx, W/2, 220, 'എന്തുകൊണ്ട് മിണ്ടുന്നില്ല?', 1.0, size=60)
            M.clock5(ctx, W/2, 590, t, b['t1'] + 0.1, r=170)
            cage(ctx, W/2, 1130, 0.75, t, True, 1)
        elif sc in ('cta', 'follow'):
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.9, 0.7, 1))
            B.brain(ctx, W/2, 180, 0.8, t)
            PS.comment_box(ctx, 330, 'ഉത്തരം', t, tl.by['c1']['t0'])
            if sc == 'follow':
                PS.follow_btn(ctx, W/2, 820, t, following=(t - t0) > 1.8)
                text(ctx, 'എല്ലാ ദിവസവും പുതിയ കടങ്കഥകൾ', W/2, 1020, 54, '#ffd23f')
            else:
                pill(ctx, W/2, 760, 760, 100, '#2fa86a', 'ഉത്തരം കമന്റ് ചെയ്യൂ!', size=54, p=prog(t, t0+0.2, 0.3)); cage(ctx, W/2, 1130, 0.65, t, True, 1)
        elif sc == 'share':
            ctx.set_source_surface(shop_bg()); ctx.paint(); bokeh(ctx, t)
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
        if sc == 'shop': sfx += [(t0+0.15, 'pop', 0.4), (t0+d*0.3, 'pop', 0.4)]
        if sc == 'hamsa': sfx.append((t0+0.1, 'pop', 0.4))
        if sc == 'hamsa2': sfx += [(t0+d*0.35, 'pop', 0.5)] + [(t0+d*(0.55+k*0.1), 'pop', 0.35) for k in range(3)]
        if sc == 'pay': sfx += [(t0+d*0.15, 'coin', 0.5), (t0+d*0.45, 'register', 0.5)]
        if sc == 'home': sfx += [(t0+0.15, 'pop', 0.4), (t0+d*0.7, 'pop', 0.4)]
        if sc == 'month':
            for k in range(10): sfx.append((t0 + d*0.6*k/10, 'tick', 0.3))
            sfx.append((t0+d*0.65, 'wrong', 0.35))
        if sc == 'shock': sfx += [(t0+0.05, 'thud', 0.6), (t0+d*0.45, 'pop', 0.5)]
        if sc == 'no':
            for tv_ in (0.0, d*0.35): sfx += [(t0+tv_+0.05, 'pop', 0.5), (t0+tv_+0.5, 'wrong', 0.28)]
            sfx += [(t0+d*0.7, 'right', 0.4), (t0+d*0.82, 'pop', 0.4)]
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
