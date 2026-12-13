"""9:16 WHICH DOOR Short (Kandupidi, 13 Dec 2026, run B): Detective Arjun must pick 1 of 3 doors.
1 a room full of blazing fire, 2 a spiked ceiling that crushes the room in 10 s,
3 a pool you must swim across with 50 electric eels brought from the Amazon river - but ONE MONTH AGO the pool was
filled with SEA WATER.  SAFE = door 3: electric eels are freshwater-only fish (Amazon/Orinoco rivers); they cannot live
in salt sea water, so all died a month ago, and a dead eel cannot shock.
ALL on-screen text Malayalam.  Reuses door_bees.py (Malayalam caption, comment box, end card 'വാതിൽ 3!') and
door_vulture.py (corridor, room_fire, room_spikes, frame, labels, cards, bed).
New art: eel() (alive with sparks / dead belly-up), room_eels(mode), sea-water flashback, river-vs-sea card, swimming Arjun.
python3 door_eels.py stills | render"""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/pz')
import door_bees as B
from door_bees import *   # noqa  (mlpatch, otext, door_vulture helpers, caption, comment_box, end_card)
import door_vulture as V
import tryit_short as T
import numpy as np
import wd
NAME = 'KP_Which_Door_Is_Safe_Electric_Eels_Mini'

# ------------------------------------------------------------------ the riddle (checked before rendering)
DOORS = {1: ('room full of blazing fire, must walk through', True, 'burns'),
         2: ('spiked ceiling crushes the room in 10 s', True, 'crushed'),
         3: ('pool of 50 Amazon electric eels, but the pool was filled with SEA water 1 month ago', False,
             'electric eels live only in fresh river water; in salt sea water they die -> all dead a month ago, dead eels cannot shock')}
FRESHWATER_ONLY = {'electric eel': True}     # Amazon/Orinoco freshwater fish (Nat Geo, Animal Diversity Web)
def verify():
    safe = []
    for k, (n, kills, why) in DOORS.items():
        if k == 3:
            alive = not (FRESHWATER_ONLY['electric eel'] and 'SEA water' in n)
            kills = alive
        if not kills: safe.append(k)
    assert safe == [3], safe
    print('SAFE DOOR:', safe, DOORS[3][2]); return 3

