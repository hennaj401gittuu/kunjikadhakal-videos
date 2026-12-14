"""9:16 WHICH DOOR Short (Kandupidi, 14 Dec 2026, run A): Detective Arjun must pick 1 of 3 doors.
1 a room of 100 king cobras unfed for a week, 2 a room that locks and floods in 10 s,
3 a room of 1000 poison dart frogs (one wild frog's poison can kill 10 people) - but every frog was BORN AND RAISED IN A ZOO.
SAFE = door 3: poison dart frogs get their poison from the ants/mites they eat in the wild rainforest; frogs bred in
captivity eat fruit flies and crickets, so they have no poison.
ALL on-screen text Malayalam.  Reuses door_bees.py (Malayalam caption, comment box, end card) + door_vulture
(corridor, room_cobras, frame, label, card, bed) + door_mosquito room_flood.
New art: frog() poison dart frog (gold / blue / red), room_frogs(), zoo flashback, wild-vs-zoo reason card, walk-out.
python3 door_frogs.py stills | render"""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/pz')
import door_bees as B
from door_bees import *   # noqa
import door_vulture as V
from door_vulture import room_cobras
import tryit_short as T
import numpy as np
import wd
NAME = 'KP_Which_Door_Is_Safe_Poison_Frogs_Mini'

# ------------------------------------------------------------------ the riddle (checked before rendering)
DOORS = {1: dict(n='100 king cobras unfed for a week', kills=True),
         2: dict(n='room locks and floods in 10 s', kills=True),
         3: dict(n='1000 poison dart frogs, all born and raised in a zoo', kills=None)}
# Fact (Wikipedia 'Poison dart frog'; Smithsonian): toxins are sequestered from wild prey (ants, mites, beetles);
# captive-bred frogs fed fruit flies/crickets do not develop the toxins.
TOXIN_FROM_WILD_DIET = True
def verify():
    safe = []
    for k, d in DOORS.items():
        kills = d['kills']
        if k == 3: kills = not (TOXIN_FROM_WILD_DIET and 'zoo' in d['n'])
        if not kills: safe.append(k)
    assert safe == [3], safe
    print('SAFE DOOR:', safe); return 3

