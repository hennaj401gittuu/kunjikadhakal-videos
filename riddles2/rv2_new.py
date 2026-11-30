# ====================================================================== Hard Malayalam Riddles #2 (worlds, props, cards, shots)
import rbgs2
from chars import BABU, KUNJAMMA, VELU
from rbgs2 import WELL_X, WELL_TOP, CUT_X0, CUT_X1, CUT_TOP, CUT_BOT, FT

def poses_for2(b, who):
    if who in ('A', 'M'): return poses_for(b, who)
    sp = b['spk']
    return dict(expr='smile' if sp == who else 'neutral', arm_r='point' if sp == who else 'down', arm_l='hip')

def H_(ctx, b, t, who, spec, x, y, s, face, **kw):
    po = poses_for2(b, who); po['face'] = face; po['talk'] = talk_of(b, who, t); po.update(kw)
    human(ctx, x, y, s, spec, po, t)

# ------------------------------------------------------------------ props
def chip(ctx, x, y, r, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(1, 0.8)
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source(rad(-r*0.3, -r*0.3, r*0.1, r*1.1, [(0, (1, 0.93, 0.55, 1)), (1, (0.88, 0.62, 0.15, 1))])); ctx.fill()
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source_rgba(0.6, 0.38, 0.08, 0.8); ctx.set_line_width(max(1, r*0.12)); ctx.stroke()
    for k in range(3): ctx.arc(-r*0.3 + k*r*0.3, -r*0.1 + (k % 2)*r*0.3, r*0.08, 0, 2*math.pi); ctx.set_source_rgba(0.7, 0.45, 0.1, 0.6); ctx.fill()
    ctx.restore()

def packet(ctx, x, y, s, n_show=8, empty=False, t=0.0, tilt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt); ctx.scale(s, s)
    ctx.move_to(-150, -210); ctx.curve_to(-170, -60, -170, 120, -150, 220); ctx.line_to(150, 220); ctx.curve_to(170, 120, 170, -60, 150, -210); ctx.close_path()
    ctx.set_source(lin(ctx, -160, 0, 160, 0, [(0, '#f0b020'), (0.45, '#ffd84a'), (1, '#c88a10')])); ctx.fill()
    for yy in (-210, 220):
        for k in range(15): ctx.move_to(-150 + k*20, yy - 10); ctx.line_to(-140 + k*20, yy + 10); ctx.set_source_rgba(0.6, 0.4, 0.05, 0.6); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(-162, -60, 324, 90); ctx.set_source_rgba(*hexc('#1f7a3a')); ctx.fill()
    text(ctx, 'BANANA', 0, -22, 44, '#ffffff'); text(ctx, 'CHIPS', 0, 24, 44, '#ffd23f')
    chip(ctx, -60, 120, 46, 0.3); chip(ctx, 40, 140, 52, -0.4)
    ctx.move_to(-120, -200); ctx.curve_to(-135, -60, -130, 100, -118, 200); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.set_line_width(14); ctx.stroke()
    if empty:
        ctx.arc(0, 230, 12, 0, 2*math.pi); ctx.set_source_rgba(0.9, 0.7, 0.2, 0.8); ctx.fill()
    ctx.restore()

def frog(ctx, x, y, s, t=0.0, hop=0.0, sleepy=False):
    """sitting frog, feet at (x, y)."""
    ctx.save(); ctx.translate(x, y - hop); ctx.scale(s, s)
    ellipse(ctx, 0, 8 + hop/s*0.0, 70, 12); ctx.set_source_rgba(0, 0, 0, 0.25 if hop < 5 else 0.1); ctx.fill()
    for sx in (-1, 1):
        ctx.save(); ctx.scale(sx, 1)
        ellipse(ctx, 48, -18, 34, 22); shade(ctx, '#3a8a2a', 14, 82); ctx.fill()
        ellipse(ctx, 70, -2, 26, 9); ctx.set_source_rgba(*hexc('#2f7a22')); ctx.fill()
        ctx.restore()
    ellipse(ctx, 0, -40, 62, 44); shade(ctx, '#56b83a', -62, 62); ctx.fill()
    ellipse(ctx, 0, -26, 40, 22); ctx.set_source_rgba(*hexc('#d8f0a0')); ctx.fill()
    for sx in (-1, 1):
        ctx.arc(sx*30, -82, 20, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#56b83a')); ctx.fill()
        ctx.arc(sx*30, -82, 14, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        if sleepy:
            ctx.move_to(sx*30 - 10, -82); ctx.line_to(sx*30 + 10, -82); ctx.set_source_rgba(0, 0, 0, 1); ctx.set_line_width(3); ctx.stroke()
        else:
            ctx.arc(sx*30 + 3, -80, 7, 0, 2*math.pi); ctx.set_source_rgba(0.05, 0.05, 0.05, 1); ctx.fill()
            ctx.arc(sx*30 + 6, -84, 2.5, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ctx.move_to(-22, -48); ctx.curve_to(-8, -38, 8, -38, 22, -48); ctx.set_source_rgba(0.1, 0.3, 0.1, 1); ctx.set_line_width(3); ctx.stroke()
    for sx in (-1, 1): ctx.arc(sx*36, -52, 6, 0, 2*math.pi); ctx.set_source_rgba(1, 0.5, 0.5, 0.4); ctx.fill()
    ctx.restore()

def can(ctx, x, y, s, cap, level, label=None, glow_=0.0):
    """steel measuring can, feet (x, y); cap litres; level litres shown through a glass strip."""
    h = 70*cap + 60; w = 150 if cap == 5 else 120
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if glow_ > 0: glow(ctx, 0, -h/2, h*0.9, (1, 0.9, 0.4), 0.5*glow_)
    ellipse(ctx, 0, 0, w*0.62, 14); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    rrect(ctx, -w/2, -h, w, h, 16); ctx.set_source(lin(ctx, -w/2, 0, w/2, 0, [(0, '#8a9098'), (0.35, '#eef2f6'), (1, '#6a7078')])); ctx.fill()
    ctx.move_to(-w/2 + 10, -h - 26); ctx.curve_to(-w/2 + 10, -h - 70, w/2 - 10, -h - 70, w/2 - 10, -h - 26)
    ctx.set_source_rgba(0.35, 0.38, 0.42, 1); ctx.set_line_width(8); ctx.stroke()
    ellipse(ctx, 0, -h, w/2, 12); ctx.set_source_rgba(*hexc('#c8ccd2')); ctx.fill()
    # glass window with oil level
    gx, gw = -w*0.18, w*0.36; top = -h + 30; bot = -20
    rrect(ctx, gx, top, gw, bot - top, 8); ctx.set_source_rgba(0.1, 0.1, 0.12, 0.85); ctx.fill()
    if level > 0:
        ly = bot - (bot - top)*level/cap
        ctx.rectangle(gx + 3, ly, gw - 6, bot - ly - 3); ctx.set_source(lin(ctx, 0, ly, 0, bot, [(0, '#ffe06a'), (1, '#d89a14')])); ctx.fill()
    for k in range(1, cap):
        yy = bot - (bot - top)*k/cap; ctx.move_to(gx + gw, yy); ctx.line_to(gx + gw + 10, yy); ctx.set_source_rgba(0.2, 0.2, 0.2, 0.0); ctx.stroke()
    rrect(ctx, -w*0.44, -h*0.55 - 26, w*0.88, 52, 10); ctx.set_source_rgba(*hexc('#c8302a')); ctx.fill()
    text(ctx, label or f'{cap} L', 0, -h*0.55 + 14, 38, '#ffffff')
    ctx.restore()

def barrel(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 120, 18); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    ctx.move_to(-100, -320); ctx.curve_to(-125, -200, -125, -110, -100, 0); ctx.line_to(100, 0); ctx.curve_to(125, -110, 125, -200, 100, -320); ctx.close_path()
    ctx.set_source(lin(ctx, -120, 0, 120, 0, [(0, '#1a4a8a'), (0.4, '#3a7ad8'), (1, '#12305a')])); ctx.fill()
    for yy in (-280, -160, -40): ctx.rectangle(-122, yy - 8, 244, 16); ctx.set_source_rgba(0.08, 0.2, 0.4, 0.8); ctx.fill()
    ellipse(ctx, 0, -320, 100, 18); ctx.set_source_rgba(*hexc('#2a5aa8')); ctx.fill()
    rrect(ctx, -90, -235, 180, 100, 10); ctx.set_source_rgba(*hexc('#fff6dc')); ctx.fill()
    text(ctx, 'COCONUT', 0, -195, 30, '#1a5a3a'); text(ctx, 'OIL', 0, -152, 40, '#c8302a')
    ctx.restore()

def wick(ctx, x0, x1, y, a=0.0, z=1.0, t=0.0, lit_l=False, lit_r=False, lab=None, uneven=True, thick=14):
    """horizontal wick from x0 to x1; the unburnt part is fraction [a, z]; flames at lit ends."""
    L = x1 - x0
    if z > a:
        xa, xz = x0 + L*a, x0 + L*z
        n = 24
        for k in range(n):
            u0, u1 = k/n, (k + 1)/n
            if u1 < a or u0 > z: continue
            s0, s1 = max(u0, a), min(u1, z)
            th = thick*(0.75 + 0.5*abs(math.sin(k*1.7))) if uneven else thick
            rrect(ctx, x0 + L*s0, y - th/2, L*(s1 - s0) + 1, th, th/2*0.6); ctx.set_source_rgba(*hexc(mix('#e8d8b0', '#b89a6a', abs(math.sin(k*2.3))))); ctx.fill()
        for k in range(int((xz - xa)/18)):
            xx = xa + 9 + k*18; ctx.move_to(xx - 6, y - thick/2); ctx.line_to(xx + 6, y + thick/2); ctx.set_source_rgba(0.5, 0.4, 0.25, 0.5); ctx.set_line_width(2); ctx.stroke()
        for (on, fx, d) in ((lit_l, xa, -1), (lit_r, xz, 1)):
            if not on: continue
            glow(ctx, fx, y - 10, 70, (1, 0.7, 0.3), 0.6)
            fl = 1 + 0.15*math.sin(t*19 + fx)
            ctx.save(); ctx.translate(fx, y - 6); ctx.scale(fl, 1/fl)
            ctx.move_to(0, -64); ctx.curve_to(26, -26, 22, 8, 0, 10); ctx.curve_to(-22, 8, -26, -26, 0, -64); ctx.set_source_rgba(*hexc('#ff8a1e')); ctx.fill()
            ctx.move_to(0, -34); ctx.curve_to(11, -14, 10, 4, 0, 6); ctx.curve_to(-10, 4, -11, -14, 0, -34); ctx.set_source_rgba(*hexc('#ffe27a')); ctx.fill()
            ctx.restore()
            ctx.arc(fx, y, thick*0.5, 0, 2*math.pi); ctx.set_source_rgba(0.15, 0.1, 0.08, 1); ctx.fill()
    if lab: text(ctx, lab, x0 - 70, y + 16, 44, '#ffd23f')

def matchbox(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -90, -55, 180, 110, 8); ctx.set_source(lin(ctx, -90, 0, 90, 0, [(0, '#c8302a'), (1, '#8a1a14')])); ctx.fill()
    rrect(ctx, -70, -35, 140, 70, 6); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
    ctx.arc(0, 0, 24, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#c8302a')); ctx.fill()
    for k in range(3):
        ctx.rectangle(110 + k*26, -60 + k*8, 8, 110); ctx.set_source_rgba(*hexc('#e8d8a8')); ctx.fill()
        ctx.arc(114 + k*26, -64 + k*8, 9, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#8a1a14')); ctx.fill()
    ctx.restore()

GROUP_COL = ['#e2362c', '#2a6ae8', '#2fb34a', '#e8a020', '#8a4ad8']
def chundan(ctx, x, y, s, n=None, col='#2a1a10', t=0.0, flag='#e2362c'):
    """snake boat facing right; (x, y) = waterline centre."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-300, -60); ctx.curve_to(-280, -10, -200, 6, 0, 6); ctx.curve_to(200, 6, 270, -2, 300, -14); ctx.line_to(300, -4)
    ctx.curve_to(250, 14, 150, 16, 0, 16); ctx.curve_to(-200, 16, -290, 10, -312, -70); ctx.close_path()
    ctx.set_source(lin(ctx, 0, -60, 0, 16, [(0, mix(col, '#ffffff', 0.15)), (1, col)])); ctx.fill()
    ctx.move_to(-300, -60); ctx.line_to(-322, -150); ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(10); ctx.stroke()
    ctx.move_to(-322, -150); ctx.line_to(-322, -190); ctx.set_source_rgba(0.3, 0.2, 0.1, 1); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(-322, -190); ctx.line_to(-270, -176); ctx.line_to(-322, -162); ctx.close_path(); ctx.set_source_rgba(*hexc(flag)); ctx.fill()
    for k in range(12):
        rx = -220 + k*36; ph = math.sin(t*9 + k*0.4)
        ctx.arc(rx, -22, 9, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f2f2ea')); ctx.fill()
        ctx.move_to(rx, -14); ctx.line_to(rx - 18 + 14*ph, 24); ctx.set_source_rgba(0.45, 0.3, 0.15, 1); ctx.set_line_width(4); ctx.stroke()
    if n is not None:
        ctx.arc(40, -70, 34, 0, 2*math.pi); ctx.set_source_rgba(*hexc(flag)); ctx.fill()
        ctx.arc(40, -70, 34, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(4); ctx.stroke()
        text(ctx, str(n), 40, -56, 36, '#ffffff')
    ctx.restore()

def box(ctx, x, y, sz=70, col='#ffd23f', p=1.0):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); s = back(min(1, p)); ctx.scale(s, s)
    rrect(ctx, -sz/2, -sz/2, sz, sz, 10); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    rrect(ctx, -sz/2, -sz/2, sz, sz, 10); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

# ------------------------------------------------------------------ worlds
AG = dict(A=(470, 1040, 0.74), B=(1000, 1040, 0.78), M=(1480, 1040, 0.66))
def ages_world(ctx, t, b, lt_=99.0, enter=False):
    rbgs.paint(ctx, 'studio')
    ftext(ctx, 'RIDDLE TIME', 980, 255, 64, '#f6f2e0', outline_=False)
    ftext(ctx, '6 HARD RIDDLES', 980, 345, 48, '#ffd23f', outline_=False)
    H_(ctx, b, t, 'A', ARJUN, *AG['A'], 1)
    bx = AG['B'][0] + (1 - sprog(lt_, 0, 2.2))*700 if enter else AG['B'][0]
    H_(ctx, b, t, 'B', BABU, bx, AG['B'][1], AG['B'][2], -1, walk=0.8 if (enter and lt_ < 2.2) else 0.0)
    H_(ctx, b, t, 'M', MEENU, *AG['M'], -1)

def chips_world(ctx, t, b):
    studio_world(ctx, t, b)

def well_world(ctx, t, b):
    rbgs.paint(ctx, 'well')
    pk = poses_for2(b, 'KJ'); pk['face'] = -1; pk['talk'] = talk_of(b, 'KJ', t)
    if b['spk'] == 'KJ': pk.update(expr='scared', arm_r='up')
    human(ctx, 1240, 1010, 0.62, KUNJAMMA, pk, t)

def frog_y(h): return CUT_BOT - 30 - h*FT

def wellcut_world(ctx, t, b, h=0.0, hop=0.0, night=0.0, ruler=True, sleepy=False):
    rbgs.paint(ctx, 'wellcut')
    if ruler:
        x = CUT_X1 + 120
        ctx.move_to(x, frog_y(0)); ctx.line_to(x, frog_y(30)); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(5); ctx.stroke()
        for k in range(0, 31, 1):
            yy = frog_y(k); L = 26 if k % 5 == 0 else 12
            ctx.move_to(x, yy); ctx.line_to(x + L, yy); ctx.set_line_width(4 if k % 5 == 0 else 2); ctx.stroke()
            if k % 5 == 0: text(ctx, f'{k} ft', x + 80, yy + 12, 32, '#ffffff')
    if night > 0:
        ctx.set_source_rgba(0.02, 0.03, 0.12, 0.55*night); ctx.paint()
        ctx.arc(1700, 110, 50, 0, 2*math.pi); ctx.set_source_rgba(1, 0.97, 0.8, night); ctx.fill()
        ctx.arc(1722, 98, 46, 0, 2*math.pi); ctx.set_source_rgba(0.1, 0.12, 0.3, night); ctx.fill()
    frog(ctx, (CUT_X0 + CUT_X1)/2, frog_y(h), 0.8, t, hop, sleepy=sleepy)

MK = dict(R=(1100, 1050, 0.66), M=(1800, 1060, 0.6))
def market2_world(ctx, t, b, l5=0, l3=0):
    rbgs.paint(ctx, 'market')
    H_(ctx, b, t, 'R', RAJU, *MK['R'], 1)
    barrel(ctx, 1330, 1050, 0.95)
    can(ctx, 1500, 1050, 0.85, 5, l5); can(ctx, 1630, 1050, 0.85, 3, l3)
    H_(ctx, b, t, 'M', MEENU, *MK['M'], -1)

CHV = (1330, 1060, 0.46)
def church2_world(ctx, t, b, broken=True):
    rbgs.paint(ctx, 'church')
    cx, cy, r = CLOCK; clock_face(ctx, cx, cy, r, 8, 20)
    if broken:
        ctx.move_to(cx - r*0.7, cy - r*0.5); ctx.line_to(cx - r*0.2, cy - r*0.1); ctx.line_to(cx - r*0.35, cy + r*0.2); ctx.line_to(cx + r*0.3, cy + r*0.6)
        ctx.set_source_rgba(0.1, 0.1, 0.1, 0.7); ctx.set_line_width(4); ctx.stroke()
    pv = poses_for2(b, 'V'); pv['face'] = -1; pv['talk'] = talk_of(b, 'V', t)
    human(ctx, *CHV, VELU, pv, t)

def river2_world(ctx, t, b, mode='rest'):
    rbgs.paint(ctx, 'river')
    if mode == 'rest':
        for k in range(25):
            r_, c = divmod(k, 5)
            x = 760 + c*240 + (r_ % 2)*60 + 6*math.sin(t*1.5 + k); y = 700 + r_*75
            chundan(ctx, x, y + 3*math.sin(t*2 + k), 0.28 + r_*0.03, None, t=0, flag=GROUP_COL[r_])
    else:
        for k in range(5):
            y = 720 + k*80
            ctx.move_to(560, y + 22); ctx.line_to(W, y + 22); ctx.set_source_rgba(1, 1, 1, 0.3); ctx.set_line_width(3); ctx.set_dash([20, 16]); ctx.stroke(); ctx.set_dash([])
            sp = [1.0, 0.82, 0.93, 0.7, 0.88][k]
            x = 700 + ((t*90*sp) % 900)
            chundan(ctx, x, y, 0.34 + k*0.03, k + 1, t=t, flag=GROUP_COL[k])
        if mode == 'finish':
            ctx.rectangle(1780, 650, 14, 430); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
            for k in range(10): ctx.rectangle(1794, 650 + k*20, 50, 10); ctx.set_source_rgba(*((0, 0, 0, 1) if k % 2 else (1, 1, 1, 1))); ctx.fill()
    pk = poses_for2(b, 'K'); pk['face'] = 1; pk['talk'] = talk_of(b, 'K', t)
    if b['spk'] == 'K': pk['arm_r'] = 'up'
    human(ctx, 330, 905, 0.5, KUTTAN, pk, t)
    pm = poses_for2(b, 'M'); pm['face'] = 1; pm['talk'] = talk_of(b, 'M', t)
    if b['spk'] == 'M': pm.update(arm_r='wave', expr='laugh')
    human(ctx, 150, 1000, 0.5, MEENU, pm, t)

# ------------------------------------------------------------------ answer cards
def a1_2(ctx, t, lt_, step, which):
    card(ctx, 'card_blue')
    def row(y, label, n, extra, p, col='#ffd23f'):
        if p <= 0: return
        ftext(ctx, label, 330, y + 22, 54, '#ffffff', alpha=min(1, p), align='r')
        for k in range(n): box(ctx, 420 + k*90, y, 70, col, p - k*0.08)
        if extra: tagb(ctx, 420 + n*90 + 90, y, extra, min(1, p), '#7aff8a', size=48)
    if which == 'a':
        ftext(ctx, 'TODAY', W/2, 160, 72, '#ffd23f')
        row(400, 'SON', 1, None, prog(lt_, 0.5, 0.4))
        row(600, 'BABU', 4, None, prog(lt_, 1.6, 0.6))
        tagb(ctx, 1450, 500, '1 BOX = SON\'S AGE', prog(lt_, 2.8, 0.3), '#ffffff', size=44)
    elif which == 'b':
        ftext(ctx, 'AFTER 20 YEARS', W/2, 160, 72, '#ffd23f')
        row(360, 'SON', 1, '+ 20', prog(lt_, 0.4, 0.4)); row(540, 'BABU', 4, '+ 20', prog(lt_, 1.2, 0.5))
        if step:
            tagb(ctx, W/2, 740, 'BABU = 2 × SON = 2 BOXES + 40', prog(lt_, 0.3, 0.3), '#ffffff', size=50)
            tagb(ctx, W/2, 880, '4 BOXES + 20 = 2 BOXES + 40   ➜   2 BOXES = 20', prog(lt_, 3.0, 0.3), '#ffd23f', size=46)
    else:
        tagb(ctx, W/2, 200, '1 BOX = 10', prog(lt_, 0.3, 0.3), '#ffd23f', size=70)
        tagb(ctx, W/2, 360, 'SON = 10   •   BABU = 4 × 10 = 40', prog(lt_, 1.0, 0.3), '#ffffff', size=56)
        tagb(ctx, W/2, 500, 'IN 20 YEARS: 30 and 60  ✓', prog(lt_, 2.2, 0.3), '#7aff8a', size=52)
        green_box(ctx, W/2, 720, 'ANS – BABU 40, SON 10', prog(lt_, 3.0, 0.35), 72)

def a2_2(ctx, t, lt_, step, which):
    card(ctx, 'card_blue')
    ftext(ctx, 'WORK BACKWARDS:  +1  then  ×2', W/2, 150, 64, '#ffd23f')
    xs = [1560, 1140, 720, 300]; vals = [0, 2, 6, 14]; labs = ['AFTER HOUR 3', 'AFTER HOUR 2', 'AFTER HOUR 1', 'START']
    shown = {('a', 0): 1, ('a', 1): 2, ('b', 0): 3, ('b', 1): 4}[(which, 1 if step else 0)]
    for k in range(shown):
        p = 1.0 if (k < shown - 1) else prog(lt_, 0.4, 0.4)
        ctx.save(); ctx.translate(xs[k], 520); s = back(min(1, p)) if p > 0 else 0.001; ctx.scale(s, s)
        ctx.arc(0, 0, 120, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1a3a6a')); ctx.fill()
        ctx.arc(0, 0, 120, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffd23f' if k == 3 else '#7ab8ff')); ctx.set_line_width(8); ctx.stroke()
        text(ctx, str(vals[k]), 0, 34, 110, '#ffffff'); ctx.restore()
        text(ctx, labs[k], xs[k], 720, 36, '#ffffff', alpha=min(1, p) if p > 0 else 0)
        if k > 0 and p > 0:
            arrow_ = f'({vals[k-1]} + 1) × 2'
            tagb(ctx, (xs[k] + xs[k-1])/2, 330, arrow_, min(1, p), '#7aff8a', size=40)
            ctx.move_to(xs[k-1] - 135, 520); ctx.line_to(xs[k] + 145, 520); ctx.set_source_rgba(1, 1, 1, 0.8*min(1, p)); ctx.set_line_width(6); ctx.stroke()
            ctx.move_to(xs[k] + 145, 520); ctx.line_to(xs[k] + 175, 500); ctx.line_to(xs[k] + 175, 540); ctx.close_path(); ctx.fill()
    for k, x in enumerate((1450, 1640, 1830)):
        pass
    if which == 'b' and step:
        tagb(ctx, W/2, 860, 'CHECK: 14 ➜ eats 8 ➜ 6 ➜ eats 4 ➜ 2 ➜ eats 2 ➜ 0', prog(lt_, 1.6, 0.3), '#ffffff', size=40)
        green_box(ctx, W/2, 990, 'ANS – 14 CHIPS', prog(lt_, 2.6, 0.35), 64)

def a3_2(ctx, t, lt_, step, which, b):
    if which == 'a':
        card(ctx, 'card_blue')
        ftext(ctx, '1 DAY  =  +3 ft  −2 ft  =  +1 ft', W/2, 170, 72, '#ffd23f')
        if not step:
            for k, (lab, col) in enumerate((('DAY: +3', '#ffd23f'), ('NIGHT: −2', '#7ab8ff'), ('NET: +1 ft', '#7aff8a'))):
                tagb(ctx, 480 + k*480, 450, lab, prog(lt_, 0.5 + k*0.9, 0.3), col, size=60)
        else:
            n = int(clamp(lt_/3.5)*27)
            for k in range(27):
                x = 230 + (k % 9)*170; y = 400 + (k // 9)*170
                on = k < n
                ctx.arc(x, y, 62, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2a6ae8' if on else '#1a2440')); ctx.fill()
                text(ctx, str(k + 1), x, y + 16, 46, '#ffffff', alpha=1 if on else 0.35)
            tagb(ctx, W/2, 960, f'AFTER {max(n, 1)} DAYS: {max(n, 1)} ft', 1, '#ffffff', size=52)
    else:
        lt2 = lt_
        h = 27 + 3*sprog(lt2, 1.0, 2.0); hop = 40*math.sin(min(1, max(0, (lt2 - 1.0)/2.0))*math.pi*4) if 1.0 < lt2 < 3.0 else 0
        wellcut_world(ctx, t, b, h=h, hop=abs(hop))
        tagb(ctx, 420, 360, 'DAY 28 MORNING', prog(lt_, 0.3, 0.3), '#ffd23f', size=52)
        tagb(ctx, 420, 500, '27 + 3 = 30 ft  OUT!', prog(lt_, 2.6, 0.3), '#7aff8a', size=48)
        green_box(ctx, 420, 680, 'ANS – DAY 28', prog(lt_, 3.6, 0.35), 64)

OIL = [(0, 0), (5, 0), (2, 3), (2, 0), (0, 2), (5, 2), (4, 3)]
OIL_LAB = ['FILL THE 5 L', '5 L ➜ 3 L', 'EMPTY THE 3 L', '2 L ➜ 3 L CAN', 'FILL THE 5 L AGAIN', '5 L ➜ 3 L (ONLY 1 L FITS)']
def a4_2(ctx, t, lt_, b):
    card(ctx, 'card_blue')
    a, z = b['pour']; n = z - a; seg = max(1, b['d'])/n
    k = min(n - 1, int(lt_/seg)); q = sprog(lt_ - k*seg, 0.2, seg*0.6); step = a + k
    s0, s1 = OIL[step], OIL[step + 1]
    l5 = lerp(s0[0], s1[0], q); l3 = lerp(s0[1], s1[1], q)
    barrel(ctx, 300, 980, 1.3)
    can(ctx, 1000, 980, 1.6, 5, l5, glow_=1.0 if (step == 5 and q > 0.9) else 0)
    can(ctx, 1420, 980, 1.6, 3, l3)
    text(ctx, f'{l5:.0f} L', 1000, 380, 64, '#ffd23f'); text(ctx, f'{l3:.0f} L', 1420, 500, 64, '#ffd23f')
    for j in range(6):
        x = W/2 - 5*70 + j*140
        ctx.arc(x, 110, 44, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2a6ae8' if j <= step else '#2a2a4a')); ctx.fill()
        text(ctx, str(j + 1), x, 126, 44, '#ffffff')
    tagb(ctx, W/2, 230, f'STEP {step + 1}: {OIL_LAB[step]}', 1, '#ffffff', size=54)
    if b.get('ans'): green_box(ctx, 1650, 380, 'ANS – 4 L', prog(lt_, b['d'] - 1.6, 0.35), 64)

def a5_2(ctx, t, lt_, step, which):
    card(ctx, 'card_blue')
    if which == 'a':
        if not step:
            ftext(ctx, 'LIGHT BOTH ENDS = HALF THE TIME', W/2, 160, 64, '#ffd23f')
            m = 0.62; p = sprog(lt_, 0.8, 3.2)
            wick(ctx, 260, 1660, 520, a=m*p, z=1 - (1 - m)*p, t=t, lit_l=p < 1, lit_r=p < 1)
            marker(ctx, 260 + 1400*m, 640, 1, prog(lt_, 3.6, 0.3))
            tagb(ctx, W/2, 800, 'THEY MEET AFTER 30 MIN – WHEREVER THAT IS', prog(lt_, 4.0, 0.3), '#7aff8a', size=46)
        else:
            ftext(ctx, 'START: 0 MIN', W/2, 160, 70, '#ffd23f')
            wick(ctx, 360, 1700, 430, t=t, lit_l=True, lit_r=True, lab='A')
            wick(ctx, 360, 1700, 700, t=t, lit_l=True, lab='B')
            tagb(ctx, 1030, 540, 'A: BOTH ENDS', prog(lt_, 0.5, 0.3), '#ffffff', size=44)
            tagb(ctx, 1030, 810, 'B: ONE END', prog(lt_, 1.5, 0.3), '#ffffff', size=44)
    else:
        if not step:
            ftext(ctx, '30 MIN: A IS GONE', W/2, 160, 70, '#ffd23f')
            wick(ctx, 360, 1700, 430, a=0.6, z=0.6, t=t, lab='A')
            wick(ctx, 360, 1700, 700, a=0.42, z=1.0, t=t, lit_l=True, lab='B')
            tagb(ctx, W/2, 880, 'B HAS 30 MIN LEFT', prog(lt_, 1.2, 0.3), '#7aff8a', size=52)
        else:
            p = sprog(lt_, 1.5, 3.0); m = 0.42 + 0.58*0.55
            ftext(ctx, '30 MIN: LIGHT B\'S OTHER END', W/2, 160, 64, '#ffd23f')
            wick(ctx, 360, 1700, 520, a=0.42 + (m - 0.42)*p, z=1 - (1 - m)*p, t=t, lit_l=p < 1, lit_r=p < 1, lab='B')
            tagb(ctx, W/2, 700, '+15 MIN', prog(lt_, 3.0, 0.3), '#ffffff', size=60)
            tagb(ctx, W/2, 830, '30 + 15 = 45 MIN', prog(lt_, 4.0, 0.3), '#7aff8a', size=60)
            green_box(ctx, W/2, 980, 'ANS – 45 MINUTES', prog(lt_, 5.0, 0.35), 60)

def boat_grid(ctx, lt_, mode):
    """5 groups (rows A-E) x 5 places; mode: 'race' (sorted rows), 'w' (winners race), 'elim' (eliminate), 'final'"""
    x0, y0, dx, dy = 520, 300, 190, 140
    for g in range(5):
        text(ctx, 'ABCDE'[g], x0 - 130, y0 + g*dy + 18, 56, GROUP_COL[g])
        for p_ in range(5):
            x = x0 + p_*dx; y = y0 + g*dy
            keep = True; gold = False
            if mode in ('elim', 'final'):
                keep = (g == 0 and p_ <= 2) or (g == 1 and p_ <= 1) or (g == 2 and p_ == 0)
                gold = g == 0 and p_ == 0
            if mode == 'w': gold = (g == 0 and p_ == 0)
            a_ = 1.0 if keep else 0.22
            ctx.arc(x, y, 56, 0, 2*math.pi); ctx.set_source_rgba(*hexc(GROUP_COL[g], a_)); ctx.fill()
            if gold or (mode in ('elim', 'final') and keep and not gold):
                ctx.arc(x, y, 62, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffd23f' if gold else '#ffffff')); ctx.set_line_width(8 if gold else 5); ctx.stroke()
            text(ctx, f'{"ABCDE"[g]}{p_ + 1}', x, y + 14, 38, '#ffffff', alpha=a_)
            if mode == 'elim' and not keep:
                pp = prog(lt_, 0.8 + (0 if g >= 3 else 1.6 if g == 2 else 3.0 if g == 1 else 4.4), 0.3)
                if pp > 0:
                    ctx.set_source_rgba(*hexc('#e2362c', pp)); ctx.set_line_width(7)
                    ctx.move_to(x - 34, y - 34); ctx.line_to(x + 34, y + 34); ctx.move_to(x + 34, y - 34); ctx.line_to(x - 34, y + 34); ctx.stroke()
    text(ctx, '1st', x0, y0 - 90, 34, '#ffffff'); text(ctx, '5th', x0 + 4*dx, y0 - 90, 34, '#ffffff')

def a6_2(ctx, t, lt_, step, which):
    card(ctx, 'card_blue')
    if which == 'a':
        ftext(ctx, 'RACES 1–5: EVERY GROUP' if not step else 'RACE 6: THE 5 WINNERS', W/2, 120, 60, '#ffd23f')
        boat_grid(ctx, lt_, 'w' if step else 'race')
        if step:
            ctx.rectangle(470, 230, 110, 720); ctx.set_source_rgba(1, 1, 0.5, 0.12); ctx.fill()
            tagb(ctx, 1650, 500, 'A1 = FASTEST', prog(lt_, 2.0, 0.3), '#ffd23f', size=48)
            tagb(ctx, 1650, 640, 'GROUPS SORTED A–E', prog(lt_, 0.6, 0.3), '#ffffff', size=40)
    elif which == 'b':
        ftext(ctx, 'WHO CAN STILL BE 2nd OR 3rd?', W/2, 120, 60, '#ffd23f')
        boat_grid(ctx, lt_, 'elim')
        tagb(ctx, 1640, 560, 'A2  A3  B1  B2  C1', prog(lt_, 6.0, 0.3), '#7aff8a', size=44)
    else:
        ftext(ctx, 'RACE 7: A2  A3  B1  B2  C1', W/2, 120, 60, '#ffd23f')
        for k in range(5):
            y = 300 + k*120; x = 500 + ((lt_*160*[1.0, 0.9, 0.95, 0.8, 0.85][k]) % 700)
            chundan(ctx, x, y, 0.38, ['A2', 'A3', 'B1', 'B2', 'C1'][k], t=t, flag=GROUP_COL[[0, 0, 1, 1, 2][k]])
        tagb(ctx, W/2, 900, '5 + 1 + 1 = 7 RACES', prog(lt_, 1.5, 0.3), '#ffffff', size=60)
        green_box(ctx, W/2, 1010, 'ANS – 7 RACES', prog(lt_, 2.8, 0.35), 56)

def red(ctx):
    card(ctx, 'card_red'); ftext(ctx, 'WHY PEOPLE GET IT WRONG', W/2, 150, 60, '#ff8a7a')

# ------------------------------------------------------------------ shot table
def shot(name, b, t, lt_, dur):
    st = b.get('step', 0)
    fA = face_cam(ARJUN, *ST['A']); fM = face_cam(MEENU, *ST['M'])
    if name == 'title': return (lambda c: title_card(c, t, lt_)), None
    if name.startswith('st_'):
        cams = {'st_wide': [(960, 540, 1.0), (960, 560, 1.15)], 'st_two': [(960, 640, 1.35)], 'st_arjun': [fA, (700, 640, 1.6)], 'st_meenu': [fM, (1230, 660, 1.6)],
                'st_board': [(980, 300, 2.0), (960, 540, 1.0)]}[name]
        return (lambda c: studio_world(c, t, b)), cams
    # R1 ages
    if name.startswith('ag_') or name == 'q1':
        fB = face_cam(BABU, *AG['B']); fMa = face_cam(MEENU, *AG['M'])
        cams = {'ag_wide': [(960, 540, 1.0)], 'ag_enter': [(1100, 620, 1.3)], 'ag_babu': [fB, (1000, 640, 1.6)], 'ag_four': [(1000, 600, 1.4)], 'ag_twenty': [(1000, 600, 1.4)],
                'ag_meenu': [fMa, (1440, 680, 1.7)], 'ag_two': [(1240, 640, 1.4)], 'q1': [(960, 540, 1.0)]}[name]
        def d(c):
            ages_world(c, t, b, lt_, enter=(name == 'ag_enter'))
            if name == 'ag_four': tagb(c, 1000, 260, 'BABU = 4 × SON', 1, '#ffd23f', size=40)
            if name == 'ag_twenty': tagb(c, 1000, 260, 'IN 20 YEARS: BABU = 2 × SON', 1, '#7aff8a', size=36)
        if name == 'q1':
            return (lambda c: (ages_world(c, t, b), c.set_source_rgba(0, 0, 0, 0.55), c.paint(), q_overlay(c, [('TODAY: BABU = 4 × SON', '#ffffff'), ('IN 20 YEARS: BABU = 2 × SON', '#7aff8a'), ('HOW OLD ARE THEY NOW?', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        return d, cams
    if name in ('a1a', 'a1b', 'a1c'): return (lambda c: a1_2(c, t, lt_, st, name[-1])), None
    if name == 'wrong1':
        def d(c):
            red(c)
            tagb(c, W/2, 330, '"4 TIMES ➜ 2 TIMES, SO HALF THE AGE?"', prog(lt_, 0.4, 0.3), '#ffffff', size=50); xmark(c, 1700, 330, 46, prog(lt_, 1.2, 0.3))
            tagb(c, W/2, 520, 'THE AGE GAP NEVER CHANGES: 40 − 10 = 30', prog(lt_, 1.8, 0.3), '#3fe08a', size=50)
            tagb(c, W/2, 680, '60 − 30 = 30  ✓', prog(lt_, 3.0, 0.3), '#3fe08a', size=56)
        return d, None
    # R2 chips
    if name.startswith('cp_') or name == 'q2':
        if name == 'cp_packet':
            def d(c):
                card(c, 'card_blue'); packet(c, 620, 560, 1.4, t=t, tilt=0.05*math.sin(t))
                tagb(c, 1350, 380, 'EVERY HOUR MEENU EATS:', prog(lt_, 0.3, 0.3), '#ffffff', size=44)
                tagb(c, 1350, 520, 'HALF OF WHAT IS LEFT', prog(lt_, 1.2, 0.3), '#ffd23f', size=50)
                tagb(c, 1350, 660, '+ 1 MORE CHIP', prog(lt_, 2.4, 0.3), '#7aff8a', size=50)
            return d, None
        if name == 'cp_clock':
            def d(c):
                card(c, 'card_blue'); clock_face(c, 700, 560, 300, 3, 0, arc=0)
                for k in range(3): tagb(c, 1400, 360 + k*150, f'HOUR {k + 1}: HALF + 1', prog(lt_, 0.3 + k*0.6, 0.3), '#ffffff', size=48)
            return d, None
        if name == 'cp_empty':
            def d(c):
                card(c, 'card_blue'); packet(c, 900, 520, 1.3, empty=True, t=t, tilt=math.pi*0.92)
                for k in range(5): chip(c, 860 + k*30, 860 + 10*math.sin(k), 10, k)
                tagb(c, 1500, 540, '3 HOURS LATER', prog(lt_, 0.2, 0.3), '#ffffff', size=48); tagb(c, 1500, 680, 'EMPTY!', prog(lt_, 0.8, 0.3), '#ff8a6a', size=64)
            return d, None
        cams = {'cp_meenu': [fM, (1230, 660, 1.8)], 'cp_eat': [fM], 'cp_arjun': [fA, (700, 640, 1.6)], 'q2': [(960, 540, 1.0)]}[name]
        if name == 'q2':
            return (lambda c: (chips_world(c, t, b), c.set_source_rgba(0, 0, 0, 0.55), c.paint(), q_overlay(c, [('EVERY HOUR: HALF OF WHAT IS LEFT + 1', '#ffffff'), ('AFTER 3 HOURS: EMPTY', '#ff8a7a'), ('HOW MANY AT THE START?', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        bb = dict(b); bb['meenu_eat'] = True
        return (lambda c: chips_world(c, t, bb)), cams
    if name in ('a2a', 'a2b'): return (lambda c: a2_2(c, t, lt_, st, name[-1])), None
    if name == 'wrong2':
        def d(c):
            red(c)
            tagb(c, W/2, 330, 'GUESSING FROM THE START = STUCK', prog(lt_, 0.4, 0.3), '#ffffff', size=50); xmark(c, 1650, 330, 46, prog(lt_, 1.2, 0.3))
            tagb(c, W/2, 520, 'START FROM THE END: 0', prog(lt_, 1.8, 0.3), '#3fe08a', size=52)
            tagb(c, W/2, 680, 'UNDO EACH HOUR:  +1  ×2', prog(lt_, 2.8, 0.3), '#3fe08a', size=52)
        return d, None
    # R3 frog well
    if name.startswith('wl_') or name == 'q3':
        cams = {'wl_wide': [(960, 540, 1.0)], 'wl_pan': [(700, 520, 1.5), (1200, 560, 1.4)], 'wl_kunjamma': [face_cam(KUNJAMMA, 1240, 1010, 0.62, z=3.0), (1150, 760, 1.8)],
                'wl_rim': [(WELL_X, WELL_TOP, 2.6)], 'q3': [(960, 540, 1.0)]}[name]
        if name == 'q3':
            return (lambda c: (wellcut_world(c, t, b, h=0), c.set_source_rgba(0, 0, 0, 0.55), c.paint(), q_overlay(c, [('WELL: 30 ft DEEP', '#ffffff'), ('DAY: UP 3 ft  •  NIGHT: DOWN 2 ft', '#7ab8ff'), ('WHICH DAY IS THE FROG OUT?', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        return (lambda c: well_world(c, t, b)), cams
    if name.startswith('wc_'):
        fx = (CUT_X0 + CUT_X1)/2
        if name == 'wc_depth':
            def d(c):
                wellcut_world(c, t, b, h=0)
                c.set_source_rgba(1, 1, 1, 1); c.set_line_width(6); y0, y1 = frog_y(30), frog_y(0)
                p = sprog(lt_, 0.3, 1.0); c.move_to(CUT_X0 - 160, y0); c.line_to(CUT_X0 - 160, y0 + (y1 - y0)*p); c.stroke()
                tagb(c, CUT_X0 - 160, (y0 + y1)/2, '30 ft', prog(lt_, 1.2, 0.3), '#ffd23f', size=56)
            return d, [(960, 560, 1.05)]
        if name == 'wc_frog':
            return (lambda c: wellcut_world(c, t, b, h=0, hop=abs(18*math.sin(t*3)) if (t % 3) < 1 else 0)), [(fx, frog_y(0) - 60, 3.0), (fx, frog_y(0) - 80, 2.4)]
        if name == 'wc_up':
            def d(c):
                h = 3*sprog(lt_, 0.4, 1.4); hop = abs(30*math.sin(clamp((lt_ - 0.4)/1.4)*math.pi*3)) if 0.4 < lt_ < 1.8 else 0
                wellcut_world(c, t, b, h=h, hop=hop)
                c.arc(300, 120, 60, 0, 2*math.pi); c.set_source_rgba(1, 0.85, 0.3, 1); c.fill()
                tagb(c, fx, frog_y(3) - 170, 'DAY: +3 ft', prog(lt_, 0.4, 0.3), '#ffd23f', size=44)
            return d, [(fx + 60, frog_y(2) - 40, 1.9)]
        if name == 'wc_down':
            def d(c):
                h = 3 - 2*sprog(lt_, 0.8, 1.6)
                wellcut_world(c, t, b, h=h, night=sprog(lt_, 0, 0.6), sleepy=True)
                tagb(c, fx, frog_y(3) - 170, 'NIGHT: −2 ft', prog(lt_, 0.6, 0.3), '#7ab8ff', size=44)
            return d, [(fx + 60, frog_y(2) - 40, 1.9)]
    if name in ('a3a', 'a3b'): return (lambda c: a3_2(c, t, lt_, st, name[-1], b)), None
    if name == 'wrong3':
        def d(c):
            red(c)
            tagb(c, W/2, 330, '"+1 ft A DAY, SO 30 DAYS"', prog(lt_, 0.4, 0.3), '#ffffff', size=54); xmark(c, 1520, 330, 46, prog(lt_, 1.2, 0.3))
            frog(c, W/2, 640, 1.6, t, hop=abs(30*math.sin(t*4)))
            tagb(c, W/2, 830, 'ON DAY 28 IT CLIMBS OUT BEFORE NIGHT', prog(lt_, 2.0, 0.3), '#3fe08a', size=50)
        return d, None
    # R4 oil
    if name.startswith('mk_') or name == 'q4':
        fR = face_cam(RAJU, *MK['R'])
        cams = {'mk_wide': [(960, 540, 1.0)], 'mk_pan': [(700, 600, 1.4), (1300, 640, 1.4)], 'mk_barrel': [(1330, 860, 2.4)], 'mk_cans': [(1560, 900, 2.8), (1500, 880, 2.2)],
                'mk_raju': [fR, (1100, 700, 1.7)], 'mk_meenu': [face_cam(MEENU, *MK['M'])], 'q4': [(960, 540, 1.0)]}[name]
        def d(c):
            market2_world(c, t, b)
            if name == 'mk_cans': marker(c, 1500, 760, 1); marker(c, 1630, 820, 2)
        if name == 'q4':
            return (lambda c: (market2_world(c, t, b), c.set_source_rgba(0, 0, 0, 0.55), c.paint(), q_overlay(c, [('ONLY A 5 L CAN AND A 3 L CAN', '#ffffff'), ('NO OTHER MARKS', '#ff8a7a'), ('MEASURE EXACTLY 4 LITRES', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        return d, cams
    if name == 'a4': return (lambda c: a4_2(c, t, t - b['t0'], b)), None
    if name == 'wrong4':
        def d(c):
            red(c)
            tagb(c, W/2, 330, '"5 − 3 = 2 ... THEN STUCK"', prog(lt_, 0.4, 0.3), '#ffffff', size=54); xmark(c, 1500, 330, 46, prog(lt_, 1.2, 0.3))
            can(c, 760, 860, 1.1, 5, 4); can(c, 1160, 860, 1.1, 3, 3)
            tagb(c, W/2, 960, 'THE 2 L LEFT OVER MAKES THE 1 L GAP', prog(lt_, 2.0, 0.3), '#3fe08a', size=48)
        return d, None
    # R5 wicks
    if name.startswith('ch_') or name == 'q5':
        if name in ('ch_wicks', 'ch_match', 'ch_uneven'):
            def d(c):
                card(c, 'card_blue')
                if name == 'ch_wicks':
                    wick(c, 360, 1700, 400, t=t, lab='A'); wick(c, 360, 1700, 640, t=t, lab='B')
                    tagb(c, W/2, 850, 'EACH WICK: 60 MINUTES', prog(lt_, 0.4, 0.3), '#ffd23f', size=56)
                elif name == 'ch_match':
                    matchbox(c, 700, 560, 2.0); tagb(c, 1350, 560, '+ 1 MATCHBOX', prog(lt_, 0.3, 0.3), '#ffffff', size=56)
                else:
                    wick(c, 260, 1660, 480, t=t, thick=26)
                    for k, (x, lab, col) in enumerate(((500, 'FAST', '#ff8a6a'), (960, 'SLOW', '#7ab8ff'), (1400, 'FAST', '#ff8a6a'))):
                        tagb(c, x, 640, lab, prog(lt_, 0.4 + k*0.5, 0.3), col, size=44)
                    tagb(c, W/2, 820, 'HALF THE LENGTH ≠ HALF THE TIME', prog(lt_, 2.2, 0.3), '#ffd23f', size=52)
            return d, None
        cx, cy, r = CLOCK
        cams = {'ch_wide': [(960, 540, 1.0)], 'ch_tower': [(960, 380, 1.7)], 'ch_velu': [face_cam(VELU, *CHV, z=3.4), (1330, 860, 2.4)], 'ch_clock': [(cx, cy, 3.4)], 'q5': [(960, 540, 1.0)]}[name]
        def d(c):
            church2_world(c, t, b)
            if name == 'ch_clock': tagb(c, cx, cy + r + 50, 'BROKEN', 1, '#ff8a6a', size=28)
        if name == 'q5':
            return (lambda c: (church2_world(c, t, b), c.set_source_rgba(0, 0, 0, 0.55), c.paint(), q_overlay(c, [('2 WICKS • EACH BURNS 60 MIN', '#ffffff'), ('THEY BURN UNEVENLY', '#ff8a7a'), ('MEASURE EXACTLY 45 MIN', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        return d, cams
    if name in ('a5a', 'a5b'): return (lambda c: a5_2(c, t, lt_, st, name[-1])), None
    if name == 'wrong5':
        def d(c):
            red(c)
            wick(c, 360, 1560, 380, t=t, thick=22)
            c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(6); c.set_dash([16, 10]); c.move_to(W/2 - 60, 300); c.line_to(W/2 - 60, 460); c.stroke(); c.set_dash([])
            tagb(c, W/2, 560, '"CUT IT IN HALF = 30 MIN"', prog(lt_, 0.4, 0.3), '#ffffff', size=52); xmark(c, 1500, 560, 46, prog(lt_, 1.2, 0.3))
            tagb(c, W/2, 740, 'BURN FROM BOTH ENDS: ALWAYS 30 MIN', prog(lt_, 2.2, 0.3), '#3fe08a', size=50)
        return d, None
    # R6 boats
    if name.startswith('rv_') or name == 'q6':
        mode = {'rv_lanes': 'race', 'rv_finish': 'finish', 'rv_top3': 'rest'}.get(name, 'rest')
        fK = face_cam(KUTTAN, 330, 905, 0.5, z=3.2)
        cams = {'rv_wide': [(960, 540, 1.0)], 'rv_pan': [(1300, 640, 1.5), (800, 640, 1.4)], 'rv_boats': [(1250, 800, 1.6), (1250, 780, 1.3)], 'rv_lanes': [(1200, 880, 1.25)],
                'rv_kuttan': [fK, (330, 760, 2.0)], 'rv_finish': [(1500, 880, 1.6)], 'rv_top3': [(1250, 780, 1.3)], 'rv_meenu': [face_cam(MEENU, 150, 1000, 0.5, z=3.0), (300, 820, 1.8)],
                'q6': [(960, 540, 1.0)]}[name]
        def d(c):
            river2_world(c, t, b, mode)
            if name == 'rv_boats': tagb(c, 1250, 600, '25 SNAKE BOATS', 1, '#ffd23f', size=34)
            if name == 'rv_lanes': tagb(c, 1200, 640, 'MAX 5 BOATS PER RACE', 1, '#ffd23f', size=34)
            if name == 'rv_finish': tagb(c, 1500, 610, 'NO STOPWATCH – ONLY THE ORDER', 1, '#ffffff', size=28)
            if name == 'rv_top3':
                for k in range(3): tagb(c, 1050 + k*200, 610, f'{k + 1}?', 1, '#ffd23f', size=40)
        if name == 'q6':
            return (lambda c: (river2_world(c, t, b), c.set_source_rgba(0, 0, 0, 0.55), c.paint(), q_overlay(c, [('25 BOATS • 5 PER RACE', '#ffffff'), ('NO STOPWATCH: ONLY THE ORDER', '#ff8a7a'), ('FEWEST RACES FOR THE TOP 3?', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        return d, cams
    if name in ('a6a', 'a6b', 'a6c'): return (lambda c: a6_2(c, t, lt_, st, name[-1])), None
    if name == 'wrong6':
        def d(c):
            red(c)
            tagb(c, W/2, 330, '"6 RACES: TAKE THE TOP 3 OF RACE 6"', prog(lt_, 0.4, 0.3), '#ffffff', size=52); xmark(c, 1700, 330, 46, prog(lt_, 1.2, 0.3))
            for k in range(3): chundan(c, 700 + k*300, 620, 0.42, f'A{k + 1}', t=t, flag=GROUP_COL[0])
            tagb(c, W/2, 820, '2nd AND 3rd CAN BOTH BE IN GROUP A!', prog(lt_, 2.0, 0.3), '#3fe08a', size=50)
        return d, None
    if name == 'score': return (lambda c: score_card(c, t, lt_)), None
    if name == 'sub': return (lambda c: sub_card(c, t, lt_)), None
    raise KeyError(name)