BEATS = [
 dict(id='h1', sc='hook', ml='ഏതു വാതിലാണ് സുരക്ഷിതം? തൊണ്ണൂറ്റൊൻപതു ശതമാനം പേരും തെറ്റിക്കും!', cap='ഏത് വാതിലാണ് *സുരക്ഷിതം?* *99%* പേരും തെറ്റിക്കും!'),
 dict(id='i1', sc='trap', ml='അർജുൻ ഒരു കോട്ടയിൽ കുടുങ്ങി. ഒരു വാതിൽ മാത്രം തുറക്കാം.', cap='അർജുൻ *കോട്ടയിൽ* കുടുങ്ങി! ഒരു വാതിൽ *മാത്രം!*'),
 dict(id='d1', sc='fire', ml='ഒന്ന്. ആളിക്കത്തുന്ന തീ നിറഞ്ഞ മുറി!', cap='വാതിൽ 1: ആളിക്കത്തുന്ന *തീ!*'),
 dict(id='d2', sc='spikes', ml='രണ്ട്. പത്തു സെക്കൻഡിൽ താഴെ വരുന്ന, മുള്ളു മേൽക്കൂര!', cap='വാതിൽ 2: *10 സെക്കൻഡിൽ* താഴെ വരുന്ന *മുള്ളു മേൽക്കൂര!*'),
 dict(id='d3', sc='eels', ml='മൂന്ന്. അൻപത് ഇലക്ട്രിക് ഈലുകളുള്ള കുളം! നീന്തിക്കടക്കണം.', cap='വാതിൽ 3: *50 ഇലക്ട്രിക് ഈലുകൾ!* നീന്തിക്കടക്കണം'),
 dict(id='d3b', sc='shock', ml='ഒറ്റ ഷോക്ക്, അറുനൂറ് വോൾട്ട്!', cap='ഒറ്റ ഷോക്ക്: *600 വോൾട്ട്!*'),
 dict(id='d3c', sc='sea', ml='പക്ഷേ, ഒരു മാസം മുൻപ് കുളം നിറച്ചത്, കടലിലെ ഉപ്പുവെള്ളം!', cap='*ഒരു മാസം* മുൻപ് കുളം നിറച്ചത് *കടൽവെള്ളം!*'),
 dict(id='q', sc='question', pre=0.3, ml='ഏതു വാതിൽ തുറക്കണം? അഞ്ചു സെക്കൻഡ്!', cap='ഏത് വാതിൽ തുറക്കണം? *5 സെക്കൻഡ്!*', think=True),
 dict(id='a1', sc='answer', ml='ഉത്തരം, മൂന്നാം വാതിൽ!', cap='ഉത്തരം: *വാതിൽ 3!*'),
 dict(id='a2', sc='reason', ml='ഇലക്ട്രിക് ഈലുകൾ പുഴവെള്ളത്തിലേ ജീവിക്കൂ. ഉപ്പുവെള്ളത്തിൽ അവ ചാകും.', cap='ഈലുകൾ *പുഴവെള്ളത്തിലേ* ജീവിക്കൂ! *ഉപ്പുവെള്ളത്തിൽ* ചാകും!'),
 dict(id='a3', sc='dead', ml='ഒരു മാസം മുൻപേ എല്ലാം ചത്തു. ചത്ത ഈൽ ഷോക്കടിപ്പിക്കില്ല!', cap='എല്ലാം *ചത്തു!* ചത്ത ഈൽ *ഷോക്കടിപ്പിക്കില്ല!*'),
 dict(id='w', sc='walk', ml='അർജുൻ നീന്തി, സുരക്ഷിതനായി പുറത്തെത്തി!', cap='അർജുൻ *സുരക്ഷിതൻ!*'),
 dict(id='e1', sc='end', ml='നിങ്ങൾ ശരിയാക്കിയോ? കമന്റിൽ പറയൂ!', cap='നിങ്ങൾ *ശരിയാക്കിയോ?* കമന്റിൽ പറയൂ!'),
 dict(id='e2', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', cap='കൂടുതൽ *രഹസ്യങ്ങൾക്ക്* ഫോളോ ചെയ്യൂ!', post=1.0),
]

# ------------------------------------------------------------------ electric eel
def eel_path(ctx, pts, w0):
    """outline of a tapering body along spine points (head first)"""
    n = len(pts); L = []; R = []
    for i in range(n):
        x, y = pts[i]
        x2, y2 = pts[min(n - 1, i + 1)] if i < n - 1 else (2*x - pts[i - 1][0], 2*y - pts[i - 1][1])
        dx, dy = x2 - x, y2 - y; d = math.hypot(dx, dy) or 1
        nx, ny = -dy/d, dx/d
        f = i/(n - 1); w = w0*(0.75 + 0.45*math.sin(math.pi*min(1, f*1.6))) * (1 - 0.85*f**2)
        if i == 0: w *= 0.8
        L.append((x + nx*w, y + ny*w)); R.append((x - nx*w, y - ny*w))
    ctx.move_to(*L[0])
    for p in L[1:]: ctx.line_to(*p)
    for p in reversed(R): ctx.line_to(*p)
    ctx.close_path()
    return L, R

def eel(ctx, x, y, s, t, ph=0.0, dead=False, face=1, spark=0.0, length=520):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*face, s)
    OC = '#0e1208'
    n = 26; pts = []
    for i in range(n):
        f = i/(n - 1)
        if dead: yy = 6*math.sin(f*3 + ph)
        else: yy = 34*f*math.sin(f*7 - t*5 + ph) + 10*math.sin(t*2 + ph)
        pts.append((-f*length, yy))
    # belly (orange) drawn first, body on top shifted
    if dead:
        eel_path(ctx, [(px, py - 6) for px, py in pts], 30); P(ctx, '#6a6a4a'); ctx.fill()
        eel_path(ctx, pts, 28); ctx.set_source(lg(-30, 30, '#f0c070', '#c88a3a')); ctx.fill_preserve(); stroke(ctx, OC, 3)
    else:
        eel_path(ctx, [(px, py + 7) for px, py in pts], 29); P(ctx, '#e89a3a'); ctx.fill()
        eel_path(ctx, pts, 28); ctx.set_source(lg(-30, 30, '#5a6a42', '#2a3220')); ctx.fill_preserve(); stroke(ctx, OC, 3)
        for i in range(3, n - 3, 3):   # faint spots
            ell(ctx, pts[i][0], pts[i][1] - 6, 6, 4); P(ctx, '#8a9a62', 0.6); ctx.fill()
    # long fin along the belly
    ctx.move_to(pts[4][0], pts[4][1] + (24 if not dead else -24))
    for i in range(5, n): ctx.line_to(pts[i][0], pts[i][1] + (22 if not dead else -22)*(1 - i/n) + (4*math.sin(t*14 + i) if not dead else 0))
    stroke(ctx, '#c8a060' if not dead else '#9a9a7a', 4, 0.8)
    # head
    hx, hy = pts[0]
    ell(ctx, hx + 8, hy, 34, 24); ctx.set_source(lg(-24, 24, '#6a7a4a', '#2e3622') if not dead else lg(-24, 24, '#e0b070', '#b07a3a')); ctx.fill_preserve(); stroke(ctx, OC, 3)
    ex, ey = hx + 18, hy - (9 if not dead else -9)
    if dead:
        ctx.move_to(ex - 6, ey - 6); ctx.line_to(ex + 6, ey + 6); ctx.move_to(ex + 6, ey - 6); ctx.line_to(ex - 6, ey + 6); stroke(ctx, '#111111', 3)
    else:
        ctx.arc(ex, ey, 6, 0, 2*math.pi); P(ctx, '#f8f0c0'); ctx.fill(); ctx.arc(ex + 1.5, ey, 3, 0, 2*math.pi); P(ctx, '#111111'); ctx.fill()
    ctx.move_to(hx + 30, hy + 8); ctx.line_to(hx + 40, hy + 4); stroke(ctx, OC, 3)
    if spark > 0 and not dead:
        rng = np.random.default_rng(int(t*12) + int(ph*10))
        for k in range(5):
            i = rng.integers(2, n - 4); px, py = pts[i]
            ctx.move_to(px, py)
            for j in range(4):
                px += rng.uniform(-30, 30); py += rng.choice([-1, 1])*rng.uniform(20, 40)
                ctx.line_to(px, py)
            stroke(ctx, '#fff27a', 5, spark);
        glow(ctx, -length/2, 0, length*0.7, '#fff27a', 0.18*spark)
    ctx.restore()

