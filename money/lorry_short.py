"""9:16 STORY RIDDLE Short for Kandupidi (7 Dec 2026, run A). All on-screen text Malayalam.
Riddle: Saji drives a black lorry on Thamarassery ghat, all lights off, no street lamps, no moon; a woman in an all-black
saree crosses; he sees her from far and stops. No torch, nothing shiny, no special glasses. How did he see her?
ANSWER (hidden, lorry_verify.py): it was daytime.  python3 lorry_short.py stills | fake stills | audio | render"""
import sys, math, os, random, cairo
sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/ml')
import mlpatch, mltext                      # Malayalam text everywhere (must be first)
import money as M
import wd
wd.W, wd.H = 1080, 1920; M.W, M.H = 1080, 1920
import beard_short as B
import money_short as MS
import change_short as CS
import rain_short as RS
import phones_short as PS
from wd import text, text_w, pill, render_raw
from pz import NARR, Timeline, clamp, prog, sprog, back, hexc, rrect, lerp, SR
import numpy as np, soundfile as sf
W, H = 1080, 1920
GROUND = 1100
OUT = '/home/claude/money/outs_lorry'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Lights_Off_No_Moon_Mini'
grad, palm, bokeh, sunburst, chip, nosign, glowq, sweat, cheeks = B.grad, B.palm, B.bokeh, B.sunburst, B.chip, B.nosign, B.glowq, B.sweat, B.cheeks
LEELA = ('#1c1c22', '#26262e')
GUARD = ('#3a5a9a', '#2b2b3a')
CAP_Y = 1250

ROAD0, ROAD1 = 900, 1110      # far / near edge of the ghat road
LANE = 1010                    # lorry wheel line
_gbg = {}

