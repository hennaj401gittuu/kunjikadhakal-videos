"""9:16 WHICH DOOR Short (Kandupidi, 2 Jan 2027, run B): Detective Arjun must pick 1 of 3 doors.
1 a room of 10,000 angry hornets, 2 a pool with ONLY 50 hungry crocodiles that must be swum across - but they
hatched from their eggs THIS MORNING, 3 a dark room with 50 king cobras.
SAFE = door 2: a crocodile hatchling is under ~30 cm long and eats insects, tadpoles and tiny fish; it cannot harm
an adult (FAO crocodile farming manual / San Diego Zoo / Australian Museum: hatchlings 25-30 cm, insects, small fish).
The room holds ONLY the hatchlings (no mother) - said in the narration to close that loophole.
King cobras are venomous from birth, so door 3 stays deadly.
ALL on-screen text Malayalam.  Reuses door_whaleshark (which imports door_bees/door_vulture/door_eels).
New art: baby_croc() (big cute eye, short snout, tiny teeth), egg() whole / cracked / hatching, eggs scene,
banana() size scene with measure arrow, diet card (insect + tiny fish tick vs person X), wade scene.
python3 door_hatch.py stills | render"""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/pz')
import door_whaleshark as WS
from door_whaleshark import *   # noqa
import door_vulture as V
import door_eels as E
import tryit_short as T
import numpy as np
import wd
NAME = 'KP_Which_Door_Is_Safe_Baby_Crocodiles_Mini'

# ------------------------------------------------------------------ the riddle (checked before rendering)
DOORS = {1: dict(what='room of 10,000 angry hornets', animal='hornet', age_days=None),
         2: dict(what='pool with ONLY 50 hungry crocodiles, hatched this morning', animal='crocodile', age_days=0),
         3: dict(what='dark room of 50 king cobras', animal='king cobra', age_days=None)}
def deadly(animal, age_days):
    if animal == 'hornet': return True                      # thousands of stings
    if animal == 'king cobra': return True                  # venomous from birth, any age
    if animal == 'crocodile':
        length_cm = 28 if age_days is not None and age_days < 7 else 300
        prey_max_cm = length_cm*0.3                          # hatchlings: insects, tadpoles, tiny fish
        return prey_max_cm >= 50                             # an adult person is far beyond that
    raise ValueError(animal)
def verify():
    safe = [k for k, d in DOORS.items() if not deadly(d['animal'], d['age_days'])]
    assert safe == [2], safe
    print('SAFE DOOR:', safe); return 2