EELS = [(220 + (k*233) % 700, 1110 + (k*97) % 360, 0.55 + 0.35*((k*53) % 10)/10, k*1.7, 1 if k % 2 else -1) for k in range(11)]
DEAD_EELS = [(180 + (k*271) % 760, 985 + (k*13) % 26, 0.5 + 0.25*((k*37) % 10)/10, k*1.3, 1 if k % 3 else -1) for k in range(9)]

def pool_room(ctx, t, murky=False, wl=990):
    ctx.set_source(lg(330, 1530, '#26303a', '#0c1016')); ctx.paint()
    stone_wall(ctx, 330, wl + 20, base='#3a4452', line='#232a34', bw=160, bh=75, seed=3)
    # far ledge with exit door (right)
    ctx.rectangle(0, wl - 30, W, 40); P(ctx, '#4a5260'); ctx.fill()
    for k in range(9):   # little hanging lamps
        pass
    ctx.rectangle(0, wl, W, 1540 - wl)
    if murky: ctx.set_source(lg(wl, 1540, '#4a6a5a', '#1a2a24'))
    else: ctx.set_source(lg(wl, 1540, '#1e6a8a', '#08243a'))
    ctx.fill()
    for k in range(7):   # surface ripples
        yy = wl + 10 + k*4
        ctx.move_to(0, yy)
        for x in range(0, W + 40, 40): ctx.line_to(x, yy + 5*math.sin(x*0.03 + t*2 + k))
        stroke(ctx, '#bfe8ff' if not murky else '#a8c8a0', 2, 0.25 - k*0.03)

