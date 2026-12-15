"""9:16 STORY RIDDLE Short for Kandupidi (15 Dec 2026, run C). All on-screen text Malayalam.
Riddle: Palakkad hostel, midnight, power cut, too dark to see your own hand. The warden hears pages turning in Vishnu's room;
Vishnu reads a book he has opened for the first time aloud without a mistake. No candle, torch, phone or moonlight. How?
ANSWER (hidden, dark_verify.py): it is a Braille book - Vishnu is blind and reads with his fingers.
Fair clues on screen: his window is the only dark one BEFORE the power cut; his fingers slide along the page.
python3 dark_short.py stills | fake stills | audio | render"""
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
OUT = '/home/claude/money/outs_dark'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Reading_In_Total_Darkness_Mini'
grad, palm, bokeh, sunburst, chip, nosign, glowq, sweat, cheeks = B.grad, B.palm, B.bokeh, B.sunburst, B.chip, B.nosign, B.glowq, B.sweat, B.cheeks

CAP_Y = 1250
FLOOR = 1150
VISHNU = ('#e07a3a', '#3a3a50')
WARD = ('#f4f1e8', '#f4f1e8')
_bgc = {}

def dark(ctx, a=0.62):
    """power-cut darkness over the scene (draw bubbles/chips after it)"""
    ctx.set_source_rgba(0.015, 0.02, 0.09, a); ctx.rectangle(-200, -200, W + 400, H + 400); ctx.fill()

def hostel(ctx, t, on=1.0):
    """two-storey Palakkad hostel at night; overcast sky, no moon. One window is dark even before the power cut (clue)."""
    ctx.set_source(grad(ctx, 0, 1100, '#141a3c', '#3a3a66')); ctx.paint()
    for k, (cx, cy, r) in enumerate(((160, 190, 100), (330, 150, 130), (560, 210, 120), (800, 150, 140), (980, 210, 110))):
        ctx.save(); ctx.translate(cx + 14*math.sin(t*0.4 + k), cy); ctx.scale(1.7, 0.6); ctx.arc(0, 0, r, 0, 2*math.pi); ctx.restore()
        ctx.set_source_rgba(0.25, 0.27, 0.42, 0.75); ctx.fill()
    for k, (y0, col) in enumerate(((820, '#1c2a48'), (880, '#15213a'))):
        ctx.move_to(0, H)
        for xx in range(0, W + 40, 40): ctx.line_to(xx, y0 + 40*math.sin(xx/170 + k*2))
        ctx.line_to(W, H); ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    for (px, s) in ((60, 1.15), (1030, 1.05)): palm(ctx, px, 1150, s, '#0e1a2a')
    ctx.rectangle(130, 480, W - 260, 680); ctx.set_source(grad(ctx, 480, 1160, '#c9b48c', '#9a8460')); ctx.fill()
    ctx.move_to(80, 490); ctx.line_to(210, 330); ctx.line_to(W - 210, 330); ctx.line_to(W - 80, 490); ctx.close_path()
    ctx.set_source(grad(ctx, 330, 490, '#9a4426', '#6e2c16')); ctx.fill()
    for k in range(7):
        yy = 350 + k*20; ctx.move_to(80 + (490 - yy)*0.81, yy); ctx.line_to(W - 80 - (490 - yy)*0.81, yy)
        ctx.set_source_rgba(0.2, 0.06, 0.02, 0.35); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(110, 810, W - 220, 18); ctx.set_source_rgba(*hexc('#7a6244')); ctx.fill()
    for r, yy in enumerate((530, 900)):
        for c in range(4):
            if r == 1 and c in (1, 2): continue
            wx = 185 + c*190; vis = (r == 0 and c == 2)
            a = 0.0 if vis else on
            if a > 0.05:
                g = cairo.RadialGradient(wx + 70, yy + 85, 20, wx + 70, yy + 85, 170); g.add_color_stop_rgba(0, 1, 0.85, 0.4, 0.45*a); g.add_color_stop_rgba(1, 1, 0.85, 0.4, 0)
                ctx.set_source(g); ctx.arc(wx + 70, yy + 85, 170, 0, 2*math.pi); ctx.fill()
            ctx.rectangle(wx - 8, yy - 8, 156, 186); ctx.set_source_rgba(*hexc('#5a3a22')); ctx.fill()
            ctx.rectangle(wx, yy, 140, 170); ctx.set_source_rgba(0.06, 0.07, 0.16, 1); ctx.fill_preserve()
            ctx.set_source_rgba(1, 0.86, 0.45, a); ctx.fill()
            ctx.set_source_rgba(*hexc('#5a3a22')); ctx.set_line_width(7)
            for k in range(1, 4): ctx.move_to(wx + k*35, yy); ctx.line_to(wx + k*35, yy + 170); ctx.stroke()
    rrect(ctx, 440, 920, 200, 240, 10); ctx.set_source_rgba(*hexc('#4a2c18')); ctx.fill()
    rrect(ctx, 330, 730, 420, 78, 12); ctx.set_source_rgba(*hexc('#1f4fa8')); ctx.fill()
    mltext.draw(ctx, 'ഗ്രാമം ഹോസ്റ്റൽ', W/2, 770, 48, color=(1, 1, 1), stroke=None, max_w=390)
    ctx.rectangle(0, 1155, W, H - 1155); ctx.set_source(grad(ctx, 1155, H, '#2a3a30', '#141c1a')); ctx.fill()

