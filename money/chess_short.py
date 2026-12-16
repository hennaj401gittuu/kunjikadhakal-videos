"""9:16 STORY RIDDLE Short for Kandupidi (16 Dec 2026, run B). All on-screen text Malayalam.
Riddle: Marottichal, Kerala's chess village. One Sunday at Ammini's tea shop Raghavan plays 5 games of chess and Basheer plays
5 games. Raghavan won all five - and Basheer won all five too! Nobody lies, no draws, no cheating, each game is one against one.
ANSWER (hidden, chess_verify.py): they did not play each other; each had other opponents.
python3 chess_short.py stills | fake stills | audio | render"""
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
OUT = '/home/claude/money/outs_chess'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Both_Won_The_Chess_Mini'
grad, palm, bokeh, sunburst, chip, nosign, glowq, sweat, cheeks = B.grad, B.palm, B.bokeh, B.sunburst, B.chip, B.nosign, B.glowq, B.sweat, B.cheeks
CAP_Y = 1250
FLOOR = 1150
TB_Y = 935
CR, CB = '#1f8a5a', '#2f6fd0'      # Raghavan green, Basheer blue
_bgc = {}
WHITE, BLACK = ('#fff6e0', '#b99a66'), ('#4a3a5a', '#1c1428')

def piece(ctx, x, y, s, kind='pawn', white=True, p=1.0, rot=0.0):
    """chess piece, (x,y) = base centre, about 100 px (pawn) to 170 px (king) tall at s=1"""
    if p <= 0: return
    hi, lo = WHITE if white else BLACK
    ctx.save(); ctx.translate(x, y); sc = back(p)*s; ctx.scale(sc, sc); ctx.rotate(rot)
    g = cairo.LinearGradient(-45, 0, 45, 0); g.add_color_stop_rgba(0, *hexc(lo)); g.add_color_stop_rgba(0.35, *hexc(hi)); g.add_color_stop_rgba(1, *hexc(lo))
    def f():
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(0.12, 0.08, 0.1, 0.9); ctx.set_line_width(3.5); ctx.stroke()
    rrect(ctx, -44, -20, 88, 20, 8); f()
    h = {'pawn': 62, 'rook': 80, 'knight': 40, 'queen': 112, 'king': 118, 'bishop': 92}[kind]
    ctx.move_to(-34, -20); ctx.curve_to(-20, -40, -17, -h*0.7, -17, -h); ctx.line_to(17, -h); ctx.curve_to(17, -h*0.7, 20, -40, 34, -20); ctx.close_path(); f()
    if kind == 'pawn':
        rrect(ctx, -24, -h - 8, 48, 11, 5); f(); ctx.arc(0, -h - 27, 23, 0, 2*math.pi); f()
    elif kind == 'rook':
        ctx.move_to(-32, -h); ctx.line_to(-32, -h - 42)
        for (px, dy) in ((-18, 0), (-18, 13), (-8, 13), (-8, 0), (8, 0), (8, 13), (18, 13), (18, 0), (32, 0)): ctx.line_to(px, -h - 42 + dy)
        ctx.line_to(32, -h); ctx.close_path(); f()
    elif kind == 'bishop':
        rrect(ctx, -24, -h - 8, 48, 11, 5); f()
        ctx.move_to(0, -h - 64); ctx.curve_to(34, -h - 40, 30, -h - 10, 16, -h - 8); ctx.line_to(-16, -h - 8); ctx.curve_to(-30, -h - 10, -34, -h - 40, 0, -h - 64); ctx.close_path(); f()
        ctx.move_to(4, -h - 46); ctx.line_to(16, -h - 26); ctx.set_source_rgba(0.12, 0.08, 0.1, 0.9); ctx.set_line_width(5); ctx.stroke()
        ctx.arc(0, -h - 68, 7, 0, 2*math.pi); f()
    elif kind == 'queen':
        ctx.move_to(-22, -h); ctx.line_to(-36, -h - 44); ctx.line_to(-17, -h - 22); ctx.line_to(0, -h - 50); ctx.line_to(17, -h - 22); ctx.line_to(36, -h - 44); ctx.line_to(22, -h); ctx.close_path(); f()
        for qx, qy in ((-36, -46), (0, -54), (36, -46)): ctx.arc(qx, -h + qy, 6, 0, 2*math.pi); f()
    elif kind == 'king':
        ctx.move_to(-22, -h); ctx.line_to(-32, -h - 32); ctx.curve_to(-18, -h - 46, 18, -h - 46, 32, -h - 32); ctx.line_to(22, -h); ctx.close_path(); f()
        ctx.rectangle(-5, -h - 76, 10, 36); f(); ctx.rectangle(-15, -h - 66, 30, 10); f()
    else:   # knight, facing left
        ctx.move_to(-28, -h); ctx.curve_to(-24, -h - 30, -4, -h - 36, -4, -h - 52); ctx.curve_to(-20, -h - 42, -32, -h - 34, -42, -h - 38)
        ctx.curve_to(-54, -h - 46, -44, -h - 62, -26, -h - 84); ctx.line_to(-18, -h - 106); ctx.line_to(-4, -h - 90)
        ctx.curve_to(34, -h - 82, 42, -h - 40, 30, -h); ctx.close_path(); f()
        ctx.arc(-18, -h - 70, 4.5, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1c1428' if white else '#ffe9a8')); ctx.fill()
    ctx.restore()

class Board:
    """8x8 board in simple perspective; pos(file, rank) -> x, y, scale"""
    def __init__(s, cx, y_near, w_near, w_far, h): s.cx, s.yn, s.wn, s.wf, s.h = cx, y_near, w_near, w_far, h
    def pt(s, u, v):                       # u 0..1 left-right, v 0..1 near-far
        k = v*s.wn/(s.wf + v*(s.wn - s.wf)) if s.wn != s.wf else v
        k = v**0.9
        w = s.wn + (s.wf - s.wn)*k
        return s.cx + (u - 0.5)*w, s.yn - s.h*k
    def draw(s, ctx):
        e = 0.045
        for dy, col in ((18*s.wn/700, '#4a2812'), (0, '#8a5228')):
            for i, (u, v) in enumerate(((-e, -e), (1 + e, -e), (1 + e, 1 + e), (-e, 1 + e))):
                x, y = s.pt(u, max(v, 0) if v < 1 else 1); y += (s.h*0.05 if v < 0 else 0) - (s.h*0.04 if v > 1 else 0)
                (ctx.move_to if i == 0 else ctx.line_to)(x, y + dy)
            ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill()
        for f in range(8):
            for r in range(8):
                q = [s.pt(f/8, r/8), s.pt((f + 1)/8, r/8), s.pt((f + 1)/8, (r + 1)/8), s.pt(f/8, (r + 1)/8)]
                ctx.move_to(*q[0]); [ctx.line_to(*z) for z in q[1:]]; ctx.close_path()
                ctx.set_source_rgba(*hexc('#f4dcae' if (f + r) % 2 else '#7a4a2a')); ctx.fill()
    def put(s, ctx, men, ps=1.0):
        for (k, w, f, r) in sorted(men, key=lambda m: -m[3]):
            x, y = s.pt((f + 0.5)/8, (r + 0.32)/8)
            x2 = s.pt(1, (r + 0.32)/8)[0] - s.pt(0, (r + 0.32)/8)[0]
            piece(ctx, x, y, x2/8/100*ps, k, w)

BACK = ('rook', 'knight', 'bishop', 'queen', 'king', 'bishop', 'knight', 'rook')
START = [(BACK[f], True, f, 0) for f in range(8)] + [('pawn', True, f, 1) for f in range(8)] + [('pawn', False, f, 6) for f in range(8)] + [(BACK[f], False, f, 7) for f in range(8)]

def village_bg():
    if 'v' in _bgc: return _bgc['v']
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ctx.set_source(grad(ctx, 0, 800, '#4fb4e0', '#fff0c8')); ctx.paint()
    ctx.arc(850, 300, 85, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff6d0')); ctx.fill()
    ctx.arc(850, 300, 130, 0, 2*math.pi); ctx.set_source_rgba(1, 0.97, 0.8, 0.35); ctx.fill()
    for k, (y0, a, c) in enumerate(((640, 80, '#7fc0a8'), (720, 60, '#4f9f7c'), (800, 40, '#2f7f58'))):
        ctx.move_to(0, H)
        for xx in range(0, W + 40, 20): ctx.line_to(xx, y0 + a*math.sin(xx/190 + k*1.9) + a*0.3*math.sin(xx/70 + k))
        ctx.line_to(W, H); ctx.close_path(); ctx.set_source_rgba(*hexc(c)); ctx.fill()
    ctx.rectangle(0, 880, W, H); ctx.set_source(grad(ctx, 880, 1500, '#6fbf5a', '#2f7a3c')); ctx.fill()
    ctx.move_to(440, 880); ctx.line_to(600, 880); ctx.line_to(960, H); ctx.line_to(-60, H); ctx.close_path(); ctx.set_source(grad(ctx, 880, H, '#d8a870', '#a87a4e')); ctx.fill()
    for (px, py, s) in ((70, 960, 1.0), (1010, 950, 1.1), (200, 905, 0.6), (900, 900, 0.65)): palm(ctx, px, py, s, '#1f5a3a')
    for hx, hy, s in ((250, 900, 0.8), (800, 890, 0.7)):   # small tiled houses
        ctx.rectangle(hx - 80*s, hy - 80*s, 160*s, 80*s); ctx.set_source_rgba(*hexc('#f6e6c4')); ctx.fill()
        ctx.move_to(hx - 105*s, hy - 75*s); ctx.line_to(hx, hy - 150*s); ctx.line_to(hx + 105*s, hy - 75*s); ctx.close_path(); ctx.set_source_rgba(*hexc('#b8522c')); ctx.fill()
        ctx.rectangle(hx - 18*s, hy - 50*s, 36*s, 50*s); ctx.set_source_rgba(*hexc('#6a3a1e')); ctx.fill()
    _bgc['v'] = surf; return surf

def shop_bg():
    """Ammini's tea shop, morning: tiled roof, board, shelf with glasses, trophy + chess picture, open window to the hills."""
    if 's' in _bgc: return _bgc['s']
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ctx.set_source(grad(ctx, 0, 700, '#7cc8e8', '#fff0cc')); ctx.paint()
    for k, (y0, c) in enumerate(((430, '#7fc0a8'), (490, '#4f9f7c'))):
        ctx.move_to(0, H)
        for xx in range(0, W + 40, 20): ctx.line_to(xx, y0 + 50*math.sin(xx/170 + k*2))
        ctx.line_to(W, H); ctx.close_path(); ctx.set_source_rgba(*hexc(c)); ctx.fill()
    for (px, py, s) in ((35, 620, 0.9), (1050, 620, 0.95)): palm(ctx, px, py, s, '#1f5a3a')
    ctx.rectangle(70, 520, W - 140, FLOOR - 520); ctx.set_source(grad(ctx, 520, FLOOR, '#f8ead0', '#e6c898')); ctx.fill()
    ctx.move_to(20, 560); ctx.line_to(140, 400); ctx.line_to(W - 140, 400); ctx.line_to(W - 20, 560); ctx.close_path(); ctx.set_source(grad(ctx, 400, 560, '#c45a30', '#8a381c')); ctx.fill()
    for k in range(7):
        yy = 420 + k*21; ctx.move_to(30 + (560 - yy)*0.72, yy); ctx.line_to(W - 30 - (560 - yy)*0.72, yy); ctx.set_source_rgba(0.35, 0.12, 0.05, 0.35); ctx.set_line_width(3); ctx.stroke()
    rrect(ctx, 190, 572, W - 380, 104, 12); ctx.set_source_rgba(*hexc('#14604a')); ctx.fill()
    ctx.set_source_rgba(1, 0.88, 0.5, 1); ctx.set_line_width(5); rrect(ctx, 200, 582, W - 400, 84, 9); ctx.stroke()
    mltext.draw(ctx, 'അമ്മിണി ചായക്കട', W/2, 624, 54, color=(1, 0.97, 0.88), stroke=None, max_w=W - 440)
    ctx.rectangle(120, 696, W - 240, FLOOR - 696); ctx.set_source(grad(ctx, 696, FLOOR, '#3f8f86', '#2a6660')); ctx.fill()
    # shelf with glasses, snack jars
    ctx.rectangle(170, 800, 250, 10); ctx.set_source_rgba(*hexc('#8a5a34')); ctx.fill()
    for k in range(5): rrect(ctx, 182 + k*47, 758, 30, 42, 4); ctx.set_source_rgba(0.95, 0.97, 1, 0.75); ctx.fill()
    # framed knight picture
    rrect(ctx, 480, 725, 120, 140, 6); ctx.set_source_rgba(*hexc('#c48a52')); ctx.fill(); ctx.rectangle(491, 736, 98, 118); ctx.set_source_rgba(*hexc('#f4dcae')); ctx.fill()
    piece(ctx, 540, 846, 0.62, 'knight', False)
    # window
    ctx.rectangle(690, 725, 220, 130); ctx.set_source(grad(ctx, 725, 855, '#a8e0f4', '#7fc08a')); ctx.fill()
    ctx.set_source_rgba(*hexc('#8a5a34')); ctx.set_line_width(10); ctx.rectangle(690, 725, 220, 130); ctx.stroke(); ctx.move_to(800, 725); ctx.line_to(800, 855); ctx.stroke()
    ctx.rectangle(0, FLOOR, W, H - FLOOR); ctx.set_source(grad(ctx, FLOOR, H, '#b08a68', '#6e5038')); ctx.fill()
    _bgc['s'] = surf; return surf

def table(ctx, x0, x1, y=TB_Y):
    for lx in (x0 + 20, x1 - 46): ctx.rectangle(lx, y, 26, FLOOR - y + 30); ctx.set_source_rgba(*hexc('#5e3418')); ctx.fill()
    ctx.rectangle(x0, y - 8, x1 - x0, 26); ctx.set_source_rgba(*hexc('#8a5430')); ctx.fill()
    ctx.move_to(x0, y - 8); ctx.line_to(x0 + 40, y - 90); ctx.line_to(x1 - 40, y - 90); ctx.line_to(x1, y - 8); ctx.close_path(); ctx.set_source_rgba(*hexc('#c48a52')); ctx.fill()

def raghavan(ctx, x, y, s, t, talk=0.0, arm=0.0, face=1, walk=0.0):
    M.person(ctx, x, y, s, CR, '#f4f1e8', False, talk, arm, face, None, t*(1 + 3*walk), old=True); cheeks(ctx, x, y, s, face)
    hx = x + face*10*s; hy = y - 436*s + 3*s*math.sin(t*(1 + 3*walk)*3 + x)
    ctx.set_source_rgba(0.15, 0.12, 0.1, 1); ctx.set_line_width(4.5*s)
    for e in (-21, 21): ctx.new_sub_path(); ctx.arc(hx + e*s, hy, 18*s, 0, 2*math.pi)
    ctx.move_to(hx - 4*s, hy); ctx.line_to(hx + 4*s, hy); ctx.stroke()

def basheer(ctx, x, y, s, t, talk=0.0, arm=0.0, face=-1, walk=0.0):
    M.person(ctx, x, y, s, CB, '#e8d9b8', False, talk, arm, face, None, t*(1 + 3*walk)); cheeks(ctx, x, y, s, face)
    hy = y - 430*s + 3*s*math.sin(t*(1 + 3*walk)*3 + x)      # white cap
    ctx.move_to(x - 58*s, hy - 30*s); ctx.curve_to(x - 56*s, hy - 88*s, x + 56*s, hy - 88*s, x + 58*s, hy - 30*s); ctx.curve_to(x + 30*s, hy - 46*s, x - 30*s, hy - 46*s, x - 58*s, hy - 30*s); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgba(0.6, 0.62, 0.68, 1); ctx.set_line_width(3*s); ctx.stroke()

def ammini(ctx, x, y, s, t, talk=0.0, arm=0.0, face=1):
    M.person(ctx, x, y, s, '#f2b632', '#c2307a', True, talk, arm, face, None, t); cheeks(ctx, x, y, s, face)

def tick(ctx, x, y, r, p, col='#2fa86a'):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source_rgba(*hexc(col)); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(r*0.13); ctx.stroke()
    ctx.move_to(-r*0.45, 0); ctx.line_to(-r*0.1, r*0.38); ctx.line_to(r*0.5, -r*0.36); ctx.set_line_width(r*0.24); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke(); ctx.restore()

def score(ctx, y, p, size=54):
    """score card: both 5 games, 5 wins"""
    if p <= 0: return
    ctx.save(); ctx.translate(W/2, y); sc = back(p); ctx.scale(sc, sc)
    rrect(ctx, -440, -130, 880, 260, 30); ctx.set_source_rgba(1, 0.98, 0.92, 1); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#2b2622')); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(-410, 0); ctx.line_to(410, 0); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(4); ctx.stroke()
    for k, (n, c) in enumerate((('രാഘവൻ', CR), ('ബഷീർ', CB))):
        yy = -62 + k*126
        mltext.draw(ctx, n, -400, yy, size, color=hexc(c)[:3], stroke=None, anchor='left')
        mltext.draw(ctx, '5 കളി', 35, yy, size, color=(0.17, 0.15, 0.13), stroke=None)
        mltext.draw(ctx, '5 ജയം', 290, yy, size, color=hexc('#c0301f')[:3], stroke=None)
    ctx.restore()

# ------------------------------------------------------------------ beats
BEATS = [
 dict(id='h1', sc='road', ml='ബുദ്ധിയുള്ളവർ മാത്രം ഇത് കാണുക!', cap='*ബുദ്ധിയുള്ളവർ* മാത്രം ഇത് *കാണുക!*'),
 dict(id='s1', sc='village', ml='ഇത് മരോട്ടിച്ചാൽ. കേരളത്തിന്റെ സ്വന്തം ചെസ്സ് ഗ്രാമം.', cap='*മരോട്ടിച്ചാൽ* – കേരളത്തിന്റെ *ചെസ്സ് ഗ്രാമം*'),
 dict(id='s2', sc='arrive', ml='ഞായറാഴ്ച രാവിലെ, രാഘവനും ബഷീറും അമ്മിണിയുടെ ചായക്കടയിൽ എത്തി.', cap='*രാഘവനും ബഷീറും* ചായക്കടയിൽ എത്തി'),
 dict(id='s3', sc='play', ml='അന്ന് രാഘവൻ അഞ്ച് കളി കളിച്ചു. ബഷീറും അഞ്ച് കളി കളിച്ചു.', cap='രണ്ടുപേരും *5 കളി വീതം* കളിച്ചു'),
 dict(id='s4', sc='claimR', ml='വൈകുന്നേരം രാഘവൻ പറഞ്ഞു. ഞാൻ അഞ്ച് കളിയും ജയിച്ചു!', cap='രാഘവൻ: ഞാൻ *5 കളിയും ജയിച്ചു!*'),
 dict(id='s5', sc='claimB', ml='അപ്പോൾ ബഷീർ പറഞ്ഞു. ഞാനും അഞ്ച് കളിയും ജയിച്ചു!', cap='ബഷീർ: *ഞാനും* 5 കളിയും *ജയിച്ചു!*'),
 dict(id='s6', sc='shock', ml='അമ്മിണി ഞെട്ടിപ്പോയി! രണ്ടുപേരും എല്ലാ കളിയും ജയിച്ചോ?', cap='*രണ്ടുപേരും* എല്ലാ കളിയും *ജയിച്ചോ?*'),
 dict(id='s7', sc='contra', ml='ചെസ്സിൽ ഒരാൾ ജയിച്ചാൽ, എതിരാളി തോൽക്കണമല്ലോ!', cap='ഒരാൾ *ജയിച്ചാൽ* എതിരാളി *തോൽക്കണമല്ലോ!*'),
 dict(id='s8', sc='no', ml='ആരും കള്ളം പറഞ്ഞില്ല. ഒരു കളിയും സമനിലയായില്ല. ചതിയുമില്ല. ഓരോ കളിയിലും, ഒരാൾക്കെതിരെ ഒരാൾ മാത്രം.', cap='കള്ളമില്ല. സമനിലയില്ല. ചതിയില്ല. *ഒരാൾക്കെതിരെ ഒരാൾ*'),
 dict(id='q1', sc='night', pre=0.3, ml='അപ്പോൾ, ഇതെങ്ങനെ സാധിക്കും?', cap='ഇതെങ്ങനെ *സാധിക്കും?*'),
 dict(id='th', sc='think', ml='ഉത്തരം ആലോചിക്കൂ!', cap='ഉത്തരം *ആലോചിക്കൂ...*', post=4.3),
 dict(id='c1', sc='cta', ml='നിങ്ങളുടെ ഉത്തരം കമന്റ് ചെയ്യൂ!', cap='*ഉത്തരം* കമന്റ് ചെയ്യൂ!'),
 dict(id='c3', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', cap='കൂടുതൽ രഹസ്യങ്ങൾക്ക് *ഫോളോ* ചെയ്യൂ!', post=0.5),
]

def mini_board(ctx, cx, y, s=1.0):
    b = Board(cx, y, 250*s, 190*s, 62*s); b.draw(ctx); b.put(ctx, START, 0.95)

GAME = [   # a few legal opening moves for the close-up (Italian game): (kind, white, f0, r0, f1, r1)
 ('pawn', True, 4, 1, 4, 3), ('pawn', False, 4, 6, 4, 4), ('knight', True, 6, 0, 5, 2), ('knight', False, 1, 7, 2, 5), ('bishop', True, 5, 0, 2, 3)]
GAME2 = [('pawn', True, 3, 1, 3, 3), ('pawn', False, 3, 6, 3, 4), ('pawn', True, 2, 1, 2, 3), ('pawn', False, 4, 6, 4, 5), ('knight', True, 1, 0, 2, 2)]
def men_at(u, game=GAME):
    """position after u moves (fractional = piece sliding)"""
    men = list(START)
    for i, (k, w, f0, r0, f1, r1) in enumerate(game):
        if u <= i: break
        a = min(1.0, u - i); a = a*a*(3 - 2*a)
        men.remove((k, w, f0, r0)); men.append((k, w, lerp(f0, f1, a), lerp(r0, r1, a)))
    return men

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
        elif sc == 'village':
            ctx.set_source_surface(village_bg()); ctx.paint()
            piece(ctx, 540, 1120, 3.3, 'knight', True, prog(t, t0 + 0.1, 0.35))
            piece(ctx, 250, 1130, 2.0, 'rook', False, prog(t, t0 + d*0.3, 0.3)); piece(ctx, 830, 1130, 2.0, 'king', False, prog(t, t0 + d*0.4, 0.3))
            chip(ctx, W/2, 230, 'മരോട്ടിച്ചാൽ', prog(t, t0 + 0.15, 0.3), '#d9283b', size=74)
            chip(ctx, W/2, 410, 'ചെസ്സ് ഗ്രാമം', prog(t, t0 + d*0.55, 0.3), '#2fa86a', size=62)
        elif sc == 'arrive':
            ctx.set_source_surface(shop_bg()); ctx.paint()
            ps = sprog(t, t0 - 0.12, d*0.35)
            ammini(ctx, W/2, FLOOR - 30, 0.9, t, talk=0.5*abs(math.sin(t*9)) if t > t0 + d*0.6 else 0)
            raghavan(ctx, lerp(-60, 190, ps), FLOOR + 30, 1.02, t, walk=1 - ps)
            basheer(ctx, lerp(W + 60, 890, ps), FLOOR + 30, 1.02, t, walk=1 - ps)
            table(ctx, 290, 790); mini_board(ctx, 420, TB_Y - 18, 0.8); mini_board(ctx, 660, TB_Y - 18, 0.8)
            chip(ctx, 210, 300, 'രാഘവൻ', prog(t, t0 + d*0.25, 0.3), CR, size=56)
            chip(ctx, 870, 300, 'ബഷീർ', prog(t, t0 + d*0.42, 0.3), CB, size=56)
        elif sc == 'play':
            for k, (who, nm, col) in enumerate(((raghavan, 'രാഘവൻ', CR), (basheer, 'ബഷീർ', CB))):
                x0 = k*W/2; cx = x0 + W/4
                ctx.save(); ctx.rectangle(x0, 0, W/2, H); ctx.clip()
                ctx.set_source_surface(shop_bg(), -270 if k == 0 else 270, 0); ctx.paint(); ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*hexc(col, 0.22)); ctx.fill()
                ts = t0 + k*d*0.5; on = t >= ts
                who(ctx, cx, FLOOR - 60, 1.25, t, arm=0.0, face=1 if k == 0 else -1)
                ctx.rectangle(x0, 900, W/2, 500); ctx.set_source(grad(ctx, 900, 1200, '#b87a48', '#6e3e1c')); ctx.fill()
                bd = Board(cx, 1130, 480, 380, 190); bd.draw(ctx)
                bd.put(ctx, men_at(clamp((t - ts)/(d*0.45))*5 if on else 0, GAME2 if k else GAME), 0.9)
                chip(ctx, cx, 190, nm, prog(t, ts + 0.05, 0.25), col, size=58)
                n = int(clamp((t - ts - 0.2)/(d*0.36))*5) if on else 0
                if n: chip(ctx, cx, 330, f'{n} കളി', 1.0, '#e07a3a', size=64)
                if not on: ctx.rectangle(x0, 0, W/2, H); ctx.set_source_rgba(0.02, 0.03, 0.1, 0.45); ctx.fill()
                ctx.restore()
            ctx.rectangle(W/2 - 6, 0, 12, H); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        elif sc in ('claimR', 'claimB'):
            k = 0 if sc == 'claimR' else 1
            ctx.set_source_surface(shop_bg()); ctx.paint(); sunburst(ctx, W/2, 760, t*2, '#ffd98a', '#ffb05a', a=0.35)
            who = raghavan if k == 0 else basheer
            jy = -30*abs(math.sin((t - t0)*6)) if t > t0 + d*0.42 else 0
            who(ctx, W/2, 1330 + jy, 1.55, t, talk=0.8*abs(math.sin(t*10)) if t > t0 + d*0.4 else 0.0, arm=1.0 if t > t0 + d*0.4 else 0.0, face=1 if k == 0 else -1)
            for j in range(5): tick(ctx, 220 + j*160, 200, 62, prog(t, t0 + d*0.42 + j*0.14, 0.25), CR if k == 0 else CB)
            HS.bubble_talk(ctx, W/2, 400, '5 കളിയും ജയിച്ചു!' if k == 0 else 'ഞാനും 5 ജയിച്ചു!', prog(t, t0 + d*0.45, 0.3), size=72, tail=-1 if k == 0 else 1)
            piece(ctx, 170 if k else 910, 1150, 1.9, 'king', k == 0, prog(t, t0 + 0.1, 0.3))
        elif sc == 'shock':
            ctx.set_source_surface(shop_bg()); ctx.paint()
            zz = 1 + 0.15*sprog(t, t0, 0.5); ctx.save(); ctx.translate(W/2, 1000); ctx.scale(zz, zz); ctx.translate(-W/2, -1000)
            sunburst(ctx, W/2, 640, t*3, '#ff9ad0', '#ffcf5a', a=0.5)
            raghavan(ctx, 170, 1180, 0.95, t, arm=0.6); basheer(ctx, 910, 1180, 0.95, t, arm=0.6)
            jy = -50*max(0.0, math.sin(min(1.0, (t - t0)/0.5)*math.pi))
            ammini(ctx, W/2, 1230 + jy, 1.4, t, talk=0.9, arm=1.0); ctx.restore()
            sweat(ctx, W/2 + 160, 480, prog(t, t0 + 0.3, 1.2))
            score(ctx, 260, prog(t, t0 + d*0.35, 0.3))
        elif sc == 'contra':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.9, 0.8, 1))
            bd = Board(W/2, 1120, 940, 720, 330); bd.draw(ctx)
            fall = sprog(t, t0 + d*0.55, 0.5)
            piece(ctx, 270, 1050, 2.7, 'king', True, prog(t, t0 + 0.1, 0.3))
            piece(ctx, lerp(760, 520, fall), 1050 - 60*fall, 2.7, 'king', False, prog(t, t0 + 0.2, 0.3), rot=1.45*fall)
            chip(ctx, 290, 280, 'ജയം', prog(t, t0 + d*0.25, 0.3), '#2fa86a', size=84)
            chip(ctx, 790, 280, 'തോൽവി', prog(t, t0 + d*0.6, 0.3), '#d9283b', size=84)
        elif sc == 'no':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.9, 1))
            for k, (lab, yy, tv) in enumerate((('കള്ളം', 250, 0.02), ('സമനില', 470, 0.22), ('ചതി', 690, 0.45))):
                chip(ctx, W/2 - 60, yy, lab, prog(t, t0 + d*tv, 0.3), '#5a4a8a', size=84)
                nosign(ctx, 860, yy, 80, prog(t, t0 + d*tv + 0.5, 0.3))
            p1 = prog(t, t0 + d*0.6, 0.3)
            piece(ctx, 170, 1010, 1.1, 'king', True, p1); piece(ctx, 910, 1010, 1.1, 'king', False, p1)
            chip(ctx, W/2, 940, 'ഒരാൾ x ഒരാൾ', p1, '#c0502a', size=72)
        elif sc == 'night':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.8, 1))
            glowq(ctx, W/2, 700, t, prog(t, t0+0.1, 0.45))
            for k, (w, x) in enumerate(((True, 190), (False, 890))): piece(ctx, x, 1100, 1.9, 'king', w, prog(t, t0 + 0.3 + k*0.2, 0.3))
            chip(ctx, 190, 600, '5 ജയം', prog(t, t0 + 0.7, 0.3), CR, size=60); chip(ctx, 890, 600, '5 ജയം', prog(t, t0 + 0.9, 0.3), CB, size=60)
        elif sc == 'think':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); ctx.set_source_rgba(0.03, 0.03, 0.1, 0.3); ctx.paint()
            M.bubble(ctx, W/2, 220, 'രണ്ടുപേരും ജയിച്ചതെങ്ങനെ?', 1.0, size=60)
            M.clock5(ctx, W/2, 580, t, b['t1'] + 0.1, r=170)
            score(ctx, 960, 1.0)
        elif sc in ('cta', 'follow'):
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.9, 0.7, 1))
            B.brain(ctx, W/2, 180, 0.8, t)
            PS.comment_box(ctx, 330, 'ഉത്തരം', t, tl.by['c1']['t0'])
            if sc == 'follow':
                PS.follow_btn(ctx, W/2, 820, t, following=(t - t0) > 2.4)
                text(ctx, 'എല്ലാ ദിവസവും പുതിയ കടങ്കഥകൾ', W/2, 1020, 54, '#ffd23f')
            else:
                pill(ctx, W/2, 760, 760, 100, '#2fa86a', 'ഉത്തരം കമന്റ് ചെയ്യൂ!', size=54, p=prog(t, t0+0.2, 0.3))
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
        if sc == 'village': sfx += [(t0+0.1, 'thud', 0.4), (t0+d*0.3, 'pop', 0.4), (t0+d*0.55, 'pop', 0.4)]
        if sc == 'arrive': sfx += [(t0+d*0.25, 'pop', 0.4), (t0+d*0.42, 'pop', 0.4)]
        if sc == 'play':
            for k in range(2):
                for j in range(5): sfx.append((t0 + k*d*0.5 + 0.2 + (j+1)*d*0.072, 'tick', 0.5))
        if sc in ('claimR', 'claimB'):
            for j in range(5): sfx.append((t0 + d*0.42 + j*0.14, 'pop', 0.35))
            sfx.append((t0+d*0.9, 'right', 0.3))
        if sc == 'shock': sfx += [(t0+0.05, 'thud', 0.6), (t0+d*0.35, 'pop', 0.5)]
        if sc == 'contra': sfx += [(t0+d*0.25, 'pop', 0.5), (t0+d*0.55+0.35, 'thud', 0.6), (t0+d*0.6, 'wrong', 0.3)]
        if sc == 'no':
            for tv in (0.02, 0.22, 0.45): sfx += [(t0+d*tv, 'pop', 0.5), (t0+d*tv+0.5, 'wrong', 0.3)]
            sfx.append((t0+d*0.6, 'pop', 0.5))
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