def room_eels(ctx, t, mode='alive', exit_glow=0.0, spark=0.6):
    wl = 990
    pool_room(ctx, t, murky=(mode == 'dead'), wl=wl)
    if exit_glow > 0:
        ctx.rectangle(890, wl - 260, 130, 230); P(ctx, '#bff5c8'); ctx.fill(); glow(ctx, 955, wl - 150, 260, '#5fe08a', 0.45*exit_glow)
        label(ctx, 955, wl - 300, 'പുറത്തേക്ക്', exit_glow, bg='#1f8a44', size=32)
    if mode == 'alive':
        for k, (x, y, s, ph, fc) in enumerate(EELS):
            xx = x + 60*math.sin(t*0.7 + ph)*fc
            eel(ctx, xx, y, s, t, ph, face=fc, spark=spark*(0.5 + 0.5*math.sin(t*3 + ph)) if k % 2 == 0 else spark*0.3)
        # danger sign on the wall
        rrect(ctx, 330, 640, 420, 170, 18); P(ctx, '#ffd23f'); ctx.fill_preserve(); stroke(ctx, '#111111', 6)
        ctx.move_to(390, 760); ctx.line_to(420, 690); ctx.line_to(410, 730); ctx.line_to(440, 720); ctx.line_to(400, 800); ctx.line_to(415, 750); ctx.close_path(); P(ctx, '#111111'); ctx.fill()
        text(ctx, 'അപകടം!', 590, 745, 52, '#c0141e')
    else:
        for k, (x, y, s, ph, fc) in enumerate(DEAD_EELS):
            eel(ctx, x + 8*math.sin(t + ph), y + 3*math.sin(t*1.5 + ph), s, t, ph, dead=True, face=fc, length=460)
        P(ctx, '#2a3a2a', 0.15); ctx.rectangle(0, wl, W, 540); ctx.fill()

def room_shock(ctx, t, t0):
    """close-up: one eel fires a big shock; volt meter and a horse silhouette falls"""
    pool_room(ctx, t, wl=700)
    eel(ctx, 820, 1130, 1.35, t, 0.4, face=1, spark=1.0, length=560)
    p = prog(t, t0 + 0.3, 0.3)
    if p > 0:
        ctx.save(); ctx.translate(300, 560); sc = back(p); ctx.scale(sc, sc)
        rrect(ctx, -180, -80, 360, 160, 24); P(ctx, '#141826'); ctx.fill_preserve(); stroke(ctx, '#ffd23f', 6)
        otext(ctx, '600 V', 0, 40, 110, '#ffd23f'); ctx.restore()
    # horse icon falling over (simple silhouette)
    ph = 0.0
    if ph > 0:
        ctx.save(); ctx.translate(780, 560); ctx.rotate(0.9*sprog(t, t0 + 2.6, 0.6)); ctx.scale(0.9, 0.9)
        P(ctx, '#e8e0d0', ph)
        ell(ctx, 0, 0, 110, 50); ctx.fill()
        ctx.move_to(80, -20); ctx.line_to(140, -110); ctx.line_to(175, -95); ctx.line_to(120, 0); ctx.close_path(); ctx.fill()
        ell(ctx, 165, -110, 40, 22); ctx.fill()
        for lx in (-80, -45, 50, 85): ctx.rectangle(lx, 20, 18, 110); ctx.fill()
        ctx.move_to(-105, -10); ctx.curve_to(-160, 10, -160, 80, -150, 110); stroke(ctx, '#e8e0d0', 12, ph)
        ctx.restore()
        label(ctx, 780, 760, 'കുതിര പോലും വീഴും', ph, size=36)

def flashback_sea(ctx, t, t0):
    """'one month ago': a tanker hose pours salt sea water into the pool"""
    pool_room(ctx, t, wl=lerp(1300, 990, sprog(t, t0 + 0.3, 3.0)))
    # tanker on the ledge (left)
    ctx.save(); ctx.translate(40, 600)
    rrect(ctx, 0, 0, 380, 170, 60); ctx.set_source(lg(0, 170, '#dfe6ee', '#8a96a6')); ctx.fill_preserve(); stroke(ctx, '#222a34', 5)
    rrect(ctx, 60, 60, 260, 56, 12); P(ctx, '#1e5aa8'); ctx.fill()
    ctx.restore()
    text(ctx, 'കടൽവെള്ളം', 230, 700, 40, '#ffffff')
    # hose and water stream
    ctx.move_to(380, 720); ctx.curve_to(480, 720, 520, 760, 520, 830); stroke(ctx, '#2a2a2a', 26)
    for k in range(6):
        yy = 840 + ((t*3 + k/6) % 1)*500
        ctx.move_to(505 + 10*math.sin(k), 840); ctx.line_to(510 + 14*math.sin(t*9 + k), yy); stroke(ctx, '#9fd8ff', 9, 0.7)
    # salt crystals sparkling
    for k in range(16):
        x = 560 + (k*67) % 420; y = 1080 + (k*53) % 380
        a = 0.5 + 0.5*math.sin(t*6 + k)
        ctx.rectangle(x, y, 10, 10); P(ctx, '#ffffff', 0.6*a); ctx.fill()
    for k, (x, y, s, ph, fc) in enumerate(EELS[:6]):
        eel(ctx, x + 40*math.sin(t*0.9 + ph), y + 40, s*0.9, t, ph, face=fc, spark=0.0)
    P(ctx, '#3a2408', 0.28); ctx.rectangle(0, 330, W, 1200); ctx.fill()    # sepia tint = past
    label(ctx, 540, 450, 'ഒരു മാസം മുൻപ്', prog(t, t0 + 0.2, 0.3), bg='#8a5208', size=48, fg='#fff2c8')
    label(ctx, 760, 900, 'ഉപ്പുവെള്ളം', prog(t, t0 + 1.6, 0.3), bg='#1e5aa8', size=42)

