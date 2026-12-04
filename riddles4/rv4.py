"""Hard Malayalam Riddles #4 renderer (from riddles3/rv3.py) (copied from riddles2/rv2.py) (built from riddles/rv.py + riddles2/rv2_new.py) (16:9 long video, 1920x1080). Hosts: Detective Arjun + Meenu (detective/chars.py).
Riddles: coconut profit (30), clock 3:15 (7.5 deg), boat crossing (7 trips), heavy laddoo jar (jar 4), trains + parrot (120 km), fake coin (2 weighings).
python3 rv.py stills | audio | video <part> <nparts> | final <nparts>"""
import sys, os, math, json, random, subprocess
import numpy as np, soundfile as sf, cairo
sys.path.insert(0, '/home/claude/detective'); sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/ml'); sys.path.insert(0, '/home/claude'); sys.path.insert(0, '/home/claude/riddles'); sys.path.insert(0, '/home/claude/riddles2'); sys.path.insert(0, '/home/claude/riddles3'); sys.path.insert(0, '/home/claude/riddles4')
from chars import human, geo, ARJUN, MEENU, RAJU, KUTTAN, AMMINI, JOSE, hexc, mix, lt, dk, shade, vshade, ellipse, rrect, outline
import rbgs
from rbgs import coconut, CLOCK, TRACK_Y, SHELF_Y, W, H
from bgs import lin, rad, glow
from wd import text, text_w
from pz import voice, wav_dur, clamp, prog, sprog, back, lerp, sfx2
import audio as A
from script4 import B, SPK, SECTIONS
SR = 44100
OUT = '/home/claude/riddles4/out'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Hard_Malayalam_Riddles_4_YouTube'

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

# ====================================================================== Hard Malayalam Riddles #4 (worlds, props, cards, shots)
import rbgs2, rbgs3, rbgs4
from chars import BABU, KUNJAMMA, VELU
from rbgs3 import DRAWER
from rbgs4 import BR_Y, BR_X0, BR_X1, LAKE, PATH, FACTORY, BOX_X, BOX_Y

def poses_for2(b, who):
    if who in ('A', 'M'): return poses_for(b, who)
    sp = b['spk']
    return dict(expr='smile' if sp == who else 'neutral', arm_r='point' if sp == who else 'down', arm_l='hip')

def H_(ctx, b, t, who, spec, x, y, s, face, **kw):
    po = poses_for2(b, who); po['face'] = face; po['talk'] = talk_of(b, who, t); po.update(kw)
    human(ctx, x, y, s, spec, po, t)

