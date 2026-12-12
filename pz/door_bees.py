"""9:16 WHICH DOOR Short (Kandupidi, 12 Dec 2026, run C): Detective Arjun must pick 1 of 3 doors.
1 a pool of 20 hungry crocodiles, 2 a room that locks and floods to the ceiling in 10 s,
3 a room of 1000 honeybees - but YESTERDAY all 1000 of them stung a bear.
SAFE = door 3: a worker honeybee's sting is barbed; in a mammal's skin it stays stuck, is torn out of the bee and
the bee dies.  So all 1000 bees died yesterday.  (Checked: PBS NewsHour, UC ANR Bug Squad, Live Science.)
ALL on-screen text Malayalam (mlpatch + mltext).  Reuses door_vulture.py (corridor, doors, frame, labels, cards, bed)
and door_mosquito.py (room_flood).  New: honeybee bee() (flying / dead on its back), honeycomb comb(), bear(),
room_bees(mode), yesterday flashback, barbed sting diagram sting_diag(), Malayalam caption + comment box.
python3 door_bees.py stills | render"""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/tryit'); sys.path.insert(0, '/home/claude/detective'); sys.path.insert(0, '/home/claude/ml')
import mlpatch                       # FIRST: Malayalam-safe wd.text / text_w
import mltext
import tryit_short as T
OUTL = '#100c1e'
def otext(ctx, s, x, y, size, col, lw=12, align='c', alpha=1.0, font=None):
    return mlpatch.text(ctx, s, x, y, size, col, align=align, alpha=alpha, stroke=OUTL, sw=max(4, lw*0.6))
T.otext = otext
import door_vulture as V
V.otext = otext
from door_vulture import *   # noqa
import door_mosquito as MQ
from door_mosquito import room_flood
import numpy as np
import wd
NAME = 'KP_Which_Door_Is_Safe_Honeybees_Mini'

# ------------------------------------------------------------------ the riddle (checked before rendering)
DOORS = {1: ('20 hungry crocodiles in a pool you must cross', True, 'eaten'),
         2: ('door locks, room floods to the ceiling in 10 s', True, 'drowns'),
         3: ('1000 honeybees that ALL stung a bear yesterday', False,
             'a honeybee sting is barbed: stuck in mammal skin, torn out, the bee dies -> all 1000 died yesterday')}
def verify():
    safe = [k for k, (n, kills, why) in DOORS.items() if not kills]
    assert safe == [3], safe
    print('SAFE DOOR:', safe, DOORS[3][2]); return 3

