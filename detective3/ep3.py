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

# ================================================================== episode 3 props / worlds / cards
BLACK = dict(SAJEEV, name='SHADOW', skin='#06060c', hair='#06060c', top_col='#06060c', shirt='#06060c', bot_col='#06060c', stache=None, beard=None, whistle=False)

def window_glass(ctx, t, broken=False, lit=True):
    x, y, w_, h_ = WIN
    pw, ph = w_/3, h_/2
    for r in range(2):
        for c in range(3):
            px, py = x + c*pw, y + r*ph
            if broken and r == 1 and c == 1:
                # jagged hole with shards still in the frame
                ctx.move_to(px, py); ctx.line_to(px + pw, py); ctx.line_to(px + pw, py + 40); ctx.line_to(px + pw*0.7, py + 70); ctx.line_to(px + pw*0.9, py + 20)
                ctx.line_to(px + pw*0.45, py + 90); ctx.line_to(px + pw*0.2, py + 30); ctx.line_to(px, py + 60); ctx.close_path()
                ctx.set_source_rgba(0.7, 0.8, 1, 0.16); ctx.fill()
                ctx.move_to(px, py + ph); ctx.line_to(px + pw*0.25, py + ph - 50); ctx.line_to(px + pw*0.1, py + ph - 90); ctx.line_to(px, py + ph - 70); ctx.close_path()
                ctx.move_to(px + pw, py + ph); ctx.line_to(px + pw*0.8, py + ph - 70); ctx.line_to(px + pw, py + ph - 120); ctx.close_path()
                ctx.set_source_rgba(0.7, 0.8, 1, 0.22); ctx.fill()
                ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(1.5)
                for k in range(6):
                    a = k*1.05; ctx.move_to(px + pw*0.45, py + 90); ctx.line_to(px + pw*0.45 + math.cos(a)*-60, py + 90 + math.sin(a)*-40)
                ctx.stroke()
            else:
                ctx.rectangle(px + 4, py + 4, pw - 8, ph - 8); ctx.set_source_rgba(0.7, 0.8, 1, 0.12); ctx.fill()
                ctx.move_to(px + 20, py + ph - 20); ctx.line_to(px + 60, py + 20); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.set_line_width(6); ctx.stroke()
    ctx.set_source_rgba(*hexc('#5a3014')); ctx.set_line_width(12)
    for c in (1, 2): ctx.move_to(x + c*pw, y); ctx.line_to(x + c*pw, y + h_)
    ctx.move_to(x, y + ph); ctx.line_to(x + w_, y + ph); ctx.stroke()

def cabinet_front(ctx, t, has_trophy=True, open_=False):
    cx, cy, cw, ch = CAB
    if has_trophy:
        glow(ctx, cx + cw/2, cy + 160, 220, (1, 0.85, 0.4), 0.25)
        trophy(ctx, cx + cw/2, cy + 255, 0.62, t)
    else:
        ellipse(ctx, cx + cw/2, cy + 250, 60, 10); ctx.set_source_rgba(0.6, 0.5, 0.35, 0.35); ctx.fill()   # clean ring in the dust
    # glass doors
    for k in range(2):
        gx = cx + k*cw/2
        if open_ and k == 1:
            ctx.move_to(cx + cw, cy); ctx.line_to(cx + cw + 90, cy - 20); ctx.line_to(cx + cw + 90, cy + ch - 70); ctx.line_to(cx + cw, cy + ch - 90); ctx.close_path()
            ctx.set_source_rgba(0.75, 0.85, 1, 0.22); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#4a2410')); ctx.set_line_width(8); ctx.stroke()
            continue
        ctx.rectangle(gx + 6, cy + 6, cw/2 - 12, ch - 102); ctx.set_source_rgba(0.75, 0.85, 1, 0.10); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc('#4a2410')); ctx.set_line_width(8); ctx.stroke()
        ctx.move_to(gx + 30, cy + 200); ctx.line_to(gx + 90, cy + 40); ctx.set_source_rgba(1, 1, 1, 0.12); ctx.set_line_width(10); ctx.stroke()

