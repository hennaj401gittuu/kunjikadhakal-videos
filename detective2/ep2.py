"""Detective Arjun episode 2 renderer (16:9 long video, 1920x1080).
Episode: Who Stole the Wedding Gold?  Culprit: Shibu the photographer (saw the key hidden + sock print + fake 10:05 photo with lights on).
Same shot system as det/ep.py (episode 1). python3 ep2.py stills | audio | video <part> <nparts> | final <n>"""
import sys, os, math, json, random, subprocess
import numpy as np, soundfile as sf, cairo
sys.path.insert(0, '/home/claude'); sys.path.insert(0, '/home/claude/ml'); sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/det'); sys.path.insert(0, '/home/claude/det2')
from chars import human, geo, ARJUN, MEENU, POLICE, SARASWATHI, KUNJAMMA, SHIBU, ANU, BABU, hexc, mix, lt, dk, shade, vshade, ellipse, rrect, outline
import bgs, bgs2
from bgs import lin, rad, glow, W, H
from bgs2 import ROOM_FLOOR as FLOOR
from wd import text, text_w
from pz import voice, wav_dur, clamp, prog, sprog, back, lerp, sfx2
import audio as A
from script import B, SPK, SECTIONS
SR = 44100
OUT = '/home/claude/det2/out'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Who_Stole_the_Wedding_Gold_YouTube'
SW = 0.62
SPEC = {'A': ARJUN, 'M': MEENU, 'X': SARASWATHI, 'K': KUNJAMMA, 'S': SHIBU, 'U': ANU, 'B': BABU, 'P': POLICE}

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

BLACK = dict(SHIBU, name='SHADOW', skin='#06060c', hair='#06060c', top_col='#06060c', shirt='#06060c', bot_col='#06060c', camera=False, stache=None, shoe='socks_dark')

