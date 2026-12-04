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
        x, y, d = hill_pt(walk_f); s = lerp(0.24, 0.12, walk_f)
        human(ctx, x, y, s, KUTTAN, dict(face=d if up else -d, walk=1.0, expr='smile', arm_l='down', arm_r='down'), t)
        tagb(ctx, x, y - 260*s - 40, '2 KM/HR' if up else '6 KM/HR', 1, '#ffd23f' if up else '#7aff8a', size=30)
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
        wristwatch(ctx, 560, 560, 190, 6, 0); wristwatch(ctx, 1360, 560, 190, 4, 0)
        text(ctx, 'START  6 AM', 560, 930, 46, '#ffffff'); text(ctx, 'NOW  4 PM', 1360, 930, 46, '#ffffff')
        measure(ctx, 800, 1120, 560, '10 HOURS', prog(lt_, 1.5, 0.4), '#7aff8a')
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
        tin(ctx, x, 700, 0.9, TIN_L[k], hl=hl if k == 2 else 0, opened=(k == 2), chip=chip, wrong=wrong)
    if step == 0:
        tagb(ctx, xs[2], 860, 'NOT MIXED: ONLY 1 KIND', prog(lt_, 1.0, 0.3), '#ffffff', size=36)
    if step >= 1:
        tagb(ctx, xs[2], 860, 'REALLY: BANANA', prog(lt_, 0.8 if step == 1 else -1, 0.3), '#7aff8a', size=40)
    if step == 2:
        tagb(ctx, xs[1], 860, 'REALLY: MIXED', prog(lt_, 1.0, 0.3), '#c89aff', size=40)
        tagb(ctx, xs[0], 860, 'REALLY: JACKFRUIT', prog(lt_, 3.4, 0.3), '#ffb060', size=40)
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
 'wrong2': wrong_lines([('"4 PM + 10 × 10 MIN = 5:40 PM"', '#ffffff', 0.4), ('IT LOSES 10 MIN EVERY REAL HOUR', '#3fe08a', 4.0), ('12 REAL HOURS PASSED = 6 PM', '#3fe08a', 6.5)], 1560),
 'wrong3': wrong_lines([('"400 ÷ 20 = 20 SECONDS"', '#ffffff', 0.4), ('THE TRAIN IS 200 M LONG TOO', '#3fe08a', 3.6), ('400 + 200 = 600 M', '#3fe08a', 5.6)], 1500),
 'wrong4': wrong_lines([('PICK FROM "BANANA" TIN: GET BANANA?', '#ffffff', 0.4), ('IT COULD STILL BE THE MIXED TIN', '#ff8a7a', 3.0), ('ONLY THE "MIXED" TIN IS SURE', '#3fe08a', 6.0)]),
 'wrong5': wrong_lines([('"(2 + 6) ÷ 2 = 4"', '#ffffff', 0.4), ('3 HOURS UP, ONLY 1 HOUR DOWN', '#3fe08a', 4.0), ('THE SLOW PART COUNTS MORE', '#3fe08a', 6.8)], 1400),
 'wrong6': wrong_lines([('"2 BOXES LEFT = 50 : 50"', '#ffffff', 0.4), ('THE HOST KNOWS WHERE THE GOLD IS', '#3fe08a', 4.5), ('HE NEVER OPENS THE GOLD BOX', '#3fe08a', 7.5)], 1450),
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
            if name == 'ch_meenu' or (name == 'ch_two' and b['spk'] == 'M'): tagb(c, 1420, 600, 'FIRST TO LAST: 5 SEC', 1, '#7aff8a', size=36)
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
