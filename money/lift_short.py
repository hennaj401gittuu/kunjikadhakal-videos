"""9:16 STORY RIDDLE Short for Kandupidi (6 Dec 2026, run B). ALL on-screen text Malayalam (mlpatch/mltext).
Riddle: Appu lives on the 10th floor of a Kochi flat. Mornings he takes the lift straight down. Evenings he takes the
lift only to the 7th floor and climbs the last 3 floors. On rainy days he goes straight to the 10th. Lift not broken,
nobody to visit on 7, not exercise, always alone in the lift. Why?
ANSWER (hidden, lift_verify.py): he is short, can't reach button 10; on rainy days he presses it with his umbrella.
The lift buttons are never shown.  python3 lift_short.py stills | audio | render"""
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
OUT = '/home/claude/money/outs_lift'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Lift_Only_To_Floor_7_Mini'
grad, palm, bokeh, sunburst, chip, nosign, glowq, sweat, cheeks = B.grad, B.palm, B.bokeh, B.sunburst, B.chip, B.nosign, B.glowq, B.sweat, B.cheeks
KID = ('#ffffff', '#2b3a6a')
GUARD = ('#3a5a9a', '#2b2b3a')
CAP_Y = 1250

# building geometry: level k (0 = ground) floor line y = BY0 - k*FH
BX0, BX1, BY0, FH = 260, 760, 1100, 74
SX0, SX1 = 770, 860          # glass lift shaft

def lvl_y(k): return BY0 - k*FH