def reason_card(ctx, t, t0):
    """river (fresh water) eel alive vs sea (salt water) eel dead"""
    ctx.set_source(lg(330, 1530, '#1a1440', '#0a0820')); ctx.paint()
    for i, (x, title, ok) in enumerate(((280, 'പുഴ = ശുദ്ധജലം', True), (800, 'കടൽ = ഉപ്പുവെള്ളം', False))):
        p = prog(t, t0 + 0.4 + i*1.9, 0.35)
        if p <= 0: continue
        ctx.save(); ctx.translate(x, 900); sc = back(p); ctx.scale(sc, sc)
        rrect(ctx, -230, -330, 460, 620, 30); P(ctx, '#ffffff'); ctx.fill_preserve(); stroke(ctx, '#1f8a44' if ok else '#e8283c', 10)
        # water window
        rrect(ctx, -200, -240, 400, 330, 20)
        ctx.set_source(lg(-240, 90, '#7ac8a0' if ok else '#2a7ac8', '#2a6a4a' if ok else '#0a3a7a')); ctx.fill()
        if ok:   # river banks + plants
            for k in range(5):
                ctx.move_to(-180 + k*90, 90); ctx.curve_to(-170 + k*90, 20, -190 + k*90, -40, -175 + k*90, -80); stroke(ctx, '#2a8a3a', 6)
        else:    # waves + salt
            for k in range(3):
                yy = -200 + k*26; ctx.move_to(-200, yy)
                for xx in range(-200, 210, 25): ctx.line_to(xx, yy + 8*math.sin(xx*0.06 + t*3))
                stroke(ctx, '#ffffff', 3, 0.6)
        eel(ctx, 110, -60, 0.5, t, i*2.0, dead=not ok, face=1, length=420)
        ctx.restore()
        otext(ctx, title, x, 640, 36, '#ffffff')
        lab = 'ജീവിക്കും' if ok else 'ചാകും'
        label(ctx, x, 1130, lab, prog(t, t0 + 0.9 + i*1.9, 0.3), bg='#1f8a44' if ok else '#e8283c', size=46)
        if ok: tick_mark(ctx, x, 1290, prog(t, t0 + 1.0 + i*1.9, 0.3), r=50)
        else: bigx(ctx, x, 1290, prog(t, t0 + 2.9, 0.3), r=44)
    label(ctx, 540, 450, 'ഇലക്ട്രിക് ഈൽ', prog(t, t0 + 0.1, 0.3), bg='#141826', size=46, fg='#ffd23f')

def dead_scene(ctx, t, t0):
    room_eels(ctx, t, 'dead')
    P(ctx, '#000000', 0.35); ctx.rectangle(0, 330, W, 1200); ctx.fill()
    card(ctx, 540, 700, '50 / 50 ചത്തു', True, prog(t, t0 + 0.4, 0.35))
    label(ctx, 540, 1430, 'ഷോക്ക് ഇല്ല', prog(t, t0 + 2.2, 0.3), bg='#1f8a44', size=50)
    frame(ctx, 3)