BEATS = [
 dict(id='h1', sc='hook', ml='ഏതു വാതിലാണ് സുരക്ഷിതം? തൊണ്ണൂറ്റൊൻപതു ശതമാനം പേരും തെറ്റിക്കും!', cap='ഏത് വാതിലാണ് *സുരക്ഷിതം?* *99%* പേരും തെറ്റിക്കും!'),
 dict(id='i1', sc='trap', ml='അർജുൻ ഒരു ബംഗ്ലാവിൽ കുടുങ്ങി! ഒരു വാതിൽ മാത്രം.', cap='അർജുൻ *ബംഗ്ലാവിൽ* കുടുങ്ങി! ഒരു വാതിൽ *മാത്രം!*'),
 dict(id='d1', sc='cobras', ml='ഒന്ന്. പട്ടിണി കിടക്കുന്ന, നൂറു രാജവെമ്പാലകൾ!', cap='വാതിൽ 1: *പട്ടിണി* കിടക്കുന്ന *100 രാജവെമ്പാലകൾ!*'),
 dict(id='d2', sc='flood', ml='രണ്ട്. കയറിയാൽ, പത്തു സെക്കൻഡിൽ വെള്ളം നിറയുന്ന മുറി!', cap='വാതിൽ 2: *10 സെക്കൻഡിൽ* *വെള്ളം* നിറയുന്ന മുറി!'),
 dict(id='d3', sc='frogs', ml='മൂന്ന്. ആയിരം വിഷത്തവളകൾ നിറഞ്ഞ മുറി!', cap='വാതിൽ 3: *1000 വിഷത്തവളകൾ!*'),
 dict(id='d3b', sc='poison', ml='ഒരു തവളയുടെ വിഷം മതി, പത്തു പേരെ കൊല്ലാൻ!', cap='*ഒരു തവള* മതി, *10 പേരെ* കൊല്ലാൻ!'),
 dict(id='d3c', sc='zoo', ml='പക്ഷേ, ഈ തവളകളെല്ലാം ജനിച്ചതും വളർന്നതും, ഒരു മൃഗശാലയിലാണ്!', cap='എല്ലാം ജനിച്ചതും വളർന്നതും *മൃഗശാലയിൽ!*'),
 dict(id='q', sc='question', pre=0.3, ml='ഏതു വാതിൽ തുറക്കണം? അഞ്ചു സെക്കൻഡ്!', cap='ഏത് വാതിൽ തുറക്കണം? *5 സെക്കൻഡ്!*', think=True),
 dict(id='a1', sc='answer', ml='ഉത്തരം, മൂന്നാം വാതിൽ!', cap='ഉത്തരം: *വാതിൽ 3!*'),
 dict(id='a2', sc='reason', ml='തവളകൾക്ക് വിഷം കിട്ടുന്നത്, കാട്ടിലെ ഉറുമ്പുകളെ തിന്നിട്ടാണ്.', cap='വിഷം കിട്ടുന്നത് *കാട്ടിലെ ഉറുമ്പുകളെ* തിന്നിട്ട്!'),
 dict(id='a3', sc='nopoison', ml='മൃഗശാലയിൽ ആ ഉറുമ്പില്ല. അതുകൊണ്ട് വിഷവുമില്ല!', cap='മൃഗശാലയിൽ *ഉറുമ്പില്ല!* തവളകൾക്ക് *വിഷമില്ല!*'),
 dict(id='w', sc='walk', ml='അർജുൻ സുരക്ഷിതനായി പുറത്തെത്തി!', cap='അർജുൻ *സുരക്ഷിതൻ!*'),
 dict(id='e1', sc='end', ml='നിങ്ങൾ ശരിയാക്കിയോ? കമന്റിൽ പറയൂ!', cap='നിങ്ങൾ *ശരിയാക്കിയോ?* കമന്റിൽ പറയൂ!'),
 dict(id='e2', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', cap='കൂടുതൽ *രഹസ്യങ്ങൾക്ക്* ഫോളോ ചെയ്യൂ!', post=1.0),
]

# ------------------------------------------------------------------ poison dart frog
FCOL = {'gold': ('#ffe14a', '#e0a010', None), 'blue': ('#3a8cff', '#123aa8', '#0a0a14'),
        'red': ('#ff3a2a', '#a8140e', None), 'green': ('#4ae08a', '#128a4a', '#0a0a14')}
def frog(ctx, x, y, s, t, kind='gold', ph=0.0, hop=0.0, face=1, sad=False):
    """sitting frog seen from the front-side, feet on y. hop 0..1 lifts it in an arc."""
    c1, c2, sp = FCOL[kind]
    ctx.save(); ctx.translate(x, y - 120*math.sin(math.pi*hop)*s); ctx.scale(s*face, s)
    OC = '#120a06'
    # shadow
    if hop == 0: ell(ctx, 0, 6, 70, 12); P(ctx, '#000000', 0.3); ctx.fill()
    br = 1 + 0.03*math.sin(t*5 + ph)   # breathing throat
    # back legs
    for sd in (-1, 1):
        ctx.move_to(sd*30, -20); ctx.curve_to(sd*90, -70, sd*95, -5, sd*60, 0); ctx.close_path()
        ctx.set_source(lg(-70, 0, c1, c2)); ctx.fill_preserve(); stroke(ctx, OC, 3)
        for k in range(3): ctx.arc(sd*(56 + k*10), 2, 6, 0, 2*math.pi); P(ctx, c1); ctx.fill_preserve(); stroke(ctx, OC, 2)
    # body
    ell(ctx, 0, -48, 58, 46*br); ctx.set_source(lg(-94, 0, c1, c2)); ctx.fill_preserve(); stroke(ctx, OC, 3.5)
    if sp:
        for (px, py, r) in ((-24, -60, 9), (20, -40, 11), (-6, -28, 7), (30, -70, 7), (-36, -36, 6)):
            ell(ctx, px, py, r, r*0.8); P(ctx, sp); ctx.fill()
    ell(ctx, -16, -74, 22, 10); P(ctx, '#ffffff', 0.35); ctx.fill()   # shine
    # front legs
    for sd in (-1, 1):
        ctx.move_to(sd*26, -30); ctx.line_to(sd*34, -2); stroke(ctx, OC, 12); ctx.move_to(sd*26, -30); ctx.line_to(sd*34, -2); stroke(ctx, c2, 8)
        for k in (-1, 0, 1): ctx.arc(sd*34 + k*8, 0, 5, 0, 2*math.pi); P(ctx, c1); ctx.fill_preserve(); stroke(ctx, OC, 1.5)
    # eyes
    for sd in (-1, 1):
        ctx.arc(sd*26, -88, 17, 0, 2*math.pi); P(ctx, c2); ctx.fill_preserve(); stroke(ctx, OC, 3)
        ctx.arc(sd*26, -88, 11, 0, 2*math.pi); P(ctx, '#0a0a0a'); ctx.fill()
        ctx.arc(sd*26 + 4, -92, 3.5, 0, 2*math.pi); P(ctx, '#ffffff'); ctx.fill()
    # mouth
    if sad: ctx.move_to(-20, -50); ctx.curve_to(-8, -58, 8, -58, 20, -50)
    else: ctx.move_to(-22, -56); ctx.curve_to(-8, -46, 8, -46, 22, -56)
    stroke(ctx, OC, 3)
    ctx.restore()

KINDS = ['gold', 'blue', 'red', 'green']
FROGS = [((k*157) % 960 + 60, 1100 + (k*83) % 400, 0.55 + 0.35*((k*41) % 10)/10, KINDS[k % 4], k*1.3, 1 if k % 2 else -1) for k in range(22)]
FROGS.sort(key=lambda f: f[1])

def leaf(ctx, x, y, s, ang, col='#1f7a3a'):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.curve_to(60, -50, 170, -40, 220, 0); ctx.curve_to(170, 40, 60, 50, 0, 0); ctx.close_path()
    ctx.set_source(lg(-40, 40, col, '#0c3a1a')); ctx.fill_preserve(); stroke(ctx, '#082a12', 3)
    ctx.move_to(0, 0); ctx.line_to(215, 0); stroke(ctx, '#7ad08a', 2, 0.6)
    ctx.restore()

def room_frogs(ctx, t, lit=False, exit_glow=0.0, hop=False, sign=1.0):
    ctx.set_source(lg(330, 1530, '#16302a' if not lit else '#2a5a3a', '#06120c')); ctx.paint()
    stone_wall(ctx, 330, 1060, base='#24423a' if not lit else '#3a6a4a', line='#14261e', bw=160, bh=75, seed=5)
    # mist + hanging vines and leaves
    for k in range(9):
        x = 60 + k*120; ctx.move_to(x, 330); ctx.curve_to(x + 20, 500, x - 20, 650, x + 10*math.sin(t + k), 700 + (k*53) % 200)
        stroke(ctx, '#2a6a3a', 6)
        leaf(ctx, x + 10*math.sin(t + k), 640 + (k*53) % 200, 0.35, 1.2 + 0.3*math.sin(k), '#2a8a44')
    ctx.rectangle(0, 1060, W, 480); ctx.set_source(lg(1060, 1530, '#2a3a1e', '#0c1408')); ctx.fill()
    for k in range(14): leaf(ctx, (k*181) % 1080 - 40, 1080 + (k*61) % 420, 0.5 + 0.3*(k % 3)/2, -0.4 + (k % 5)*0.2)
    glow(ctx, 540, 1200, 650, '#c8ff9a' if lit else '#7aff9a', 0.12 + (0.15 if lit else 0))
    if exit_glow > 0:
        ctx.rectangle(900, 820, 130, 240); P(ctx, '#bff5c8'); ctx.fill(); glow(ctx, 965, 940, 260, '#5fe08a', 0.45*exit_glow)
        label(ctx, 965, 780, 'പുറത്തേക്ക്', exit_glow, bg='#1f8a44', size=32)
    for k, (x, y, s, kind, ph, fc) in enumerate(FROGS):
        hp = 0.0
        if hop and k % 3 == 0: hp = max(0.0, math.sin(t*2.2 + ph))**8
        frog(ctx, x, y, s, t, kind, ph, hop=hp, face=fc)
    if sign > 0 and not lit:
        rrect(ctx, 300, 600, 480, 160, 18); P(ctx, '#ffd23f'); ctx.fill_preserve(); stroke(ctx, '#111111', 6)
        text(ctx, 'വിഷം! തൊടരുത്!', 540, 700, 50, '#c0141e')

def poison_card(ctx, t, t0):
    """close-up of the golden frog + 1 frog = 10 people"""
    ctx.set_source(lg(330, 1530, '#102a20', '#040a08')); ctx.paint()
    glow(ctx, 540, 1000, 500, '#ffe14a', 0.25)
    for k in range(6): leaf(ctx, 80 + k*170, 1340 + (k % 2)*60, 0.8, -0.3 + k*0.12)
    frog(ctx, 540, 1250, 2.6, t, 'gold', 0.0)
    p = prog(t, t0 + 0.6, 0.35)
    if p > 0:
        ctx.save(); ctx.translate(540, 560); sc = back(p); ctx.scale(sc, sc)
        rrect(ctx, -330, -90, 660, 180, 26); P(ctx, '#141826'); ctx.fill_preserve(); stroke(ctx, '#ffd23f', 6)
        otext(ctx, '1 തവള = 10 പേർ', 0, 26, 76, '#ffd23f'); ctx.restore()
    for k in range(10):   # 10 little people icons fading in
        q = prog(t, t0 + 1.2 + k*0.12, 0.25)
        if q <= 0: continue
        x = 140 + k*89; y = 1430
        ctx.arc(x, y - 52, 16, 0, 2*math.pi); P(ctx, '#ff6a6a', q); ctx.fill()
        rrect(ctx, x - 18, y - 32, 36, 52, 12); P(ctx, '#ff6a6a', q); ctx.fill()

def zoo_flashback(ctx, t, t0):
    """sepia: zoo glass tanks, keeper feeding fruit flies, egg -> tadpole -> frog"""
    ctx.set_source(lg(330, 1530, '#e8dcc0', '#b8a888')); ctx.paint()
    # zoo sign
    rrect(ctx, 290, 380, 500, 120, 20); P(ctx, '#2a6a3a'); ctx.fill_preserve(); stroke(ctx, '#ffffff', 5)
    text(ctx, 'മൃഗശാല', 540, 462, 66, '#ffffff')
    # 3 glass tanks
    for i, x in enumerate((210, 540, 870)):
        rrect(ctx, x - 150, 620, 300, 300, 16); ctx.set_source(lg(620, 920, '#bfe8d0', '#6aa88a')); ctx.fill_preserve(); stroke(ctx, '#3a3a3a', 6)
        for k in range(3): leaf(ctx, x - 140 + k*70, 900 - k*30, 0.45, -0.5 + k*0.3)
        frog(ctx, x + 20*math.sin(t + i), 905, 0.55, t, KINDS[i], i*1.4)
        ctx.move_to(x - 130, 640); ctx.line_to(x - 90, 640); stroke(ctx, '#ffffff', 4, 0.7)
    # stages: egg -> tadpole -> frog
    labs = ['മുട്ട', 'വാൽമാക്രി', 'തവള']
    for i, x in enumerate((210, 540, 870)):
        p = prog(t, t0 + 0.5 + i*0.6, 0.3)
        if p <= 0: continue
        y = 1100
        ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
        ctx.arc(0, 0, 80, 0, 2*math.pi); P(ctx, '#ffffff'); ctx.fill_preserve(); stroke(ctx, '#5a4a2a', 5)
        if i == 0:
            for (ex, ey) in ((-20, -10), (15, -18), (0, 18), (24, 12)): ctx.arc(ex, ey, 15, 0, 2*math.pi); P(ctx, '#d8e8c8'); ctx.fill_preserve(); stroke(ctx, '#5a6a4a', 2); ctx.arc(ex, ey, 5, 0, 2*math.pi); P(ctx, '#1a1a1a'); ctx.fill()
        elif i == 1:
            ell(ctx, -10, 0, 26, 20); P(ctx, '#3a3a2a'); ctx.fill()
            ctx.move_to(10, 0); ctx.curve_to(30, -14 + 8*math.sin(t*8), 45, 14, 62, 0); stroke(ctx, '#3a3a2a', 7)
        else:
            frog(ctx, 0, 40, 0.6, t, 'blue', 0)
        ctx.restore()
        text(ctx, labs[i], x, 1225, 38, '#3a2a10')
        if i < 2:
            ctx.move_to(x + 92, y); ctx.line_to(x + 232, y); stroke(ctx, '#3a2a10', 6, p)
            ctx.move_to(x + 232, y); ctx.line_to(x + 214, y - 14); ctx.line_to(x + 214, y + 14); ctx.close_path(); P(ctx, '#3a2a10', p); ctx.fill()
    # keeper's hand with a fruit-fly cup
    q = prog(t, t0 + 2.4, 0.4)
    if q > 0:
        rrect(ctx, 400, 1300, 280, 150, 20); P(ctx, '#ffffff', q); ctx.fill_preserve(); stroke(ctx, '#5a4a2a', 4, q)
        text(ctx, 'ചെറു പ്രാണികൾ', 540, 1395, 40, '#3a2a10')
    P(ctx, '#3a2408', 0.18); ctx.rectangle(0, 330, W, 1200); ctx.fill()
    label(ctx, 540, 580, 'ജനിച്ചതും വളർന്നതും ഇവിടെ', prog(t, t0 + 0.2, 0.3), bg='#8a5208', size=40, fg='#fff2c8')

def ant(ctx, x, y, s, t, ph=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(3):
        for sd in (-1, 1):
            ctx.move_to(-14 + k*14, 0); ctx.line_to(-18 + k*14 + 4*math.sin(t*12 + ph + k), sd*18); stroke(ctx, '#2a0a06', 3)
    for (cx, r) in ((-20, 10), (0, 8), (18, 9)): ell(ctx, cx, 0, r*1.2, r); P(ctx, '#b0281a'); ctx.fill_preserve(); stroke(ctx, '#2a0a06', 2)
    ctx.restore()

def reason_card(ctx, t, t0):
    """wild: ant -> frog = poison ; zoo: flies -> frog = no poison"""
    ctx.set_source(lg(330, 1530, '#1a1440', '#0a0820')); ctx.paint()
    for i, (x, title, ok) in enumerate(((280, 'കാട്ടിൽ', False), (800, 'മൃഗശാലയിൽ', True))):
        p = prog(t, t0 + 0.4 + i*2.2, 0.35)
        if p <= 0: continue
        ctx.save(); ctx.translate(x, 900); sc = back(p); ctx.scale(sc, sc)
        rrect(ctx, -230, -330, 460, 620, 30); P(ctx, '#ffffff'); ctx.fill_preserve(); stroke(ctx, '#e8283c' if not ok else '#1f8a44', 10)
        rrect(ctx, -200, -240, 400, 330, 20)
        ctx.set_source(lg(-240, 90, '#2a7a3a' if not ok else '#bfe8d0', '#0c3a1a' if not ok else '#6aa88a')); ctx.fill()
        if not ok:
            for k in range(4): ant(ctx, -150 + k*40 + 10*math.sin(t*2 + k), -170 + k*18, 0.9, t, k)
            for k in range(3): leaf(ctx, -190 + k*120, 70, 0.5, -0.3)
        else:
            for k in range(7):
                fx = -120 + (k*53) % 220 + 20*math.sin(t*4 + k); fy = -190 + (k*37) % 90 + 12*math.cos(t*5 + k)
                ell(ctx, fx, fy, 6, 4); P(ctx, '#3a3a2a'); ctx.fill(); ell(ctx, fx - 4, fy - 5, 5, 3); P(ctx, '#ffffff', 0.7); ctx.fill()
        frog(ctx, 40, 70, 0.9, t, 'gold' if not ok else 'blue', i*1.0)
        ctx.restore()
        otext(ctx, title, x, 1050, 48, '#111111' if False else '#ffffff')
        sub = 'ഉറുമ്പ് തിന്നും' if not ok else 'ഉറുമ്പില്ല'
        label(ctx, x, 1130, sub, prog(t, t0 + 0.9 + i*2.2, 0.3), bg='#141826', size=36, fg='#ffd23f')
        lab = 'വിഷം ഉണ്ട്' if not ok else 'വിഷം ഇല്ല'
        label(ctx, x, 1250, lab, prog(t, t0 + 1.4 + i*2.2, 0.3), bg='#e8283c' if not ok else '#1f8a44', size=46)
    label(ctx, 540, 450, 'വിഷം എവിടെ നിന്ന്?', prog(t, t0 + 0.1, 0.3), bg='#141826', size=46, fg='#ffd23f')

def nopoison_scene(ctx, t, t0):
    room_frogs(ctx, t, lit=True, sign=0)
    P(ctx, '#000000', 0.3); ctx.rectangle(0, 330, W, 1200); ctx.fill()
    card(ctx, 540, 700, '1000 / 1000 വിഷമില്ല', True, prog(t, t0 + 0.4, 0.35))
    label(ctx, 540, 1430, 'തൊട്ടാലും ഒന്നുമില്ല', prog(t, t0 + 2.2, 0.3), bg='#1f8a44', size=48)
    frame(ctx, 3)

def walk_scene(ctx, t, t0, t1):
    room_frogs(ctx, t, lit=True, exit_glow=prog(t, t0 + 0.2, 0.4), hop=True, sign=0)
    f = sprog(t, t0 + 0.2, max(1.0, t1 - t0 - 0.4))
    x = lerp(160, 940, f)
    arjun(ctx, x, 1250, 0.5, t, expr='smile', arm_l='down', arm_r='down', walk=1.0 if f < 0.98 else 0.0, face=1)
    frog(ctx, 600, 1480, 1.1, t, 'blue', 0.3, hop=max(0.0, math.sin(t*2.5))**6)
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
        elif sc == 'cobras':
            room_cobras(ctx, t); frame(ctx, 1)
            label(ctx, 540, 1430, '100 രാജവെമ്പാലകൾ', prog(t, t0 + 1.0, 0.3), size=44)
        elif sc == 'flood':
            room_flood(ctx, t, level=0.15 + 0.6*sprog(t, t0, t1 - t0 + 0.3)); frame(ctx, 2)
            label(ctx, 540, 600, '10 സെക്കൻഡ്', prog(t, t0 + 1.0, 0.3), bg='#141826', size=44, fg='#ffd23f')
        elif sc == 'frogs':
            room_frogs(ctx, t); frame(ctx, 3)
            label(ctx, 540, 1430, '1000 വിഷത്തവളകൾ', prog(t, t0 + 0.8, 0.3), size=44)
        elif sc == 'poison':
            poison_card(ctx, t, t0); frame(ctx, 3)
        elif sc == 'zoo':
            zoo_flashback(ctx, t, t0); frame(ctx, 3)
        elif sc == 'question':
            corridor(ctx, t, icons=['പാമ്പ്', 'വെള്ളം', 'തവള'])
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
        elif sc == 'nopoison':
            nopoison_scene(ctx, t, t0)
        elif sc == 'walk':
            walk_scene(ctx, t, t0, t1)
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
        if b['sc'] in ('cobras', 'frogs', 'zoo', 'nopoison', 'poison'): sfx.append((b['t0'] + 0.5, 'pop', 0.6))
        if b['sc'] == 'reason':
            sfx.append((b['t0'] + 1.4, 'wrong', 0.3)); sfx.append((b['t0'] + 3.6, 'right', 0.4))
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
            surf.write_to_png(f'{OUT}/fr{k:02d}.png')
    elif 'render' in sys.argv:
        aud = f'{OUT}/{NAME}.wav'; T.build_mix(aud, tl, sfx_list(tl), total, bed_fn=V.bed)
        wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
        print('DONE', f'{OUT}/{NAME}.mp4')
