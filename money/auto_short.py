"""9:16 STORY RIDDLE Short for Kandupidi (10 Dec 2026, run C). All on-screen text Malayalam.
Riddle: in Thiruvananthapuram Sasi takes Babu's auto, sits behind and says only "Thampanoor railway station". He talks
non-stop; Babu touches his ear, shakes his head: "I can't hear" (gesture). Sasi keeps quiet the whole ride. The auto stops
right at Thampanoor station; after five steps Sasi realises Babu CAN hear. Sasi wrote nothing, pointed at nothing,
showed no map; Babu never saw Sasi's face; nobody else was there. How did he know?
ANSWER (hidden, auto_verify.py): Babu took him to the place Sasi had only SAID aloud, so he heard it.
python3 auto_short.py stills | fake stills | audio | render"""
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
OUT = '/home/claude/money/outs_auto'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_The_Deaf_Auto_Driver_Mini'
grad, palm, bokeh, sunburst, chip, nosign, glowq, sweat, cheeks = B.grad, B.palm, B.bokeh, B.sunburst, B.chip, B.nosign, B.glowq, B.sweat, B.cheeks
SASI = ('#2f6fd0', '#f4f1e8')
BABU = ('#b8975a', '#f0ece0')     # khaki auto-driver uniform
CAP_Y = 1250
ROAD0, ROAD1 = 960, 1130
LANE = 1090
_bgc = {}

