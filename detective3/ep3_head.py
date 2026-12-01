"""Detective Arjun episode 3 renderer (16:9 long video, 1920x1080).
Episode: Who Stole the School Trophy?  Culprit: Sajeev the PT teacher (key-box code + muddy studded print + lied about leaving the shed; watchman at the gate at 9:00).
Same shot system as det/ep.py (episode 1). python3 ep2.py stills | audio | video <part> <nparts> | final <n>"""
import sys, os, math, json, random, subprocess
import numpy as np, soundfile as sf, cairo
sys.path.insert(0, '/home/claude'); sys.path.insert(0, '/home/claude/ml'); sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/det'); sys.path.insert(0, '/home/claude/det3')
from chars import human, geo, ARJUN, MEENU, POLICE, THOMAS, KUNJAPPAN, LATHA, SAJEEV, VINOD, MAMMU, hexc, mix, lt, dk, shade, vshade, ellipse, rrect, outline
import bgs, bgs3
from bgs import lin, rad, glow, W, H
from bgs3 import OFF_FLOOR as FLOOR, EXT_FLOOR, WIN, CAB, trophy, goalpost
from wd import text, text_w
from pz import voice, wav_dur, clamp, prog, sprog, back, lerp, sfx2
import audio as A
from script3 import B, SPK, SECTIONS
SR = 44100
OUT = '/home/claude/det3/out'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Who_Stole_the_School_Trophy_YouTube'
SW = 0.62
SPEC = {'A': ARJUN, 'M': MEENU, 'T': THOMAS, 'K': KUNJAPPAN, 'L': LATHA, 'S': SAJEEV, 'V': VINOD, 'Q': MAMMU, 'P': POLICE}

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

# ------------------------------------------------------------------ small helpers
def marker(ctx, x, y, n, label=None, p=1.0, side=1):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(clamp(p)); ctx.scale(sc, sc)
    ctx.arc(0, 0, 30, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1e6ae8')); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(5); ctx.stroke()
    text(ctx, str(n), 0, 12, 34, '#ffffff')
    if label:
        w = text_w(ctx, label, 28) + 30
        bx = 40 if side > 0 else -40 - w
        rrect(ctx, bx, -24, w, 48, 10); ctx.set_source_rgba(0.04, 0.08, 0.2, 0.85); ctx.fill()
        text(ctx, label, bx + w/2, 10, 28, '#ffffff')
    ctx.restore()

def xmark(ctx, x, y, r, p):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(back(clamp(p)), back(clamp(p)))
    ctx.set_source_rgba(*hexc('#e8283a')); ctx.set_line_width(r*0.28); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-r, -r); ctx.line_to(r, r); ctx.move_to(r, -r); ctx.line_to(-r, r); ctx.stroke(); ctx.restore()

def tick(ctx, x, y, r, p):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(back(clamp(p)), back(clamp(p)))
    ctx.set_source_rgba(*hexc('#2ad06a')); ctx.set_line_width(r*0.3); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-r, 0); ctx.line_to(-r*0.25, r*0.7); ctx.line_to(r, -r*0.8); ctx.stroke(); ctx.restore()

def green_box(ctx, x, y, w, h, p):
    if p <= 0: return
    ctx.save(); ctx.set_source_rgba(*hexc('#2ad06a', clamp(p))); ctx.set_line_width(10); rrect(ctx, x, y, w, h, 18); ctx.stroke(); ctx.restore()

def rain(ctx, t, a=0.35, n=170, seed=3):
    rnd = random.Random(seed); ctx.set_line_width(2)
    for k in range(n):
        x0 = rnd.uniform(-200, W + 100); sp = rnd.uniform(900, 1400); ph = rnd.uniform(0, H)
        y = (ph + t*sp) % (H + 200) - 100; x = x0 + (y)*0.18
        ctx.move_to(x, y); ctx.line_to(x + 7, y + 38); ctx.set_source_rgba(0.75, 0.82, 1, a*rnd.uniform(0.5, 1)); ctx.stroke()