BEATS = [
 dict(id='h1', sc='hook', ml='ഏതു വാതിലാണ് സുരക്ഷിതം? തൊണ്ണൂറ്റൊൻപതു ശതമാനം പേരും തെറ്റിക്കും!', cap='ഏത് വാതിലാണ് *സുരക്ഷിതം?* *99%* പേരും തെറ്റിക്കും!'),
 dict(id='i1', sc='trap', ml='അർജുൻ ഒരു പഴയ കോട്ടയിൽ കുടുങ്ങി. ഒരു വാതിൽ മാത്രം തുറക്കാം.', cap='അർജുൻ *കോട്ടയിൽ* കുടുങ്ങി! ഒരു വാതിൽ *മാത്രം!*'),
 dict(id='d1', sc='hornets', ml='ഒന്ന്. ദേഷ്യം പിടിച്ച പതിനായിരം കടന്നലുകൾ!', cap='വാതിൽ 1: ദേഷ്യം പിടിച്ച *10,000 കടന്നലുകൾ!*'),
 dict(id='d2', sc='crocs', ml='രണ്ട്. വിശന്നിരിക്കുന്ന അൻപതു മുതലകൾ മാത്രമുള്ള കുളം! നീന്തിക്കടക്കണം.', cap='വാതിൽ 2: വിശക്കുന്ന *50 മുതലകൾ!* നീന്തിക്കടക്കണം'),
 dict(id='d2b', sc='eggs', ml='പക്ഷേ, ഇവ ഇന്നു രാവിലെയാണ് മുട്ട വിരിഞ്ഞിറങ്ങിയത്!', cap='ഇവ *ഇന്ന് രാവിലെ* മുട്ട *വിരിഞ്ഞവ!*'),
 dict(id='d3', sc='cobras', ml='മൂന്ന്. ഇരുട്ടിൽ അൻപതു രാജവെമ്പാലകൾ!', cap='വാതിൽ 3: ഇരുട്ടിൽ *50 രാജവെമ്പാലകൾ!*'),
 dict(id='q', sc='question', pre=0.3, ml='ഏതു വാതിൽ തുറക്കണം? അഞ്ചു സെക്കൻഡ്!', cap='ഏത് വാതിൽ തുറക്കണം? *5 സെക്കൻഡ്!*', think=True),
 dict(id='a1', sc='answer', ml='ഉത്തരം, രണ്ടാം വാതിൽ!', cap='ഉത്തരം: *വാതിൽ 2!*'),
 dict(id='a2', sc='size', ml='ഇന്നു ജനിച്ച മുതലക്കുഞ്ഞിന്, മുപ്പതു സെന്റിമീറ്റർ പോലും നീളമില്ല!', cap='മുതലക്കുഞ്ഞിന് *30 സെ.മീ.* പോലും നീളമില്ല!'),
 dict(id='a3', sc='diet', ml='അവ തിന്നുന്നത്, പ്രാണികളും കുഞ്ഞുമീനുകളും മാത്രം. മനുഷ്യനെ ഒന്നും ചെയ്യാനാവില്ല!', cap='തിന്നുന്നത് *പ്രാണികളും കുഞ്ഞുമീനും* മാത്രം!'),
 dict(id='w', sc='walk', ml='അർജുൻ സുരക്ഷിതനായി പുറത്തെത്തി!', cap='അർജുൻ *സുരക്ഷിതൻ!*'),
 dict(id='e1', sc='end', ml='നിങ്ങൾ ശരിയാക്കിയോ? കമന്റിൽ പറയൂ!', cap='നിങ്ങൾ *ശരിയാക്കിയോ?* കമന്റിൽ പറയൂ!'),
 dict(id='e2', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', cap='കൂടുതൽ *രഹസ്യങ്ങൾക്ക്* ഫോളോ ചെയ്യൂ!', post=1.0),
]

# ------------------------------------------------------------------ baby crocodile
def baby_croc(ctx, x, y, s, t, face=1, ph=0.0, jaw=0.0):
    """cute hatchling, side view, snout at +x*face; about 560*s px long"""
    ctx.save(); ctx.translate(x, y + 3*math.sin(t*3 + ph)); ctx.scale(s*face, s)
    OC = '#15301a'; sw = 14*math.sin(t*4 + ph)
    # tail (wavy)
    ctx.move_to(-60, -20); ctx.curve_to(-160, -30, -240, -10 + sw, -330, 10 + sw*1.4)
    ctx.curve_to(-240, 20 + sw, -160, 24, -60, 26); ctx.close_path()
    ctx.set_source(lg(-40, 30, '#8ac060', '#4a7a34')); ctx.fill_preserve(); stroke(ctx, OC, 5)
    for k in range(6):
        xx = -90 - k*38; ctx.move_to(xx, -22 + k*2 + sw*k/8); ctx.line_to(xx - 10, -38 + k*3 + sw*k/8); ctx.line_to(xx - 20, -20 + k*3 + sw*k/8)
        P(ctx, '#3e6a2c'); ctx.fill()
    # legs
    for lx, d in ((-40, 1), (80, 1)):
        ctx.move_to(lx, 20); ctx.curve_to(lx - 10, 50, lx - 24 + 8*math.sin(t*6 + lx), 62, lx - 34, 64); ctx.line_to(lx + 4, 64); ctx.curve_to(lx + 10, 50, lx + 14, 36, lx + 20, 20)
        ctx.set_source(lg(20, 64, '#7ab050', '#3e6a2c')); ctx.fill_preserve(); stroke(ctx, OC, 4)
    # body
    ell(ctx, 30, 0, 130, 46); ctx.set_source(lg(-46, 46, '#9ad070', '#4a7a34')); ctx.fill_preserve(); stroke(ctx, OC, 5)
    ell(ctx, 30, 22, 110, 18); P(ctx, '#e8f0b0', 0.8); ctx.fill()
    for k in range(5):   # dark bands like real hatchlings
        xx = -50 + k*40; ctx.move_to(xx, -44); ctx.curve_to(xx + 8, -20, xx + 8, 0, xx + 4, 10); stroke(ctx, '#2e5020', 7, 0.55)
    # head + short round snout
    ctx.move_to(120, -40); ctx.curve_to(170, -62, 230, -40, 300, -22 - 30*jaw); ctx.curve_to(316, -16 - 30*jaw, 316, -2, 300, 0)
    ctx.curve_to(240, 10, 170, 20, 120, 24); ctx.close_path()
    ctx.set_source(lg(-60, 24, '#a8d878', '#5a8a40')); ctx.fill_preserve(); stroke(ctx, OC, 5)
    if jaw > 0.02:
        ctx.move_to(170, 14); ctx.curve_to(230, 18, 280, 14, 300, 8); ctx.line_to(296, 20); ctx.curve_to(250, 30, 200, 30, 170, 24); ctx.close_path(); fs(ctx, '#7ab050', 3, OC)
        ctx.move_to(180, 10); ctx.curve_to(240, 6, 280, -4, 298, -8 - 26*jaw); ctx.line_to(298, 6); ctx.close_path(); P(ctx, '#e88a9a'); ctx.fill()
    P(ctx, '#ffffff')
    for k in range(6): ctx.move_to(200 + k*16, 4); ctx.line_to(205 + k*16, 13); ctx.line_to(210 + k*16, 4); ctx.close_path(); ctx.fill()
    ctx.move_to(150, 6); ctx.curve_to(200, 12, 250, 8, 296, 0); stroke(ctx, OC, 3)
    ctx.arc(296, -18, 4, 0, 2*math.pi); P(ctx, OC); ctx.fill()     # nostril
    # big cute eye
    ell(ctx, 168, -50, 30, 28); fs(ctx, '#a8d878', 4, OC)
    ctx.arc(172, -52, 20, 0, 2*math.pi); P(ctx, '#ffe27a'); ctx.fill()
    ell(ctx, 174, -52, 6, 15); P(ctx, '#111111'); ctx.fill()
    ctx.arc(180, -60, 5, 0, 2*math.pi); P(ctx, '#ffffff'); ctx.fill()
    ctx.restore()

def egg(ctx, x, y, s, state='whole', t=0.0, ph=0.0):
    """crocodile egg (long white oval).  state: whole / shell (broken, empty) / hatch (head poking out)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if state == 'shell':
        # bottom half with jagged rim + a loose piece
        ctx.move_to(-60, 0)
        for k in range(9): ctx.line_to(-60 + k*15, -14 if k % 2 else 4)
        ctx.curve_to(60, 40, 40, 70, 0, 72); ctx.curve_to(-40, 70, -60, 40, -60, 0); ctx.close_path()
        ctx.set_source(lg(-14, 72, '#fbf6e8', '#d8ccb0')); ctx.fill_preserve(); stroke(ctx, '#6a5a40', 4)
        ell(ctx, 0, 6, 46, 10); P(ctx, '#c8b890', 0.7); ctx.fill()
        ctx.save(); ctx.translate(90, 40); ctx.rotate(0.6)
        ctx.move_to(-30, 0); ctx.curve_to(-20, -30, 20, -30, 30, 0); ctx.line_to(14, -6); ctx.line_to(0, 4); ctx.line_to(-14, -6); ctx.close_path()
        P(ctx, '#f4eedc'); ctx.fill_preserve(); stroke(ctx, '#6a5a40', 3); ctx.restore()
    else:
        if state != 'hatch':
            ell(ctx, 0, 0, 62, 92); ctx.set_source(lg(-92, 92, '#fffaf0', '#d8ccb0')); ctx.fill_preserve(); stroke(ctx, '#6a5a40', 4)
            ell(ctx, -20, -40, 14, 26); P(ctx, '#ffffff', 0.7); ctx.fill()
        if state == 'crack':
            ctx.move_to(-50, -20); ctx.line_to(-30, -34); ctx.line_to(-12, -14); ctx.line_to(8, -36); ctx.line_to(26, -16); ctx.line_to(48, -30); stroke(ctx, '#5a4a30', 4)
        if state == 'hatch':
            wob = 4*math.sin(t*5 + ph)
            # baby head peeking over the cracked rim (body hidden inside the egg)
            for clip in ('top', 'egg'):
                ctx.save()
                if clip == 'top': ctx.rectangle(-110, -260, 220, 236)
                else: ell(ctx, 0, 0, 58, 88)
                ctx.clip()
                ctx.translate(wob*0.3, 0); ctx.rotate(-1.2 + 0.06*math.sin(t*3 + ph))
                baby_croc(ctx, -61, -4, 0.62, t, face=1, ph=ph, jaw=0.25 + 0.25*abs(math.sin(t*4 + ph)))
                ctx.restore()
            # lower part of the shell drawn over the body
            ctx.save(); ctx.move_to(-70, -20); ctx.line_to(-50, -20); ctx.line_to(-30, -34); ctx.line_to(-12, -14); ctx.line_to(8, -36); ctx.line_to(26, -16); ctx.line_to(48, -30)
            ctx.line_to(70, -30); ctx.line_to(70, 100); ctx.line_to(-70, 100); ctx.close_path(); ctx.clip()
            ell(ctx, 0, 0, 62, 92); ctx.set_source(lg(-92, 92, '#fffaf0', '#d8ccb0')); ctx.fill_preserve(); stroke(ctx, '#6a5a40', 4)
            ctx.restore()
            ctx.move_to(-50, -20); ctx.line_to(-30, -34); ctx.line_to(-12, -14); ctx.line_to(8, -36); ctx.line_to(26, -16); ctx.line_to(48, -30); stroke(ctx, '#5a4a30', 4)
            # loose shell cap on the sand
            ctx.save(); ctx.translate(-120, 70); ctx.rotate(-0.5)
            ctx.move_to(-50, 10); ctx.curve_to(-46, -50, 46, -50, 50, 10); ctx.line_to(30, 0); ctx.line_to(10, 14); ctx.line_to(-10, 0); ctx.line_to(-30, 14); ctx.close_path()
            ctx.set_source(lg(-50, 14, '#fffaf0', '#e0d6bc')); ctx.fill_preserve(); stroke(ctx, '#6a5a40', 4); ctx.restore()
    ctx.restore()

EYES = [(140, 1030, 1.0), (330, 1100, 1.2), (560, 1050, 1.0), (760, 1120, 1.25), (930, 1040, 0.95),
        (230, 1240, 1.4), (480, 1290, 1.5), (720, 1330, 1.6), (900, 1260, 1.4), (360, 1440, 1.7), (640, 1470, 1.8)]
def croc_eyes(ctx, t, a=1.0):
    """pairs of glowing eyes + snout bumps on the surface: the size of the crocs is never shown here"""
    for k, (x, y, s) in enumerate(EYES):
        xx = x + 14*math.sin(t*0.7 + k); yy = y + 4*math.sin(t*1.3 + k)
        ell(ctx, xx, yy + 8*s, 46*s, 9*s); P(ctx, '#0a2a3a', 0.6*a); ctx.fill()
        blink = (t*0.5 + k*0.173) % 1 < 0.06
        for ex in (-14*s, 14*s):
            ell(ctx, xx + ex, yy, 10*s, 8*s); P(ctx, '#2c5a28', a); ctx.fill()
            if not blink:
                ctx.arc(xx + ex, yy - 1, 6*s, 0, 2*math.pi); P(ctx, '#ffd23f', a); ctx.fill()
                ell(ctx, xx + ex, yy - 1, 1.6*s, 5*s); P(ctx, '#111111', a); ctx.fill()
        glow(ctx, xx, yy, 40*s, '#ffd23f', 0.12*a)
        ell(ctx, xx + 44*s, yy + 4*s, 10*s, 5*s); P(ctx, '#2c5a28', a); ctx.fill()   # nostril bump

def room_babies(ctx, t, exit_glow=0.0, show=False):
    wl = 990
    E.pool_room(ctx, t, murky=True, wl=wl)
    # sandy nest bank on the left
    ctx.move_to(0, wl - 10); ctx.curve_to(120, wl - 40, 240, wl - 20, 300, wl + 20); ctx.line_to(0, wl + 20); ctx.close_path(); P(ctx, '#8a7a50'); ctx.fill()
    if exit_glow > 0:
        ctx.rectangle(890, wl - 260, 130, 230); P(ctx, '#bff5c8'); ctx.fill(); glow(ctx, 955, wl - 150, 260, '#5fe08a', 0.45*exit_glow)
        label(ctx, 955, wl - 300, 'പുറത്തേക്ക്', exit_glow, bg='#1f8a44', size=32)
    if show:
        for k, (x, y, s) in enumerate(EYES):
            baby_croc(ctx, x + 20*math.sin(t*0.6 + k), y + 6, 0.11*s, t, face=1 if k % 2 else -1, ph=k)
    else:
        croc_eyes(ctx, t)
        rrect(ctx, 330, 640, 420, 170, 18); P(ctx, '#ffd23f'); ctx.fill_preserve(); stroke(ctx, '#111111', 6)
        text(ctx, 'അപകടം!', 540, 745, 60, '#c0141e')

def eggs_scene(ctx, t, t0):
    ctx.set_source(lg(330, 1530, '#4a3e2a', '#1e180e')); ctx.paint()
    glow(ctx, 540, 1000, 700, '#ffd89a', 0.2)
    # sand mound
    ctx.move_to(0, 900); ctx.curve_to(300, 760, 780, 760, 1080, 900); ctx.line_to(1080, 1540); ctx.line_to(0, 1540); ctx.close_path()
    ctx.set_source(lg(760, 1540, '#c8aa70', '#7a6238')); ctx.fill()
    rng = np.random.default_rng(4)
    for k in range(160):
        ctx.arc(rng.uniform(0, W), rng.uniform(820, 1530), rng.uniform(1.5, 4), 0, 2*math.pi); P(ctx, '#5a4628', 0.5); ctx.fill()
    for (x, y, s, st) in ((170, 960, 0.8, 'shell'), (880, 940, 0.75, 'shell'), (330, 1350, 0.95, 'shell'), (820, 1380, 0.9, 'shell'),
                          (560, 1440, 0.8, 'shell'), (120, 1220, 0.85, 'shell'), (960, 1180, 0.8, 'shell')):
        egg(ctx, x, y, s, st, t)
    egg(ctx, 560, 1120, 1.7, 'hatch', t)
    p = prog(t, t0 + 0.6, 0.35)
    if p > 0:   # 'this morning' clock chip
        ctx.save(); ctx.translate(540, 560); sc = back(p); ctx.scale(sc, sc)
        rrect(ctx, -260, -70, 520, 140, 24); P(ctx, '#ffffff'); ctx.fill_preserve(); stroke(ctx, '#1e5aa8', 7)
        ctx.arc(-180, 0, 44, 0, 2*math.pi); fs(ctx, '#ffd23f', 5, '#111111')
        ctx.move_to(-180, 0); ctx.line_to(-180, -30); stroke(ctx, '#111111', 6); ctx.move_to(-180, 0); ctx.line_to(-180, 28); stroke(ctx, '#111111', 4)
        text(ctx, 'ഇന്ന് രാവിലെ', 50, 18, 50, '#111111'); ctx.restore()
    frame(ctx, 2)

def banana(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-260, -30); ctx.curve_to(-120, 30, 120, 30, 260, -40); ctx.curve_to(270, -44, 280, -40, 276, -30)
    ctx.curve_to(130, 110, -130, 120, -270, -6); ctx.close_path()
    ctx.set_source(lg(-30, 80, '#ffe45a', '#e0a820')); ctx.fill_preserve(); stroke(ctx, '#5a3a10', 5)
    ctx.move_to(-240, 0); ctx.curve_to(-100, 60, 100, 60, 250, -14); stroke(ctx, '#c89018', 3, 0.7)
    rrect(ctx, 262, -42, 34, 22, 6); P(ctx, '#6a4a1a'); ctx.fill()
    ell(ctx, -272, -10, 12, 10); P(ctx, '#3a2a10'); ctx.fill()
    ctx.restore()

def size_scene(ctx, t, t0):
    ctx.set_source(lg(330, 1530, '#d8c08a', '#9a7e48')); ctx.paint()
    rng = np.random.default_rng(8)
    for k in range(200):
        ctx.arc(rng.uniform(0, W), rng.uniform(330, 1530), rng.uniform(1.5, 4), 0, 2*math.pi); P(ctx, '#7a6030', 0.35); ctx.fill()
    glow(ctx, 540, 950, 600, '#fff2c8', 0.25)
    baby_croc(ctx, 560, 1000, 1.45, t, face=1, ph=0.3, jaw=0.25 + 0.25*abs(math.sin(t*3)))
    WS.measure(ctx, 85, 1010, 760, '30 സെ.മീ.', sprog(t, t0 + 0.3, 0.6))
    p = sprog(t, t0 + 1.6, 0.6)
    if p > 0:
        banana(ctx, lerp(1500, 545, p), 1300, 1.6)
        label(ctx, 545, 1450, 'ഒരു നേന്ത്രപ്പഴത്തോളം', 1.0 if p > 0.95 else 0, bg='#1e5aa8', size=44)
    frame(ctx, 2)

def insect(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for d in (-1, 1):
        for k, (a, l) in enumerate(((0.3, 90), (-0.2, 80))):
            ctx.save(); ctx.rotate(d*(a + 0.15*math.sin(t*30 + k))); ell(ctx, d*l*0.55, -10, l*0.55, 16); P(ctx, '#cfe8ff', 0.7); ctx.fill_preserve(); stroke(ctx, '#4a6a8a', 2); ctx.restore()
    ell(ctx, 0, 0, 14, 60); P(ctx, '#2a7ad0'); ctx.fill_preserve(); stroke(ctx, '#0a2a4a', 3)
    ctx.arc(0, -64, 16, 0, 2*math.pi); P(ctx, '#2a5aa0'); ctx.fill()
    ctx.restore()

def tiny_fish(ctx, x, y, s, t, ph=0.0):
    ctx.save(); ctx.translate(x + 6*math.sin(t*3 + ph), y); ctx.scale(s, s)
    ctx.move_to(-50, 0); ctx.line_to(-80, -24); ctx.line_to(-80, 24); ctx.close_path(); P(ctx, '#ff9a3a'); ctx.fill()
    ell(ctx, 0, 0, 56, 26); ctx.set_source(lg(-26, 26, '#ffc06a', '#e06a1a')); ctx.fill_preserve(); stroke(ctx, '#5a2a0a', 3)
    ctx.arc(30, -6, 6, 0, 2*math.pi); P(ctx, '#111111'); ctx.fill()
    ctx.restore()

def diet_card(ctx, t, t0):
    ctx.set_source(lg(330, 1530, '#1a1440', '#0a0820')); ctx.paint()
    label(ctx, 540, 450, 'മുതലക്കുഞ്ഞിന്റെ ഭക്ഷണം', prog(t, t0 + 0.1, 0.3), bg='#141826', size=44, fg='#ffd23f')
    for i, (x, title, ok) in enumerate(((280, 'പ്രാണി, കുഞ്ഞുമീൻ', True), (800, 'മനുഷ്യൻ', False))):
        p = prog(t, t0 + 0.4 + i*2.2, 0.35)
        if p <= 0: continue
        ctx.save(); ctx.translate(x, 900); sc = back(p); ctx.scale(sc, sc)
        rrect(ctx, -230, -330, 460, 620, 30); P(ctx, '#ffffff'); ctx.fill_preserve(); stroke(ctx, '#1f8a44' if ok else '#e8283c', 10)
        rrect(ctx, -200, -240, 400, 330, 20); ctx.set_source(lg(-240, 90, '#4aa0c8', '#0a4a6a')); ctx.fill()
        if ok:
            insect(ctx, -70, -130, 0.9, t); tiny_fish(ctx, 60, 0, 1.0, t)
        else:
            P(ctx, '#f0c8a0'); ctx.arc(-40, -90, 34, 0, 2*math.pi); ctx.fill()
            rrect(ctx, -10, -110, 170, 50, 24); P(ctx, '#6b6a3a'); ctx.fill()
            ctx.move_to(150, -90); ctx.line_to(190, -60 + 20*math.sin(t*6)); stroke(ctx, '#f0c8a0', 14)
        ctx.restore()
        otext(ctx, title, x, 1100, 44, '#ffffff')
        if ok: tick_mark(ctx, x, 1290, prog(t, t0 + 0.9, 0.3), r=56)
        else: bigx(ctx, x, 1290, prog(t, t0 + 3.1, 0.3), r=50)

def wade_scene(ctx, t, t0, t1):
    wl = 990
    room_babies(ctx, t, exit_glow=prog(t, t0 + 0.2, 0.4), show=True)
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
    frame(ctx, 2)
    label(ctx, 540, 1440, 'സുരക്ഷിതം!', prog(t, t1 - 1.0, 0.3), bg='#1f8a44', size=56)

def end_card(ctx, t, t0, follow_t0=None):
    ctx.set_source(lg(0, H, '#1a1440', '#07060e')); ctx.paint()
    glow(ctx, 540, 760, 600, '#5fe08a', 0.12)
    for i in range(3):
        x = 220 + i*320; y0 = 520
        rrect(ctx, x - 90, y0, 180, 250, 10); P(ctx, '#2fbf5a' if i == 1 else '#7a4a2a'); ctx.fill_preserve(); stroke(ctx, '#111111', 5)
        cnum(ctx, x, y0 - 60, i + 1, r=36)
        if i != 1: bigx(ctx, x, y0 + 125, 1.0, r=46)
        else: tick_mark(ctx, x, y0 + 125, 1.0, r=52)
    B.comment_box(ctx, 860, ['വാ', 'വാതിൽ', 'വാതിൽ 2!'], t, t0)
    if follow_t0 is not None:
        otext(ctx, 'കൂടുതൽ രഹസ്യങ്ങൾക്ക് ഫോളോ ചെയ്യൂ!', 540, 1215, 48, '#c9c3ff')
    T.follow_btn(ctx, 540, 1340, t, following=(follow_t0 is not None and t > follow_t0 + 2.2))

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
        elif sc == 'hornets':
            room_hornets(ctx, t); frame(ctx, 1)
            label(ctx, 540, 1430, '10,000 കടന്നലുകൾ', prog(t, t0 + 0.8, 0.3), size=46)
        elif sc == 'crocs':
            room_babies(ctx, t); frame(ctx, 2)
            label(ctx, 540, 600, 'വിശന്നിരിക്കുന്നു', prog(t, t0 + 0.8, 0.3), bg='#141826', size=42, fg='#ffd23f')
            label(ctx, 540, 1430, '50 മുതലകൾ മാത്രം', prog(t, t0 + 1.6, 0.3), size=46)
        elif sc == 'eggs':
            eggs_scene(ctx, t, t0)
        elif sc == 'cobras':
            room_cobras(ctx, t); frame(ctx, 3)
            label(ctx, 540, 600, 'ഇരുട്ടിൽ', prog(t, t0 + 0.6, 0.3), bg='#141826', size=42, fg='#ffd23f')
            label(ctx, 540, 1430, '50 രാജവെമ്പാലകൾ', prog(t, t0 + 1.2, 0.3), size=46)
        elif sc == 'question':
            corridor(ctx, t, icons=['കടന്നൽ', 'മുതല', 'പാമ്പ്'])
            arjun(ctx, 540, 1480, 0.56, t, expr='think', arm_l='chin', arm_r='down')
            if t >= tq0:
                rem = clamp(THINK - (t - tq0), 0, THINK); n = int(math.ceil(rem)) if rem > 0 else 0
                ctx.save(); ctx.translate(880, 1240); s = 1 + 0.12*(1 - ((t - tq0) % 1)); ctx.scale(s, s)
                ctx.arc(0, 0, 95, 0, 2*math.pi); P(ctx, '#ffffff'); ctx.fill_preserve(); stroke(ctx, '#111111', 8)
                ctx.move_to(0, 0); ctx.arc(0, 0, 82, -math.pi/2, -math.pi/2 + 2*math.pi*rem/THINK); ctx.close_path(); P(ctx, '#e8283c', 0.85); ctx.fill()
                otext(ctx, str(max(n, 0)), 0, 42, 120, '#ffffff', lw=12); ctx.restore()
        elif sc == 'answer':
            pw = [prog(t, t0 + 0.2, 0.3), prog(t, t0 + 0.5, 0.3)]; psf = prog(t, t0 + 0.9, 0.6)
            corridor(ctx, t, states=('wrong', 'safe' if psf > 0 else 'closed', 'wrong'), ps=(pw[0], psf, pw[1]))
            wx = lerp(300, 540, sprog(t, t0 + 1.2, 1.2))
            arjun(ctx, wx, 1480, 0.56, t, expr='smile', arm_l='down', arm_r='point' if t < t0 + 1.2 else 'down', walk=1.0 if t0 + 1.2 < t < t0 + 2.4 else 0.0)
            tick_mark(ctx, DX[1], DT - 120, prog(t, t0 + 0.9, 0.4), r=56)
        elif sc == 'size':
            size_scene(ctx, t, t0)
        elif sc == 'diet':
            diet_card(ctx, t, t0)
        elif sc == 'walk':
            wade_scene(ctx, t, t0, t1)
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
        if b['sc'] in ('hornets', 'crocs', 'eggs', 'cobras', 'size'): sfx.append((b['t0'] + 0.5, 'pop', 0.6))
        if b['sc'] == 'size': sfx.append((b['t0'] + 1.6, 'pop', 0.6))
        if b['sc'] == 'diet':
            sfx.append((b['t0'] + 0.9, 'right', 0.4)); sfx.append((b['t0'] + 3.1, 'wrong', 0.3))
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
            surf.write_to_png(f'{OUT}/bc{k:02d}.png')
    elif 'render' in sys.argv:
        aud = f'{OUT}/{NAME}.wav'; T.build_mix(aud, tl, sfx_list(tl), total, bed_fn=V.bed)
        wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
        print('DONE', f'{OUT}/{NAME}.mp4')
