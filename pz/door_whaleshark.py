"""9:16 WHICH DOOR Short (Kandupidi, 1 Jan 2027, run C): Detective Arjun must pick 1 of 3 doors.
1 a room of burning coals and fire to walk through, 2 a pool of 20 crocodiles that have not eaten for 2 months,
3 a pool with 10 GIANT sharks (12 m, bigger than a bus) that have eaten nothing for a week - but they are WHALE SHARKS.
SAFE = door 3: the whale shark is a filter feeder; it eats only plankton, krill, fish eggs and tiny fish and does not
attack people ('gentle giant'; National Geographic / WHOI / NHM).
ALL on-screen text Malayalam.  Reuses door_bees.py (Malayalam caption, comment box, end card 'വാതിൽ 3!'),
door_vulture.py (corridor, room_fire, room_crocs, frame, labels, cards, bed) and door_eels.pool_room().
New art: whale_shark() (spots + stripes, wide mouth, gills, fins; mouth open = filter feeding), bus() KSRTC bus,
size scene with measure arrow, plankton() swarm, reason card (plankton tick vs human X), swim scene.
python3 door_whaleshark.py stills | render"""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/pz')
import door_bees as B
from door_bees import *   # noqa
import door_vulture as V
import door_eels as E
import tryit_short as T
import numpy as np
import wd
NAME = 'KP_Which_Door_Is_Safe_Whale_Sharks_Mini'

# ------------------------------------------------------------------ the riddle (checked before rendering)
DOORS = {1: ('room of burning coals and fire, must walk through', True, 'burns'),
         2: ('pool of 20 crocodiles unfed for 2 months, must cross', True, 'eaten (crocs still hunt after long fasts)'),
         3: ('pool of 10 giant 12 m sharks unfed for a week, must swim - they are WHALE SHARKS', None,
             'whale sharks are filter feeders: only plankton, krill, fish eggs, tiny fish; they do not attack people')}
DIET = {'whale shark': {'plankton', 'krill', 'fish eggs', 'small fish'}, 'crocodile': {'fish', 'animals', 'people'}}
def verify():
    safe = []
    for k, (n, kills, why) in DOORS.items():
        if k == 3: kills = 'people' in DIET['whale shark']      # hunger does not change what a filter feeder can eat
        if not kills: safe.append(k)
    assert safe == [3], safe
    print('SAFE DOOR:', safe, DOORS[3][2]); return 3