def ghat_bg():
    """Thamarassery ghat: overcast neutral sky (no sun, no moon), layered hills with a hairpin road, guard rail."""
    if 'g' in _gbg: return _gbg['g']
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ctx.set_source(grad(ctx, 0, 900, '#a9b9c9', '#dfe5ea')); ctx.paint()
    rnd = random.Random(4)
    for k in range(7):   # soft paper clouds
        cx, cy, s = rnd.uniform(0, W), rnd.uniform(120, 520), rnd.uniform(0.8, 1.6)
        for dx, dy, r in ((0, 0, 50), (60, -22, 62), (124, 0, 50), (60, 18, 54)):
            ctx.arc(cx + dx*s, cy + dy*s, r*s, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    layers = ((560, '#7d93a8', 90, 0.0), (650, '#5f8a7a', 70, 1.3), (760, '#3f7a5a', 55, 2.1))
    for y0, col, amp, ph in layers:
        ctx.move_to(0, H)
        for xx in range(0, W+40, 30): ctx.line_to(xx, y0 - amp*math.sin(xx/260 + ph) - 0.4*amp*math.sin(xx/90 + ph))
        ctx.line_to(W, H); ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    # hairpin road zig-zag on the mid hill
    ctx.set_source_rgba(*hexc('#8a8a92')); ctx.set_line_width(16)
    pts = [(80, 760), (560, 700), (230, 650), (700, 600), (420, 560), (900, 520)]
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(2); ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.stroke()
    # trees on the near slope
    for (x, y, s) in ((40, 860, 1.0), (180, 830, 0.7), (980, 850, 1.05), (860, 820, 0.65), (620, 800, 0.55)):
        palm(ctx, x, y, s, '#1f4a32')
    # road
    ctx.rectangle(0, ROAD0, W, ROAD1 - ROAD0); ctx.set_source(grad(ctx, ROAD0, ROAD1, '#55555f', '#3c3c46')); ctx.fill()
    for xx in range(0, W, 140):
        ctx.rectangle(xx + 20, (ROAD0 + ROAD1)/2 - 5, 80, 10); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
    # guard rail on the far edge (yellow-black posts)
    for xx in range(10, W, 70):
        rrect(ctx, xx, ROAD0 - 56, 16, 56, 4); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
        ctx.rectangle(xx, ROAD0 - 40, 16, 12); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.fill()
    ctx.rectangle(0, ROAD0 - 50, W, 10); ctx.set_source_rgba(*hexc('#c8ccd2')); ctx.fill()
    # near verge
    ctx.rectangle(0, ROAD1, W, H - ROAD1); ctx.set_source(grad(ctx, ROAD1, H, '#4f8a4a', '#2f5a32')); ctx.fill()
    for k in range(40):
        gx = rnd.uniform(0, W); gy = rnd.uniform(ROAD1 + 10, ROAD1 + 120)
        ctx.move_to(gx, gy); ctx.line_to(gx + 6, gy - 26); ctx.line_to(gx + 12, gy); ctx.set_source_rgba(0.2, 0.45, 0.2, 0.8); ctx.fill()
    _gbg['g'] = surf
    return surf

def ghat_sign(ctx, x, y, p):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    ctx.rectangle(-8, 0, 16, 200); ctx.set_source_rgba(*hexc('#6a6a72')); ctx.fill()
    rrect(ctx, -150, -120, 300, 130, 16); ctx.set_source_rgba(*hexc('#1f6a3a')); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(5); rrect(ctx, -140, -110, 280, 110, 12); ctx.stroke()
    mltext.draw(ctx, 'താമരശ്ശേരി ചുരം', 0, -55, 40, color=(1, 1, 1), stroke=None, max_w=260)
    ctx.restore()

def lorry(ctx, x, y, s, lights=False, t=0.0, driver=True, moving=0.0):
    """black Kerala goods lorry, side view facing right; (x, y) = point under the rear axle centre-ish."""
    ctx.save(); ctx.translate(x, y + (1.5*math.sin(t*20) if moving else 0)); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, 0.18); ctx.arc(20, 0, 300, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    # cargo body
    rrect(ctx, -280, -300, 380, 230, 10); ctx.set_source(grad(ctx, -300, -70, '#34343c', '#141418')); ctx.fill()
    for k in range(6): ctx.rectangle(-270 + k*62, -292, 4, 214); ctx.set_source_rgba(1, 1, 1, 0.06); ctx.fill()
    ctx.rectangle(-280, -130, 380, 18); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
    ctx.rectangle(-280, -112, 380, 10); ctx.set_source_rgba(*hexc('#d9283b')); ctx.fill()
    # cab
    ctx.move_to(110, -70); ctx.line_to(110, -270); ctx.line_to(220, -270); ctx.curve_to(250, -270, 262, -230, 268, -170)
    ctx.line_to(285, -150); ctx.line_to(285, -70); ctx.close_path(); ctx.set_source(grad(ctx, -270, -70, '#3a3a44', '#121216')); ctx.fill()
    ctx.move_to(132, -250); ctx.line_to(214, -250); ctx.curve_to(236, -250, 246, -220, 252, -175); ctx.line_to(132, -175); ctx.close_path()
    ctx.set_source(grad(ctx, -250, -175, '#cfe4f2', '#8fb0c8')); ctx.fill()
    if driver:   # Saji in the window
        ctx.arc(190, -198, 26, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#b77b4a')); ctx.fill()
        ctx.arc(190, -208, 27, math.pi*1.05, math.pi*1.95); ctx.set_source_rgba(*hexc('#1a1410')); ctx.fill()
        ctx.arc(203, -200, 4, 0, 2*math.pi); ctx.fill()
        ctx.move_to(195, -186); ctx.curve_to(203, -180, 212, -182, 216, -188); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(132, -175); ctx.line_to(252, -175); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.set_line_width(4); ctx.stroke()
    # bumper + headlight (off unless lights)
    rrect(ctx, 250, -95, 50, 26, 6); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
    ctx.arc(272, -128, 16, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff3a0' if lights else '#6a6a72')); ctx.fill()
    ctx.arc(272, -128, 16, 0, 2*math.pi); ctx.set_source_rgba(0.85, 0.85, 0.9, 1); ctx.set_line_width(4); ctx.stroke()
    ctx.arc(-270, -150, 10, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#5a2a2a')); ctx.fill()   # tail light (off)
    # chassis + wheels
    ctx.rectangle(-270, -80, 560, 22); ctx.set_source_rgba(0.08, 0.08, 0.1, 1); ctx.fill()
    for wx in (-190, -90, 200):
        ctx.arc(wx, -40, 44, 0, 2*math.pi); ctx.set_source_rgba(0.06, 0.06, 0.07, 1); ctx.fill()
        ctx.arc(wx, -40, 20, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#a8a8b0')); ctx.fill()
        a = t*12*moving
        for k in range(4):
            ctx.move_to(wx, -40); ctx.line_to(wx + 18*math.cos(a + k*math.pi/2), -40 + 18*math.sin(a + k*math.pi/2))
            ctx.set_source_rgba(0.3, 0.3, 0.35, 1); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def lamp_post(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-9, -520, 18, 520); ctx.set_source(grad(ctx, -520, 0, '#8a8a92', '#5a5a62')); ctx.fill()
    ctx.move_to(0, -510); ctx.curve_to(0, -570, 120, -570, 140, -540); ctx.set_source_rgba(*hexc('#6a6a72')); ctx.set_line_width(14); ctx.stroke()
    rrect(ctx, 100, -545, 90, 30, 10); ctx.set_source_rgba(*hexc('#4a4a52')); ctx.fill()
    rrect(ctx, 110, -520, 70, 14, 6); ctx.set_source_rgba(*hexc('#7a7a82')); ctx.fill()   # bulb, dead
    ctx.restore()

def moon_icon(ctx, x, y, r, p):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f6f1d0', 0.9)); ctx.fill()
    ctx.arc(r*0.45, -r*0.2, r*0.85, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2a2f55')); ctx.fill()
    ctx.restore()

def torch_icon(ctx, x, y, p):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc); ctx.rotate(-0.4)
    rrect(ctx, -70, -18, 110, 36, 10); ctx.set_source_rgba(*hexc('#3a3a44')); ctx.fill()
    ctx.move_to(40, -18); ctx.line_to(75, -32); ctx.line_to(75, 32); ctx.line_to(40, 18); ctx.close_path(); ctx.set_source_rgba(*hexc('#6a6a72')); ctx.fill()
    ctx.restore()

def leela(ctx, x, y, s, t, face=1, talk=0.0):
    M.person(ctx, x, y, s, LEELA[0], LEELA[1], True, talk, 0.0, face, None, t)
    cheeks(ctx, x, y, s, face)

def eyeline(ctx, x0, y0, x1, y1, p):
    if p <= 0: return
    ctx.save(); ctx.set_dash([26, 16]); ctx.set_line_width(9); ctx.set_source_rgba(*hexc('#ff9a1f'))
    xe, ye = lerp(x0, x1, p), lerp(y0, y1, p)
    ctx.move_to(x0, y0); ctx.line_to(xe, ye); ctx.stroke(); ctx.set_dash([])
    if p > 0.9:
        a = math.atan2(y1 - y0, x1 - x0)
        ctx.move_to(xe, ye); ctx.line_to(xe - 40*math.cos(a - 0.45), ye - 40*math.sin(a - 0.45))
        ctx.line_to(xe - 40*math.cos(a + 0.45), ye - 40*math.sin(a + 0.45)); ctx.close_path(); ctx.fill()
    ctx.restore()

# ------------------------------------------------------------------ beats
BEATS = [
 dict(id='h1', sc='road', ml='ബുദ്ധിയുള്ളവർ മാത്രം ഇത് കാണുക!', cap='*ബുദ്ധിയുള്ളവർ* മാത്രം ഇത് *കാണുക!*'),
 dict(id='s1', sc='ghat', ml='താമരശ്ശേരി ചുരത്തിലൂടെ, സജി ഒരു കറുത്ത ലോറി ഓടിച്ചു വരികയാണ്.', cap='*താമരശ്ശേരി ചുരം* – സജിയുടെ *കറുത്ത ലോറി*'),
 dict(id='s2', sc='lights', ml='ലോറിയുടെ ലൈറ്റുകൾ ഒന്നും കത്തുന്നില്ല.', cap='ലോറിയുടെ *ലൈറ്റുകൾ* ഒന്നും *കത്തുന്നില്ല*'),
 dict(id='s3', sc='nolamp', ml='റോഡിൽ ഒരു വഴിവിളക്കു പോലുമില്ല. ആകാശത്ത് ചന്ദ്രനുമില്ല.', cap='*വഴിവിളക്കില്ല.* ആകാശത്ത് *ചന്ദ്രനുമില്ല.*'),
 dict(id='s4', sc='woman', ml='അപ്പോൾ, മുഴുവൻ കറുത്ത സാരിയുടുത്ത ഒരു സ്ത്രീ, റോഡ് മുറിച്ചു കടക്കുന്നു.', cap='*കറുത്ത സാരിയിൽ* ഒരു സ്ത്രീ റോഡ് *കടക്കുന്നു!*'),
 dict(id='s5', sc='stop', ml='സജി ദൂരെ നിന്നേ അവരെ കണ്ടു. ലോറി പതുക്കെ നിർത്തി.', cap='സജി *ദൂരെ നിന്നേ കണ്ടു,* ലോറി *നിർത്തി!*'),
 dict(id='s6', sc='no', ml='സജിയുടെ കയ്യിൽ ടോർച്ചില്ല. അവരുടെ സാരിയിൽ തിളങ്ങുന്ന ഒന്നുമില്ല. സജിക്ക് പ്രത്യേക കണ്ണടയുമില്ല.', cap='*ടോർച്ചില്ല.* *തിളക്കമില്ല.* *പ്രത്യേക കണ്ണടയില്ല.*'),
 dict(id='s7', sc='shock', ml='റോഡ് കടന്ന ലീല ചേച്ചി പോലും അന്തം വിട്ടു!', cap='*ലീല ചേച്ചി* പോലും *അന്തം വിട്ടു!*'),
 dict(id='q1', sc='night', pre=0.3, ml='സജി അവരെ എങ്ങനെ കണ്ടു?', cap='സജി അവരെ *എങ്ങനെ* കണ്ടു?'),
 dict(id='th', sc='think', ml='ഉത്തരം ആലോചിക്കൂ!', cap='ഉത്തരം *ആലോചിക്കൂ...*', post=4.3),
 dict(id='c1', sc='cta', ml='നിങ്ങളുടെ ഉത്തരം കമന്റ് ചെയ്യൂ!', cap='*ഉത്തരം* കമന്റ് ചെയ്യൂ!'),
 dict(id='c2', sc='share', ml='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന കൂട്ടുകാരന്, ഇത് അയച്ചു കൊടുക്കൂ!', cap='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന *കൂട്ടുകാരന്* അയക്കൂ!'),
 dict(id='c3', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', cap='കൂടുതൽ രഹസ്യങ്ങൾക്ക് *ഫോളോ* ചെയ്യൂ!', post=1.0),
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
        elif sc == 'ghat':
            ctx.set_source_surface(ghat_bg()); ctx.paint()
            ghat_sign(ctx, 860, 700, prog(t, t0+0.3, 0.35))
            x = lerp(-300, 520, sprog(t, t0, d + 0.3))
            lorry(ctx, x, LANE + 30, 1.15, t=t, moving=1.0)
            chip(ctx, 300, 330, 'സജി', prog(t, t0 + d*0.5, 0.3), '#d9283b', size=54)
            chip(ctx, 700, 330, 'കറുത്ത ലോറി', prog(t, t0 + d*0.7, 0.3), '#2b2b33', size=54)
        elif sc == 'lights':
            ctx.set_source_surface(ghat_bg()); ctx.paint()
            ctx.save(); zz = lerp(1.0, 1.25, sprog(t, t0, d)); ctx.translate(560, 900); ctx.scale(zz, zz); ctx.translate(-560, -900)
            lorry(ctx, 180, 1060, 1.9, t=t)
            nosign(ctx, 180 + 272*1.9, 1060 - 128*1.9, 80, prog(t, t0 + d*0.35, 0.3))
            ctx.restore()
            chip(ctx, W/2, 330, 'ലൈറ്റ് ഓഫ്', prog(t, t0 + 0.3, 0.3), '#2b2b33', size=64)
        elif sc == 'nolamp':
            ctx.set_source_surface(ghat_bg()); ctx.paint()
            lamp_post(ctx, 200, ROAD0 - 10, 1.0)
            nosign(ctx, 345, ROAD0 - 540, 80, prog(t, t0 + d*0.1, 0.3))
            chip(ctx, 300, 180, 'വഴിവിളക്കില്ല', prog(t, t0 + d*0.05, 0.3), '#2b2b33', size=54)
            moon_icon(ctx, 800, 330, 90, prog(t, t0 + d*0.5, 0.3))
            nosign(ctx, 800, 330, 120, prog(t, t0 + d*0.6, 0.3))
            chip(ctx, 800, 510, 'ചന്ദ്രനില്ല', prog(t, t0 + d*0.55, 0.3), '#2b2b33', size=50)
            lorry(ctx, 560, LANE + 40, 0.8, t=t)
        elif sc == 'woman':
            ctx.set_source_surface(ghat_bg()); ctx.paint()
            pw = sprog(t, t0 + 0.3, d)
            lorry(ctx, lerp(-300, 60, sprog(t, t0, d)), LANE + 20, 1.05, t=t, moving=1.0)
            ly = lerp(ROAD0 + 5, ROAD1 + 25, pw); ls = lerp(0.72, 0.92, pw)
            leela(ctx, 760, ly, ls, t*2.4, face=-1)
            pill(ctx, 760, 300, 520, 96, '#2b2b33', 'കറുത്ത സാരി', size=54, p=prog(t, t0 + d*0.45, 0.3))
        elif sc == 'stop':
            ctx.set_source_surface(ghat_bg()); ctx.paint()
            ps = sprog(t, t0, d*0.55)
            lx = lerp(60, 250, ps)
            lorry(ctx, lx, LANE + 20, 1.05, t=t, moving=1 - ps)
            leela(ctx, 840, ROAD1 + 25, 0.92, t, face=-1)
            eyeline(ctx, lx + 190*1.05, LANE + 20 - 200*1.05, 790, ROAD1 - 380, prog(t, t0 + 0.2, d*0.35))
            pill(ctx, 470, 320, 560, 100, '#2fa86a', 'ലോറി നിർത്തി!', size=58, p=prog(t, t0 + d*0.6, 0.3))
            text(ctx, '!', lx + 190*1.05, LANE - 290, 120, '#ffd23f', stroke='#2b2622', sw=6, alpha=prog(t, t0 + d*0.3, 0.2))
        elif sc == 'no':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.9, 1))
            for k, (lab, yy) in enumerate((('ടോർച്ച്', 300), ('തിളങ്ങുന്ന സാരി', 600), ('പ്രത്യേക കണ്ണട', 900))):
                tv = d*(0.03 + k*0.3)
                chip(ctx, W/2 + 80, yy, lab, prog(t, t0 + tv, 0.3), '#5a4a8a', size=66)
                nosign(ctx, 130, yy, 70, prog(t, t0 + tv + 0.5, 0.3))
        elif sc == 'shock':
            ctx.set_source_surface(ghat_bg()); ctx.paint()
            ctx.save(); zz = 1 + 0.2*sprog(t, t0, 0.5); ctx.translate(W/2, 1100); ctx.scale(zz, zz); ctx.translate(-W/2, -1100)
            sunburst(ctx, W/2, 640, t*3, '#ffcf5a', '#ff8a3c', a=0.35)
            leela(ctx, W/2, 1180, 1.45, t, face=1, talk=0.9)
            ctx.restore()
            sweat(ctx, W/2 + 170, 430, prog(t, t0+0.5, 1.2))
            chip(ctx, W/2, 170, 'ലീല ചേച്ചി', prog(t, t0 + 0.3, 0.3), '#d9283b', size=56)
            for k, (qx, qy) in enumerate(((170, 360), (910, 360))):
                text(ctx, '!' if k == 0 else '?', qx, qy + 10*math.sin(t*6+k), 170, '#2b2622', alpha=prog(t, t0+0.2, 0.2))
        elif sc == 'night':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.8, 1))
            glowq(ctx, W/2, 780, t, prog(t, t0+0.1, 0.45))
        elif sc == 'think':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); ctx.set_source_rgba(0.03, 0.03, 0.1, 0.3); ctx.paint()
            M.bubble(ctx, W/2, 250, 'സജി എങ്ങനെ കണ്ടു?', 1.0, size=64)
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
                M.person(ctx, x, GROUND - 10, 1.1, sh, lo, fem, 0, 0.0, face, None, t); cheeks(ctx, x, GROUND - 10, 1.1, face)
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
        if sc == 'ghat': sfx.append((t0+0.3, 'pop', 0.4)); sfx.append((t0+d*0.5, 'pop', 0.5)); sfx.append((t0+d*0.7, 'pop', 0.5))
        if sc == 'lights': sfx.append((t0+0.3, 'pop', 0.5)); sfx.append((t0+d*0.35, 'wrong', 0.4))
        if sc == 'nolamp':
            for v in (0.1, 0.6): sfx.append((t0+d*v, 'wrong', 0.4))
            for v in (0.05, 0.5, 0.55): sfx.append((t0+d*v, 'pop', 0.4))
        if sc == 'woman': sfx.append((t0+d*0.45, 'pop', 0.5))
        if sc == 'stop': sfx.append((t0+d*0.55, 'thud', 0.4)); sfx.append((t0+d*0.6, 'right', 0.45))
        if sc == 'no':
            for k in range(3): sfx.append((t0+d*(0.03+k*0.3), 'pop', 0.5)); sfx.append((t0+d*(0.03+k*0.3)+0.5, 'wrong', 0.4))
        if sc == 'shock': sfx.append((t0+0.05, 'thud', 0.8))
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
