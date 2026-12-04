"""9:16 WHICH DOOR Short (Kandupidi, 4 Dec 2026): Detective Arjun must pick 1 of 3 doors.
1 a room that floods to the ceiling in 10 s and locks behind you, 2 a floor of 100 deadly scorpions,
3 a lab room with ONE MILLION mosquitoes - all MALE.  SAFE = door 3: only female mosquitoes bite (they need blood
for their eggs); males drink flower nectar (NEA Singapore releases male mosquitoes because they don't bite).
Reuses door_vulture.py (corridor, frame, labels, cards, end card 'DOOR 3!', bed).  python3 door_mosquito.py stills|render"""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/tryit'); sys.path.insert(0, '/home/claude/detective'); sys.path.insert(0, '/home/claude/ml')
import door_vulture as V
from door_vulture import *   # noqa
import numpy as np
NAME = 'KP_Which_Door_Is_Safe_Mosquitoes_Mini'

DOORS = {1: ('room floods to the ceiling in 10 s, door locks', True, 'drowns'),
         2: ('100 deadly scorpions on the floor', True, 'stings'),
         3: ('1 million mosquitoes, ALL MALE', False, 'only female mosquitoes bite; males drink nectar')}
def verify():
    safe = [k for k, (n, kills, why) in DOORS.items() if not kills]
    assert safe == [3], safe
    print('SAFE DOOR:', safe, DOORS[3][2]); return 3