BEATS = [
 dict(id='h1', sc='hook', ml='ഏതു വാതിലാണ് സുരക്ഷിതം? തൊണ്ണൂറ്റൊൻപതു ശതമാനം പേരും തെറ്റിക്കും!', cap='ഏത് വാതിലാണ് *സുരക്ഷിതം?* *99%* പേരും തെറ്റിക്കും!'),
 dict(id='i1', sc='trap', ml='അർജുൻ ഒരു കൊട്ടാരത്തിൽ കുടുങ്ങി. ഒരു വാതിൽ മാത്രം തുറക്കാം.', cap='അർജുൻ *കൊട്ടാരത്തിൽ* കുടുങ്ങി! ഒരു വാതിൽ *മാത്രം!*'),
 dict(id='d1', sc='fire', ml='ഒന്ന്. തീക്കനൽ നിറഞ്ഞ മുറി!', cap='വാതിൽ 1: *തീക്കനൽ* നിറഞ്ഞ മുറി!'),
 dict(id='d2', sc='crocs', ml='രണ്ട്. രണ്ടു മാസം പട്ടിണി കിടക്കുന്ന, ഇരുപതു മുതലകൾ!', cap='വാതിൽ 2: *2 മാസം* പട്ടിണി കിടക്കുന്ന *20 മുതലകൾ!*'),
 dict(id='d3', sc='sharks', ml='മൂന്ന്. പത്തു കൂറ്റൻ സ്രാവുകളുള്ള കുളം! നീന്തിക്കടക്കണം.', cap='വാതിൽ 3: *10 കൂറ്റൻ സ്രാവുകൾ!* നീന്തിക്കടക്കണം'),
 dict(id='d3b', sc='size', ml='ഓരോന്നിനും പന്ത്രണ്ടു മീറ്റർ നീളം! ഒരു ബസ്സിനോളം വലുപ്പം!', cap='ഓരോന്നും *12 മീറ്റർ!* ഒരു *ബസ്സിനോളം* വലുത്!'),
 dict(id='d3c', sc='name', ml='ഇവ തിമിംഗല സ്രാവുകൾ! ഒരാഴ്ചയായി ഒന്നും കഴിച്ചിട്ടില്ല.', cap='*തിമിംഗല സ്രാവ്!* ഒരാഴ്ചയായി *ഒന്നും* കഴിച്ചിട്ടില്ല!'),
 dict(id='q', sc='question', pre=0.3, ml='ഏതു വാതിൽ തുറക്കണം? അഞ്ചു സെക്കൻഡ്!', cap='ഏത് വാതിൽ തുറക്കണം? *5 സെക്കൻഡ്!*', think=True),
 dict(id='a1', sc='answer', ml='ഉത്തരം, മൂന്നാം വാതിൽ!', cap='ഉത്തരം: *വാതിൽ 3!*'),
 dict(id='a2', sc='reason', ml='അവ തിന്നുന്നത്, കുഞ്ഞു പ്ലാങ്ക്ടണും ചെറുമീനുകളും മാത്രം!', cap='തിന്നുന്നത് *കുഞ്ഞു പ്ലാങ്ക്ടണും* ചെറുമീനും *മാത്രം!*'),
 dict(id='a3', sc='gentle', ml='മനുഷ്യനെ ആക്രമിക്കില്ല. സൗമ്യനായ ഭീമൻ!', cap='മനുഷ്യനെ *ആക്രമിക്കില്ല!* *സൗമ്യനായ* ഭീമൻ!'),
 dict(id='w', sc='walk', ml='അർജുൻ സുരക്ഷിതനായി പുറത്തെത്തി!', cap='അർജുൻ *സുരക്ഷിതൻ!*'),
 dict(id='e1', sc='end', ml='നിങ്ങൾ ശരിയാക്കിയോ? കമന്റിൽ പറയൂ!', cap='നിങ്ങൾ *ശരിയാക്കിയോ?* കമന്റിൽ പറയൂ!'),
 dict(id='e2', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', cap='കൂടുതൽ *രഹസ്യങ്ങൾക്ക്* ഫോളോ ചെയ്യൂ!', post=1.0),
]

# ------------------------------------------------------------------ whale shark
def whale_shark(ctx, x, y, s, t, face=1, ph=0.0, mouth=0.0, length=760):
    """side view, head at (x, y) pointing in +face direction, body extends backwards; mouth 0..1 open (filter feeding)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s*face, s)
    L = length; OC = '#0b1620'
    sw = 18*math.sin(t*2.2 + ph)              # tail sway
    # tail fin (vertical crescent)
    tx = -L; ty = sw*0.6
    ctx.move_to(tx + 40, ty - 8); ctx.curve_to(tx - 20, ty - 60, tx - 70, ty - 150, tx - 90 + sw*0.5, ty - 210)
    ctx.curve_to(tx - 40, ty - 120, tx - 30, ty - 40, tx - 20, ty); ctx.curve_to(tx - 40, ty + 40, tx - 60, ty + 90, tx - 80 + sw*0.5, ty + 130)
    ctx.curve_to(tx - 10, ty + 70, tx + 20, ty + 30, tx + 40, ty + 10); ctx.close_path()
    ctx.set_source(lg(ty - 210, ty + 130, '#4a6a86', '#22384c')); ctx.fill_preserve(); stroke(ctx, OC, 4)
    # body
    ctx.move_to(30, -70)                                          # top of the flat head
    ctx.curve_to(-L*0.25, -150, -L*0.6, -120, tx + 40, ty - 10)   # back
    ctx.line_to(tx + 40, ty + 14)
    ctx.curve_to(-L*0.6, 60 + sw*0.2, -L*0.25, 100, 20, 60)        # belly
    ctx.curve_to(50, 40, 60, -40, 30, -70); ctx.close_path()
    ctx.set_source(lg(-150, 100, '#5a7e9c', '#2a4660')); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    ctx.rectangle(-L - 50, 30, L + 150, 120); ctx.set_source(lg(20, 100, '#c8d8e0', '#eef4f6')); ctx.fill()   # pale belly
    rng = np.random.default_rng(7)
    for k in range(9):    # pale vertical stripes
        xx = -60 - k*L*0.09
        ctx.move_to(xx, -160); ctx.line_to(xx - 12, 40); stroke(ctx, '#dbe8f0', 5, 0.55)
    for k in range(120):  # white spots
        xx = -rng.uniform(0, L*0.95); yy = rng.uniform(-140, 30)
        r = 4 + 5*rng.random()*(1 - abs(xx)/L*0.6)
        ctx.arc(xx, yy, r, 0, 2*math.pi); P(ctx, '#f4f8ff', 0.85); ctx.fill()
    ctx.restore()
    ctx.move_to(30, -70)
    ctx.curve_to(-L*0.25, -150, -L*0.6, -120, tx + 40, ty - 10); ctx.line_to(tx + 40, ty + 14)
    ctx.curve_to(-L*0.6, 60 + sw*0.2, -L*0.25, 100, 20, 60); ctx.curve_to(50, 40, 60, -40, 30, -70); ctx.close_path(); stroke(ctx, OC, 5)
    # ridges along the side
    for dy in (-60, -20):
        ctx.move_to(-40, dy); ctx.curve_to(-L*0.3, dy - 40, -L*0.6, dy - 20, -L*0.85, ty + dy*0.2); stroke(ctx, '#2a4660', 3, 0.6)
    # dorsal fins
    ctx.move_to(-L*0.42, -132); ctx.curve_to(-L*0.5, -230, -L*0.55, -250, -L*0.6, -248); ctx.curve_to(-L*0.58, -200, -L*0.6, -150, -L*0.62, -118); ctx.close_path()
    ctx.set_source(lg(-250, -120, '#4a6a86', '#2a4660')); ctx.fill_preserve(); stroke(ctx, OC, 4)
    ctx.move_to(-L*0.78, -70); ctx.line_to(-L*0.82, -112); ctx.line_to(-L*0.86, -58); ctx.close_path(); P(ctx, '#2a4660'); ctx.fill_preserve(); stroke(ctx, OC, 3)
    # pectoral fin
    ctx.move_to(-110, 60); ctx.curve_to(-160, 130, -230, 190, -270, 200 + 10*math.sin(t*2 + ph)); ctx.curve_to(-230, 130, -210, 90, -200, 70); ctx.close_path()
    ctx.set_source(lg(60, 200, '#3e5c78', '#22384c')); ctx.fill_preserve(); stroke(ctx, OC, 4)
    # gill slits
    for k in range(5):
        gx = -70 - k*22; ctx.move_to(gx, -50 + k*2); ctx.curve_to(gx - 8, -10, gx - 8, 20, gx - 2, 50); stroke(ctx, '#1a2e40', 4, 0.8)
    # wide mouth at the very front
    if mouth > 0.02:
        ell(ctx, 38, 8, 26 + 6*mouth, 14 + 40*mouth); P(ctx, '#1a0e14'); ctx.fill()
        for k in range(6):   # filter pads
            yy = 8 - 30*mouth + k*12*mouth
            ctx.move_to(26, yy); ctx.line_to(50, yy); stroke(ctx, '#7a5a6a', 2, 0.7)
    else:
        ctx.move_to(50, 4); ctx.curve_to(20, 14, -10, 14, -30, 8); stroke(ctx, OC, 5)
    # small eye
    ctx.arc(-8, -22, 9, 0, 2*math.pi); P(ctx, '#0a0a0a'); ctx.fill()
    ctx.arc(-5, -25, 3, 0, 2*math.pi); P(ctx, '#ffffff', 0.9); ctx.fill()
    ctx.restore()

def plankton(ctx, x0, y0, w, h, t, n=70, a=1.0, seed=3, scale=1.0):
    rng = np.random.default_rng(seed)
    for k in range(n):
        x = x0 + rng.uniform(0, w) + 10*math.sin(t*1.3 + k); y = y0 + rng.uniform(0, h) + 8*math.cos(t*1.1 + k*0.7)
        kind = k % 3; r = (3 + 4*rng.random())*scale
        if kind == 0:     # tiny shrimp / krill
            ctx.save(); ctx.translate(x, y); ctx.rotate(rng.uniform(-1, 1))
            ell(ctx, 0, 0, r*2.2, r); P(ctx, '#ff9a7a', 0.9*a); ctx.fill()
            ctx.move_to(r*2, 0); ctx.line_to(r*3.6, -r*1.2); stroke(ctx, '#ff9a7a', 1.2*scale, 0.8*a); ctx.restore()
        elif kind == 1:   # green algae dot
            ctx.arc(x, y, r*0.8, 0, 2*math.pi); P(ctx, '#9af0a0', 0.8*a); ctx.fill()
        else:             # fish egg
            ctx.arc(x, y, r, 0, 2*math.pi); P(ctx, '#fff2b0', 0.75*a); ctx.fill_preserve(); stroke(ctx, '#ffffff', 1, 0.6*a)

SHARKS = [(620, 1180, 0.62, 0.0, 1), (420, 1420, 0.78, 1.7, -1), (980, 1330, 0.5, 3.1, 1)]
def room_sharks(ctx, t, exit_glow=0.0, calm=False):
    wl = 990
    E.pool_room(ctx, t, wl=wl)
    if exit_glow > 0:
        ctx.rectangle(890, wl - 260, 130, 230); P(ctx, '#bff5c8'); ctx.fill(); glow(ctx, 955, wl - 150, 260, '#5fe08a', 0.45*exit_glow)
        label(ctx, 955, wl - 300, 'പുറത്തേക്ക്', exit_glow, bg='#1f8a44', size=32)
    plankton(ctx, 0, wl + 40, W, 500, t, n=60, a=0.5)
    for k, (x, y, s, ph, fc) in enumerate(SHARKS):
        xx = x + 50*math.sin(t*0.5 + ph)*fc
        whale_shark(ctx, xx, y, s, t, face=fc, ph=ph, mouth=(0.5 + 0.5*math.sin(t*1.5 + ph)) if calm else 0.0)
    # dorsal fins cutting the surface
    for k, xx in enumerate((180, 760)):
        fx = xx + 80*math.sin(t*0.6 + k*2)
        ctx.move_to(fx - 50, wl + 6); ctx.curve_to(fx - 20, wl - 60, fx + 10, wl - 110, fx + 30, wl - 116); ctx.curve_to(fx + 20, wl - 60, fx + 30, wl - 20, fx + 50, wl + 6); ctx.close_path()
        P(ctx, '#2a4660'); ctx.fill_preserve(); stroke(ctx, '#0b1620', 4)
    if not calm:
        rrect(ctx, 330, 640, 420, 170, 18); P(ctx, '#ffd23f'); ctx.fill_preserve(); stroke(ctx, '#111111', 6)
        text(ctx, 'അപകടം!', 540, 745, 60, '#c0141e')

def bus(ctx, x, y, w, h):
    """simple side view of a red-and-cream KSRTC-style bus, (x, y) = top-left"""
    rrect(ctx, x, y, w, h, 24); ctx.set_source(lg(y, y + h, '#e8d8b0', '#c8342a')); ctx.fill_preserve(); stroke(ctx, '#2a1410', 5)
    ctx.rectangle(x, y + h*0.58, w, h*0.2); P(ctx, '#c8342a'); ctx.fill()
    for k in range(8):
        wx = x + 30 + k*(w - 60)/8
        rrect(ctx, wx, y + 22, (w - 60)/8 - 14, h*0.34, 8); P(ctx, '#2a3a4a'); ctx.fill()
        rrect(ctx, wx + 6, y + 28, 18, h*0.2, 4); P(ctx, '#ffffff', 0.25); ctx.fill()
    for wx in (x + w*0.18, x + w*0.82):
        ctx.arc(wx, y + h, 44, 0, 2*math.pi); P(ctx, '#1a1a1a'); ctx.fill(); ctx.arc(wx, y + h, 18, 0, 2*math.pi); P(ctx, '#aaaaaa'); ctx.fill()

def measure(ctx, x0, x1, y, s, p):
    if p <= 0: return
    xm = lerp(x0, x1, 0.5); half = (x1 - x0)/2*p
    a, b = xm - half, xm + half
    ctx.move_to(a, y); ctx.line_to(b, y); stroke(ctx, '#ffd23f', 7)
    for xx, d in ((a, 1), (b, -1)):
        ctx.move_to(xx, y); ctx.line_to(xx + d*26, y - 18); ctx.line_to(xx + d*26, y + 18); ctx.close_path(); P(ctx, '#ffd23f'); ctx.fill()
        ctx.move_to(xx, y - 40); ctx.line_to(xx, y + 40); stroke(ctx, '#ffd23f', 4)
    if p > 0.9: label(ctx, xm, y - 60, s, 1.0, bg='#141826', size=46, fg='#ffd23f')

def size_scene(ctx, t, t0):
    ctx.set_source(lg(330, 1530, '#1e6a8a', '#06203a')); ctx.paint()
    for k in range(9):   # light rays
        ctx.move_to(100 + k*120, 330); ctx.line_to(60 + k*140, 1530); stroke(ctx, '#bfe8ff', 30, 0.04)
    whale_shark(ctx, 900, 800, 1.02, t, face=1, ph=0.3, length=780)
    measure(ctx, 60, 960, 500, '12 മീറ്റർ', sprog(t, t0 + 0.4, 0.6))
    p = sprog(t, t0 + 1.6, 0.6)
    if p > 0:
        bx = lerp(-1000, 80, p); bus(ctx, bx, 1130, 900, 250)
        label(ctx, bx + 450, 1470, 'ബസ്', 1.0 if p > 0.95 else 0, bg='#c8342a', size=44)
    for k in range(6):
        ph = (t*0.5 + k/6) % 1; ctx.arc(960 + 30*math.sin(k), 760 - 300*ph, 6 + k % 3, 0, 2*math.pi); stroke(ctx, '#ffffff', 2, 0.6*(1 - ph))

def name_scene(ctx, t, t0):
    ctx.set_source(lg(330, 1530, '#14507a', '#041428')); ctx.paint()
    glow(ctx, 540, 900, 600, '#5fb8ff', 0.15)
    whale_shark(ctx, 960, 980, 1.08, t, face=1, ph=1.0, length=780, mouth=0.0)
    label(ctx, 540, 480, 'ലോകത്തിലെ ഏറ്റവും വലിയ മത്സ്യം', prog(t, t0 + 0.3, 0.35), bg='#141826', size=42, fg='#ffd23f')
    label(ctx, 540, 1330, 'തിമിംഗല സ്രാവ്', prog(t, t0 + 1.2, 0.35), bg='#1e5aa8', size=58)
    p = prog(t, t0 + 2.8, 0.35)
    if p > 0:   # 'no food for a week' calendar chip
        ctx.save(); ctx.translate(250, 1460); sc = back(p); ctx.scale(sc, sc)
        rrect(ctx, -150, -60, 300, 120, 20); P(ctx, '#ffffff'); ctx.fill_preserve(); stroke(ctx, '#e8283c', 6)
        text(ctx, '7 ദിവസം', 0, 20, 46, '#111111'); ctx.restore()
        ctx.save(); ctx.translate(780, 1460); ctx.scale(sc, sc)
        rrect(ctx, -180, -60, 360, 120, 20); P(ctx, '#e8283c'); ctx.fill()
        text(ctx, 'ഭക്ഷണമില്ല', 0, 20, 46, '#ffffff'); ctx.restore()

def reason_card(ctx, t, t0):
    """what the whale shark eats: plankton (tick) / a person (X)"""
    ctx.set_source(lg(330, 1530, '#1a1440', '#0a0820')); ctx.paint()
    label(ctx, 540, 450, 'തിമിംഗല സ്രാവിന്റെ ഭക്ഷണം', prog(t, t0 + 0.1, 0.3), bg='#141826', size=44, fg='#ffd23f')
    for i, (x, title, ok) in enumerate(((280, 'പ്ലാങ്ക്ടൺ', True), (800, 'മനുഷ്യൻ', False))):
        p = prog(t, t0 + 0.4 + i*2.0, 0.35)
        if p <= 0: continue
        ctx.save(); ctx.translate(x, 900); sc = back(p); ctx.scale(sc, sc)
        rrect(ctx, -230, -330, 460, 620, 30); P(ctx, '#ffffff'); ctx.fill_preserve(); stroke(ctx, '#1f8a44' if ok else '#e8283c', 10)
        rrect(ctx, -200, -240, 400, 330, 20); ctx.set_source(lg(-240, 90, '#2a8ac8', '#0a3a7a')); ctx.fill()
        if ok:
            ctx.save(); rrect(ctx, -200, -240, 400, 330, 20); ctx.clip()
            plankton(ctx, -200, -240, 400, 330, t, n=45, seed=5, scale=2.0); ctx.restore()
        else:   # simple swimmer silhouette
            P(ctx, '#f0c8a0'); ctx.arc(-40, -90, 34, 0, 2*math.pi); ctx.fill()
            rrect(ctx, -10, -110, 170, 50, 24); P(ctx, '#6b6a3a'); ctx.fill()
            ctx.move_to(150, -90); ctx.line_to(190, -60 + 20*math.sin(t*6)); stroke(ctx, '#f0c8a0', 14)
        ctx.restore()
        otext(ctx, title, x, 1100, 48, '#ffffff')
        if ok: tick_mark(ctx, x, 1290, prog(t, t0 + 0.9, 0.3), r=56)
        else: bigx(ctx, x, 1290, prog(t, t0 + 2.9, 0.3), r=50)

def gentle_scene(ctx, t, t0):
    """calm whale shark filter-feeding through a plankton cloud, small diver beside it"""
    ctx.set_source(lg(330, 1530, '#2a8ab0', '#06304a')); ctx.paint()
    for k in range(9):
        ctx.move_to(100 + k*120, 330); ctx.line_to(60 + k*140, 1530); stroke(ctx, '#d8f4ff', 30, 0.05)
    plankton(ctx, 600, 700, 480, 500, t, n=110, seed=9, scale=1.4)
    whale_shark(ctx, 760, 960, 0.95, t, face=1, ph=0.5, mouth=0.6 + 0.4*math.sin(t*2), length=720)
    # heart + calm label
    p = prog(t, t0 + 0.8, 0.4)
    if p > 0:
        ctx.save(); ctx.translate(880, 640); sc = back(p)*(1 + 0.06*math.sin(t*5)); ctx.scale(sc, sc)
        ctx.move_to(0, 30); ctx.curve_to(-70, -20, -40, -80, 0, -40); ctx.curve_to(40, -80, 70, -20, 0, 30); P(ctx, '#ff5a7a'); ctx.fill(); ctx.restore()
    card(ctx, 540, 1350, 'ആക്രമിക്കില്ല', True, prog(t, t0 + 1.6, 0.35))
    frame(ctx, 3)

def swim_scene(ctx, t, t0, t1):
    wl = 990
    room_sharks(ctx, t, exit_glow=prog(t, t0 + 0.2, 0.4), calm=True)
    f = sprog(t, t0 + 0.2, max(1.0, t1 - t0 - 0.4))
    x = lerp(140, 900, f)
    if f < 0.97:
        ctx.save(); ctx.rectangle(0, 330, W, wl + 18 - 330); ctx.clip()
        arjun(ctx, x, wl + 330, 0.5, t, expr='smile', arm_l='down', arm_r='down', face=1)
        ctx.restore()
        for k in range(3):
            r = 30 + ((t*1.5 + k/3) % 1)*80
            ell(ctx, x, wl + 18, r, r*0.22); stroke(ctx, '#d0e8f0', 3, 0.6*(1 - ((t*1.5 + k/3) % 1)))
        for sd in (-1, 1):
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
        elif sc == 'crocs':
            room_crocs(ctx, t); frame(ctx, 2)
            label(ctx, 540, 600, '2 മാസമായി ഭക്ഷണമില്ല', prog(t, t0 + 0.8, 0.3), bg='#141826', size=42, fg='#ffd23f')
            label(ctx, 540, 1430, '20 മുതലകൾ', prog(t, t0 + 1.6, 0.3), size=46)
        elif sc == 'sharks':
            room_sharks(ctx, t); frame(ctx, 3)
            label(ctx, 540, 1430, '10 കൂറ്റൻ സ്രാവുകൾ', prog(t, t0 + 0.8, 0.3), size=44)
        elif sc == 'size':
            size_scene(ctx, t, t0); frame(ctx, 3)
        elif sc == 'name':
            name_scene(ctx, t, t0); frame(ctx, 3)
        elif sc == 'question':
            corridor(ctx, t, icons=['തീ', 'മുതല', 'സ്രാവ്'])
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
        elif sc == 'gentle':
            gentle_scene(ctx, t, t0)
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
        if b['sc'] in ('fire', 'crocs', 'sharks', 'name', 'gentle'): sfx.append((b['t0'] + 0.5, 'pop', 0.6))
        if b['sc'] == 'size': sfx.append((b['t0'] + 1.6, 'pop', 0.6))
        if b['sc'] == 'reason':
            sfx.append((b['t0'] + 0.9, 'right', 0.4)); sfx.append((b['t0'] + 2.9, 'wrong', 0.3))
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
            surf.write_to_png(f'{OUT}/ws{k:02d}.png')
    elif 'render' in sys.argv:
        aud = f'{OUT}/{NAME}.wav'; T.build_mix(aud, tl, sfx_list(tl), total, bed_fn=V.bed)
        wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
        print('DONE', f'{OUT}/{NAME}.mp4')
