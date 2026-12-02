"""Hard Malayalam Riddles #3 renderer (copied from riddles2/rv2.py) (built from riddles/rv.py + riddles2/rv2_new.py) (16:9 long video, 1920x1080). Hosts: Detective Arjun + Meenu (detective/chars.py).
Riddles: coconut profit (30), clock 3:15 (7.5 deg), boat crossing (7 trips), heavy laddoo jar (jar 4), trains + parrot (120 km), fake coin (2 weighings).
python3 rv.py stills | audio | video <part> <nparts> | final <nparts>"""
import sys, os, math, json, random, subprocess
import numpy as np, soundfile as sf, cairo
sys.path.insert(0, '/home/claude/detective'); sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/ml'); sys.path.insert(0, '/home/claude'); sys.path.insert(0, '/home/claude/riddles'); sys.path.insert(0, '/home/claude/riddles2'); sys.path.insert(0, '/home/claude/riddles3')
from chars import human, geo, ARJUN, MEENU, RAJU, KUTTAN, AMMINI, JOSE, hexc, mix, lt, dk, shade, vshade, ellipse, rrect, outline
import rbgs
from rbgs import coconut, CLOCK, TRACK_Y, SHELF_Y, W, H
from bgs import lin, rad, glow
from wd import text, text_w
from pz import voice, wav_dur, clamp, prog, sprog, back, lerp, sfx2
import audio as A
from script3 import B, SPK, SECTIONS
SR = 44100
OUT = '/home/claude/riddles3/out'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Hard_Malayalam_Riddles_3_YouTube'

# ------------------------------------------------------------------ timeline
def build_tl():
    t = 0.6
    for i, b in enumerate(B):
        b['wav'] = voice(b['ml'], SPK[b['spk']]); b['d'] = wav_dur(b['wav'])
        if b.get('timer'): t += 0.35
        b['t0'] = t; b['t1'] = t + b['d']
        t = b['t1'] + b.get('timer', 0) + b.get('post', 0) + (0.6 if (b.get('timer') or b.get('ans')) else 0.18)
        if b.get('timer'): b['tt0'] = b['t1'] + 0.25; b['tt1'] = b['tt0'] + b['timer'] - 0.25
        y, sr = sf.read(b['wav']); y = y if y.ndim == 1 else y.mean(1)
        hop = sr//30; env = np.array([np.sqrt(np.mean(y[k:k+hop]**2)) for k in range(0, len(y), hop)])
        b['env'] = env/(env.max() + 1e-6)
    for i, b in enumerate(B): b['end'] = B[i+1]['t0'] if i + 1 < len(B) else t + 0.5
    return t + 0.5

TOTAL = build_tl()
SEC_START = {}
for b in B: SEC_START.setdefault(b['sec'], b['t0'])
SEC_START['intro'] = 0.0

def talk_of(b, who, t):
    if b['spk'] != who or not (b['t0'] <= t <= b['t1']): return 0.0
    k = int((t - b['t0'])*30)
    return float(clamp(b['env'][min(k, len(b['env'])-1)]*1.4)) if len(b['env']) else 0.0

def cam(ctx, cx, cy, z):
    z = max(1.0, z); hw, hh_ = W/(2*z), H/(2*z)
    cx = min(max(cx, hw), W - hw); cy = min(max(cy, hh_), H - hh_)
    ctx.translate(W/2, H/2); ctx.scale(z, z); ctx.translate(-cx, -cy)

def kb(c0, p, drift=(0.0, 0.0, 0.045)):
    cx, cy, z = c0; return (cx + drift[0]*p, cy + drift[1]*p, z*(1 + drift[2]*p))

def face_cam(spec, x, y, s, z=2.6):
    g = geo(spec); return (x, y + g['hc']*s + 60*s*(2.6/z), z)

def paint_clip(ctx, name, y0):
    ctx.save(); ctx.rectangle(0, y0, W, H - y0); ctx.clip(); rbgs.paint(ctx, name); ctx.restore()