def city_bg():
    """Thiruvananthapuram street, morning: warm sky, buildings with tiled roofs, palms, road."""
    if 'c' in _bgc: return _bgc['c']
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ctx.set_source(grad(ctx, 0, 950, '#ffb070', '#ffe7b8')); ctx.paint()
    ctx.arc(800, 300, 110, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff4cf')); ctx.fill()
    ctx.arc(800, 300, 150, 0, 2*math.pi); ctx.set_source_rgba(1, 0.97, 0.85, 0.35); ctx.fill()
    rnd = random.Random(11)
    for k in range(5):
        cx, cy, s = rnd.uniform(0, W), rnd.uniform(140, 480), rnd.uniform(0.8, 1.4)
        for dx, dy, r in ((0, 0, 46), (56, -20, 58), (116, 0, 46), (56, 16, 50)):
            ctx.arc(cx + dx*s, cy + dy*s, r*s, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()
    # far buildings
    x = -20
    while x < W:
        w = rnd.uniform(110, 190); h = rnd.uniform(220, 420)
        col = rnd.choice(('#e9c9a0', '#d9b48a', '#f0dcc0', '#cfd8c8', '#e8d0b8'))
        ctx.rectangle(x, ROAD0 - 60 - h, w, h + 60); ctx.set_source_rgba(*hexc(col)); ctx.fill()
        ctx.move_to(x - 12, ROAD0 - 60 - h); ctx.line_to(x + w/2, ROAD0 - 120 - h); ctx.line_to(x + w + 12, ROAD0 - 60 - h); ctx.close_path()
        ctx.set_source_rgba(*hexc('#b5552e')); ctx.fill()
        for r in range(int(h // 90)):
            for c in range(int(w // 60)):
                rrect(ctx, x + 18 + c*60, ROAD0 - 30 - h + 30 + r*90, 30, 44, 4); ctx.set_source_rgba(*hexc('#6a8aa0', 0.8)); ctx.fill()
        x += w + rnd.uniform(6, 30)
    for (px, py, s) in ((60, ROAD0 - 40, 1.0), (520, ROAD0 - 50, 0.8), (990, ROAD0 - 40, 1.05)): palm(ctx, px, py, s, '#2c6a44')
    # footpath + road
    ctx.rectangle(0, ROAD0 - 60, W, 60); ctx.set_source(grad(ctx, ROAD0 - 60, ROAD0, '#c8c0b0', '#a8a090')); ctx.fill()
    for xx in range(0, W, 90): ctx.rectangle(xx, ROAD0 - 60, 4, 60); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()
    ctx.rectangle(0, ROAD0, W, ROAD1 - ROAD0); ctx.set_source(grad(ctx, ROAD0, ROAD1, '#5a5a64', '#42424c')); ctx.fill()
    ctx.rectangle(0, ROAD1, W, H - ROAD1); ctx.set_source(grad(ctx, ROAD1, H, '#9a9284', '#6a6458')); ctx.fill()
    _bgc['c'] = surf
    return surf

def station_bg():
    """Thampanoor railway station front: maroon-red building, arches, clock, Malayalam board."""
    if 's' in _bgc: return _bgc['s']
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ctx.set_source(grad(ctx, 0, 950, '#ff9e62', '#ffe2b0')); ctx.paint()
    # building
    ctx.rectangle(40, 430, W - 80, ROAD0 - 430); ctx.set_source(grad(ctx, 430, ROAD0, '#b2453a', '#8a2e28')); ctx.fill()
    ctx.move_to(20, 430); ctx.line_to(W/2, 330); ctx.line_to(W - 20, 430); ctx.close_path(); ctx.set_source_rgba(*hexc('#6e231f')); ctx.fill()
    ctx.rectangle(W/2 - 90, 250, 180, 190); ctx.set_source_rgba(*hexc('#a23d33')); ctx.fill()
    ctx.move_to(W/2 - 110, 250); ctx.line_to(W/2, 190); ctx.line_to(W/2 + 110, 250); ctx.close_path(); ctx.set_source_rgba(*hexc('#6e231f')); ctx.fill()
    ctx.arc(W/2, 330, 56, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff6dc')); ctx.fill()
    ctx.set_source_rgba(0.2, 0.15, 0.1, 1); ctx.set_line_width(6); ctx.arc(W/2, 330, 56, 0, 2*math.pi); ctx.stroke()
    ctx.move_to(W/2, 330); ctx.line_to(W/2, 292); ctx.stroke(); ctx.move_to(W/2, 330); ctx.line_to(W/2 + 26, 340); ctx.stroke()
    for k in range(5):     # arches
        ax = 120 + k*210
        ctx.move_to(ax, ROAD0 - 60); ctx.line_to(ax, 760); ctx.arc(ax + 70, 760, 70, math.pi, 0); ctx.line_to(ax + 140, ROAD0 - 60); ctx.close_path()
        ctx.set_source_rgba(*hexc('#3a1a18')); ctx.fill()
        ctx.move_to(ax, 760); ctx.arc(ax + 70, 760, 70, math.pi, 0); ctx.set_source_rgba(*hexc('#f2e2c0')); ctx.set_line_width(8); ctx.stroke()
    for k in range(5):
        rrect(ctx, 130 + k*210, 600, 120, 60, 6); ctx.set_source_rgba(*hexc('#f0d890', 0.85)); ctx.fill()
    # board
    rrect(ctx, 150, 455, W - 300, 110, 14); ctx.set_source_rgba(*hexc('#1f4a8a')); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(5); rrect(ctx, 160, 465, W - 320, 90, 10); ctx.stroke()
    mltext.draw(ctx, 'തമ്പാനൂർ റെയിൽവേ സ്റ്റേഷൻ', W/2, 510, 52, color=(1, 1, 1), stroke=None, max_w=W - 360)
    for (px, py, s) in ((30, ROAD0 - 40, 0.9), (1050, ROAD0 - 40, 0.95)): palm(ctx, px, py, s, '#2c6a44')
    ctx.rectangle(0, ROAD0 - 60, W, 60); ctx.set_source(grad(ctx, ROAD0 - 60, ROAD0, '#c8c0b0', '#a8a090')); ctx.fill()
    ctx.rectangle(0, ROAD0, W, ROAD1 - ROAD0); ctx.set_source(grad(ctx, ROAD0, ROAD1, '#5a5a64', '#42424c')); ctx.fill()
    ctx.rectangle(0, ROAD1, W, H - ROAD1); ctx.set_source(grad(ctx, ROAD1, H, '#9a9284', '#6a6458')); ctx.fill()
    _bgc['s'] = surf
    return surf

def road_dashes(ctx, off):
    for k in range(-1, 9):
        xx = (k*160 - off) % (W + 160) - 160
        ctx.rectangle(xx, (ROAD0 + ROAD1)/2 - 5, 90, 10); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()

def auto(ctx, x, y, s, t=0.0, moving=0.0, sasi=True, babu=True, sasi_talk=0.0, sasi_mood=None, babu_arm=0.0):
    """Kerala auto-rickshaw, side view facing right, with Babu (front) and Sasi (back seat) inside."""
    ctx.save(); ctx.translate(x, y + (1.2*math.sin(t*22) if moving else 0)); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, 0.12); ctx.arc(0, 0, 300, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    # canopy (yellow) + dark openings
    ctx.move_to(-270, -250); ctx.curve_to(-280, -420, -200, -480, 0, -480); ctx.curve_to(150, -480, 240, -440, 250, -250); ctx.close_path()
    ctx.set_source(grad(ctx, -480, -250, '#ffd83a', '#d2a218')); ctx.fill()
    rrect(ctx, -240, -430, 250, 185, 30); ctx.set_source_rgba(*hexc('#2a2230')); ctx.fill()
    ctx.move_to(30, -440); ctx.line_to(190, -430); ctx.line_to(236, -250); ctx.line_to(30, -250); ctx.close_path(); ctx.set_source_rgba(*hexc('#2a2a36')); ctx.fill()
    # people inside (drawn before the lower body so their legs are hidden)
    if sasi:
        M.person(ctx, -110, -60, 0.62, SASI[0], SASI[1], False, sasi_talk, 0.0, 1, None, t*0.3)
        if sasi_mood == 'sad':
            ctx.move_to(-130, -330); ctx.line_to(-104, -324); ctx.set_source_rgba(0.1, 0.07, 0.05, 1); ctx.set_line_width(5); ctx.stroke()
    if babu:
        M.person(ctx, 120, -60, 0.62, BABU[0], BABU[1], False, 0.0, babu_arm, 1, None, t*0.3)
    # windscreen glass + handlebar
    ctx.move_to(190, -430); ctx.line_to(236, -250); ctx.line_to(250, -250); ctx.line_to(212, -440); ctx.close_path(); ctx.set_source_rgba(0.75, 0.88, 1, 0.6); ctx.fill()
    # lower body
    ctx.move_to(-262, -60); ctx.line_to(-255, -255); ctx.line_to(160, -255); ctx.curve_to(230, -255, 272, -205, 282, -120); ctx.line_to(272, -60); ctx.close_path()
    ctx.set_source(grad(ctx, -255, -60, '#2c2c32', '#101014')); ctx.fill()
    ctx.rectangle(-258, -160, 530, 20); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
    ctx.arc(268, -175, 15, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff3c0')); ctx.fill()
    for wx in (-170, 190):
        ctx.arc(wx, -50, 52, 0, 2*math.pi); ctx.set_source_rgba(0.06, 0.06, 0.08, 1); ctx.fill()
        ctx.arc(wx, -50, 22, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#a8a8b0')); ctx.fill()
        a = t*14*moving
        for k in range(4):
            ctx.move_to(wx, -50); ctx.line_to(wx + 20*math.cos(a + k*math.pi/2), -50 + 20*math.sin(a + k*math.pi/2))
            ctx.set_source_rgba(0.3, 0.3, 0.35, 1); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def ear(ctx, x, y, s, p):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p)*s; ctx.scale(sc, sc)
    ctx.move_to(-10, -90); ctx.curve_to(70, -110, 90, -10, 40, 30); ctx.curve_to(20, 50, 30, 90, -10, 95); ctx.curve_to(-40, 95, -45, 60, -35, 40)
    ctx.curve_to(-60, 0, -60, -80, -10, -90); ctx.close_path(); ctx.set_source_rgba(*hexc('#e8a878')); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc('#7a4a2a')); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(-15, -55); ctx.curve_to(35, -65, 45, -10, 10, 10); ctx.curve_to(-5, 20, 5, 45, -10, 50); ctx.stroke()
    ctx.restore()

def bubble_talk(ctx, x, y, lab, p, col='#ffffff'):
    if p <= 0: return
    w = text_w(ctx, lab, 56) + 70
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    rrect(ctx, -w/2, -60, w, 110, 40); ctx.set_source_rgba(*hexc(col)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc('#2b2622')); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(-20, 48); ctx.line_to(-50, 100); ctx.line_to(10, 48); ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    text(ctx, lab, 0, 20, 56, '#2b2622'); ctx.restore()

def note(ctx, x, y, p):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.2); sc = back(p); ctx.scale(sc, sc)
    rrect(ctx, -90, -45, 180, 90, 8); ctx.set_source_rgba(*hexc('#c79bd8')); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(4); rrect(ctx, -80, -35, 160, 70, 6); ctx.stroke()
    text(ctx, '₹100', 0, 16, 44, '#3a1a4a'); ctx.restore()

# ------------------------------------------------------------------ beats
BEATS = [
 dict(id='h1', sc='road', ml='ബുദ്ധിയുള്ളവർ മാത്രം ഇത് കാണുക!', cap='*ബുദ്ധിയുള്ളവർ* മാത്രം ഇത് *കാണുക!*'),
 dict(id='s1', sc='city', ml='തിരുവനന്തപുരത്ത്, ശശി ഒരു ഓട്ടോയ്ക്ക് കൈ കാണിച്ചു.', cap='*തിരുവനന്തപുരം* – ശശി ഓട്ടോയ്ക്ക് *കൈ കാണിച്ചു*'),
 dict(id='s2', sc='board', ml='ഡ്രൈവർ ബാബുവിന്റെ പിന്നിലിരുന്ന്, ശശി ഇത്ര മാത്രം പറഞ്ഞു. തമ്പാനൂർ റെയിൽവേ സ്റ്റേഷൻ.', cap='ശശി പറഞ്ഞു: *തമ്പാനൂർ റെയിൽവേ സ്റ്റേഷൻ*'),
 dict(id='s3', sc='talk', ml='പിന്നെ ശശി നിർത്താതെ സംസാരിച്ചു. മഴ, ക്രിക്കറ്റ്, സിനിമ.', cap='ശശി *നിർത്താതെ* സംസാരിച്ചു!'),
 dict(id='s4', sc='deaf', ml='ബാബു ചെവിയിൽ തൊട്ട് തലയാട്ടി, എനിക്ക് ചെവി കേൾക്കില്ല, എന്ന് ആംഗ്യം കാണിച്ചു.', cap='ബാബു ആംഗ്യം കാണിച്ചു: *ചെവി കേൾക്കില്ല!*'),
 dict(id='s5', sc='quiet', ml='ശശിക്ക് വിഷമം തോന്നി. പിന്നെ ഒരക്ഷരം മിണ്ടിയില്ല.', cap='പിന്നെ ശശി *ഒരക്ഷരം മിണ്ടിയില്ല*'),
 dict(id='s6', sc='station', ml='ഓട്ടോ, കൃത്യം തമ്പാനൂർ റെയിൽവേ സ്റ്റേഷന്റെ മുന്നിൽ നിർത്തി.', cap='ഓട്ടോ *കൃത്യം സ്റ്റേഷന്റെ* മുന്നിൽ നിർത്തി'),
 dict(id='s7', sc='pay', ml='ശശി കാശ് കൊടുത്ത് ഇറങ്ങി, പെട്ടെന്ന് ഞെട്ടി നിന്നു!', cap='ശശി ഇറങ്ങി, പെട്ടെന്ന് *ഞെട്ടി!*'),
 dict(id='s8', sc='shock', ml='ബാബുവിന് ചെവി കേൾക്കാം! അയാൾ എന്നെ പറ്റിച്ചു!', cap='ബാബുവിന് *ചെവി കേൾക്കാം!* എന്നെ *പറ്റിച്ചു!*'),
 dict(id='s9', sc='no', ml='ശശി ഒന്നും എഴുതിയില്ല, മാപ്പ് കാണിച്ചില്ല, വഴി ചൂണ്ടിയില്ല. ബാബു ശശിയുടെ മുഖം കണ്ടില്ല.', cap='*എഴുതിയില്ല.* *മാപ്പില്ല.* *ചൂണ്ടിയില്ല.* *മുഖം കണ്ടില്ല.*'),
 dict(id='q1', sc='night', pre=0.3, ml='ശശി ഇത് എങ്ങനെ മനസ്സിലാക്കി?', cap='ശശി ഇത് *എങ്ങനെ* മനസ്സിലാക്കി?'),
 dict(id='th', sc='think', ml='ഉത്തരം ആലോചിക്കൂ!', cap='ഉത്തരം *ആലോചിക്കൂ...*', post=4.3),
 dict(id='c1', sc='cta', ml='നിങ്ങളുടെ ഉത്തരം കമന്റ് ചെയ്യൂ!', cap='*ഉത്തരം* കമന്റ് ചെയ്യൂ!'),
 dict(id='c3', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', cap='കൂടുതൽ രഹസ്യങ്ങൾക്ക് *ഫോളോ* ചെയ്യൂ!', post=0.5),
]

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
        elif sc == 'city':
            ctx.set_source_surface(city_bg()); ctx.paint()
            M.person(ctx, 800, ROAD0 - 10, 1.05, SASI[0], SASI[1], False, 0.0, 0.5 + 0.5*math.sin(t*8), -1, None, t)
            cheeks(ctx, 800, ROAD0 - 10, 1.05, -1)
            ps = sprog(t, t0 + 0.3, d*0.8)
            auto(ctx, lerp(-350, 420, ps), LANE, 0.95, t=t, moving=1 - ps, sasi=False)
            chip(ctx, W/2, 200, 'തിരുവനന്തപുരം', prog(t, t0 + 0.2, 0.3), '#d9283b', size=58)
            chip(ctx, 800, 330, 'ശശി', prog(t, t0 + d*0.4, 0.3), '#1f4fa8', size=52)
        elif sc == 'board':
            ctx.set_source_surface(city_bg()); ctx.paint()
            ctx.save(); zz = lerp(1.25, 1.4, sprog(t, t0, d)); ctx.translate(W/2, 1000); ctx.scale(zz, zz); ctx.translate(-W/2, -1000)
            auto(ctx, W/2, LANE, 1.15, t=t, sasi_talk=0.6*abs(math.sin(t*9)) if (t - t0) > d*0.5 else 0.0)
            ctx.restore()
            chip(ctx, 280, 190, 'ശശി', prog(t, t0 + 0.2, 0.3), '#1f4fa8', size=52)
            chip(ctx, 800, 190, 'ബാബു', prog(t, t0 + 0.6, 0.3), '#8a6a2a', size=52)
            bubble_talk(ctx, W/2, 360, 'തമ്പാനൂർ റെയിൽവേ സ്റ്റേഷൻ', prog(t, t0 + d*0.55, 0.3))
        elif sc == 'talk':
            ctx.set_source_surface(city_bg()); ctx.paint()
            road_dashes(ctx, t*900)
            for k in range(3):
                px = (W + 200) - ((t*500 + k*500) % (W + 400))
                palm(ctx, px, ROAD0 - 30, 0.9, '#2c6a44')
            auto(ctx, W/2 - 20, LANE, 1.1, t=t, moving=1.0, sasi_talk=0.7*abs(math.sin(t*11)))
            for k, (lab, bx, by) in enumerate((('മഴ', 250, 300), ('ക്രിക്കറ്റ്', 560, 220), ('സിനിമ', 800, 360), ('ബ്ലാ ബ്ലാ...', 400, 470))):
                bubble_talk(ctx, bx, by + 8*math.sin(t*5 + k), lab, prog(t, t0 + 0.2 + k*d*0.2, 0.3))
        elif sc == 'deaf':
            ctx.set_source_surface(city_bg()); ctx.paint()
            ctx.set_source_rgba(0.05, 0.05, 0.15, 0.25); ctx.paint()
            hs = 0.25*math.sin(t*9) if (t - t0) > d*0.3 else 0.0
            ctx.save(); ctx.translate(560, 1500); ctx.rotate(hs*0.12); ctx.translate(-560, -1500)
            M.person(ctx, 560, 1500, 2.2, BABU[0], BABU[1], False, 0.0, 1.0, 1, None, t)
            ctx.restore(); cheeks(ctx, 560, 1500, 2.2, 1)
            ear(ctx, 230, 420, 1.3, prog(t, t0 + 0.3, 0.3))
            nosign(ctx, 230, 420, 130, prog(t, t0 + 0.7, 0.3))
            chip(ctx, 800, 180, 'ബാബു', prog(t, t0 + 0.1, 0.3), '#8a6a2a', size=52)
            pill(ctx, 800, 330, 420, 100, '#d9283b', 'കേൾക്കില്ല', size=58, p=prog(t, t0 + d*0.5, 0.3))
        elif sc == 'quiet':
            ctx.set_source_surface(city_bg()); ctx.paint()
            road_dashes(ctx, t*900)
            auto(ctx, W/2 - 20, LANE, 1.1, t=t, moving=1.0, sasi_mood='sad')
            ctx.save(); ctx.translate(250, 330); sc_ = back(prog(t, t0 + d*0.45, 0.3)); ctx.scale(sc_ + 0.001, sc_ + 0.001)
            ctx.arc(0, 0, 100, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
            text(ctx, '...', 0, 20, 110, '#2b2622'); ctx.restore()
            nosign(ctx, 250, 330, 100, prog(t, t0 + d*0.55, 0.3))
            pill(ctx, 700, 330, 420, 100, '#2b2b33', 'നിശ്ശബ്ദം', size=56, p=prog(t, t0 + d*0.6, 0.3))
        elif sc == 'station':
            ctx.set_source_surface(station_bg()); ctx.paint()
            ps = sprog(t, t0, d*0.7)
            auto(ctx, lerp(-350, 540, ps), LANE, 0.95, t=t, moving=1 - ps)
            pill(ctx, W/2, 160, 560, 100, '#2fa86a', 'കൃത്യം ഇവിടെ!', size=58, p=prog(t, t0 + d*0.72, 0.3))
        elif sc == 'pay':
            ctx.set_source_surface(station_bg()); ctx.paint()
            auto(ctx, 330, LANE, 0.95, t=t, sasi=False)
            pw = sprog(t, t0 + d*0.35, d*0.45)
            sx = lerp(620, 860, pw)
            M.person(ctx, sx, ROAD0 + 120, 1.0, SASI[0], SASI[1], False, 0.0, 0.8 if pw < 0.05 else 0.0, 1 if pw < 0.95 else -1, None, t*(1 + 3*pw))
            cheeks(ctx, sx, ROAD0 + 120, 1.0, 1)
            note(ctx, lerp(560, 460, sprog(t, t0 + 0.3, 0.6)), 740, prog(t, t0 + 0.2, 0.3) * (1 - prog(t, t0 + 1.4, 0.3)))
            text(ctx, '!', sx, ROAD0 - 520, 150, '#ffd23f', stroke='#2b2622', sw=6, alpha=prog(t, t0 + d*0.82, 0.2))
        elif sc == 'shock':
            ctx.set_source_surface(station_bg()); ctx.paint()
            ctx.save(); zz = 1 + 0.2*sprog(t, t0, 0.5); ctx.translate(W/2, 1100); ctx.scale(zz, zz); ctx.translate(-W/2, -1100)
            sunburst(ctx, W/2, 640, t*3, '#ffcf5a', '#ff8a3c', a=0.4)
            M.person(ctx, W/2, 1180, 1.45, SASI[0], SASI[1], False, 0.9*abs(math.sin(t*9)), 0.0, 1, None, t); cheeks(ctx, W/2, 1180, 1.45, 1)
            ctx.restore()
            sweat(ctx, W/2 + 170, 430, prog(t, t0+0.5, 1.2))
            ear(ctx, 170, 300, 0.9, prog(t, t0 + 0.4, 0.3))
            pill(ctx, 300, 470, 300, 90, '#2fa86a', 'കേൾക്കാം!', size=50, p=prog(t, t0 + 0.8, 0.3))
            for k, (qx, qy) in enumerate(((910, 300),)):
                text(ctx, '!', qx, qy + 10*math.sin(t*6+k), 170, '#2b2622', alpha=prog(t, t0+0.2, 0.2))
        elif sc == 'no':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.9, 1))
            for k, (lab, yy) in enumerate((('എഴുതി കാണിച്ചില്ല', 260), ('മാപ്പ് കാണിച്ചില്ല', 490), ('വഴി ചൂണ്ടിയില്ല', 720), ('മുഖം കണ്ടില്ല', 950))):
                tv = d*(0.03 + k*0.22)
                chip(ctx, W/2 + 80, yy, lab, prog(t, t0 + tv, 0.3), '#5a4a8a', size=58)
                nosign(ctx, 130, yy, 70, prog(t, t0 + tv + 0.5, 0.3))
        elif sc == 'night':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.8, 1))
            glowq(ctx, W/2, 780, t, prog(t, t0+0.1, 0.45))
        elif sc == 'think':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); ctx.set_source_rgba(0.03, 0.03, 0.1, 0.3); ctx.paint()
            M.bubble(ctx, W/2, 250, 'ശശി എങ്ങനെ അറിഞ്ഞു?', 1.0, size=64)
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
        if sc == 'city': sfx.append((t0+0.2, 'pop', 0.4)); sfx.append((t0+d*0.4, 'pop', 0.4))
        if sc == 'board': sfx.append((t0+0.2, 'pop', 0.4)); sfx.append((t0+0.6, 'pop', 0.4)); sfx.append((t0+d*0.55, 'pop', 0.6))
        if sc == 'talk':
            for k in range(4): sfx.append((t0+0.2+k*d*0.2, 'pop', 0.45))
        if sc == 'deaf': sfx.append((t0+0.3, 'pop', 0.5)); sfx.append((t0+0.7, 'wrong', 0.4)); sfx.append((t0+d*0.5, 'pop', 0.5))
        if sc == 'quiet': sfx.append((t0+d*0.45, 'pop', 0.4)); sfx.append((t0+d*0.55, 'wrong', 0.35))
        if sc == 'station': sfx.append((t0+d*0.7, 'right', 0.45))
        if sc == 'pay': sfx.append((t0+0.25, 'coin', 0.5)); sfx.append((t0+d*0.82, 'thud', 0.6))
        if sc == 'shock': sfx.append((t0+0.05, 'thud', 0.8))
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