def swim_scene(ctx, t, t0, t1):
    wl = 990
    room_eels(ctx, t, 'dead', exit_glow=prog(t, t0 + 0.2, 0.4))
    f = sprog(t, t0 + 0.2, max(1.0, t1 - t0 - 0.4))
    x = lerp(140, 900, f)
    if f < 0.97:   # swimming: only head + shoulders above water
        ctx.save(); ctx.rectangle(0, 330, W, wl + 18 - 330); ctx.clip()
        arjun(ctx, x, wl + 330, 0.5, t, expr='smile', arm_l='down', arm_r='down', face=1)
        ctx.restore()
        for k in range(3):
            r = 30 + ((t*1.5 + k/3) % 1)*80
            ell(ctx, x, wl + 18, r, r*0.22); stroke(ctx, '#d0e8d8', 3, 0.6*(1 - ((t*1.5 + k/3) % 1)))
        for sd in (-1, 1):   # arm strokes
            a = t*5 + (0 if sd > 0 else math.pi)
            ctx.move_to(x + sd*40, wl + 5); ctx.line_to(x + sd*(70 + 30*math.cos(a)), wl - 30*max(0, math.sin(a))); stroke(ctx, '#6b6a3a', 16)
    else:
        arjun(ctx, 955, wl - 20, 0.42, t, expr='smile', arm_l='down', arm_r='down', face=1)
    frame(ctx, 3)
    label(ctx, 540, 1440, 'സുരക്ഷിതം!', prog(t, t1 - 1.0, 0.3), bg='#1f8a44', size=56)

# ------------------------------------------------------------------ draw
def draw_factory(tl):
    q = tl['q']; tq0 = q['think_t']
    def draw(ctx, t):
        cur = tl.beats[0]
        for b in tl.beats:
            if t >= b['t0'] - 0.12: cur = b
        b = cur; sc = b['sc']; t0, t1 = b['t0'], b['t1']
        if sc == 'question' and t > t1: t1 = tq0 + THINK
        z = 1.0 + 0.06*(1 - sprog(t, t0 - 0.12, 0.35)) + 0.025*prog(t, t0, max(1, t1 - t0 + 0.5))
        ctx.save(); ctx.translate(W/2, H*0.45); ctx.scale(z, z); ctx.translate(-W/2, -H*0.45)
        if sc == 'hook':
            corridor(ctx, t)
            arjun(ctx, 540, 1480, 0.56, t, expr='shock', arm_l='down', arm_r='down', look=(0, -0.3))
            for i in range(3):
                p = prog(t, t0 + 0.4 + i*0.18, 0.3)
                if p > 0: otext(ctx, '?', DX[i], DT + DH/2 + 40, 140*back(p) + 1, '#ffd23f', lw=12)
            label(ctx, 540, 1470, '99% പേരും തോൽക്കും', prog(t, t0 + 1.3, 0.3), bg='#e8283c', size=50)
        elif sc == 'trap':
            corridor(ctx, t)
            arjun(ctx, 540, 1480, 0.56, t, expr='think', arm_l='chin', arm_r='notebook', face=1)
            label(ctx, 540, 1470, 'ഒരു വാതിൽ മാത്രം', prog(t, t0 + 1.2, 0.3), bg='#141826', size=46, fg='#ffd23f')
        elif sc == 'fire':
            room_fire(ctx, t); frame(ctx, 1)
            label(ctx, 540, 600, 'തീയിലൂടെ നടക്കണം', prog(t, t0 + 1.0, 0.3), bg='#141826', size=40, fg='#ffd23f')
        elif sc == 'spikes':
            room_spikes(ctx, t, drop=60*sprog(t, t0, t1 - t0 + 0.3)); frame(ctx, 2)
            label(ctx, 540, 1430, '10 സെക്കൻഡിൽ ചതയ്ക്കും', prog(t, t0 + 1.2, 0.3), size=44)
        elif sc == 'eels':
            room_eels(ctx, t, 'alive', spark=0.7); frame(ctx, 3)
            label(ctx, 540, 1430, '50 ഇലക്ട്രിക് ഈലുകൾ', prog(t, t0 + 0.8, 0.3), size=44)
        elif sc == 'shock':
            room_shock(ctx, t, t0); frame(ctx, 3)
        elif sc == 'sea':
            flashback_sea(ctx, t, t0); frame(ctx, 3)
        elif sc == 'question':
            corridor(ctx, t, icons=['തീ', 'മുള്ള്', 'ഈൽ'])
            arjun(ctx, 540, 1480, 0.56, t, expr='think', arm_l='chin', arm_r='down')
            if t >= tq0:
                rem = clamp(THINK - (t - tq0), 0, THINK); n = int(math.ceil(rem)) if rem > 0 else 0
                ctx.save(); ctx.translate(880, 1240); s = 1 + 0.12*(1 - ((t - tq0) % 1)); ctx.scale(s, s)
                ctx.arc(0, 0, 95, 0, 2*math.pi); P(ctx, '#ffffff'); ctx.fill_preserve(); stroke(ctx, '#111111', 8)
                ctx.move_to(0, 0); ctx.arc(0, 0, 82, -math.pi/2, -math.pi/2 + 2*math.pi*rem/THINK); ctx.close_path(); P(ctx, '#e8283c', 0.85); ctx.fill()
                otext(ctx, str(max(n, 0)), 0, 42, 120, '#ffffff', lw=12); ctx.restore()
        elif sc == 'answer':
            ps = [prog(t, t0 + 0.2 + k*0.3, 0.3) for k in range(2)] + [prog(t, t0 + 0.9, 0.6)]
            corridor(ctx, t, states=('wrong', 'wrong', 'safe' if ps[2] > 0 else 'closed'), ps=ps)
            wx = lerp(540, 880, sprog(t, t0 + 1.2, 1.4))
            arjun(ctx, wx, 1480, 0.56, t, expr='smile', arm_l='down', arm_r='point' if t < t0 + 1.2 else 'down', walk=1.0 if t0 + 1.2 < t < t0 + 2.6 else 0.0)
            tick_mark(ctx, DX[2], DT - 120, prog(t, t0 + 0.9, 0.4), r=56)
        elif sc == 'reason':
            reason_card(ctx, t, t0)
        elif sc == 'dead':
            dead_scene(ctx, t, t0)
        elif sc == 'walk':
            swim_scene(ctx, t, t0, t1)
        elif sc in ('end', 'follow'):
            end_card(ctx, t, tl['e1']['t0'] + 0.3, follow_t0=t0 if sc == 'follow' else None)
        ctx.restore()
        if sc == 'question' and t >= tq0:
            frac = clamp(1 - (t - tq0)/THINK)
            rrect(ctx, 60, 70, 960, 34, 17); P(ctx, '#2a2f45'); ctx.fill()
            if frac > 0: rrect(ctx, 60, 70, 960*frac, 34, 17); P(ctx, '#ff2a2a', 0.85 + 0.15*math.sin(t*10)); ctx.fill()
        fl = 1 - prog(t, t0 - 0.12, 0.14)
        if 0 < fl < 1 and b is not tl.beats[0]: ctx.set_source_rgba(1, 1, 1, 0.22*fl); ctx.paint()
        top_shade(ctx)
        caption(ctx, b['cap'], t, t0, t1)
    return draw