def boot_sole(ctx, x, y, s=1.0, mud=True, rot=0.0, alpha=1.0):
    """football-boot sole print: outline + round studs"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(0, -160); ctx.curve_to(62, -160, 70, -90, 64, -30); ctx.curve_to(58, 30, 46, 60, 42, 100); ctx.curve_to(38, 150, 20, 165, 0, 165)
    ctx.curve_to(-22, 165, -40, 150, -44, 100); ctx.curve_to(-50, 50, -64, 10, -62, -40); ctx.curve_to(-58, -110, -40, -160, 0, -160); ctx.close_path()
    ctx.set_source_rgba(*hexc('#5a3a1e', 0.75*alpha) if mud else hexc('#1a1a20', alpha)); ctx.fill()
    for (sx, sy) in ((-30, -120), (25, -125), (-40, -50), (38, -55), (0, -90), (-25, 20), (25, 20), (-20, 110), (20, 110)):
        ctx.arc(sx, sy, 14, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2a1a0c', 0.95*alpha) if mud else hexc('#c8c8d0', alpha)); ctx.fill()
    if mud:
        rnd = random.Random(4)
        for k in range(14):
            gx, gy = rnd.uniform(-50, 50), rnd.uniform(-140, 150)
            ctx.move_to(gx, gy); ctx.line_to(gx + rnd.uniform(-14, 14), gy - rnd.uniform(18, 34)); ctx.set_source_rgba(0.3, 0.7, 0.25, 0.95*alpha); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def office_world(ctx, t, b, lit=True, who=(), poses=None, pos=None, state='after', extra=()):
    """state 'before' = 8 PM (trophy in the cabinet, window whole) | 'after' = theft done (cabinet empty, window broken, muddy print)"""
    bgs.paint(ctx, 'office' if lit else 'office_dark')
    before = state == 'before'
    ctx.save()
    if not lit: ctx.push_group()
    cabinet_front(ctx, t, has_trophy=before or ('trophy' in extra), open_=('open' in extra))
    window_glass(ctx, t, broken=(not before) and ('whole' not in extra))
    if not before and 'noprint' not in extra: boot_sole(ctx, 600, FLOOR + 40, 0.32, rot=-1.3)
    if not lit:
        ctx.pop_group_to_source(); ctx.paint_with_alpha(0.25)
    ctx.restore()
    poses = poses or {}; pos = pos or {}
    base = {'T': 820, 'A': 1080, 'M': 1300, 'K': 1540, 'S': 1450, 'P': 1700}
    order = sorted(who, key=lambda k: pos.get(k, base.get(k, 960)))
    for k in order:
        x = pos.get(k, base.get(k, 960)); po = dict(face=1 if x < 960 else -1, expr='neutral'); po.update(poses.get(k, {}))
        po['talk'] = talk_of(b, k, t)
        sp = BLACK if k == 'shadow' else SPEC[k]
        human(ctx, x, FLOOR + (8 if k in 'MA' else 0), SW, sp, po, t)

def face_cam(k, x, z=3.0, dy=40, floor=FLOOR, s=SW):
    g = geo(SPEC[k]); return (x, floor + g['hc']*s + dy*(3.0/z), z)

def umbrella(ctx, x, y, s, col='#1a1a22'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-150, 0); ctx.curve_to(-140, -110, 140, -110, 150, 0)
    for k in range(6): ctx.curve_to(150 - k*50 - 10, -18, 150 - k*50 - 40, -18, 150 - (k + 1)*50, 0)
    ctx.close_path(); ctx.set_source(lin(ctx, 0, -100, 0, 0, [(0, lt(col, 0.15)), (1, col)])); ctx.fill()
    ctx.move_to(0, -100); ctx.line_to(0, 170); ctx.set_source_rgba(0.2, 0.2, 0.2, 1); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()

def ext_world(ctx, t, b, people=None, rain_a=0.35, dark=False):
    bgs.paint(ctx, 'school_dark' if dark else 'school')
    for (k, x, y, s, po) in (people or []):
        pp = dict(face=1, expr='neutral'); pp.update(po); pp['talk'] = talk_of(b, k, t)
        human(ctx, x, y, s, SPEC[k], pp, t)
    rain(ctx, t, rain_a)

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

LX = {'K': 330, 'L': 750, 'S': 1170, 'V': 1590}
LLAB = {'K': 'WATCHMAN', 'L': 'MUSIC TEACHER', 'S': 'PT TEACHER', 'V': 'CANTEEN'}
LNAME = {'K': 'KUNJAPPAN', 'L': 'LATHA', 'S': 'SAJEEV', 'V': 'VINOD'}
def lineup_world(ctx, t, b, focus=None, poses=None, dim=()):
    bgs.paint(ctx, 'lineup')
    poses = poses or {}
    for k in ('K', 'L', 'S', 'V'):
        x = LX[k]
        po = dict(face=1 if x < 960 else -1, expr='neutral'); po.update(poses.get(k, {})); po['talk'] = talk_of(b, k, t)
        if (focus and k != focus) or k in dim:
            ctx.push_group(); human(ctx, x, bgs.LINE_FLOOR, bgs.LINE_S, SPEC[k], po, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.45)
        else:
            if focus: glow(ctx, x, 600, 300, (1, 0.95, 0.75), 0.2)
            human(ctx, x, bgs.LINE_FLOOR, bgs.LINE_S, SPEC[k], po, t)
        rrect(ctx, x - 175, bgs.LINE_FLOOR + 14, 350, 62, 12); ctx.set_source_rgba(0.03, 0.03, 0.08, 0.9); ctx.fill()
        text(ctx, LLAB[k], x, bgs.LINE_FLOOR + 56, 30, '#ffd23f')

def lineup_head_cam(k, z=2.6):
    g = geo(SPEC[k]); return (LX[k], bgs.LINE_FLOOR + g['hc']*bgs.LINE_S + 80, z)

# ------------------------------------------------------------------ cards
def title_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_red')
    glow(ctx, W/2, 700, 520, (1, 0.8, 0.3), 0.3)
    trophy(ctx, W/2, 960, 1.35, t)
    text(ctx, 'DETECTIVE ARJUN', W/2, 150, 46, '#f0c860', alpha=prog(lt_, 0.1, 0.4))
    s = 1 + 0.03*sprog(lt_, 0, 3)
    ctx.save(); ctx.translate(W/2, 290); ctx.scale(s, s)
    text(ctx, 'WHO STOLE THE', 0, 0, 92, '#ffffff', alpha=prog(lt_, 0.2, 0.3))
    text(ctx, 'SCHOOL TROPHY?', 0, 110, 116, '#ffd23f', alpha=prog(lt_, 0.5, 0.3)); ctx.restore()
    text(ctx, 'A Malayalam detective riddle', W/2, 1040, 34, '#e0c8d0', alpha=prog(lt_, 1.0, 0.5))

def timeline_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    y = 560; ctx.rectangle(200, y - 5, 1520, 10); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    pts = ((360, '8:00 PM', 'OFFICE LOCKED'), (1060, '8:45 PM', 'RAIN STARTS'), (1560, '9:00 PM', 'GLASS CRASH'))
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

SUS4 = [('K', 'KUNJAPPAN', 'WATCHMAN', 0.05), ('L', 'LATHA', 'MUSIC TEACHER', 0.25), ('S', 'SAJEEV', 'PT TEACHER', 0.48), ('V', 'VINOD', 'CANTEEN', 0.72)]
def four_card(ctx, t, lt_, b, reveal):
    bgs.paint(ctx, 'card')
    dur = b['t1'] - b['t0']
    for i, (k, nm, role, at) in enumerate(SUS4):
        x = 330 + i*420; spec = SPEC[k]
        on = reveal and lt_ > at*dur
        q = prog(lt_, at*dur, 0.5) if reveal else 0
        glow(ctx, x, 560, 260, (1, 0.9, 0.6), 0.18*q)
        sp = spec if on else dict(spec, skin='#0c0a14', hair='#0c0a14', top_col='#0c0a14', shirt='#0c0a14', bot_col='#0c0a14', border='#0c0a14', stache=None, beard=None, whistle=False)
        human(ctx, x, 930, 0.8, sp, dict(face=1 if i < 2 else -1, expr='neutral'), t, shadow=True)
        if not on: text(ctx, '?', x, 330, 120, '#ffd23f', alpha=0.9)
        else:
            rrect(ctx, x - 190, 950, 380, 96, 14); ctx.set_source_rgba(0.05, 0.05, 0.12, 0.9*q); ctx.fill()
            text(ctx, nm, x, 992, 34, '#ffffff', alpha=q); text(ctx, role, x, 1030, 26, '#ffd23f', alpha=q)
    text(ctx, '4 PEOPLE. 1 THIEF.', W/2, 120, 60, '#ffffff')

def shards(ctx, x0, x1, y0, y1, n=40, seed=6, a=1.0):
    rnd = random.Random(seed)
    for k in range(n):
        x, y, r = rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(10, 34)
        ctx.save(); ctx.translate(x, y); ctx.rotate(rnd.uniform(0, 6.3))
        ctx.move_to(-r, 0); ctx.line_to(r*0.3, -r*0.5); ctx.line_to(r, r*0.2); ctx.line_to(0, r*0.4); ctx.close_path()
        ctx.set_source_rgba(0.82, 0.9, 1, 0.55*a); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.8*a); ctx.set_line_width(1.5); ctx.stroke()
        ctx.restore()

def floor_panel(ctx, x, y, w_, h_, kind):
    ctx.save(); ctx.rectangle(x, y, w_, h_); ctx.clip()
    if kind == 'in':   # office floor (red oxide) under the window
        ctx.set_source(lin(ctx, 0, y, 0, y + h_, [(0, '#9a3a2a'), (1, '#5a1a12')])); ctx.paint()
        ctx.rectangle(x, y, w_, h_*0.32); ctx.set_source(lin(ctx, 0, y, 0, y + h_*0.32, [(0, '#6a8a76'), (1, '#4a6a56')])); ctx.fill()
        for k in range(8): ctx.move_to(x + k*w_/7, y + h_*0.32); ctx.line_to(x + k*w_/7 - 80, y + h_); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(2); ctx.stroke()
    else:              # verandah outside (wet grey stone)
        ctx.set_source(lin(ctx, 0, y, 0, y + h_, [(0, '#6a6a72'), (1, '#3a3a42')])); ctx.paint()
        ctx.rectangle(x, y, w_, h_*0.32); ctx.set_source(lin(ctx, 0, y, 0, y + h_*0.32, [(0, '#c8b48a'), (1, '#a8946a')])); ctx.fill()
        for k in range(6): ellipse(ctx, x + 60 + k*130, y + h_*0.8 + (k % 2)*30, 70, 10); ctx.set_source_rgba(0.6, 0.7, 0.9, 0.2); ctx.fill()
        shards(ctx, x + 40, x + w_ - 40, y + h_*0.42, y + h_ - 40, 46)
    # window sill strip at the top
    ctx.rectangle(x, y + h_*0.28, w_, 26); ctx.set_source_rgba(*hexc('#5a3014')); ctx.fill()
    ctx.restore()

def glass_card(ctx, t, lt_, mode):
    ctx.set_source(lin(ctx, 0, 0, 0, H, [(0, '#16182a'), (1, '#07080f')])); ctx.paint()
    if mode == 'in':
        floor_panel(ctx, 0, 0, W, H, 'in'); text(ctx, 'INSIDE THE OFFICE', W/2, 120, 56, '#ffffff'); return
    if mode == 'out':
        floor_panel(ctx, 0, 0, W, H, 'out'); rain(ctx, t, 0.25); text(ctx, 'OUTSIDE, ON THE VERANDAH', W/2, 120, 56, '#ffffff'); return
    if mode == 'arrow':
        text(ctx, 'WHERE DOES BROKEN GLASS FALL?', W/2, 120, 56, '#ffd23f')
        for i, (lab, side) in enumerate((('HIT FROM OUTSIDE', -1), ('HIT FROM INSIDE', 1))):
            cx = 520 + i*880; q = prog(lt_, 0.3 + i*1.6, 0.4)
            rrect(ctx, cx - 380, 200, 760, 760, 30); ctx.set_source_rgba(0.1, 0.14, 0.28, 0.9); ctx.fill()
            text(ctx, 'OUTSIDE', cx - 220, 280, 34, '#9ec4ff'); text(ctx, 'INSIDE', cx + 220, 280, 34, '#ffd8a0')
            ctx.rectangle(cx - 12, 320, 24, 420); ctx.set_source_rgba(0.75, 0.85, 1, 0.7); ctx.fill()
            ctx.rectangle(cx - 360, 740, 720, 14); ctx.set_source_rgba(0.6, 0.6, 0.65, 1); ctx.fill()
            # fist arrow
            dd = -side
            ctx.set_source_rgba(*hexc('#ffd23f', q)); ctx.set_line_width(16); ctx.move_to(cx - dd*300, 520); ctx.line_to(cx - dd*60, 520); ctx.stroke()
            ctx.move_to(cx - dd*25, 520); ctx.line_to(cx - dd*70, 485); ctx.line_to(cx - dd*70, 555); ctx.close_path(); ctx.fill()
            # shards land on the far side
            q2 = prog(lt_, 0.8 + i*1.6, 0.5); fall = sprog(lt_, 0.8 + i*1.6, 0.8)
            sx0 = cx + 60 if dd > 0 else cx - 330
            shards(ctx, sx0, sx0 + 270, 560 + 150*fall, 730, 16, seed=10 + i, a=q2)
            text(ctx, lab, cx, 860, 44, '#ffffff', alpha=q)
            text(ctx, 'GLASS FALLS INSIDE' if i == 0 else 'GLASS FALLS OUTSIDE', cx, 920, 34, '#ff8a8a' if i == 0 else '#7ef0a0', alpha=q2)
        if lt_ > 3.6: green_box(ctx, 1400 - 390, 190, 780, 780, prog(lt_, 3.6, 0.3))
        return
    # split view (q / explain)
    floor_panel(ctx, 60, 330, 880, 700, 'in'); floor_panel(ctx, 980, 330, 880, 700, 'out')
    ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(4); ctx.rectangle(60, 330, 880, 700); ctx.rectangle(980, 330, 880, 700); ctx.stroke()
    text(ctx, 'INSIDE (OFFICE)', 500, 305, 44, '#ffd8a0'); text(ctx, 'OUTSIDE (VERANDAH)', 1420, 305, 44, '#9ec4ff')
    if mode == 'explain':
        marker(ctx, 420, 780, 1, 'NO GLASS HERE', prog(lt_, 0.5, 0.3))
        marker(ctx, 1300, 840, 2, 'ALL THE GLASS', prog(lt_, 1.6, 0.3))
        green_box(ctx, 970, 320, 900, 720, prog(lt_, 2.4, 0.3))

KEYW = [('K', 'KUNJAPPAN', True), ('L', 'LATHA', True), ('S', 'SAJEEV', True), ('V', 'VINOD', False)]
def keybox_card(ctx, t, lt_, mode):
    if mode == 'box':
        ctx.set_source(lin(ctx, 0, 0, 0, H, [(0, '#a8c4b0'), (1, '#6a8a76')])); ctx.paint()
        glow(ctx, 960, 500, 700, (1, 1, 0.9), 0.2)
        rrect(ctx, 560, 120, 800, 840, 30); ctx.set_source(lin(ctx, 560, 0, 1360, 0, [(0, '#7a8088'), (0.5, '#b8bcc4'), (1, '#5a6068')])); ctx.fill_preserve(); outline(ctx, 4, 0.6)
        text(ctx, 'STAFF ROOM KEYS', 960, 210, 48, '#1a1a22')
        for r in range(3):
            for c in range(4):
                kx, ky = 680 + c*180, 300 + r*170
                ctx.arc(kx, ky, 10, 0, 2*math.pi); ctx.set_source_rgba(0.2, 0.2, 0.22, 1); ctx.fill()
                empty = (r == 0 and c == 1) and lt_ < 99 and False
                if not empty:
                    ctx.save(); ctx.translate(kx, ky + 50); ctx.rotate(0.05*math.sin(t*2 + c))
                    ctx.arc(0, -20, 16, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e8b84a')); ctx.set_line_width(7); ctx.stroke()
                    ctx.rectangle(-4, -6, 8, 60); ctx.fill(); ctx.rectangle(4, 36, 14, 8); ctx.fill(); ctx.restore()
                    rrect(ctx, kx - 34, ky + 112, 68, 28, 6); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
                    text(ctx, ['OFFICE', 'LIB', 'LAB', 'MUSIC', 'STORE', 'HALL', 'GATE', 'SHED', 'BUS', 'ROOM 1', 'ROOM 2', 'ROOM 3'][r*4 + c], kx, ky + 133, 17, '#1a1a22')
        # number lock
        rrect(ctx, 760, 820, 400, 110, 20); ctx.set_source(lin(ctx, 0, 820, 0, 930, [(0, '#e8c050'), (1, '#9a7010')])); ctx.fill()
        for k in range(4):
            rrect(ctx, 790 + k*90, 840, 70, 70, 10); ctx.set_source_rgba(0.1, 0.1, 0.12, 1); ctx.fill(); text(ctx, '?', 825 + k*90, 895, 46, '#ffd23f')
        marker(ctx, 1180, 870, 1, 'NUMBER LOCK', prog(lt_, 0.8, 0.3))
        return
    bgs.paint(ctx, 'card_blue')
    text(ctx, 'WHO KNOWS THE KEY-BOX CODE?', W/2, 140, 58, '#ffd23f')
    for i, (k, nm, knows) in enumerate(KEYW):
        x = 300 + i*440
        q = prog(lt_, 0.2 + i*0.35, 0.35)
        ctx.save(); ctx.rectangle(x - 190, 220, 380, 640); ctx.clip()
        rrect(ctx, x - 190, 220, 380, 640, 26); ctx.set_source(lin(ctx, 0, 220, 0, 860, [(0, '#24305a'), (1, '#121a36')])); ctx.fill()
        human(ctx, x, 1140, 1.0, SPEC[k], dict(face=1 if i < 2 else -1, expr='neutral' if knows else 'sad'), t)
        ctx.restore()
        text(ctx, nm, x, 920, 44, '#ffffff', alpha=q)
        if knows: tick(ctx, x + 130, 280, 44, prog(lt_, 0.4 + i*0.35, 0.3))
        else:
            xmark(ctx, x, 540, 120, prog(lt_, 1.2, 0.3))
            q2 = prog(lt_, 1.5, 0.3); rrect(ctx, x - 200, 960, 400, 80, 14); ctx.set_source_rgba(*hexc('#e8283a', q2)); ctx.fill()
            text(ctx, 'NO CODE, NO KEY', x, 1012, 32, '#ffffff', alpha=q2)

def print_card(ctx, t, lt_, mode):
    ctx.set_source(lin(ctx, 0, 0, 0, H, [(0, '#9a3a2a'), (1, '#4a120e')])); ctx.paint()
    for k in range(-3, 7): ctx.move_to(k*360, 0); ctx.line_to(k*360 + 220, H); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(4); ctx.stroke()
    glow(ctx, 760, 260, 700, (1, 0.85, 0.7), 0.12)
    if mode in ('studs',):
        boot_sole(ctx, 600, 560, 2.4, rot=-0.15)
        rrect(ctx, 1120, 170, 640, 760, 30); ctx.set_source_rgba(0.04, 0.04, 0.1, 0.85); ctx.fill()
        text(ctx, "SAJEEV'S FOOTBALL BOOT", 1440, 240, 36, '#ffd23f')
        boot_sole(ctx, 1440, 600, 1.6, mud=False)
        marker(ctx, 600 + 160, 330, 1, 'ROUND STUD MARKS', prog(lt_, 0.4, 0.3))
        marker(ctx, 1590, 420, 2, 'SAME STUDS', prog(lt_, 1.4, 0.3), side=-1)
        green_box(ctx, 1130, 180, 620, 740, prog(lt_, 2.2, 0.3)); return
    boot_sole(ctx, W/2, 560, 2.8, rot=-0.15)
    if mode == 'explain':
        marker(ctx, W/2 + 230, 330, 1, 'WET MUD', prog(lt_, 0.5, 0.3))
        marker(ctx, W/2 - 230, 620, 2, 'FRESH GRASS', prog(lt_, 1.5, 0.3), side=-1)

def map_card(ctx, t, lt_, mode):
    """top-down school map"""
    ctx.set_source(lin(ctx, 0, 0, 0, H, [(0, '#18203a'), (1, '#0a0e1c')])); ctx.paint()
    ctx.save(); ctx.translate(90, 95); ctx.scale(0.9, 0.9); _map(ctx, t, lt_, mode); ctx.restore()

def _map(ctx, t, lt_, mode):
    # ground
    gq = 1.0
    rrect(ctx, 220, 520, 1000, 470, 20); ctx.set_source(lin(ctx, 0, 520, 0, 990, [(0, '#2a7a3a'), (1, '#1a5a2a')])); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(4); rrect(ctx, 260, 560, 920, 390, 6); ctx.stroke()
    ctx.move_to(720, 560); ctx.line_to(720, 950); ctx.stroke(); ctx.arc(720, 755, 70, 0, 2*math.pi); ctx.stroke()
    text(ctx, 'FOOTBALL GROUND', 720, 830, 40, '#ffffff')
    # building (offices) along the top
    rrect(ctx, 220, 150, 1000, 300, 16); ctx.set_source_rgba(*hexc('#c8b48a')); ctx.fill()
    for (x, lab) in ((240, 'OFFICE'), (580, 'STAFF ROOM'), (900, 'MUSIC ROOM (UP)')):
        rrect(ctx, x, 170, 300, 170, 10); ctx.set_source_rgba(*hexc('#e8dcc0')); ctx.fill(); text(ctx, lab, x + 150, 268, 30, '#2a2a30')
    # roofed corridor
    ctx.rectangle(220, 360, 1000, 80); ctx.set_source_rgba(*hexc('#8a7a5a')); ctx.fill()
    text(ctx, 'ROOFED CORRIDOR', 720, 412, 30, '#ffffff')
    # shed, canteen, gate
    rrect(ctx, 1300, 600, 300, 200, 14); ctx.set_source_rgba(*hexc('#5a6470')); ctx.fill(); text(ctx, 'SPORTS SHED', 1450, 712, 30, '#ffffff')
    rrect(ctx, 1300, 180, 300, 160, 14); ctx.set_source_rgba(*hexc('#8a5a3a')); ctx.fill(); text(ctx, 'CANTEEN', 1450, 272, 30, '#ffffff')
    rrect(ctx, 1660, 880, 200, 120, 14); ctx.set_source_rgba(*hexc('#3a3a42')); ctx.fill(); text(ctx, 'GATE', 1760, 952, 34, '#ffd23f')
    if mode == 'ground':
        green_box(ctx, 210, 510, 1020, 490, prog(lt_, 0.4, 0.3))
        marker(ctx, 1150, 620, 1, 'MUD + GRASS ONLY HERE', prog(lt_, 0.7, 0.3), side=-1)
    if mode == 'corridor':
        green_box(ctx, 210, 140, 1020, 320, prog(lt_, 0.3, 0.3))
        marker(ctx, 300, 480, 1, 'ALL UNDER A ROOF: NO MUD', prog(lt_, 0.6, 0.3))
    if mode in ('gate', 'q', 'explain'):
        ctx.set_source_rgba(*hexc('#ffd23f')); ctx.set_line_width(6); ctx.set_dash([18, 12])
        ctx.move_to(1700, 880); ctx.line_to(390, 340); ctx.stroke(); ctx.set_dash([])
        rrect(ctx, 960, 560, 260, 70, 14); ctx.set_source_rgba(0.05, 0.05, 0.1, 0.9); ctx.fill(); text(ctx, '200 m', 1090, 610, 44, '#ffd23f')
    if mode == 'explain':
        q = prog(lt_, 0.4, 0.3)
        human(ctx, 1760, 860, 0.2, KUNJAPPAN, dict(face=-1, arm_r='hold', hold_prop='tea'), t)
        ctx.arc(1840, 820, 50*back(q), 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        text(ctx, '9:00', 1840, 834, 34, '#e8283a', alpha=q)
        rrect(ctx, 240, 170, 300, 170, 10); ctx.set_source_rgba(*hexc('#e8283a', 0.35*prog(lt_, 1.2, 0.3))); ctx.fill()
        marker(ctx, 390, 120, 1, 'GLASS BROKEN AT 9:00', prog(lt_, 1.2, 0.3))
        marker(ctx, 1500, 1010, 2, 'KUNJAPPAN AT 9:00', prog(lt_, 2.4, 0.3), side=-1)
    if mode == 'route':
        pts = [(1450, 600), (1000, 520), (720, 360), (390, 340)]
        p = sprog(lt_, 0.2, 2.5); n = len(pts) - 1
        ctx.set_source_rgba(*hexc('#ff5a5a')); ctx.set_line_width(8); ctx.set_dash([20, 12]); ctx.move_to(*pts[0])
        for i in range(1, n + 1):
            seg = clamp(p*n - (i - 1))
            if seg <= 0: break
            ctx.line_to(lerp(pts[i-1][0], pts[i][0], seg), lerp(pts[i-1][1], pts[i][1], seg))
        ctx.stroke(); ctx.set_dash([])
        marker(ctx, 1000, 520, 1, 'MUD (8:50)', prog(lt_, 0.8, 0.3))
        marker(ctx, 730, 300, 2, 'SPARE KEY', prog(lt_, 1.6, 0.3))
        marker(ctx, 390, 120, 3, 'OFFICE (9:00)', prog(lt_, 2.4, 0.3))

def clock_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card_blue')
    cx, cy = 960, 520
    ctx.arc(cx, cy, 300, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f8f4e8')); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#5a3a1a')); ctx.set_line_width(24); ctx.stroke()
    for k in range(12):
        a = k*math.pi/6; ctx.move_to(cx + math.sin(a)*240, cy - math.cos(a)*240); ctx.line_to(cx + math.sin(a)*275, cy - math.cos(a)*275)
    ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.set_line_width(8); ctx.stroke()
    if mode == '850':
        mins = lerp(50, 75, sprog(lt_, 0.8, 2.2)); h = 8 + mins/60
        a_m = mins/60*2*math.pi
        # red arc = time away
        ctx.arc(cx, cy, 190, -math.pi/2 + 50/60*2*math.pi, -math.pi/2 + a_m); ctx.set_source_rgba(*hexc('#e8283a', 0.8)); ctx.set_line_width(30); ctx.stroke()
        text(ctx, 'TEACHER LEFT 8:50', 960, 920, 50, '#ffffff', alpha=prog(lt_, 0.3, 0.3))
        text(ctx, 'BACK AFTER 9:15', 960, 990, 50, '#ffd23f', alpha=prog(lt_, 2.6, 0.3))
    else:
        mins = 0; h = 9
        q = prog(lt_, 0.5, 0.3)
        for i, (lab, x) in enumerate((('WATCHMAN', 330), ('TEA VENDOR', 960), ('MUSIC STUDENTS', 1590))):
            rrect(ctx, x - 230, 880, 460, 80, 16); ctx.set_source_rgba(0.05, 0.05, 0.12, 0.9*prog(lt_, 0.5 + i*0.4, 0.3)); ctx.fill()
            text(ctx, lab, x, 932, 36, '#ffffff', alpha=prog(lt_, 0.5 + i*0.4, 0.3))
        text(ctx, 'CRASH HEARD AT 9:00', 960, 120, 60, '#ffd23f')
        a_m = 0
    a_h = (h % 12)/12*2*math.pi
    ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(cx, cy); ctx.line_to(cx + math.sin(a_h)*150, cy - math.cos(a_h)*150); ctx.set_line_width(18); ctx.stroke()
    ctx.move_to(cx, cy); ctx.line_to(cx + math.sin(a_m)*230, cy - math.cos(a_m)*230); ctx.set_line_width(10); ctx.stroke()
    ctx.arc(cx, cy, 16, 0, 2*math.pi); ctx.fill()

def boots_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'shed')
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0, 0.45); ctx.fill()
    glow(ctx, 760, 560, 600, (1, 0.9, 0.7), 0.25)
    for k, x in enumerate((420, 1000)):   # two boots, side view, big
        ctx.save(); ctx.translate(x - 60, 860); ctx.scale(5.2, 5.2)
        sp = dict(SAJEEV); hh = 120
        from chars import shoe as _shoe
        _shoe(ctx, sp, 0, 0, hh, 1, 1); ctx.restore()
    rrect(ctx, 1320, 260, 480, 560, 26); ctx.set_source_rgba(0.04, 0.04, 0.1, 0.85); ctx.fill()
    text(ctx, 'SHED FLOOR', 1560, 330, 40, '#ffd23f')
    ctx.rectangle(1360, 370, 400, 300); ctx.set_source(lin(ctx, 0, 370, 0, 670, [(0, '#9a9a9e'), (1, '#6a6a70')])); ctx.fill()
    rnd = random.Random(2)
    for k in range(60): ctx.arc(rnd.uniform(1360, 1760), rnd.uniform(370, 670), rnd.uniform(1, 3), 0, 2*math.pi); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
    text(ctx, 'DRY CEMENT', 1560, 740, 40, '#ffffff')
    if mode == 'explain':
        marker(ctx, 760, 820, 1, 'FRESH WET MUD', prog(lt_, 0.5, 0.3))
        marker(ctx, 330, 700, 2, 'GRASS', prog(lt_, 1.5, 0.3), side=-1)
        q = prog(lt_, 2.6, 0.3)
        rrect(ctx, 420, 900, 1080, 110, 20); ctx.set_source_rgba(*hexc('#e8283a', 0.92*q)); ctx.fill()
        text(ctx, 'RAIN STARTED 8:45. HE WENT OUT!', 960, 972, 48, '#ffffff', alpha=q)

def recap_card(ctx, t, lt_, b):
    bgs.paint(ctx, 'card')
    text(ctx, 'THE CLUES', W/2, 150, 70, '#ffd23f')
    for i, lab in enumerate(('KNEW THE KEY-BOX CODE', 'MUD FROM THE GROUND', 'LIED ABOUT THE SHED', 'IN THE OFFICE AT 9:00')):
        x = 270 + i*460
        q = prog(lt_, 0.2 + i*0.5, 0.35)
        ctx.save(); ctx.translate(x, 540); ctx.scale(back(q), back(q))
        rrect(ctx, -200, -260, 400, 520, 30); ctx.set_source(lin(ctx, 0, -260, 0, 260, [(0, '#24305a'), (1, '#121a36')])); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#1e6ae8')); ctx.set_line_width(5); ctx.stroke()
        ctx.arc(-150, -210, 30, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1e6ae8')); ctx.fill(); text(ctx, str(i + 1), -150, -198, 34, '#ffffff')
        if i == 0:
            rrect(ctx, -120, -100, 240, 110, 18); ctx.set_source_rgba(*hexc('#e8c050')); ctx.fill()
            for k in range(4): rrect(ctx, -105 + k*55, -85, 45, 80, 8); ctx.set_source_rgba(0.1, 0.1, 0.12, 1); ctx.fill(); text(ctx, '?', -82 + k*55, -28, 40, '#ffd23f')
        elif i == 1: boot_sole(ctx, 0, -40, 0.75, rot=-0.2)
        elif i == 2:
            ctx.save(); ctx.translate(0, 40); ctx.scale(1.6, 1.6)
            from chars import shoe as _shoe
            _shoe(ctx, SAJEEV, 0, 0, 120, 1, 1); ctx.restore()
            text(ctx, '?!', 90, -80, 80, '#e8283a')
        else:
            ctx.arc(0, -40, 110, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f8f4e8')); ctx.fill()
            ctx.move_to(0, -40); ctx.line_to(0, -130); ctx.move_to(0, -40); ctx.line_to(-75, -40); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.set_line_width(10); ctx.stroke()
        text(ctx, lab, 0, 220, 30 if len(lab) < 18 else 25, '#ffffff')
        ctx.restore()

def bag_card(ctx, t, lt_):
    bgs.paint(ctx, 'shed')
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0, 0.5); ctx.fill()
    glow(ctx, 960, 600, 600, (1, 0.8, 0.3), 0.35*prog(lt_, 0.5, 0.6))
    p = sprog(lt_, 0.3, 1.0)
    # big net bag
    ctx.move_to(560, 980); ctx.curve_to(480, 700, 620, 420, 960, 400); ctx.curve_to(1300, 420, 1440, 700, 1360, 980); ctx.close_path()
    ctx.set_source_rgba(0.15, 0.15, 0.2, 0.55); ctx.fill()
    for k, (bx, by) in enumerate(((700, 880), (860, 900), (1060, 890), (1220, 870), (760, 740), (1160, 730))):
        ctx.arc(bx, by, 80, 0, 2*math.pi); ctx.set_source_rgba(0.95, 0.95, 0.95, 1); ctx.fill()
        for a in range(5): ctx.arc(bx + 40*math.cos(a*1.26 + k), by + 40*math.sin(a*1.26 + k), 18, 0, 2*math.pi); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.fill()
    trophy(ctx, 960, 900 - 120*p, 1.15, t)
    ctx.set_source_rgba(0.9, 0.9, 0.9, 0.45); ctx.set_line_width(3)
    for k in range(16): ctx.move_to(540 + k*55, 1000); ctx.line_to(700 + k*35, 420)
    for k in range(10): ctx.move_to(520, 980 - k*60); ctx.line_to(1400, 980 - k*60)
    ctx.stroke()
    text(ctx, 'FOUND IN THE FOOTBALL BAG!', W/2, 200, 70, '#ffd23f', alpha=prog(lt_, 1.0, 0.4))

def end_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    human(ctx, 230, 1040, 0.95, ARJUN, dict(face=1, expr='smile', arm_r='wave'), t)
    human(ctx, 1640, 1040, 0.95, MEENU, dict(face=-1, expr='laugh', arm_l='chips', arm_r='eat'), t)
    trophy(ctx, W/2, 1040, 0.8, t)
    text(ctx, 'DID YOU CATCH THE CULPRIT?', W/2, 300, 64, '#ffffff', alpha=prog(lt_, 0.1, 0.4))
    text(ctx, 'Comment your answer!', W/2, 400, 56, '#ffd23f', alpha=prog(lt_, 0.6, 0.4))
    q = prog(lt_, 2.5, 0.4); pp = 1 + 0.05*math.sin(t*6)
    ctx.save(); ctx.translate(W/2, 560); ctx.scale(back(q)*pp, back(q)*pp)
    rrect(ctx, -330, -70, 660, 140, 70); ctx.set_source_rgba(*hexc('#e62117')); ctx.fill()
    text(ctx, 'SUBSCRIBE', 0, 22, 66, '#ffffff'); ctx.restore()
    text(ctx, 'for more mysteries!', W/2, 710, 48, '#ffffff', alpha=q)

# ------------------------------------------------------------------ shots
def sub_index(lt_, dur, n_sub): return min(n_sub - 1, int(lt_/(dur/n_sub)))

def shot(name, b, t, lt_, dur):
    sec = b['sec']; bt = t - b['t0']
    meenu_pose = dict(arm_l='chips', arm_r='eat' if b.get('meenu_eat') else 'down', expr='smile' if b['spk'] == 'M' else 'neutral')
    arjun_pose = dict(arm_l='notebook', arm_r='write' if b['spk'] != 'A' else 'chin', expr='think')
    # ----- school exterior
    if name.startswith('ext'):
        people = []
        if name in ('ext_arrive', 'ext_arrive_two', 'ext_meenu'):
            p = clamp((t - b['t0'])/4.0) if name == 'ext_arrive' else 1
            bx = lerp(1300, 1000, p); wk = 0.6 if (name == 'ext_arrive' and p < 1) else 0
            people = [('A', bx, EXT_FLOOR, 0.42, dict(face=-1, walk=wk)), ('M', bx + 130, EXT_FLOOR + 6, 0.42, dict(face=-1, walk=wk, arm_l='chips', arm_r='eat', expr='smile'))]
        def d(ctx):
            ext_world(ctx, t, b, people, 0.35 if name not in ('ext_wide', 'ext_banner') or sec != 'intro' or b is not B[0] else 0.0)
            if name in ('ext_arrive', 'ext_arrive_two', 'ext_meenu'):
                for (k, x, y, s, po) in people: umbrella(ctx, x + (10 if k == 'A' else 0), y - 900*SPEC[k]['h']*s - 20, 0.55, '#1a1a22' if k == 'A' else '#d8487a')
        g = geo(MEENU)
        cams = {'ext_wide': [(960, 540, 1.0), (960, 560, 1.15)], 'ext_banner': [(960, 590, 2.2)], 'ext_rain': [(1000, 600, 1.4)], 'ext_ground': [(700, 880, 1.8), (400, 820, 1.5)],
                'ext_arrive': [(1100, 800, 1.5)], 'ext_arrive_two': [(1080, 840, 2.2), (1000, 760, 1.4)], 'ext_meenu': [(1130, EXT_FLOOR + g['hc']*0.42 + 20, 3.4)]}[name]
        return d, cams
    # ----- flashback in the office (8 PM)
    if name.startswith('fb_'):
        po = {'T': dict(expr='smile', arm_l='down', arm_r='down', face=1)}; pos = {'T': 800}
        if name == 'fb_lock': po['T'] = dict(arm_r='give', give_prop='key', expr='neutral', face=1); pos['T'] = 1060
        def d(ctx):
            office_world(ctx, t, b, True, ('T',), po, pos, state='before')
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.55, 0.4, 0.2, 0.28); ctx.fill()
            text(ctx, '8:00 PM', 1760, 90, 46, '#ffffff')
        cams = {'fb_trophy': [(CAB[0] + CAB[2]/2, CAB[1] + 150, 3.2), (CAB[0] + CAB[2]/2, CAB[1] + 200, 2.2)], 'fb_wide': [(960, 560, 1.1)],
                'fb_lock': [(1000, 640, 1.7), face_cam('T', 1060, 2.6)]}[name]
        return d, cams
    # ----- dark office (cold open) and the smash
    if name.startswith('dark_'):
        def d(ctx):
            office_world(ctx, t, b, False, (), state='after' if name == 'dark_smash' else 'before', extra=('noprint', 'whole') if name != 'dark_smash' else ('noprint',))
            if name == 'dark_shadow':
                p = prog(t - b['t0'], 0, 3.0); x = lerp(1500, 760, p)
                human(ctx, x, FLOOR, SW, BLACK, dict(face=-1, walk=0.6 if p < 1 else 0), t)
                glow(ctx, x - 200, FLOOR - 300, 160, (1, 0.95, 0.8), 0.25)
            if name == 'dark_cabinet':
                human(ctx, 860, FLOOR, SW, BLACK, dict(face=-1, arm_r='up', arm_l='down'), t)
            if name == 'dark_smash':
                q = prog(t - b['t0'], 0.0, 0.25)
                human(ctx, 1220, FLOOR, SW, BLACK, dict(face=1, arm_r='point', arm_l='down'), t)
                if lt_ < 1.0: glow(ctx, WIN[0] + WIN[2]/2, WIN[1] + WIN[3]*0.75, 300, (0.8, 0.9, 1), 0.5*(1 - lt_))
                text(ctx, '9:00 PM', 1760, 90, 46, '#ffffff')
        cams = {'dark_shadow': [(1000, 600, 1.3)], 'dark_cabinet': [(600, 560, 1.9)], 'dark_smash': [(1450, 520, 1.6), (WIN[0] + WIN[2]/2, WIN[1] + WIN[3]/2, 2.3)]}[name]
        return d, cams
    # ----- gate
    if name.startswith('gate') or name == 'mammu_cu':
        def d(ctx):
            bgs.paint(ctx, 'gate')
            crash = name == 'gate_crash'
            run = crash and lt_ > 0.8
            kx = 1250 - (lerp(0, 700, prog(lt_, 0.8, 2.0)) if run else 0)
            human(ctx, 1640, 1000, 0.48, MAMMU, dict(face=-1, expr='shock' if crash else 'smile', arm_r='hold', hold_prop='tea', talk=talk_of(b, 'Q', t)), t)
            human(ctx, kx, 1010, 0.48, KUNJAPPAN, dict(face=-1 if run else 1, expr='shock' if crash else 'smile', walk=0.9 if run else 0, arm_r='down' if run else 'hold', hold_prop='tea', talk=talk_of(b, 'K', t)), t)
            rain(ctx, t, 0.3)
            if crash and lt_ < 1.2:
                text(ctx, 'CRASH!', 600, 300, 120 + 20*lt_, '#ffd23f', alpha=1 - prog(lt_, 0.8, 0.4))
            text(ctx, '9:00 PM', 1760, 90, 46, '#ffffff')
        gm = geo(MAMMU)
        cams = {'gate_wide': [(1200, 640, 1.25), (1400, 700, 1.6)], 'gate_crash': [(1300, 660, 1.5), (900, 640, 1.2)],
                'mammu_cu': [(1640, 1000 + gm['hc']*0.48 + 30, 3.4), (1500, 760, 1.9)]}[name]
        return d, cams
    if name in ('torch_window', 'cabinet_empty'):
        def d(ctx):
            office_world(ctx, t, b, False, (), state='after', extra=('noprint',))
            if name == 'torch_window':
                bx = WIN[0] + WIN[2]/2 + 160*math.sin(t*1.3); by = WIN[1] + WIN[3]*0.7
                glow(ctx, bx, by, 260, (1, 0.95, 0.75), 0.55)
            else:
                glow(ctx, CAB[0] + CAB[2]/2, CAB[1] + 200, 240, (1, 0.95, 0.75), 0.5)
                marker(ctx, CAB[0] + CAB[2]/2 + 90, CAB[1] + 230, 1, 'EMPTY!', prog(lt_, 0.6, 0.3))
        cams = {'torch_window': [(WIN[0] + WIN[2]/2, WIN[1] + WIN[3]/2 + 40, 2.2)], 'cabinet_empty': [(CAB[0] + CAB[2]/2, CAB[1] + 200, 2.6)]}[name]
        return d, cams
    # ----- investigation in the office (T, A, M, K)
    off_names = ('off_meet_wide', 'off_meet_two', 'thomas_cu', 'arjun_cu', 'arjun_note', 'arjun_stroke', 'off_wide', 'off_walk', 'kunj_cu', 'off_window',
                 'meenu_cu', 'meenu_note', 'meenu_chips', 'off_print', 'two_print', 'point_wide', 'saj_shock', 'saj_down', 'end_three', 'arjun_smile', 'sus_s_cu', 'kunj_cu')
    if name in off_names:
        who = ['T', 'A', 'M']; pos = {}; po = {'A': dict(arjun_pose), 'M': dict(meenu_pose), 'T': dict(expr='sad' if b['spk'] == 'T' and sec == 'intro' else 'neutral', arm_l='down')}
        if sec in ('c1', 'c4') or name == 'kunj_cu': who = ['T', 'A', 'M', 'K']; po['K'] = dict(expr='scared' if b['spk'] == 'K' else 'neutral', arm_l='down', arm_r='torch')
        if name == 'arjun_stroke': po['A'] = dict(arm_l='hip', arm_r='chin', expr='think')
        if name == 'meenu_note': po['M'] = dict(arm_l='notebook', arm_r='write', expr='smile')
        if name == 'off_walk':
            p = prog(t - b['t0'], 0.2, 2.5); pos['A'] = lerp(1080, 1180, p); po['A'] = dict(walk=0.6 if p < 1 else 0, expr='think', face=1)
        if name == 'off_window': po['A'] = dict(arm_l='hip', arm_r='chin', expr='think', look=(0.6, -0.4), face=1); po['M']['look'] = (0.5, -0.4)
        if sec == 'c2' or name in ('off_print', 'two_print'):
            pos['A'] = 820; pos['M'] = 1060; pos['T'] = 400
            po['A'] = dict(arm_l='hip', arm_r='chin', expr='think', look=(-0.5, 1.0), tilt=0.12, face=-1); po['M']['face'] = -1
        if name == 'sus_s_cu' or (sec == 'c3'):
            who = ['A', 'M', 'S']; pos = {'A': 760, 'M': 520, 'S': 1350}
            po['S'] = dict(expr='smug' if b['spk'] == 'S' and 'ഫുട്ബോൾ എടുക്കാൻ' not in b['ml'] else 'scared', arm_l='hip', face=-1)
        if sec == 'rev' and name in ('point_wide', 'saj_shock', 'saj_down', 'thomas_cu'):
            who = ['T', 'A', 'M', 'S']; pos = {'T': 420, 'A': 800, 'M': 1030, 'S': 1450}
            po['A'] = dict(arm_r='point', arm_l='hip', expr='smug' if b['spk'] == 'A' else 'neutral', face=1)
            po['S'] = dict(expr='sad' if name == 'saj_down' else 'shock', arm_l='up' if name == 'saj_shock' else 'down', arm_r='down', face=-1,
                           tilt=0.15 if name == 'saj_down' else 0, look=(0, 0.9) if name == 'saj_down' else (-0.35, 0))
            po['M'] = dict(expr='shock', arm_l='chips', arm_r='down'); po['T'] = dict(expr='angry' if b['spk'] == 'T' else 'shock', arm_l='down', arm_r='point' if b['spk'] == 'T' else 'down')
        if name in ('end_three', 'arjun_smile') or (sec == 'rev' and name == 'meenu_cu'):
            who = ['T', 'A', 'M']; pos = {}
            po['A'] = dict(arm_l='hip', arm_r='down', expr='smile' if name != 'arjun_smile' else 'laugh'); po['M'] = dict(arm_l='chips', arm_r='eat', expr='laugh'); po['T'] = dict(expr='smile', arm_l='down')
        state = 'after'; extra = ('trophy',) if (sec == 'rev' and name in ('end_three', 'arjun_smile', 'meenu_cu')) else ()
        tpos = pos.get('T', 820); apos = pos.get('A', 1080); mpos = pos.get('M', 1300); kpos = pos.get('K', 1540); spos = pos.get('S', 1450)
        def d(ctx):
            office_world(ctx, t, b, True, tuple(who), po, pos, state=state, extra=extra)
            if name == 'off_print': marker(ctx, 700, FLOOR + 20, 1, 'MUDDY PRINT', prog(lt_, 0.6, 0.3))
            if name == 'off_window': marker(ctx, WIN[0] + WIN[2]/2 + 100, WIN[1] + WIN[3]*0.7, 1, 'BROKEN', prog(lt_, 0.6, 0.3))
            if name == 'sus_s_cu' or sec == 'c3': pass
        cams = {'off_meet_wide': [(960, 560, 1.0), (900, 620, 1.3)], 'off_meet_two': [(780, 640, 1.6), (1100, 640, 1.7)], 'thomas_cu': [face_cam('T', tpos, 3.0), face_cam('T', tpos, 2.3)],
                'arjun_cu': [face_cam('A', apos, 3.0), face_cam('A', apos, 2.3)], 'arjun_note': [face_cam('A', apos, 2.2)], 'arjun_stroke': [face_cam('A', apos, 3.1)],
                'off_wide': [(960, 560, 1.0), (900, 620, 1.3)], 'off_walk': [(1050, 600, 1.4)], 'kunj_cu': [face_cam('K', kpos, 3.0), face_cam('K', kpos, 2.3)],
                'off_window': [(WIN[0] + WIN[2]/2 - 100, WIN[1] + WIN[3]/2 + 80, 1.8)],
                'meenu_cu': [face_cam('M', mpos, 3.0), face_cam('M', mpos, 2.3)], 'meenu_note': [face_cam('M', mpos, 2.3)], 'meenu_chips': [face_cam('M', mpos, 2.4)],
                'off_print': [(700, 860, 2.2), (680, 940, 3.0)], 'two_print': [(800, 700, 1.5)],
                'point_wide': [(960, 600, 1.05), (1000, 560, 1.4)], 'saj_shock': [face_cam('S', spos, 3.0)], 'saj_down': [face_cam('S', spos, 2.6)],
                'end_three': [(880, 640, 1.3)], 'arjun_smile': [face_cam('A', apos, 3.0)], 'sus_s_cu': [face_cam('S', spos, 2.8), face_cam('S', spos, 2.2)]}[name]
        return d, cams
    # ----- shed
    if name in ('shed_wide', 'shed_floor'):
        def d(ctx):
            bgs.paint(ctx, 'shed')
            human(ctx, 560, FLOOR, SW, SAJEEV, dict(face=1, expr='smug' if b['spk'] == 'S' else 'neutral', arm_r='hip', talk=talk_of(b, 'S', t)), t)
            rain(ctx, t, 0.12, 60)
            if name == 'shed_floor': marker(ctx, 700, 1040, 1, 'DRY CEMENT FLOOR', prog(lt_, 0.5, 0.3))
        return d, {'shed_wide': [(800, 560, 1.15), (700, 600, 1.5)], 'shed_floor': [(640, 900, 2.2)]}[name]
    # ----- music room
    if name == 'music_room':
        def d(ctx):
            bgs.paint(ctx, 'music')
            human(ctx, 1180, FLOOR, SW, LATHA, dict(face=-1, expr='smile', arm_l='down', arm_r='wave', talk=talk_of(b, 'L', t)), t)
            rain(ctx, t, 0.05, 30)
        return d, [(1000, 640, 1.35), (1180, 560, 2.0)]
    # ----- line-up
    if name.startswith('lineup') or name.startswith('sus_') or name in ('replay_two', 'who_card'):
        po = {}; foc = b.get('focus'); dim = ()
        if foc == 'K': po['K'] = dict(expr='scared' if b['spk'] == 'K' else 'neutral', arm_r='torch')
        if foc == 'L': po['L'] = dict(expr='sad' if b['spk'] == 'M' else 'neutral')
        if foc == 'S': po['S'] = dict(expr='smug', arm_l='hip')
        if foc == 'V': po['V'] = dict(expr='angry' if b['spk'] == 'V' else 'neutral', arm_l='hip')
        if name == 'replay_two': dim = ('L', 'V')
        def d(ctx):
            lineup_world(ctx, t, b, focus=foc if name.startswith('sus_') else None, poses=po, dim=dim)
            if name.endswith('_feet'):
                k = name.split('_')[1].upper()
                lab = {'K': 'MUDDY CHAPPALS', 'L': 'CLEAN, DRY SANDALS', 'S': 'FOOTBALL BOOTS', 'V': 'GUM BOOTS'}[k]
                marker(ctx, LX[k] + 110, bgs.LINE_FLOOR - 60, 1, lab, prog(t - b['t0'], 0.4, 0.3))
            if name == 'replay_two':
                for i, k in enumerate(('L', 'V')): xmark(ctx, LX[k], bgs.LINE_FLOOR - 330, 90, prog(t - b['t0'], 0.5 + i*0.5, 0.3))
                for i, k in enumerate(('K', 'S')): green_box(ctx, LX[k] - 170, 120, 340, bgs.LINE_FLOOR - 90, prog(t - b['t0'], 1.6 + i*0.6, 0.3))
            if name == 'who_card':
                for k in LX: text(ctx, '?', LX[k], 220 + 10*math.sin(t*3 + LX[k]), 110, '#ffd23f')
        cams = {'lineup_wide': [(960, 560, 1.0)], 'lineup_pan': [(500, 600, 1.6), (1400, 600, 1.6)],
                'sus_k': [lineup_head_cam('K', 2.4), lineup_head_cam('K', 1.6)], 'sus_l': [lineup_head_cam('L', 2.4), lineup_head_cam('L', 1.6)],
                'sus_s': [lineup_head_cam('S', 2.4), lineup_head_cam('S', 1.6)], 'sus_v': [lineup_head_cam('V', 2.4), lineup_head_cam('V', 1.6)],
                'sus_k_feet': [(LX['K'] + 120, 940, 2.6)], 'sus_l_feet': [(LX['L'] + 120, 900, 2.2)], 'sus_s_feet': [(LX['S'] + 60, 940, 2.6)],
                'replay_two': [(960, 560, 1.0)], 'who_card': [(960, 560, 1.0)]}[name]
        return d, cams
    if name == 'police_away':
        def d(ctx):
            bgs.paint(ctx, 'school'); police_jeep(ctx, t, 1560, 1060)
            p = prog(t - b['t0'], 0.2, 5.0); x = lerp(1000, 1300, p); wk = 0.6 if p < 1 else 0
            human(ctx, x - 150, EXT_FLOOR, 0.42, POLICE, dict(face=1, walk=wk), t)
            human(ctx, x, EXT_FLOOR, 0.42, SAJEEV, dict(face=1, expr='sad', arm_l='cuffed', arm_r='cuffed', walk=wk, tilt=0.12, look=(0, 0.8)), t)
            human(ctx, 620, EXT_FLOOR + 6, 0.42, ARJUN, dict(face=1, expr='neutral', arm_l='hip'), t)
            human(ctx, 500, EXT_FLOOR + 10, 0.42, MEENU, dict(face=1, expr='smile', arm_l='chips', arm_r='eat'), t)
            human(ctx, 380, EXT_FLOOR + 4, 0.42, THOMAS, dict(face=1, expr='smile'), t)
            rain(ctx, t, 0.12, 70)
        return d, [(1100, 780, 1.5), (900, 800, 1.3)]
    cards = {
        'title': lambda ctx: title_card(ctx, t, lt_), 'timeline': lambda ctx: timeline_card(ctx, t, lt_),
        'four_sil': lambda ctx: four_card(ctx, t, lt_, b, False), 'four_reveal': lambda ctx: four_card(ctx, t, lt_, b, True),
        'glass_in': lambda ctx: glass_card(ctx, t, lt_, 'in'), 'glass_out': lambda ctx: glass_card(ctx, t, lt_, 'out'), 'q_glass': lambda ctx: glass_card(ctx, t, lt_, 'q'),
        'glass_explain': lambda ctx: glass_card(ctx, t, lt_, 'explain'), 'glass_arrow': lambda ctx: glass_card(ctx, t, lt_, 'arrow'),
        'keybox': lambda ctx: keybox_card(ctx, t, lt_, 'box'), 'keybox_x': lambda ctx: keybox_card(ctx, t, lt_, 'x'),
        'print_cu': lambda ctx: print_card(ctx, t, lt_, 'cu'), 'q_print': lambda ctx: print_card(ctx, t, lt_, 'q'), 'print_explain': lambda ctx: print_card(ctx, t, lt_, 'explain'),
        'print_studs': lambda ctx: print_card(ctx, t, lt_, 'studs'),
        'map_ground': lambda ctx: map_card(ctx, t, lt_, 'ground'), 'map_corridor': lambda ctx: map_card(ctx, t, lt_, 'corridor'), 'map_gate': lambda ctx: map_card(ctx, t, lt_, 'gate'),
        'q_map': lambda ctx: map_card(ctx, t, lt_, 'q'), 'map_explain': lambda ctx: map_card(ctx, t, lt_, 'explain'), 'map_route': lambda ctx: map_card(ctx, t, lt_, 'route'),
        'clock_card': lambda ctx: clock_card(ctx, t, lt_, '850'), 'clock9': lambda ctx: clock_card(ctx, t, lt_, '9'),
        'boots_cu': lambda ctx: boots_card(ctx, t, lt_, 'cu'), 'q_boots': lambda ctx: boots_card(ctx, t, lt_, 'q'), 'boots_explain': lambda ctx: boots_card(ctx, t, lt_, 'explain'),
        'recap': lambda ctx: recap_card(ctx, t, lt_, b), 'bag_trophy': lambda ctx: bag_card(ctx, t, lt_), 'end_card': lambda ctx: end_card(ctx, t, lt_),
    }
    return cards[name], None

# ------------------------------------------------------------------ overlays
BADGE = {'c1': 'CLUE 1/4', 'c2': 'CLUE 2/4', 'sus': 'SUSPECTS', 'c3': 'CLUE 3/4', 'c4': 'CLUE 4/4', 'who': 'WHO DID IT?', 'rev': 'THE REVEAL'}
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

def glass_crash():
    n = int(1.6*SR); tt = np.arange(n)/SR; rng = np.random.default_rng(9)
    out = A.hp(rng.standard_normal(n), 2500)*np.exp(-tt*5)*0.7
    for k in range(14):
        f = rng.uniform(2500, 7000); st = int(rng.uniform(0, 0.6)*SR); m = int(0.25*SR)
        A.add(out, np.sin(2*np.pi*f*np.arange(m)/SR)*np.exp(-np.arange(m)/SR*25)*0.25, st)
    return out

def mystery_bed(dur):
    n = int(dur*SR); y = np.zeros(n)
    prog_ = [(50, [62, 65, 69]), (46, [62, 65, 70]), (48, [60, 64, 67]), (45, [61, 64, 69])]   # D minor (ep 3)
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
            if nm.startswith('ext') or nm.startswith('gate') or nm in ('police_away', 'mammu_cu', 'glass_out', 'shed_wide', 'dark_smash', 'torch_window'):
                A.add(fx, rain_noise(z - a)*0.8, int(a*SR))
        if b.get('sfx') == 'thunder': A.add(fx, thunder()*0.7, int(b['t0']*SR))
        if b.get('sfx') == 'crash': A.add(fx, glass_crash()*0.8, int((b['t0'] + 1.2)*SR))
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