BEATS = [
 dict(id='h1', sc='hook', ml='ഏതു വാതിലാണ് സുരക്ഷിതം? തൊണ്ണൂറ്റൊൻപതു ശതമാനം പേരും തെറ്റിക്കും!', cap='ഏത് വാതിലാണ് *സുരക്ഷിതം?* *99%* പേരും തെറ്റിക്കും!'),
 dict(id='i1', sc='trap', ml='ഡിറ്റക്ടീവ് അർജുൻ ഒരു പഴയ ബംഗ്ലാവിൽ കുടുങ്ങി. ഒരു വാതിൽ മാത്രം തുറക്കാം.', cap='അർജുൻ *കുടുങ്ങി!* ഒരു വാതിൽ മാത്രം *തുറക്കാം!*'),
 dict(id='d1', sc='crocs', ml='ഒന്ന്. നല്ല വിശപ്പുള്ള, ഇരുപതു മുതലകളുടെ കുളം!', cap='വാതിൽ 1: വിശന്ന *20 മുതലകൾ!*'),
 dict(id='d2', sc='flood', ml='രണ്ട്. വാതിൽ പൂട്ടും, പത്തു സെക്കൻഡിൽ മുറി നിറയെ വെള്ളം!', cap='വാതിൽ 2: *10 സെക്കൻഡിൽ* മുറി നിറയെ *വെള്ളം!*'),
 dict(id='d3', sc='bees', ml='മൂന്ന്. ആയിരം തേനീച്ചകളുടെ മുറി!', cap='വാതിൽ 3: *1000 തേനീച്ചകൾ!*'),
 dict(id='d3b', sc='bear', ml='ഇന്നലെ ഒരു കരടി അതിൽ കയറി. ആയിരം തേനീച്ചകളും, ആ കരടിയെ കുത്തി!', cap='ഇന്നലെ എല്ലാം ഒരു *കരടിയെ* കുത്തി!'),
 dict(id='q', sc='question', pre=0.3, ml='ഏതു വാതിൽ തുറക്കണം? അഞ്ചു സെക്കൻഡ്!', cap='ഏത് വാതിൽ തുറക്കണം? *5 സെക്കൻഡ്!*', think=True),
 dict(id='a1', sc='answer', ml='ഉത്തരം, മൂന്നാം വാതിൽ!', cap='ഉത്തരം: *വാതിൽ 3!*'),
 dict(id='a2', sc='sting', ml='തേനീച്ചയുടെ മുള്ളിൽ കൊളുത്തുകളുണ്ട്. കുത്തിയാൽ, അത് തൊലിയിൽ കുടുങ്ങും.', cap='മുള്ളിൽ *കൊളുത്തുകൾ!* അത് *തൊലിയിൽ* കുടുങ്ങും'),
 dict(id='a3', sc='dead', ml='മുള്ള് പറിഞ്ഞുപോയാൽ തേനീച്ച ചാകും. അതുകൊണ്ട് എല്ലാം ഇന്നലെത്തന്നെ ചത്തു!', cap='മുള്ള് പോയാൽ തേനീച്ച *ചാകും!* എല്ലാം *ചത്തു!*'),
 dict(id='w', sc='walk', ml='അർജുൻ സുരക്ഷിതനായി പുറത്തിറങ്ങി!', cap='അർജുൻ *സുരക്ഷിതൻ!*'),
 dict(id='e1', sc='end', ml='നിങ്ങൾ ശരിയാക്കിയോ? കമന്റിൽ പറയൂ!', cap='നിങ്ങൾ *ശരിയാക്കിയോ?* കമന്റിൽ പറയൂ!'),
 dict(id='e2', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', cap='കൂടുതൽ *രഹസ്യങ്ങൾക്ക്* ഫോളോ ചെയ്യൂ!', post=1.0),
]

# ------------------------------------------------------------------ Malayalam caption (chunks of 1-3 words, *yellow*)
def caption(ctx, s, t, t0, t1, y=230, size=80, maxw=980):
    if not s: return
    f, lines = mltext.layout(s, size, maxw, 2)
    words = []
    for li, ln in enumerate(lines):
        for w_ in ln.split(' '): words.append((li, w_))
    n = len(words); chunks = []; i = 0
    while i < n:
        k = 3 if len(words[i][1].replace('*', '')) < 6 else 2
        chunks.append(list(range(i, min(n, i + k)))); i += k
    dur = max(0.5, (t1 - t0)*0.85); shown = 0
    for ci, ch in enumerate(chunks):
        if t >= t0 + dur*ci/len(chunks) - 0.05: shown = ch[-1] + 1
    if shown == 0: return
    sz = f.size; lh = sz*1.22
    y0 = y - (len(lines) - 1)*lh/2
    # highlight state carried across lines
    for li, ln in enumerate(lines):
        idx = [j for j, (l2, _) in enumerate(words) if l2 == li]
        vis = [words[j][1] for j in idx if j < shown]
        if not vis: continue
        full = ln.replace('*', ''); fw = f.getlength(full, language='ml')
        part = ' '.join(vis)
        if part.count('*') % 2: part += '*'
        mltext.draw(ctx, part, W/2 - fw/2, y0 + li*lh, sz, color=(1, 1, 1), stroke=(0.03, 0.04, 0.1), hi=(1, 0.84, 0.25),
                    anchor='left', max_w=None, stroke_w=max(5, sz*0.11))

# ------------------------------------------------------------------ honeybee
def bee(ctx, x, y, s, ang, t, ph, dead=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    OC = '#1a1006'
    if dead:
        for k in range(3):   # legs up in the air
            for sd in (-1, 1):
                ctx.move_to(-4 + k*7, -6); ctx.line_to(-8 + k*9 + sd*3, -20); ctx.line_to(-4 + k*10 + sd*5, -26); stroke(ctx, OC, 1.8)
        for sd in (-1, 1):
            ell(ctx, -6 + sd*2, 7, 13, 5); P(ctx, '#e8f4ff', 0.45); ctx.fill()
    else:
        fl = 0.5 + 0.5*math.sin(t*65 + ph)
        for sd in (-1, 1):
            ell(ctx, -2, sd*(12 + 5*fl), 14, 8); P(ctx, '#f4fbff', 0.6); ctx.fill_preserve(); stroke(ctx, '#9ab0c0', 1, 0.6)
    ell(ctx, -12, 0, 17, 11); ctx.set_source(lg(-11, 11, '#ffd25a', '#d08a10', 0, 0)); ctx.fill()
    P(ctx, '#3a2008')
    for k in (-24, -15, -6): ctx.rectangle(k, -10, 4.5, 20); ctx.fill()
    ell(ctx, -12, 0, 17, 11); stroke(ctx, OC, 1.6)
    ell(ctx, 6, 0, 9, 8); P(ctx, '#8a5a1a'); ctx.fill()            # fuzzy thorax
    for k in range(8):
        a = k*math.pi/4; ctx.move_to(6 + 8*math.cos(a), 8*math.sin(a)); ctx.line_to(6 + 11*math.cos(a), 11*math.sin(a)); stroke(ctx, '#c89a4a', 1.2)
    ctx.arc(16, 0, 6.5, 0, 2*math.pi); P(ctx, '#2a1808'); ctx.fill()
    if dead:
        for ey in (-2.5, 2.5):
            ctx.move_to(17, ey - 1.5); ctx.line_to(20, ey + 1.5); ctx.move_to(20, ey - 1.5); ctx.line_to(17, ey + 1.5); stroke(ctx, '#ffffff', 1)
    for sd in (-1, 1):
        ctx.move_to(19, sd*3); ctx.curve_to(26, sd*6, 28, sd*10, 30, sd*14); stroke(ctx, OC, 1.4)
    if not dead:
        ctx.move_to(-29, 0); ctx.line_to(-36, 0); stroke(ctx, OC, 2)   # sting still there
    ctx.restore()

def comb(ctx, x, y, s, glowa=0.0):
    """hanging honeycomb slab with hexagon cells"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-150, -170); ctx.curve_to(-170, 40, -90, 190, 0, 210); ctx.curve_to(90, 190, 170, 40, 150, -170); ctx.close_path()
    ctx.set_source(lg(-170, 210, '#f0b440', '#a8680e')); ctx.fill_preserve(); stroke(ctx, '#5a3608', 6)
    ctx.save(); ctx.move_to(-150, -170); ctx.curve_to(-170, 40, -90, 190, 0, 210); ctx.curve_to(90, 190, 170, 40, 150, -170); ctx.close_path(); ctx.clip()
    r = 16
    for row in range(-12, 14):
        for col in range(-7, 8):
            cx = col*r*1.75 + (r*0.87 if row % 2 else 0); cy = row*r*1.5
            ctx.move_to(cx + r, cy)
            for k in range(1, 7): ctx.line_to(cx + r*math.cos(k*math.pi/3), cy + r*math.sin(k*math.pi/3))
            ctx.close_path(); P(ctx, '#ffd86a' if (row*7 + col*3) % 5 else '#ffe9a0', 0.9); ctx.fill_preserve(); stroke(ctx, '#8a5208', 2.5)
    ctx.restore()
    ctx.rectangle(-170, -200, 340, 34); P(ctx, '#4a2e14'); ctx.fill_preserve(); stroke(ctx, '#1a1006', 4)   # wooden beam
    ctx.restore()
    if glowa > 0: glow(ctx, x, y, 320*s, '#ffc040', glowa)

def bear(ctx, x, y, s, t, run=1.0, face=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*face, s)
    OC = '#1a0e06'; fur = '#5a3618'; dark = '#3a220e'
    sw = math.sin(t*12)*run
    for k, (lx, ph) in enumerate(((-110, 0), (-70, math.pi), (60, math.pi), (100, 0))):   # legs
        a = 0.5*math.sin(t*12 + ph)*run
        ctx.save(); ctx.translate(lx, 20); ctx.rotate(a)
        rrect(ctx, -24, 0, 48, 110, 22); P(ctx, dark if k in (1, 2) else fur); ctx.fill_preserve(); stroke(ctx, OC, 4)
        ctx.restore()
    ell(ctx, 0, -10, 170, 95); ctx.set_source(lg(-100, 80, '#7a4a22', fur)); ctx.fill_preserve(); stroke(ctx, OC, 5)
    ctx.save(); ctx.translate(165, -60 + 5*sw)
    ctx.arc(0, 0, 66, 0, 2*math.pi); ctx.set_source(lg(-60, 60, '#7a4a22', fur)); ctx.fill_preserve(); stroke(ctx, OC, 5)
    for ex in (-38, 28): ctx.arc(ex, -56, 20, 0, 2*math.pi); fs(ctx, fur, 4, OC); ctx.arc(ex, -56, 9, 0, 2*math.pi); P(ctx, '#c08a5a'); ctx.fill()
    ell(ctx, 52, 14, 34, 24); fs(ctx, '#c8945a', 4, OC)
    ctx.arc(78, 8, 9, 0, 2*math.pi); P(ctx, '#111111'); ctx.fill()
    ctx.arc(14, -16, 9, 0, 2*math.pi); P(ctx, '#ffffff'); ctx.fill(); ctx.arc(17, -16, 5, 0, 2*math.pi); P(ctx, '#111111'); ctx.fill()
    ctx.move_to(40, 34); ctx.curve_to(52, 46, 68, 46, 78, 32); stroke(ctx, OC, 4)      # yelling mouth
    ctx.restore()
    ctx.restore()

FLOOR_BEES = [((k*151) % 980 + 50, 1150 + (k*89) % 330, (k*1.3) % 6.28, 0.9 + 0.5*((k*89) % 330)/330) for k in range(70)]
def room_bees(ctx, t, mode='dim', exit_glow=0.0):
    """mode 'dim' = closed-room look (bees just shapes), 'lit' = lights on, every bee dead on the floor"""
    lit = mode == 'lit'
    ctx.set_source(lg(330, 1530, '#5a3e1e' if lit else '#2a1c0c', '#1a1006' if lit else '#0a0704')); ctx.paint()
    stone_wall(ctx, 330, 1100, base='#6a4c2a' if lit else '#3a2a16', line='#3a2812' if lit else '#201608', bw=170, bh=80)
    ctx.rectangle(0, 1100, W, 440); ctx.set_source(lg(1100, 1530, '#8a6a3a' if lit else '#3a2a14', '#3a2a14' if lit else '#140e06')); ctx.fill()
    for (cx, cy, s) in ((240, 620, 0.8), (560, 580, 1.0), (860, 640, 0.75)): comb(ctx, cx, cy, s, 0.10 if not lit else 0.0)
    if lit:
        for x in (300, 780):
            rrect(ctx, x - 120, 350, 240, 20, 10); P(ctx, '#fff8e0'); ctx.fill(); glow(ctx, x, 370, 300, '#fff2c0', 0.35)
    else:
        glow(ctx, 540, 900, 600, '#ffb030', 0.10)
    if exit_glow > 0:
        ctx.rectangle(880, 880, 150, 230); P(ctx, '#bff5c8'); ctx.fill(); glow(ctx, 955, 1000, 280, '#5fe08a', 0.45*exit_glow)
        label(ctx, 955, 840, 'പുറത്തേക്ക്', exit_glow, bg='#1f8a44', size=32)
    for k, (x, y, a, s) in enumerate(FLOOR_BEES):
        if lit: bee(ctx, x, y, s*1.15, a, t, k, dead=True)
        else:
            ell(ctx, x, y, 16*s, 9*s); P(ctx, '#c08a20', 0.35); ctx.fill()
    if not lit:   # dark doorway shapes: you can't see what the bees are doing
        P(ctx, '#000000', 0.25); ctx.rectangle(0, 330, W, 1200); ctx.fill()

def flashback(ctx, t, t0):
    """'yesterday': a bear crashes in, the whole swarm stings it"""
    ctx.set_source(lg(330, 1530, '#7a5a30', '#3a2810')); ctx.paint()
    stone_wall(ctx, 330, 1100, base='#8a6a40', line='#5a4020', bw=170, bh=80)
    ctx.rectangle(0, 1100, W, 440); ctx.set_source(lg(1100, 1530, '#a8844a', '#5a4020')); ctx.fill()
    for (cx, cy, s) in ((240, 620, 0.8), (560, 580, 1.0), (860, 640, 0.75)): comb(ctx, cx, cy, s)
    bx = lerp(-250, 470, sprog(t, t0, 1.6)) + 20*math.sin(t*5)
    rng = np.random.default_rng(4)
    sw = []
    for k in range(110):
        r = rng.uniform(170, 380); sp = rng.uniform(2, 5)*(1 if k % 2 else -1); a = t*sp + k
        sw.append((bx + 80 + r*math.cos(a), 1120 + 0.55*r*math.sin(a*1.2), rng.uniform(1.0, 1.5), a + math.pi/2*(1 if sp > 0 else -1), k))
    for (x, y, s_, a, k) in sw[:55]: bee(ctx, x, y, s_, a, t, k)
    bear(ctx, bx, 1260, 1.15, t, run=1.0)
    for (x, y, s_, a, k) in sw[55:]: bee(ctx, x, y, s_, a, t, k)
    P(ctx, '#3a2408', 0.25); ctx.rectangle(0, 330, W, 1200); ctx.fill()    # sepia tint = past
    label(ctx, 540, 450, 'ഇന്നലെ', prog(t, t0 + 0.2, 0.3), bg='#8a5208', size=48, fg='#fff2c8')
    label(ctx, 540, 1440, '1000 കുത്തുകൾ!', prog(t, t0 + 2.4, 0.3), size=44)

def sting_diag(ctx, t, t0):
    """bear skin with fur; a sting with barbs stays stuck while the bee flies off without it"""
    ctx.set_source(lg(330, 1530, '#1a1440', '#0a0820')); ctx.paint()
    sy = 1050
    ctx.rectangle(0, sy, W, 480); ctx.set_source(lg(sy, 1530, '#e8a890', '#a8604a')); ctx.fill()
    P(ctx, '#3a220e')
    for k in range(60):   # fur on top of the skin
        x = k*18 + 6; ctx.move_to(x, sy); ctx.curve_to(x + 6, sy - 40, x + 14, sy - 70, x + 4 + 10*math.sin(k), sy - 100 - (k % 3)*14)
        ctx.set_line_width(5); ctx.stroke()
    otext(ctx, 'കരടിയുടെ തൊലി', 540, 1460, 46, '#ffffff')
    # sting (lancet with barbs), drawn large
    pull = sprog(t, t0 + 2.6, 1.6)
    sx = 540
    ctx.save(); ctx.translate(sx, sy)
    ctx.move_to(-10, -120); ctx.line_to(10, -120); ctx.line_to(0, 200); ctx.close_path(); P(ctx, '#2a1808'); ctx.fill()
    for k in range(6):   # barbs pointing back up
        yy = 20 + k*30
        for sd in (-1, 1):
            w_ = 10*(1 - (yy)/220) + 4
            ctx.move_to(sd*w_*0.5, yy); ctx.line_to(sd*(w_ + 14), yy - 22); ctx.line_to(sd*w_*0.4, yy - 10); ctx.close_path(); P(ctx, '#2a1808'); ctx.fill()
    ell(ctx, 0, -150, 34, 30); P(ctx, '#e8d070', 0.9); ctx.fill_preserve(); stroke(ctx, '#5a4008', 3)   # venom sac (pulses)
    ell(ctx, 0, -150, 34*(1 + 0.06*math.sin(t*12)), 30*(1 + 0.06*math.sin(t*12))); stroke(ctx, '#ffffff', 2, 0.5)
    ctx.restore()
    # the bee: attached, then pulls up and away (without the sting)
    bxp, byp = sx + 20 + 260*pull, sy - 260 - 330*pull
    bee(ctx, bxp, byp, 5.2, -math.pi/2 + 0.9*pull, t, 0, dead=False)
    if pull > 0.15:
        ell(ctx, bxp - 20*math.cos(0.9*pull), byp + 150, 18, 18); P(ctx, '#c0302a', 0.6*pull); ctx.fill()
    label(ctx, 820, 1250, 'കൊളുത്തുകൾ', prog(t, t0 + 0.8, 0.3), bg='#141826', size=40, fg='#ffd23f')
    if prog(t, t0 + 0.8, 0.3) > 0:
        ctx.move_to(700, 1240); ctx.line_to(575, 1160); stroke(ctx, '#ffd23f', 6, prog(t, t0 + 0.8, 0.3)); ctx.set_dash([])
    label(ctx, 260, 760, 'മുള്ള് കുടുങ്ങി!', prog(t, t0 + 3.2, 0.3), bg='#e8283c', size=42)

def dead_card(ctx, t, t0):
    room_bees(ctx, t, 'lit')
    P(ctx, '#000000', 0.55); ctx.rectangle(0, 330, W, 1200); ctx.fill()
    # big dead bee + "1 sting only"
    p = prog(t, t0 + 0.2, 0.4)
    if p > 0:
        ctx.save(); ctx.translate(540, 820); s = back(p); ctx.scale(s, s)
        bee(ctx, 0, 0, 7.0, 0.15, t, 0, dead=True); ctx.restore()
    label(ctx, 540, 560, 'ഒരു തവണ മാത്രം കുത്താം', prog(t, t0 + 0.6, 0.3), bg='#141826', size=42, fg='#ffd23f')
    card(ctx, 540, 1180, '1000 / 1000 ചത്തു', True, prog(t, t0 + 2.6, 0.35))
    frame(ctx, 3)

# ------------------------------------------------------------------ end card (Malayalam comment box)
def comment_box(ctx, y, stages, t, t0):
    rrect(ctx, 80, y + 10, 920, 250, 30); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    rrect(ctx, 70, y, 940, 250, 30); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ctx.arc(150, y + 75, 40, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffb52a')); ctx.fill()
    text(ctx, 'ഒരു കമന്റ് ചേർക്കൂ...', 215, y + 90, 38, '#9a9a9a', align='l')
    n = int(clamp((t - t0 - 0.3)/1.4)*len(stages)); word = stages[n - 1] if n else ''
    if word: text(ctx, word, 215, y + 195, 64, '#2b2622', align='l')
    if (t*2) % 1 < 0.6:
        ctx.rectangle(215 + (text_w(ctx, word, 64) + 8 if word else 0), y + 135, 7, 70); ctx.set_source_rgba(*hexc('#ff4a3c')); ctx.fill()

def end_card(ctx, t, t0, follow_t0=None):
    ctx.set_source(lg(0, H, '#1a1440', '#07060e')); ctx.paint()
    glow(ctx, 540, 760, 600, '#5fe08a', 0.12)
    for i in range(3):
        x = 220 + i*320; y0 = 520
        rrect(ctx, x - 90, y0, 180, 250, 10); P(ctx, '#2fbf5a' if i == 2 else '#7a4a2a'); ctx.fill_preserve(); stroke(ctx, '#111111', 5)
        cnum(ctx, x, y0 - 60, i + 1, r=36)
        if i < 2: bigx(ctx, x, y0 + 125, 1.0, r=46)
        else: tick_mark(ctx, x, y0 + 125, 1.0, r=52)
    comment_box(ctx, 860, ['വാ', 'വാതിൽ', 'വാതിൽ 3!'], t, t0)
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
        elif sc == 'crocs':
            room_crocs(ctx, t); frame(ctx, 1)
            label(ctx, 540, 600, 'കുളം കടന്നാലേ പുറത്തെത്തൂ', prog(t, t0 + 1.4, 0.3), bg='#141826', size=36, fg='#ffd23f')
            label(ctx, 540, 1430, 'വിശന്ന 20 മുതലകൾ', prog(t, t0 + 0.5, 0.3), size=44)
        elif sc == 'flood':
            room_flood(ctx, t, level=0.15 + 0.55*sprog(t, t0, t1 - t0 + 0.3)); frame(ctx, 2)
            label(ctx, 540, 600, 'വാതിൽ പൂട്ടും', prog(t, t0 + 0.6, 0.3), bg='#141826', size=40, fg='#ffd23f')
            label(ctx, 540, 1430, '10 സെക്കൻഡിൽ നിറയും', prog(t, t0 + 1.6, 0.3), size=44)
        elif sc == 'bees':
            room_bees(ctx, t, 'dim'); frame(ctx, 3)
            label(ctx, 540, 1430, '1000 തേനീച്ചകൾ', prog(t, t0 + 0.4, 0.3), size=46)
        elif sc == 'bear':
            flashback(ctx, t, t0); frame(ctx, 3)
        elif sc == 'question':
            corridor(ctx, t, icons=['മുതല', 'വെള്ളം', 'തേനീച്ച'])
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
        elif sc == 'sting':
            sting_diag(ctx, t, t0); frame(ctx, 3)
        elif sc == 'dead':
            dead_card(ctx, t, t0)
        elif sc == 'walk':
            room_bees(ctx, t, 'lit', exit_glow=prog(t, t0 + 0.2, 0.4))
            wx = lerp(120, 950, sprog(t, t0 + 0.3, max(1.0, t1 - t0 - 0.2)))
            arjun(ctx, wx, 1500, 0.5, t, expr='smile', arm_l='down', arm_r='down', face=1, walk=1.0 if wx < 949 else 0.0)
            frame(ctx, 3)
            label(ctx, 540, 1440, 'സുരക്ഷിതം!', prog(t, t1 - 1.0, 0.3), bg='#1f8a44', size=56)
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
        if b['sc'] in ('crocs', 'flood', 'bees', 'bear', 'sting', 'dead'): sfx.append((b['t0'] + 0.5, 'pop', 0.6))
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
            surf.write_to_png(f'{OUT}/bz{k:02d}.png')
    elif 'render' in sys.argv:
        aud = f'{OUT}/{NAME}.wav'; T.build_mix(aud, tl, sfx_list(tl), total, bed_fn=V.bed)
        wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
        print('DONE', f'{OUT}/{NAME}.mp4')
