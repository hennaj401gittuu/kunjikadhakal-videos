"""Hard Malayalam Riddles #5 renderer (rv4 generic head + mid5 + rv4 tail; Malayalam on-screen text) (from riddles3/rv3.py) (copied from riddles2/rv2.py) (built from riddles/rv.py + riddles2/rv2_new.py) (16:9 long video, 1920x1080). Hosts: Detective Arjun + Meenu (detective/chars.py).
Riddles: coconut profit (30), clock 3:15 (7.5 deg), boat crossing (7 trips), heavy laddoo jar (jar 4), trains + parrot (120 km), fake coin (2 weighings).
python3 rv.py stills | audio | video <part> <nparts> | final <nparts>"""
import sys, os, math, json, random, subprocess
import numpy as np, soundfile as sf, cairo
sys.path.insert(0, '/home/claude/detective'); sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/ml'); sys.path.insert(0, '/home/claude'); sys.path.insert(0, '/home/claude/riddles'); sys.path.insert(0, '/home/claude/riddles2'); sys.path.insert(0, '/home/claude/riddles3'); sys.path.insert(0, '/home/claude/riddles4'); sys.path.insert(0, '/home/claude/riddles5')
import mlpatch   # Malayalam on-screen text (Manjari via mltext)
from chars import human, geo, ARJUN, MEENU, RAJU, KUTTAN, AMMINI, JOSE, hexc, mix, lt, dk, shade, vshade, ellipse, rrect, outline
import rbgs
from rbgs import coconut, CLOCK, TRACK_Y, SHELF_Y, W, H
from bgs import lin, rad, glow
from wd import text, text_w
from pz import voice, wav_dur, clamp, prog, sprog, back, lerp, sfx2
import audio as A
from script5 import B, SPK, SECTIONS
SR = 44100
OUT = '/home/claude/riddles5/out'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Hard_Malayalam_Riddles_5_YouTube'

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
    ftext(ctx, '#4', 0, 170, 170, '#ffd23f', alpha=prog(lt_, 0.4, 0.3)); ctx.restore()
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
# ====================================================================== Hard Malayalam Riddles #5 (worlds, props, cards, shots) — ALL on-screen text Malayalam
import rbgs2, rbgs3
from chars import BABU, KUNJAMMA, VELU, SHIBU, ANU, THOMAS, LATHA, SAJEEV, VINOD, FAIZAL
from rbgs3 import POT_Y, POT_X
import mlpatch

def ftext(ctx, s, x, y, size, col='#ffffff', alpha=1.0, outline_=True, align='c', maxw=1800):
    """outlined Malayalam text (Manjari via mltext); y = baseline"""
    w = text_w(ctx, s, size)
    if w > maxw: size *= maxw/w
    return mlpatch.text(ctx, s, x, y, size, col, align=align, alpha=alpha, stroke=(0.03, 0.03, 0.08) if outline_ else None)

def poses_for2(b, who):
    if who in ('A', 'M'): return poses_for(b, who)
    sp = b['spk']
    return dict(expr='smile' if sp == who else 'neutral', arm_r='point' if sp == who else 'down', arm_l='hip')

def H_(ctx, b, t, who, spec, x, y, s, face, **kw):
    po = poses_for2(b, who); po['face'] = face; po['talk'] = talk_of(b, who, t); po.update(kw)
    human(ctx, x, y, s, spec, po, t)

# ------------------------------------------------------------------ studio / title / end cards (Malayalam)
def studio_world(ctx, t, b):
    rbgs.paint(ctx, 'studio')
    ftext(ctx, 'കടങ്കഥ സമയം', 980, 262, 62, '#f6f2e0', outline_=False)
    ftext(ctx, '6 കടുകട്ടി കടങ്കഥകൾ', 980, 350, 46, '#ffd23f', outline_=False)
    for k, (x, y, s) in ST.items():
        po = poses_for(b, k); po['face'] = 1 if k == 'A' else -1; po['talk'] = talk_of(b, k, t)
        human(ctx, x, y, s, ARJUN if k == 'A' else MEENU, po, t)

def title_card(ctx, t, lt_):
    rbgs.paint(ctx, 'studio'); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.55); ctx.paint()
    human(ctx, 380, 1080, 0.85, ARJUN, dict(face=1, arm_l='chin', expr='smug'), t)
    human(ctx, 1560, 1080, 0.85, MEENU, dict(face=-1, arm_l='chips', arm_r='eat', expr='smile'), t)
    s = 1 + 0.03*sprog(lt_, 0, 4)
    ctx.save(); ctx.translate(W/2, 380); ctx.scale(s, s)
    ftext(ctx, 'കടുകട്ടി കടങ്കഥകൾ', 0, 0, 120, '#ffffff', alpha=prog(lt_, 0.1, 0.3), maxw=1100)
    ftext(ctx, '#5', 0, 190, 170, '#ffd23f', alpha=prog(lt_, 0.4, 0.3)); ctx.restore()
    tagb(ctx, W/2, 780, '6% പേർക്ക് മാത്രം', prog(lt_, 1.0, 0.4), '#1a1a1a', bg='#ffd23f', size=58)