def building(ctx, t, mode='eve', hi=None, car=0.0):
    sky = {'morn': ('#7cc6f2', '#fff0c8'), 'eve': ('#ff8a4c', '#ffd38a'), 'rain': ('#2a3248', '#5a6680')}[mode]
    ctx.set_source(grad(ctx, 0, 1000, *sky)); ctx.paint()
    if mode != 'rain':
        sx, sy = (640, 140) if mode == 'morn' else (960, 640)
        ctx.arc(sx, sy, 90, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff3c4')); ctx.fill()
    for k, (y0, col) in enumerate(((880, '#2f6d5e'), (930, '#245a4e'))):
        ctx.move_to(0, H)
        for xx in range(0, W+40, 40): ctx.line_to(xx, y0 + 30*math.sin(xx/200 + k*2))
        ctx.line_to(W, H); ctx.close_path(); ctx.set_source_rgba(*hexc(col if mode != 'rain' else '#1b2c3a')); ctx.fill()
    # building body
    top = lvl_y(11)
    ctx.rectangle(BX0+10, top+10, BX1-BX0, BY0-top); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
    ctx.rectangle(BX0, top, BX1-BX0, BY0-top); ctx.set_source(grad(ctx, top, BY0, '#f2e6d0', '#d8c4a4')); ctx.fill()
    rrect(ctx, BX0-20, top-70, BX1-BX0+40, 80, 12); ctx.set_source_rgba(*hexc('#1f4fa8')); ctx.fill()
    mltext.draw(ctx, 'സാഗര ഫ്ലാറ്റ്സ്', (BX0+BX1)/2, top-30, 46, color=(1, 1, 1), stroke=None, max_w=460)
    lit = mode == 'rain' or mode == 'eve'
    for k in range(11):
        y1 = lvl_y(k); y0 = lvl_y(k+1)
        ctx.rectangle(BX0, y1-4, BX1-BX0, 6); ctx.set_source_rgba(0.55, 0.45, 0.35, 0.6); ctx.fill()
        if k == 0:
            rrect(ctx, 470, y0+14, 80, FH-14, 6); ctx.set_source_rgba(*hexc('#6b4428')); ctx.fill(); continue
        for c in range(4):
            wx = BX0 + 30 + c*118
            on = lit and (k*3 + c) % 4 != 0
            rrect(ctx, wx, y0+16, 80, FH-30, 6); ctx.set_source_rgba(*hexc('#ffe39a' if on else '#7f9ec0')); ctx.fill()
        # floor number on the left
        text(ctx, str(k), BX0-45, y1-20, 40, '#ffffff', stroke='#2b2622', sw=5)
    if hi:
        for k, col in hi:
            y1 = lvl_y(k); y0 = lvl_y(k+1)
            a = 0.55 + 0.25*math.sin(t*6)
            ctx.rectangle(BX0, y0+2, BX1-BX0, FH-4); ctx.set_source_rgba(*hexc(col, a*0.5)); ctx.fill()
            ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(7); ctx.rectangle(BX0, y0+2, BX1-BX0, FH-4); ctx.stroke()
    # glass lift shaft + car
    ctx.rectangle(SX0, top, SX1-SX0, BY0-top); ctx.set_source_rgba(0.75, 0.9, 1, 0.45); ctx.fill()
    ctx.set_source_rgba(0.3, 0.4, 0.5, 1); ctx.set_line_width(5); ctx.rectangle(SX0, top, SX1-SX0, BY0-top); ctx.stroke()
    cy = lvl_y(car)
    rrect(ctx, SX0+8, cy-FH+8, SX1-SX0-16, FH-12, 8); ctx.set_source(grad(ctx, cy-FH, cy, '#ffd23f', '#e0a020')); ctx.fill()
    ctx.move_to((SX0+SX1)/2, top); ctx.line_to((SX0+SX1)/2, cy-FH+8); ctx.set_source_rgba(0.2, 0.2, 0.2, 0.8); ctx.set_line_width(3); ctx.stroke()
    # ground
    ctx.rectangle(0, BY0, W, H); ctx.set_source(grad(ctx, BY0, H, '#8a8a95' if mode != 'rain' else '#3a3a48', '#5a5a66' if mode != 'rain' else '#22222c')); ctx.fill()
    for (x, s) in ((90, 1.1), (1000, 1.0)): palm(ctx, x, BY0+10, s, '#1d4a30' if mode != 'rain' else '#0e2418')

def display(ctx, x, y, floor, up, p=1.0):
    """lift floor indicator (digits + arrow)"""
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    rrect(ctx, -130, -80, 260, 160, 20); ctx.set_source_rgba(*hexc('#1a1a22')); ctx.fill()
    ctx.set_source_rgba(*hexc('#8a8a95')); ctx.set_line_width(8); rrect(ctx, -130, -80, 260, 160, 20); ctx.stroke()
    text(ctx, str(int(round(floor))), 30, 38, 100, '#ff4a3a')
    ctx.move_to(-85, 20 if up else -20); ctx.line_to(-60, -25 if up else 25); ctx.line_to(-35, 20 if up else -20); ctx.close_path()
    ctx.set_source_rgba(*hexc('#ff4a3a')); ctx.fill()
    ctx.restore()

def bag(ctx, x, y, s, face=1):
    ctx.save(); ctx.translate(x - face*70*s, y); ctx.scale(s, s)
    rrect(ctx, -45, -360, 90, 150, 22); ctx.set_source(grad(ctx, -360, -210, '#e0453a', '#a82a22')); ctx.fill()
    rrect(ctx, -30, -300, 60, 40, 10); ctx.set_source_rgba(1, 1, 1, 0.3); ctx.fill()
    ctx.restore()

def kid(ctx, x, y, s, t, face=1, talk=0.0, umbrella=False):
    bag(ctx, x, y, s, face)
    M.person(ctx, x, y, s, KID[0], KID[1], False, talk, 0.0, face, None, t)
    cheeks(ctx, x, y, s, face)
    if umbrella:   # closed, dripping umbrella held down at his side
        hx, hy = x + face*110*s, y - 200*s
        ctx.save(); ctx.translate(hx, hy); ctx.rotate(face*0.12)
        ctx.move_to(0, -10); ctx.line_to(-22*s*2, 120*s*2); ctx.line_to(22*s*2, 120*s*2); ctx.close_path()
        ctx.move_to(-14*s*2, 120*s*2); ctx.line_to(0, 175*s*2); ctx.line_to(14*s*2, 120*s*2); ctx.close_path()
        ctx.set_source(grad(ctx, 0, 175*s*2, '#2f7ae0', '#1a4aa0')); ctx.fill()
        ctx.arc(0, -16, 14*s*2, math.pi, 2*math.pi); ctx.set_source_rgba(*hexc('#3a2a20')); ctx.set_line_width(8); ctx.stroke()
        for k in range(3):
            dy = ((t*1.4 + k*0.33) % 1)*80
            ctx.arc(0, 180*s*2 + dy, 6, 0, 2*math.pi); ctx.set_source_rgba(0.6, 0.85, 1, 1 - dy/80); ctx.fill()
        ctx.restore()

def stairs(ctx, t, p):
    ctx.set_source(grad(ctx, 0, H, '#e8dcc8', '#c9b89a')); ctx.paint()
    for k in range(8): ctx.rectangle(0, 140 + k*130, W, 3); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill()
    # diagonal staircase bottom-left -> top-right, 3 flights with landings 8, 9, 10
    x0, y0, x1, y1 = 40, 1130, 1040, 470
    n = 24
    for k in range(n):
        xa = lerp(x0, x1, k/n); ya = lerp(y0, y1, k/n); xb = lerp(x0, x1, (k+1)/n); yb = lerp(y0, y1, (k+1)/n)
        ctx.rectangle(xa, yb, xb-xa+1, H); ctx.set_source_rgba(*hexc('#9a8468' if k % 2 else '#a8927a')); ctx.fill()
        ctx.rectangle(xa, yb, xb-xa+1, 8); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    # handrail
    ctx.move_to(x0, y0-150); ctx.line_to(x1, y1-150); ctx.set_source_rgba(*hexc('#6b4428')); ctx.set_line_width(14); ctx.stroke()
    for k in range(0, n+1, 3):
        xa = lerp(x0, x1, k/n); ya = lerp(y0, y1, k/n)
        ctx.move_to(xa, ya); ctx.line_to(xa, ya-150); ctx.set_line_width(7); ctx.stroke()
    for j, lab in enumerate(('8', '9', '10')):
        q = (j+1)/3.0
        xa = lerp(x0, x1, q) - 40; ya = lerp(y0, y1, q)
        on = p >= q - 0.02
        rrect(ctx, xa-60, ya-330, 120, 100, 16); ctx.set_source_rgba(*hexc('#2fa86a' if on else '#1f4fa8')); ctx.fill()
        text(ctx, lab, xa, ya-258, 66, '#ffffff')
    # kid climbing
    xk = lerp(x0+60, x1-120, p); yk = lerp(y0, y1, (xk - x0)/(x1 - x0)) + 6
    kid(ctx, xk, yk, 0.62, t*2.2, face=1)
    sweat(ctx, xk + 40, yk - 330, clamp(p*2))

def lobby(ctx, t, floor, up, disp=True):
    """outside the closed lift doors on the ground floor (no buttons ever shown)."""
    ctx.set_source(grad(ctx, 0, H, '#d8e2ea', '#aebcc8')); ctx.paint()
    for k in range(9): ctx.rectangle(0, 100 + k*120, W, 3); ctx.set_source_rgba(1, 1, 1, 0.3); ctx.fill()
    rrect(ctx, 250, 420, 580, 690, 16); ctx.set_source_rgba(*hexc('#7a8698')); ctx.fill()
    ctx.rectangle(285, 455, 255, 650); ctx.set_source(grad(ctx, 455, 1100, '#e8eef4', '#b0bcc8')); ctx.fill()
    ctx.rectangle(540, 455, 255, 650); ctx.set_source(grad(ctx, 455, 1100, '#e0e8ee', '#a8b4c0')); ctx.fill()
    ctx.rectangle(537, 455, 6, 650); ctx.set_source_rgba(0.3, 0.3, 0.35, 1); ctx.fill()
    for xx in (330, 600): ctx.move_to(xx, 480); ctx.line_to(xx+60, 1080); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(14); ctx.stroke()
    if disp: display(ctx, 540, 310, floor, up)
    ctx.rectangle(0, GROUND, W, H); ctx.set_source(grad(ctx, GROUND, H, '#c9b89a', '#a8977a')); ctx.fill()
    for k in range(6): ctx.rectangle(k*190, GROUND, 4, 400); ctx.set_source_rgba(0, 0, 0, 0.1); ctx.fill()

# ------------------------------------------------------------------ beats
BEATS = [
 dict(id='h1', sc='road', ml='ബുദ്ധിയുള്ളവർ മാത്രം ഇത് കാണുക!', cap='*ബുദ്ധിയുള്ളവർ* മാത്രം ഇത് *കാണുക!*'),
 dict(id='s1', sc='flat', ml='കൊച്ചിയിലെ ഒരു ഫ്ലാറ്റിൽ, പത്താം നിലയിലാണ് അപ്പുവിന്റെ വീട്.', cap='*കൊച്ചി* ഫ്ലാറ്റിൽ *പത്താം നിലയിൽ* അപ്പുവിന്റെ വീട്'),
 dict(id='s2', sc='morn', ml='എല്ലാ ദിവസവും രാവിലെ, അപ്പു ലിഫ്റ്റിൽ കയറി, നേരെ താഴെ ഇറങ്ങും.', cap='എല്ലാ *രാവിലെയും* ലിഫ്റ്റിൽ *നേരെ താഴേക്ക്*'),
 dict(id='s3', sc='eve', ml='പക്ഷേ വൈകുന്നേരം തിരിച്ചു വരുമ്പോൾ, ലിഫ്റ്റിൽ ഏഴാം നില വരെ മാത്രം പോകും.', cap='*വൈകുന്നേരം* ലിഫ്റ്റിൽ *ഏഴാം നില* വരെ മാത്രം!'),
 dict(id='s4', sc='stairs', ml='ബാക്കി മൂന്നു നില, പടികൾ കയറി നടന്നു പോകും!', cap='ബാക്കി *3 നില* പടികൾ കയറി *നടക്കും!*'),
 dict(id='s5', sc='rain', ml='എന്നാൽ മഴയുള്ള ദിവസം, ലിഫ്റ്റിൽ നേരെ പത്താം നിലയിൽ എത്തും!', cap='എന്നാൽ *മഴയുള്ള ദിവസം* ലിഫ്റ്റിൽ *നേരെ പത്താം നില!*'),
 dict(id='s6', sc='no', ml='ലിഫ്റ്റിന് ഒരു കേടുമില്ല. ഏഴാം നിലയിൽ ആരെയും കാണാനുമില്ല. വ്യായാമത്തിനുമല്ല.', cap='ലിഫ്റ്റിന് *കേടില്ല.* ഏഴാം നിലയിൽ *ആരുമില്ല.* *വ്യായാമവുമല്ല.*'),
 dict(id='s7', sc='alone', ml='ലിഫ്റ്റിൽ അപ്പു എപ്പോഴും ഒറ്റയ്ക്കാണ്.', cap='ലിഫ്റ്റിൽ അപ്പു *എപ്പോഴും ഒറ്റയ്ക്ക്*'),
 dict(id='s8', sc='shock', ml='ഫ്ലാറ്റിലെ സെക്യൂരിറ്റി, കുട്ടൻ ചേട്ടൻ അന്തം വിട്ടു!', cap='സെക്യൂരിറ്റി *കുട്ടൻ ചേട്ടൻ* അന്തം വിട്ടു!'),
 dict(id='q1', sc='night', pre=0.3, ml='എന്തുകൊണ്ടാണ് അപ്പു ഇങ്ങനെ ചെയ്യുന്നത്?', cap='എന്തുകൊണ്ടാണ് അപ്പു *ഇങ്ങനെ* ചെയ്യുന്നത്?'),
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
        elif sc == 'flat':
            building(ctx, t, 'eve', hi=[(10, '#ffd23f')] if t > t0 + d*0.45 else None, car=0)
            kid(ctx, 150, 1180, 0.62, t, face=1)
            chip(ctx, 150, 830, 'അപ്പു', prog(t, t0+0.4, 0.3), '#d9283b', size=50)
            pill(ctx, 540, 130, 420, 90, '#1f4fa8', 'പത്താം നില', size=50, p=prog(t, t0 + d*0.5, 0.3))
        elif sc == 'morn':
            p = sprog(t, t0 + 0.6, d*0.75)
            car = lerp(10, 0, p)
            building(ctx, t, 'morn', car=car)
            display(ctx, 920, 260, car, False, prog(t, t0+0.2, 0.3))
            MS.sign(ctx, 330, 160, 'രാവിലെ', prog(t, t0+0.2, 0.35))
            if p > 0.97: kid(ctx, lerp(900, 1000, prog(t, t0 + d*0.85, 0.8)), 1190, 0.62, t*2, face=1)
        elif sc == 'eve':
            half = t0 + d*0.5
            p = sprog(t, t0 + 0.6, d*0.75)
            car = lerp(0, 7, p)
            building(ctx, t, 'eve', hi=[(7, '#d9283b')] if p > 0.95 else None, car=car)
            display(ctx, 920, 260, car, True, prog(t, t0+0.2, 0.3))
            MS.sign(ctx, 330, 160, 'വൈകുന്നേരം', prog(t, t0+0.2, 0.35))
            if p > 0.95: pill(ctx, 300, lvl_y(7) - FH/2 - 90, 330, 84, '#d9283b', 'ഏഴാം നില', size=44, p=prog(t, t0 + d*0.8, 0.3))
        elif sc == 'stairs':
            stairs(ctx, t, sprog(t, t0 + 0.2, d - 0.1))
            MS.sign(ctx, 280, 200, 'പടികൾ', prog(t, t0+0.2, 0.35))
        elif sc == 'rain':
            half = t0 + d*0.35
            p = sprog(t, half, d*0.55)
            building(ctx, t, 'rain', hi=[(10, '#2fa86a')] if p > 0.97 else None, car=lerp(0, 10, p))
            RS.rain(ctx, t, a=0.55); RS.splashes(ctx, t, BY0 + 30, BY0 + 300)
            kid(ctx, 160, 1180, 0.62, t, face=1, umbrella=True)
            display(ctx, 920, 230, lerp(0, 10, p), True, prog(t, t0+0.2, 0.3))
            MS.sign(ctx, 330, 160, 'മഴ ദിവസം', prog(t, t0+0.2, 0.35))
            pill(ctx, 510, 560, 520, 100, '#2fa86a', 'നേരെ പത്താം നില!', size=56, p=prog(t, t0 + d*0.9, 0.3))
        elif sc == 'no':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.9, 1))
            for k, (lab, yy) in enumerate((('ലിഫ്റ്റ് കേട്', 300), ('ഏഴാം നിലയിൽ കൂട്ടുകാരൻ', 600), ('വ്യായാമം', 900))):
                tv = d*(0.05 + k*0.3)
                chip(ctx, W/2 + 70, yy, lab, prog(t, t0 + tv, 0.3), '#5a4a8a', size=66)
                nosign(ctx, 120, yy, 70, prog(t, t0 + tv + 0.5, 0.3))
        elif sc == 'alone':
            lobby(ctx, t, 1 + 6*sprog(t, t0+0.3, d), True)
            pill(ctx, W/2, 1000, 700, 110, '#1f4fa8', 'എപ്പോഴും ഒറ്റയ്ക്ക്', size=62, p=prog(t, t0 + d*0.4, 0.3))
        elif sc == 'shock':
            lobby(ctx, t, 7, True, disp=False)
            ctx.save(); zz = 1 + 0.2*sprog(t, t0, 0.5); ctx.translate(W/2, 1100); ctx.scale(zz, zz); ctx.translate(-W/2, -1100)
            sunburst(ctx, W/2, 640, t*3, '#ffcf5a', '#ff8a3c', a=0.35)
            M.person(ctx, W/2, 1200, 1.5, GUARD[0], GUARD[1], False, 0.9, 0.0, 1, None, t)
            # security cap
            ctx.save(); ctx.translate(W/2, 1200 - 430*1.5 + 3*math.sin(t*3 + W/2)*1.5); ctx.scale(1.5, 1.5)
            ctx.move_to(-66, -40); ctx.curve_to(-60, -110, 60, -110, 66, -40); ctx.close_path(); ctx.set_source_rgba(*hexc('#1f2f5a')); ctx.fill()
            rrect(ctx, -10, -48, 110, 18, 8); ctx.fill()
            ctx.arc(0, -75, 10, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
            ctx.restore()
            cheeks(ctx, W/2, 1200, 1.5, 1); ctx.restore()
            sweat(ctx, W/2 + 170, 430, prog(t, t0+0.5, 1.2))
            for k, (qx, qy) in enumerate(((170, 330), (910, 330))):
                text(ctx, '!' if k == 0 else '?', qx, qy + 10*math.sin(t*6+k), 170, '#2b2622', alpha=prog(t, t0+0.2, 0.2))
        elif sc == 'night':
            ctx.set_source_surface(B.bg('night')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.8, 1))
            glowq(ctx, W/2, 780, t, prog(t, t0+0.1, 0.45))
        elif sc == 'think':
            ctx.set_source_surface(B.bg('night')); ctx.paint(); ctx.set_source_rgba(0.03, 0.03, 0.1, 0.4); ctx.paint()
            M.bubble(ctx, W/2, 250, 'എന്തുകൊണ്ട് ഏഴാം നില?', 1.0, size=64)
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
            # soft dark band behind the lower-middle caption for readability
            ctx.set_source_rgba(0.02, 0.03, 0.12, 0.45); rrect(ctx, 30, CAP_Y - 85, W - 60, 230, 30); ctx.fill()
            PS.caption(ctx, b['cap'], t, t0, t1, y=CAP_Y, size=76, maxw=980)
    return draw