BEATS = [
 dict(id='h1', sc='hook', ml='ഏതു വാതിലാണ് സുരക്ഷിതം? തൊണ്ണൂറ്റൊൻപതു ശതമാനം പേരും തെറ്റിക്കും!', en='Which door is *SAFE?* *99%* get it WRONG!'),
 dict(id='i1', sc='trap', ml='ഡിറ്റക്ടീവ് അർജുൻ ഒരു പഴയ കോട്ടയ്ക്കുള്ളിൽ കുടുങ്ങി. പുറത്തു കടക്കാൻ, ഒരു വാതിൽ മാത്രം തുറക്കാം.', en='Arjun is *TRAPPED* in an old fort. Only *ONE* door!'),
 dict(id='d1', sc='flood', ml='ഒന്ന്. അകത്തു കയറിയാൽ വാതിൽ പൂട്ടും. പത്തു സെക്കൻഡിൽ മുറി മുഴുവൻ വെള്ളം നിറയും!', en='Door 1: the room *FLOODS* to the ceiling in *10 SECONDS*'),
 dict(id='d2', sc='scorpions', ml='രണ്ട്. തറ നിറയെ, വിഷമുള്ള നൂറു തേളുകൾ!', en='Door 2: *100 DEADLY SCORPIONS* on the floor'),
 dict(id='d3', sc='mosquitoes', ml='മൂന്ന്. പത്തു ലക്ഷം കൊതുകുകൾ! പക്ഷേ, എല്ലാം ആൺ കൊതുകുകളാണ്.', en='Door 3: *1 MILLION MOSQUITOES,* all *MALE*'),
 dict(id='q', sc='question', pre=0.3, ml='ഏതു വാതിൽ തുറക്കണം? അഞ്ചു സെക്കൻഡ്!', en='Which door should he open? *5 SECONDS!*', think=True),
 dict(id='a1', sc='answer', ml='ഉത്തരം, മൂന്നാം വാതിൽ!', en='The answer is *DOOR 3!*'),
 dict(id='a2', sc='reason', ml='പെൺ കൊതുകുകൾ മാത്രമേ കടിക്കൂ. ആൺ കൊതുകുകൾ, പൂക്കളിലെ തേൻ മാത്രമേ കുടിക്കൂ.', en='Only *FEMALES* bite. Males drink *NECTAR!*'),
 dict(id='a3', sc='walk', ml='അതുകൊണ്ട്, ഒരു കടി പോലും കൊള്ളാതെ അർജുൻ പുറത്തിറങ്ങി!', en='Not a single *BITE!* Arjun walks out *SAFE!*'),
 dict(id='e1', sc='end', ml='നിങ്ങൾ ശരിയാക്കിയോ? കമന്റിൽ പറയൂ!', en='Did you get it *RIGHT?* Comment below!'),
 dict(id='e2', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', en='Follow for more *MYSTERIES!*', post=1.0),
]

# ------------------------------------------------------------------ door 1: flooding room
def room_flood(ctx, t, level=0.3):
    ctx.set_source(lg(330, 1530, '#1c2a36', '#0a1018')); ctx.paint()
    stone_wall(ctx, 330, 1530, base='#33424e', line='#1e2a34', bw=170, bh=80)
    glow(ctx, 540, 600, 600, '#7ac8ff', 0.12)
    # pipes gushing from the walls
    for (x, y, d) in ((60, 520, 1), (1020, 600, -1), (60, 820, 1)):
        ctx.rectangle(x - (0 if d > 0 else 70), y - 30, 70, 60); ctx.set_source(lg(y - 30, y + 30, '#9aa4ae', '#4a525a')); ctx.fill_preserve(); stroke(ctx, '#1a1e22', 4)
        for k in range(10):
            ph = (t*2.2 + k*0.1) % 1
            px = x + d*(70 + 260*ph); py = y + 900*ph*ph
            ell(ctx, px, py, 26 - 10*ph, 14); P(ctx, '#bfe6ff', 0.75*(1 - ph*0.5)); ctx.fill()
    # locked door behind (top centre)
    rrect(ctx, 440, 380, 200, 120, 14); P(ctx, '#5a3a22'); ctx.fill_preserve(); stroke(ctx, '#140c08', 5)
    ctx.arc(540, 450, 24, 0, 2*math.pi); fs(ctx, '#e0b040', 4)
    rrect(ctx, 528, 446, 24, 30, 4); P(ctx, '#140c08'); ctx.fill()
    # water
    wy = 1530 - level*1200
    ctx.move_to(0, wy)
    for x in range(0, W + 20, 20): ctx.line_to(x, wy + 14*math.sin(x/60 + t*4) + 8*math.sin(x/23 - t*6))
    ctx.line_to(W, 1540); ctx.line_to(0, 1540); ctx.close_path()
    ctx.set_source(lg(wy, 1530, '#3aa0d8', '#0a3a6a')); ctx.fill()
    P(ctx, '#ffffff', 0.5); ctx.set_line_width(5)
    ctx.move_to(0, wy)
    for x in range(0, W + 20, 20): ctx.line_to(x, wy + 14*math.sin(x/60 + t*4) + 8*math.sin(x/23 - t*6))
    ctx.stroke()
    for k in range(12):
        ph = (t*0.7 + k*0.19) % 1
        ctx.arc((k*97) % 1000 + 40, 1500 - (1500 - wy)*ph, 6 + k % 4, 0, 2*math.pi); stroke(ctx, '#ffffff', 2, 0.5*(1 - ph))

# ------------------------------------------------------------------ door 2: scorpions
def scorpion(ctx, x, y, s, t, ang=0.0, ph=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    OC = '#0e0a04'; body = '#2a2418'; hi = '#6a5a34'
    wig = math.sin(t*8 + ph)
    for sd in (-1, 1):   # 4 legs each side
        for k in range(4):
            bx = -20 + k*16
            ctx.move_to(bx, sd*14); ctx.line_to(bx - 10 + 4*wig*sd, sd*44); ctx.line_to(bx - 22 + 4*wig*sd, sd*58); stroke(ctx, OC, 5)
        # pincers
        ctx.move_to(30, sd*12); ctx.line_to(62, sd*40); ctx.line_to(92, sd*34); stroke(ctx, OC, 9)
        ctx.save(); ctx.translate(104, sd*32); ctx.rotate(sd*(0.2 + 0.15*wig))
        ell(ctx, 0, 0, 22, 12); fs(ctx, body, 3, OC)
        ctx.move_to(14, -sd*4); ctx.line_to(36, -sd*10); ctx.line_to(14, sd*6); P(ctx, OC); ctx.fill()
        ctx.restore()
    # body segments
    for k in range(5):
        ell(ctx, 20 - k*16, 0, 16, 18 - k); ctx.set_source(lg(-18, 18, hi, body, 0, 0)); ctx.fill_preserve(); stroke(ctx, OC, 3)
    ell(ctx, 36, 0, 16, 14); fs(ctx, body, 3, OC)
    # tail curling up over the back
    pts = [(-60 - 14*k, 0) for k in range(3)] + [(-100, -20), (-96, -48), (-70, -66), (-40, -62)]
    for k, (px, py) in enumerate(pts):
        ell(ctx, px, py + 2*wig*(k/7), 11 - k*0.6, 9 - k*0.5); fs(ctx, body, 3, OC)
    sx, sy = pts[-1]
    ctx.move_to(sx + 8, sy); ctx.curve_to(sx + 26, sy - 2, sx + 30, sy + 14, sx + 22, sy + 24); ctx.line_to(sx + 6, sy + 8); ctx.close_path(); fs(ctx, '#c0302a', 2, OC)
    for ex in (-5, 5): ctx.arc(40, ex, 2.5, 0, 2*math.pi); P(ctx, '#ff5a3a'); ctx.fill()
    ctx.restore()

SC = [(x, y, s, a) for (x, y, s, a) in
      [((k*233) % 960 + 60, 1100 + (k*131) % 400, 0.55 + 0.35*((k*131) % 400)/400, (k*1.7) % 6.28) for k in range(18)]]
def room_scorpions(ctx, t):
    ctx.set_source(lg(330, 1530, '#2e2a1a', '#0c0a06')); ctx.paint()
    stone_wall(ctx, 330, 1040, base='#4a4230', line='#2e2818', bw=170, bh=80)
    ctx.rectangle(0, 1040, W, 500); ctx.set_source(lg(1040, 1530, '#8a7448', '#3a2e18')); ctx.fill()
    rng = np.random.default_rng(5)
    for k in range(160):   # sand grains
        ctx.arc(rng.uniform(0, W), rng.uniform(1050, 1530), rng.uniform(1.5, 3.5), 0, 2*math.pi); P(ctx, '#c8b080', 0.35); ctx.fill()
    glow(ctx, 540, 1250, 620, '#b8ff6a', 0.10 + 0.03*math.sin(t*3))
    for k, (x, y, s, a) in enumerate(SC):
        dx = 18*math.sin(t*0.9 + k); scorpion(ctx, x + dx, y, s, t, a, k)
    for k, (x, y, s) in enumerate(((240, 760, 0.7), (820, 690, 0.6))):   # some on the walls
        scorpion(ctx, x, y + 10*math.sin(t + k), s, t, -1.2 + k*2.2, k*2)

# ------------------------------------------------------------------ door 3: mosquito lab (all male)
def mosquito(ctx, x, y, s, ang, t, ph, male=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    OC = '#141414'
    fl = 0.5 + 0.5*math.sin(t*70 + ph)
    for sd in (-1, 1):
        ell(ctx, -4, sd*(12 + 5*fl), 18, 6); P(ctx, '#e8f4ff', 0.5); ctx.fill()
        for k in range(3):   # long thin legs
            ctx.move_to(-2 + k*5, sd*4); ctx.line_to(-14 + k*14, sd*26); ctx.line_to(-30 + k*22, sd*36); stroke(ctx, OC, 1.6)
    ell(ctx, -18, 0, 20, 5); P(ctx, '#4a4038'); ctx.fill()           # abdomen
    P(ctx, '#e8e0d0', 0.8)
    for k in range(4): ctx.rectangle(-32 + k*8, -5, 2.5, 10); ctx.fill()
    ell(ctx, 4, 0, 8, 6); P(ctx, '#3a3028'); ctx.fill()                # thorax
    ctx.arc(14, 0, 5, 0, 2*math.pi); P(ctx, '#2a2420'); ctx.fill()     # head
    ctx.move_to(18, 0); ctx.line_to(36, 0); stroke(ctx, OC, 1.8)       # proboscis
    if male:   # bushy feathery antennae = male
        for sd in (-1, 1):
            ctx.move_to(17, sd*2); ctx.line_to(30, sd*11); stroke(ctx, OC, 1.5)
            for j in range(5):
                px, py = 19 + j*2.4, sd*(3 + j*1.8)
                ctx.move_to(px - 4, py - 4*sd); ctx.line_to(px + 4, py + 4*sd); stroke(ctx, OC, 0.9)
                ctx.move_to(px + 3, py - 5*sd); ctx.line_to(px - 3, py + 5*sd); stroke(ctx, OC, 0.9)
    ctx.restore()

def room_mosquitoes(ctx, t, exit_glow=0.0, sign=1.0):
    ctx.set_source(lg(330, 1530, '#cfe2e4', '#7a9aa0')); ctx.paint()
    P(ctx, '#ffffff', 0.35); ctx.set_line_width(2)   # lab tiles
    for x in range(40, W, 80): ctx.move_to(x, 330); ctx.line_to(x, 1180); ctx.stroke()
    for y in range(330, 1180, 80): ctx.move_to(0, y); ctx.line_to(W, y); ctx.stroke()
    ctx.rectangle(0, 1180, W, 360); ctx.set_source(lg(1180, 1530, '#9ab4b8', '#4a6064')); ctx.fill()
    # ceiling tube lights
    for x in (300, 780):
        rrect(ctx, x - 130, 360, 260, 22, 10); P(ctx, '#ffffff'); ctx.fill(); glow(ctx, x, 380, 260, '#ffffff', 0.35)
    # lab bench with flowers + sugar water (what males eat)
    rrect(ctx, 80, 1120, 420, 40, 8); ctx.set_source(lg(1120, 1160, '#e8eef0', '#9aa8ac')); ctx.fill_preserve(); stroke(ctx, '#3a4a4e', 4)
    for lx in (110, 460): ctx.rectangle(lx, 1160, 22, 200); P(ctx, '#6a7a7e'); ctx.fill()
    for k, (fx, col) in enumerate(((170, '#ff6a8a'), (250, '#ffd23f'), (330, '#ff9a3a'))):
        rrect(ctx, fx - 24, 1060, 48, 60, 8); P(ctx, '#bfe6ff', 0.7); ctx.fill_preserve(); stroke(ctx, '#3a4a4e', 3)
        ctx.move_to(fx, 1060); ctx.line_to(fx, 1000); stroke(ctx, '#3a8a3a', 5)
        for j in range(6):
            a = j*math.pi/3 + t*0.3; ell(ctx, fx + 14*math.cos(a), 990 + 14*math.sin(a), 11, 11); P(ctx, col); ctx.fill()
        ctx.arc(fx, 990, 8, 0, 2*math.pi); P(ctx, '#7a4a1a'); ctx.fill()
    if exit_glow > 0:
        ctx.rectangle(860, 900, 160, 290); P(ctx, '#bff5c8'); ctx.fill(); glow(ctx, 940, 1060, 300, '#5fe08a', 0.45*exit_glow)
        label(ctx, 940, 860, 'EXIT', exit_glow, bg='#1f8a44', size=34)
    rng = np.random.default_rng(9)
    for k in range(120):   # the swarm
        cx, cy = rng.uniform(40, 1040), rng.uniform(420, 1480); r = rng.uniform(20, 90); sp = rng.uniform(1.5, 4)*(1 if k % 2 else -1)
        a = t*sp + k
        x = cx + r*math.cos(a) + 10*math.sin(t*11 + k); y = cy + 0.6*r*math.sin(a*1.3)
        if 540 < x < 1020 and 440 < y < 680: continue
        mosquito(ctx, x, y, rng.uniform(0.9, 1.5), a + math.pi/2*(1 if sp > 0 else -1), t, k)
    # one giant close-up mosquito (bushy antennae visible)
    mosquito(ctx, 300, 760 + 10*math.sin(t*3), 4.6, -0.25, t, 0)
    # MALE ONLY sign (the fair clue)
    if sign > 0:
        ctx.save(); ctx.translate(780, 560); sc = back(sign); ctx.scale(sc, sc)
        rrect(ctx, -220, -80, 440, 160, 18); P(ctx, '#ffffff'); ctx.fill_preserve(); stroke(ctx, '#1f6ad8', 9)
        text(ctx, 'MOSQUITO LAB', 0, -22, 40, '#1f6ad8'); text(ctx, '100% MALE', 0, 50, 58, '#111111')
        ctx.restore()

def sex_card(ctx, x, y, title, sub, ok, p):
    if p <= 0: return
    card(ctx, x, y, title, ok, p)
    label(ctx, x, y + 200, sub, prog(p, 0.4, 0.6) if p < 1 else 1.0, bg='#1f8a44' if ok else '#e8283c', size=32)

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
                if p > 0: otext(ctx, '?', DX[i], DT + DH/2 + 40, 140*back(p), '#ffd23f', lw=12)
            label(ctx, 540, 1540, '99% FAIL', prog(t, t0 + 1.3, 0.3), bg='#e8283c', size=62)
        elif sc == 'trap':
            corridor(ctx, t)
            arjun(ctx, 540, 1480, 0.56, t, expr='think', arm_l='chin', arm_r='notebook', face=1)
            label(ctx, 540, 1540, 'PICK ONLY 1 DOOR', prog(t, t0 + 1.2, 0.3), bg='#141826', size=44, fg='#ffd23f')
        elif sc == 'flood':
            room_flood(ctx, t, level=0.15 + 0.55*sprog(t, t0, t1 - t0 + 0.3)); frame(ctx, 1)
            label(ctx, 540, 600, 'DOOR LOCKS BEHIND YOU', prog(t, t0 + 0.6, 0.3), bg='#141826', size=36, fg='#ffd23f')
            label(ctx, 540, 1430, 'FULL IN 10 SEC', prog(t, t0 + 1.4, 0.3), size=44)
        elif sc == 'scorpions':
            room_scorpions(ctx, t); frame(ctx, 2)
            label(ctx, 540, 1430, '100 DEADLY SCORPIONS', prog(t, t0 + 0.6, 0.3), size=42)
        elif sc == 'mosquitoes':
            room_mosquitoes(ctx, t, sign=prog(t, t0 + 1.6, 0.4)); frame(ctx, 3)
            label(ctx, 540, 1430, '1,000,000 MOSQUITOES', prog(t, t0 + 0.5, 0.3), size=42)
        elif sc == 'question':
            corridor(ctx, t, icons=['FLOOD', 'SCORPIONS', 'MALE MOSQ.'])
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
            room_mosquitoes(ctx, t)
            P(ctx, '#000000', 0.55); ctx.rectangle(0, 330, W, 1200); ctx.fill()
            mosquito(ctx, 300, 760, 4.2, 0, t, 0, male=True)
            mosquito(ctx, 780, 760, 4.2, math.pi, t, 1, male=False)
            sex_card(ctx, 300, 1040, 'MALE', 'DRINKS NECTAR', True, prog(t, t0 + 2.2, 0.35))
            sex_card(ctx, 780, 1040, 'FEMALE', 'BITES', False, prog(t, t0 + 0.4, 0.35))
            label(ctx, 300, 560, 'BUSHY ANTENNAE', prog(t, t0 + 2.6, 0.3), bg='#141826', size=30, fg='#ffd23f')
            frame(ctx, 3)
        elif sc == 'walk':
            room_mosquitoes(ctx, t, exit_glow=prog(t, t0 + 0.2, 0.4))
            wx = lerp(120, 940, sprog(t, t0 + 0.3, max(1.0, t1 - t0 - 0.2)))
            arjun(ctx, wx, 1500, 0.5, t, expr='smile', arm_l='down', arm_r='down', face=1, walk=1.0 if wx < 939 else 0.0)
            frame(ctx, 3)
            label(ctx, 540, 1440, 'NO BITES - SAFE!', prog(t, t1 - 1.0, 0.3), bg='#1f8a44', size=54)
        elif sc in ('end', 'follow'):
            end_card(ctx, t, tl['e1']['t0'] + 0.3, follow_t0=t0 if sc == 'follow' else None)
            if sc == 'follow': text(ctx, 'Follow for more mysteries!', 540, 1530, 40, '#c9c3ff')
        ctx.restore()
        if sc == 'question' and t >= tq0:
            frac = clamp(1 - (t - tq0)/THINK)
            rrect(ctx, 60, 70, 960, 34, 17); P(ctx, '#2a2f45'); ctx.fill()
            if frac > 0: rrect(ctx, 60, 70, 960*frac, 34, 17); P(ctx, '#ff2a2a', 0.85 + 0.15*math.sin(t*10)); ctx.fill()
        fl = 1 - prog(t, t0 - 0.12, 0.14)
        if 0 < fl < 1 and b is not tl.beats[0]: ctx.set_source_rgba(1, 1, 1, 0.22*fl); ctx.paint()
        top_shade(ctx)
        caption(ctx, b['en'], t, t0, t1)
    return draw

def sfx_list(tl):
    sfx = V.sfx_list(tl)
    for b in tl.beats:
        if b['sc'] in ('flood', 'scorpions', 'mosquitoes'): sfx.append((b['t0'] + 0.5, 'pop', 0.6))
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
            surf.write_to_png(f'{OUT}/mq{k:02d}.png')
    elif 'render' in sys.argv:
        aud = f'{OUT}/{NAME}.wav'; T.build_mix(aud, tl, sfx_list(tl), total, bed_fn=V.bed)
        wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
        print('DONE', f'{OUT}/{NAME}.mp4')