def score_card(ctx, t, lt_):
    rbgs.paint(ctx, 'studio'); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.6); ctx.paint()
    ftext(ctx, 'എത്രയെണ്ണം ശരിയായി?', W/2, 230, 88, '#ffffff', alpha=prog(lt_, 0.1, 0.3))
    for k in range(6):
        x = W/2 - 5*120 + k*240; p = prog(lt_, 0.6 + k*0.25, 0.3)
        ctx.arc(x, 470, 80, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2a6ae8', p)); ctx.fill()
        text(ctx, str(k + 1), x, 495, 76, '#ffffff', alpha=p)
    tagb(ctx, W/2, 700, 'സ്കോർ കമന്റ് ചെയ്യൂ: _ / 6', prog(lt_, 2.4, 0.3), '#1a1a1a', bg='#ffd23f', size=58)
    rrect(ctx, 460, 830, 1000, 150, 26); ctx.set_source_rgba(1, 1, 1, 0.95*prog(lt_, 3.0, 0.3)); ctx.fill()
    if lt_ > 3.0:
        text(ctx, 'കമന്റ് ചേർക്കൂ...', 520, 885, 34, '#9a9a9a', align='l')
        parts = ['', '6/6', '6/6 കിട്ടി!']; n = int(clamp((lt_ - 3.3)/1.2)*2.999)
        if parts[n]: text(ctx, parts[n], 520, 955, 56, '#222222', align='l')

def sub_card(ctx, t, lt_):
    rbgs.paint(ctx, 'studio'); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.55); ctx.paint()
    human(ctx, 420, 1080, 0.85, ARJUN, dict(face=1, arm_r='wave', expr='smile'), t)
    human(ctx, 1500, 1080, 0.85, MEENU, dict(face=-1, arm_l='chips', arm_r='wave', expr='laugh'), t)
    ftext(ctx, 'കൂടുതൽ കടങ്കഥകൾക്ക് സബ്സ്ക്രൈബ് ചെയ്യൂ!', W/2, 260, 70, '#ffffff', alpha=prog(lt_, 0.1, 0.3), maxw=1500)
    pp = 1 + 0.06*math.sin(t*7); sub = lt_ > 2.4
    ctx.save(); ctx.translate(W/2, 520); ctx.scale(pp, pp)
    rrect(ctx, -280, -80, 560, 160, 80); ctx.set_source_rgba(*hexc('#555555' if sub else '#e62117')); ctx.fill()
    ctx.select_font_face('Poppins ExtraBold', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(64)
    s_ = 'Subscribed' if sub else 'Subscribe'; e = ctx.text_extents(s_)
    ctx.move_to(-e.width/2 - e.x_bearing, 24); ctx.set_source_rgba(1, 1, 1, 1); ctx.show_text(s_); ctx.new_path(); ctx.restore()
    p = prog(lt_, 1.6, 0.5)
    if p > 0:
        yy = lerp(800, 560, sprog(lt_, 1.6, 0.6)) + 20*prog(lt_, 2.3, 0.15)
        ctx.arc(W/2 + 150, yy, 46, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f3c39a')); ctx.fill()
    ftext(ctx, 'എല്ലാ ദിവസവും പുതിയ രഹസ്യങ്ങൾ', W/2, 770, 52, '#ffd23f', alpha=prog(lt_, 1.0, 0.3))

# ------------------------------------------------------------------ props
def jackfruit(ctx, x, y, r, half=None, rot=0.0):
    """big green jackfruit lying on its side; half='L'/'R' draws only that half (cut face visible)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ellipse(ctx, 0, r*0.62, r*1.05, r*0.16); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    ctx.save()
    if half == 'L': ctx.rectangle(-r*1.4, -r, r*1.4, r*2); ctx.clip()
    if half == 'R': ctx.rectangle(0, -r, r*1.4, r*2); ctx.clip()
    ellipse(ctx, 0, 0, r*1.25, r*0.72); ctx.set_source(rad(-r*0.4, -r*0.3, r*0.1, r*1.4, [(0, (0.72, 0.8, 0.3, 1)), (0.6, (0.45, 0.6, 0.15, 1)), (1, (0.25, 0.35, 0.08, 1))])); ctx.fill()
    rnd = random.Random(5)
    for k in range(140):
        a = rnd.uniform(0, 2*math.pi); rr = math.sqrt(rnd.uniform(0, 1))
        px, py = math.cos(a)*rr*r*1.18, math.sin(a)*rr*r*0.66
        ctx.arc(px, py, r*0.035, 0, 2*math.pi); ctx.set_source_rgba(0.2, 0.3, 0.05, 0.55); ctx.fill()
        ctx.arc(px - r*0.01, py - r*0.012, r*0.015, 0, 2*math.pi); ctx.set_source_rgba(0.85, 0.9, 0.5, 0.5); ctx.fill()
    ctx.restore()
    if half:
        ellipse(ctx, 0, 0, r*0.12, r*0.68); ctx.set_source(lin(ctx, -r*0.1, 0, r*0.1, 0, [(0, '#f6c64a'), (1, '#e8a020')])); ctx.fill()
        for k in range(5):
            ellipse(ctx, 0, -r*0.5 + k*r*0.25, r*0.07, r*0.09); ctx.set_source_rgba(*hexc('#ffdf70')); ctx.fill()
    else:
        rrect(ctx, r*1.18, -r*0.08, r*0.25, r*0.16, r*0.05); ctx.set_source_rgba(*hexc('#6a4a24')); ctx.fill()   # stalk
    ctx.restore()

def weight(ctx, x, y, s, lab='4 കിലോ'):
    """iron kitchen weight (trapezoid with ring); (x, y) = bottom centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-70, 0); ctx.line_to(70, 0); ctx.line_to(48, -95); ctx.line_to(-48, -95); ctx.close_path()
    ctx.set_source(lin(ctx, -70, 0, 70, 0, [(0, '#5a5e66'), (0.4, '#9aa0aa'), (1, '#2a2e36')])); ctx.fill()
    ctx.arc(0, -112, 22, math.pi, 2*math.pi); ctx.set_source_rgba(0.25, 0.27, 0.3, 1); ctx.set_line_width(10); ctx.stroke()
    text(ctx, lab, 0, -32, 30, '#ffffff')
    ctx.restore()

def pan_scale(ctx, x, y, s, left=None, right=None, tilt=0.0, t=0.0):
    """brass kitchen balance; left/right = list of ('jack'|'half'|'w') items drawn on the pans"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -130, -24, 260, 24, 8); shade(ctx, '#b8862a', -130, 130); ctx.fill()
    ctx.rectangle(-12, -360, 24, 340); shade(ctx, '#d8a83a', -12, 12); ctx.fill()
    ctx.arc(0, -370, 22, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f0c84a')); ctx.fill()
    a = 0.2*tilt
    ctx.save(); ctx.translate(0, -370); ctx.rotate(a)
    rrect(ctx, -330, -9, 660, 18, 8); shade(ctx, '#e0b040', -330, 330); ctx.fill(); ctx.restore()
    for k, (ex, items) in enumerate(((-320, left), (320, right))):
        px = ex*math.cos(a); py = -370 + ex*math.sin(a)
        for dx in (-110, 110): ctx.move_to(px, py); ctx.line_to(px + dx, py + 210); ctx.set_source_rgba(0.6, 0.45, 0.15, 1); ctx.set_line_width(3); ctx.stroke()
        ellipse(ctx, px, py + 215, 140, 26); ctx.set_source(lin(ctx, px - 140, 0, px + 140, 0, [(0, '#f0c84a'), (1, '#8a6018')])); ctx.fill()
        items = items or []
        n = len(items)
        for j, it in enumerate(items):
            ix = px + (j - (n - 1)/2)*125
            if it == 'jack': jackfruit(ctx, px, py + 150, 105)
            elif it == 'half': jackfruit(ctx, ix + 20, py + 160, 70, half='L')
            elif it == 'w': weight(ctx, ix, py + 212, 0.8)
    ctx.restore()

def uruli(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-110, -40); ctx.curve_to(-100, 40, 100, 40, 110, -40); ctx.close_path(); ctx.set_source(lin(ctx, -110, 0, 110, 0, [(0, '#c8902a'), (0.5, '#f0c860'), (1, '#7a5212')])); ctx.fill()
    ellipse(ctx, 0, -40, 110, 18); ctx.set_source_rgba(*hexc('#e0a030')); ctx.fill()
    ellipse(ctx, 0, -38, 96, 13); ctx.set_source_rgba(*hexc('#8a4a14')); ctx.fill()
    ctx.restore()

def log_(ctx, x0, x1, y, r=34, cuts=0, gaps=0.0, marks=0):
    """coconut-tree log lying from x0 to x1 (10 m). cuts = how many 1 m pieces separated (from the left); marks = dashed cut lines"""
    L = (x1 - x0)/10.0
    for k in range(10):
        a = x0 + k*L + (k if k <= cuts else cuts)*gaps; b_ = a + L
        if k < cuts: pass
        ellipse(ctx, (a + b_)/2, y + r + 6, L*0.55, 8); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
        rrect(ctx, a, y - r, L + (0 if k < cuts or k == 9 else 1), 2*r, 6 if k < cuts else 2)
        ctx.set_source(lin(ctx, 0, y - r, 0, y + r, [(0, '#a87a4a'), (0.45, '#7a5230'), (1, '#4a3018')])); ctx.fill()
        for j in range(4):
            ctx.move_to(a + 6, y - r + 12 + j*14); ctx.line_to(b_ - 6, y - r + 10 + j*14 + (j % 2)*4); ctx.set_source_rgba(0.3, 0.18, 0.08, 0.35); ctx.set_line_width(2); ctx.stroke()
        if k < cuts or (k == 9 and cuts == 9):
            ellipse(ctx, b_ - 2, y, 9, r*0.95); ctx.set_source_rgba(*hexc('#e8c890')); ctx.fill()
    ellipse(ctx, x0, y, 10, r); ctx.set_source_rgba(*hexc('#e8c890')); ctx.fill()
    for k in range(1, min(marks, 9) + 1):
        xx = x0 + k*L
        ctx.set_dash([10, 8]); ctx.move_to(xx, y - r - 30); ctx.line_to(xx, y + r + 30); ctx.set_source_rgba(1, 0.85, 0.2, 1); ctx.set_line_width(5); ctx.stroke(); ctx.set_dash([])

def saw(ctx, x, y, s, ph):
    ctx.save(); ctx.translate(x + 40*math.sin(ph), y); ctx.scale(s, s); ctx.rotate(-0.15)
    ctx.move_to(-160, -10); ctx.line_to(120, -30); ctx.line_to(120, 20); ctx.line_to(-160, 20); ctx.close_path(); ctx.set_source(lin(ctx, 0, -30, 0, 20, [(0, '#e8eef4'), (1, '#8a96a2')])); ctx.fill()
    for k in range(20): ctx.move_to(-160 + k*14, 20); ctx.line_to(-153 + k*14, 30); ctx.line_to(-146 + k*14, 20); ctx.set_source_rgba(0.5, 0.55, 0.6, 1); ctx.fill()
    rrect(ctx, 115, -45, 70, 70, 18); ctx.set_source_rgba(*hexc('#8a3a1a')); ctx.fill()
    rrect(ctx, 132, -28, 36, 36, 10); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.fill()
    ctx.restore()

def sawdust(ctx, x, y, t):
    rnd = random.Random(int(t*12))
    for k in range(14):
        ctx.arc(x + rnd.uniform(-20, 20), y + rnd.uniform(0, 40), rnd.uniform(2, 5), 0, 2*math.pi); ctx.set_source_rgba(0.95, 0.85, 0.6, 0.8); ctx.fill()

def duck(ctx, x, y, s, face=1, t=0.0, lift=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*face, s)
    bob = 3*math.sin(t*5 + x)
    ellipse(ctx, 0, 6, 60, 10); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.fill()
    for lx, up in ((-12, False), (12, lift)):
        if up: ctx.move_to(lx, -30); ctx.line_to(lx + 18, -42); ctx.line_to(lx + 34, -40)
        else: ctx.move_to(lx, -30); ctx.line_to(lx, 0); ctx.line_to(lx + 16, 2)
        ctx.set_source_rgba(*hexc('#f08a1a')); ctx.set_line_width(6); ctx.stroke()
    ellipse(ctx, 0, -55 + bob, 52, 34); ctx.set_source(rad(-15, -70, 5, 60, [(0, (1, 1, 1, 1)), (1, (0.82, 0.84, 0.88, 1))])); ctx.fill()
    ctx.move_to(-40, -60 + bob); ctx.line_to(-66, -78 + bob); ctx.line_to(-48, -48 + bob); ctx.close_path(); ctx.set_source_rgba(0.9, 0.9, 0.92, 1); ctx.fill()
    ctx.move_to(30, -70 + bob); ctx.curve_to(36, -95, 40, -110, 46, -112 + bob); ctx.set_source_rgba(0.95, 0.95, 0.97, 1); ctx.set_line_width(20); ctx.stroke()
    ctx.arc(48, -118 + bob, 20, 0, 2*math.pi); ctx.set_source_rgba(0.97, 0.97, 1, 1); ctx.fill()
    ctx.move_to(62, -122 + bob); ctx.line_to(92, -116 + bob); ctx.line_to(62, -108 + bob); ctx.close_path(); ctx.set_source_rgba(*hexc('#f2a020')); ctx.fill()
    ctx.arc(54, -124 + bob, 4, 0, 2*math.pi); ctx.set_source_rgba(0.05, 0.05, 0.05, 1); ctx.fill()
    ctx.restore()

def goat(ctx, x, y, s, face=1, t=0.0, col='#8a5a32', lift=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*face, s)
    ellipse(ctx, 0, 6, 100, 14); ctx.set_source_rgba(0, 0, 0, 0.22); ctx.fill()
    for k, lx in enumerate((-60, -38, 42, 64)):
        up = lift and k in (1, 3)
        if up: ctx.move_to(lx, -70); ctx.line_to(lx + 22, -50); ctx.line_to(lx + 40, -60)
        else: ctx.move_to(lx, -70); ctx.line_to(lx, 0)
        ctx.set_source_rgba(*hexc(dk(col, 0.3))); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ellipse(ctx, 0, -95, 92, 46); ctx.set_source(lin(ctx, 0, -140, 0, -50, [(0, lt(col, 0.2)), (1, dk(col, 0.25))])); ctx.fill()
    ellipse(ctx, -20, -100, 30, 20); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    ctx.move_to(-88, -110); ctx.line_to(-110, -88); ctx.set_source_rgba(*hexc(dk(col, 0.2))); ctx.set_line_width(8); ctx.stroke()
    ctx.move_to(72, -110); ctx.curve_to(90, -140, 100, -160, 112, -168); ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(30); ctx.stroke()
    ellipse(ctx, 128, -168, 34, 24); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ctx.move_to(110, -186); ctx.curve_to(100, -215, 84, -220, 78, -206); ctx.set_source_rgba(*hexc('#d8c8a0')); ctx.set_line_width(8); ctx.stroke()
    ellipse(ctx, 100, -170, 20, 8); ctx.set_source_rgba(*hexc(dk(col, 0.3))); ctx.fill()
    ctx.arc(138, -175, 5, 0, 2*math.pi); ctx.set_source_rgba(0.05, 0.05, 0.05, 1); ctx.fill()
    ctx.move_to(150, -150); ctx.line_to(146, -132); ctx.line_to(140, -150); ctx.set_source_rgba(*hexc('#e8e0d0')); ctx.fill()
    ctx.restore()

def book(ctx, x, y, w, h, col, n, spine=True):
    """book standing on a shelf, spine facing us; (x, y) = bottom-left"""
    rrect(ctx, x, y - h, w, h, 6); ctx.set_source(lin(ctx, x, 0, x + w, 0, [(0, dk(col, 0.25)), (0.4, lt(col, 0.15)), (1, dk(col, 0.35))])); ctx.fill()
    for yy in (y - h + 22, y - 28): ctx.rectangle(x + 4, yy, w - 8, 6); ctx.set_source_rgba(*hexc('#f0c84a')); ctx.fill()
    if spine: text(ctx, str(n), x + w/2, y - h/2 + 18, w*0.55, '#f6e6b0')

def shelf(ctx, x, y, t=0.0, worm=0.0):
    ctx.rectangle(x - 20, y, 420, 24); ctx.set_source(lin(ctx, 0, y, 0, y + 24, [(0, '#8a5a30'), (1, '#4a2a12')])); ctx.fill()
    for bx in (x, x + 360): ctx.move_to(bx, y + 24); ctx.line_to(bx + 20, y + 60); ctx.set_source_rgba(0.3, 0.2, 0.1, 1); ctx.set_line_width(8); ctx.stroke()
    for k, col in enumerate(('#8a2222', '#22508a', '#2a7a3a')):
        book(ctx, x + 40 + k*110, y, 100, 230, col, k + 1)
    text(ctx, 'രാമായണം', x + 190, y - 250, 34, '#ffe9a8')

# ------------------------------------------------------------------ worlds
KT = dict(AM=(1560, 1060, 0.72), M=(360, 1060, 0.72))
def kitchen_world(ctx, t, b, scale_=True, items=None):
    rbgs.paint(ctx, 'kitchen')
    for k in (0, 2, 5, 7): uruli(ctx, POT_X[k], POT_Y + 20, 0.6)
    pa = poses_for2(b, 'AM'); pa['face'] = -1; pa['talk'] = talk_of(b, 'AM', t)
    if b['spk'] == 'AM': pa.update(arm_r='point', expr='smile')
    human(ctx, *KT['AM'], AMMINI, pa, t)
    pm = poses_for(b, 'M'); pm['face'] = 1; pm['talk'] = talk_of(b, 'M', t)
    if b['spk'] == 'M': pm.update(expr='shock', arm_r='up')
    human(ctx, *KT['M'], MEENU, pm, t)
    rrect(ctx, 760, 900, 400, 30, 8); ctx.set_source(lin(ctx, 0, 900, 0, 930, [(0, '#8a5a30'), (1, '#5a3418')])); ctx.fill()
    for lx in (790, 1110): ctx.rectangle(lx, 930, 22, 150); ctx.set_source_rgba(*hexc('#4a2a12')); ctx.fill()
    if scale_:
        pan_scale(ctx, 960, 900, 0.62, *(items or (['jack'], ['w', 'half'])))
    else:
        jackfruit(ctx, 960, 840, 110)

LG = (330, 1630, 965)     # log from x 330 to 1630 (10 m), y
def log_world(ctx, t, b, lt_=0.0, sawing=False, marks=0):
    rbgs.paint(ctx, 'river')
    ctx.move_to(0, 870)
    for xx in range(0, W + 40, 40): ctx.line_to(xx, 860 + 10*math.sin(xx*0.013))
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source(lin(ctx, 0, 860, 0, H, [(0, '#e8d4a0'), (1, '#b8955a')])); ctx.fill()
    for k in range(6): ctx.rectangle(1660 + k*40, 760, 14, 160); ctx.set_source_rgba(*hexc('#6a4a2a')); ctx.fill()   # jetty posts
    rrect(ctx, 1640, 760, 300, 26, 4); ctx.set_source_rgba(*hexc('#8a6238')); ctx.fill()
    log_(ctx, LG[0], LG[1], LG[2], marks=marks)
    pk = poses_for2(b, 'K'); pk['face'] = -1; pk['talk'] = talk_of(b, 'K', t)
    if sawing: pk.update(arm_r='give', arm_l='give', expr='neutral')
    human(ctx, 1780, 1070, 0.6, KUTTAN, pk, t)
    pm = poses_for(b, 'M'); pm['face'] = 1; pm['talk'] = talk_of(b, 'M', t)
    human(ctx, 170, 1075, 0.6, MEENU, pm, t)
    if sawing:
        xx = LG[1] - (LG[1] - LG[0])/10
        saw(ctx, xx, LG[2] - 40, 0.8, t*9); sawdust(ctx, xx, LG[2] + 30, t)

WL = dict(KJ=(1640, 1060, 0.66), M=(200, 1060, 0.62))
ANIMALS = [('g', 470, 900, 0.7, 1, '#8a5a32'), ('d', 640, 960, 0.75, -1, None), ('d', 560, 1010, 0.8, 1, None), ('g', 1060, 935, 0.72, -1, '#f0ece2'),
           ('d', 900, 1000, 0.78, 1, None), ('d', 760, 880, 0.62, 1, None), ('g', 1300, 1000, 0.8, 1, '#4a3a30'), ('d', 1200, 900, 0.62, -1, None),
           ('d', 1420, 900, 0.6, -1, None), ('d', 1000, 1050, 0.85, -1, None), ('g', 340, 1010, 0.78, 1, '#c89a6a'), ('d', 1500, 1040, 0.82, -1, None)]
def yard_world(ctx, t, b, lift=False):
    rbgs.paint(ctx, 'well')
    for kind, x, y, s, f, col in sorted(ANIMALS, key=lambda a: a[2]):
        xx = x + 10*math.sin(t*0.7 + x)
        if kind == 'd': duck(ctx, xx, y, s, f, t, lift)
        else: goat(ctx, xx, y, s, f, t, col, lift)
    pk = poses_for2(b, 'KJ'); pk['face'] = -1; pk['talk'] = talk_of(b, 'KJ', t)
    if b['spk'] == 'KJ': pk.update(arm_r='point', expr='smile')
    human(ctx, *WL['KJ'], KUNJAMMA, pk, t)
    pm = poses_for(b, 'M'); pm['face'] = 1; pm['talk'] = talk_of(b, 'M', t)
    human(ctx, *WL['M'], MEENU, pm, t)

FRIENDS = [RAJU, AMMINI, JOSE, SHIBU, ANU, THOMAS, LATHA, SAJEEV, VINOD, FAIZAL]
FX = [(380, 960), (560, 990), (740, 965), (900, 1000), (1060, 970), (1220, 1000), (1380, 965), (1540, 995), (1700, 970), (220, 990)]
def fest_world(ctx, t, b, shake=False, hosts=False):
    rbgs.paint(ctx, 'church')
    cx, cy, r = CLOCK; clock_face(ctx, cx, cy, r, 7, 10)
    for k in range(14):   # festival serial lights
        x = 140 + k*120; yy = 560 + 30*math.sin(k*0.9)
        ctx.arc(x, yy, 8, 0, 2*math.pi); ctx.set_source_rgba(*((1, 0.8, 0.2, 1) if (k + int(t*3)) % 2 else (1, 0.3, 0.3, 1))); ctx.fill()
    order = sorted(range(10), key=lambda k: FX[k][1])
    for k in order:
        x, y = FX[k]; f = 1 if k % 2 == 0 else -1
        po = dict(face=f, expr='laugh' if (k + int(t)) % 3 == 0 else 'smile', arm_l='down', arm_r='down')
        if shake and k in (2, 3, 6, 7): po['arm_r'] = 'give'; po['face'] = 1 if k in (2, 6) else -1
        elif k in (0, 5, 9): po['arm_r'] = 'wave'
        human(ctx, x, y, 0.42, FRIENDS[k], po, t)
        if shake and k in (2, 6):
            glow(ctx, x + 80, y - 330, 50, (1, 0.9, 0.4), 0.6*(0.5 + 0.5*math.sin(t*8)))
    if hosts:
        pm = poses_for(b, 'M'); pm['face'] = -1; pm['talk'] = talk_of(b, 'M', t)
        if b['spk'] == 'M': pm.update(expr='shock')
        human(ctx, 1810, 1075, 0.5, MEENU, pm, t)
        pa = poses_for(b, 'A'); pa['face'] = -1; pa['talk'] = talk_of(b, 'A', t)
        human(ctx, 1640, 1080, 0.58, ARJUN, pa, t)

SH = (790, 610)
def room5_world(ctx, t, b, worm=False):
    rbgs.paint(ctx, 'room')
    glow(ctx, 960, 60, 900, (1, 0.85, 0.55), 0.3)
    shelf(ctx, *SH, t)
    if worm:
        wx = SH[0] + 140 + 10*math.sin(t*3)
        ctx.move_to(wx, SH[1] - 120)
        for k in range(6): ctx.line_to(wx + k*8, SH[1] - 120 + 6*math.sin(t*10 + k))
        ctx.set_source_rgba(*hexc('#f0a0b0')); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    pb = poses_for2(b, 'B'); pb['face'] = -1; pb['talk'] = talk_of(b, 'B', t)
    if b['spk'] == 'B': pb.update(arm_r='point', expr='shock')
    human(ctx, 1460, 1030, 0.7, BABU, pb, t)
    ctx.set_source_rgba(0.01, 0.02, 0.08, 0.1); ctx.paint()

def door(ctx, x, y, w, h, n, opened=False, hl=0.0):
    rrect(ctx, x - w/2 - 10, y - h - 10, w + 20, h + 10, 6); ctx.set_source_rgba(*hexc('#4a2a14')); ctx.fill()
    if opened:
        ctx.rectangle(x - w/2, y - h, w, h); ctx.set_source(lin(ctx, 0, y - h, 0, y, [(0, '#ffe8a0'), (1, '#f0b040')])); ctx.fill()
        ctx.move_to(x - w/2, y - h); ctx.line_to(x - w/2 + w*0.28, y - h + 18); ctx.line_to(x - w/2 + w*0.28, y - 8); ctx.line_to(x - w/2, y); ctx.close_path()
        ctx.set_source(lin(ctx, x - w/2, 0, x, 0, [(0, '#7a4a22'), (1, '#a8743e')])); ctx.fill()
    else:
        ctx.rectangle(x - w/2, y - h, w, h); ctx.set_source(lin(ctx, x - w/2, 0, x + w/2, 0, [(0, '#9a6232'), (0.5, '#c08048'), (1, '#7a4a22')])); ctx.fill()
        for yy in (y - h + 20, y - h*0.5 + 10): rrect(ctx, x - w/2 + 14, yy, w - 28, h*0.38, 4); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
        ctx.arc(x + w/2 - 16, y - h*0.48, 6, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f0c84a')); ctx.fill()
    if hl > 0: rrect(ctx, x - w/2 - 12, y - h - 12, w + 24, h + 14, 8); ctx.set_source_rgba(1, 0.85, 0.2, hl); ctx.set_line_width(6); ctx.stroke()
    rrect(ctx, x - 26, y - h - 52, 52, 36, 6); ctx.set_source_rgba(*hexc('#f6efd8')); ctx.fill()
    text(ctx, str(n), x, y - h - 24, 26, '#2a1a10')

def corridor_world(ctx, t, b, opened=(), kid_x=None, first=1):
    ctx.set_source(lin(ctx, 0, 0, 0, H, [(0, '#2a2a4a'), (0.75, '#4a3a5a'), (0.76, '#6a5040'), (1, '#3a2a20')])); ctx.paint()
    for k in range(12):   # tube lights
        x = 80 + k*170; ctx.rectangle(x, 70, 110, 14); ctx.set_source_rgba(1, 1, 0.9, 0.9); ctx.fill(); glow(ctx, x + 55, 80, 180, (1, 1, 0.85), 0.18)
    ctx.rectangle(0, 330, W, 6); ctx.set_source_rgba(1, 1, 1, 0.1); ctx.fill()
    for k in range(10):
        n = first + k; x = 120 + k*186
        door(ctx, x, 815, 120, 380, n, opened=(n in opened))
    for k in range(20): ctx.rectangle(k*100, 815, 50, 265); ctx.set_source_rgba(1, 1, 1, 0.03*(k % 2)); ctx.fill()
    if kid_x is not None:
        human(ctx, kid_x, 1000, 0.42, MEENU if False else KUTTAN_KID, dict(face=1, walk=t*3, arm_r='down', expr='smile'), t)

KUTTAN_KID = dict(SHIBU); KUTTAN_KID.update(h=0.7, stache=None, beard=None)

def grid(ctx, x0, y0, cell, state, hl=None, lab=True, alpha=1.0):
    """10x10 door grid; state[n] True = open"""
    for n in range(1, 101):
        r_, c_ = (n - 1)//10, (n - 1) % 10
        x = x0 + c_*cell; y = y0 + r_*cell
        op = state[n]
        rrect(ctx, x + 3, y + 3, cell - 6, cell - 6, 6)
        ctx.set_source_rgba(*(hexc('#2fc76a', alpha) if op else hexc('#7a4a22', alpha))); ctx.fill()
        if hl and n in hl:
            rrect(ctx, x + 1, y + 1, cell - 2, cell - 2, 7); ctx.set_source_rgba(1, 0.85, 0.2, alpha); ctx.set_line_width(4); ctx.stroke()
        if lab: text(ctx, str(n), x + cell/2, y + cell*0.64, cell*0.36, '#ffffff', alpha=alpha)

def door_state(upto, partial=None):
    st = [False]*101
    for k in range(1, upto + 1):
        for d in range(k, 101, k): st[d] = not st[d]
    if partial:
        k, frac = partial
        for d in list(range(k, 101, k))[:int(frac*len(range(k, 101, k)))]: st[d] = not st[d]
    return st

# ------------------------------------------------------------------ answer cards
def a1_5(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    if step == 0:
        ftext(ctx, 'ചക്ക = 2 പകുതി', W/2, 150, 68, '#ffd23f')
        sp = 60*sprog(lt_, 1.2, 0.8)
        jackfruit(ctx, W/2 - 30 - sp, 560, 260, half='L'); jackfruit(ctx, W/2 + 30 + sp, 560, 260, half='R')
        tagb(ctx, W/2 - 330, 900, 'പകുതി', prog(lt_, 2.0, 0.3), '#ffffff', size=50); tagb(ctx, W/2 + 330, 900, 'പകുതി', prog(lt_, 2.4, 0.3), '#ffffff', size=50)
        return
    ftext(ctx, 'മുഴുവൻ ചക്ക = 4 കിലോ + പകുതി ചക്ക', W/2, 140, 60, '#ffd23f')
    pan_scale(ctx, W/2, 930, 0.95, ['jack'], ['w', 'half'])
    if step == 1:
        q = prog(lt_, 2.5, 0.4)
        if q > 0:
            for x in (W/2 - 360, W/2 + 360):
                pass
        tagb(ctx, W/2, 300, 'ഒരു പകുതി രണ്ടിടത്തും ഉണ്ട്  –  മറ്റേ പകുതി = 4 കിലോ', prog(lt_, 2.0, 0.3), '#7aff8a', size=46)
        return
    tagb(ctx, W/2, 300, 'പകുതി = 4 കിലോ   •   2 × 4 = 8 കിലോ', prog(lt_, 0.3, 0.3), '#ffffff', size=50)
    green_box(ctx, W/2, 1010, 'ഉത്തരം – 8 കിലോ', prog(lt_, 2.2, 0.35), 56)

def a2_5(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    if step == 0:
        ftext(ctx, 'മുറികളും കഷണങ്ങളും', W/2, 150, 66, '#ffd23f')
        for row, (n_cut, y) in enumerate(((1, 380), (2, 640))):
            p = prog(lt_, 0.4 + row*2.2, 0.4)
            if p <= 0: continue
            x0, x1 = 360, 1300; L = (x1 - x0)/(n_cut + 1)
            for k in range(n_cut + 1):
                a = x0 + k*L + k*28*p
                rrect(ctx, a, y - 40, L, 80, 8); ctx.set_source(lin(ctx, 0, y - 40, 0, y + 40, [(0, '#a87a4a'), (1, '#4a3018')])); ctx.fill()
            for k in range(1, n_cut + 1):
                xx = x0 + k*L + (k - 0.5)*28*p
                ctx.set_dash([10, 8]); ctx.move_to(xx, y - 70); ctx.line_to(xx, y + 70); ctx.set_source_rgba(1, 0.3, 0.25, p); ctx.set_line_width(6); ctx.stroke(); ctx.set_dash([])
            tagb(ctx, 1600, y, f'{n_cut} മുറി = {n_cut + 1} കഷണം', p, '#7aff8a', size=46)
        return
    ftext(ctx, '10 കഷണം = 9 മുറി', W/2, 150, 68, '#ffd23f')
    log_(ctx, 260, 1660, 470, r=50, marks=9 if step >= 1 else 0)
    for k in range(1, 10):
        p = prog(lt_, 0.4 + k*0.35, 0.2) if step == 1 else 1
        if p > 0: marker(ctx, 260 + k*140, 610, k, p)
    measure(ctx, 260, 1660, 330, '10 മീറ്റർ', 1.0)
    if step == 2:
        tagb(ctx, W/2, 780, '9 മുറി × 3 മിനിറ്റ് = 27 മിനിറ്റ്', prog(lt_, 0.3, 0.3), '#ffffff', size=54)
        green_box(ctx, W/2, 940, 'ഉത്തരം – 27 മിനിറ്റ്', prog(lt_, 1.8, 0.35), 58)

def a3_5(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, '30 തല  •  80 കാൽ', W/2, 140, 66, '#ffd23f')
    lift = step >= 0 and (step > 0 or lt_ > 1.5)
    for k in range(10):
        x = 230 + k*162
        if k < 6: duck(ctx, x, 470, 0.9, 1, t, lift)
        else: goat(ctx, x - 20, 480, 0.75, 1, t, ['#8a5a32', '#f0ece2', '#4a3a30', '#c89a6a'][k % 4], lift)
    tagb(ctx, W/2, 560, 'എല്ലാവരും 2 കാലിൽ!', prog(lt_, 1.6, 0.3) if step < 3 else 0, '#ffffff', size=46)
    if 1 <= step <= 2:
        tagb(ctx, W/2, 680, 'നിലത്ത്: 30 × 2 = 60 കാൽ', prog(lt_, 0.3 if step == 1 else -1, 0.3), '#ffffff', size=48)
        tagb(ctx, W/2, 790, 'വായുവിൽ: 80 − 60 = 20 കാൽ', prog(lt_, 3.2 if step == 1 else -1, 0.3), '#ffd23f', size=48)
    if step == 2:
        tagb(ctx, W/2, 900, 'ആട്: 20 ÷ 2 = 10', prog(lt_, 2.5 if step == 2 else -1, 0.3), '#7aff8a', size=52)
    if step >= 3:
        tagb(ctx, W/2, 700, 'താറാവ്: 30 − 10 = 20', prog(lt_, 0.2, 0.3), '#ffffff', size=50)
        tagb(ctx, W/2, 820, '10 × 4 + 20 × 2 = 80 കാൽ', prog(lt_, 2.0, 0.3), '#7aff8a', size=50)
        green_box(ctx, W/2, 960, 'ഉത്തരം – 10 ആട്, 20 താറാവ്', prog(lt_, 3.5, 0.35), 54)

def a4_5(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, '10 കൂട്ടുകാർ, ഓരോ ജോഡിക്കും ഒരു തവണ', W/2, 130, 58, '#ffd23f')
    cx, cy, R = 720, 590, 330
    pts = [(cx + R*math.sin(k*2*math.pi/10), cy - R*math.cos(k*2*math.pi/10)) for k in range(10)]
    # edges in order: person 0 -> all, person 1 -> rest ...
    edges = [(i, j) for i in range(10) for j in range(i + 1, 10)]
    if step == 0: shown = int(clamp((lt_ - 0.8)/2.5)*9)
    elif step == 1: shown = 9 + int(clamp((lt_ - 0.3)/5.5)*36)
    else: shown = 45
    for k, (i, j) in enumerate(edges[:shown]):
        col = ['#ffd23f', '#7ab8ff', '#7aff8a', '#ff9ad0', '#ffffff', '#ffb070', '#b0a0ff', '#90f0e0', '#f0f090'][i]
        ctx.move_to(*pts[i]); ctx.line_to(*pts[j]); ctx.set_source_rgba(*hexc(col, 0.85)); ctx.set_line_width(3.5); ctx.stroke()
    for k, (x, y) in enumerate(pts):
        ctx.arc(x, y, 38, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2a6ae8')); ctx.fill()
        ctx.arc(x, y, 38, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(4); ctx.stroke()
        text(ctx, str(k + 1), x, y + 14, 36, '#ffffff')
    counts = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    for k, c in enumerate(counts):
        done = shown >= sum(counts[:k + 1])
        if shown > sum(counts[:k]) or done:
            text(ctx, f'{k + 1} : {c}', 1300 + (k // 5)*260, 330 + (k % 5)*90, 46, '#ffffff' if done else '#ffd23f', align='l')
    if step == 2:
        tagb(ctx, 1520, 840, '9+8+7+6+5+4+3+2+1 = 45', prog(lt_, 0.3, 0.3), '#ffffff', size=46)
        green_box(ctx, 1520, 980, 'ഉത്തരം – 45 തവണ', prog(lt_, 3.0, 0.35), 54)

def books_card(ctx, lt_, step, worm=0.0, dims=True):
    """cross-section: 3 books seen from the front (spines toward us), each cover 0.5 + pages 4 + cover 0.5 cm"""
    U = 100; x0 = W/2 - 7.5*U; y0, h = 330, 470
    for v in range(3):
        bx = x0 + v*5*U
        col = ('#8a2222', '#22508a', '#2a7a3a')[v]
        for (a, w_, kind) in ((0, 0.5, 'cover'), (0.5, 4, 'pages'), (4.5, 0.5, 'cover')):
            ctx.rectangle(bx + a*U, y0, w_*U, h)
            if kind == 'cover': ctx.set_source_rgba(*hexc(col)); ctx.fill()
            else:
                ctx.set_source_rgba(*hexc('#f4ecd6')); ctx.fill()
                for k in range(26): ctx.move_to(bx + a*U + 8 + k*14.5, y0 + 10); ctx.line_to(bx + a*U + 8 + k*14.5, y0 + h - 10); ctx.set_source_rgba(0.6, 0.55, 0.45, 0.35); ctx.set_line_width(1.5); ctx.stroke()
        text(ctx, f'വാല്യം {v + 1}', bx + 2.5*U, y0 - 30, 40, '#ffffff')
    if dims:
        measure(ctx, x0 + 0.5*U, x0 + 4.5*U, y0 + h + 60, 'പേജ് 4 സെ.മീ', 1.0, '#ffd23f')
        tagb(ctx, x0 + 0.25*U, y0 + h + 160, 'ചട്ട 0.5', 1.0, '#ff9a8a', size=34)
        tagb(ctx, x0 + 4.75*U, y0 + h + 160, 'ചട്ട 0.5', 1.0, '#ff9a8a', size=34)
    return x0, y0, h, U

def a5_5(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, 'ഷെൽഫിൽ നിൽക്കുന്ന പുസ്തകങ്ങൾ (മുതുക് നമുക്കു നേരെ)', W/2, 120, 50, '#ffd23f')
    x0, y0, h, U = books_card(ctx, lt_, step, dims=False)
    if step == 0:
        p = prog(lt_, 1.5, 0.3)
        tagb(ctx, x0 + 4.2*U, y0 + h + 70, 'ആദ്യ പേജ്', p, '#7aff8a', size=36)
        tagb(ctx, x0 + 0.8*U, y0 + h + 160, 'അവസാന പേജ്', prog(lt_, 3.5 if step == 0 else -1, 0.3), '#ff9ad0', size=36)
        ctx.move_to(x0 + 4.45*U, y0 + h + 40); ctx.line_to(x0 + 4.45*U, y0 + h - 30); ctx.set_source_rgba(0.5, 1, 0.55, p); ctx.set_line_width(5); ctx.stroke()
    if step >= 1:
        q = prog(lt_, 0.5 if step == 1 else -1, 0.3)
        q2 = q if step == 1 else 0
        for xx, col in ((x0 + 4.5*U, '#7aff8a'), (x0 + 10.5*U, '#ff9ad0')):
            ctx.move_to(xx, y0 - 10); ctx.line_to(xx, y0 + h + 10); ctx.set_source_rgba(*hexc(col, q)); ctx.set_line_width(8); ctx.stroke()
        tagb(ctx, x0 + 10.6*U, y0 + h + 70, 'വാല്യം 3: അവസാന പേജ്', prog(lt_, 3.0, 0.3) if step == 1 else 0, '#ff9ad0', size=34)
        tagb(ctx, x0 + 4.4*U, y0 + h + 160, 'വാല്യം 1: ആദ്യ പേജ്', q2, '#7aff8a', size=34)
    if step >= 2:
        p = clamp((lt_ - 0.5)/4.0) if step == 2 else 1
        xa, xb = x0 + 4.5*U, x0 + 10.5*U
        ctx.move_to(xa, y0 + h/2); ctx.line_to(lerp(xa, xb, p), y0 + h/2); ctx.set_source_rgba(1, 0.25, 0.3, 1); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        ctx.arc(lerp(xa, xb, p), y0 + h/2, 16, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f0a0b0')); ctx.fill()
        measure(ctx, xa, xb, y0 + h + 70, '0.5 + 5 + 0.5 = 6 സെ.മീ', prog(lt_, 3.0, 0.4), '#ffffff')
        green_box(ctx, W/2, 1000, 'ഉത്തരം – 6 സെ.മീ', prog(lt_, 5.0, 0.35), 54)

def a6_5(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    if step <= 3:
        n = 12 if step <= 2 else 9
        divs = [d for d in range(1, n + 1) if n % d == 0]
        ftext(ctx, f'വാതിൽ {n}: ആരൊക്കെ മാറ്റും?', W/2, 140, 62, '#ffd23f')
        door(ctx, 330, 800, 220, 460, n, opened=(len(divs) % 2 == 1 and (step == 3 and lt_ > 7.0)))
        for k, d in enumerate(divs):
            p = prog(lt_, 0.8 + k*0.7, 0.25) if step in (0, 1, 3) else 1
            x = 700 + k*190
            ctx.arc(x, 380, 70, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2a6ae8', p)); ctx.fill()
            text(ctx, str(d), x, 406, 70, '#ffffff', alpha=p)
        if step == 0:
            tagb(ctx, 1200, 560, 'കുട്ടി ' + ', '.join(map(str, divs)), prog(lt_, 4.0, 0.3), '#ffffff', size=44)
            tagb(ctx, 1200, 680, 'ശിഷ്ടമില്ലാതെ ഹരിക്കുന്ന സംഖ്യകൾ', prog(lt_, 5.5, 0.3), '#7aff8a', size=44)
        if step == 1:
            tagb(ctx, 1200, 600, f'{len(divs)} തവണ = ഇരട്ട  –  അടഞ്ഞു', prog(lt_, 5.0, 0.3), '#ff9a8a', size=48)
        if step in (2, 3):
            pairs = [(a, n//a) for a in divs if a <= n//a]
            for k, (a, b_) in enumerate(pairs):
                q = prog(lt_, 0.8 + k*1.2, 0.3)
                xa, xb = 700 + divs.index(a)*190, 700 + divs.index(b_)*190
                ctx.move_to(xa, 460)
                if xa == xb:
                    ctx.arc(xa, 470, 30, math.pi*0.1, math.pi*0.9)
                else: ctx.curve_to(xa, 460 + 60 + k*30, xb, 460 + 60 + k*30, xb, 460)
                ctx.set_source_rgba(1, 0.85, 0.2, q); ctx.set_line_width(6); ctx.stroke()
            if step == 2: tagb(ctx, 1200, 720, 'ജോഡികൾ!  1×12   2×6   3×4', prog(lt_, 4.0, 0.3), '#ffffff', size=46)
            if step == 3:
                tagb(ctx, 1200, 700, '1×9   3×3  –  3 ഒരിക്കൽ മാത്രം', prog(lt_, 3.0, 0.3), '#ffffff', size=46)
                tagb(ctx, 1200, 820, '3 തവണ = ഒറ്റ  –  തുറന്നു!', prog(lt_, 6.0, 0.3), '#7aff8a', size=48)
        return
    ftext(ctx, 'വർഗ്ഗസംഖ്യകൾ മാത്രം തുറന്നിരിക്കും', W/2, 120, 60, '#ffd23f')
    st = door_state(100)
    sq = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
    grid(ctx, 300, 180, 80, st, hl=sq)
    for k, s_ in enumerate(sq):
        q = prog(lt_, 0.5 + k*0.45, 0.25)
        tagb(ctx, 1380 + (k % 2)*230, 230 + (k // 2)*110, f'{int(s_**0.5)}×{int(s_**0.5)}={s_}', q, '#7aff8a', size=36)
    green_box(ctx, 1500, 900, 'ഉത്തരം – 10 വാതിലുകൾ', prog(lt_, 6.5, 0.35), 50)

def red(ctx):
    card(ctx, 'card_red'); ftext(ctx, 'എന്തുകൊണ്ട് പലരും തെറ്റിക്കുന്നു?', W/2, 160, 62, '#ff8a7a')

def wrong_lines(lines, xm=None):
    def d(c, lt_):
        red(c)
        for k, (s, col, at) in enumerate(lines):
            tagb(c, W/2, 340 + k*170, s, prog(lt_, at, 0.3), col, size=54)
        if xm: xmark(c, xm, 340, 46, prog(lt_, 1.2, 0.3))
    return d

WRONG = {
 'wrong1': wrong_lines([('"4 + 2 = 6 കിലോ"', '#ffffff', 0.4), ('പകുതി, ചക്കയുടേതാണ്!', '#3fe08a', 3.5), ('പകുതി = 4  •  മുഴുവൻ = 8 കിലോ', '#3fe08a', 6.0)], 1250),
 'wrong2': wrong_lines([('"10 × 3 = 30 മിനിറ്റ്"', '#ffffff', 0.4), ('10 കഷണത്തിന് 9 മുറി മതി', '#3fe08a', 3.0), ('9 × 3 = 27 മിനിറ്റ്', '#3fe08a', 4.8)], 1300),
 'wrong3': wrong_lines([('"15 ആട് + 15 താറാവ്"', '#ffffff', 0.4), ('15×4 + 15×2 = 90 കാൽ', '#ff8a7a', 2.8), ('10 ആട് + 20 താറാവ് = 80 കാൽ', '#3fe08a', 4.8)], 1300),
 'wrong4': wrong_lines([('"10 × 9 = 90"', '#ffffff', 0.4), ('ഓരോ കൈ കൊടുക്കലും 2 തവണ എണ്ണി', '#ff8a7a', 3.5), ('90 ÷ 2 = 45', '#3fe08a', 6.5)], 1200),
 'wrong5': wrong_lines([('"3 × 5 = 15 സെ.മീ"', '#ffffff', 0.4), ('ആദ്യ പേജ് വലതു വശത്ത്!', '#3fe08a', 3.2), ('0.5 + 5 + 0.5 = 6 സെ.മീ', '#3fe08a', 5.5)], 1250),
 'wrong6': wrong_lines([('"പകുതി = 50"', '#ffffff', 0.4), ('ഹരണസംഖ്യകൾ ജോഡികളായി വരും', '#3fe08a', 2.4), ('ജോഡി തികയാത്തത് വർഗ്ഗസംഖ്യകൾക്ക്', '#3fe08a', 4.4)], 1200),
}

def q_overlay(ctx, lines, lt_):
    for k, (s, col) in enumerate(lines):
        tagb(ctx, W/2, 340 + k*110, s, prog(lt_, 0.3 + 0.35*k, 0.3), col, size=50)

def dimq(c): c.set_source_rgba(0, 0, 0, 0.58); c.paint()

# ------------------------------------------------------------------ shot table
def shot(name, b, t, lt_, dur):
    st = b.get('step', 0)
    fA = face_cam(ARJUN, *ST['A']); fM = face_cam(MEENU, *ST['M'])
    if name == 'title': return (lambda c: title_card(c, t, lt_)), None
    if name.startswith('st_'):
        cams = {'st_wide': [(960, 540, 1.0), (960, 560, 1.15)], 'st_two': [(960, 640, 1.35)], 'st_arjun': [fA, (700, 640, 1.6)], 'st_meenu': [fM, (1230, 660, 1.6)],
                'st_board': [(980, 300, 2.0), (960, 540, 1.0)]}[name]
        return (lambda c: studio_world(c, t, b)), cams
    if name in WRONG: return (lambda c: WRONG[name](c, lt_)), None
    # R1 kitchen jackfruit
    if name.startswith('kt_') or name == 'q1':
        cams = {'kt_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'kt_pan': [(500, 620, 1.5), (1400, 620, 1.5)], 'kt_jack': [(960, 760, 2.4), (960, 720, 1.8)],
                'kt_meenu': [face_cam(MEENU, *KT['M'], z=2.4), (420, 700, 1.6)], 'kt_scale': [(960, 760, 1.9), (960, 700, 1.45)],
                'kt_ammini': [face_cam(AMMINI, *KT['AM'], z=2.4), (1500, 700, 1.6)], 'kt_two': [(960, 640, 1.2)], 'q1': [(960, 540, 1.0)]}[name]
        if name == 'q1':
            return (lambda c: (kitchen_world(c, t, b), dimq(c), q_overlay(c, [('ചക്ക = 4 കിലോ + ചക്കയുടെ പകുതി', '#ffffff'), ('ചക്കയുടെ തൂക്കം = ? കിലോ', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        def d(c):
            kitchen_world(c, t, b, scale_=(name != 'kt_jack' and name != 'kt_wide' and name != 'kt_pan'))
            if name == 'kt_scale' and b['spk'] == 'AM': tagb(c, 960, 300, '4 കിലോ + പകുതി ചക്ക', 1, '#ffd23f', size=40)
            if name == 'kt_jack': tagb(c, 960, 640, 'വരിക്കച്ചക്ക', prog(lt_, 0.3, 0.3), '#7aff8a', size=34)
        return d, cams
    if name == 'a1': return (lambda c: a1_5(c, t, lt_, st)), None
    # R2 log
    if name.startswith('rv_') or name == 'q2':
        cams = {'rv_wide': [(960, 540, 1.0)], 'rv_pan': [(500, 760, 1.6), (1400, 760, 1.6)], 'rv_log': [(980, 900, 1.5), (900, 900, 1.25)], 'rv_len': [(960, 800, 1.15)],
                'rv_kuttan': [face_cam(KUTTAN, 1780, 1070, 0.6, z=2.6), (1640, 860, 1.7)], 'rv_saw': [(1500, 900, 2.2), (1400, 880, 1.6)],
                'rv_meenu': [face_cam(MEENU, 170, 1075, 0.6, z=2.6), (300, 860, 1.7)], 'rv_two': [(960, 760, 1.1)], 'q2': [(960, 540, 1.0)]}[name]
        if name == 'q2':
            return (lambda c: (log_world(c, t, b), dimq(c), q_overlay(c, [('10 മീറ്റർ തടി  –  1 മീറ്റർ കഷണങ്ങൾ', '#ffffff'), ('ഒരു മുറി = 3 മിനിറ്റ്', '#7ab8ff'), ('ആകെ എത്ര മിനിറ്റ്?', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        def d(c):
            log_world(c, t, b, lt_, sawing=(name == 'rv_saw'), marks=0)
            if name == 'rv_len':
                measure(c, LG[0], LG[1], LG[2] - 110, '10 മീറ്റർ', prog(lt_, 0.2, 0.6), '#ffffff')
                for k in range(10):
                    q = prog(lt_, 1.5 + k*0.2, 0.2)
                    if q > 0: tagb(c, LG[0] + (k + 0.5)*130, LG[2] + 85, '1 മീ', q, '#ffd23f', size=24)
            if name == 'rv_saw': tagb(c, 1500, 700, 'ഒരു മുറി = 3 മിനിറ്റ്', 1, '#ffd23f', size=40)
            if name == 'rv_two' and b['spk'] == 'M': tagb(c, 400, 640, '10 × 3 = 30 ?', 1, '#ff8a7a', size=40)
        return d, cams
    if name == 'a2': return (lambda c: a2_5(c, t, lt_, st)), None
    # R3 yard
    if name.startswith('wl_') or name == 'q3':
        cams = {'wl_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'wl_pan': [(600, 800, 1.6), (1250, 820, 1.6)], 'wl_animals': [(900, 880, 1.6), (1000, 820, 1.3)],
                'wl_heads': [(900, 820, 1.4)], 'wl_meenu': [face_cam(MEENU, *WL['M'], z=2.5), (300, 760, 1.6)], 'wl_kunjamma': [face_cam(KUNJAMMA, *WL['KJ'], z=2.5), (1560, 760, 1.6)],
                'wl_legs': [(900, 960, 1.7), (1100, 960, 1.5)], 'q3': [(960, 540, 1.0)]}[name]
        if name == 'q3':
            return (lambda c: (yard_world(c, t, b), dimq(c), q_overlay(c, [('ആകെ 30 തല  •  80 കാൽ', '#ffffff'), ('താറാവ് = 2 കാൽ  •  ആട് = 4 കാൽ', '#7ab8ff'), ('എത്ര താറാവ്? എത്ര ആട്?', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        def d(c):
            yard_world(c, t, b)
            if name == 'wl_heads': tagb(c, 900, 640, 'ആകെ 30 തലകൾ', prog(lt_, 0.3, 0.3), '#ffd23f', size=44)
            if name == 'wl_legs': tagb(c, 1000, 760, 'ആകെ 80 കാലുകൾ', prog(lt_, 0.3, 0.3), '#7aff8a', size=44)
            if name == 'wl_animals' and not b.get('badge'):
                tagb(c, 640, 700, 'താറാവ് = 2 കാൽ', prog(lt_, 0.3, 0.3), '#ffffff', size=38)
                tagb(c, 1150, 700, 'ആട് = 4 കാൽ', prog(lt_, 1.6, 0.3), '#ffd23f', size=38)
        return d, cams
    if name == 'a3': return (lambda c: a3_5(c, t, lt_, st)), None
    # R4 festival
    if name.startswith('cc_') or name == 'q4':
        hosts = name in ('cc_meenu', 'cc_two')
        cams = {'cc_wide': [(960, 540, 1.0), (960, 560, 1.1)], 'cc_pan': [(600, 760, 1.6), (1300, 760, 1.6)], 'cc_friends': [(960, 800, 1.35), (900, 820, 1.6)],
                'cc_shake': [(900, 780, 2.0), (1300, 780, 2.0)], 'cc_meenu': [face_cam(MEENU, 1810, 1075, 0.5, z=2.8), (1700, 800, 1.8)], 'cc_two': [(1500, 820, 1.4)], 'q4': [(960, 540, 1.0)]}[name]
        if name == 'q4':
            return (lambda c: (fest_world(c, t, b), dimq(c), q_overlay(c, [('10 കൂട്ടുകാർ', '#ffffff'), ('ഓരോ ജോഡിയും ഒരു തവണ കൈ കൊടുത്തു', '#7ab8ff'), ('ആകെ എത്ര തവണ?', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        def d(c):
            fest_world(c, t, b, shake=(name == 'cc_shake'), hosts=hosts)
            if name == 'cc_friends' and not b.get('badge'): tagb(c, 960, 520, 'ഓരോരുത്തർക്കും ഒരു തവണ', prog(lt_, 0.3, 0.3), '#ffd23f', size=40)
            if name == 'cc_friends' and b.get('badge'):
                for k, (x, y) in enumerate(FX): marker(c, x, y - 400, k + 1, prog(lt_, 0.2 + k*0.15, 0.2))
        return d, cams
    if name == 'a4': return (lambda c: a4_5(c, t, lt_, st)), None
    # R5 books
    if name.startswith('rm_') or name == 'q5' or name == 'bk_card':
        if name == 'bk_card':
            def d(c):
                card(c, 'card_blue'); ftext(c, 'ഓരോ വാല്യവും: ചട്ട + പേജുകൾ + ചട്ട', W/2, 140, 58, '#ffd23f')
                books_card(c, lt_, 0)
                tagb(c, W/2, 1010, 'ഒരു വാല്യം = 0.5 + 4 + 0.5 = 5 സെ.മീ', prog(lt_, 2.5, 0.3), '#ffffff', size=40)
            return d, None
        cams = {'rm_wide': [(960, 540, 1.0), (940, 560, 1.12)], 'rm_shelf': [(990, 520, 2.0), (990, 540, 1.6)], 'rm_books': [(1000, 500, 2.6), (990, 520, 2.1)],
                'rm_babu': [face_cam(BABU, 1460, 1030, 0.7, z=2.4), (1380, 700, 1.6)], 'q5': [(960, 540, 1.0)]}[name]
        if name == 'q5':
            return (lambda c: (room5_world(c, t, b), dimq(c), q_overlay(c, [('പേജ് 4 സെ.മീ  •  ഓരോ ചട്ടയും 0.5 സെ.മീ', '#ffffff'), ('വാല്യം 1 ആദ്യ പേജ് – വാല്യം 3 അവസാന പേജ്', '#7ab8ff'), ('പുഴു എത്ര സെ.മീ തുരന്നു?', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        def d(c):
            room5_world(c, t, b, worm=(b['spk'] == 'B'))
            if name == 'rm_books' and not b.get('badge') and b['spk'] == 'N':
                for k in range(3): tagb(c, SH[0] + 90 + k*110, SH[1] + 70, str(k + 1), prog(lt_, 0.3 + k*0.5, 0.2), '#ffd23f', size=34)
        return d, cams
    if name == 'a5': return (lambda c: a5_5(c, t, lt_, st)), None
    # R6 doors
    if name.startswith('dr_') or name == 'q6':
        if name in ('dr_grid0', 'dr_grid12', 'dr_grid3', 'q6'):
            def d(c):
                card(c, 'card_blue')
                if name == 'dr_grid0': stt = door_state(0); lab = 'എല്ലാം അടച്ചിരിക്കുന്നു'
                elif name == 'dr_grid12':
                    if lt_ < 4.5: stt = door_state(0, (1, clamp((lt_ - 0.3)/2.5))); lab = 'കുട്ടി 1: എല്ലാം തുറന്നു'
                    else: stt = door_state(1, (2, clamp((lt_ - 5.0)/3.5))); lab = 'കുട്ടി 2: 2, 4, 6... അടച്ചു'
                elif name == 'dr_grid3': stt = door_state(2, (3, clamp((lt_ - 0.5)/4.0))); lab = 'കുട്ടി 3: 3, 6, 9... മാറ്റി'
                else: stt = door_state(3); lab = '... കുട്ടി 100 വരെ'
                grid(c, 560, 170, 80, stt)
                tagb(c, W/2, 1010, lab, 1, '#ffd23f', size=42)
                if name == 'q6':
                    dimq(c); q_overlay(c, [('100 വാതിൽ  •  100 കുട്ടികൾ', '#ffffff'), ('കുട്ടി k: ഓരോ k-ാമത്തെ വാതിലും മാറ്റും', '#7ab8ff'), ('അവസാനം എത്ര വാതിലുകൾ തുറന്നിരിക്കും?', '#ffd23f')], lt_)
            return d, ([(960, 540, 1.0), (960, 520, 1.08)] if name != 'q6' else None)
        cams = {'dr_corr': [(700, 600, 1.3), (1300, 600, 1.3)], 'dr_corr2': [(960, 540, 1.0)], 'dr_walk': [(600, 640, 1.4), (1300, 640, 1.4)]}[name]
        def d(c):
            kx = lerp(-100, 2000, clamp(lt_/max(dur, 1))) if name == 'dr_walk' else None
            corridor_world(c, t, b, opened=(), kid_x=kx)
        return d, cams
    if name == 'a6': return (lambda c: a6_5(c, t, lt_, st)), None
    if name == 'score': return (lambda c: score_card(c, t, lt_)), None
    if name == 'sub': return (lambda c: sub_card(c, t, lt_)), None
    raise KeyError(name)

# ------------------------------------------------------------------ overlays
BADGE = {f'r{k}': f'കടങ്കഥ {k}/6' for k in range(1, 7)}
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
            ww = text_w(ctx, 'കടങ്കഥ ' + sec[1], 76) + 90
            rrect(ctx, -ww/2, -62, ww, 124, 24); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.88*p); ctx.fill()
            text(ctx, 'കടങ്കഥ ' + sec[1], 0, 26, 76, '#ffd23f', alpha=p); ctx.restore()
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
        rrect(ctx, -470, -48, 940, 96, 48); ctx.set_source_rgba(0.9, 0.12, 0.1, 0.92); ctx.fill()
        for dx in (-410, -388): ctx.rectangle(dx, -20, 12, 40); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        text(ctx, 'വീഡിയോ പോസ് ചെയ്ത് ആലോചിക്കൂ', 22, 15, 40, '#ffffff'); ctx.restore()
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
    """soft curious pizzicato + high pad, NO bass (1 Dec 2026 voice rule)"""
    n = int(dur*SR); y = np.zeros(n)
    prog_ = [[74, 77, 81], [74, 77, 82], [72, 76, 79], [73, 76, 81]]
    pat = [0, 2, 1, 2, 0, 2, 1, 2]
    step = 0.45; k = 0
    while k*step < dur:
        ch = prog_[(k // 16) % 4]
        m = ch[pat[k % 8] % 3] + (12 if k % 16 in (6, 14) else 0)
        A.add(y, A.pluck(A.mtof(m), 0.6, dec=7, bright=0.6)*(0.45 if k % 2 else 0.6), int(k*step*SR))
        if k % 16 == 0: A.add(y, A.bell(A.mtof(ch[2] + 12), 3.0, 1.2)*0.10, int((k*step + 0.21)*SR))
        k += 1
    blk = 16*step
    j = 0
    while j*blk < dur:
        A.add(y, A.pad([A.mtof(c) for c in prog_[j % 4]], blk + 0.6)*0.14, int(j*blk*SR)); j += 1
    return y

def hp(x, f=150):
    from scipy.signal import butter, sosfilt
    return sosfilt(butter(4, f, 'highpass', fs=SR, output='sos'), x)

def build_audio(path):
    n = int((TOTAL + 1)*SR); v = np.zeros(n); fx = np.zeros(n)
    for b in B:
        y, sr = sf.read(b['wav']); y = y if y.ndim == 1 else y.mean(1); A.add(v, y, int(b['t0']*SR))
    for i, b in enumerate(B):
        if i and B[i-1]['sec'] != b['sec']: A.add(fx, sfx2('whoosh')*0.35, int((b['t0'] - 0.25)*SR))
        for (nm, a, z, nsub) in plan(b):
            if a > b['t0'] + 0.3: A.add(fx, sfx2('whoosh')*0.10, int((a - 0.1)*SR))
        if b.get('sfx') == 'sting': A.add(fx, sting()*0.4, int((b['t0'] + 0.05)*SR))
        if b.get('timer'):
            tt = b['tt0']
            while tt < b['tt1']: A.add(fx, softtick(), int(tt*SR)); tt += 0.5
            A.add(fx, sfx2('right')*0.2, int(b['tt1']*SR))
        if b.get('ans'): A.add(fx, sting()*0.25, int((b['t0'] + b['d']*0.45)*SR))
    bed = hp(mystery_bed(TOTAL + 1))[:n]; fx = hp(fx)
    vr = np.sqrt(np.mean(v[np.abs(v) > 0.01]**2)); br = np.sqrt(np.mean(bed**2)) + 1e-9
    bed = bed*(vr/br)*10**(-21/20)
    env = np.convolve(np.abs(v), np.ones(int(0.25*SR))/int(0.25*SR), mode='same'); duck = 1 - 0.5*np.clip(env/0.03, 0, 1)
    tim = np.ones(n)
    for b in B:
        if b.get('timer'): tim[int(b['tt0']*SR):int(b['tt1']*SR)] = 1.6   # bed a little up while the timer runs (no voice)
    bed = bed*duck*tim
    L = int(TOTAL*SR)
    sf.write(path + '.voice.wav', v[:L].astype(np.float32), SR); sf.write(path + '.bed.wav', (bed + fx*0.7)[:L].astype(np.float32), SR)
    mix_ = (v + bed + fx*0.7)[:L]
    tmp = path + '.tmp.wav'; sf.write(tmp, mix_.astype(np.float32), SR)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11', '-ar', '44100', path], check=True); os.remove(tmp)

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