def sfx_list(tl):
    sfx = []
    for i, b in enumerate(tl.beats):
        t0, d = b['t0'], b['t1'] - b['t0']
        if i: sfx.append((t0-0.12, 'whoosh', 0.5))
        sc = b['sc']
        if b['id'] == 'h1': sfx.append((t0+0.15, 'pop', 0.8))
        if sc == 'flat': sfx.append((t0+0.4, 'pop', 0.5)); sfx.append((t0+d*0.5, 'pop', 0.5))
        if sc in ('morn', 'eve'):
            sfx.append((t0+0.6, 'whoosh', 0.3))
            sfx.append((t0+0.6+d*0.75, 'right', 0.35))
        if sc == 'eve': sfx.append((t0+d*0.8, 'pop', 0.6))
        if sc == 'stairs':
            for k in range(int(d*2.5)): sfx.append((t0+0.3+k*0.4, 'tick', 0.25))
        if sc == 'rain': sfx.append((t0+d*0.9, 'right', 0.5))
        if sc == 'no':
            for k in range(3): sfx.append((t0+d*(0.05+k*0.3), 'pop', 0.5)); sfx.append((t0+d*(0.05+k*0.3)+0.5, 'wrong', 0.4))
        if sc == 'alone': sfx.append((t0+d*0.4, 'pop', 0.6))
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