def sfx_list(tl):
    sfx = V.sfx_list(tl)
    for b in tl.beats:
        if b['sc'] in ('fire', 'eels', 'sea', 'dead'): sfx.append((b['t0'] + 0.5, 'pop', 0.6))
        if b['sc'] == 'shock': sfx.append((b['t0'] + 0.3, 'pop', 0.7))
        if b['sc'] == 'reason':
            sfx.append((b['t0'] + 0.9, 'right', 0.4)); sfx.append((b['t0'] + 2.6, 'wrong', 0.3))
    return sfx

if __name__ == '__main__':
    verify()
    tl = Timeline(BEATS, lead=0.15, gap=0.22, think=THINK, spk=NARR)
    total = tl.end + 0.3
    draw = draw_factory(tl)
    print('TOTAL', round(total, 1))
    for b in tl.beats: print(b['id'], round(b['t0'], 1), round(b['t1'], 1))
    if 'stills' in sys.argv:
        times = []
        for b in tl.beats: times += [b['t0'] + 0.6, b['t1'] - 0.05]
        times += [tl['q']['think_t'] + 2.5]
        for k, tt in enumerate(sorted(times)):
            surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); draw(ctx, tt)
            surf.write_to_png(f'{OUT}/ee{k:02d}.png')
    elif 'render' in sys.argv:
        aud = f'{OUT}/{NAME}.wav'; T.build_mix(aud, tl, sfx_list(tl), total, bed_fn=V.bed)
        wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
        print('DONE', f'{OUT}/{NAME}.mp4')