def wallclock(ctx, x, y, r, p):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    ctx.arc(0, 0, r + 12, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d9a23a')); ctx.fill()
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source_rgba(1, 0.98, 0.92, 1); ctx.fill()
    for k in range(12):
        a = k*math.pi/6; ctx.move_to(r*0.82*math.cos(a), r*0.82*math.sin(a)); ctx.line_to(r*0.94*math.cos(a), r*0.94*math.sin(a))
        ctx.set_source_rgba(0.15, 0.12, 0.1, 1); ctx.set_line_width(6); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for ln, w in ((0.5, 12), (0.75, 7)): ctx.move_to(0, 0); ctx.line_to(0, -r*ln); ctx.set_line_width(w); ctx.stroke()
    ctx.arc(0, 0, 9, 0, 2*math.pi); ctx.fill(); ctx.restore()

def corridor():
    if 'c' in _bgc: return _bgc['c']
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ctx.set_source(grad(ctx, 0, FLOOR, '#7f9a8c', '#b8c4a8')); ctx.paint()
    ctx.rectangle(0, 820, W, FLOOR - 820); ctx.set_source(grad(ctx, 820, FLOOR, '#4f7a6c', '#3c6256')); ctx.fill()
    ctx.rectangle(0, 812, W, 10); ctx.set_source_rgba(*hexc('#e8e0c8')); ctx.fill()
    # Vishnu's closed door on the right
    ctx.rectangle(650, 440, 350, FLOOR - 440); ctx.set_source_rgba(*hexc('#4a2c18')); ctx.fill()
    ctx.rectangle(672, 462, 306, FLOOR - 462); ctx.set_source(grad(ctx, 462, FLOOR, '#a0643a', '#7a4626')); ctx.fill()
    for yy in (500, 820):
        ctx.rectangle(705, yy, 240, 280); ctx.set_source_rgba(0, 0, 0, 0.14); ctx.fill()
        ctx.rectangle(705, yy, 240, 280); ctx.set_source_rgba(1, 0.85, 0.6, 0.25); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(700, 805, 16, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e0b040')); ctx.fill()
    rrect(ctx, 730, 570, 190, 80, 10); ctx.set_source_rgba(*hexc('#f4f1e8')); ctx.fill()
    mltext.draw(ctx, 'വിഷ്ണു', 825, 611, 46, color=(0.15, 0.12, 0.1), stroke=None, max_w=170)
    # notice board
    rrect(ctx, 70, 430, 250, 190, 8); ctx.set_source_rgba(*hexc('#6b4428')); ctx.fill()
    ctx.rectangle(84, 444, 222, 162); ctx.set_source_rgba(*hexc('#3a7a52')); ctx.fill()
    for k, c in enumerate(('#fff6d8', '#ffd9d9', '#d9ecff')): ctx.rectangle(100 + k*68, 465 + (k % 2)*24, 54, 70); ctx.set_source_rgba(*hexc(c)); ctx.fill()
    ctx.rectangle(0, FLOOR, W, H - FLOOR); ctx.set_source(grad(ctx, FLOOR, H, '#8a5a44', '#54342a')); ctx.fill()
    _bgc['c'] = surf; return surf

def room():
    if 'r' in _bgc: return _bgc['r']
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ctx.set_source(grad(ctx, 0, FLOOR, '#8a86b8', '#b4a8c4')); ctx.paint()
    ctx.rectangle(640, 330, 300, 330); ctx.set_source_rgba(*hexc('#5a3a22')); ctx.fill()     # window: black night, no moon
    ctx.rectangle(658, 348, 264, 294); ctx.set_source(grad(ctx, 348, 642, '#0a0e26', '#1a2040')); ctx.fill()
    ctx.set_source_rgba(*hexc('#5a3a22')); ctx.set_line_width(9)
    for k in range(1, 6): ctx.move_to(658 + k*44, 348); ctx.line_to(658 + k*44, 642); ctx.stroke()
    ctx.rectangle(90, 560, 260, 14); ctx.set_source_rgba(*hexc('#6b4428')); ctx.fill()        # shelf with books
    for k, c in enumerate(('#d9483b', '#2f6fd0', '#e0b040', '#2fa86a', '#8a4ac0', '#e07a3a')):
        ctx.rectangle(105 + k*38, 440 + (k*37 % 30), 32, 120 - (k*37 % 30)); ctx.set_source_rgba(*hexc(c)); ctx.fill()
    ctx.rectangle(0, FLOOR, W, H - FLOOR); ctx.set_source(grad(ctx, FLOOR, H, '#7a5a4a', '#4a342a')); ctx.fill()
    _bgc['r'] = surf; return surf

def book(ctx, x, y, s, flip=0.0):
    """open thick book lying on a table, seen from the front; pages are blank-looking in the dark. flip 0..1 = page turning."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-215, 18); ctx.line_to(-185, -82); ctx.line_to(185, -82); ctx.line_to(215, 18); ctx.close_path(); ctx.set_source_rgba(*hexc('#8a2f3a')); ctx.fill()
    for sd in (-1, 1):
        ctx.move_to(0, 4); ctx.curve_to(sd*60, -18, sd*140, -10, sd*200, 8); ctx.line_to(sd*174, -86); ctx.curve_to(sd*120, -104, sd*50, -106, 0, -86); ctx.close_path()
        ctx.set_source(grad(ctx, -106, 8, '#f4eedc', '#d8ceb4')); ctx.fill_preserve(); ctx.set_source_rgba(0.4, 0.33, 0.25, 0.6); ctx.set_line_width(3); ctx.stroke()
    if 0 < flip < 1:
        a = math.cos(flip*math.pi); up = math.sin(flip*math.pi)
        ctx.move_to(0, 4); ctx.curve_to(a*70, -18 - up*70, a*140, -10 - up*95, a*195, 8 - up*80)
        ctx.line_to(a*172, -86 - up*100); ctx.curve_to(a*110, -110 - up*110, a*50, -106 - up*70, 0, -86); ctx.close_path()
        ctx.set_source_rgba(*hexc('#fffaf0')); ctx.fill_preserve(); ctx.set_source_rgba(0.4, 0.33, 0.25, 0.7); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()

def hand(ctx, x, y, s, sd):
    """hand resting on a page, fingertips up; sleeve comes from the bottom."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s*sd, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(*hexc(VISHNU[0])); ctx.set_line_width(86); ctx.move_to(70, 250); ctx.line_to(45, 150); ctx.stroke()
    ctx.set_source_rgba(*hexc(M.SKIN)); ctx.set_line_width(60); ctx.move_to(42, 130); ctx.line_to(22, 60); ctx.stroke()
    rrect(ctx, -34, 14, 96, 92, 34); ctx.fill()
    for k, (fx, fl) in enumerate(((-24, 46), (2, 62), (28, 58), (50, 40))):
        ctx.set_source_rgba(*hexc(M.SKIN)); ctx.set_line_width(23); ctx.move_to(fx, 34); ctx.line_to(fx - 4, 34 - fl); ctx.stroke()
        ctx.arc(fx - 4, 34 - fl - 2, 7, 0, 2*math.pi); ctx.set_source_rgba(1, 0.86, 0.78, 0.8); ctx.fill()
    ctx.set_source_rgba(*hexc(M.SKIN)); ctx.set_line_width(24); ctx.move_to(-20, 78); ctx.line_to(-58, 44); ctx.stroke()
    ctx.restore()

def flipv(t, t0, per=1.5):
    ph = ((t - t0) % per)/per
    return clamp((ph - 0.55)/0.4) if ph > 0.55 else 0.0

def vishnu_desk(ctx, x, t, talk=0.0, t0=0.0):
    M.person(ctx, x, FLOOR + 60, 1.25, VISHNU[0], VISHNU[1], False, talk, 0.0, 1, None, t); cheeks(ctx, x, FLOOR + 60, 1.25, 1)
    ctx.rectangle(x - 330, 900, 660, 30); ctx.set_source_rgba(*hexc('#b07a48')); ctx.fill()
    ctx.rectangle(x - 300, 930, 600, 300); ctx.set_source(grad(ctx, 930, 1230, '#7a4a2a', '#54301a')); ctx.fill()
    book(ctx, x, 905, 0.75, flipv(t, t0))
    for sd in (-1, 1): 
        hx = x + sd*78 + 18*math.sin(t*2.2)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_source_rgba(*hexc(VISHNU[0])); ctx.set_line_width(42); ctx.move_to(x + sd*120, 790); ctx.line_to(x + sd*125, 840); ctx.stroke()
        ctx.set_source_rgba(*hexc(M.SKIN)); ctx.set_line_width(30); ctx.move_to(x + sd*125, 845); ctx.line_to(hx, 872); ctx.stroke(); ctx.arc(hx, 872, 19, 0, 2*math.pi); ctx.fill()

def warden(ctx, x, y, s, t, talk=0.0, arm=0.0, face=1, walk=0.0):
    M.person(ctx, x, y, s, WARD[0], WARD[1], False, talk, arm, face, None, t*(1 + 3*walk), old=True); cheeks(ctx, x, y, s, face)
    hy = y - 436*s + 3*s*math.sin(t*(1 + 3*walk)*3 + x)
    for ex in (-20, 20): ctx.arc(x + (ex + face*10)*s, hy, 19*s, 0, 2*math.pi); ctx.set_source_rgba(0.1, 0.08, 0.08, 1); ctx.set_line_width(5*s); ctx.stroke()
    ctx.move_to(x + (face*10 - 2)*s, hy); ctx.line_to(x + (face*10 + 2)*s, hy); ctx.stroke()

def waves(ctx, x, y, t, p, sd=-1):
    if p <= 0: return
    for k in range(3):
        a = (t*1.6 + k/3) % 1
        ctx.save(); ctx.translate(x, y)
        mid = math.pi if sd < 0 else 0
        ctx.arc(0, 0, 40 + a*110, mid - 0.6, mid + 0.6); ctx.restore()
        ctx.set_source_rgba(1, 0.84, 0.2, (1 - a)*p); ctx.set_line_width(11); ctx.stroke()

def icon(ctx, kind, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if kind == 'candle':
        ctx.rectangle(-22, -20, 44, 90); ctx.set_source_rgba(*hexc('#fff4dc')); ctx.fill()
        ctx.move_to(0, -80); ctx.curve_to(30, -45, 20, -24, 0, -24); ctx.curve_to(-20, -24, -30, -45, 0, -80); ctx.set_source_rgba(*hexc('#ffb02e')); ctx.fill()
    elif kind == 'torch':
        ctx.rotate(-0.6); rrect(ctx, -70, -16, 100, 32, 8); ctx.set_source_rgba(*hexc('#d9483b')); ctx.fill()
        ctx.move_to(28, -16); ctx.line_to(56, -32); ctx.line_to(56, 32); ctx.line_to(28, 16); ctx.close_path(); ctx.set_source_rgba(*hexc('#c8ccd4')); ctx.fill()
        ctx.move_to(60, -30); ctx.line_to(120, -60); ctx.line_to(120, 60); ctx.line_to(60, 30); ctx.close_path(); ctx.set_source_rgba(1, 0.9, 0.4, 0.6); ctx.fill()
    elif kind == 'phone':
        rrect(ctx, -38, -72, 76, 144, 12); ctx.set_source_rgba(*hexc('#1b1b22')); ctx.fill()
        rrect(ctx, -31, -60, 62, 118, 5); ctx.set_source_rgba(*hexc('#8fd0ff')); ctx.fill()
    elif kind == 'moon':
        ctx.arc(0, 0, 62, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f6f1d0')); ctx.fill()
        for (a, b_, r) in ((-18, -14, 12), (22, 8, 9), (-6, 28, 8)): ctx.arc(a, b_, r, 0, 2*math.pi); ctx.set_source_rgba(0.8, 0.76, 0.6, 0.8); ctx.fill()
    ctx.restore()

# ------------------------------------------------------------------ beats
BEATS = [
 dict(id='h1', sc='road', ml='ബുദ്ധിയുള്ളവർ മാത്രം ഇത് കാണുക!', cap='*ബുദ്ധിയുള്ളവർ* മാത്രം ഇത് *കാണുക!*'),
 dict(id='s1', sc='hostel', ml='പാലക്കാട്ടെ ഒരു ഹോസ്റ്റൽ. സമയം, രാത്രി പന്ത്രണ്ട് മണി.', cap='പാലക്കാട്ടെ ഒരു *ഹോസ്റ്റൽ* – *രാത്രി 12 മണി*'),
 dict(id='s2', sc='cut', ml='പെട്ടെന്ന് കറന്റ് പോയി. സ്വന്തം കൈ പോലും കാണാനാകാത്ത ഇരുട്ട്!', cap='*കറന്റ് പോയി!* സ്വന്തം കൈ പോലും *കാണാത്ത ഇരുട്ട്*'),
 dict(id='s3', sc='hear', ml='അപ്പോൾ, വിഷ്ണുവിന്റെ മുറിയിൽ നിന്ന്, പുസ്തകത്തിന്റെ താളുകൾ മറിയുന്ന ശബ്ദം!', cap='വിഷ്ണുവിന്റെ മുറിയിൽ *താളുകൾ മറിയുന്ന* ശബ്ദം!'),
 dict(id='s4', sc='ask', ml='വാർഡൻ ചോദിച്ചു. വിഷ്ണൂ, നീ എന്താണ് ചെയ്യുന്നത്?', cap='വാർഡൻ: വിഷ്ണൂ, നീ *എന്താണ് ചെയ്യുന്നത്?*'),
 dict(id='s5', sc='room', ml='ഞാൻ ഒരു പുതിയ കഥ വായിക്കുകയാണ്, സാർ!', cap='വിഷ്ണു: ഞാൻ ഒരു *പുതിയ കഥ* വായിക്കുകയാണ്!', spk=MALE),
 dict(id='s6', sc='close', ml='ആദ്യമായി തുറന്ന ആ പുസ്തകം, വിഷ്ണു തെറ്റാതെ ഉറക്കെ വായിച്ചു!', cap='*ആദ്യമായി* തുറന്ന പുസ്തകം *തെറ്റാതെ* വായിച്ചു!'),
 dict(id='s7', sc='shock', ml='വാർഡൻ ഞെട്ടി! വിഷ്ണു കള്ളം പറഞ്ഞതല്ല. ശരിക്കും വായിക്കുകയായിരുന്നു.', cap='വാർഡൻ *ഞെട്ടി!* വിഷ്ണു *ശരിക്കും വായിച്ചു!*'),
 dict(id='s8', sc='no', ml='മെഴുകുതിരിയില്ല. ടോർച്ചില്ല. ഫോണില്ല. നിലാവുമില്ല.', cap='ഒരു തരി *വെളിച്ചം പോലുമില്ല!*'),
 dict(id='q1', sc='night', pre=0.3, ml='പിന്നെ, വിഷ്ണു എങ്ങനെ വായിച്ചു?', cap='വിഷ്ണു *എങ്ങനെ വായിച്ചു?*'),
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
        elif sc == 'hostel':
            hostel(ctx, t, 1.0)
            chip(ctx, W/2, 215, 'പാലക്കാട്', prog(t, t0 + 0.15, 0.3), '#d9283b', size=58)
            wallclock(ctx, 880, 420, 105, prog(t, t0 + d*0.5, 0.3))
        elif sc == 'cut':
            tc = t0 + 0.45
            on = 1.0 if t < tc else (0.8 if tc + 0.12 < t < tc + 0.22 else 0.0)
            hostel(ctx, t, on)
            if on == 0: dark(ctx, 0.5*prog(t, tc, 0.3))
            HS.burst(ctx, W/2, 250, 150, prog(t, tc + 0.2, 0.2), 'ടക്!')
            if t > t0 + d*0.5:
                q = prog(t, t0 + d*0.5, 0.35); dark(ctx, 0.75*q)
                ctx.save(); ctx.translate(0, 40*(1 - q)); hand(ctx, W/2 - 20, 690, 2.0, 1); ctx.restore(); dark(ctx, 0.68)
                text(ctx, '?', 820, 620, 190, '#ffd23f', alpha=q)
        elif sc in ('hear', 'ask'):
            ctx.set_source_surface(corridor()); ctx.paint()
            pw = sprog(t, t0, d*0.45) if sc == 'hear' else 1.0
            tk = 0.8*abs(math.sin(t*10)) if sc == 'ask' and t > t0 + d*0.4 else 0.0
            warden(ctx, lerp(-150, 400, pw), FLOOR + 40, 1.2, t, talk=tk, arm=0.9*prog(t, t0 + d*0.35, 0.3) if sc == 'ask' else 0.0, walk=1 - pw)
            dark(ctx, 0.5)
            if sc == 'hear':
                chip(ctx, 250, 260, 'വാർഡൻ', prog(t, t0 + d*0.25, 0.3), '#1f4fa8', size=52)
                waves(ctx, 660, 760, t, prog(t, t0 + d*0.45, 0.3))
                for k, (bx, by, tv) in enumerate(((800, 350, 0.5), (560, 470, 0.72))):
                    HS.bubble_talk(ctx, bx, by, 'ചർ... ചർ...', prog(t, t0 + d*tv, 0.25), col='#ffd23f', size=54, tail=-1 if k == 0 else -1)
            else:
                HS.bubble_talk(ctx, 500, 400, 'വിഷ്ണൂ... എന്താണ് ചെയ്യുന്നത്?', prog(t, t0 + d*0.35, 0.3), size=50, tail=1)
        elif sc == 'room':
            ctx.set_source_surface(room()); ctx.paint()
            vishnu_desk(ctx, 480, t, talk=0.8*abs(math.sin(t*10)), t0=t0)
            dark(ctx, 0.66)
            chip(ctx, 220, 260, 'വിഷ്ണു', prog(t, t0 + 0.1, 0.3), '#c0602a', size=54)
            HS.bubble_talk(ctx, 660, 400 if False else 260, 'പുതിയ കഥ, സാർ!', prog(t, t0 + d*0.35, 0.3), size=58, tail=1)
        elif sc == 'close':
            ctx.set_source(grad(ctx, 0, 1300, '#8a5a38', '#5a3418')); ctx.paint()
            for k in range(7): ctx.rectangle(0, 180*k, W, 5); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
            ph = ((t - t0) % 1.5)/1.5
            book(ctx, W/2, 850, 2.35, flipv(t, t0))
            sweep = -150 + 260*sprog(ph, 0.02, 0.52) if ph < 0.56 else lerp(110, -150, clamp((ph - 0.56)/0.4))
            hand(ctx, W/2 + 250 + sweep*0.55, 800, 1.35, 1)
            hand(ctx, W/2 - 250 + sweep*0.55, 800, 1.35, -1)
            dark(ctx, 0.55)
            chip(ctx, W/2, 220, 'ആദ്യമായി തുറന്ന പുസ്തകം', prog(t, t0 + 0.2, 0.3), '#7a3ab0', size=56)
            chip(ctx, W/2, 380, 'ഒരു തെറ്റുമില്ല!', prog(t, t0 + d*0.55, 0.3), '#2fa86a', size=60)
        elif sc == 'shock':
            ctx.set_source_surface(corridor()); ctx.paint(); dark(ctx, 0.55)
            ctx.save(); zz = 1 + 0.15*sprog(t, t0, 0.5); ctx.translate(W/2, 1100); ctx.scale(zz, zz); ctx.translate(-W/2, -1100)
            sunburst(ctx, W/2, 640, t*3, '#5a6ad8', '#2a2f7a', a=0.6)
            jy = -50*max(0.0, math.sin(min(1.0, (t - t0)/0.5)*math.pi))
            warden(ctx, W/2, 1180 + jy, 1.4, t, talk=0.9, arm=1.0)
            ctx.restore()
            sweat(ctx, W/2 + 170, 430, prog(t, t0 + 0.3, 1.2))
            chip(ctx, 300, 240, 'കള്ളമല്ല!', prog(t, t0 + d*0.3, 0.3), '#d9283b', size=62)
            chip(ctx, 770, 240, 'സത്യം!', prog(t, t0 + d*0.6, 0.3), '#2fa86a', size=66)
        elif sc == 'no':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.9, 1))
            for k, (kind, lab) in enumerate((('candle', 'മെഴുകുതിരി'), ('torch', 'ടോർച്ച്'), ('phone', 'ഫോൺ'), ('moon', 'നിലാവ്'))):
                tv = t0 + d*(0.02 + k*0.25); p = prog(t, tv, 0.3); x = 290 + (k % 2)*500; y = 350 + (k//2)*440
                if p <= 0: continue
                ctx.save(); ctx.translate(x, y); sc_ = back(p); ctx.scale(sc_, sc_)
                rrect(ctx, -215, -185, 430, 390, 34); ctx.set_source_rgba(0.14, 0.16, 0.36, 0.95); ctx.fill_preserve(); ctx.set_source_rgba(0.6, 0.66, 1, 0.8); ctx.set_line_width(5); ctx.stroke()
                icon(ctx, kind, -18 if kind == 'torch' else 0, -35 if kind == 'torch' else -45, 1.0 if kind == 'torch' else 1.35)
                mltext.draw(ctx, lab, 0, 150, 58, color=(1, 1, 1), stroke=None, max_w=390); ctx.restore()
                nosign(ctx, x, y - 45, 115, prog(t, tv + 0.35, 0.25))
        elif sc == 'night':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.8, 1))
            glowq(ctx, W/2, 700, t, prog(t, t0+0.1, 0.45))
            book(ctx, W/2, 1090, 1.0)
        elif sc == 'think':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); ctx.set_source_rgba(0.03, 0.03, 0.1, 0.3); ctx.paint()
            M.bubble(ctx, W/2, 250, 'വിഷ്ണു എങ്ങനെ വായിച്ചു?', 1.0, size=60)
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
        for f in dict(hostel=(0.05, 0.5), hear=(0.25, 0.5, 0.72), ask=(0.35,), room=(0.03, 0.35), close=(0.05, 0.55), shock=(0.3, 0.6)).get(sc, ()): sfx.append((t0+d*f, 'pop', 0.45))
        if b['id'] == 'h1': sfx.append((t0+0.15, 'pop', 0.8))
        if sc == 'cut': sfx.append((t0+0.45, 'thud', 0.8)); sfx.append((t0+d*0.5, 'whoosh', 0.4))
        if sc == 'hear':
            for k in range(3): sfx.append((t0+d*(0.45+k*0.2), 'whoosh', 0.3))
        if sc in ('room', 'close'):
            k = 0
            while 0.9 + k*1.5 < d: sfx.append((t0+0.85+k*1.5, 'whoosh', 0.3)); k += 1
        if sc == 'shock': sfx.append((t0+0.05, 'thud', 0.6)); sfx.append((t0+d*0.6, 'right', 0.4))
        if sc == 'no':
            for k in range(4): sfx.append((t0+d*(0.02+k*0.25), 'pop', 0.5)); sfx.append((t0+d*(0.02+k*0.25)+0.35, 'wrong', 0.3))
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