# ------------------------------------------------------------------ props
def bell(ctx, x, y, s, swing=0.0, lit=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(swing); ctx.scale(s, s)
    if lit > 0: glow(ctx, 0, 40, 140, (1, 0.85, 0.3), 0.6*lit)
    ctx.move_to(-14, -70); ctx.line_to(14, -70); ctx.line_to(10, -50); ctx.line_to(-10, -50); ctx.close_path(); ctx.set_source_rgba(*hexc('#8a6a2a')); ctx.fill()
    ctx.move_to(-30, -50); ctx.curve_to(-40, 0, -50, 40, -70, 70); ctx.line_to(70, 70); ctx.curve_to(50, 40, 40, 0, 30, -50); ctx.close_path()
    shade(ctx, '#e0b040', -70, 70, 0.1, 0.35); ctx.fill()
    ellipse(ctx, 0, 72, 72, 12); ctx.set_source_rgba(*hexc('#8a6018')); ctx.fill()
    ctx.arc(0, 84, 12, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#5a4010')); ctx.fill()
    ctx.move_to(-18, -36); ctx.curve_to(-26, 0, -32, 30, -44, 56); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()

def sound_rings(ctx, x, y, p, col=(1, 0.9, 0.5)):
    if p <= 0 or p >= 1: return
    for k in range(3):
        q = (p + k*0.25) % 1
        ctx.arc(x, y, 60 + 200*q, -0.6, 0.6); ctx.set_source_rgba(*col, 0.8*(1 - q)); ctx.set_line_width(8); ctx.stroke()
        ctx.arc(x, y, 60 + 200*q, math.pi - 0.6, math.pi + 0.6); ctx.stroke()

def wristwatch(ctx, x, y, r, hh, mm, slow=False):
    ctx.save()
    for d in (-1, 1):   # leather strap
        rrect(ctx, x - r*0.55, y + d*r*0.8 - (r*1.6 if d < 0 else 0), r*1.1, r*1.6, r*0.18); shade(ctx, '#7a4a22', x - r*0.55, x + r*0.55, 0.15, 0.35); ctx.fill()
        for k in range(3):
            ctx.arc(x, y + d*(r*1.3 + k*r*0.32), r*0.06, 0, 2*math.pi); ctx.set_source_rgba(0.15, 0.08, 0.03, 1); ctx.fill()
    ctx.arc(x, y, r*1.22, 0, 2*math.pi); ctx.set_source(lin(ctx, x - r, y - r, x + r, y + r, [(0, '#f4f4f8'), (1, '#7a7a88')])); ctx.fill()
    rrect(ctx, x + r*1.18, y - r*0.14, r*0.2, r*0.28, r*0.05); ctx.set_source_rgba(*hexc('#b8b8c4')); ctx.fill()
    clock_face(ctx, x, y, r, hh, mm)
    if slow:
        text(ctx, 'SLOW', x, y + r*0.42, r*0.16, '#c8302a')
    ctx.restore()

def tin(ctx, x, y, s, label, contents=None, hl=0.0, opened=False, chip=None, wrong=0.0):
    """round chips tin, base at (x,y). label: BANANA / JACKFRUIT / MIXED."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if hl > 0: glow(ctx, 0, -120, 220, (1, 0.9, 0.3), 0.6*hl)
    ellipse(ctx, 0, 0, 100, 22); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    ctx.rectangle(-95, -230, 190, 230); ctx.set_source(lin(ctx, -95, 0, 95, 0, [(0, '#8a8a96'), (0.35, '#f0f0f6'), (1, '#6a6a76')])); ctx.fill()
    ellipse(ctx, 0, 0, 95, 20); ctx.set_source_rgba(*hexc('#6a6a76')); ctx.fill()
    for yy in (-210, -20): ctx.rectangle(-95, yy, 190, 8); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
    # paper label
    rrect(ctx, -80, -170, 160, 110, 10); ctx.set_source_rgba(*hexc('#fff6dc')); ctx.fill()
    col = {'BANANA': '#d8a010', 'JACKFRUIT': '#c86a1a', 'MIXED': '#7a3ab8'}[label]
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(5); rrect(ctx, -80, -170, 160, 110, 10); ctx.stroke()
    text(ctx, label, 0, -120 + (6 if label != 'JACKFRUIT' else 2), 30 if label != 'JACKFRUIT' else 25, col)
    text(ctx, 'CHIPS', 0, -78, 26, '#5a3a1a')
    if wrong > 0:
        ctx.set_source_rgba(0.9, 0.15, 0.1, wrong); ctx.set_line_width(9)
        ctx.move_to(-78, -168); ctx.line_to(78, -62); ctx.stroke()
    # lid
    if opened:
        ellipse(ctx, 0, -230, 95, 20); ctx.set_source_rgba(*hexc('#3a2a1a')); ctx.fill()
        ctx.save(); ctx.translate(130, -250); ctx.rotate(0.5); ellipse(ctx, 0, 0, 100, 22); ctx.set_source_rgba(*hexc('#c8302a')); ctx.fill(); ctx.restore()
    else:
        ellipse(ctx, 0, -232, 100, 22); ctx.set_source(lin(ctx, -100, 0, 100, 0, [(0, '#a8201a'), (0.4, '#e8483a'), (1, '#8a1a14')])); ctx.fill()
        ellipse(ctx, 0, -238, 100, 22); ctx.set_source_rgba(*hexc('#e8584a')); ctx.fill()
    if contents == '?':
        text(ctx, '?', 0, -270, 70, '#ffd23f')
    ctx.restore()
    if chip: chip_icon(ctx, x, y - 330*s, 34*s/0.6*0.6 + 10, chip)

def chip_icon(ctx, x, y, r, kind):
    if kind == 'B':   # round banana chip
        ctx.arc(x, y, r, 0, 2*math.pi); ctx.set_source(rad(x - r*0.3, y - r*0.3, r*0.1, r, [(0, (1, 0.95, 0.55, 1)), (1, (0.9, 0.7, 0.15, 1))])); ctx.fill()
        for k in range(8):
            a = k*math.pi/4; ctx.arc(x + r*0.55*math.cos(a), y + r*0.55*math.sin(a), r*0.07, 0, 2*math.pi); ctx.set_source_rgba(0.6, 0.45, 0.1, 0.8); ctx.fill()
    else:             # jackfruit chip: long curved strip
        ctx.save(); ctx.translate(x, y)
        ctx.move_to(-r*1.2, r*0.2); ctx.curve_to(-r*0.6, -r*0.9, r*0.6, -r*0.9, r*1.2, r*0.2); ctx.curve_to(r*0.6, -r*0.3, -r*0.6, -r*0.3, -r*1.2, r*0.2); ctx.close_path()
        ctx.set_source_rgba(*hexc('#e08a2a')); ctx.fill_preserve(); ctx.set_source_rgba(0.5, 0.25, 0.05, 1); ctx.set_line_width(2); ctx.stroke()
        ctx.restore()

def lbox(ctx, x, y, s, n, state='closed', content=None, hl=0.0, mark=None):
    """quiz gift box, base at (x,y). state closed/open. content 'coin'/'empty'."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if hl > 0: glow(ctx, 0, -130, 260, (1, 0.85, 0.3), 0.6*hl)
    ellipse(ctx, 0, 6, 150, 24); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    ctx.rectangle(-130, -230, 260, 230); ctx.set_source(lin(ctx, -130, 0, 130, 0, [(0, '#8a1a5a'), (0.5, '#d83a8a'), (1, '#6a1040')])); ctx.fill()
    ctx.rectangle(-22, -230, 44, 230); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
    if state == 'open':
        ctx.rectangle(-130, -240, 260, 16); ctx.set_source_rgba(*hexc('#3a0820')); ctx.fill()
        ctx.save(); ctx.translate(-150, -300); ctx.rotate(-0.6); rrect(ctx, -10, -20, 290, 50, 8); ctx.set_source_rgba(*hexc('#e84a9a')); ctx.fill(); ctx.restore()
        if content == 'coin': coin(ctx, 0, -290, 52, glint=1.0)
        elif content == 'empty': text(ctx, 'EMPTY', 0, -270, 46, '#ff8a7a')
    else:
        rrect(ctx, -145, -280, 290, 60, 10); ctx.set_source(lin(ctx, -145, 0, 145, 0, [(0, '#a82070'), (0.5, '#f05aa8'), (1, '#8a1458')])); ctx.fill()
        ctx.rectangle(-22, -280, 44, 60); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
        for d in (-1, 1):
            ctx.move_to(0, -280); ctx.curve_to(d*70, -360, d*110, -300, 0, -282); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
    ctx.restore()
    marker(ctx, x, y - 120*s, n)
    if mark == 'x': xmark(ctx, x, y - 420*s, 40, 1)
    if mark == 'v': checkm(ctx, x, y - 420*s, 40, 1)
    if mark == 'pick': tagb(ctx, x, y + 50*s, 'MEENU', 1, '#ff9ad0', size=30)

def hill_pt(f):
    """point along the Munnar path, f 0 (bottom) .. 1 (factory)."""
    seg = [(math.dist(PATH[i], PATH[i+1])) for i in range(len(PATH) - 1)]; L = sum(seg); d = f*L
    for i, s_ in enumerate(seg):
        if d <= s_ or i == len(seg) - 1:
            q = clamp(d/s_); return (lerp(PATH[i][0], PATH[i+1][0], q), lerp(PATH[i][1], PATH[i+1][1], q), 1 if PATH[i+1][0] > PATH[i][0] else -1)
        d -= s_

# ------------------------------------------------------------------ worlds
CH = dict(A=(1330, 1060, 0.46), M=(1480, 1062, 0.46))
def church4_world(ctx, t, b, lt_=0.0, ring=False, hh=6, mm=0):
    rbgs.paint(ctx, 'church')
    cx, cy, r = CLOCK; clock_face(ctx, cx, cy, r, hh, mm)
    sw = 0.0; lit = 0.0
    if ring:
        ph = (lt_ % 1.0); sw = 0.35*math.sin(ph*2*math.pi); lit = max(0, 1 - ph*2.5)
        sound_rings(ctx, 960, 150, ph)
        if ph < 0.4: ftext(ctx, 'DONG!', 1180 if int(lt_) % 2 else 740, 210, 54, '#ffd23f', alpha=1 - ph*2)
    bell(ctx, 960, 175, 0.55, sw, lit)
    for k, (x, y, s) in CH.items():
        po = poses_for(b, k); po['face'] = 1 if k == 'A' else -1; po['talk'] = talk_of(b, k, t)
        if k == 'M' and b['spk'] == 'M': po.update(arm_r='point', face=-1, expr='smile')
        human(ctx, x, y, s, ARJUN if k == 'A' else MEENU, po, t)

RM = dict(B=(1020, 1010, 0.66), KJ=(520, 1015, 0.6))
def room4_world(ctx, t, b, radio=False):
    rbgs.paint(ctx, 'room')
    glow(ctx, 960, 60, 900, (1, 0.85, 0.55), 0.3)
    if radio:
        rrect(ctx, 300, 800, 200, 110, 14); shade(ctx, '#8a4a22', 300, 500); ctx.fill()
        ctx.arc(350, 855, 30, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2a1a10')); ctx.fill()
        rrect(ctx, 400, 825, 80, 30, 4); ctx.set_source_rgba(*hexc('#f0e0a0')); ctx.fill()
        sound_rings(ctx, 400, 840, (t*0.8) % 1, (0.7, 0.9, 1))
        tagb(ctx, 400, 740, 'RADIO: 6:00 AM', 1, '#7ab8ff', size=30)
    pb = poses_for2(b, 'B'); pb['face'] = -1 if radio else 1; pb['talk'] = talk_of(b, 'B', t)
    if b['spk'] == 'B': pb.update(arm_r='up', expr='smile')
    human(ctx, *RM['B'], BABU, pb, t)
    pk = poses_for2(b, 'KJ'); pk['face'] = 1; pk['talk'] = 0
    human(ctx, *RM['KJ'], KUNJAMMA, pk, t)
    ctx.set_source_rgba(0.01, 0.02, 0.08, 0.12); ctx.paint()

TRAIN_S = 0.95       # 200 m train = 700 px; bridge 1400 px = 400 m
def bridge_world(ctx, t, b, nose=None, boat_=True):
    rbgs.paint(ctx, 'bridge')
    if nose is not None:
        train(ctx, nose, BR_Y, TRAIN_S, 1, '#c8382a', t)
    if boat_:
        bob = 5*math.sin(t*2)
        pm = poses_for(b, 'M'); pm['face'] = -1; pm['talk'] = talk_of(b, 'M', t)
        human(ctx, 1480, 930 + bob, 0.34, MEENU, pm, t)
        boat(ctx, 1480, 950 + bob, 0.55)

BK = dict(M=(330, 1150, 0.95), A=(620, 1160, 0.98), AM=(1640, 1150, 0.95))
TIN_X = [880, 1100, 1320]; TIN_Y = 800; TIN_L = ['BANANA', 'JACKFRUIT', 'MIXED']
def bakery4_world(ctx, t, b, hl=None):
    rbgs.paint(ctx, 'bakery')
    pa = poses_for2(b, 'AM'); pa['face'] = -1; pa['talk'] = talk_of(b, 'AM', t)
    if b['spk'] == 'AM': pa.update(arm_r='up', expr='shock')
    human(ctx, *BK['AM'], AMMINI, pa, t)
    H_(ctx, b, t, 'M', MEENU, *BK['M'], 1)
    H_(ctx, b, t, 'A', ARJUN, *BK['A'], 1)
    paint_clip(ctx, 'bakery', 770)
    for k, x in enumerate(TIN_X): tin(ctx, x, TIN_Y, 0.62, TIN_L[k], hl=1.0 if hl == k else 0)

HK = (760, 1040, 0.55)
def munnar_world(ctx, t, b, walk_f=None, up=True):
    rbgs.paint(ctx, 'munnar')
    if walk_f is not None:
        x, y, d = hill_pt(walk_f); s = lerp(0.36, 0.2, walk_f)
        human(ctx, x, y, s, KUTTAN, dict(face=d if up else -d, walk=1.0, expr='smile', arm_l='down', arm_r='down'), t)
        tagb(ctx, x, y - 940*s - 30, '2 KM/HR' if up else '6 KM/HR', 1, '#ffd23f' if up else '#7aff8a', size=30)
        return
    pk = poses_for2(b, 'K'); pk['face'] = 1; pk['talk'] = talk_of(b, 'K', t)
    if b['spk'] == 'K': pk.update(arm_r='point', expr='smile')
    human(ctx, *HK, KUTTAN, pk, t)
    H_(ctx, b, t, 'A', ARJUN, 1120, 1050, 0.6, -1)
    H_(ctx, b, t, 'M', MEENU, 1360, 1055, 0.56, -1)

QZ = dict(A=(260, 1000, 0.62), M=(1660, 1000, 0.6))
def quiz_world(ctx, t, b, opened=(), pick=None, marks=None, coin_in=None):
    rbgs.paint(ctx, 'quiz')
    for k, x in enumerate(BOX_X):
        n = k + 1
        st = 'open' if n in opened else 'closed'
        content = ('coin' if coin_in == n else 'empty') if st == 'open' else None
        lbox(ctx, x, BOX_Y, 0.72, n, st, content, hl=0.6 if pick == n else 0, mark=(marks or {}).get(n, 'pick' if pick == n else None))
    pa = poses_for(b, 'A'); pa['face'] = 1; pa['talk'] = talk_of(b, 'A', t)
    if b['spk'] == 'A': pa.update(arm_r='point', expr='smug')
    human(ctx, *QZ['A'], ARJUN, pa, t)
    pm = poses_for(b, 'M'); pm['face'] = -1; pm['talk'] = talk_of(b, 'M', t)
    if b['spk'] == 'M': pm.update(arm_r='point', expr='laugh')
    human(ctx, *QZ['M'], MEENU, pm, t)

# ------------------------------------------------------------------ answer cards
def bell_row(ctx, n, x0, x1, y, r, p_fn, gap_lab=True, gp=1.0):
    xs = [lerp(x0, x1, k/(n - 1)) for k in range(n)]
    for k in range(n - 1):
        q = gp
        if q > 0 and gap_lab:
            xa, xb = xs[k] + r*0.9, xs[k + 1] - r*0.9
            ctx.move_to(xa, y + r*1.7); ctx.line_to(xb, y + r*1.7); ctx.set_source_rgba(1, 0.82, 0.25, q); ctx.set_line_width(5); ctx.stroke()
            text(ctx, str(k + 1), (xa + xb)/2, y + r*1.7 + 48, 40, '#ffd23f', alpha=q)
    for k, x in enumerate(xs):
        p = p_fn(k)
        if p > 0: bell(ctx, x, y - r*0.4, r/80, 0.0, 0.0)
    return xs

def a1_4(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    if step <= 1:
        ftext(ctx, '6 STRIKES = 5 SECONDS', W/2, 140, 66, '#ffd23f')
        bell_row(ctx, 6, 360, 1560, 430, 70, lambda k: prog(lt_, 0.2 + k*0.25, 0.2), gp=prog(lt_, 2.0, 0.4) if step == 0 else 1.0)
        tagb(ctx, W/2, 720, '6 STRIKES  =  ONLY 5 GAPS', prog(lt_, 3.2 if step == 0 else -1, 0.3), '#ffffff', size=54)
        if step == 1:
            tagb(ctx, W/2, 860, '5 GAPS = 5 SEC   SO   1 GAP = 1 SEC', prog(lt_, 0.5, 0.3), '#7aff8a', size=54)
        return
    ftext(ctx, '12 STRIKES = 11 GAPS', W/2, 140, 66, '#ffd23f')
    bell_row(ctx, 12, 200, 1720, 430, 42, lambda k: prog(lt_, 0.1 + k*0.12, 0.2), gp=prog(lt_, 1.8, 0.4))
    tagb(ctx, W/2, 720, '11 GAPS  ×  1 SEC', prog(lt_, 3.0, 0.3), '#ffffff', size=56)
    green_box(ctx, W/2, 880, 'ANS – 11 SECONDS', prog(lt_, 4.2, 0.35), 62)

def a2_4(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    if step == 0:
        ftext(ctx, 'ON THE WATCH: 6 AM  TO  4 PM', W/2, 140, 62, '#ffd23f')
        wristwatch(ctx, 560, 600, 150, 6, 0); wristwatch(ctx, 1360, 600, 150, 4, 0)
        text(ctx, 'START  6 AM', 560, 930, 46, '#ffffff'); text(ctx, 'NOW  4 PM', 1360, 930, 46, '#ffffff')
        measure(ctx, 780, 1140, 600, '10 HOURS', prog(lt_, 1.5, 0.4), '#7aff8a')
        tagb(ctx, W/2, 1010, '10 HOURS = 600 MIN ON THE WATCH', prog(lt_, 4.0, 0.3), '#ffd23f', size=46)
        return
    ftext(ctx, 'WATCH  vs  REAL TIME', W/2, 140, 66, '#ffd23f')
    rows = [('WATCH 50 MIN', 'REAL 60 MIN'), ('WATCH 5 MIN', 'REAL 6 MIN'), ('WATCH 600 MIN', 'REAL 720 MIN')]
    for j, (a, z) in enumerate(rows):
        if step == 1 and j == 2: break
        p = prog(lt_, 0.3 + j*2.6, 0.35) if (step == 1 or j == 2) else 1.0
        if step == 2 and j == 2: p = prog(lt_, 0.3, 0.35)
        y = 330 + j*170
        tagb(ctx, 640, y, a, p, '#ffffff', size=52); text(ctx, '=', W/2, y + 20, 64, '#ffffff', alpha=min(1, max(0, p)))
        tagb(ctx, 1280, y, z, p, '#7aff8a', size=52)
    if step == 2:
        tagb(ctx, W/2, 860, '720 MIN = 12 HOURS:  6 AM + 12 = 6 PM', prog(lt_, 3.0, 0.3), '#ffffff', size=48)
        green_box(ctx, W/2, 990, 'ANS – 6 PM', prog(lt_, 5.0, 0.35), 58)

def a3_4(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    if step == 0:
        ftext(ctx, 'CHANGE THE SPEED', W/2, 140, 70, '#ffd23f')
        tagb(ctx, W/2, 340, '72 KM/HR = 72,000 M IN 3,600 SEC', prog(lt_, 0.4, 0.3), '#ffffff', size=52)
        tagb(ctx, W/2, 500, '72,000 ÷ 3,600 = 20', prog(lt_, 2.6, 0.3), '#ffffff', size=56)
        tagb(ctx, W/2, 680, 'SPEED – 20 M/SEC', prog(lt_, 4.2, 0.3), '#7aff8a', size=62)
        return
    ftext(ctx, 'NOSE ON  ...  TAIL OFF', W/2, 120, 64, '#ffd23f')
    # schematic: bridge 400 m, train 200 m
    x0, x1 = 360, 1160; y = 520; pxm = (x1 - x0)/400
    ctx.rectangle(x0, y, x1 - x0, 24); ctx.set_source_rgba(*hexc('#8a9ab8')); ctx.fill()
    for k in range(5): ctx.rectangle(x0 + 20 + k*(x1 - x0 - 40)/4, y + 24, 16, 120); ctx.set_source_rgba(*hexc('#6a7a98')); ctx.fill()
    ctx.rectangle(0, y + 144, W, 140); ctx.set_source_rgba(0.2, 0.4, 0.7, 0.4); ctx.fill()
    measure(ctx, x0, x1, y + 200, 'BRIDGE 400 M', 1.0, '#ffffff')
    if step == 1:
        f = sprog(lt_, 1.0, 6.0); nose = lerp(x0, x1 + 200*pxm, f)
    else:
        nose = x1 + 200*pxm
    ctx.save(); ctx.rectangle(0, 0, W, H); ctx.clip()
    tl_ = nose - 200*pxm
    rrect(ctx, tl_, y - 70, 200*pxm, 66, 12); ctx.set_source_rgba(*hexc('#c8382a')); ctx.fill()
    for k in range(8): rrect(ctx, tl_ + 14 + k*48, y - 58, 30, 24, 4); ctx.set_source_rgba(*hexc('#cfe8ff')); ctx.fill()
    ctx.restore()
    measure(ctx, tl_, nose, y - 130, 'TRAIN 200 M', 1.0, '#ff9a8a')
    if step == 2:
        measure(ctx, x0, nose, 860, 'NOSE RUNS 400 + 200 = 600 M', prog(lt_, 0.5, 0.4), '#7aff8a')
        tagb(ctx, W/2, 970, '600 ÷ 20 = 30', prog(lt_, 3.0, 0.3), '#ffffff', size=50)
        green_box(ctx, 1500, 300, 'ANS – 30 SEC', prog(lt_, 4.6, 0.35), 58)

def a4_4(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, 'EVERY LABEL IS WRONG', W/2, 120, 66, '#ffd23f')
    xs = [560, 960, 1360]
    for k, x in enumerate(xs):
        chip = None; hl = 0.0; wrong = 1.0
        if k == 2: hl = 1.0 if step >= 0 else 0
        if k == 2 and (step >= 1 or lt_ > 3.0): chip = 'B'
        tin(ctx, x, 760, 1.35, TIN_L[k], hl=hl if k == 2 else 0, opened=(k == 2), chip=chip, wrong=wrong)
    if step == 0:
        tagb(ctx, xs[2], 870, 'NOT MIXED: ONLY 1 KIND', prog(lt_, 1.0, 0.3), '#ffffff', size=36)
    if step >= 1:
        tagb(ctx, xs[2], 870, 'REALLY: BANANA', prog(lt_, 0.8 if step == 1 else -1, 0.3), '#7aff8a', size=40)
    if step == 2:
        tagb(ctx, xs[1], 870, 'REALLY: MIXED', prog(lt_, 1.0, 0.3), '#c89aff', size=40)
        tagb(ctx, xs[0], 870, 'REALLY: JACKFRUIT', prog(lt_, 3.4, 0.3), '#ffb060', size=40)
        green_box(ctx, W/2, 1000, 'ANS – PICK FROM THE "MIXED" TIN', prog(lt_, 5.0, 0.35), 50)

def a5_4(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, 'AVERAGE SPEED = TOTAL KM ÷ TOTAL HOURS', W/2, 120, 54, '#ffd23f')
    rows = [('UP', '6 KM', '2 KM/HR', '3 HOURS', '#ffd23f'), ('DOWN', '6 KM', '6 KM/HR', '1 HOUR', '#7aff8a')]
    for j, (a, d_, v, h, col) in enumerate(rows):
        if j > step: break
        p = prog(lt_, 0.3, 0.3) if j == step else 1.0
        y = 330 + j*170
        tagb(ctx, 330, y, a, p, col, size=52); tagb(ctx, 680, y, d_, p, '#ffffff', size=50); tagb(ctx, 1080, y, v, p, '#9ac0ff', size=50)
        tagb(ctx, 1540, y, h, prog(lt_, 2.4, 0.3) if j == step else 1.0, col, size=54)
    if step == 2:
        tagb(ctx, W/2, 720, 'TOTAL: 12 KM IN 4 HOURS', prog(lt_, 0.4, 0.3), '#ffffff', size=56)
        tagb(ctx, W/2, 850, '12 ÷ 4 = 3', prog(lt_, 3.0, 0.3), '#ffffff', size=56)
        green_box(ctx, W/2, 990, 'ANS – 3 KM/HR', prog(lt_, 5.0, 0.35), 58)

def a6_4(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, 'MEENU PICKS BOX 1: 3 POSSIBLE WORLDS', W/2, 100, 54, '#ffd23f')
    for j in range(3):
        gold = j + 1; y = 300 + j*220
        if step < j + 1 and step != 4 and not (step == 0): continue
        p = 1.0 if step in (0, 4) or j + 1 < step else prog(lt_, 0.2, 0.3)
        if step == 0: p = prog(lt_, 0.4 + j*0.6, 0.3)
        if p <= 0: continue
        tagb(ctx, 260, y, f'GOLD IN {gold}', p, '#ffd23f', size=42)
        for k in range(3):
            n = k + 1; x = 600 + k*230
            opened = (step >= 1 and j + 1 <= max(step, 1) and step != 0) and (n != 1 and n != gold and (gold != 1 or n == 3))
            ctx.save(); ctx.translate(x, y + 90); ctx.scale(0.42, 0.42)
            lbox(ctx, 0, 0, 1.0, n, 'open' if opened else 'closed', 'empty' if opened else None, hl=0.8 if (n == gold and step != 0) else 0)
            ctx.restore()
            if n == gold and step != 0: coin(ctx, x + 70, y - 20, 22, glint=t*3)
        if step >= j + 1 or step == 4:
            q = prog(lt_, 1.6, 0.3) if j + 1 == step else 1.0
            stay_w = gold == 1
            tagb(ctx, 1420, y, 'STAY: WIN' if stay_w else 'STAY: LOSE', q, '#7aff8a' if stay_w else '#ff8a7a', size=38)
            tagb(ctx, 1700, y, 'SWITCH: WIN' if not stay_w else 'SWITCH: LOSE', q, '#7aff8a' if not stay_w else '#ff8a7a', size=38)
    if step == 4:
        tagb(ctx, W/2, 960, 'STAY WINS 1 OF 3  •  SWITCH WINS 2 OF 3', prog(lt_, 0.4, 0.3), '#ffffff', size=46)
        green_box(ctx, W/2, 830, 'ANS – SWITCH!', prog(lt_, 3.0, 0.35), 56)

def red(ctx):
    card(ctx, 'card_red'); ftext(ctx, 'WHY PEOPLE GET IT WRONG', W/2, 150, 60, '#ff8a7a')

def wrong_lines(lines, xm=None):
    def d(c, lt_):
        red(c)
        for k, (s, col, at) in enumerate(lines):
            tagb(c, W/2, 330 + k*170, s, prog(lt_, at, 0.3), col, size=52)
        if xm: xmark(c, xm, 330, 46, prog(lt_, 1.2, 0.3))
    return d

WRONG = {
 'wrong1': wrong_lines([('"10 SECONDS"', '#ffffff', 0.4), ('6 STRIKES = 5 GAPS', '#3fe08a', 2.4), ('12 STRIKES = 11 GAPS', '#3fe08a', 4.0)], 1250),
 'wrong2': wrong_lines([('"4 PM + 10 × 10 MIN = 5:40 PM"', '#ffffff', 0.4), ('IT LOSES 10 MIN EVERY REAL HOUR', '#3fe08a', 2.5), ('12 REAL HOURS PASSED = 6 PM', '#3fe08a', 5.0)], 1560),
 'wrong3': wrong_lines([('"400 ÷ 20 = 20 SECONDS"', '#ffffff', 0.4), ('THE TRAIN IS 200 M LONG TOO', '#3fe08a', 3.6), ('400 + 200 = 600 M', '#3fe08a', 5.6)], 1500),
 'wrong4': wrong_lines([('PICK FROM "BANANA" TIN: GET BANANA?', '#ffffff', 0.4), ('IT COULD STILL BE THE MIXED TIN', '#ff8a7a', 3.0), ('ONLY THE "MIXED" TIN IS SURE', '#3fe08a', 6.0)]),
 'wrong5': wrong_lines([('"(2 + 6) ÷ 2 = 4"', '#ffffff', 0.4), ('3 HOURS UP, ONLY 1 HOUR DOWN', '#3fe08a', 2.0), ('THE SLOW PART COUNTS MORE', '#3fe08a', 3.8)], 1400),
 'wrong6': wrong_lines([('"2 BOXES LEFT = 50 : 50"', '#ffffff', 0.4), ('THE HOST KNOWS WHERE THE GOLD IS', '#3fe08a', 3.0), ('HE NEVER OPENS THE GOLD BOX', '#3fe08a', 5.5)], 1450),
}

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
    # R1 church bell
    if name.startswith('ch_') or name == 'q1':
        cx, cy, r = CLOCK
        cams = {'ch_wide': [(960, 540, 1.0)], 'ch_pan': [(960, 700, 1.4), (960, 360, 1.5)], 'ch_clock': [(960, 280, 2.6), (960, 300, 2.0)],
                'ch_clock6': [(960, 260, 2.4)], 'ch_strike': [(960, 300, 1.6), (960, 540, 1.0)],
                'ch_meenu': [face_cam(MEENU, *CH['M'], z=3.2), (1420, 860, 2.0)], 'ch_two': [(1400, 860, 1.7)], 'q1': [(960, 540, 1.0)]}[name]
        ring = name in ('ch_clock6', 'ch_strike') and lt_ < 5.5
        if name == 'q1':
            return (lambda c: (church4_world(c, t, b), c.set_source_rgba(0, 0, 0, 0.55), c.paint(), q_overlay(c, [('6 STRIKES TAKE 5 SECONDS', '#ffffff'), ('SAME GAP BETWEEN STRIKES', '#7ab8ff'), ('12 STRIKES TAKE ? SECONDS', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        def d(c):
            church4_world(c, t, b, lt_, ring=ring)
            if name == 'ch_clock6': tagb(c, 960, 470, 'STRIKE ' + str(min(6, int(lt_) + 1)), 1, '#ffd23f', size=34)
            if name == 'ch_two' and b['spk'] == 'M': tagb(c, 1420, 640, 'FIRST TO LAST: 5 SEC', 1, '#7aff8a', size=36)
        return d, cams
    if name == 'a1': return (lambda c: a1_4(c, t, lt_, st)), None
    # R2 watch
    if name.startswith('watch'):
        def d(c):
            card(c, 'card_blue')
            if name == 'watch': wristwatch(c, W/2, 540, 230, 10, 10); tagb(c, W/2, 960, "GRANDPA'S OLD WATCH", prog(lt_, 0.3, 0.3), '#ffd23f', size=50)
            elif name == 'watch_slow':
                m = (lt_*8) % 60
                wristwatch(c, 620, 540, 220, 1, m, slow=True); clock_face(c, 1350, 540, 220, 1, (lt_*9.6) % 60)
                text(c, 'WATCH', 620, 900, 46, '#ff8a7a'); text(c, 'REAL TIME', 1350, 900, 46, '#7aff8a')
                tagb(c, W/2, 130, '1 REAL HOUR = ONLY 50 MIN ON THE WATCH', prog(lt_, 0.4, 0.3), '#ffd23f', size=46)
            elif name == 'watch6': wristwatch(c, W/2, 540, 230, 6, 0); tagb(c, W/2, 960, 'SET RIGHT AT 6:00 AM', prog(lt_, 0.3, 0.3), '#7aff8a', size=50)
            elif name == 'watch4': wristwatch(c, W/2, 540, 230, 4, 0); tagb(c, W/2, 960, 'WATCH SAYS 4:00 PM', prog(lt_, 0.3, 0.3), '#ffd23f', size=50)
        return d, None
    if name.startswith('rm_') or name == 'q2':
        cams = {'rm_wide': [(960, 540, 1.0), (900, 560, 1.15)], 'rm_babu': [face_cam(BABU, *RM['B']), (1020, 700, 1.6)], 'rm_two': [(780, 640, 1.35)],
                'rm_radio': [(700, 760, 1.6), (960, 540, 1.05)], 'q2': [(960, 540, 1.0)]}[name]
        if name == 'q2':
            return (lambda c: (room4_world(c, t, b), c.set_source_rgba(0, 0, 0, 0.55), c.paint(), q_overlay(c, [('1 REAL HOUR = 50 MIN ON THE WATCH', '#ffffff'), ('SET RIGHT AT 6:00 AM', '#7aff8a'), ('WATCH SAYS 4 PM. REAL TIME?', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        return (lambda c: room4_world(c, t, b, radio=(name == 'rm_radio'))), cams
    if name == 'a2': return (lambda c: a2_4(c, t, lt_, st)), None
    # R3 bridge
    if name.startswith('br_') or name == 'q3':
        cams = {'br_wide': [(960, 540, 1.0)], 'br_pan': [(500, 520, 1.6), (1400, 520, 1.6)], 'br_close': [(960, 560, 2.0)], 'br_len': [(960, 540, 1.0)],
                'br_train': [(700, 470, 1.5), (1000, 500, 1.2)], 'br_trainlen': [(960, 540, 1.0)], 'br_meenu': [face_cam(MEENU, 1480, 930, 0.34, z=3.4), (1480, 860, 2.2)],
                'br_wide2': [(960, 540, 1.0)], 'q3': [(960, 540, 1.0)]}[name]
        nose = None
        if name == 'br_train': nose = lerp(-100, 900, clamp(lt_/max(dur, 1)))
        if name == 'br_trainlen': nose = 1100
        if name == 'br_wide2': nose = lerp(BR_X0 - 50, BR_X1 + 700, clamp(lt_/max(dur, 1)))
        if name == 'q3':
            return (lambda c: (bridge_world(c, t, b, 700), c.set_source_rgba(0, 0, 0, 0.55), c.paint(), q_overlay(c, [('BRIDGE 400 M • TRAIN 200 M', '#ffffff'), ('SPEED 72 KM/HR', '#7ab8ff'), ('ENGINE ON ... LAST COACH OFF = ? SEC', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        def d(c):
            bridge_world(c, t, b, nose)
            if name == 'br_len': measure(c, BR_X0, BR_X1, BR_Y - 230, 'BRIDGE – 400 M', prog(lt_, 0.2, 0.6), '#ffffff')
            if name == 'br_trainlen': measure(c, 1100 - 700, 1100, BR_Y - 230, 'TRAIN – 200 M', prog(lt_, 0.2, 0.6), '#ff9a8a')
            if name == 'br_train': tagb(c, nose - 300, BR_Y - 220, 'SPEED – 72 KM/HR', 1, '#ffd23f', size=36)
        return d, cams
    if name == 'a3': return (lambda c: a3_4(c, t, lt_, st)), None
    # R4 tins
    if name.startswith('bk_') or name == 'q4' or name == 'tins_card':
        if name == 'tins_card':
            def d(c):
                card(c, 'card_blue')
                for k, (x, lab) in enumerate(((560, 'ONLY BANANA'), (960, 'ONLY JACKFRUIT'), (1360, 'MIXED'))):
                    p = prog(lt_, 0.3 + k*1.8, 0.35)
                    if p <= 0: continue
                    rrect(c, x - 170, 300, 340, 360, 30); c.set_source_rgba(1, 1, 1, 0.08*min(1, p)); c.fill()
                    for j in range(7):
                        kind = 'B' if k == 0 else ('J' if k == 1 else ('B' if j % 2 else 'J'))
                        chip_icon(c, x - 100 + (j % 3)*100, 380 + (j // 3)*110, 38, kind)
                    tagb(c, x, 760, lab, min(1, p), '#ffd23f', size=40)
            return d, None
        cams = {'bk_wide': [(960, 540, 1.0)], 'bk_tins': [(1100, 700, 2.2), (1100, 720, 1.7)], 'bk_ammini': [face_cam(AMMINI, *BK['AM'], z=2.2), (1560, 600, 1.6)],
                'bk_meenu': [face_cam(MEENU, *BK['M'], z=2.2), (420, 600, 1.6)], 'q4': [(960, 540, 1.0)]}[name]
        if name == 'q4':
            return (lambda c: (bakery4_world(c, t, b), c.set_source_rgba(0, 0, 0, 0.55), c.paint(), q_overlay(c, [('3 TINS • EVERY LABEL IS WRONG', '#ff8a7a'), ('NO PEEKING • TAKE OUT JUST 1 CHIP', '#ffffff'), ('FROM WHICH TIN?', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        def d(c):
            bakery4_world(c, t, b)
            if name == 'bk_tins' and b['spk'] == 'AM': tagb(c, 1100, 450, 'ALL 3 LABELS WRONG!', 1, '#ff8a7a', size=34)
            if name == 'bk_tins' and b['spk'] == 'N' and 'tins_card' not in b['shots'] and not b.get('badge'): tagb(c, 1100, 450, '1 TIN • 1 CHIP • NO PEEKING', 1, '#ffd23f', size=32)
        return d, cams
    if name == 'a4': return (lambda c: a4_4(c, t, lt_, st)), None
    # R5 Munnar
    if name.startswith('hl_') or name == 'q5':
        cams = {'hl_wide': [(960, 540, 1.0)], 'hl_pan': [(600, 760, 1.5), (1400, 400, 1.6)], 'hl_kuttan': [face_cam(KUTTAN, *HK, z=2.6), (760, 860, 1.8)],
                'hl_up': [(700, 700, 1.25)], 'hl_up2': [(1100, 450, 1.4)], 'hl_down': [(900, 600, 1.15)], 'hl_two': [(1000, 860, 1.5)], 'q5': [(960, 540, 1.0)]}[name]
        if name == 'q5':
            return (lambda c: (munnar_world(c, t, b), c.set_source_rgba(0, 0, 0, 0.55), c.paint(), q_overlay(c, [('6 KM UP AT 2 KM/HR', '#ffd23f'), ('6 KM DOWN AT 6 KM/HR', '#7aff8a'), ('AVERAGE SPEED FOR THE WHOLE TRIP?', '#ffffff')], lt_))), [(960, 540, 1.0)]
        wf = None; up = True
        if name == 'hl_up': wf = 0.05 + 0.45*clamp(lt_/max(dur, 1))
        if name == 'hl_up2': wf = 0.5 + 0.45*clamp(lt_/max(dur, 1))
        if name == 'hl_down': wf = 0.95 - 0.9*clamp(lt_/max(dur, 1)); up = False
        def d(c):
            munnar_world(c, t, b, wf, up)
            if name == 'hl_up': tagb(c, 700, 300, 'PATH – 6 KM', 1, '#ffffff', size=40)
            if name == 'hl_two' and b['spk'] == 'K': tagb(c, 760, 560, '(2 + 6) ÷ 2 = 4 ?', 1, '#ff8a7a', size=40)
        return d, cams
    if name == 'a5': return (lambda c: a5_4(c, t, lt_, st)), None
    # R6 quiz
    if name.startswith('qz_') or name == 'q6':
        pick = 1 if b.get('pick') else None
        opened = (3,) if b.get('open3') else ()
        cams = {'qz_wide': [(960, 540, 1.0)], 'qz_pan': [(600, 620, 1.5), (1300, 620, 1.5)], 'qz_boxes': [(960, 760, 1.6)], 'qz_coin': [(960, 700, 1.4)],
                'qz_arjun': [face_cam(ARJUN, *QZ['A'], z=2.6), (300, 760, 1.7)], 'qz_meenu': [face_cam(MEENU, *QZ['M'], z=2.6), (1640, 760, 1.7)],
                'qz_two': [(960, 600, 1.15)], 'qz_pick': [(800, 760, 1.6)], 'qz_rule': [(960, 540, 1.0)], 'qz_open': [(1280, 740, 1.9), (1120, 740, 1.5)], 'q6': [(960, 540, 1.0)]}[name]
        if name == 'q6':
            return (lambda c: (quiz_world(c, t, b, opened, pick), c.set_source_rgba(0, 0, 0, 0.55), c.paint(), q_overlay(c, [('MEENU PICKED BOX 1', '#ff9ad0'), ('HOST KNOWS • OPENED EMPTY BOX 3', '#ffffff'), ('STAY WITH 1 OR SWITCH TO 2?', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        def d(c):
            if name == 'qz_coin':
                quiz_world(c, t, b)
                for k, x in enumerate(BOX_X):
                    tagb(c, x, 560, 'GOLD' if k == 1 else 'EMPTY', prog(lt_, 0.4 + k*0.4, 0.3) if False else 0, '#ffd23f')
                coin(c, 960, 520, 60, glint=t*3); tagb(c, 960, 420, '1 GOLD COIN • 2 EMPTY', 1, '#ffd23f', size=40)
                text(c, '?', 640, 560, 90, '#ffffff'); text(c, '?', 1280, 560, 90, '#ffffff')
                return
            quiz_world(c, t, b, opened if (name != 'qz_open' or lt_ > 1.0) else (), pick)
            if name == 'qz_rule': tagb(c, 960, 380, 'HOST ALWAYS OPENS AN EMPTY BOX', prog(lt_, 0.3, 0.3), '#ffd23f', size=44)
            if name == 'qz_open' and lt_ > 1.0: tagb(c, BOX_X[2], 480, 'BOX 3: EMPTY!', 1, '#ff8a7a', size=40)
            if name == 'qz_two' and b.get('open3') and b['spk'] == 'A': tagb(c, 960, 380, 'SWITCH TO BOX 2?', 1, '#ffd23f', size=48)
        return d, cams
    if name == 'a6': return (lambda c: a6_4(c, t, lt_, st)), None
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