def gold_chain(ctx, x, y, s=1.0, t=0.0, glint=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for r, w in ((90, 7), (70, 6)):
        ctx.save(); ctx.scale(1, 0.75); ctx.arc(0, 0, r, 0.15*math.pi, 0.85*math.pi); ctx.restore()
        ctx.set_source(lin(ctx, -r, 0, r, 0, [(0, '#fff0a0'), (0.5, '#e8b830'), (1, '#9a6a10')])); ctx.set_line_width(w); ctx.stroke()
    ctx.move_to(-30, 62); ctx.line_to(0, 100); ctx.line_to(30, 62); ctx.close_path(); ctx.set_source(lin(ctx, -30, 60, 30, 100, [(0, '#ffe890'), (1, '#b07a18')])); ctx.fill()
    ctx.arc(0, 78, 9, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d0203a')); ctx.fill()
    if glint:
        g = (t*0.7) % 1.0; gx = -80 + g*160
        ctx.save(); ctx.translate(gx, 40)
        for a in (0, math.pi/2):
            ctx.save(); ctx.rotate(a + 0.6); ctx.move_to(-16, 0); ctx.line_to(0, -2.5); ctx.line_to(16, 0); ctx.line_to(0, 2.5); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill(); ctx.restore()
        ctx.restore()
    ctx.restore()

def bangles(ctx, x, y, s=1.0):
    for k in range(3):
        ctx.save(); ctx.translate(x + k*36*s, y); ctx.scale(1, 0.5); ctx.arc(0, 0, 26*s, 0, 2*math.pi); ctx.restore()
        ctx.set_source_rgba(*hexc('#e8b830')); ctx.set_line_width(6*s); ctx.stroke()

# ------------------------------------------------------------------ room props
ALM = (170, 330, 380, 650)   # x, y, w, h (bottom = FLOOR)
CLOCK = (800, 235)
CS = 0.8
def almirah(ctx, t, open_=False, box='full'):
    x, y, w, h = ALM
    ctx.rectangle(x, y, w, h); ctx.set_source(lin(ctx, x, 0, x + w, 0, [(0, '#7a4424'), (0.5, '#9a5a32'), (1, '#4a2410')])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
    rrect(ctx, x - 14, y - 24, w + 28, 30, 5); ctx.set_source(lin(ctx, 0, y - 24, 0, y + 6, [(0, '#a86a40'), (1, '#5a3218')])); ctx.fill()
    if not open_:
        for k in range(2):
            dx = x + 16 + k*(w/2 - 8)
            rrect(ctx, dx, y + 20, w/2 - 24, h - 60, 6); ctx.set_source_rgba(0, 0, 0, 0.22); ctx.set_line_width(4); ctx.stroke()
            rrect(ctx, dx + 24, y + 60, w/2 - 72, h/2 - 100, 8); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.stroke()
            rrect(ctx, dx + 24, y + h/2, w/2 - 72, h/2 - 120, 8); ctx.stroke()
        rrect(ctx, x + w/2 - 18, y + h*0.42, 36, 60, 6); ctx.set_source(lin(ctx, 0, y + h*0.42, 0, y + h*0.42 + 60, [(0, '#ffe08a'), (1, '#9a6a14')])); ctx.fill()
        ctx.arc(x + w/2, y + h*0.42 + 22, 5, 0, 2*math.pi); ctx.set_source_rgba(0.1, 0.05, 0, 1); ctx.fill()
    else:
        ctx.rectangle(x + 12, y + 12, w - 24, h - 30); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#2a160a'), (1, '#140a04')])); ctx.fill()
        for k, sy in enumerate((y + 200, y + 400)):
            ctx.rectangle(x + 12, sy, w - 24, 12); ctx.set_source_rgba(*hexc('#6a3a1e')); ctx.fill()
        for k, (cc) in enumerate(('#c83a5a', '#2a8a7a', '#e8a83a', '#6a4aa8')):  # folded sarees
            rrect(ctx, x + 30 + k*80, y + 340 + (k % 2)*6, 70, 60, 6); ctx.set_source(lin(ctx, 0, y + 340, 0, y + 400, [(0, lt(cc, 0.1)), (1, dk(cc, 0.2))])); ctx.fill()
        # open red jewel box on the top shelf
        bx, by = x + w/2, y + 200
        rrect(ctx, bx - 70, by - 50, 140, 50, 6); ctx.set_source(lin(ctx, 0, by - 50, 0, by, [(0, '#c8203a'), (1, '#6a0a18')])); ctx.fill()
        ctx.move_to(bx - 70, by - 50); ctx.line_to(bx - 60, by - 120); ctx.line_to(bx + 80, by - 120); ctx.line_to(bx + 70, by - 50); ctx.close_path(); ctx.set_source_rgba(*hexc('#9a1028')); ctx.fill()
        rrect(ctx, bx - 60, by - 44, 120, 32, 4); ctx.set_source_rgba(*hexc('#f0e0c0')); ctx.fill()
        if box == 'full': gold_chain(ctx, bx, by - 60, 0.4, t)
        # doors swung open
        for sd in (-1, 1):
            dx = x if sd < 0 else x + w
            ctx.move_to(dx, y); ctx.line_to(dx + sd*110, y - 30); ctx.line_to(dx + sd*110, y + h + 10); ctx.line_to(dx, y + h); ctx.close_path()
            ctx.set_source(lin(ctx, dx, 0, dx + sd*110, 0, [(0, '#5a3018'), (1, '#9a5a32')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.5)
    ctx.rectangle(x, y + h - 18, w, 18); ctx.set_source_rgba(*hexc('#3a1c0c')); ctx.fill()

def wall_clock(ctx, t, crooked=True, key_show=False):
    cx, cy = CLOCK
    if crooked:  # dust-free patch where the clock used to hang straight
        ctx.save(); ctx.translate(cx, cy); ctx.scale(CS, CS)
        rrect(ctx, -74, -104, 148, 330, 10); ctx.set_source_rgba(1, 0.98, 0.9, 0.55); ctx.fill()
        ctx.set_source_rgba(0.45, 0.38, 0.28, 0.35); ctx.set_line_width(4); rrect(ctx, -74, -104, 148, 330, 10); ctx.stroke(); ctx.restore()
    ctx.save(); ctx.translate(cx, cy); ctx.scale(CS, CS); ctx.rotate(0.13 if crooked else 0.0)
    if key_show:
        ctx.save(); ctx.translate(40, 230); ctx.rotate(0.3)
        ctx.arc(0, 0, 14, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e8b84a')); ctx.set_line_width(7); ctx.stroke()
        ctx.rectangle(12, -5, 60, 10); ctx.fill(); ctx.rectangle(56, 5, 8, 12); ctx.fill(); ctx.restore()
    rrect(ctx, -70, -100, 140, 320, 14); ctx.set_source(lin(ctx, -70, 0, 70, 0, [(0, '#6a3a1a'), (0.5, '#9a5a2a'), (1, '#4a2410')])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
    ctx.move_to(-80, -100); ctx.line_to(0, -150); ctx.line_to(80, -100); ctx.close_path(); ctx.set_source_rgba(*hexc('#5a3018')); ctx.fill()
    ctx.arc(0, -30, 54, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f6f0de')); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#c8a050')); ctx.set_line_width(6); ctx.stroke()
    for k in range(12):
        a = k*math.pi/6; ctx.move_to(math.sin(a)*42, -30 - math.cos(a)*42); ctx.line_to(math.sin(a)*50, -30 - math.cos(a)*50)
    ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.set_line_width(3); ctx.stroke()
    mins = 20 + t/60.0  # around 11:20 in the investigation
    ha = (11 + mins/60)*math.pi/6; ma = mins*math.pi/30
    ctx.move_to(0, -30); ctx.line_to(math.sin(ha)*26, -30 - math.cos(ha)*26); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(0, -30); ctx.line_to(math.sin(ma)*40, -30 - math.cos(ma)*40); ctx.set_line_width(3); ctx.stroke()
    rrect(ctx, -40, 40, 80, 160, 8); ctx.set_source_rgba(0.85, 0.9, 1, 0.15); ctx.fill()
    sw_ = 0.35*math.sin(t*math.pi)
    ctx.save(); ctx.translate(0, 45); ctx.rotate(sw_)
    ctx.move_to(0, 0); ctx.line_to(0, 120); ctx.set_source_rgba(*hexc('#c8a050')); ctx.set_line_width(4); ctx.stroke()
    ctx.arc(0, 130, 16, 0, 2*math.pi); ctx.set_source(lin(ctx, -16, 0, 16, 0, [(0, '#ffe08a'), (1, '#9a6a14')])); ctx.fill(); ctx.restore()
    ctx.restore()

def powder(ctx, t, print_=True, tin=True):
    x, y = 1300, 1010
    ellipse(ctx, x, y + 10, 210, 42); ctx.set_source_rgba(0.98, 0.97, 0.95, 0.92); ctx.fill()
    for k in range(14):
        ellipse(ctx, x - 200 + k*30, y + 10 + 30*math.sin(k*1.7), 22, 8); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
    if print_:
        ctx.save(); ctx.translate(x + 20, y + 12); ctx.scale(0.42, 0.13); sock_shape(ctx); ctx.set_source_rgba(*hexc('#8a2a22', 0.85)); ctx.fill(); ctx.restore()
    if tin:
        ctx.save(); ctx.translate(x - 230, y - 4); ctx.rotate(-1.35)
        rrect(ctx, -26, -50, 52, 100, 10); ctx.set_source(lin(ctx, -26, 0, 26, 0, [(0, '#f8c8d8'), (1, '#c87a98')])); ctx.fill_preserve(); outline(ctx, 2, 0.4)
        ctx.rectangle(-26, -50, 52, 16); ctx.set_source_rgba(*hexc('#e0e0e8')); ctx.fill(); ctx.restore()

def sock_shape(ctx):
    ctx.move_to(0, -150); ctx.curve_to(60, -150, 68, -90, 64, -30); ctx.curve_to(60, 30, 48, 60, 44, 100); ctx.curve_to(40, 150, 20, 165, 0, 165)
    ctx.curve_to(-22, 165, -40, 150, -44, 100); ctx.curve_to(-50, 50, -64, 10, -62, -40); ctx.curve_to(-58, -110, -40, -150, 0, -150); ctx.close_path()

def gold_on_bed(ctx, t):
    rrect(ctx, 1690, 735, 250, 30, 6); ctx.set_source_rgba(*hexc('#b8102a')); ctx.fill()
    for k in range(3): gold_chain(ctx, 1740 + k*75, 690, 0.32, t + k*0.3)
    bangles(ctx, 1730, 760, 0.6)

# ------------------------------------------------------------------ worlds
def room_world(ctx, t, b, lit=True, who=(), poses=None, pos=None, state='after', extra=()):
    """state: 'before' (flashback: almirah shut, clock straight, gold on the bed) | 'after' (theft done)"""
    bgs.paint(ctx, 'room' if lit else 'room_dark')
    before = state == 'before'
    ctx.save()
    if not lit: ctx.push_group()
    wall_clock(ctx, t, crooked=not before, key_show=('key' in extra))
    almirah(ctx, t, open_=(not before) and ('shut' not in extra), box='empty')
    if not before and 'nopowder' not in extra: powder(ctx, t)
    if before: gold_on_bed(ctx, t)
    if not lit:
        ctx.pop_group_to_source(); ctx.paint_with_alpha(0.22)
    ctx.restore()
    poses = poses or {}; pos = pos or {}
    base = {'X': 640, 'A': 900, 'M': 1130, 'S': 1240, 'K': 1500, 'U': 1820, 'B': 1500, 'P': 1700}
    order = sorted(who, key=lambda k: pos.get(k, base.get(k, 960)))
    for k in order:
        x = pos.get(k, base[k]); po = dict(face=1 if x < 960 else -1, expr='neutral'); po.update(poses.get(k, {}))
        po['talk'] = talk_of(b, k, t)
        sp = BLACK if k == 'shadow' else SPEC[k]
        human(ctx, x, FLOOR + (8 if k in 'MA' else 0), SW, sp, po, t)

def face_cam(k, x, z=3.0, dy=40, floor=FLOOR, s=SW):
    g = geo(SPEC[k]); return (x, floor + g['hc']*s + dy*(3.0/z), z)

def ext_world(ctx, t, b, lit=True, people=None, rain_a=0.35):
    bgs.paint(ctx, 'thar' if lit else 'thar_dark')
    for (k, x, y, s, po) in (people or []):
        pp = dict(face=1, expr='neutral'); pp.update(po); pp['talk'] = talk_of(b, k, t)
        human(ctx, x, y, s, SPEC[k], pp, t)
    rain(ctx, t, rain_a)

def umbrella(ctx, x, y, s, col='#1a1a22'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-150, 0); ctx.curve_to(-140, -110, 140, -110, 150, 0)
    for k in range(6): ctx.curve_to(150 - k*50 - 10, -18, 150 - k*50 - 40, -18, 150 - (k + 1)*50, 0)
    ctx.close_path(); ctx.set_source(lin(ctx, 0, -100, 0, 0, [(0, lt(col, 0.15)), (1, col)])); ctx.fill()
    ctx.move_to(0, -100); ctx.line_to(0, 170); ctx.set_source_rgba(0.2, 0.2, 0.2, 1); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()

def police_jeep(ctx, t, jx=1560, jy=1040, s=0.8):
    ctx.save(); ctx.translate(jx, jy); ctx.scale(s, s)
    rrect(ctx, -260, -240, 520, 200, 20); ctx.set_source(lin(ctx, 0, -240, 0, -40, [(0, '#f4f4f8'), (1, '#a8acb8')])); ctx.fill()
    ctx.rectangle(-260, -120, 520, 50); ctx.set_source_rgba(*hexc('#1a3a8a')); ctx.fill()
    text(ctx, 'POLICE', 0, -82, 40, '#ffffff')
    ctx.rectangle(-210, -220, 160, 80); ctx.rectangle(-20, -220, 160, 80); ctx.set_source_rgba(*hexc('#3a4a6a')); ctx.fill()
    for wx in (-170, 170):
        ctx.arc(wx, -30, 55, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#121216')); ctx.fill(); ctx.arc(wx, -30, 26, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#9a9aa8')); ctx.fill()
    on = int(t*4) % 2
    rrect(ctx, -70, -270, 140, 32, 8); ctx.set_source_rgba(0.2, 0.2, 0.25, 1); ctx.fill()
    ctx.rectangle(-64, -266, 62, 24); ctx.set_source_rgba(1, 0.1, 0.1, 1 if on else 0.3); ctx.fill()
    ctx.rectangle(2, -266, 62, 24); ctx.set_source_rgba(0.2, 0.4, 1, 0.3 if on else 1); ctx.fill()
    glow(ctx, -33 if on else 33, -254, 520, (1, 0.1, 0.1) if on else (0.2, 0.4, 1), 0.28)
    ctx.restore()

LX = {'K': 330, 'U': 750, 'B': 1170, 'S': 1590}
LLAB = {'K': 'COOK', 'U': "BRIDE'S COUSIN", 'B': 'DECORATOR', 'S': 'PHOTOGRAPHER'}
LNAME = {'K': 'KUNJAMMA', 'U': 'ANU', 'B': 'BABU', 'S': 'SHIBU'}
def lineup_world(ctx, t, b, focus=None, poses=None):
    bgs.paint(ctx, 'lineup')
    poses = poses or {}
    for k in ('K', 'U', 'B', 'S'):
        x = LX[k]
        po = dict(face=1 if x < 960 else -1, expr='neutral'); po.update(poses.get(k, {})); po['talk'] = talk_of(b, k, t)
        if focus and k != focus:
            ctx.push_group(); human(ctx, x, bgs.LINE_FLOOR, bgs.LINE_S, SPEC[k], po, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.55)
        else:
            if focus: glow(ctx, x, 600, 300, (1, 0.95, 0.75), 0.2)
            human(ctx, x, bgs.LINE_FLOOR, bgs.LINE_S, SPEC[k], po, t)
        rrect(ctx, x - 175, bgs.LINE_FLOOR + 14, 350, 62, 12); ctx.set_source_rgba(0.03, 0.03, 0.08, 0.9); ctx.fill()
        text(ctx, LLAB[k], x, bgs.LINE_FLOOR + 56, 30, '#ffd23f')

def lineup_head_cam(k, z=2.6):
    g = geo(SPEC[k]); return (LX[k], bgs.LINE_FLOOR + g['hc']*bgs.LINE_S + 80, z)

# ------------------------------------------------------------------ screen-space cards
def title_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_red')
    glow(ctx, W/2, 640, 520, (1, 0.8, 0.3), 0.25)
    gold_chain(ctx, W/2, 600, 2.4, t)
    text(ctx, 'DETECTIVE ARJUN', W/2, 170, 46, '#f0c860', alpha=prog(lt_, 0.1, 0.4))
    s = 1 + 0.03*sprog(lt_, 0, 3)
    ctx.save(); ctx.translate(W/2, 330); ctx.scale(s, s)
    text(ctx, 'WHO STOLE THE', 0, 0, 96, '#ffffff', alpha=prog(lt_, 0.2, 0.3))
    text(ctx, 'WEDDING GOLD?', 0, 112, 120, '#ffd23f', alpha=prog(lt_, 0.5, 0.3)); ctx.restore()
    text(ctx, 'A Malayalam detective riddle', W/2, 960, 38, '#e0c8d0', alpha=prog(lt_, 1.0, 0.5))

def timeline_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    y = 560; ctx.rectangle(200, y - 5, 1520, 10); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    pts = ((360, '9:30 PM', 'GOLD LOCKED'), (1060, '10:00 PM', 'LIGHTS OFF'), (1560, '10:15 PM', 'LIGHTS ON'))
    p = sprog(lt_, 0.3, 1.5)
    ctx.rectangle(1060, y - 9, 500*p, 18); ctx.set_source_rgba(*hexc('#e8283a')); ctx.fill()
    for i, (x, lab, sub) in enumerate(pts):
        q = prog(lt_, 0.2 + i*0.35, 0.3)
        ctx.arc(x, y, 26*back(q), 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
        text(ctx, lab, x, y - 70, 56, '#ffffff', alpha=q); text(ctx, sub, x, y + 90, 38, '#9ec4ff', alpha=q)
    if lt_ > 1.8:
        q = prog(lt_, 1.8, 0.4)
        rrect(ctx, 1110, 680, 400, 80, 16); ctx.set_source_rgba(*hexc('#e8283a', q)); ctx.fill()
        text(ctx, 'THEFT HAPPENED', 1310, 734, 38, '#ffffff', alpha=q)
    text(ctx, 'CASE TIMELINE', W/2, 200, 56, '#ffd23f')

SUS4 = [('K', 'KUNJAMMA', 'COOK', 0.05), ('S', 'SHIBU', 'PHOTOGRAPHER', 0.22), ('U', 'ANU', "BRIDE'S COUSIN", 0.42), ('B', 'BABU', 'DECORATOR', 0.68)]
def four_card(ctx, t, lt_, b, reveal):
    bgs.paint(ctx, 'card')
    dur = b['t1'] - b['t0']
    for i, (k, nm, role, at) in enumerate(SUS4):
        x = 330 + i*420; spec = SPEC[k]
        on = reveal and lt_ > at*dur
        q = prog(lt_, at*dur, 0.5) if reveal else 0
        glow(ctx, x, 560, 260, (1, 0.9, 0.6), 0.18*q)
        sp = spec if on else dict(spec, skin='#0c0a14', hair='#0c0a14', top_col='#0c0a14', shirt='#0c0a14', bot_col='#0c0a14', border='#0c0a14', dupatta='#0c0a14', camera=False, stache=None)
        human(ctx, x, 930, 0.8, sp, dict(face=1 if i < 2 else -1, expr='neutral'), t, shadow=True)
        if not on: text(ctx, '?', x, 330, 120, '#ffd23f', alpha=0.9)
        else:
            rrect(ctx, x - 190, 950, 380, 96, 14); ctx.set_source_rgba(0.05, 0.05, 0.12, 0.9*q); ctx.fill()
            text(ctx, nm, x, 992, 34, '#ffffff', alpha=q); text(ctx, role, x, 1030, 26, '#ffd23f', alpha=q)
    text(ctx, '4 PEOPLE. 1 THIEF.', W/2, 120, 60, '#ffffff')

def view_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'view'); rain(ctx, t, 0.3)
    # window bars in the foreground
    for k in range(1, 7): ctx.rectangle(k*W/7 - 12, 0, 24, H); ctx.set_source(lin(ctx, k*W/7 - 12, 0, k*W/7 + 12, 0, [(0, '#3a2010'), (1, '#1a0e06')])); ctx.fill()
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*hexc('#2a1608')); ctx.set_line_width(60); ctx.stroke()
    text(ctx, '10:00 PM', 1700, 110, 54, '#ffffff')
    if mode == 'explain':
        marker(ctx, 520, 470, 1, 'LIGHTS ON', prog(lt_, 0.5, 0.3)); marker(ctx, 1480, 560, 2, 'LIGHTS ON', prog(lt_, 1.2, 0.3), side=-1)
        marker(ctx, 470, 760, 3, 'ONLY OUR HOUSE IS DARK', prog(lt_, 2.4, 0.3))

def switch_card(ctx, t, lt_, mode):
    ctx.set_source(lin(ctx, 0, 0, 0, H, [(0, '#3a3430'), (1, '#1a1612')])); ctx.paint()
    for k in range(8): ctx.rectangle(0, k*140, W, 2); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.fill()
    glow(ctx, 960, 420, 700, (1, 0.9, 0.7), 0.18)
    rrect(ctx, 640, 150, 640, 760, 24); ctx.set_source(lin(ctx, 640, 0, 1280, 0, [(0, '#9aa0a8'), (0.5, '#c8ccd4'), (1, '#6a7078')])); ctx.fill_preserve(); outline(ctx, 4, 0.6)
    rrect(ctx, 690, 200, 540, 90, 12); ctx.set_source_rgba(*hexc('#e8283a')); ctx.fill(); text(ctx, 'MAIN SWITCH', 960, 262, 52, '#ffffff')
    rrect(ctx, 860, 360, 200, 440, 20); ctx.set_source_rgba(*hexc('#2a2a30')); ctx.fill()
    on = 1.0
    if mode == 'off': on = 1 - sprog(lt_, 0.5, 0.5)
    elif mode == 'cu': on = 0.0
    ly = lerp(700, 460, on)
    rrect(ctx, 900, ly - 50, 120, 100, 16); ctx.set_source(lin(ctx, 0, ly - 50, 0, ly + 50, [(0, '#e8e8ee'), (1, '#8a8a92')])); ctx.fill()
    text(ctx, 'ON', 1120, 480, 46, '#2ad06a' if on > 0.5 else '#6a6a72', align='l'); text(ctx, 'OFF', 1120, 720, 46, '#e8283a' if on <= 0.5 else '#6a6a72', align='l')
    ctx.arc(1200, 860, 14, 0, 2*math.pi); ctx.set_source_rgba(*(hexc('#2ad06a') if on > 0.5 else (0.3, 0.1, 0.1, 1))); ctx.fill()
    if mode == 'off' and lt_ > 1.2:
        q = prog(lt_, 1.2, 0.3)
        ctx.save(); ctx.translate(560, 540); ctx.rotate(-0.12)
        rrect(ctx, -330, -60, 420, 120, 18); ctx.set_source_rgba(*hexc('#ffd23f', q)); ctx.fill()
        text(ctx, 'BY HAND!', -120, 25, 66, '#1a1a1a', alpha=q); ctx.restore()
    if mode == 'cu':
        q = prog(lt_, 0.6, 0.4)
        rrect(ctx, 1340, 420, 480, 200, 20); ctx.set_source_rgba(0.04, 0.08, 0.2, 0.9*q); ctx.fill()
        text(ctx, 'INSIDE THE HOUSE', 1580, 500, 40, '#ffffff', alpha=q); text(ctx, 'NEAR THE DINING ROOM', 1580, 570, 34, '#ffd23f', alpha=q)

WHO = [('K', 'KUNJAMMA', True), ('S', 'SHIBU', True), ('U', 'ANU', True), ('B', 'BABU', False)]
def who_saw_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card_blue')
    text(ctx, 'WHO SAW THE KEY BEING HIDDEN?', W/2, 140, 58, '#ffd23f')
    for i, (k, nm, saw) in enumerate(WHO):
        x = 300 + i*440
        q = prog(lt_, 0.2 + i*0.35, 0.35)
        ctx.save(); ctx.rectangle(x - 190, 220, 380, 640); ctx.clip()
        rrect(ctx, x - 190, 220, 380, 640, 26); ctx.set_source(lin(ctx, 0, 220, 0, 860, [(0, '#24305a'), (1, '#121a36')])); ctx.fill()
        human(ctx, x, 1140, 1.05, SPEC[k], dict(face=1 if i < 2 else -1, expr='smug' if (k == 'S' and mode == 'replay') else 'neutral'), t)
        ctx.restore()
        dim = mode == 'replay' and k != 'S'
        if dim: rrect(ctx, x - 190, 220, 380, 640, 26); ctx.set_source_rgba(0, 0, 0, 0.55); ctx.fill()
        text(ctx, nm, x, 920, 44, '#ffffff', alpha=q)
        if mode in ('saw', 'x', 'replay') and saw: tick(ctx, x + 130, 280, 44, prog(lt_, 0.4 + i*0.35, 0.3))
        if mode in ('x',) and not saw:
            xmark(ctx, x, 540, 120, prog(lt_, 0.6, 0.3))
            q2 = prog(lt_, 1.0, 0.3); rrect(ctx, x - 200, 960, 400, 80, 14); ctx.set_source_rgba(*hexc('#e8283a', q2)); ctx.fill()
            text(ctx, 'OUTSIDE, ON A LADDER', x, 1012, 30, '#ffffff', alpha=q2)
        if mode == 'saw' and not saw:
            text(ctx, '?', x, 560, 140, '#ffd23f', alpha=q)
        if mode == 'replay' and k == 'S': green_box(ctx, x - 200, 210, 400, 660, prog(lt_, 0.3, 0.3))

def sole(ctx, kind, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if kind == 'bare':
        ctx.move_to(0, -110); ctx.curve_to(56, -112, 64, -60, 60, -10); ctx.curve_to(56, 40, 46, 70, 42, 110); ctx.curve_to(38, 155, 20, 165, 0, 165)
        ctx.curve_to(-22, 165, -40, 150, -42, 110); ctx.curve_to(-48, 60, -62, 10, -60, -40); ctx.curve_to(-58, -90, -40, -112, 0, -110); ctx.close_path()
        ctx.set_source(lin(ctx, -60, 0, 60, 0, [(0, '#d8a070'), (1, '#9a6a44')])); ctx.fill()
        for k, (dx, r) in enumerate(((-40, 20), (-8, 15), (18, 13), (38, 11), (54, 9))):
            ctx.arc(dx, -138 + k*4, r, 0, 2*math.pi); ctx.fill()
    elif kind == 'chappal':
        sock_shape(ctx); ctx.set_source(lin(ctx, -60, 0, 60, 0, [(0, '#2a5ac8'), (1, '#1a3a8a')])); ctx.fill()
        for (dx, dy) in ((-8, -105), (-40, 40), (36, 40)): ctx.arc(dx, dy, 9, 0, 2*math.pi); ctx.set_source_rgba(0.9, 0.9, 1, 0.9); ctx.fill()
        ctx.move_to(-8, -105); ctx.line_to(-50, 30); ctx.move_to(-8, -105); ctx.line_to(46, 30); ctx.set_source_rgba(0.9, 0.9, 1, 0.9); ctx.set_line_width(8); ctx.stroke()
    elif kind == 'sock':
        sock_shape(ctx); ctx.set_source(lin(ctx, -60, 0, 60, 0, [(0, '#5a5a66'), (1, '#2a2a32')])); ctx.fill()
        ctx.save(); sock_shape(ctx); ctx.clip()
        for r in range(16):
            yy = -150 + r*21
            for c in range(9):
                xx = -70 + c*17; ctx.move_to(xx, yy); ctx.line_to(xx + 8, yy + 10); ctx.line_to(xx + 16, yy)
        ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(2.5); ctx.stroke(); ctx.restore()
    elif kind == 'leather':
        ctx.move_to(0, -150); ctx.curve_to(62, -150, 70, -80, 64, -20); ctx.curve_to(60, 20, 48, 40, 38, 56); ctx.line_to(-38, 56); ctx.curve_to(-50, 30, -66, 0, -62, -40); ctx.curve_to(-58, -110, -40, -150, 0, -150); ctx.close_path()
        ctx.set_source(lin(ctx, -60, 0, 60, 0, [(0, '#b08a6a'), (1, '#6a4a34')])); ctx.fill()
        rrect(ctx, -42, 94, 84, 72, 16); ctx.set_source(lin(ctx, -42, 0, 42, 0, [(0, '#8a6a52'), (1, '#4a3424')])); ctx.fill()
    ctx.restore()

SOLES = [('bare', 'BARE FOOT'), ('chappal', 'CHAPPAL'), ('sock', 'SOCK'), ('leather', 'LEATHER SHOE')]
def powder_print(ctx, x, y, s, t):
    """white powder spill on the red floor with the sock print pressed into it"""
    ctx.save(); ctx.translate(x, y)
    rnd = random.Random(2)
    for k in range(40):
        ellipse(ctx, rnd.uniform(-330, 330)*s/3.4, rnd.uniform(-260, 260)*s/3.4, rnd.uniform(40, 120)*s/3.4, rnd.uniform(20, 60)*s/3.4); ctx.set_source_rgba(1, 0.99, 0.97, 0.9); ctx.fill()
    ellipse(ctx, 0, 0, 260*s/3.4, 300*s/3.4); ctx.set_source_rgba(1, 0.99, 0.97, 0.95); ctx.fill()
    ctx.save(); ctx.rotate(-0.15); ctx.scale(s, s); sock_shape(ctx); ctx.set_source_rgba(*hexc('#9a3a2e', 0.75)); ctx.fill()
    ctx.save(); sock_shape(ctx); ctx.clip()
    for r in range(16):
        yy = -150 + r*21
        for c in range(9):
            xx = -70 + c*17; ctx.move_to(xx, yy); ctx.line_to(xx + 8, yy + 10); ctx.line_to(xx + 16, yy)
    ctx.set_source_rgba(1, 1, 1, 0.55); ctx.set_line_width(2.2); ctx.stroke(); ctx.restore(); ctx.restore()
    ctx.restore()

def print_card(ctx, t, lt_, mode):
    ctx.set_source(lin(ctx, 0, 0, 0, H, [(0, '#8a2a22'), (1, '#4a120e')])); ctx.paint()
    for k in range(-3, 6): ctx.move_to(k*400, 0); ctx.line_to(k*400 + 200, H); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(4); ctx.stroke()
    glow(ctx, 700, 200, 600, (1, 0.85, 0.7), 0.12)
    if mode in ('q', 'x', 'ans'):
        powder_print(ctx, 340, 560, 2.2, t)
        text(ctx, 'THE PRINT', 340, 1010, 40, '#ffffff')
        rrect(ctx, 680, 150, 1180, 820, 30); ctx.set_source_rgba(0.04, 0.04, 0.1, 0.82); ctx.fill()
        for i, (k, lab) in enumerate(SOLES):
            x = 830 + i*290; y = 530
            q = prog(lt_, 0.2 + i*0.25, 0.3) if mode == 'q' else 1
            ctx.save(); ctx.translate(x, y); ctx.scale(back(q), back(q)); sole(ctx, k, 0, 0, 1.0); ctx.restore()
            text(ctx, 'ABCD'[i], x, 270, 56, '#ffd23f', alpha=q); text(ctx, lab, x, 800, 28, '#ffffff', alpha=q)
            if mode in ('x', 'ans') and i != 2: xmark(ctx, x, y, 90, prog(lt_, 0.4 + [0, 1.4, 0, 2.8][i], 0.3) if mode == 'x' else 1)
        if mode == 'ans': green_box(ctx, 830 + 2*290 - 130, 220, 260, 620, prog(lt_, 0.2, 0.3))
    else:
        powder_print(ctx, W/2, 560, 3.2, t)
        if mode in ('cu', 'cu2'):
            marker(ctx, W/2 + 300, 260, 1, 'NO TOES', prog(lt_, 0.8, 0.3))
            marker(ctx, W/2 + 300, 820, 2, 'NO HEEL, NO STRAP', prog(lt_, 1.6, 0.3))
        if mode == 'cu2':
            marker(ctx, W/2 - 330, 520, 3, 'TINY KNIT LINES', prog(lt_, 0.4, 0.3), side=-1)

def door_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'verandah')
    # leather shoes
    for k in range(2):
        ctx.save(); ctx.translate(420 + k*120, 900); ctx.scale(1.6, 1.6)
        ctx.move_to(-60, 0); ctx.curve_to(-60, -40, -20, -50, 10, -48); ctx.curve_to(50, -40, 70, -20, 70, 0); ctx.close_path()
        ctx.set_source(lin(ctx, 0, -50, 0, 0, [(0, '#3a2418'), (1, '#120a06')])); ctx.fill(); ellipse(ctx, 20, -36, 18, 6); ctx.set_source_rgba(1, 1, 1, 0.3); ctx.fill(); ctx.restore()
    # rubber boots
    for k in range(2):
        ctx.save(); ctx.translate(1380 + k*150, 940); ctx.scale(1.6, 1.6)
        ctx.move_to(-40, 0); ctx.line_to(-40, -130); ctx.line_to(20, -130); ctx.line_to(20, -40); ctx.curve_to(50, -40, 70, -20, 70, 0); ctx.close_path()
        ctx.set_source(lin(ctx, -40, 0, 70, 0, [(0, '#2a6a3a'), (1, '#123a1a')])); ctx.fill_preserve(); outline(ctx, 2, 0.4)
        ellipse(ctx, -10, -130, 30, 8); ctx.set_source_rgba(0.05, 0.1, 0.05, 1); ctx.fill()
        ctx.rectangle(-40, -6, 110, 6); ctx.set_source_rgba(0.6, 0.45, 0.3, 0.8); ctx.fill()  # mud
        ctx.restore()
    # chappals
    for (x, y, c) in ((820, 960, '#2a6ad8'), (900, 990, '#d84a7a'), (1060, 970, '#a8703a'), (1140, 1000, '#a8703a')):
        ellipse(ctx, x, y, 46, 18); ctx.set_source_rgba(*hexc(c)); ctx.fill()
    if mode == 'cu':
        marker(ctx, 480, 760, 1, 'LEATHER SHOES', prog(lt_, 0.8, 0.3))
        marker(ctx, 1450, 690, 2, 'RUBBER BOOTS', prog(lt_, 2.0, 0.3), side=-1)

def camera_back(ctx, t, lt_, mode):
    ctx.set_source(lin(ctx, 0, 0, 0, H, [(0, '#2a2620'), (1, '#0c0a08')])); ctx.paint()
    glow(ctx, 960, 520, 800, (0.6, 0.7, 1), 0.12)
    rrect(ctx, 260, 120, 1400, 860, 70); ctx.set_source(lin(ctx, 0, 120, 0, 980, [(0, '#3a3a42'), (1, '#16161a')])); ctx.fill_preserve(); outline(ctx, 4, 0.6)
    for (x, y) in ((1500, 300), (1500, 420), (1500, 540), (1500, 660)): ctx.arc(x, y, 34, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#24242a')); ctx.fill()
    ctx.arc(1500, 820, 70, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#24242a')); ctx.fill(); ctx.arc(1500, 820, 26, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#3a3a42')); ctx.fill()
    sx, sy, sw_, sh_ = 340, 190, 1060, 700
    ctx.save(); ctx.rectangle(sx, sy, sw_, sh_); ctx.clip()
    ctx.translate(sx, sy); ctx.scale(sw_/W, sh_/H); bgs.paint(ctx, 'dining')
    # spinning fan blades (photo = frozen blur)
    for (cx, cy) in ((760, 160), (1160, 160)):
        ellipse(ctx, cx, cy + 4, 150, 16); ctx.set_source_rgba(0.3, 0.3, 0.35, 0.35); ctx.fill()
    ctx.restore()
    ctx.rectangle(sx, sy, sw_, sh_); ctx.set_source_rgba(0, 0, 0, 1); ctx.set_line_width(6); ctx.stroke()
    rrect(ctx, sx + 20, sy + sh_ - 80, 560, 60, 10); ctx.set_source_rgba(0, 0, 0, 0.65); ctx.fill()
    text(ctx, '29/11/2026   10:05 PM', sx + 40, sy + sh_ - 36, 38, '#ffd23f' if mode in ('cu2', 'stamp') else '#ffffff', align='l')
    text(ctx, 'IMG_2205', sx + sw_ - 30, sy + 50, 30, '#ffffff', align='r')
    if mode == 'cu2': green_box(ctx, sx + 10, sy + sh_ - 90, 580, 80, prog(lt_, 0.4, 0.3))
    if mode in ('ans', 'stamp'):
        k = sw_/W
        for i, (x, y, lab, sd) in enumerate(((sx + 210*k, sy + 195*k, 'LIGHTS ON', 1), (sx + 1710*k, sy + 195*k, 'LIGHTS ON', -1), (sx + 960*k, sy + 150*k, 'FAN ON', 1))):
            marker(ctx, x, y, i + 1, lab, prog(lt_, 0.4 + i*0.9, 0.3) if mode == 'ans' else 1, side=sd)
    if mode == 'stamp':
        q = prog(lt_, 0.3, 0.3)
        ctx.save(); ctx.translate(W/2, 560); ctx.rotate(-0.2); sc = 1 + 1.5*(1 - q); ctx.scale(sc, sc)
        rrect(ctx, -360, -90, 720, 180, 20); ctx.set_source_rgba(*hexc('#e8283a', q)); ctx.set_line_width(14); ctx.stroke()
        text(ctx, 'FAKE ALIBI', 0, 40, 110, '#e8283a', alpha=q); ctx.restore()

def recap_card(ctx, t, lt_, b):
    bgs.paint(ctx, 'card')
    text(ctx, 'THE CLUES', W/2, 150, 70, '#ffd23f')
    for i, lab in enumerate(('SWITCHED OFF BY HAND', 'KNEW THE KEY SPOT', 'WEARING SOCKS', 'FAKE 10:05 PHOTO')):
        x = 270 + i*460
        q = prog(lt_, 0.2 + i*0.5, 0.35)
        ctx.save(); ctx.translate(x, 540); ctx.scale(back(q), back(q))
        rrect(ctx, -200, -260, 400, 520, 30); ctx.set_source(lin(ctx, 0, -260, 0, 260, [(0, '#24305a'), (1, '#121a36')])); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#1e6ae8')); ctx.set_line_width(5); ctx.stroke()
        ctx.arc(-150, -210, 30, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1e6ae8')); ctx.fill(); text(ctx, str(i + 1), -150, -198, 34, '#ffffff')
        if i == 0:
            rrect(ctx, -70, -150, 140, 260, 14); ctx.set_source_rgba(*hexc('#a8acb4')); ctx.fill()
            rrect(ctx, -30, 20, 60, 60, 10); ctx.set_source_rgba(*hexc('#e8e8ee')); ctx.fill(); text(ctx, 'OFF', 0, 140, 34, '#e8283a')
        elif i == 1:
            ctx.save(); ctx.rotate(-0.4); ctx.arc(-70, 0, 40, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e8b84a')); ctx.set_line_width(18); ctx.stroke(); ctx.rectangle(-30, -12, 140, 24); ctx.fill(); ctx.rectangle(80, 12, 14, 26); ctx.fill(); ctx.restore()
        elif i == 2: sole(ctx, 'sock', 0, -10, 0.95)
        else:
            rrect(ctx, -130, -120, 260, 190, 16); ctx.set_source_rgba(*hexc('#2a2a32')); ctx.fill()
            ctx.rectangle(-110, -100, 220, 140); ctx.set_source_rgba(*hexc('#f2ead8')); ctx.fill()
            ctx.move_to(-90, -80); ctx.line_to(-30, -60); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(8); ctx.stroke()
            text(ctx, '10:05', 40, -20, 34, '#e8283a')
        text(ctx, lab, 0, 220, 30 if len(lab) < 18 else 25, '#ffffff')
        ctx.restore()

def bag_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_red')
    glow(ctx, 960, 600, 600, (1, 0.8, 0.3), 0.3*prog(lt_, 0.5, 0.6))
    rrect(ctx, 420, 360, 1080, 620, 50); ctx.set_source(lin(ctx, 0, 360, 0, 980, [(0, '#3a3a42'), (1, '#141418')])); ctx.fill_preserve(); outline(ctx, 4, 0.6)
    rrect(ctx, 480, 420, 960, 500, 30); ctx.set_source_rgba(*hexc('#1a1a20')); ctx.fill()
    for x in (560, 1360): rrect(ctx, x - 70, 460, 140, 420, 20); ctx.set_source_rgba(*hexc('#2a2a32')); ctx.fill()
    # lens case opened
    p = sprog(lt_, 0.3, 0.8)
    ctx.save(); ctx.translate(960, 680)
    ellipse(ctx, 0, 0, 220, 160); ctx.set_source(lin(ctx, 0, -160, 0, 160, [(0, '#2a2a30'), (1, '#0a0a0c')])); ctx.fill()
    ellipse(ctx, 0, 0, 190, 135); ctx.set_source_rgba(*hexc('#8a1a2a')); ctx.fill()
    ctx.restore()
    for k in range(3): gold_chain(ctx, 880 + k*80, 600 + (k % 2)*40, 1.4*p + 0.01, t + k*0.4)
    bangles(ctx, 860, 760, 1.2*p + 0.01)
    ctx.save(); ctx.translate(960, 680 - 260*p); ctx.rotate(-0.4*p)
    ellipse(ctx, 0, 0, 220, 60); ctx.set_source_rgba(*hexc('#24242a')); ctx.fill(); text(ctx, 'LENS', 0, 14, 40, '#8a8a92'); ctx.restore()
    text(ctx, 'FOUND IN THE CAMERA BAG!', W/2, 220, 70, '#ffd23f', alpha=prog(lt_, 1.0, 0.4))

def end_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    human(ctx, 230, 1040, 0.95, ARJUN, dict(face=1, expr='smile', arm_r='wave'), t)
    human(ctx, 1640, 1040, 0.95, MEENU, dict(face=-1, expr='laugh', arm_l='chips', arm_r='eat'), t)
    text(ctx, 'DID YOU CATCH THE CULPRIT?', W/2, 300, 64, '#ffffff', alpha=prog(lt_, 0.1, 0.4))
    text(ctx, 'Comment your answer!', W/2, 400, 56, '#ffd23f', alpha=prog(lt_, 0.6, 0.4))
    q = prog(lt_, 2.5, 0.4); pp = 1 + 0.05*math.sin(t*6)
    ctx.save(); ctx.translate(W/2, 620); ctx.scale(back(q)*pp, back(q)*pp)
    rrect(ctx, -330, -70, 660, 140, 70); ctx.set_source_rgba(*hexc('#e62117')); ctx.fill()
    text(ctx, 'SUBSCRIBE', 0, 22, 66, '#ffffff'); ctx.restore()
    text(ctx, 'for more mysteries!', W/2, 780, 48, '#ffffff', alpha=q)

# ------------------------------------------------------------------ shots
def sub_index(lt_, dur, n_sub): return min(n_sub - 1, int(lt_/(dur/n_sub)))

def shot(name, b, t, lt_, dur):
    sec = b['sec']; bt = t - b['t0']
    meenu_pose = dict(arm_l='chips', arm_r='eat' if b.get('meenu_eat') else 'down', expr='smile' if b['spk'] == 'M' else 'neutral')
    arjun_pose = dict(arm_l='notebook', arm_r='write' if b['spk'] != 'A' else 'chin', expr='think')
    # ----- exterior
    if name.startswith('ext'):
        lit = name != 'ext_dark'
        people = []
        if name in ('ext_arrive', 'ext_arrive_two', 'ext_meenu'):
            p = clamp((t - b['t0'])/4.0) if name == 'ext_arrive' else 1
            bx = lerp(1300, 1080, p)
            wk = 0.6 if (name == 'ext_arrive' and p < 1) else 0
            people = [('A', bx, 1050, 0.42, dict(face=-1, walk=wk)), ('M', bx + 130, 1056, 0.42, dict(face=-1, walk=wk, arm_l='chips', arm_r='eat', expr='smile'))]
        if name == 'ext_babu':
            people = [('B', 300, 1000, 0.40, dict(face=1, arm_l='up', arm_r='up', expr='neutral', look=(0, -1)))]
        def d(ctx):
            ext_world(ctx, t, b, lit, people)
            if name in ('ext_arrive', 'ext_arrive_two', 'ext_meenu'):
                for (k, x, y, s, po) in people: umbrella(ctx, x + (10 if k == 'A' else 0), y - 900*SPEC[k]['h']*s - 20, 0.55, '#1a1a22' if k == 'A' else '#d8487a')
            if name == 'ext_babu':
                # bamboo ladder against the pandal
                for x0 in (260, 340): ctx.move_to(x0, 1010); ctx.line_to(x0 + 20, 640); ctx.set_source_rgba(*hexc('#c8a060')); ctx.set_line_width(10); ctx.stroke()
                for k in range(8): y = 990 - k*45; ctx.move_to(262 + k*1.1, y); ctx.line_to(342 + k*1.1, y); ctx.stroke()
                ext_world_people = [('B', 300, 820, 0.40, dict(face=1, arm_l='up', arm_r='up', expr='neutral'))]
        if name == 'ext_babu':
            def d(ctx):
                bgs.paint(ctx, 'thar')
                for x0 in (260, 340): ctx.move_to(x0, 1010); ctx.line_to(x0 + 20, 640); ctx.set_source_rgba(*hexc('#c8a060')); ctx.set_line_width(10); ctx.stroke()
                for k in range(8): y = 990 - k*45; ctx.move_to(262 + k*1.1, y); ctx.line_to(342 + k*1.1, y); ctx.stroke()
                human(ctx, 300, 870, 0.40, BABU, dict(face=1, arm_l='up', arm_r='up', expr='neutral', talk=0), t)
                rain(ctx, t, 0.4)
                text(ctx, '9:30 PM', 1760, 90, 46, '#ffffff')
        g = geo(MEENU)
        cams = {'ext_wide': [(960, 540, 1.0), (960, 600, 1.2)], 'ext_pandal': [(350, 720, 2.0)], 'ext_rain': [(1000, 600, 1.4)], 'ext_house': [(1080, 600, 1.8)],
                'ext_dark': [(960, 560, 1.05), (1650, 640, 1.8)], 'ext_arrive': [(1100, 800, 1.5)], 'ext_arrive_two': [(1150, 820, 2.2), (1100, 760, 1.4)],
                'ext_meenu': [(1210, 1056 + g['hc']*0.42 + 20, 3.4)], 'ext_babu': [(380, 760, 2.0), (500, 700, 1.4)]}[name]
        return d, cams
    # ----- flashback in the bride's room (9:30)
    if name.startswith('fb_'):
        who = ('X', 'S', 'K', 'U'); po = {'X': dict(expr='smile', arm_l='down'), 'S': dict(arm_r='hold', hold_prop='camera', expr='neutral', face=1),
                                         'K': dict(arm_r='hold', hold_prop='tea', expr='smile', face=1), 'U': dict(expr='smile', face=1)}
        pos = {'X': 640, 'S': 1480, 'K': 1260, 'U': 1060}
        extra = ()
        if name == 'fb_lock': pos['X'] = 560; po['X'] = dict(arm_r='give', give_prop='key', expr='neutral', face=-1)
        if name == 'fb_key': pos['X'] = 790; po['X'] = dict(arm_r='up', arm_l='down', expr='neutral', face=-1, look=(0, -1)); extra = ('key',)
        if name in ('fb_key',): po['S'] = dict(arm_r='hold', hold_prop='camera', expr='smug', face=-1); po['K']['face'] = -1
        def d(ctx):
            room_world(ctx, t, b, True, who, po, pos, state='before', extra=extra)
            if name == 'fb_photo' and int(t*2.5) % 3 == 0:
                glow(ctx, 1520, 640, 300, (1, 1, 1), 0.7)
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.55, 0.4, 0.2, 0.30); ctx.fill()
            text(ctx, '9:30 PM', 1760, 90, 46, '#ffffff')
        cams = {'fb_gold': [(1810, 720, 3.0), (1700, 700, 2.0)], 'fb_photo': [face_cam('S', 1480, 2.6), (1600, 700, 1.7)], 'fb_wide': [(1100, 560, 1.15)],
                'fb_lock': [(500, 640, 1.7), (400, 660, 2.6)], 'fb_key': [(960, 560, 1.0), (820, 420, 2.2)]}[name]
        return d, cams
    # ----- dark room (cold open)
    if name.startswith('room_dark'):
        def d(ctx):
            room_world(ctx, t, b, False, (), state='after', extra=('shut', 'nopowder'))
            if name == 'room_dark_shadow':
                p = prog(t - b['t0'], 0, 3.0); x = lerp(1500, 700, p)
                human(ctx, x, FLOOR, SW, BLACK, dict(face=-1, walk=0.6 if p < 1 else 0, arm_l='down', arm_r='down'), t)
        cams = {'room_dark_wide': [(960, 540, 1.0)], 'room_dark_shadow': [(1000, 600, 1.3)], 'room_dark_almirah': [(360, 600, 2.0)]}[name]
        return d, cams
    if name in ('room_scream', 'sara_scream', 'almirah_open', 'box_empty'):
        po = {'X': dict(expr='shock', arm_l='up', arm_r='up', face=-1)}
        def d(ctx): room_world(ctx, t, b, True, ('X',), po, {'X': 700}, extra=('nopowder',) if name != 'box_empty' else ())
        cams = {'room_scream': [(800, 560, 1.15)], 'sara_scream': [face_cam('X', 700, 3.0)], 'almirah_open': [(380, 620, 1.7)], 'box_empty': [(360, 470, 3.6)]}[name]
        return d, cams
    # ----- investigation in the room (A, M, X)
    room_names = ('room_meet_wide', 'room_meet_two', 'sara_cu', 'arjun_cu', 'arjun_note', 'arjun_stroke', 'room_lit_wide', 'room_clock_wide', 'room_walk', 'window_cu',
                  'meenu_cu', 'meenu_note', 'meenu_chips', 'arjun_clock', 'lock_cu', 'clock_cu', 'q_clock', 'clock_explain', 'clock_key', 'two_clock',
                  'room_powder', 'powder_tin', 'two_room', 'point_wide', 'shibu_shock', 'shibu_cu', 'shibu_down', 'sara_happy', 'end_three', 'arjun_smile')
    if name in room_names:
        who = ['X', 'A', 'M']; pos = {}; po = {'A': dict(arjun_pose), 'M': dict(meenu_pose), 'X': dict(expr='sad' if b['spk'] == 'X' else 'neutral', arm_l='down')}
        if name == 'arjun_stroke': po['A'] = dict(arm_l='hip', arm_r='chin', expr='think')
        if name in ('meenu_note',): po['M'] = dict(arm_l='notebook', arm_r='write', expr='smile')
        if name == 'room_walk':
            p = prog(t - b['t0'], 0.2, 2.5); pos['A'] = lerp(900, 1080, p); po['A'] = dict(walk=0.6 if p < 1 else 0, expr='think', face=1)
        if name == 'window_cu' or (sec == 'c1' and name in ('arjun_cu', 'sara_cu')): pos['A'] = 1080; po['A']['face'] = -1
        if name in ('arjun_clock', 'room_clock_wide', 'clock_explain', 'two_clock') and sec == 'c2':
            po['A'] = dict(arm_l='hip', arm_r='chin', expr='think', look=(-0.4, -0.6)); po['M']['look'] = (-0.5, -0.5)
        if sec == 'c3' or name in ('room_powder', 'powder_tin', 'two_room'): pos['A'] = 1180; pos['M'] = 1420; po['A'] = dict(arm_l='hip', arm_r='chin', expr='think', look=(0.3, 1.0), tilt=0.12, face=1); po['M']['face'] = -1
        if sec == 'rev' and name in ('point_wide', 'shibu_shock', 'shibu_cu', 'shibu_down'):
            who = ['X', 'A', 'M', 'S']; pos = {'X': 420, 'A': 800, 'M': 1030, 'S': 1450}
            po['A'] = dict(arm_r='point', arm_l='hip', expr='smug' if b['spk'] == 'A' else 'neutral', face=1)
            po['S'] = dict(expr='sad' if name == 'shibu_down' else 'shock', arm_l='up' if name == 'shibu_shock' else 'down', arm_r='down', face=-1,
                           tilt=0.15 if name == 'shibu_down' else 0, look=(0, 0.9) if name == 'shibu_down' else (-0.35, 0))
            po['M'] = dict(expr='shock', arm_l='chips', arm_r='down'); po['X'] = dict(expr='shock', arm_l='down')
        if name in ('sara_happy', 'end_three', 'arjun_smile') or (sec == 'rev' and name == 'meenu_cu'):
            po['A'] = dict(arm_l='hip', arm_r='down', expr='smile' if name != 'arjun_smile' else 'laugh'); po['M'] = dict(arm_l='chips', arm_r='eat', expr='laugh'); po['X'] = dict(expr='smile', arm_l='down')
        xpos = pos.get('X', 640); apos = pos.get('A', 900); mpos = pos.get('M', 1130)
        def d(ctx):
            room_world(ctx, t, b, True, tuple(who), po, pos)
            if name == 'lock_cu': marker(ctx, ALM[0] + ALM[2]/2 + 70, ALM[1] + ALM[3]*0.45, 1, 'NOT BROKEN', prog(t - b['t0'], 0.8, 0.3))
            if name == 'clock_explain':
                marker(ctx, CLOCK[0] + 110, CLOCK[1] - 60, 1, 'CROOKED', prog(lt_, 0.4, 0.3))
                marker(ctx, CLOCK[0] - 100, CLOCK[1] + 140, 2, 'NO DUST HERE', prog(lt_, 2.0, 0.3), side=-1)
            if name == 'powder_tin': marker(ctx, 1080, 960, 1, None, prog(lt_, 0.6, 0.3))
        sx = pos.get('S', 1450)
        cams = {'room_meet_wide': [(900, 560, 1.0), (880, 620, 1.3)], 'room_meet_two': [(800, 640, 1.6), (1000, 640, 1.7)], 'sara_cu': [face_cam('X', xpos, 3.0), face_cam('X', xpos, 2.3)],
                'arjun_cu': [face_cam('A', apos, 3.0), face_cam('A', apos, 2.3)], 'arjun_note': [face_cam('A', apos, 2.2)], 'arjun_stroke': [face_cam('A', apos, 3.1)],
                'room_lit_wide': [(960, 560, 1.0), (900, 620, 1.3)], 'room_clock_wide': [(760, 520, 1.5)], 'room_walk': [(1000, 600, 1.4)], 'window_cu': [(1130, 440, 2.4)],
                'meenu_cu': [face_cam('M', mpos, 3.0), face_cam('M', mpos, 2.3)], 'meenu_note': [face_cam('M', mpos, 2.3)], 'meenu_chips': [face_cam('M', mpos, 2.4)],
                'arjun_clock': [(800, 400, 2.0), face_cam('A', apos, 2.6)], 'lock_cu': [(ALM[0] + ALM[2]/2, ALM[1] + ALM[3]*0.45, 3.0)], 'clock_cu': [(CLOCK[0], CLOCK[1] + 50, 2.8), (CLOCK[0], CLOCK[1] + 60, 2.2)],
                'q_clock': [(CLOCK[0], CLOCK[1] + 50, 2.4)], 'clock_explain': [(CLOCK[0], CLOCK[1] + 50, 2.3)], 'clock_key': [(CLOCK[0], CLOCK[1] + 60, 2.6)], 'two_clock': [(900, 520, 1.5)],
                'room_powder': [(1250, 760, 1.6)], 'powder_tin': [(1200, 960, 3.0)], 'two_room': [(1250, 700, 1.6)],
                'point_wide': [(960, 600, 1.05), (1000, 560, 1.4)], 'shibu_shock': [face_cam('S', sx, 3.0)], 'shibu_cu': [face_cam('S', sx, 2.8)], 'shibu_down': [face_cam('S', sx, 2.6)],
                'sara_happy': [face_cam('X', xpos, 2.8)], 'end_three': [(880, 640, 1.4)], 'arjun_smile': [face_cam('A', apos, 3.0)]}[name]
        if name == 'clock_key':
            def d(ctx):
                room_world(ctx, t, b, True, tuple(who), po, pos, extra=('key',))
                k = sprog(lt_, 0.3, 1.0)
                ctx.save(); ctx.translate(CLOCK[0] + 30 + 120*(1 - k), CLOCK[1] + 190); ctx.rotate(0.3)
                glow(ctx, 30, 0, 80, (1, 0.9, 0.4), 0.5); ctx.restore()
                marker(ctx, CLOCK[0] + 150, CLOCK[1] + 190, 1, 'THE KEY', prog(lt_, 1.0, 0.3))
        return d, cams
    # ----- line-up
    if name.startswith('lineup') or name.startswith('sus_') or name in ('hand_camera', 'replay_socks', 'who_card'):
        po = {}; foc = b.get('focus')
        if foc == 'K': po['K'] = dict(expr='scared')
        if foc == 'U': po['U'] = dict(expr='scared' if b['spk'] == 'U' else 'neutral')
        if foc == 'B': po['B'] = dict(expr='angry' if b['spk'] == 'B' else 'neutral', arm_l='hip')
        if foc == 'S': po['S'] = dict(expr='smug', arm_l='hip')
        if name == 'hand_camera': po['S'] = dict(arm_l='give', give_prop='camera', expr='smug', face=-1)
        def d(ctx):
            lineup_world(ctx, t, b, focus=foc if name.startswith('sus_') else None, poses=po)
            if name.endswith('_feet'):
                k = name.split('_')[1].upper()
                lab = {'K': 'BARE FEET', 'U': 'BARE FEET', 'B': 'GREY SOCKS', 'S': 'BLACK SOCKS'}[k]
                marker(ctx, LX[k] + 110, bgs.LINE_FLOOR - 60, 1, lab, prog(t - b['t0'], 0.4, 0.3))
            if name == 'replay_socks':
                for i, k in enumerate(('K', 'U')): xmark(ctx, LX[k], bgs.LINE_FLOOR - 30, 60, prog(t - b['t0'], 0.6 + i*0.6, 0.3))
                for i, k in enumerate(('B', 'S')): green_box(ctx, LX[k] - 120, bgs.LINE_FLOOR - 110, 240, 150, prog(t - b['t0'], 1.8 + i*0.6, 0.3))
            if name == 'who_card':
                for k in LX: text(ctx, '?', LX[k], 220 + 10*math.sin(t*3 + LX[k]), 110, '#ffd23f')
        cams = {'lineup_wide': [(960, 560, 1.0)], 'lineup_pan': [(500, 600, 1.6), (1400, 600, 1.6)],
                'sus_k': [lineup_head_cam('K', 2.4), lineup_head_cam('K', 1.6)], 'sus_u': [lineup_head_cam('U', 2.4), lineup_head_cam('U', 1.6)],
                'sus_b': [lineup_head_cam('B', 2.4), lineup_head_cam('B', 1.6)], 'sus_s': [lineup_head_cam('S', 2.4), lineup_head_cam('S', 1.6)],
                'sus_k_feet': [(LX['K'] + 120, 940, 2.6)], 'sus_u_feet': [(LX['U'] + 120, 940, 2.6)], 'sus_b_feet': [(LX['B'] + 120, 940, 2.6)], 'sus_s_feet': [(LX['S'] + 60, 940, 2.6)],
                'hand_camera': [(1450, 560, 2.0)], 'replay_socks': [(960, 940, 1.6)], 'who_card': [(960, 560, 1.0)]}[name]
        return d, cams
    if name == 'police_away':
        def d(ctx):
            bgs.paint(ctx, 'thar'); police_jeep(ctx, t)
            p = prog(t - b['t0'], 0.2, 5.0); x = lerp(1000, 1300, p); wk = 0.6 if p < 1 else 0
            human(ctx, x - 150, 1050, 0.42, POLICE, dict(face=1, walk=wk), t)
            human(ctx, x, 1050, 0.42, SHIBU, dict(face=1, expr='sad', arm_l='cuffed', arm_r='cuffed', walk=wk, tilt=0.12, look=(0, 0.8)), t)
            human(ctx, 620, 1056, 0.42, ARJUN, dict(face=1, expr='neutral', arm_l='hip'), t)
            human(ctx, 500, 1060, 0.42, MEENU, dict(face=1, expr='smile', arm_l='chips', arm_r='eat'), t)
            rain(ctx, t, 0.15, 80)
        return d, [(1100, 760, 1.5), (900, 780, 1.3)]
    cards = {
        'title': lambda ctx: title_card(ctx, t, lt_), 'timeline': lambda ctx: timeline_card(ctx, t, lt_),
        'four_sil': lambda ctx: four_card(ctx, t, lt_, b, False), 'four_reveal': lambda ctx: four_card(ctx, t, lt_, b, True),
        'view_dark': lambda ctx: view_card(ctx, t, lt_, 'plain'), 'q_view': lambda ctx: view_card(ctx, t, lt_, 'plain'), 'view_explain': lambda ctx: view_card(ctx, t, lt_, 'explain'),
        'switch_off': lambda ctx: switch_card(ctx, t, lt_, 'off'), 'switch_cu': lambda ctx: switch_card(ctx, t, lt_, 'cu'),
        'who_saw': lambda ctx: who_saw_card(ctx, t, lt_, 'saw'), 'who_saw_x': lambda ctx: who_saw_card(ctx, t, lt_, 'x'), 'replay_key': lambda ctx: who_saw_card(ctx, t, lt_, 'replay'),
        'print_cu': lambda ctx: print_card(ctx, t, lt_, 'cu'), 'print_cu2': lambda ctx: print_card(ctx, t, lt_, 'cu2'), 'q_print': lambda ctx: print_card(ctx, t, lt_, 'q'),
        'soles_x': lambda ctx: print_card(ctx, t, lt_, 'x'), 'soles_ans': lambda ctx: print_card(ctx, t, lt_, 'ans'),
        'door_shoes': lambda ctx: door_card(ctx, t, lt_, 'plain'), 'door_shoes_cu': lambda ctx: door_card(ctx, t, lt_, 'cu'),
        'photo_cu': lambda ctx: camera_back(ctx, t, lt_, 'cu'), 'photo_cu2': lambda ctx: camera_back(ctx, t, lt_, 'cu2'), 'q_photo': lambda ctx: camera_back(ctx, t, lt_, 'plain'),
        'photo_ans': lambda ctx: camera_back(ctx, t, lt_, 'ans'), 'photo_stamp': lambda ctx: camera_back(ctx, t, lt_, 'stamp'),
        'recap': lambda ctx: recap_card(ctx, t, lt_, b), 'bag_gold': lambda ctx: bag_card(ctx, t, lt_), 'end_card': lambda ctx: end_card(ctx, t, lt_),
    }
    camz = {'door_shoes_cu': None}
    return cards[name], camz.get(name)

# ------------------------------------------------------------------ overlays
BADGE = {'c1': 'CLUE 1/4', 'c2': 'CLUE 2/4', 'c3': 'CLUE 3/4', 'sus': 'SUSPECTS', 'c4': 'CLUE 4/4', 'who': 'WHO DID IT?', 'rev': 'THE REVEAL'}
def overlays(ctx, t, b):
    sec = b['sec']
    if sec in BADGE:
        q = prog(t, SEC_START[sec] + 0.3, 0.4)
        lab = BADGE[sec]; w = text_w(ctx, lab, 30) + 50
        rrect(ctx, 40, 40, w, 58, 14); ctx.set_source_rgba(0.03, 0.06, 0.18, 0.82*q); ctx.fill()
        rrect(ctx, 40, 40, 10, 58, 4); ctx.set_source_rgba(*hexc('#ffd23f', q)); ctx.fill()
        text(ctx, lab, 40 + w/2 + 5, 80, 30, '#ffffff', alpha=q)
    if b.get('card') and t >= b['t0']:
        q = prog(t, b['t0'] + 0.1, 0.35)
        lab = b['card']; w = text_w(ctx, lab, 58) + 80
        ctx.save(); ctx.translate(W/2, 170 if b.get('timer') else 140); ctx.scale(back(q), back(q))
        rrect(ctx, -w/2, -55, w, 110, 22); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.88); ctx.fill()
        text(ctx, lab, 0, 22, 58, '#ffd23f'); ctx.restore()
    if b.get('timer') and t >= b['tt0'] - 0.25:
        p = clamp((t - b['tt0'])/(b['tt1'] - b['tt0']))
        ctx.rectangle(0, 0, W, 18); ctx.set_source_rgba(0, 0, 0, 0.6); ctx.fill()
        ctx.rectangle(0, 0, W*p, 18); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
        q = prog(t, b['tt0'] - 0.25, 0.3)
        ctx.save(); ctx.translate(W/2, H - 110); ctx.scale(back(q), back(q))
        rrect(ctx, -360, -48, 720, 96, 48); ctx.set_source_rgba(0.9, 0.12, 0.1, 0.92); ctx.fill()
        for dx in (-300, -278): ctx.rectangle(dx, -20, 12, 40); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        text(ctx, 'PAUSE THE VIDEO AND THINK', 22, 15, 38, '#ffffff'); ctx.restore()
    if b.get('ans'):
        q = prog(t, b['t0'] + b['d']*0.45, 0.35)
        if q > 0:
            lab = b['ans']; w = text_w(ctx, lab, 52) + 90
            ctx.save(); ctx.translate(W/2, H - 120); ctx.scale(back(q), back(q))
            rrect(ctx, -w/2, -52, w, 104, 22); ctx.set_source_rgba(0.04, 0.24, 0.12, 0.92); ctx.fill()
            ctx.set_source_rgba(*hexc('#2ad06a')); ctx.set_line_width(7); rrect(ctx, -w/2, -52, w, 104, 22); ctx.stroke()
            text(ctx, lab, 0, 18, 52, '#ffffff'); ctx.restore()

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
        out.append((nm, a, a + seg, max(1, int(seg/2.1))))
    return out

def draw_frame(ctx, t, bi=None):
    i = beat_at(t) if bi is None else bi
    b = B[i]; pl = plan(b)
    for (nm, a, z, nsub) in pl:
        if a <= t < z or (nm, a, z, nsub) == pl[-1]: break
    lt_ = t - a; dur = z - a
    k = sub_index(lt_, dur, nsub); sd = dur/nsub; slt = lt_ - k*sd
    fn, cams = shot(nm, b, t, lt_, dur)
    ctx.save()
    if cams:
        c = cams[k % len(cams)]
        p = clamp(slt/sd)
        drift = ((-1)**(k + i))*14
        cx, cy, z_ = kb(c, p, (drift, 0, 0.05))
        cam(ctx, cx, cy, z_)
    else:
        s = 1 + 0.035*clamp(lt_/max(dur, 0.1)); ctx.translate(W/2, H/2); ctx.scale(s, s); ctx.translate(-W/2, -H/2)
    fn(ctx)
    ctx.restore()
    if b.get('flash'):
        ctx.rectangle(0, 0, W, 6); ctx.set_source_rgba(1, 1, 1, 0)
    overlays(ctx, t, b)

def frame(ctx, t):
    i = beat_at(t); b = B[i]
    draw_frame(ctx, t, i)
    if i > 0 and B[i-1]['sec'] != b['sec'] and t < b['t0'] + 0.45 and t >= b['t0'] - 0.05:
        a = 1 - clamp((t - b['t0'] + 0.05)/0.5)
        ctx.push_group(); draw_frame(ctx, min(t, B[i-1]['end'] - 0.01), i - 1); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, H/2, 500, 1150, [(0, (0, 0, 0, 0)), (1, (0, 0, 0, 0.35))])); ctx.fill()
    if t < 0.6: ctx.set_source_rgba(0, 0, 0, 1 - t/0.6); ctx.paint()
    if t > TOTAL - 0.8: ctx.set_source_rgba(0, 0, 0, clamp((t - (TOTAL - 0.8))/0.8)); ctx.paint()

# ------------------------------------------------------------------ audio
def thunder(dur=2.6):
    n = int(dur*SR); tt = np.arange(n)/SR
    nz = np.random.default_rng(7).standard_normal(n)
    crack = A.lp(nz, 3000)*np.exp(-tt*9)*0.6
    rumble = A.lp(nz, 160)*(np.exp(-tt*1.4))*(1 - np.exp(-tt*20))*2.2
    return crack + rumble
def sting():
    out = np.zeros(int(2.2*SR))
    for f in (146.8, 174.6, 220.0, 293.7): A.add(out, A.pluck(f, 2.0, dec=1.2)*0.5, 0)
    A.add(out, A.bell(587.3, 1.8, 2.0)*0.3, int(0.05*SR))
    n = int(1.0*SR); tt = np.arange(n)/SR; A.add(out, A.lp(np.random.default_rng(1).standard_normal(n), 200)*np.exp(-tt*4)*0.8, 0)
    return out
def softtick():
    n = int(0.05*SR); tt = np.arange(n)/SR; return np.sin(2*np.pi*1500*tt)*np.exp(-tt*90)*0.35
def rain_noise(dur):
    n = int(dur*SR); nz = np.random.default_rng(3).standard_normal(n)
    return (A.lp(nz, 5000) - A.lp(nz, 900))*0.12

def mystery_bed(dur):
    n = int(dur*SR); y = np.zeros(n)
    prog_ = [(45, [57, 60, 64]), (41, [57, 60, 65]), (43, [55, 59, 62]), (40, [56, 59, 64])]   # A minor, a bit different from ep 1
    pat = [0, 2, 1, 2, 0, 1, 2, 1]
    step = 0.42; k = 0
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
            if nm.startswith('ext') or nm in ('police_away', 'view_dark', 'q_view', 'view_explain'):
                A.add(fx, rain_noise(z - a)*0.8, int(a*SR))
        if b.get('sfx') == 'thunder': A.add(fx, thunder()*0.7, int(b['t0']*SR))
        if b.get('sfx') == 'sting': A.add(fx, sting()*0.6, int((b['t0'] + 0.05)*SR))
        if b.get('timer'):
            tt = b['tt0']
            while tt < b['tt1']: A.add(fx, softtick(), int(tt*SR)); tt += 0.5
            A.add(fx, sfx2('right')*0.25, int(b['tt1']*SR))
        if b.get('ans'): A.add(fx, sfx2('right')*0.3, int((b['t0'] + b['d']*0.45)*SR))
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
        if sid == 'rev': continue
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