# ------------------------------------------------------------------ small widgets
def ftext(ctx, s, x, y, size, col='#ffffff', alpha=1.0, outline_=True, align='c'):
    ctx.select_font_face('Poppins ExtraBold', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    xb, yb, w, h, xa, ya = ctx.text_extents(s)
    x0 = x - (w/2 + xb) if align == 'c' else (x - xb if align == 'l' else x - w - xb)
    ctx.move_to(x0, y); ctx.text_path(s)
    if outline_:
        ctx.set_source_rgba(0.03, 0.03, 0.08, 0.85*alpha); ctx.set_line_width(size*0.14); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
    ctx.set_source_rgba(*hexc(col, alpha)); ctx.fill()
    return w

def tagb(ctx, x, y, s, p=1.0, col='#ffd23f', bg='#0a0c22', size=40):
    if p <= 0: return
    w = text_w(ctx, s, size) + 50
    ctx.save(); ctx.translate(x, y); sc = back(min(1, p)); ctx.scale(sc, sc)
    rrect(ctx, -w/2 + 4, -size*0.8 + 6, w, size*1.6, 14); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    rrect(ctx, -w/2, -size*0.8, w, size*1.6, 14); ctx.set_source_rgba(*hexc(bg, 0.92)); ctx.fill()
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(4); rrect(ctx, -w/2, -size*0.8, w, size*1.6, 14); ctx.stroke()
    text(ctx, s, 0, size*0.36, size, col); ctx.restore()

def green_box(ctx, x, y, s, p, size=64):
    if p <= 0: return
    w = text_w(ctx, s, size) + 80
    ctx.save(); ctx.translate(x, y); sc = back(min(1, p)); ctx.scale(sc, sc)
    rrect(ctx, -w/2, -size*0.85, w, size*1.7, 18); ctx.set_source_rgba(0.04, 0.24, 0.12, 0.95); ctx.fill()
    ctx.set_source_rgba(*hexc('#2ad06a')); ctx.set_line_width(8); rrect(ctx, -w/2, -size*0.85, w, size*1.7, 18); ctx.stroke()
    text(ctx, s, 0, size*0.36, size, '#ffffff'); ctx.restore()

def xmark(ctx, x, y, r, p):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(back(min(1, p)), back(min(1, p)))
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e2362c')); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(r*0.25); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-r*0.4, -r*0.4); ctx.line_to(r*0.4, r*0.4); ctx.move_to(r*0.4, -r*0.4); ctx.line_to(-r*0.4, r*0.4); ctx.stroke(); ctx.restore()

def checkm(ctx, x, y, r, p):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(back(min(1, p)), back(min(1, p)))
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2fc76a')); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(r*0.24); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(-r*0.45, 0); ctx.line_to(-r*0.12, r*0.35); ctx.line_to(r*0.5, -r*0.35); ctx.stroke(); ctx.restore()

def marker(ctx, x, y, n, p=1.0):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(back(min(1, p)), back(min(1, p)))
    ctx.arc(0, 0, 34, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2a6ae8')); ctx.fill()
    ctx.arc(0, 0, 34, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(5); ctx.stroke()
    text(ctx, str(n), 0, 14, 38, '#ffffff'); ctx.restore()

def measure(ctx, x0, x1, y, label, p=1.0, col='#ffffff'):
    if p <= 0: return
    xm = lerp(x0, x1, 0.5); half = (x1 - x0)/2*p
    ctx.set_source_rgba(*hexc(col, p)); ctx.set_line_width(5)
    ctx.move_to(xm - half, y); ctx.line_to(xm + half, y); ctx.stroke()
    for sx, d in ((xm - half, 1), (xm + half, -1)):
        ctx.move_to(sx + d*24, y - 16); ctx.line_to(sx, y); ctx.line_to(sx + d*24, y + 16); ctx.stroke()
    w = text_w(ctx, label, 40) + 30
    rrect(ctx, xm - w/2, y - 30, w, 60, 12); ctx.set_source_rgba(0.05, 0.05, 0.12, 0.9*p); ctx.fill()
    text(ctx, label, xm, y + 14, 40, col, alpha=p)

# ------------------------------------------------------------------ props
def clock_face(ctx, x, y, r, hh, mm, arc=0.0, labels=True):
    ctx.arc(x, y, r*1.12, 0, 2*math.pi); ctx.set_source(lin(ctx, x - r, y - r, x + r, y + r, [(0, '#f0d070'), (1, '#9a6a1a')])); ctx.fill()
    ctx.arc(x, y, r, 0, 2*math.pi); ctx.set_source(rad(x - r*0.3, y - r*0.3, r*0.1, r*1.2, [(0, (1, 1, 0.97, 1)), (1, (0.85, 0.82, 0.74, 1))])); ctx.fill()
    for k in range(60):
        a = k*math.pi/30; L = 0.12 if k % 5 == 0 else 0.05
        ctx.move_to(x + math.sin(a)*r*0.92, y - math.cos(a)*r*0.92); ctx.line_to(x + math.sin(a)*r*(0.92 - L), y - math.cos(a)*r*(0.92 - L))
        ctx.set_source_rgba(0.15, 0.12, 0.1, 1); ctx.set_line_width(r*(0.025 if k % 5 == 0 else 0.01)); ctx.stroke()
    if labels:
        for k in range(1, 13):
            a = k*math.pi/6; text(ctx, str(k), x + math.sin(a)*r*0.68, y - math.cos(a)*r*0.68 + r*0.07, r*0.2, '#2a1a12')
    ha = (hh % 12 + mm/60)*math.pi/6; ma = mm*math.pi/30
    if arc > 0:
        ctx.move_to(x, y); ctx.arc(x, y, r*0.55, ma - math.pi/2, ma - math.pi/2 + (ha - ma)*arc); ctx.close_path()
        ctx.set_source_rgba(1, 0.3, 0.2, 0.55); ctx.fill()
    for a, L, wdt, col in ((ha, 0.5, 0.07, '#1a1a2a'), (ma, 0.8, 0.045, '#2a2a3a')):
        ctx.move_to(x - math.sin(a)*r*0.1, y + math.cos(a)*r*0.1); ctx.line_to(x + math.sin(a)*r*L, y - math.cos(a)*r*L)
        ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(r*wdt); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.arc(x, y, r*0.06, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#c8302a')); ctx.fill()
    ctx.arc(x - r*0.3, y - r*0.35, r*0.5, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.08); ctx.fill()

def boat(ctx, x, y, s, flip=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
    ctx.move_to(-260, -40); ctx.curve_to(-180, 40, 180, 40, 260, -40); ctx.curve_to(200, -10, -200, -10, -260, -40); ctx.close_path()
    ctx.move_to(-300, -70); ctx.curve_to(-250, 30, 250, 30, 300, -70); ctx.line_to(260, -40); ctx.curve_to(180, 40, -180, 40, -260, -40); ctx.close_path()
    ctx.set_source(lin(ctx, 0, -70, 0, 40, [(0, '#8a5a2a'), (1, '#3a200c')])); ctx.fill()
    for k in range(3):
        ctx.move_to(-280 + k*6, -55 + k*16); ctx.curve_to(-200, 20 + k*6, 200, 20 + k*6, 280 - k*6, -55 + k*16); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()
    # water ripple
    ctx.save(); ctx.translate(x, y + 10*s); ctx.scale(1, 0.15); ctx.arc(0, 0, 300*s, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(1, 1, 1, 0.12); ctx.fill()

def dog(ctx, x, y, s, face=1, t=0.0, angry=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*face, s)
    col = '#a8682a'
    for lx in (-50, -25, 30, 55):
        ctx.rectangle(lx - 8, -60, 16, 60); shade(ctx, dk(col, 0.1), lx - 8, lx + 8); ctx.fill()
    ellipse(ctx, 0, -80, 85, 40); shade(ctx, col, -85, 85); ctx.fill()
    wag = math.sin(t*12)*0.4
    ctx.move_to(-80, -90); ctx.curve_to(-110, -120 - 20*wag, -120, -150, -105, -165 - 10*wag); ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ellipse(ctx, 85, -125, 42, 36); shade(ctx, col, 45, 125); ctx.fill()
    ellipse(ctx, 120, -115, 26, 18); ctx.set_source_rgba(*hexc(lt(col, 0.25))); ctx.fill()
    ctx.arc(140, -120, 7, 0, 2*math.pi); ctx.set_source_rgba(0.1, 0.05, 0.05, 1); ctx.fill()
    ctx.arc(92, -135, 6, 0, 2*math.pi); ctx.set_source_rgba(0.1, 0.05, 0.05, 1); ctx.fill()
    ctx.move_to(60, -150); ctx.curve_to(40, -170, 45, -120, 60, -110); ctx.set_source_rgba(*hexc(dk(col, 0.35))); ctx.fill()
    if angry:
        ctx.move_to(110, -102); ctx.line_to(140, -100); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(4); ctx.stroke()
        ctx.move_to(82, -146); ctx.line_to(102, -140); ctx.set_source_rgba(0.1, 0.05, 0.05, 1); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def hen(ctx, x, y, s, face=1, t=0.0, peck=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*face, s)
    for lx in (-12, 12): ctx.move_to(lx, -40); ctx.line_to(lx, 0); ctx.set_source_rgba(*hexc('#e8a02a')); ctx.set_line_width(6); ctx.stroke()
    ellipse(ctx, 0, -75, 55, 42); shade(ctx, '#f4ece0', -55, 55, 0.1, 0.25); ctx.fill()
    ctx.move_to(-50, -90); ctx.curve_to(-80, -130, -70, -140, -40, -110); ctx.set_source_rgba(*hexc('#c8b8a8')); ctx.fill()
    ellipse(ctx, -5, -75, 30, 20); ctx.set_source_rgba(0.85, 0.78, 0.7, 1); ctx.fill()
    ctx.save(); ctx.translate(40, -110); ctx.rotate(peck*0.8)
    ctx.arc(0, 0, 24, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f4ece0')); ctx.fill()
    for k in range(3): ctx.arc(-6 + k*9, -24, 8, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e2362c')); ctx.fill()
    ctx.move_to(20, -4); ctx.line_to(40, 2); ctx.line_to(20, 8); ctx.close_path(); ctx.set_source_rgba(*hexc('#f0a020')); ctx.fill()
    ellipse(ctx, 14, 14, 6, 9); ctx.set_source_rgba(*hexc('#e2362c')); ctx.fill()
    ctx.arc(8, -4, 4, 0, 2*math.pi); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
    ctx.restore(); ctx.restore()

def sack(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, 0); ctx.curve_to(-75, -60, -60, -120, -40, -140); ctx.line_to(40, -140); ctx.curve_to(60, -120, 75, -60, 60, 0); ctx.close_path()
    shade(ctx, '#d8c08a', -70, 70); ctx.fill_preserve(); outline(ctx, 2, 0.4)
    ctx.move_to(-40, -140); ctx.curve_to(-30, -165, 30, -165, 40, -140); ctx.set_source_rgba(*hexc('#c8a870')); ctx.fill()
    ctx.move_to(-38, -142); ctx.line_to(38, -142); ctx.set_source_rgba(*hexc('#8a6a3a')); ctx.set_line_width(6); ctx.stroke()
    text(ctx, 'RICE', 0, -50, 30, '#7a3a1a')
    ctx.restore()

def laddoo(ctx, x, y, r, heavy=False):
    ctx.arc(x, y, r, 0, 2*math.pi); ctx.set_source(rad(x - r*0.35, y - r*0.35, r*0.1, r*1.1, [(0, (1, 0.85, 0.4, 1)), (1, (0.85, 0.45, 0.08, 1))])); ctx.fill()
    rnd = random.Random(int(x*7 + y))
    for k in range(5):
        ctx.arc(x + rnd.uniform(-r*0.6, r*0.6), y + rnd.uniform(-r*0.6, r*0.6), r*0.1, 0, 2*math.pi); ctx.set_source_rgba(1, 0.95, 0.75, 0.8); ctx.fill()

def jar(ctx, x, y, s, n, hl=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if hl > 0: glow(ctx, 0, -110, 190, (1, 0.9, 0.3), 0.6*hl)
    for r_ in range(4):
        for c in range(4 - (r_ % 2)):
            laddoo(ctx, -54 + c*36 + (r_ % 2)*18, -30 - r_*30, 18)
    rrect(ctx, -80, -190, 160, 190, 26); ctx.set_source_rgba(0.85, 0.95, 1, 0.25); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(-55, -170); ctx.line_to(-55, -30); ctx.set_source_rgba(1, 1, 1, 0.4); ctx.set_line_width(8); ctx.stroke()
    rrect(ctx, -64, -222, 128, 36, 10); shade(ctx, '#c8302a', -64, 64); ctx.fill()
    ctx.arc(0, -96, 34, 0, 2*math.pi); ctx.set_source_rgba(1, 0.97, 0.9, 0.95); ctx.fill(); ctx.arc(0, -96, 34, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#c8302a')); ctx.set_line_width(4); ctx.stroke()
    text(ctx, str(n), 0, -82, 40, '#8a1a1a')
    ctx.restore()

def dscale(ctx, x, y, s, reading='', blink=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -150, -70, 300, 70, 14); shade(ctx, '#d8d8e0', -150, 150, 0.2, 0.3); ctx.fill_preserve(); outline(ctx, 2, 0.4)
    ellipse(ctx, 0, -78, 140, 18); ctx.set_source(lin(ctx, -140, 0, 140, 0, [(0, '#f4f4f8'), (1, '#a8a8b8')])); ctx.fill()
    rrect(ctx, -90, -50, 180, 40, 6); ctx.set_source_rgba(*hexc('#1a2a1a')); ctx.fill()
    if reading: text(ctx, reading, 0, -18, 30, '#7aff8a')
    ctx.restore()

def train(ctx, x, y, s, face=1, col='#2a5ab8', t=0.0):
    """x = nose position, y = rail top; train extends behind the nose."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s*face, s)
    for k in range(3):  # 2 coaches + engine (k=0 engine at nose)
        x1 = -k*250; x0 = x1 - 240
        if k == 0:
            ctx.move_to(x0, -150); ctx.line_to(x1 - 50, -150); ctx.curve_to(x1 - 5, -150, x1, -110, x1, -60); ctx.line_to(x1, -22); ctx.line_to(x0, -22); ctx.close_path()
        else:
            rrect(ctx, x0, -150, 240, 128, 14)
        ctx.set_source(lin(ctx, 0, -150, 0, -22, [(0, lt(col, 0.15)), (1, dk(col, 0.3))])); ctx.fill()
        ctx.rectangle(x0, -70, 240 if k else 230, 14); ctx.set_source_rgba(*hexc('#f4e8c8')); ctx.fill()
        for j in range(4 if k else 2):
            wx = x0 + 18 + j*56; rrect(ctx, wx, -130, 40, 40, 6); ctx.set_source_rgba(*hexc('#cfe8ff')); ctx.fill()
        if k == 0:
            rrect(ctx, x1 - 60, -135, 46, 50, 8); ctx.set_source_rgba(*hexc('#cfe8ff')); ctx.fill()
            ctx.arc(x1 - 14, -40, 9, 0, 2*math.pi); ctx.set_source_rgba(1, 0.95, 0.6, 1); ctx.fill()
        for wx in (x0 + 40, x0 + 200):
            ctx.arc(wx, -18, 18, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#222228')); ctx.fill()
            ctx.arc(wx, -18, 7, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#8a8a90')); ctx.fill()
        if k: ctx.rectangle(x1 - 2, -90, 12, 30); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.fill()
    ctx.restore()

def parrot(ctx, x, y, s, face=1, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*face, s)
    fl = math.sin(t*18)
    ctx.move_to(-10, 0); ctx.curve_to(-60, -10 - 60*fl, -110, -20 - 70*fl, -130, -10 - 80*fl); ctx.curve_to(-80, 10, -40, 12, -10, 10); ctx.close_path()
    ctx.set_source_rgba(*hexc('#1f8a3a')); ctx.fill()
    ctx.move_to(-40, 6); ctx.curve_to(-90, 14, -130, 30, -170, 44); ctx.curve_to(-120, 18, -80, 18, -40, 16); ctx.close_path(); ctx.set_source_rgba(*hexc('#2a9a4a')); ctx.fill()
    ellipse(ctx, 0, 0, 52, 26); shade(ctx, '#3ac85a', -50, 50); ctx.fill()
    ctx.arc(48, -10, 22, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#3ac85a')); ctx.fill()
    ctx.move_to(64, -14); ctx.curve_to(90, -12, 88, 8, 70, 6); ctx.close_path(); ctx.set_source_rgba(*hexc('#e2362c')); ctx.fill()
    ctx.arc(54, -16, 5, 0, 2*math.pi); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
    ctx.move_to(30, 4); ctx.curve_to(40, 14, 56, 12, 62, 4); ctx.set_source_rgba(0, 0, 0, 0.6); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()

def coin(ctx, x, y, r, glint=0.0, fake=False, lab=None):
    ctx.arc(x, y + r*0.12, r, 0, 2*math.pi); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    ctx.arc(x, y, r, 0, 2*math.pi); ctx.set_source(rad(x - r*0.4, y - r*0.4, r*0.1, r*1.1, [(0, (1, 0.95, 0.6, 1)), (0.6, (0.92, 0.7, 0.2, 1)), (1, (0.6, 0.4, 0.08, 1))])); ctx.fill()
    ctx.arc(x, y, r*0.78, 0, 2*math.pi); ctx.set_source_rgba(0.6, 0.4, 0.08, 0.6); ctx.set_line_width(max(1, r*0.06)); ctx.stroke()
    ctx.move_to(x - r*0.3, y + r*0.2); ctx.line_to(x, y - r*0.35); ctx.line_to(x + r*0.3, y + r*0.2); ctx.set_source_rgba(0.6, 0.4, 0.08, 0.7); ctx.set_line_width(max(1, r*0.08)); ctx.stroke()
    if glint > 0:
        a = 0.5 + 0.5*math.sin(glint)
        ctx.save(); ctx.translate(x + r*0.4, y - r*0.4)
        for k in range(4):
            ctx.rotate(math.pi/4); ctx.move_to(0, -r*0.5*a); ctx.line_to(r*0.06, 0); ctx.line_to(0, r*0.5*a); ctx.line_to(-r*0.06, 0); ctx.close_path()
        ctx.set_source_rgba(1, 1, 0.9, 0.9*a); ctx.fill(); ctx.restore()
    if lab: text(ctx, lab, x, y + r*0.2, r*0.7, '#5a3a08')

def balance(ctx, x, y, s, tilt=0.0, left=0, right=0, labs=None):
    """brass balance; tilt>0: left pan goes UP (left lighter). left/right = number of coins on each pan."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -110, -24, 220, 24, 8); shade(ctx, '#b8862a', -110, 110); ctx.fill()
    ctx.rectangle(-12, -330, 24, 310); shade(ctx, '#d8a83a', -12, 12); ctx.fill()
    ctx.arc(0, -340, 22, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f0c84a')); ctx.fill()
    a = 0.22*tilt
    ctx.save(); ctx.translate(0, -340); ctx.rotate(a)
    rrect(ctx, -260, -9, 520, 18, 8); shade(ctx, '#e0b040', -260, 260); ctx.fill()
    ends = [(-250, 0), (250, 0)]
    ctx.restore()
    for k, (ex, ey) in enumerate(ends):
        px = ex*math.cos(a) - ey*math.sin(a); py = -340 + ex*math.sin(a) + ey*math.cos(a)
        for dx in (-70, 70): ctx.move_to(px, py); ctx.line_to(px + dx, py + 170); ctx.set_source_rgba(0.6, 0.45, 0.15, 1); ctx.set_line_width(3); ctx.stroke()
        ellipse(ctx, px, py + 175, 95, 20); ctx.set_source(lin(ctx, px - 95, 0, px + 95, 0, [(0, '#f0c84a'), (1, '#8a6018')])); ctx.fill()
        n = left if k == 0 else right
        for j in range(n):
            cx_ = px - (min(n, 4) - 1)*18 + (j % 4)*36; cy_ = py + 160 - (j // 4)*22
            coin(ctx, cx_, cy_, 20)
        if labs: text(ctx, labs[k], px, py + 250, 44, '#ffd23f')
    ctx.restore()

# ------------------------------------------------------------------ worlds
def poses_for(b, who):
    sp = b['spk']; eat = b.get('meenu_eat')
    if who == 'A': return dict(arm_l='chin' if sp != 'A' else 'hip', arm_r='down' if sp != 'A' else 'point', expr='think' if sp != 'A' else 'smile')
    if who == 'M': return dict(arm_l='chips', arm_r='eat' if eat else 'down', expr='laugh' if (sp == 'M' and eat) else ('smile' if sp == 'M' else 'neutral'))
    return dict(expr='smile' if sp == who else 'neutral', arm_r='point' if sp == who else 'down', arm_l='hip')

ST = dict(A=(700, 1040, 0.74), M=(1230, 1040, 0.74))
def studio_world(ctx, t, b):
    rbgs.paint(ctx, 'studio')
    ftext(ctx, 'RIDDLE TIME', 980, 255, 64, '#f6f2e0', outline_=False)
    ftext(ctx, '6 HARD RIDDLES', 980, 345, 48, '#ffd23f', outline_=False)
    for k, (x, y, s) in ST.items():
        po = poses_for(b, k); po['face'] = 1 if k == 'A' else -1; po['talk'] = talk_of(b, k, t)
        human(ctx, x, y, s, ARJUN if k == 'A' else MEENU, po, t)

def market_world(ctx, t, b, signs=True):
    rbgs.paint(ctx, 'market')
    if signs:
        for x, lab, col in ((470, 'BUY 3 = ₹100', '#2a6ae8'), (820, 'SELL 2 = ₹100', '#2a9a4a')):
            sw_ = 0.03*math.sin(t*2 + x)
            ctx.save(); ctx.translate(x, 528); ctx.rotate(sw_)
            ctx.move_to(-60, 0); ctx.line_to(-60, 40); ctx.move_to(60, 0); ctx.line_to(60, 40); ctx.set_source_rgba(0.3, 0.2, 0.1, 1); ctx.set_line_width(3); ctx.stroke()
            rrect(ctx, -140, 40, 280, 80, 10); ctx.set_source_rgba(*hexc('#fff6dc')); ctx.fill(); ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(5); rrect(ctx, -140, 40, 280, 80, 10); ctx.stroke()
            text(ctx, lab, 0, 94, 38, col); ctx.restore()
    po = poses_for(b, 'R'); po['face'] = 1; po['talk'] = talk_of(b, 'R', t)
    human(ctx, 1170, 1050, 0.66, RAJU, po, t)
    if b['spk'] == 'M' or 'mk_two' in b['shots']:
        pm = poses_for(b, 'M'); pm['face'] = -1; pm['talk'] = talk_of(b, 'M', t)
        human(ctx, 1720, 1060, 0.6, MEENU, pm, t)

CH = dict(A=(1330, 1060, 0.46), M=(1480, 1062, 0.46))
def church_world(ctx, t, b, hh=3, mm=15):
    rbgs.paint(ctx, 'church')
    cx, cy, r = CLOCK; clock_face(ctx, cx, cy, r, hh, mm)
    for k, (x, y, s) in CH.items():
        po = poses_for(b, k); po['face'] = 1 if k == 'A' else -1; po['talk'] = talk_of(b, k, t)
        if k == 'M' and b['spk'] == 'M': po['arm_r'] = 'point'; po['face'] = -1
        human(ctx, x, y, s, ARJUN if k == 'A' else MEENU, po, t)

def river_world(ctx, t, b, mode='start'):
    rbgs.paint(ctx, 'river')
    bob = 6*math.sin(t*2)
    boat(ctx, 760, 930 + bob, 0.9)
    pk = poses_for(b, 'K'); pk['face'] = -1; pk['talk'] = talk_of(b, 'K', t); pk['arm_r'] = 'hip' if b['spk'] != 'K' else 'point'
    human(ctx, 800, 905 + bob, 0.5, KUTTAN, pk, t)
    ctx.move_to(950, 650 + bob); ctx.line_to(1010, 990 + bob); ctx.set_source_rgba(*hexc('#6a4a2a')); ctx.set_line_width(10); ctx.stroke()  # pole
    danger = mode in ('danger1', 'danger2')
    dog(ctx, 120, 1010, 0.62, 1, t, angry=mode == 'danger1')
    hen(ctx, 290, 990, 0.72, -1 if mode != 'danger2' else 1, t, peck=abs(math.sin(t*8)) if mode == 'danger2' else 0)
    sack(ctx, 430, 1010, 0.85)
    if mode == 'danger1':
        tagb(ctx, 210, 780, 'DOG + HEN', 1, '#ff6a5a', size=34); xmark(ctx, 210, 690, 40, 1)
    if mode == 'danger2':
        tagb(ctx, 360, 780, 'HEN + RICE', 1, '#ff6a5a', size=34); xmark(ctx, 360, 690, 40, 1)
    if mode == 'safe':
        tagb(ctx, 280, 780, 'DOG + RICE', 1, '#3fe08a', size=34); checkm(ctx, 280, 690, 40, 1)

JX = [560, 780, 1000, 1220, 1440]
def bakery_world(ctx, t, b, hl=None, reading=''):
    rbgs.paint(ctx, 'bakery')
    for k, x in enumerate(JX): jar(ctx, x, SHELF_Y, 0.95, k + 1, hl=1.0 if hl == k + 1 else 0)
    pa = poses_for(b, 'AM'); pa['face'] = -1; pa['talk'] = talk_of(b, 'AM', t)
    if b['spk'] == 'AM': pa['expr'] = 'shock'; pa['arm_r'] = 'up'
    human(ctx, 1600, 1150, 0.95, AMMINI, pa, t)
    pm = poses_for(b, 'M'); pm['face'] = 1; pm['talk'] = talk_of(b, 'M', t)
    human(ctx, 330, 1150, 0.95, MEENU, pm, t)
    paint_clip(ctx, 'bakery', 770)
    dscale(ctx, 960, 790, 1.0, reading)

def rail_world(ctx, t, b, lt_, mode='start'):
    rbgs.paint(ctx, 'rail')
    if mode == 'start': xa, xb = 520, 1400
    else:
        p = clamp(lt_/6.0); xa, xb = lerp(520, 760, p), lerp(1400, 1160, p)
    train(ctx, xa, TRACK_Y[0] + 2, 0.55, 1, '#2a5ab8', t)
    train(ctx, xb, TRACK_Y[1] + 2, 0.55, -1, '#c8382a', t)
    if mode in ('parrot', 'zigzag'):
        if mode == 'zigzag':
            pts = []; x_ = xa + 10; d = 1; y_ = 560
            for k in range(7): pts.append((x_, y_ + 20*(k % 2))); x_ = xb - 10 if d > 0 else xa + 10 + k*25; d = -d
            ctx.set_dash([18, 14]); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.set_line_width(5)
            ctx.move_to(*pts[0])
            for pp in pts[1:]: ctx.line_to(*pp)
            ctx.stroke(); ctx.set_dash([])
            ph = (lt_*0.5) % 2; px = lerp(xa + 10, xb - 10, ph if ph < 1 else 2 - ph); fc = 1 if ph < 1 else -1
        else:
            px = lerp(xa + 20, xa + 380, clamp(lt_/4.0)); fc = 1
        parrot(ctx, px, 560 - 20*math.sin(t*3), 0.75, fc, t)

def jewel_world(ctx, t, b, coins=True, scale_=True, tilt=0.0):
    rbgs.paint(ctx, 'jewel')
    pj = poses_for(b, 'J'); pj['face'] = -1; pj['talk'] = talk_of(b, 'J', t)
    human(ctx, 1420, 1120, 0.72, JOSE, pj, t)
    paint_clip(ctx, 'jewel', 762)
    if scale_: balance(ctx, 560, 770, 0.75, tilt)
    if coins:
        for k in range(9): coin(ctx, 930 + (k % 5)*62 + (k // 5)*31, 760 - (k // 5)*30 + 8, 26, glint=t*2 + k)
    pa = poses_for(b, 'A'); pa['face'] = 1; pa['talk'] = talk_of(b, 'A', t)
    human(ctx, 230, 1090, 0.74, ARJUN, pa, t)

# ------------------------------------------------------------------ screen-space cards
def card(ctx, name='card'): rbgs.paint(ctx, name)

def title_card(ctx, t, lt_):
    rbgs.paint(ctx, 'studio'); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.55); ctx.paint()
    human(ctx, 380, 1080, 0.85, ARJUN, dict(face=1, arm_l='chin', expr='smug'), t)
    human(ctx, 1560, 1080, 0.85, MEENU, dict(face=-1, arm_l='chips', arm_r='eat', expr='smile'), t)
    s = 1 + 0.03*sprog(lt_, 0, 4)
    ctx.save(); ctx.translate(W/2, 380); ctx.scale(s, s)
    ftext(ctx, 'HARD RIDDLES', 0, 0, 130, '#ffffff', alpha=prog(lt_, 0.1, 0.3))
    ftext(ctx, '#3', 0, 170, 170, '#ffd23f', alpha=prog(lt_, 0.4, 0.3)); ctx.restore()
    tagb(ctx, W/2, 760, 'ONLY 6% SOLVE ALL 6', prog(lt_, 1.0, 0.4), '#1a1a1a', bg='#ffd23f', size=54)

def q_overlay(ctx, lines, lt_):
    for k, (s, col) in enumerate(lines):
        tagb(ctx, W/2, 330 + k*105, s, prog(lt_, 0.3 + 0.35*k, 0.3), col, size=48)


def wrong_card(ctx, t, lt_, title, lines, good=None):
    card(ctx, 'card_red')
    ftext(ctx, 'WHY PEOPLE GET IT WRONG', W/2, 150, 60, '#ff8a7a')
    for k, s in enumerate(lines):
        tagb(ctx, W/2, 330 + k*130, s, prog(lt_, 0.4 + 0.8*k, 0.3), '#ffffff', size=50)
    xmark(ctx, W/2 + 700, 330, 50, prog(lt_, 1.0, 0.3))
    if good: tagb(ctx, W/2, 330 + len(lines)*130 + 40, good, prog(lt_, 0.4 + 0.8*len(lines), 0.3), '#3fe08a', size=54)









def score_card(ctx, t, lt_):
    rbgs.paint(ctx, 'studio'); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.6); ctx.paint()
    ftext(ctx, 'HOW MANY DID YOU SOLVE?', W/2, 220, 84, '#ffffff', alpha=prog(lt_, 0.1, 0.3))
    for k in range(6):
        x = W/2 - 5*120 + k*240; p = prog(lt_, 0.6 + k*0.25, 0.3)
        ctx.arc(x, 470, 80, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2a6ae8', p)); ctx.fill()
        text(ctx, str(k + 1), x, 495, 76, '#ffffff', alpha=p)
    tagb(ctx, W/2, 700, 'COMMENT YOUR SCORE: _ / 6', prog(lt_, 2.4, 0.3), '#1a1a1a', bg='#ffd23f', size=60)
    rrect(ctx, 460, 830, 1000, 150, 26); ctx.set_source_rgba(1, 1, 1, 0.95*prog(lt_, 3.0, 0.3)); ctx.fill()
    if lt_ > 3.0:
        text(ctx, 'Add a comment...', 520, 880, 34, '#9a9a9a', align='l')
        s = 'I got 6/6!'; n = int(clamp((lt_ - 3.3)/1.2)*len(s)); text(ctx, s[:n], 520, 950, 54, '#222222', align='l')

def sub_card(ctx, t, lt_):
    rbgs.paint(ctx, 'studio'); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.55); ctx.paint()
    human(ctx, 420, 1080, 0.85, ARJUN, dict(face=1, arm_r='wave', expr='smile'), t)
    human(ctx, 1500, 1080, 0.85, MEENU, dict(face=-1, arm_l='chips', arm_r='wave', expr='laugh'), t)
    ftext(ctx, 'SUBSCRIBE FOR MORE RIDDLES!', W/2, 250, 72, '#ffffff', alpha=prog(lt_, 0.1, 0.3))
    pp = 1 + 0.06*math.sin(t*7); sub = lt_ > 2.4
    ctx.save(); ctx.translate(W/2, 520); ctx.scale(pp, pp)
    rrect(ctx, -280, -80, 560, 160, 80); ctx.set_source_rgba(*hexc('#555555' if sub else '#e62117')); ctx.fill()
    text(ctx, 'SUBSCRIBED' if sub else 'SUBSCRIBE', 0, 26, 66, '#ffffff'); ctx.restore()
    p = prog(lt_, 1.6, 0.5)
    if p > 0:
        yy = lerp(800, 560, sprog(lt_, 1.6, 0.6)) + 20*prog(lt_, 2.3, 0.15)
        ctx.arc(W/2 + 150, yy, 46, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f3c39a')); ctx.fill()
    ftext(ctx, 'NEW MYSTERIES EVERY DAY', W/2, 760, 50, '#ffd23f', alpha=prog(lt_, 1.0, 0.3))

# ------------------------------------------------------------------ shot table
# ====================================================================== Hard Malayalam Riddles #3 (worlds, props, cards, shots)
import rbgs2, rbgs3
from chars import BABU, KUNJAMMA, VELU
from rbgs3 import DRAWER, POT_X, POT_Y

def poses_for2(b, who):
    if who in ('A', 'M'): return poses_for(b, who)
    sp = b['spk']
    return dict(expr='smile' if sp == who else 'neutral', arm_r='point' if sp == who else 'down', arm_l='hip')

def H_(ctx, b, t, who, spec, x, y, s, face, **kw):
    po = poses_for2(b, who); po['face'] = face; po['talk'] = talk_of(b, who, t); po.update(kw)
    human(ctx, x, y, s, spec, po, t)

# ------------------------------------------------------------------ props
def clump(ctx, x, y, s, seed):
    """water hyacinth rosette: glossy rounded leaves + a lilac flower spike."""
    rnd = random.Random(seed)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 10, 46, 12); ctx.set_source_rgba(0, 0.08, 0.05, 0.35); ctx.fill()
    for k in range(6):
        a = k*1.05 + rnd.uniform(-0.2, 0.2)
        ctx.save(); ctx.rotate(a); ctx.translate(0, -2); ctx.scale(1, 0.55)
        ctx.arc(24, 0, 22, 0, 2*math.pi); ctx.restore()
        ctx.set_source_rgba(*hexc(('#2f9a3a', '#3fb04a', '#268a32')[k % 3])); ctx.fill()
    ctx.arc(-6, -6, 10, 0, 2*math.pi); ctx.set_source_rgba(0.7, 1, 0.6, 0.35); ctx.fill()
    if rnd.random() < 0.45:
        ctx.move_to(0, 0); ctx.line_to(4, -40); ctx.set_source_rgba(*hexc('#2a7a2a')); ctx.set_line_width(4); ctx.stroke()
        for j in range(4):
            ctx.arc(4 + rnd.uniform(-6, 6), -40 - j*9, 8, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#b98ae0' if j % 2 else '#a070d0')); ctx.fill()
        ctx.arc(4, -44, 3, 0, 2*math.pi); ctx.set_source_rgba(1, 0.85, 0.2, 1); ctx.fill()
    ctx.restore()

def _water_pts():
    pts = []; rnd = random.Random(11)
    for y in range(660, 1100, 34):
        for x in range(0, 1960, 46):
            xx = x + rnd.uniform(-14, 14) + (17 if (y//34) % 2 else 0); yy = y + rnd.uniform(-8, 8)
            if xx < 560 - (1080 - yy)*1.25 + 200 and yy > 820: continue   # left bank
            if xx < 330 and yy > 760: continue
            pts.append((xx, yy))
    ox, oy = 1640, 760
    pts.sort(key=lambda p: (p[0] - ox)**2 + ((p[1] - oy)*1.7)**2 + random.Random(int(p[0]*7 + p[1])).uniform(0, 9000))
    return pts
WPTS = _water_pts()
_cov = {}
def cover_layer(f):
    f = round(clamp(f), 2)
    if f not in _cov:
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
        n = int(len(WPTS)*f)
        for k, (x, y) in enumerate(sorted(WPTS[:n], key=lambda p: p[1])):
            clump(c, x, y, 0.75 + (y - 640)/900, k)
        _cov[f] = surf
    return _cov[f]

def tablet(ctx, x, y, r, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ellipse(ctx, 3, r*0.35 + 6, r*1.05, r*0.35); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source(rad(-r*0.3, -r*0.3, r*0.1, r*1.2, [(0, (1, 1, 1, 1)), (1, (0.82, 0.85, 0.92, 1))])); ctx.fill()
    ctx.move_to(-r*0.75, 0); ctx.line_to(r*0.75, 0); ctx.set_source_rgba(0.6, 0.62, 0.7, 1); ctx.set_line_width(max(2, r*0.08)); ctx.stroke()
    ctx.restore()

def sock(ctx, x, y, s, col='black', rot=0.0, q=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    body = ('#1e1e26', '#3a3a48') if col == 'black' else ('#f4f4f0', '#c8c8d0')
    if q: body = ('#5a5a70', '#7a7a90')
    ctx.move_to(-30, -90); ctx.line_to(30, -90); ctx.line_to(30, 30); ctx.curve_to(30, 60, 50, 70, 90, 70); ctx.curve_to(120, 72, 120, 112, 90, 112)
    ctx.line_to(-10, 112); ctx.curve_to(-30, 112, -30, 90, -30, 70); ctx.close_path()
    ctx.set_source(lin(ctx, -30, 0, 90, 0, [(0, body[0]), (1, body[1])])); ctx.fill_preserve()
    ctx.set_source_rgba(0.3, 0.3, 0.35, 0.8); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(-30, -90, 60, 26); ctx.set_source_rgba(*hexc('#e2362c' if col == 'black' else '#2a6ae8')); ctx.fill()
    if q: text(ctx, '?', 20, 50, 70, '#ffffff')
    ctx.restore()

def egg(ctx, x, y, r):
    ctx.save(); ctx.translate(x, y); ctx.scale(0.8, 1)
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source(rad(-r*0.35, -r*0.4, r*0.1, r*1.1, [(0, (1, 0.98, 0.92, 1)), (1, (0.86, 0.72, 0.55, 1))])); ctx.fill()
    ctx.restore()

def coop(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-160, -200, 320, 200); ctx.set_source(lin(ctx, -160, 0, 160, 0, [(0, '#9a6234'), (1, '#6a3e1e')])); ctx.fill()
    for k in range(9): ctx.move_to(-150 + k*37, -190); ctx.line_to(-150 + k*37, -10); ctx.set_source_rgba(0.95, 0.9, 0.8, 0.55); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(-190, -190); ctx.line_to(0, -290); ctx.line_to(190, -190); ctx.close_path(); ctx.set_source_rgba(*hexc('#a8452a')); ctx.fill()
    rrect(ctx, -40, -110, 80, 110, 6); ctx.set_source_rgba(0.1, 0.05, 0.02, 0.9); ctx.fill()
    ctx.restore()

def uruli(ctx, x, y, s, num=None, glow_=0.0, bad=False, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if glow_ > 0: glow(ctx, 0, -20, 160, (1, 0.25, 0.2) if bad else (1, 0.9, 0.3), 0.6*glow_)
    ellipse(ctx, 0, 6, 110, 22); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    for sx in (-1, 1):
        ellipse(ctx, sx*112, -40, 20, 14); ctx.set_source_rgba(*hexc('#8a5a1a')); ctx.set_line_width(8); ctx.stroke()
    ctx.move_to(-105, -50); ctx.curve_to(-95, 10, 95, 10, 105, -50); ctx.close_path()
    ctx.set_source(lin(ctx, -105, 0, 105, 0, [(0, '#8a5a1a'), (0.4, '#e8b04a'), (0.6, '#f4c860'), (1, '#7a4a12')])); ctx.fill()
    ellipse(ctx, 0, -50, 105, 22); ctx.set_source_rgba(*hexc('#6a4210')); ctx.fill()
    ellipse(ctx, 0, -48, 92, 17); ctx.set_source(rad(-20, -54, 5, 95, [(0, (0.78, 0.5, 0.25, 1)), (1, (0.55, 0.32, 0.14, 1))])); ctx.fill()
    for k in range(6):
        rnd = random.Random(k); ctx.save(); ctx.translate(rnd.uniform(-60, 60), -48 + rnd.uniform(-8, 8)); ctx.rotate(rnd.uniform(0, 3))
        ctx.arc(0, 0, 7, 0.3, 3.0); ctx.set_source_rgba(0.98, 0.9, 0.7, 1); ctx.set_line_width(5); ctx.stroke(); ctx.restore()
    for k in range(3):
        ctx.set_source_rgba(1, 1, 1, 0.25); ctx.set_line_width(5)
        bx = -40 + k*40; ctx.move_to(bx, -70)
        for j in range(4): ctx.line_to(bx + 10*math.sin(t*3 + j + k), -70 - j*22)
        ctx.stroke()
    ctx.restore()
    if num is not None: marker(ctx, x, y + 70*s, num)

def kid(ctx, x, y, s, girl=True, hl=0.0, me=False):
    col = '#e8508a' if girl else '#2a6ae8'
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if hl > 0: glow(ctx, 0, -60, 110, (1, 0.9, 0.3), 0.6*hl)
    ctx.move_to(-38, 0); ctx.line_to(-30, -80); ctx.curve_to(-28, -100, 28, -100, 30, -80); ctx.line_to(38, 0); ctx.close_path()
    ctx.set_source_rgba(*hexc(col)); ctx.fill()
    if girl:
        ctx.move_to(-46, 0); ctx.line_to(-30, -60); ctx.line_to(30, -60); ctx.line_to(46, 0); ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ctx.arc(0, -125, 30, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#c98a5e')); ctx.fill()
    ctx.arc(0, -132, 31, math.pi*1.05, math.pi*1.95); ctx.set_source_rgba(*hexc('#15110e')); ctx.fill()
    if girl:
        ctx.arc(-28, -112, 13, 0, 2*math.pi); ctx.arc(28, -112, 13, 0, 2*math.pi); ctx.fill()
    for ex in (-10, 10): ctx.arc(ex, -125, 4, 0, 2*math.pi); ctx.set_source_rgba(0.1, 0.07, 0.05, 1); ctx.fill()
    ctx.restore()
    if me: tagb(ctx, x, y + 40*s, 'ME', 1, '#ffd23f', size=26)

# ------------------------------------------------------------------ worlds
def river3_world(ctx, t, f, b):
    rbgs.paint(ctx, 'river')
    bob = 6*math.sin(t*2)
    ctx.set_source_surface(cover_layer(f)); ctx.paint()
    boat(ctx, 1130, 940 + bob, 0.9)
    pk = poses_for2(b, 'K'); pk['face'] = -1; pk['talk'] = talk_of(b, 'K', t)
    if b['spk'] == 'K': pk.update(arm_r='up', expr='shock')
    human(ctx, 1170, 915 + bob, 0.5, KUTTAN, pk, t)
    ctx.move_to(1320, 660 + bob); ctx.line_to(1380, 1000 + bob); ctx.set_source_rgba(*hexc('#6a4a2a')); ctx.set_line_width(10); ctx.stroke()
    pm = poses_for2(b, 'M'); pm['face'] = 1; pm['talk'] = talk_of(b, 'M', t)
    if b['spk'] == 'M': pm.update(arm_r='point', expr='shock')
    human(ctx, 170, 1010, 0.5, MEENU, pm, t)

OF = dict(A=(470, 1040, 0.74), V=(1000, 1040, 0.72), M=(1480, 1040, 0.66))
def office_world(ctx, t, b, lt_=99.0, enter=False):
    rbgs.paint(ctx, 'studio')
    ftext(ctx, 'RIDDLE TIME', 980, 255, 64, '#f6f2e0', outline_=False)
    ftext(ctx, '6 HARD RIDDLES', 980, 345, 48, '#ffd23f', outline_=False)
    H_(ctx, b, t, 'A', ARJUN, *OF['A'], 1)
    vx = OF['V'][0] + (1 - sprog(lt_, 0, 2.2))*700 if enter else OF['V'][0]
    kw = dict(walk=0.8 if (enter and lt_ < 2.2) else 0.0)
    if b['spk'] == 'V': kw.update(arm_r='give', expr='sad')
    H_(ctx, b, t, 'V', VELU, vx, OF['V'][1], OF['V'][2], -1, **kw)
    H_(ctx, b, t, 'M', MEENU, *OF['M'], -1)

RM = dict(B=(1020, 1010, 0.66), KJ=(520, 1015, 0.6))
def room_world(ctx, t, b, dark=1.0, socks=True):
    rbgs.paint(ctx, 'room')
    if socks:
        dx, dy, dw, dh = DRAWER; rnd = random.Random(4)
        for k in range(14):
            sock(ctx, dx + 20 + rnd.uniform(0, dw - 40), dy - 20 - rnd.uniform(0, 40), 0.28, 'black' if k % 2 else 'white', rnd.uniform(-1.5, 1.5))
    pb = poses_for2(b, 'B'); pb['face'] = 1; pb['talk'] = talk_of(b, 'B', t)
    if b['spk'] == 'B': pb.update(arm_r='up', expr='shock')
    human(ctx, *RM['B'], BABU, pb, t)
    pk = poses_for2(b, 'KJ'); pk['face'] = 1; pk['talk'] = talk_of(b, 'KJ', t)
    if b['spk'] == 'KJ': pk.update(arm_r='point', expr='laugh')
    human(ctx, *RM['KJ'], KUNJAMMA, pk, t)
    if dark < 1:   # lights still on: warm bulb glow
        glow(ctx, 960, 60, 900, (1, 0.85, 0.55), 0.35*(1 - dark))
    if dark > 0:
        ctx.set_source_rgba(0.01, 0.02, 0.08, 0.42*dark); ctx.paint()

JW = dict(J=(1420, 1120, 0.72), A=(230, 1090, 0.74), M=(560, 1100, 0.64))
def jewel3_world(ctx, t, b):
    rbgs.paint(ctx, 'jewel')
    pj = poses_for2(b, 'J'); pj['face'] = -1; pj['talk'] = talk_of(b, 'J', t)
    human(ctx, *JW['J'], JOSE, pj, t)
    paint_clip(ctx, 'jewel', 762)
    for k in range(9): coin(ctx, 930 + (k % 5)*62 + (k // 5)*31, 760 - (k // 5)*30 + 8, 26, glint=t*2 + k)
    H_(ctx, b, t, 'A', ARJUN, *JW['A'], 1)
    H_(ctx, b, t, 'M', MEENU, *JW['M'], 1)

BK = dict(M=(330, 1150, 0.95), A=(700, 1160, 0.98), AM=(1600, 1150, 0.95))
def bakery3_world(ctx, t, b):
    rbgs.paint(ctx, 'bakery')
    pa = poses_for2(b, 'AM'); pa['face'] = -1; pa['talk'] = talk_of(b, 'AM', t)
    if b['spk'] == 'AM': pa.update(arm_r='point', expr='smile')
    human(ctx, *BK['AM'], AMMINI, pa, t)
    H_(ctx, b, t, 'M', MEENU, *BK['M'], 1)
    H_(ctx, b, t, 'A', ARJUN, *BK['A'], 1)
    paint_clip(ctx, 'bakery', 770)
    for k in range(12): egg(ctx, 1000 + (k % 6)*46, 800 - (k // 6)*30, 20)
    rrect(ctx, 970, 812, 300, 18, 6); ctx.set_source_rgba(*hexc('#c8a070')); ctx.fill()

def yard_world(ctx, t, b, n=5):
    rbgs.paint(ctx, 'well')
    coop(ctx, 1500, 1000, 1.0)
    xs = [300, 470, 1150, 1290, 1720, 600][:n]
    for k, x in enumerate(xs):
        hen(ctx, x, 1010 + (k % 2)*30, 0.8, 1 if k % 2 else -1, t, peck=abs(math.sin(t*5 + k)) if k % 2 else 0)
    for k in range(4): egg(ctx, 1440 + k*40, 990, 14)

KT = dict(A=(150, 1070, 0.62), M=(330, 1075, 0.55), R=(1790, 1070, 0.64))
def kitchen_world(ctx, t, b, nums=False, hl=None):
    rbgs.paint(ctx, 'kitchen')
    for k, x in enumerate(POT_X): uruli(ctx, x, POT_Y + 10, 0.8, (k + 1) if nums else None, glow_=1.0 if hl == k + 1 else 0, t=t + k)
    pr = poses_for2(b, 'R'); pr['face'] = -1; pr['talk'] = talk_of(b, 'R', t)
    if b['spk'] == 'R': pr.update(arm_r='up', expr='scared')
    human(ctx, *KT['R'], RAJU, pr, t)
    H_(ctx, b, t, 'A', ARJUN, *KT['A'], 1)
    H_(ctx, b, t, 'M', MEENU, *KT['M'], 1)

# ------------------------------------------------------------------ answer cards
def a1_3(ctx, t, lt_, which):
    card(ctx, 'card_blue')
    fr = [1/16, 1/8, 1/4, 1/2, 1]; days = [26, 27, 28, 29, 30]
    ftext(ctx, 'EVERY DAY: × 2' if which == 'a' else ('GO BACK 1 DAY: ÷ 2' if which == 'b' else 'DAY 29 = HALF'), W/2, 150, 70, '#ffd23f')
    for k in range(5):
        x = 260 + k*350; y = 520
        if which == 'a': p = prog(lt_, 0.4 + k*0.7, 0.35)
        elif which == 'b': p = 1.0 if k >= 3 else 0.35
        else: p = 1.0 if k >= 3 else 0.25
        if p <= 0: continue
        ctx.save(); ctx.translate(x, y); s_ = back(min(1, p)) if p < 1 and which == 'a' else 1; ctx.scale(s_, s_)
        rrect(ctx, -130, -110, 260, 220, 18); ctx.set_source_rgba(*hexc('#2a6aa8', min(1, p))); ctx.fill()
        ctx.save(); rrect(ctx, -130, -110, 260, 220, 18); ctx.clip()
        ctx.rectangle(-130, -110, 260*fr[k], 220); ctx.set_source_rgba(*hexc('#2fb34a', min(1, p))); ctx.fill()
        for j in range(int(12*fr[k]) + 1):
            for i in range(4): ctx.arc(-110 + j*20, -85 + i*55, 12, 0, 2*math.pi); ctx.set_source_rgba(0.2, 0.6, 0.25, min(1, p)); ctx.fill()
        ctx.restore()
        rrect(ctx, -130, -110, 260, 220, 18); ctx.set_source_rgba(1, 1, 1, 0.8*min(1, p)); ctx.set_line_width(5); ctx.stroke()
        ctx.restore()
        text(ctx, f'DAY {days[k]}', x, y + 180, 46, '#ffffff', alpha=min(1, p))
        lab = {1/16: '1/16', 1/8: '1/8', 1/4: '1/4', 1/2: 'HALF', 1: 'FULL'}[fr[k]]
        text(ctx, lab, x, y + 240, 44, '#ffd23f' if fr[k] >= 0.5 else '#cfe0ff', alpha=min(1, p))
        if k and which == 'a': text(ctx, '×2', x - 175, y + 15, 46, '#7aff8a', alpha=min(1, p))
    if which == 'b':
        q = prog(lt_, 1.0, 0.4)
        ctx.set_source_rgba(1, 0.85, 0.2, q); ctx.set_line_width(8)
        ctx.move_to(260 + 4*350, 330); ctx.curve_to(260 + 4*350 - 100, 250, 260 + 3*350 + 100, 250, 260 + 3*350, 330); ctx.stroke()
        tagb(ctx, 260 + 3.5*350, 255, '÷ 2', q, '#ffd23f', size=48)
    if which == 'c':
        tagb(ctx, W/2, 900, 'HALF ON DAY 29,  × 2,  FULL ON DAY 30', prog(lt_, 0.4, 0.3), '#ffffff', size=46)
        green_box(ctx, 520, 260, 'ANS – DAY 29', prog(lt_, 2.6, 0.35), 64)

def a2_3(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, '3 TABLETS • 1 EVERY 30 MIN', W/2, 150, 66, '#ffd23f')
    x0, x1, y = 360, 1560, 560
    ctx.move_to(x0 - 60, y); ctx.line_to(x1 + 80, y); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.set_line_width(8); ctx.stroke()
    for k, lab in enumerate(('0 MIN', '30 MIN', '60 MIN')):
        x = lerp(x0, x1, k/2)
        ctx.move_to(x, y - 30); ctx.line_to(x, y + 30); ctx.stroke()
        shown = (k == 0) or (step >= 1)
        p = (prog(lt_, 0.4, 0.4) if k == 0 and step == 0 else (prog(lt_, 0.3 + (k - 1)*2.2, 0.4) if step == 1 else 1.0)) if shown else 0
        if p > 0:
            text(ctx, lab, x, y + 100, 48, '#ffffff', alpha=min(1, p))
            tablet(ctx, x, lerp(y - 300, y - 110, sprog(p, 0, 1)), 60, k*0.4)
            tagb(ctx, x, y - 230, f'TABLET {k + 1}', min(1, p), '#7aff8a', size=36)
    if step >= 2:
        for k in range(2):
            xa, xb = lerp(x0, x1, k/2) + 20, lerp(x0, x1, (k + 1)/2) - 20
            measure(ctx, xa, xb, y + 210, '30 MIN', prog(lt_, 0.3 + k*0.9, 0.4), '#ffd23f')
        tagb(ctx, W/2, 900, '3 TABLETS = ONLY 2 GAPS', prog(lt_, 2.4, 0.3), '#ffffff', size=50)
        green_box(ctx, W/2, 1010, 'ANS – 1 HOUR', prog(lt_, 3.6, 0.35), 56)

def a3_3(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    if step == 0:
        ftext(ctx, 'ONLY 2 COLOURS', W/2, 160, 72, '#ffd23f')
        sock(ctx, 700, 520, 1.6, 'black'); sock(ctx, 1220, 520, 1.6, 'white')
        tagb(ctx, 760, 840, 'BLACK', prog(lt_, 0.5, 0.3), '#ffffff', size=50); tagb(ctx, 1280, 840, 'WHITE', prog(lt_, 1.2, 0.3), '#ffffff', size=50)
        return
    ftext(ctx, 'WORST LUCK' if step == 1 else 'SOCK 3: ANY COLOUR', W/2, 140, 70, '#ffd23f')
    xs = [520, 960, 1400]
    for k in range(2):
        p = prog(lt_, 0.4 + k*1.2, 0.35) if step == 1 else 1.0
        if p > 0:
            ctx.save(); ctx.translate(xs[k], 520); sc = back(min(1, p)); ctx.scale(sc, sc); sock(ctx, -30, -20, 1.4, 'black' if k == 0 else 'white'); ctx.restore()
            text(ctx, f'SOCK {k + 1}', xs[k], 820, 46, '#ffffff', alpha=min(1, p))
    if step == 1:
        tagb(ctx, W/2, 960, 'NO PAIR YET', prog(lt_, 3.0, 0.3), '#ff8a7a', size=56)
    else:
        col = 'black' if int(lt_/1.0) % 2 == 0 else 'white'
        sock(ctx, xs[2] - 30, 500, 1.4, col)
        text(ctx, 'SOCK 3', xs[2], 820, 46, '#ffd23f')
        j = 0 if col == 'black' else 1
        ctx.set_source_rgba(*hexc('#2ad06a')); ctx.set_line_width(8)
        ctx.move_to(xs[j], 300); ctx.curve_to(xs[j], 220, xs[2], 220, xs[2], 300); ctx.stroke()
        tagb(ctx, (xs[j] + xs[2])/2, 230, 'PAIR!', 1, '#7aff8a', size=44)
        green_box(ctx, W/2, 970, 'ANS – 3 SOCKS', prog(lt_, 3.4, 0.35), 60)

def a4_3(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    if step <= 1:
        ftext(ctx, 'NEVER COUNT YOURSELF', W/2, 150, 70, '#ffd23f')
        tagb(ctx, W/2, 330, 'A GIRL SEES:  SISTERS = BROTHERS', prog(lt_, 0.3, 0.3), '#ffb0d0', size=48)
        tagb(ctx, W/2, 460, 'GIRLS − 1 = BOYS', prog(lt_, 2.6 if step == 0 else -1, 0.3), '#ffffff', size=56)
        if step == 1:
            tagb(ctx, W/2, 640, 'A BOY SEES:  SISTERS = 2 × BROTHERS', prog(lt_, 0.3, 0.3), '#9ac0ff', size=48)
            tagb(ctx, W/2, 770, 'GIRLS = 2 × (BOYS − 1)', prog(lt_, 2.6, 0.3), '#ffffff', size=56)
        return
    ftext(ctx, '4 GIRLS + 3 BOYS', W/2, 140, 72, '#ffd23f')
    girl_view = (lt_ % 9) < 5.0 if step == 2 else True
    for k in range(7):
        g = k < 4; x = 330 + k*210
        me = (k == 0) if girl_view else (k == 4)
        kid(ctx, x, 560, 1.4, g, hl=0.0 if me else 0.6, me=me)
    if step == 2:
        if girl_view: tagb(ctx, W/2, 820, 'GIRL: 3 SISTERS, 3 BROTHERS', 1, '#ffb0d0', size=50)
        else: tagb(ctx, W/2, 820, 'BOY: 2 BROTHERS, 4 SISTERS = 2 × 2', 1, '#9ac0ff', size=50)
    else:
        green_box(ctx, W/2, 860, 'ANS – 7 CHILDREN (4 GIRLS, 3 BOYS)', prog(lt_, 0.6, 0.35), 52)

def a5_3(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    rows = [('1.5 HENS', '1.5 DAYS', '1.5 EGGS'), ('1.5 HENS', '1 DAY', '1 EGG'), ('3 HENS', '1 DAY', '2 EGGS'), ('6 HENS', '1 DAY', '4 EGGS'), ('6 HENS', '6 DAYS', '4 × 6 = 24 EGGS')]
    vis = {0: [0, 1], 1: [0, 1, 2, 3], 2: [0, 1, 2, 3, 4]}[step]
    ftext(ctx, 'CHANGE ONE THING AT A TIME', W/2, 120, 62, '#ffd23f')
    for j, r in enumerate(vis):
        new = (step == 0 and r >= 0) or (step == 1 and r >= 2) or (step == 2 and r == 4)
        base = {0: 0, 1: 2, 2: 4}[step]
        p = prog(lt_, 0.4 + (r - base)*2.6, 0.35) if new else 1.0
        if p <= 0: continue
        y = 250 + j*130; a, d_, e = r_ = rows[r]
        hi = r == 4
        tagb(ctx, 430, y, a, min(1, p), '#ffffff', size=46); tagb(ctx, 860, y, d_, min(1, p), '#9ac0ff', size=46)
        text(ctx, '=', 1090, y + 16, 56, '#ffffff', alpha=min(1, p))
        tagb(ctx, 1450, y, e, min(1, p), '#7aff8a' if hi else '#ffd23f', size=46)
    if step == 2:
        for k in range(24):
            q = prog(lt_, 2.6 + k*0.06, 0.2)
            if q > 0: egg(ctx, 470 + (k % 12)*85, 900 + (k // 12)*80, 28*min(1, q))
        green_box(ctx, 1640, 960, 'ANS – 24 EGGS', prog(lt_, 4.4, 0.35), 50)

TASTE = {'ARJUN': [2, 4, 6, 8], 'MEENU': [3, 4, 7, 8], 'RAJU': [5, 6, 7, 8]}
def taste_table(ctx, lt_, fill_p, sick=None, hl=None):
    x0, y0, dx = 440, 230, 170
    for k in range(8):
        x = x0 + k*dx
        if hl == k + 1: ctx.rectangle(x - 80, y0 - 110, 160, 720); ctx.set_source_rgba(1, 0.3, 0.25, 0.25); ctx.fill()
        uruli(ctx, x, y0 + 20, 0.62)
        marker(ctx, x, y0 + 80, k + 1)
    for j, (nm, pots) in enumerate(TASTE.items()):
        y = y0 + 220 + j*140
        tagb(ctx, 230, y, nm, 1, '#ffffff', size=40)
        for k in range(8):
            x = x0 + k*dx
            ctx.arc(x, y, 34, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.08); ctx.fill()
            if (k + 1) in pots:
                q = clamp(fill_p*3 - j - (pots.index(k + 1))*0.2)
                if q > 0: ctx.arc(x, y, 30*q, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill(); text(ctx, 'T', x, y + 12, 34, '#1a1a1a', alpha=q)
        if sick is not None:
            s_ = sick[j]; tagb(ctx, 1810, y, 'SICK' if s_ else 'OK', 1, '#ff8a7a' if s_ else '#7aff8a', size=34)

def a6_3(ctx, t, lt_, step, which):
    card(ctx, 'card_blue')
    if which == 'a':
        ftext(ctx, 'NUMBER THE POTS 1–8' if step == 0 else 'T = TASTES A SPOON', W/2, 90, 56, '#ffd23f')
        taste_table(ctx, lt_, 0 if step == 0 else clamp(lt_/9.0))
    elif which == 'b':
        ftext(ctx, 'EVERY POT = A DIFFERENT GROUP' if step == 0 else 'MORNING: WHO IS SICK?', W/2, 90, 56, '#ffd23f')
        if step == 0:
            taste_table(ctx, lt_, 1.0, hl=1 if lt_ < 3 else None)
            tagb(ctx, 440, 130 + 690, 'NOBODY', prog(lt_, 0.5, 0.3), '#ffffff', size=30)
        else:
            sk = (False, True, True) if lt_ > 3.0 else None
            taste_table(ctx, lt_, 1.0, sick=sk, hl=7 if lt_ > 5.0 else None)
    else:
        ftext(ctx, '3 TASTERS: SICK OR OK', W/2, 120, 62, '#ffd23f')
        tagb(ctx, W/2, 300, '2 × 2 × 2 = 8 POSSIBLE RESULTS', prog(lt_, 0.4, 0.3), '#ffffff', size=54)
        for k in range(8):
            x = 260 + k*200; p = prog(lt_, 1.0 + k*0.25, 0.3)
            if p <= 0: continue
            uruli(ctx, x, 560, 0.55, k + 1)
            bits = [(k >> i) & 1 for i in range(3)]
            for i, bt in enumerate(bits):
                ctx.arc(x, 720 + i*58, 22, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e2362c' if bt else '#2fb34a', p)); ctx.fill()
                text(ctx, 'AMR'[i], x, 731 + i*58, 26, '#ffffff', alpha=p)
        green_box(ctx, W/2, 1000, 'ANS – 3 TASTERS', prog(lt_, 3.8, 0.35), 54)

def red(ctx):
    card(ctx, 'card_red'); ftext(ctx, 'WHY PEOPLE GET IT WRONG', W/2, 150, 60, '#ff8a7a')

# ------------------------------------------------------------------ shot table
def cov_for(b, name, lt_):
    f = b.get('cover', 1.0)
    if name == 'hy_small': return 0.006
    if name in ('hy_grow', 'hy_grow2'):
        a = 0.006 if name == 'hy_grow' else 0.12
        return a*(2 ** (sprog(lt_, 0, 3.0)*(4 if name == 'hy_grow' else 1.5)))
    return f

def shot(name, b, t, lt_, dur):
    st = b.get('step', 0)
    fA = face_cam(ARJUN, *ST['A']); fM = face_cam(MEENU, *ST['M'])
    if name == 'title': return (lambda c: title_card(c, t, lt_)), None
    if name.startswith('st_'):
        cams = {'st_wide': [(960, 540, 1.0), (960, 560, 1.15)], 'st_two': [(960, 640, 1.35)], 'st_arjun': [fA, (700, 640, 1.6)], 'st_meenu': [fM, (1230, 660, 1.6)],
                'st_board': [(980, 300, 2.0), (960, 540, 1.0)]}[name]
        return (lambda c: studio_world(c, t, b)), cams
    # R1 hyacinth
    if name.startswith('hy_') or name == 'q1':
        f = cov_for(b, name, lt_)
        cams = {'hy_wide': [(960, 540, 1.0)], 'hy_pan': [(700, 600, 1.45), (1300, 700, 1.4)], 'hy_kuttan': [face_cam(KUTTAN, 1170, 915, 0.5, z=3.0), (1170, 800, 2.0)],
                'hy_small': [(1650, 770, 3.2)], 'hy_grow': [(1600, 790, 2.4), (1450, 780, 1.8)], 'hy_grow2': [(1100, 820, 1.3)], 'hy_boat': [(1180, 860, 1.7)],
                'hy_full': [(1100, 820, 1.25), (960, 600, 1.0)], 'hy_meenu': [face_cam(MEENU, 170, 1010, 0.5, z=3.0), (360, 860, 1.8)], 'q1': [(960, 540, 1.0)]}[name]
        def d(c):
            river3_world(c, t, f, b)
            if name == 'hy_small': tagb(c, 1650, 700, 'DAY 1', 1, '#ffd23f', size=26)
            if name in ('hy_grow', 'hy_grow2'): tagb(c, 1600 if name == 'hy_grow' else 1100, 640 if name == 'hy_grow' else 560, 'DOUBLES EVERY DAY', 1, '#7aff8a', size=30 if name == 'hy_grow' else 42)
            if name == 'hy_full': tagb(c, 1100, 600, 'DAY 30: FULL', 1, '#ffd23f', size=44)
        if name == 'q1':
            return (lambda c: (river3_world(c, t, 1.0, b), c.set_source_rgba(0, 0, 0, 0.55), c.paint(), q_overlay(c, [('DOUBLES EVERY DAY', '#7aff8a'), ('DAY 30: CANAL FULLY COVERED', '#ffffff'), ('WHICH DAY WAS IT HALF COVERED?', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        return d, cams
    if name in ('a1a', 'a1b', 'a1c'): return (lambda c: a1_3(c, t, lt_, name[-1])), None
    if name == 'wrong1':
        def d(c):
            red(c)
            tagb(c, W/2, 330, '"HALF OF 30 DAYS = DAY 15"', prog(lt_, 0.4, 0.3), '#ffffff', size=54); xmark(c, 1500, 330, 46, prog(lt_, 1.2, 0.3))
            tagb(c, W/2, 520, 'IT DOUBLES – IT DOES NOT ADD', prog(lt_, 2.0, 0.3), '#3fe08a', size=52)
            tagb(c, W/2, 680, 'DAY 15 IS A TINY PATCH!', prog(lt_, 3.4, 0.3), '#3fe08a', size=52)
        return d, None
    # R2 tablets
    if name.startswith('of_') or name == 'q2':
        if name in ('of_tabs', 'of_rule'):
            def d(c):
                card(c, 'card_blue')
                if name == 'of_tabs':
                    for k in range(3): tablet(c, 640 + k*320, 520, 110, k*0.5)
                    tagb(c, W/2, 820, '3 TABLETS', prog(lt_, 0.3, 0.3), '#ffd23f', size=60)
                else:
                    clock_face(c, 620, 540, 300, 12, 30, arc=0)
                    tagb(c, 1350, 460, '1 TABLET', prog(lt_, 0.3, 0.3), '#ffffff', size=56)
                    tagb(c, 1350, 620, 'EVERY 30 MIN', prog(lt_, 1.0, 0.3), '#ffd23f', size=60)
            return d, None
        fV = face_cam(VELU, *OF['V'])
        cams = {'of_wide': [(960, 540, 1.0)], 'of_enter': [(1100, 620, 1.3)], 'of_velu': [fV, (1000, 640, 1.6)], 'of_two': [(760, 640, 1.4)],
                'of_meenu': [face_cam(MEENU, *OF['M']), (1440, 680, 1.7)], 'of_arjun': [face_cam(ARJUN, *OF['A']), (500, 660, 1.6)], 'q2': [(960, 540, 1.0)]}[name]
        if name == 'q2':
            return (lambda c: (office_world(c, t, b), c.set_source_rgba(0, 0, 0, 0.55), c.paint(), q_overlay(c, [('3 TABLETS', '#ffffff'), ('1 TABLET EVERY 30 MINUTES', '#7ab8ff'), ('HOW LONG FOR ALL 3?', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        def d(c):
            office_world(c, t, b, lt_, enter=(name == 'of_enter'))
            if name == 'of_meenu': tagb(c, 1480, 300, '1.5 HOURS?', 1, '#ff8a7a', size=40)
        return d, cams
    if name == 'a2': return (lambda c: a2_3(c, t, lt_, st)), None
    if name == 'wrong2':
        def d(c):
            red(c)
            tagb(c, W/2, 330, '"3 × 30 = 90 MIN"', prog(lt_, 0.4, 0.3), '#ffffff', size=58); xmark(c, 1350, 330, 46, prog(lt_, 1.2, 0.3))
            for k in range(3): tablet(c, 700 + k*260, 560, 70, k*0.4)
            tagb(c, W/2, 760, 'TABLET 1 IS TAKEN AT 0 MIN', prog(lt_, 2.4, 0.3), '#3fe08a', size=52)
        return d, None
    # R3 socks
    if name.startswith('rm_') or name == 'q3':
        if name == 'rm_socks':
            def d(c):
                card(c, 'card_blue'); rnd = random.Random(2)
                for k in range(20): sock(c, 360 + (k % 10)*130 + rnd.uniform(-20, 20), 380 + (k // 10)*260 + rnd.uniform(-30, 30), 0.85, 'black' if (k*7) % 20 < 10 else 'white', rnd.uniform(-0.6, 0.6))
                tagb(c, 640, 960, '10 BLACK', prog(lt_, 0.4, 0.3), '#ffffff', size=50); tagb(c, 1280, 960, '10 WHITE', prog(lt_, 1.0, 0.3), '#ffffff', size=50)
            return d, None
        dxx, dyy, dw, dh = DRAWER
        cams = {'rm_lit': [(960, 540, 1.0)], 'rm_wide': [(960, 540, 1.0), (900, 560, 1.15)], 'rm_babu': [face_cam(BABU, *RM['B']), (1020, 700, 1.6)], 'rm_two': [(780, 640, 1.35)],
                'rm_drawer': [(dxx + dw/2, dyy - 20, 2.6), (dxx + dw/2, dyy, 2.0)], 'rm_dark': [(960, 540, 1.05)], 'rm_kj': [face_cam(KUNJAMMA, *RM['KJ']), (520, 700, 1.6)], 'q3': [(960, 540, 1.0)]}[name]
        dk_ = {'rm_lit': 1.0 if lt_ > 1.2 else 0.0, 'rm_dark': 1.8}.get(name, 1.0)
        if name == 'q3':
            return (lambda c: (room_world(c, t, b), c.set_source_rgba(0, 0, 0, 0.55), c.paint(), q_overlay(c, [('10 BLACK + 10 WHITE SOCKS', '#ffffff'), ('PITCH DARK – NO COLOURS', '#ff8a7a'), ('FEWEST SOCKS FOR A SURE PAIR?', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        def d(c):
            room_world(c, t, b, dark=min(1.0, dk_))
            if dk_ > 1: c.set_source_rgba(0, 0, 0.03, 0.5); c.paint(); text(c, '?', 1420, 560, 160, '#ffd23f', alpha=0.8)
            if name == 'rm_lit' and lt_ > 1.2: tagb(c, 960, 200, 'POWER CUT!', prog(lt_, 1.2, 0.25), '#ffd23f', size=46)
            if name == 'rm_drawer': tagb(c, dxx + dw/2, dyy - 150, 'BLACK + WHITE MIXED', 1, '#ffffff', size=26)
        return d, cams
    if name == 'a3': return (lambda c: a3_3(c, t, lt_, st)), None
    if name == 'wrong3':
        def d(c):
            red(c)
            tagb(c, W/2, 330, '"11 SOCKS"', prog(lt_, 0.4, 0.3), '#ffffff', size=58); xmark(c, 1220, 330, 46, prog(lt_, 1.2, 0.3))
            tagb(c, W/2, 520, 'A BLACK PAIR FOR SURE: 10 WHITE + 2 BLACK = 12', prog(lt_, 2.4, 0.3), '#ffffff', size=44)
            tagb(c, W/2, 680, 'ANY MATCHING PAIR: 3 IS ENOUGH', prog(lt_, 5.0, 0.3), '#3fe08a', size=52)
        return d, None
    # R4 Jose
    if name.startswith('jw_') or name == 'q4':
        if name in ('jw_girl', 'jw_boy'):
            def d(c):
                card(c, 'card_blue'); g = name == 'jw_girl'
                kid(c, W/2, 640, 2.0, g, hl=1.0, me=True)
                kid(c, 500, 640, 1.4, True); text(c, '?', 500, 420, 90, '#ffb0d0')
                kid(c, 1420, 640, 1.4, False); text(c, '?', 1420, 420, 90, '#9ac0ff')
                lab = 'EACH DAUGHTER: SISTERS = BROTHERS' if g else 'EACH SON: SISTERS = 2 × BROTHERS'
                tagb(c, W/2, 860, lab, prog(lt_, 0.4, 0.3), '#ffd23f', size=50)
                text(c, 'SISTERS', 500, 760, 40, '#ffb0d0'); text(c, 'BROTHERS', 1420, 760, 40, '#9ac0ff')
            return d, None
        fJ = face_cam(JOSE, *JW['J'])
        cams = {'jw_wide': [(960, 540, 1.0)], 'jw_pan': [(700, 520, 1.4), (1300, 560, 1.4)], 'jw_jose': [fJ, (1420, 700, 1.6)], 'jw_meenu': [face_cam(MEENU, *JW['M']), (560, 720, 1.7)],
                'jw_two': [(900, 640, 1.3)], 'q4': [(960, 540, 1.0)]}[name]
        if name == 'q4':
            return (lambda c: (jewel3_world(c, t, b), c.set_source_rgba(0, 0, 0, 0.55), c.paint(), q_overlay(c, [('EACH GIRL: SISTERS = BROTHERS', '#ffb0d0'), ('EACH BOY: SISTERS = 2 × BROTHERS', '#9ac0ff'), ('HOW MANY GIRLS AND BOYS?', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        return (lambda c: jewel3_world(c, t, b)), cams
    if name == 'a4': return (lambda c: a4_3(c, t, lt_, st)), None
    if name == 'wrong4':
        def d(c):
            red(c)
            tagb(c, W/2, 330, '"SAME NUMBER OF GIRLS AND BOYS"', prog(lt_, 0.4, 0.3), '#ffffff', size=52); xmark(c, 1600, 330, 46, prog(lt_, 1.2, 0.3))
            for k in range(7): kid(c, 480 + k*160, 640, 1.0, k < 4, me=(k == 0))
            tagb(c, W/2, 820, 'SHE DOES NOT COUNT HERSELF!', prog(lt_, 2.0, 0.3), '#3fe08a', size=52)
        return d, None
    # R5 hens
    if name.startswith('bk_') or name == 'q5':
        if name == 'bk_six':
            def d(c):
                card(c, 'card_blue')
                for k in range(6): hen(c, 330 + k*250, 600, 1.1, 1, t, peck=abs(math.sin(t*4 + k)) if k % 2 else 0)
                tagb(c, W/2, 230, 'NEXT WEEK: 6 HENS', prog(lt_, 0.3, 0.3), '#ffd23f', size=56)
                tagb(c, W/2, 820, '6 DAYS OF CAKES', prog(lt_, 1.2, 0.3), '#ffffff', size=52)
            return d, None
        if name in ('bk_yard', 'bk_hens'):
            cams = {'bk_yard': [(960, 540, 1.0), (1300, 760, 1.6)], 'bk_hens': [(1250, 860, 2.0), (450, 860, 2.0)]}[name]
            def d(c):
                yard_world(c, t, b)
                if name == 'bk_hens': tagb(c, 1250, 680, '1.5 HENS • 1.5 DAYS • 1.5 EGGS', 1, '#ffd23f', size=30)
            return d, cams
        cams = {'bk_wide': [(960, 540, 1.0)], 'bk_ammini': [face_cam(AMMINI, *BK['AM'], z=2.2), (1500, 600, 1.6)], 'bk_meenu': [face_cam(MEENU, *BK['M'], z=2.2), (420, 600, 1.6)],
                'bk_two': [(640, 560, 1.3)], 'bk_arjun': [face_cam(ARJUN, *BK['A'], z=2.2), (700, 600, 1.6)], 'q5': [(960, 540, 1.0)]}[name]
        if name == 'q5':
            return (lambda c: (yard_world(c, t, b), c.set_source_rgba(0, 0, 0, 0.55), c.paint(), q_overlay(c, [('1.5 HENS LAY 1.5 EGGS IN 1.5 DAYS', '#ffffff'), ('ALL HENS LAY AT THE SAME RATE', '#7ab8ff'), ('6 HENS IN 6 DAYS = ? EGGS', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        return (lambda c: bakery3_world(c, t, b)), cams
    if name == 'a5': return (lambda c: a5_3(c, t, lt_, st)), None
    if name == 'wrong5':
        def d(c):
            red(c)
            tagb(c, W/2, 330, '"6"  or  "36"', prog(lt_, 0.4, 0.3), '#ffffff', size=60); xmark(c, 1250, 330, 46, prog(lt_, 1.2, 0.3))
            tagb(c, W/2, 520, '1 HEN LAYS 2 EGGS IN 3 DAYS', prog(lt_, 2.4, 0.3), '#3fe08a', size=50)
            tagb(c, W/2, 680, '6 HENS × 6 DAYS × 2/3 = 24', prog(lt_, 4.2, 0.3), '#3fe08a', size=50)
        return d, None
    # R6 payasam
    if name.startswith('kt_') or name == 'q6':
        if name == 'kt_moon':
            def d(c):
                card(c, 'card_blue'); clock_face(c, 560, 540, 270, 7, 0, arc=0)
                c.arc(1420, 330, 90, 0, 2*math.pi); c.set_source_rgba(*hexc('#f4f0d8')); c.fill()
                tagb(c, 1350, 560, 'BAD PAYASAM = STOMACH ACHE', prog(lt_, 0.3, 0.3), '#ffffff', size=42)
                tagb(c, 1350, 700, 'ONLY NEXT MORNING', prog(lt_, 1.4, 0.3), '#ff8a7a', size=52)
                tagb(c, 1350, 840, 'ONLY 1 NIGHT TO TEST', prog(lt_, 3.0, 0.3), '#ffd23f', size=50)
            return d, None
        cams = {'kt_wide': [(960, 540, 1.0)], 'kt_pan': [(500, 720, 1.6), (1400, 720, 1.6)], 'kt_pots': [(960, 760, 1.5), (700, 800, 2.0)], 'kt_pots2': [(1300, 800, 2.0)],
                'kt_raju': [face_cam(RAJU, *KT['R'], z=2.8), (1700, 760, 1.8)], 'kt_two': [(960, 620, 1.15)], 'kt_arjun': [face_cam(ARJUN, *KT['A'], z=2.8), (300, 760, 1.8)],
                'kt_meenu': [face_cam(MEENU, *KT['M'], z=2.8), (400, 780, 1.8)], 'q6': [(960, 540, 1.0)]}[name]
        if name == 'q6':
            return (lambda c: (kitchen_world(c, t, b), c.set_source_rgba(0, 0, 0, 0.55), c.paint(), q_overlay(c, [('8 POTS • 1 IS SPOILED', '#ffffff'), ('ACHE ONLY NEXT MORNING • 1 NIGHT', '#ff8a7a'), ('FEWEST TASTERS TO FIND IT?', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        def d(c):
            kitchen_world(c, t, b)
            if name in ('kt_pots', 'kt_pots2'): tagb(c, 960, 560, '8 POTS – 1 IS SPOILED', 1, '#ff8a7a', size=34)
        return d, cams
    if name in ('a6a', 'a6b', 'a6c'): return (lambda c: a6_3(c, t, lt_, st, name[-1])), None
    if name == 'wrong6':
        def d(c):
            red(c)
            tagb(c, W/2, 330, '"7 TASTERS"', prog(lt_, 0.4, 0.3), '#ffffff', size=58); xmark(c, 1250, 330, 46, prog(lt_, 1.2, 0.3))
            tagb(c, W/2, 520, '2 TASTERS: 2 × 2 = 4 RESULTS  < 8', prog(lt_, 0.3, 0.3), '#ff8a7a', size=50)
            tagb(c, W/2, 680, '3 TASTERS: 2 × 2 × 2 = 8 RESULTS', prog(lt_, 2.6, 0.3), '#3fe08a', size=50)
        return d, None
    if name == 'score': return (lambda c: score_card(c, t, lt_)), None
    if name == 'sub': return (lambda c: sub_card(c, t, lt_)), None
    raise KeyError(name)




# ------------------------------------------------------------------ overlays
BADGE = {'r1': 'RIDDLE 1/6', 'r2': 'RIDDLE 2/6', 'r3': 'RIDDLE 3/6', 'r4': 'RIDDLE 4/6', 'r5': 'RIDDLE 5/6', 'r6': 'RIDDLE 6/6'}
def overlays(ctx, t, b):
    sec = b['sec']
    if sec in BADGE:
        q = prog(t, SEC_START[sec] + 0.3, 0.4)
        lab = BADGE[sec]; w = text_w(ctx, lab, 30) + 50
        rrect(ctx, 40, 40, w, 58, 14); ctx.set_source_rgba(0.03, 0.06, 0.18, 0.82*q); ctx.fill()
        rrect(ctx, 40, 40, 10, 58, 4); ctx.set_source_rgba(*hexc('#ffd23f', q)); ctx.fill()
        text(ctx, lab, 40 + w/2 + 5, 80, 30, '#ffffff', alpha=q)
        if b.get('badge') and t < b['t0'] + 2.6:
            # big riddle number intro
            p = prog(t, b['t0'] - 0.05, 0.35)*(1 - prog(t, b['t0'] + 2.1, 0.4))
            ctx.save(); ctx.translate(W/2, 170); ctx.scale(back(min(1, p)) if p > 0 else 0.001, back(min(1, p)) if p > 0 else 0.001)
            ww = text_w(ctx, 'RIDDLE ' + sec[1], 76) + 90
            rrect(ctx, -ww/2, -62, ww, 124, 24); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.88*p); ctx.fill()
            text(ctx, 'RIDDLE ' + sec[1], 0, 26, 76, '#ffd23f', alpha=p); ctx.restore()
    if b.get('card') and t >= b['t0']:
        q = prog(t, b['t0'] + 0.1, 0.35)
        lab = b['card']; w = text_w(ctx, lab, 54) + 80
        ctx.save(); ctx.translate(W/2, 120); ctx.scale(back(q), back(q))
        rrect(ctx, -w/2, -52, w, 104, 22); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.9); ctx.fill()
        text(ctx, lab, 0, 20, 54, '#ffd23f'); ctx.restore()
    if b.get('timer') and t >= b['tt0'] - 0.25:
        p = clamp((t - b['tt0'])/(b['tt1'] - b['tt0']))
        ctx.rectangle(0, 0, W, 18); ctx.set_source_rgba(0, 0, 0, 0.6); ctx.fill()
        ctx.rectangle(0, 0, W*p, 18); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
        q = prog(t, b['tt0'] - 0.25, 0.3)
        ctx.save(); ctx.translate(W/2, H - 110); ctx.scale(back(q), back(q))
        rrect(ctx, -360, -48, 720, 96, 48); ctx.set_source_rgba(0.9, 0.12, 0.1, 0.92); ctx.fill()
        for dx in (-300, -278): ctx.rectangle(dx, -20, 12, 40); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        text(ctx, 'PAUSE THE VIDEO AND THINK', 22, 15, 38, '#ffffff'); ctx.restore()
    if b.get('ans') and not b.get('inbox'):
        q = prog(t, b['t0'] + b['d']*0.45, 0.35)
        if q > 0:
            lab = b['ans']; w = text_w(ctx, lab, 52) + 90
            ctx.save(); ctx.translate(W/2, H - 120); ctx.scale(back(q), back(q))
            rrect(ctx, -w/2, -52, w, 104, 22); ctx.set_source_rgba(0.04, 0.24, 0.12, 0.92); ctx.fill()
            ctx.set_source_rgba(*hexc('#2ad06a')); ctx.set_line_width(7); rrect(ctx, -w/2, -52, w, 104, 22); ctx.stroke()
            text(ctx, lab, 0, 18, 52, '#ffffff'); ctx.restore()

# ------------------------------------------------------------------ frame draw
def beat_at(t):
    i = 0
    for j, b in enumerate(B):
        if t >= b['t0'] - 0.05: i = j
    return i

def plan(b):
    s0 = b['t0'] - (0.05 if b is not B[0] else b['t0']); s1 = b['end']
    n = len(b['shots']); seg = (s1 - s0)/n; out = []
    for k, nm in enumerate(b['shots']):
        a = s0 + k*seg
        out.append((nm, a, a + seg, max(1, int(seg/2.0))))
    return out

def draw_frame(ctx, t, bi=None):
    i = beat_at(t) if bi is None else bi
    b = B[i]; pl = plan(b)
    for (nm, a, z, nsub) in pl:
        if a <= t < z or (nm, a, z, nsub) == pl[-1]: break
    lt_ = t - a; dur = z - a
    sd = dur/nsub; k = min(nsub - 1, int(lt_/sd)); slt = lt_ - k*sd
    # answer cards keep beat-relative time across a beat (no reset at sub-shots)
    fn, cams = shot(nm, b, t, t - b['t0'] if nm.startswith(('a1', 'a2', 'a3', 'a4', 'a5', 'a6', 'q', 'wrong', 'score', 'sub', 'title')) else lt_, dur)
    ctx.save()
    if cams:
        c = cams[k % len(cams)]
        p = clamp(slt/sd)
        drift = ((-1)**(k + i))*14
        cx, cy, z_ = kb(c, p, (drift, 0, 0.05))
        cam(ctx, cx, cy, z_)
    else:
        s = 1 + 0.03*clamp(lt_/max(dur, 0.1)); ctx.translate(W/2, H/2); ctx.scale(s, s); ctx.translate(-W/2, -H/2)
    fn(ctx)
    ctx.restore()
    overlays(ctx, t, b)

def frame(ctx, t):
    i = beat_at(t); b = B[i]
    draw_frame(ctx, t, i)
    if i > 0 and B[i-1]['sec'] != b['sec'] and t < b['t0'] + 0.45 and t >= b['t0'] - 0.05:
        a = 1 - clamp((t - b['t0'] + 0.05)/0.5)
        ctx.push_group(); draw_frame(ctx, min(t, B[i-1]['end'] - 0.01), i - 1); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, H/2, 600, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0, 0, 0.28))])); ctx.fill()
    if t < 0.6: ctx.set_source_rgba(0, 0, 0, 1 - t/0.6); ctx.paint()
    if t > TOTAL - 0.8: ctx.set_source_rgba(0, 0, 0, clamp((t - (TOTAL - 0.8))/0.8)); ctx.paint()

# ------------------------------------------------------------------ audio
def sting():
    out = np.zeros(int(2.2*SR))
    for f in (146.8, 174.6, 220.0, 293.7): A.add(out, A.pluck(f, 2.0, dec=1.2)*0.5, 0)
    A.add(out, A.bell(587.3, 1.8, 2.0)*0.3, int(0.05*SR))
    return out
def softtick():
    n = int(0.05*SR); tt = np.arange(n)/SR; return np.sin(2*np.pi*1500*tt)*np.exp(-tt*90)*0.35

def mystery_bed(dur):
    n = int(dur*SR); y = np.zeros(n)
    prog_ = [(50, [62, 65, 69]), (46, [62, 65, 70]), (48, [60, 64, 67]), (45, [61, 64, 69])]
    pat = [0, 2, 1, 2, 0, 2, 1, 2]
    step = 0.45; k = 0
    while k*step < dur:
        bar = (k // 16) % 4; root, ch = prog_[bar]
        m = ch[pat[k % 8] % 3] + (12 if k % 16 in (6, 14) else 0)
        A.add(y, A.pluck(A.mtof(m), 0.6, dec=7, bright=0.6)*(0.45 if k % 2 else 0.6), int(k*step*SR))
        if k % 8 == 0: A.add(y, A.bass(A.mtof(root - 12), 3.0)*0.55, int(k*step*SR))
        if k % 16 == 0: A.add(y, A.bell(A.mtof(ch[2] + 12), 3.0, 1.2)*0.12, int((k*step + 0.21)*SR))
        k += 1
    blk = 16*step*4
    for j in range(int(dur/blk) + 1):
        for bi_, (root, ch) in enumerate(prog_):
            st = j*blk + bi_*16*step
            if st >= dur: break
            A.add(y, A.pad([A.mtof(c - 12) for c in ch], 16*step + 0.6)*0.18, int(st*SR))
    return y

def build_audio(path):
    n = int((TOTAL + 1)*SR); v = np.zeros(n); fx = np.zeros(n)
    for b in B:
        y, sr = sf.read(b['wav']); y = y if y.ndim == 1 else y.mean(1); A.add(v, y, int(b['t0']*SR))
    for i, b in enumerate(B):
        if i and B[i-1]['sec'] != b['sec']: A.add(fx, sfx2('whoosh')*0.45, int((b['t0'] - 0.25)*SR))
        for (nm, a, z, nsub) in plan(b):
            if a > b['t0'] + 0.3: A.add(fx, sfx2('whoosh')*0.12, int((a - 0.1)*SR))
        if b.get('sfx') == 'sting': A.add(fx, sting()*0.6, int((b['t0'] + 0.05)*SR))
        if b.get('timer'):
            tt = b['tt0']
            while tt < b['tt1']: A.add(fx, softtick(), int(tt*SR)); tt += 0.5
            A.add(fx, sfx2('right')*0.25, int(b['tt1']*SR))
        if b.get('ans'): A.add(fx, sting()*0.35, int((b['t0'] + b['d']*0.45)*SR))
    bed = mystery_bed(TOTAL + 1); bed = bed/np.abs(bed).max()
    env = np.convolve(np.abs(v), np.ones(int(0.25*SR))/int(0.25*SR), mode='same'); duck = 1 - 0.6*np.clip(env/0.04, 0, 1)
    tim = np.ones(n)
    for b in B:
        if b.get('timer'): tim[int(b['tt0']*SR):int(b['tt1']*SR)] = 0.55
    mix_ = (v*1.0 + bed[:n]*0.16*duck*tim + fx*0.8)[:int(TOTAL*SR)]
    tmp = path + '.tmp.wav'; sf.write(tmp, mix_.astype(np.float32), SR)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '44100', path], check=True); os.remove(tmp)

def meta():
    ch = []
    for sid, lab in SECTIONS:
        s = SEC_START[sid]; ch.append(('%02d:%02d' % (int(s)//60, int(s) % 60), lab))
    return dict(total=TOTAL, chapters=ch)

def render_part(part, nparts):
    fps = 30; nf = int(TOTAL*fps); a = nf*part//nparts; z = nf*(part + 1)//nparts
    out = f'{OUT}/part{part}.mp4'
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-',
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    import time; t0 = time.time()
    for fi in range(a, z):
        ctx.save(); ctx.set_source_rgb(0, 0, 0); ctx.paint(); frame(ctx, fi/fps); ctx.restore(); surf.flush(); p.stdin.write(surf.get_data())
        if (fi - a) % 300 == 0: print(part, fi - a, z - a, round(time.time() - t0), flush=True)
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    mode = sys.argv[1]
    print('TOTAL', round(TOTAL, 1))
    if mode == 'stills':
        ts = [float(x) for x in sys.argv[2:]] if len(sys.argv) > 2 else [b['t0'] + 0.8 for b in B]
        os.makedirs(f'{OUT}/st', exist_ok=True)
        for j, tt in enumerate(ts):
            surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); frame(ctx, tt)
            small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 640, 360); c2 = cairo.Context(small); c2.scale(1/3, 1/3); c2.set_source_surface(surf); c2.paint()
            small.write_to_png(f'{OUT}/st/s{j:03d}.png')
    elif mode == 'audio':
        build_audio(f'{OUT}/{NAME}.wav'); json.dump(meta(), open(f'{OUT}/meta.json', 'w'), indent=1); print(meta())
    elif mode == 'video':
        render_part(int(sys.argv[2]), int(sys.argv[3]))
    elif mode == 'final':
        n = int(sys.argv[2])
        open(f'{OUT}/list.txt', 'w').write(''.join(f"file 'part{k}.mp4'\n" for k in range(n)))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/list.txt', '-i', f'{OUT}/{NAME}.wav',
                        '-c:v', 'libx264', '-preset', 'medium', '-b:v', '1000k', '-maxrate', '1600k', '-bufsize', '3200k', '-pix_fmt', 'yuv420p',
                        '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', f'{OUT}/{NAME}.mp4'], check=True)
