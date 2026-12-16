# ====================================================================== Hard Malayalam Riddles #10 (worlds, props, cards, shots) — ALL on-screen text Malayalam
import rbgs2, rbgs3, rbgs4
from rbgs4 import BR_Y
from chars import SHIBU, THOMAS, SAJEEV, VINOD, FAIZAL, KUNJAMMA, SARASWATHI, KUNJAPPAN, BABU
import mlpatch

def ftext(ctx, s, x, y, size, col='#ffffff', alpha=1.0, outline_=True, align='c', maxw=1800):
    """outlined Malayalam text (Manjari via mltext); y = baseline"""
    w = text_w(ctx, s, size)
    if w > maxw: size *= maxw/w
    return mlpatch.text(ctx, s, x, y, size, col, align=align, alpha=alpha, stroke=(0.03, 0.03, 0.08) if outline_ else None)

def poses_for2(b, who):
    if who in ('A', 'M'): return poses_for(b, who)
    sp = b['spk']
    return dict(expr='smile' if sp == who else 'neutral', arm_r='point' if sp == who else 'down', arm_l='hip')

def P_(ctx, b, t, who, spec, x, y, s, face, **kw):
    po = poses_for2(b, who); po['face'] = face; po['talk'] = talk_of(b, who, t); po.update(kw)
    human(ctx, x, y, s, spec, po, t)

def meenu(ctx, b, t, x, y, s, face=1, expr=None, **kw):
    pm = poses_for(b, 'M'); pm['face'] = face; pm['talk'] = talk_of(b, 'M', t)
    if expr and b['spk'] == 'M': pm['expr'] = expr
    pm.update(kw); human(ctx, x, y, s, MEENU, pm, t)

def board(ctx, x, y, w, h, s, bg='#8a2a1a', fg='#fff4d8', size=56):
    rrect(ctx, x - w/2, y - h/2, w, h, 14); ctx.set_source(lin(ctx, 0, y - h/2, 0, y + h/2, [(0, bg), (1, dk(bg, 0.35))])); ctx.fill()
    rrect(ctx, x - w/2 + 10, y - h/2 + 10, w - 20, h - 20, 10); ctx.set_source_rgba(0.95, 0.85, 0.6, 1); ctx.set_line_width(4); ctx.stroke()
    ftext(ctx, s, x, y + size*0.36, size, fg, outline_=False, maxw=w - 40)

# ------------------------------------------------------------------ studio / title / end cards (Malayalam)
def studio_world(ctx, t, b, lt_=0.0):
    rbgs.paint(ctx, 'studio')
    ftext(ctx, 'കടങ്കഥ സമയം', 980, 262, 62, '#f6f2e0', outline_=False)
    ftext(ctx, '6 കടുകട്ടി കടങ്കഥകൾ', 980, 350, 46, '#ffd23f', outline_=False)
    for k, (x, y, s) in ST.items():
        po = poses_for(b, k); po['face'] = 1 if k == 'A' else -1; po['talk'] = talk_of(b, k, t)
        human(ctx, x, y, s, ARJUN if k == 'A' else MEENU, po, t)

def title_card(ctx, t, lt_):
    rbgs.paint(ctx, 'studio'); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.55); ctx.paint()
    human(ctx, 380, 1080, 0.85, ARJUN, dict(face=1, arm_l='chin', expr='smug'), t)
    human(ctx, 1560, 1080, 0.85, MEENU, dict(face=-1, arm_l='chips', arm_r='eat', expr='smile'), t)
    s = 1 + 0.03*sprog(lt_, 0, 4)
    ctx.save(); ctx.translate(W/2, 380); ctx.scale(s, s)
    ftext(ctx, 'കടുകട്ടി കടങ്കഥകൾ', 0, 0, 120, '#ffffff', alpha=prog(lt_, 0.1, 0.3), maxw=1100)
    ftext(ctx, '#10', 0, 190, 170, '#ffd23f', alpha=prog(lt_, 0.4, 0.3)); ctx.restore()
    tagb(ctx, W/2, 780, '6% പേർക്ക് മാത്രം', prog(lt_, 1.0, 0.4), '#1a1a1a', bg='#ffd23f', size=58)

def score_card(ctx, t, lt_):
    rbgs.paint(ctx, 'studio'); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.6); ctx.paint()
    ftext(ctx, 'എത്രയെണ്ണം ശരിയായി?', W/2, 230, 88, '#ffffff', alpha=prog(lt_, 0.1, 0.3))
    for k in range(6):
        x = W/2 - 5*120 + k*240; p = prog(lt_, 0.6 + k*0.25, 0.3)
        ctx.arc(x, 470, 80, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2a6ae8', p)); ctx.fill()
        text(ctx, str(k + 1), x, 495, 76, '#ffffff', alpha=p)
    tagb(ctx, W/2, 700, 'സ്കോർ കമന്റ് ചെയ്യൂ: _ / 6', prog(lt_, 2.4, 0.3), '#1a1a1a', bg='#ffd23f', size=58)
    rrect(ctx, 460, 830, 1000, 150, 26); ctx.set_source_rgba(1, 1, 1, 0.95*prog(lt_, 3.0, 0.3)); ctx.fill()
    if lt_ > 3.0:
        text(ctx, 'കമന്റ് ചേർക്കൂ...', 520, 885, 34, '#10a9a9a', align='l')
        parts = ['', '5/6', '5/6 കിട്ടി!']; n = int(clamp((lt_ - 3.3)/1.2)*2.999)
        if parts[n]: text(ctx, parts[n], 520, 955, 56, '#222222', align='l')

def sub_card(ctx, t, lt_):
    rbgs.paint(ctx, 'studio'); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.55); ctx.paint()
    human(ctx, 420, 1080, 0.85, ARJUN, dict(face=1, arm_r='wave', expr='smile'), t)
    human(ctx, 1500, 1080, 0.85, MEENU, dict(face=-1, arm_l='chips', arm_r='wave', expr='laugh'), t)
    ftext(ctx, 'കൂടുതൽ കടങ്കഥകൾക്ക് സബ്സ്ക്രൈബ് ചെയ്യൂ!', W/2, 260, 70, '#ffffff', alpha=prog(lt_, 0.1, 0.3), maxw=1500)
    pp = 1 + 0.06*math.sin(t*7); sub = lt_ > 2.4
    ctx.save(); ctx.translate(W/2, 520); ctx.scale(pp, pp)
    rrect(ctx, -280, -80, 560, 160, 80); ctx.set_source_rgba(*hexc('#555555' if sub else '#e62117')); ctx.fill()
    ctx.select_font_face('Poppins ExtraBold', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(64)
    s_ = 'Subscribed' if sub else 'Subscribe'; e = ctx.text_extents(s_)
    ctx.move_to(-e.width/2 - e.x_bearing, 24); ctx.set_source_rgba(1, 1, 1, 1); ctx.show_text(s_); ctx.new_path(); ctx.restore()
    p = prog(lt_, 1.6, 0.5)
    if p > 0:
        yy = lerp(800, 560, sprog(lt_, 1.6, 0.6)) + 20*prog(lt_, 2.3, 0.15)
        ctx.arc(W/2 + 150, yy, 46, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f3c39a')); ctx.fill()
    ftext(ctx, 'എല്ലാ ദിവസവും പുതിയ രഹസ്യങ്ങൾ', W/2, 770, 52, '#ffd23f', alpha=prog(lt_, 1.0, 0.3))

# ------------------------------------------------------------------ wrong cards
def red(ctx):
    card(ctx, 'card_red'); ftext(ctx, 'എന്തുകൊണ്ട് പലരും തെറ്റിക്കുന്നു?', W/2, 160, 62, '#ff8a7a')

def wrong_lines(lines, xm=None):
    def d(c, lt_):
        red(c)
        for k, (s, col, at) in enumerate(lines):
            tagb(c, W/2, 340 + k*170, s, prog(lt_, at, 0.3), col, size=54)
        if xm: xmark(c, xm, 340, 46, prog(lt_, 1.2, 0.3))
    return d

def q_overlay(ctx, lines, lt_):
    for k, (s, col) in enumerate(lines):
        tagb(ctx, W/2, 340 + k*110, s, prog(lt_, 0.3 + 0.35*k, 0.3), col, size=50)

def dimq(c): c.set_source_rgba(0, 0, 0, 0.58); c.paint()


# ====================================================================== #10 worlds
def radh(x, y, r0, r1, stops): return rad(x, y, r0, r1, [(o, tuple(hexc(c)) if isinstance(c, str) else c) for o, c in stops])
def poly(ctx, pts):
    ctx.move_to(*pts[0])
    for q in pts[1:]: ctx.line_to(*q)
    ctx.close_path()

def PT(b, who): return dict(arm_l='point', arm_r='hip') if b['spk'] == who else {}

# ------------------------------------------------------------------ R1 hill race in Munnar
def race10(ctx):
    rbgs4.munnar(ctx)
    board(ctx, 1562, 104, 290, 62, 'തേയില ഫാക്ടറി', bg='#1a6a3a', size=34)
    # valley mist + bushes before the road
    ctx.rectangle(0, 640, W, 160); ctx.set_source(lin(ctx, 0, 640, 0, 800, [(0, (0.8, 0.95, 0.85, 0.0)), (1, (0.75, 0.9, 0.8, 0.45))])); ctx.fill()
    rnd = random.Random(8)
    for k in range(70):
        x = rnd.uniform(-20, W + 20); r = rnd.uniform(34, 58); y = 800 - rnd.uniform(0, 14)
        ctx.arc(x, y, r, 0, 2*math.pi); ctx.set_source(radh(x - r*0.3, y - r*0.4, r*0.1, r, [(0, '#7ac85a'), (1, '#1e6a2c')])); ctx.fill()
    # road
    ctx.rectangle(0, 800, W, 280); ctx.set_source(lin(ctx, 0, 800, 0, H, [(0, '#6a6e78'), (1, '#3a3d46')])); ctx.fill()
    for k in range(500):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(806, H), rnd.uniform(1, 2.4), 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, rnd.uniform(0.03, 0.10)); ctx.fill()
    for k in range(32):   # kerb stones
        ctx.rectangle(k*60, 792, 60, 20); ctx.set_source_rgba(*hexc('#f4f4f0' if k % 2 else '#c8302a')); ctx.fill()
    ctx.rectangle(0, 812, W, 6); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    for k in range(26):   # bunting
        x = k*78; y = 560 + 16*math.sin(k*0.8); ctx.move_to(x, y); ctx.line_to(x + 60, 560 + 16*math.sin(k*0.8 + 0.6)); ctx.line_to(x + 30, y + 46); ctx.close_path()
        ctx.set_source_rgba(*hexc(['#e84a4a', '#ffd23f', '#3fc76a', '#2a6ae8'][k % 4])); ctx.fill()
rbgs.BUILDERS['race10'] = race10

def trophy(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sd in (-1, 1): ctx.arc(sd*62, -120, 34, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d8a020')); ctx.set_line_width(12); ctx.stroke()
    ctx.move_to(-70, -180); ctx.line_to(70, -180); ctx.curve_to(66, -80, 30, -56, 14, -50); ctx.line_to(14, -20); ctx.line_to(-14, -20); ctx.line_to(-14, -50); ctx.curve_to(-30, -56, -66, -80, -70, -180); ctx.close_path()
    ctx.set_source(lin(ctx, -70, 0, 70, 0, [(0, '#b07a10'), (0.35, '#fff0a0'), (1, '#c88a14')])); ctx.fill()
    rrect(ctx, -46, -22, 92, 26, 6); ctx.set_source_rgba(*hexc('#5a3818')); ctx.fill(); text(ctx, '1', 0, -96, 56, '#8a5a08'); ctx.restore()

RY = 1030
def ra_world(ctx, t, b, lt_=0.0, xs=None, ranks=False, run=True, cup=0.0):
    """xs: dict SH, SJ, M, V, F -> x"""
    rbgs.paint(ctx, 'race10')
    if run:   # scrolling lane dashes
        for k in range(10):
            x = ((k*260 - t*520) % 2600) - 260; rrect(ctx, x, 930, 130, 12, 5); ctx.set_source_rgba(1, 1, 1, 0.75); ctx.fill()
        for k in range(14):
            x = ((k*200 - t*900) % 2800) - 300; rrect(ctx, x, 862 + (k*53) % 180, 90, 4, 2); ctx.set_source_rgba(1, 1, 1, 0.16); ctx.fill()
    xs = xs or dict(SH=1420, SJ=1160, V=900, F=640, M=380)
    for key, spec in (('SH', SHIBU), ('SJ', SAJEEV), ('V', VINOD), ('F', FAIZAL), ('M', MEENU)):
        x = xs[key]; y = RY + (14 if key == 'M' else -8*(key in ('SJ', 'F')))
        po = dict(face=1, walk=1.0 if run else 0.0, lean=0.10 if run else 0.0, expr='neutral', arm_l='down', arm_r='down')
        if key == 'M': po.update(talk=talk_of(b, 'M', t), expr='laugh' if b['spk'] == 'M' else 'smile')
        if key == 'M' and b['spk'] == 'M': po['arm_r'] = 'up'
        if key == 'SJ' and ranks == 'post': po['expr'] = 'shock'
        bob = 9*abs(math.sin(t*9 + x*0.01)) if run else 0
        human(ctx, x, y - bob, 0.50, spec, po, t*1.7)
    if ranks:
        order = sorted(xs.items(), key=lambda kv: -kv[1])
        for k, (key, x) in enumerate(order[:3]): marker(ctx, x, RY - 520, k + 1, prog(lt_, 0.2 + k*0.2, 0.3))
    if cup > 0:
        mx = xs['M']
        ctx.save(); ctx.translate(mx - 260, 470); sc = back(min(1, cup)); ctx.scale(sc, sc)
        for (dx, dy, r) in ((0, 0, 105), (-70, 20, 70), (70, 20, 72), (130, 110, 22), (165, 150, 12)): ctx.new_sub_path(); ctx.arc(dx, dy, r, 0, 2*math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill(); trophy(ctx, 0, 86, 0.82); ctx.restore()

PRE = dict(SH=1400, SJ=1100, M=800, V=480, F=240); POST = dict(SH=1400, SJ=800, M=1110, V=480, F=240)
def a1_10(ctx, t, lt_, step):
    rbgs.paint(ctx, 'race10'); ctx.set_source_rgba(0.01, 0.02, 0.08, 0.80); ctx.paint()
    ftext(ctx, ['മറികടക്കുന്നതിനു മുൻപ്', 'മീനുവിന് കിട്ടിയത് സജീവിന്റെ സ്ഥാനം'][step], W/2, 130, 62, '#ffd23f')
    X = (1460, 960, 460); labs = ('1', '2', '3')
    for k in range(3):
        rrect(ctx, X[k] - 190, 850, 380, 120, 16); ctx.set_source(lin(ctx, 0, 850, 0, 970, [(0, '#2a4a9a'), (1, '#142450')])); ctx.fill()
        ctx.set_source_rgba(*hexc('#ffd23f' if k == 1 and step == 1 and lt_ > 5 else '#7a9ae8')); ctx.set_line_width(5); rrect(ctx, X[k] - 190, 850, 380, 120, 16); ctx.stroke()
        text(ctx, labs[k], X[k], 940, 84, '#ffffff')
    f = sprog(lt_, 0.8, 1.8) if step == 1 else 0.0
    mx = lerp(X[2], X[1], f); sx = lerp(X[1], X[2], f)
    for x, spec, nm, ap, yy in ((X[0], SHIBU, 'ഷിബു', 0.4, 0), (sx, SAJEEV, 'സജീവ്', 1.3 if step == 0 else 0, 0), (mx, MEENU, 'മീനു', 2.4 if step == 0 else 0, 36*math.sin(math.pi*f))):
        p = prog(lt_, ap, 0.3) if step == 0 else 1
        if p <= 0: continue
        human(ctx, x, 852 + yy, 0.62, spec, dict(face=1, expr='smile' if spec is MEENU else ('shock' if spec is SAJEEV and step else 'neutral'), walk=1.0 if 0 < f < 1 else 0.0), t*1.5)
        tagb(ctx, x, 250, nm, p, '#ffd23f' if spec is MEENU else '#ffffff', size=40)
    if step == 1: green_box(ctx, W/2, 1010, 'ഉത്തരം – രണ്ടാം സ്ഥാനം', prog(lt_, 7.4, 0.35), 50)

# ------------------------------------------------------------------ R2 nine Karthika lamps
def yard10(ctx):
    rbgs2.well(ctx)
    ctx.rectangle(0, 0, W, H); ctx.set_source(lin(ctx, 0, 0, 0, H, [(0, (0.05, 0.03, 0.22, 0.86)), (0.6, (0.12, 0.06, 0.26, 0.72)), (1, (0.06, 0.03, 0.14, 0.66))])); ctx.fill()
    rnd = random.Random(4)
    for k in range(110): ctx.arc(rnd.uniform(0, W), rnd.uniform(0, 330), rnd.uniform(1, 2.6), 0, 2*math.pi); ctx.set_source_rgba(1, 1, 0.9, rnd.uniform(0.3, 0.9)); ctx.fill()
    glow(ctx, 1020, 150, 220, (0.9, 0.93, 1), 0.4); ctx.arc(1020, 150, 58, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f6f2dc')); ctx.fill()     # full moon (Karthika)
    for (x, y, r) in ((1310, 600, 150), (1510, 600, 170), (1710, 600, 150)): glow(ctx, x, y, r, (1, 0.7, 0.25), 0.55)
    for (x, y, w, h) in ((1262, 575, 88, 78), (1660, 575, 88, 78), (1440, 560, 118, 148)):
        ctx.rectangle(x, y, w, h); ctx.set_source_rgba(1, 0.78, 0.35, 0.85); ctx.fill()
        ctx.rectangle(x + w/2 - 3, y, 6, h); ctx.set_source_rgba(0.3, 0.16, 0.06, 0.9); ctx.fill()
    for k in range(13):   # small clay lamps along the veranda
        x = 1150 + k*58; glow(ctx, x, 716, 34, (1, 0.7, 0.2), 0.7); ellipse(ctx, x, 724, 12, 5); ctx.set_source_rgba(*hexc('#b4583a')); ctx.fill()
        ellipse(ctx, x, 713, 4, 9); ctx.set_source_rgba(1, 0.9, 0.5, 1); ctx.fill()
rbgs.BUILDERS['yard10'] = yard10

def flame(ctx, x, y, s, t):
    fl = 1 + 0.12*math.sin(t*11 + x); sw = 3*math.sin(t*7 + x*0.3)
    glow(ctx, x, y - 14*s, 78*s, (1, 0.72, 0.22), 0.55 + 0.08*math.sin(t*9 + x))
    for k, (w, h, c) in enumerate(((10, 34, '#ff8a1a'), (7, 25, '#ffd23f'), (3.5, 14, '#fff8d0'))):
        ctx.move_to(x - w*s, y); ctx.curve_to(x - w*s*1.1, y - h*s*0.5, x + sw*s*0.4, y - h*s*0.7, x + sw*s, y - h*s*fl); ctx.curve_to(x + w*s*0.8, y - h*s*0.6, x + w*s*1.1, y - h*s*0.3, x + w*s, y); ctx.close_path()
        ctx.set_source_rgba(*hexc(c)); ctx.fill()

def vilakku(ctx, x, y, s, t):
    """brass nilavilakku, (x,y) = base"""
    ellipse(ctx, x, y, 44*s, 12*s); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    br = [(0, '#7a4e10'), (0.4, '#ffe08a'), (1, '#9a6a18')]
    for (w0, w1, y0, y1) in ((40, 30, 0, -10), (26, 12, -10, -24), (8, 8, -24, -62), (14, 14, -62, -70), (8, 8, -70, -92), (14, 34, -92, -108)):
        ctx.move_to(x - w0*s, y + y0*s); ctx.line_to(x - w1*s, y + y1*s); ctx.line_to(x + w1*s, y + y1*s); ctx.line_to(x + w0*s, y + y0*s); ctx.close_path(); ctx.set_source(lin(ctx, x - 40*s, 0, x + 40*s, 0, br)); ctx.fill()
    ellipse(ctx, x, y - 108*s, 34*s, 8*s); ctx.set_source_rgba(*hexc('#5a3a0c')); ctx.fill()
    for dx in (-20, 20): flame(ctx, x + dx*s, y - 106*s, 0.6*s, t)
    flame(ctx, x, y - 106*s, 0.95*s, t)

LG = [(1240 + (c - 1)*(118 + 16*r), 838 + r*88 + r*r*6, 0.62 + 0.10*r) for r in range(3) for c in range(3)]
def lm_world(ctx, t, b, lt_=0.0, pop=False):
    rbgs.paint(ctx, 'yard10')
    ellipse(ctx, 1240, 935, 360, 150); ctx.set_source(rad(1240, 935, 20, 360, [(0, (1, 0.65, 0.2, 0.35)), (1, (1, 0.6, 0.2, 0.0))])); ctx.fill()
    if b['spk'] == 'M' or 'lm_two' in b['shots']: meenu(ctx, b, t, 880, 1070, 0.62, 1, expr='shock')
    P_(ctx, b, t, 'KJ', KUNJAMMA, 1660, 1066, 0.66, -1, **PT(b, 'KJ'))
    for k, (x, y, s) in enumerate(LG):
        if pop and lt_ < 0.2 + k*0.12: continue
        vilakku(ctx, x, y, s, t)

GX, GY, GS = 720, 290, 195
def gp(p): return (GX + p[0]*GS, GY + p[1]*GS)
NINE = [(0, 0), (0, 3), (3, 0), (0, 0), (2, 2)]
def kolam(ctx, pts, fr, col='#ffffff'):
    """draw polyline with total progress fr in segments (0..n)"""
    for i in range(len(pts) - 1):
        f = clamp(fr - i)
        if f <= 0: break
        a, b_ = gp(pts[i]), gp(pts[i + 1]); q = (lerp(a[0], b_[0], f), lerp(a[1], b_[1], f))
        for w, al in ((30, 0.18), (15, 1.0)):
            ctx.move_to(*a); ctx.line_to(*q); ctx.set_source_rgba(*hexc(col, al)); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        if f < 1: ctx.arc(q[0], q[1], 16, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
        if f >= 1:
            t_ = (0.83, 0.83, 0.17, 0.25)[i] if pts is NINE else 0.25
            marker(ctx, lerp(a[0], b_[0], t_), lerp(a[1], b_[1], t_), i + 1, 1)
def ninecard(ctx, t, pts, fr, box=True, left=None):
    card(ctx, 'card')
    if box:
        ctx.set_dash([16, 12]); rrect(ctx, GX - 70, GY - 70, 2*GS + 140, 2*GS + 140, 24); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(4); ctx.stroke(); ctx.set_dash([])
    if pts: kolam(ctx, pts, fr)
    for r in range(3):
        for c in range(3):
            x, y = gp((c, r))
            ctx.arc(x, y, 34, 0, 2*math.pi); ctx.set_source(radh(x - 10, y - 12, 4, 36, [(0, '#ffe9a0'), (1, '#9a6a18')])); ctx.fill()
            ctx.arc(x, y, 22, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#5a3a0c')); ctx.fill(); flame(ctx, x, y + 12, 1.05, t)

def a2_10(ctx, t, lt_, step):
    fr = {0: sprog(lt_, 4.0, 2.2), 1: 1 + sprog(lt_, 0.6, 2.2), 2: 2 + sprog(lt_, 0.5, 2.0) + sprog(lt_, 4.0, 1.8)}[step]
    ninecard(ctx, t, NINE, fr)
    ftext(ctx, ['വര ചതുരത്തിന് പുറത്തേക്ക് പോകാം!', 'വര 2: ചരിഞ്ഞ് മുകളിലേക്ക്', 'വര 3: മുകളിലെ വരി, വര 4: കോണോടു കോൺ'][step], W/2, 125, 56, '#ffd23f')
    if step == 0: tagb(ctx, 420, 850, 'പുറത്തേക്ക്!', prog(lt_, 6.0, 0.3), '#7aff8a', size=44)
    if step == 1: tagb(ctx, 1560, 300, 'ഇവിടെയും പുറത്ത്!', prog(lt_, 2.9, 0.3), '#7aff8a', size=44)
    if step == 2: green_box(ctx, W/2, 985, '4 വര – 9 വിളക്കും തൊട്ടു!', prog(lt_, 6.6, 0.35), 56)

# ------------------------------------------------------------------ R3 the mixed-up tablets
OR_, PU_ = '#ff9a3a', '#a86aff'
def tablet(ctx, x, y, r, half=0, ring=None, rot=0.0):
    """half: 0 whole, -1 left half, 1 right half"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    def path():
        if half == 0: ctx.new_path(); ctx.arc(0, 0, r, 0, 2*math.pi)
        elif half < 0: ctx.new_path(); ctx.arc(0, 0, r, math.pi/2, 1.5*math.pi); ctx.close_path()
        else: ctx.new_path(); ctx.arc(0, 0, r, -math.pi/2, math.pi/2); ctx.close_path()
    ctx.save(); ctx.translate(r*0.06, r*0.12); path(); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill(); ctx.restore()
    path(); ctx.set_source(radh(-r*0.3, -r*0.35, r*0.1, r*1.05, [(0, '#f0d8a0'), (0.6, '#c09050'), (1, '#7a5020')])); ctx.fill()
    if half == 0: ctx.move_to(0, -r*0.8); ctx.line_to(0, r*0.8); ctx.set_source_rgba(0.35, 0.2, 0.05, 0.5); ctx.set_line_width(r*0.07); ctx.stroke()
    if ring: path(); ctx.set_source_rgba(*hexc(ring)); ctx.set_line_width(r*0.14); ctx.stroke()
    ctx.restore()

def bottle(ctx, x, y, s, lab, col):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 2, 66, 12); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    ctx.move_to(-56, 0); ctx.line_to(-56, -120); ctx.curve_to(-56, -146, -30, -146, -30, -160); ctx.line_to(30, -160); ctx.curve_to(30, -146, 56, -146, 56, -120); ctx.line_to(56, 0); ctx.close_path()
    ctx.set_source(lin(ctx, -56, 0, 56, 0, [(0, '#5a2e0c'), (0.35, '#c87a30'), (1, '#4a2208')])); ctx.fill()
    rrect(ctx, -34, -184, 68, 28, 6); ctx.set_source(lin(ctx, -34, 0, 34, 0, [(0, '#e8e8e8'), (1, '#8a8a90')])); ctx.fill()
    ctx.rectangle(-56, -108, 112, 72); ctx.set_source_rgba(*hexc('#fff6e0')); ctx.fill(); ctx.rectangle(-56, -108, 112, 12); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ftext(ctx, lab, 0, -52, 34, dk(col, 0.35), outline_=False, maxw=100)
    ctx.rectangle(-46, -128, 8, 120); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill(); ctx.restore()

TY = 830
def tb_world(ctx, t, b, lt_=0.0, dark=0.0, fall=-1.0):
    rbgs.paint(ctx, 'room')
    # hanging bulb
    ctx.move_to(1000, 0); ctx.line_to(1000, 120); ctx.set_source_rgba(0.1, 0.1, 0.12, 1); ctx.set_line_width(5); ctx.stroke()
    if dark < 0.5: glow(ctx, 1000, 150, 620, (1, 0.8, 0.45), 0.5)
    ctx.arc(1000, 148, 28, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff2b0' if dark < 0.5 else '#5a5a50')); ctx.fill()
    P_(ctx, b, t, 'SW', SARASWATHI, 830, 1074, 0.74, 1, **({'expr': 'scared'} if dark > 0.5 else {}))
    if b['spk'] == 'M' or 'tb_two' in b['shots']: meenu(ctx, b, t, 1690, 1078, 0.72, -1, expr='shock')
    # table
    for x in (1070, 1470): ctx.rectangle(x - 12, TY, 24, H - TY); ctx.set_source(lin(ctx, x - 12, 0, x + 12, 0, [(0, '#6a4020'), (1, '#3a200c')])); ctx.fill()
    rrect(ctx, 1030, TY - 8, 480, 34, 8); ctx.set_source(lin(ctx, 0, TY - 8, 0, TY + 26, [(0, '#a8703a'), (1, '#5a3414')])); ctx.fill()
    rrect(ctx, 1050, TY + 26, 440, 40, 4); ctx.set_source_rgba(*hexc('#6a4020')); ctx.fill()
    if fall < 0:
        bottle(ctx, 1150, TY - 6, 0.95, 'ശക്തി', OR_); bottle(ctx, 1300, TY - 6, 0.95, 'ബുദ്ധി', PU_)
        for k in range(4): tablet(ctx, 1405 + (k % 2)*36, TY - 16 - (k//2)*20, 15)
    else:
        bottle(ctx, 1150, TY - 6, 0.95, 'ശക്തി', OR_); bottle(ctx, 1300, TY - 6, 0.95, 'ബുദ്ധി', PU_)
        for k in range(4):
            f = clamp(fall*1.4 - k*0.12); x = 1405 + (k % 2)*36 + f*(60*(k - 1.5)); y = lerp(TY - 16 - (k//2)*20, 1040 - 14*(k % 2), f*f)
            tablet(ctx, x, y, 17, rot=f*9 + k)
    if dark > 0: ctx.set_source_rgba(0.01, 0.01, 0.06, 0.66*dark); ctx.paint()

def tb_rule(ctx, t, lt_):
    card(ctx, 'card'); ftext(ctx, 'ഓരോ ദിവസവും', W/2, 150, 76, '#ffd23f', alpha=prog(lt_, 0.05, 0.3))
    for k, (x, lab, col) in enumerate(((560, 'ശക്തി', OR_), (1360, 'ബുദ്ധി', PU_))):
        p = prog(lt_, 0.2 + k*0.5, 0.3)
        if p > 0: bottle(ctx, x - 130, 720, 2.1*back(p), lab, col); tablet(ctx, x + 130, 640, 78*back(p), ring=col); tagb(ctx, x, 840, lab + ' 1', p, '#ffffff', size=58)
    ftext(ctx, '+', W/2, 640, 150, '#ffffff')
    tagb(ctx, W/2, 980, 'കൂടാനും കുറയാനും പാടില്ല', prog(lt_, 1.6, 0.3), '#ff8a7a', size=46)

def tb_plate(ctx, t, lt_):
    rbgs.paint(ctx, 'room'); ctx.set_source_rgba(0.02, 0.01, 0.06, 0.72); ctx.paint()
    glow(ctx, W/2, 600, 700, (1, 0.8, 0.45), 0.35)
    ellipse(ctx, W/2, 650, 620, 285); ctx.set_source_rgba(0, 0, 0, 0.4); ctx.fill()
    for rr, st_ in ((600, [(0, '#fff0b0'), (0.5, '#c89a3a'), (1, '#7a5210')]), (540, [(0, '#b07a20'), (0.5, '#e8c060'), (1, '#a87018')])):
        ellipse(ctx, W/2, 620, rr, rr*0.45); ctx.set_source(lin(ctx, W/2 - rr, 400, W/2 + rr, 840, st_)); ctx.fill()
    for k, (x, y, r_) in enumerate(((640, 600, 0.4), (850, 700, 1.9), (1080, 580, 2.7), (1290, 690, 0.9))):
        tablet(ctx, x, y, 84, rot=r_)
        ftext(ctx, '?', x, y - 120 + 8*math.sin(t*4 + k), 110, '#ffd23f', alpha=prog(lt_, 0.3 + k*0.2, 0.25))
    ftext(ctx, 'ഏതാണ് ശക്തി? ഏതാണ് ബുദ്ധി?', W/2, 150, 72, '#ffffff', alpha=prog(lt_, 0.2, 0.3))

def a3_10(ctx, t, lt_, step):
    card(ctx, 'card_green')
    ftext(ctx, ['നാലും കൃത്യം പകുതിയാക്കുക', 'ഇന്ന്: ഓരോന്നിന്റെയും പകുതി', 'നാളെ: ബാക്കി പകുതി'][step], W/2, 125, 62, '#ffd23f')
    cols = (OR_, PU_, OR_, PU_)
    if step == 0:
        for k in range(4):
            x = 390 + k*380; tk = 0.7 + k*0.45; f = sprog(lt_, tk + 0.25, 0.4)
            if f <= 0: tablet(ctx, x, 560, 130)
            else: tablet(ctx, x - 34*f, 560, 130, -1); tablet(ctx, x + 34*f, 560, 130, 1)
            kp = clamp((lt_ - tk)/0.3)
            if 0 < kp and f < 1:   # knife
                ky = lerp(120, 560, kp); ctx.move_to(x - 6, ky - 250); ctx.line_to(x + 6, ky - 250); ctx.line_to(x + 5, ky + 100); ctx.line_to(x - 5, ky + 120); ctx.close_path(); ctx.set_source(lin(ctx, x - 6, 0, x + 6, 0, [(0, '#ffffff'), (1, '#8a90a0')])); ctx.fill()
        tagb(ctx, W/2, 860, '4 ഗുളിക = 8 പകുതി', prog(lt_, 2.9, 0.3), '#ffffff', size=54)
        return
    for i, (x0, lab) in enumerate(((500, 'ഇന്ന്'), (1420, 'നാളെ'))):
        on = i == 0 or step == 2
        rrect(ctx, x0 - 400, 210, 800, 640, 28); ctx.set_source_rgba(1, 1, 1, 0.10 if on else 0.04); ctx.fill()
        ftext(ctx, lab, x0, 290, 60, '#ffffff', alpha=1 if on else 0.4)
        st0 = 0.4 if i == 0 and step == 1 else (0.3 if i == 1 and step == 2 else -9)
        if i == 1 and step == 1:
            for k in range(4): tablet(ctx, x0 - 270 + k*180, 450, 70, 1)
            continue
        join = sprog(lt_, 4.2, 0.7) if st0 > 0 else 1.0
        for k in range(4):
            p = prog(lt_, st0 + k*0.45, 0.35) if st0 > 0 else 1
            if p <= 0: continue
            hx = x0 - 270 + k*180; tx = x0 + (-190 if k % 2 == 0 else 190) + (-5 if k < 2 else 5); ty = 560
            hf = (-1 if k < 2 else 1) if join > 0.5 else (-1 if i == 0 else 1)
            tablet(ctx, lerp(hx, tx, join), lerp(450, ty, join), lerp(70, 105, join)*back(min(1, p)), hf, ring=cols[k] if join > 0.1 else None)
        pj = prog(join, 0.9, 0.1) if st0 > 0 else 1
        for xx, lb, cc in ((x0 - 190, 'ശക്തി = 1', OR_), (x0 + 190, 'ബുദ്ധി = 1', PU_)): tagb(ctx, xx, 760, lb, pj, cc, size=44)
    if step == 2: green_box(ctx, W/2, 970, 'ഉത്തരം – എല്ലാം പകുതിയാക്കുക', prog(lt_, 5.6, 0.35), 56)

# ------------------------------------------------------------------ R4 the gnawed chess board (village reading room)
def lib10(ctx):
    ctx.rectangle(0, 0, W, H); ctx.set_source(lin(ctx, 0, 0, 0, 760, [(0, '#d8b878'), (1, '#b88a4a')])); ctx.fill()
    rnd = random.Random(6)
    for k in range(120): ctx.arc(rnd.uniform(0, W), rnd.uniform(0, 700), rnd.uniform(3, 9), 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.03); ctx.fill()
    ctx.rectangle(0, 620, W, 170); ctx.set_source(lin(ctx, 0, 620, 0, 790, [(0, '#2f6a5a'), (1, '#1a4438')])); ctx.fill(); ctx.rectangle(0, 612, W, 10); ctx.set_source_rgba(*hexc('#5a3818')); ctx.fill()
    ctx.rectangle(0, 790, W, 290); ctx.set_source(lin(ctx, 0, 790, 0, H, [(0, '#8a3a2a'), (1, '#4a1c14')])); ctx.fill()
    for k in range(5): ctx.rectangle(0, k*0 - 2, 0, 0)
    # ceiling beams
    ctx.rectangle(0, 0, W, 46); ctx.set_source(lin(ctx, 0, 0, 0, 46, [(0, '#4a2c12'), (1, '#7a4c22')])); ctx.fill()
    for x in range(60, W, 230): ctx.rectangle(x, 0, 30, 74); ctx.set_source_rgba(*hexc('#5a3616')); ctx.fill()
    # bookshelves both sides
    cols = ['#b83a3a', '#2a5a9a', '#3a8a4a', '#c89a2a', '#7a4a9a', '#d8d0b8', '#2a7a8a', '#c86a2a']
    for x0, w in ((70, 430), (1430, 430)):
        rrect(ctx, x0 - 16, 130, w + 32, 660, 8); ctx.set_source(lin(ctx, x0, 0, x0 + w, 0, [(0, '#6a4220'), (1, '#3e2410')])); ctx.fill()
        for r_ in range(5):
            y0 = 150 + r_*126; ctx.rectangle(x0, y0, w, 110); ctx.set_source_rgba(0.12, 0.06, 0.03, 1); ctx.fill()
            x = x0 + 6
            while x < x0 + w - 30:
                bw = rnd.uniform(15, 30); bh = rnd.uniform(70, 100); c = rnd.choice(cols)
                ctx.rectangle(x, y0 + 110 - bh, bw, bh); ctx.set_source(lin(ctx, x, 0, x + bw, 0, [(0, lt(c, 0.2)), (1, dk(c, 0.3))])); ctx.fill()
                ctx.rectangle(x + 3, y0 + 110 - bh*0.75, bw - 6, 4); ctx.set_source_rgba(1, 0.9, 0.6, 0.6); ctx.fill(); x += bw + 1.5
            ctx.rectangle(x0, y0 + 110, w, 12); ctx.set_source_rgba(*hexc('#8a5a2c')); ctx.fill()
    # window to the paddy fields
    wx, wy, ww, wh = 640, 240, 640, 350
    rrect(ctx, wx - 22, wy - 22, ww + 44, wh + 44, 8); ctx.set_source_rgba(*hexc('#5a3616')); ctx.fill()
    ctx.save(); ctx.rectangle(wx, wy, ww, wh); ctx.clip()
    ctx.rectangle(wx, wy, ww, wh); ctx.set_source(lin(ctx, 0, wy, 0, wy + wh, [(0, '#7ac0f0'), (1, '#f4ecc8')])); ctx.fill()
    rbgs.cloud(ctx, 800, 300, 0.6, 0.9); rbgs.hills(ctx, 500, 50, '#5a8a7a', 12, 120); ctx.rectangle(wx, 500, ww, 100); ctx.set_source(lin(ctx, 0, 500, 0, 600, [(0, '#8ac850'), (1, '#4a8a30')])); ctx.fill()
    for x, s in ((700, 0.5), (1130, 0.6), (1230, 0.45)): rbgs.green_palm(ctx, x, 590, s)
    ctx.restore()
    for k in range(1, 5): ctx.rectangle(wx + k*ww/5 - 4, wy, 8, wh); ctx.set_source_rgba(*hexc('#4a2c12')); ctx.fill()
    ctx.rectangle(wx, wy, ww, wh); ctx.set_source(lin(ctx, wx, wy, wx + ww, wy + wh, [(0, (1, 1, 1, 0.16)), (0.5, (1, 1, 1, 0.0))])); ctx.fill()
    poly(ctx, [(wx, 790), (wx + ww, 790), (wx + ww + 160, H), (wx - 160, H)]); ctx.set_source_rgba(1, 0.9, 0.6, 0.10); ctx.fill()
    board(ctx, 960, 138, 620, 100, 'ഗ്രാമീണ വായനശാല', bg='#1a4a7a', size=52)
rbgs.BUILDERS['lib10'] = lib10

LC, DC = '#f4e4c0', '#4a2c18'
def is_light(r, c): return (r + c) % 2 == 0
GONE = ((0, 0), (7, 7))
def pboard(ctx, bite=True):
    """perspective board on the table"""
    A_, B_, C_, D_ = (790, 800), (1130, 800), (1240, 985), (680, 985)
    def q(u, v):
        v2 = v/(v + (1 - v)*1.45)
        xl, xr = lerp(A_[0], D_[0], v2), lerp(B_[0], C_[0], v2); return (lerp(xl, xr, u), lerp(A_[1], D_[1], v2))
    poly(ctx, [(772, 792), (1148, 792), (1266, 1000), (654, 1000)]); ctx.set_source(lin(ctx, 0, 792, 0, 1000, [(0, '#6a3c18'), (1, '#8a5426')])); ctx.fill()
    for r in range(8):
        for c in range(8):
            if bite and (r, c) in GONE: continue
            poly(ctx, [q(c/8, r/8), q((c + 1)/8, r/8), q((c + 1)/8, (r + 1)/8), q(c/8, (r + 1)/8)]); ctx.set_source_rgba(*hexc(LC if is_light(r, c) else DC)); ctx.fill()

def rat(ctx, x, y, s, t, face=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*face, s)
    ctx.move_to(-60, -14); ctx.curve_to(-120, -10 + 10*math.sin(t*6), -130, -50, -165, -34); ctx.set_source_rgba(*hexc('#c88a8a')); ctx.set_line_width(7); ctx.stroke()
    ellipse(ctx, 0, -34, 70, 38); ctx.set_source(radh(-10, -54, 6, 76, [(0, '#b0aab0'), (1, '#5a545c')])); ctx.fill()
    ctx.move_to(40, -62); ctx.curve_to(84, -70, 120, -36, 126, -24); ctx.curve_to(104, -8, 60, -6, 40, -14); ctx.close_path(); ctx.set_source(radh(70, -50, 4, 60, [(0, '#b8b2b8'), (1, '#6a646c')])); ctx.fill()
    for dx in (44, 64): ctx.arc(dx, -72, 17, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#8a848c')); ctx.fill(); ctx.arc(dx, -72, 10, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e0a0a8')); ctx.fill()
    ctx.arc(90, -42, 6, 0, 2*math.pi); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill(); ctx.arc(127, -24, 6, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e07a8a')); ctx.fill()
    for dx in (-30, 34): ellipse(ctx, dx, -2, 16, 6); ctx.set_source_rgba(*hexc('#e0a0a8')); ctx.fill()
    ctx.restore()

def fboard(ctx, x, y, cell, gone=1.0, hl=0.0, tiles=(), dimdark=0.0):
    """flat board; x,y top-left"""
    L = 8*cell
    rrect(ctx, x - 22, y - 22, L + 44, L + 44, 14); ctx.set_source(lin(ctx, x, y, x + L, y + L, [(0, '#9a6230'), (1, '#4a2810')])); ctx.fill()
    ctx.rectangle(x, y, L, L); ctx.set_source_rgba(0.06, 0.05, 0.10, 1); ctx.fill()
    for r in range(8):
        for c in range(8):
            cx, cy = x + c*cell, y + r*cell
            if (r, c) in GONE:
                if gone < 1: ctx.rectangle(cx, cy, cell, cell); ctx.set_source_rgba(*hexc(LC, 1 - gone)); ctx.fill()
                if hl > 0:
                    ctx.rectangle(cx + 4, cy + 4, cell - 8, cell - 8); ctx.set_source_rgba(*hexc(LC, 0.85*hl)); ctx.fill()
                    ctx.set_source_rgba(1, 0.25, 0.2, hl); ctx.set_line_width(7); ctx.rectangle(cx + 4, cy + 4, cell - 8, cell - 8); ctx.stroke()
                continue
            ctx.rectangle(cx, cy, cell, cell); ctx.set_source_rgba(*hexc(LC if is_light(r, c) else DC)); ctx.fill()
    for (r, c, hz, p) in tiles:
        if p <= 0: continue
        w, h = (2*cell, cell) if hz else (cell, 2*cell); dy = -260*(1 - sprog(p, 0, 1))
        domino(ctx, x + c*cell + 5, y + r*cell + 5 + dy, w - 10, h - 10, min(1, p*2))

def domino(ctx, x, y, w, h, a=1.0):
    rrect(ctx, x + 4, y + 6, w, h, 10); ctx.set_source_rgba(0, 0, 0, 0.35*a); ctx.fill()
    rrect(ctx, x, y, w, h, 10); ctx.set_source(lin(ctx, x, y, x + w, y + h, [(0, hexc('#5ac8a0', 0.92*a)), (1, hexc('#1a7a5a', 0.92*a))])); ctx.fill()
    rrect(ctx, x + 5, y + 5, w - 10, h - 10, 7); ctx.set_source_rgba(1, 1, 1, 0.5*a); ctx.set_line_width(3); ctx.stroke()

def ch_world(ctx, t, b, lt_=0.0):
    rbgs.paint(ctx, 'lib10')
    P_(ctx, b, t, 'KP', KUNJAPPAN, 1380, 1180, 0.88, -1, **PT(b, 'KP'))
    if b['spk'] == 'M' or 'ch_two' in b['shots']: meenu(ctx, b, t, 530, 1180, 0.88, 1, expr='laugh')
    else: human(ctx, 530, 1180, 0.88, BABU, dict(face=1, expr='neutral', arm_l='chin', arm_r='down'), t)
    poly(ctx, [(560, 770), (1360, 770), (1520, 1012), (400, 1012)]); ctx.set_source(lin(ctx, 0, 770, 0, 1012, [(0, '#7a4a20'), (1, '#b07a40')])); ctx.fill()
    ctx.rectangle(400, 1012, 1120, 68); ctx.set_source(lin(ctx, 0, 1012, 0, 1080, [(0, '#6a3e18'), (1, '#3a200a')])); ctx.fill()
    pboard(ctx)
    for k in range(6): domino(ctx, 1290 + (k % 2)*64 + (k // 2)*8, 850 + (k // 2)*44, 56, 28)
    if b['spk'] != 'M': rat(ctx, 610, 905, 0.5, t, 1)

def bites(ctx, x, y, cell, a):
    for (r, c) in GONE:
        cx, cy = x + (c + 0.5)*cell, y + (r + 0.5)*cell
        for k in range(7): ctx.arc(cx + (cell*0.5)*math.cos(k*0.9), cy + (cell*0.5)*math.sin(k*0.9), cell*0.1, 0, 2*math.pi); ctx.set_source_rgba(0.06, 0.05, 0.10, a); ctx.fill()

def ch_cards(ctx, t, lt_, name, dur):
    card(ctx, 'card_blue'); cell = 92; x0, y0 = 250, 190
    if name == 'ch_board2':
        g = prog(lt_, 0.6, 0.6); fboard(ctx, x0, y0, cell, gone=g); bites(ctx, x0, y0, cell, g)
        rat(ctx, x0 - 80, y0 + 120, 0.9, t, 1); rat(ctx, x0 + 8*cell + 110, y0 + 8*cell - 10, 0.9, t, -1)
        tagb(ctx, 1480, 440, '64 കള്ളി', 1, '#ffffff', size=64); tagb(ctx, 1480, 620, '2 മൂല എലി തിന്നു!', prog(lt_, 1.0, 0.3), '#ff8a7a', size=52)
    elif name == 'ch_count':
        fboard(ctx, x0, y0, cell)
        tagb(ctx, 1480, 420, '64 – 2 = 62 കള്ളി', prog(lt_, 0.4, 0.3), '#ffd23f', size=60)
        for k in range(31): 
            if lt_ > 2.0 + k*0.04: domino(ctx, 1180 + (k % 8)*78, 560 + (k // 8)*62, 66, 36)
        tagb(ctx, 1480, 880, '31 മരക്കട്ട', prog(lt_, 3.2, 0.3), '#7affc8', size=54)
    else:
        T = [(0, 1, True), (0, 3, True), (0, 5, True), (0, 7, False), (1, 0, False), (1, 1, True), (1, 3, False), (1, 4, True), (2, 6, False)]
        fboard(ctx, x0, y0, cell, tiles=[(r, c, hz, (lt_ - 0.2 - k*0.35)/0.4) for k, (r, c, hz) in enumerate(T)])
        tagb(ctx, 1480, 460, '1 കട്ട = 2 കള്ളി', prog(lt_, 0.3, 0.3), '#7affc8', size=60); domino(ctx, 1390, 560, 180, 88)
        tagb(ctx, 1480, 760, '31 × 2 = 62?', prog(lt_, 1.6, 0.3), '#ffd23f', size=60)

def a4_10(ctx, t, lt_, step):
    card(ctx, 'card_blue'); cell = 90; x0, y0 = 230, 220
    ftext(ctx, ['1 കട്ട = 1 വെളുപ്പ് + 1 കറുപ്പ്', 'എതിർ മൂലകൾക്ക് ഒരേ നിറം!', 'വെളുപ്പ് 30, കറുപ്പ് 32: തുല്യമല്ല'][step], W/2, 125, 62, '#ffd23f')
    if step == 0:
        T = [(2, 2, True), (4, 5, False), (5, 1, True)]
        fboard(ctx, x0, y0, cell, tiles=[(r, c, hz, (lt_ - 0.4 - k*1.2)/0.5) for k, (r, c, hz) in enumerate(T)])
        for (r, c, hz), k in zip(T, range(3)):
            if lt_ > 1.1 + k*1.2:
                for j in range(2):
                    rr, cc = (r, c + j) if hz else (r + j, c); ctx.arc(x0 + (cc + .5)*cell, y0 + (rr + .5)*cell, 22, 0, 2*math.pi); ctx.set_source_rgba(*hexc(LC if is_light(rr, cc) else DC)); ctx.fill()
                    ctx.arc(x0 + (cc + .5)*cell, y0 + (rr + .5)*cell, 22, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(3); ctx.stroke()
        for k, (c, lab) in enumerate(((LC, '1 വെളുപ്പ്'), (DC, '1 കറുപ്പ്'))):
            p = prog(lt_, 2.6 + k*1.2, 0.3)
            if p > 0: rrect(ctx, 1240, 400 + k*200, 120*p, 120, 12); ctx.set_source_rgba(*hexc(c)); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(4); ctx.stroke(); ftext(ctx, lab, 1400, 480 + k*200, 60, '#ffffff', alpha=p, align='l')
        return
    hl = (0.6 + 0.4*math.sin(t*6))*prog(lt_, 4.5 if step == 1 else 0.0, 0.3)
    fboard(ctx, x0, y0, cell, hl=hl)
    if step == 1:
        tagb(ctx, 1440, 360, 'വേണ്ടത്: 31 വെളുപ്പ്', prog(lt_, 1.6, 0.3), LC, size=52); tagb(ctx, 1440, 490, 'വേണ്ടത്: 31 കറുപ്പ്', prog(lt_, 3.2, 0.3), '#d0a070', size=52)
        tagb(ctx, 1440, 720, 'പോയ 2 മൂലയും വെളുപ്പ്!', prog(lt_, 6.0, 0.3), '#ff8a7a', size=52)
    else:
        for k, (n, c, lab) in enumerate(((30, LC, 'വെളുപ്പ്'), (32, DC, 'കറുപ്പ്'))):
            y = 330 + k*220; m = int(n*clamp((lt_ - 1.2 - k*1.2)/1.0))
            for j in range(m): ctx.rectangle(1110 + (j % 16)*42, y + (j // 16)*42, 36, 36); ctx.set_source_rgba(*hexc(c)); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(2); ctx.stroke()
            if m == n: tagb(ctx, 1440, y + 130, f'{lab}: {n}', 1, '#ffffff', size=44)
        green_box(ctx, 1440, 880, 'ഉത്തരം – പറ്റില്ല!', prog(lt_, 5.0, 0.35), 62)

# ------------------------------------------------------------------ R5 a rope round the Earth (science fair)
LAND = [
 [(-17, 15), (-6, 35), (10, 37), (32, 31), (43, 12), (51, 11), (40, -15), (32, -28), (19, -35), (12, -17), (9, 4), (-8, 5)],                       # Africa
 [(-9, 37), (-9, 43), (2, 50), (8, 58), (20, 70), (60, 70), (100, 76), (140, 72), (178, 66), (160, 60), (140, 52), (128, 38), (121, 30), (108, 20), (104, 2), (98, 14), (90, 22), (80, 15), (77, 8), (73, 19), (66, 25), (57, 26), (59, 22), (45, 13), (35, 30), (36, 36), (27, 38), (18, 40), (5, 43)],   # Eurasia
 [(114, -22), (130, -12), (142, -11), (153, -27), (146, -39), (131, -32), (116, -34)],                                                           # Australia
 [(-168, 66), (-130, 70), (-95, 72), (-62, 58), (-56, 50), (-70, 42), (-81, 26), (-97, 26), (-84, 10), (-105, 20), (-124, 40), (-130, 55)],         # N America
 [(-80, 8), (-62, 11), (-35, -6), (-40, -22), (-58, -38), (-68, -54), (-74, -45), (-71, -18), (-81, -5)],                                           # S America
 [(95, 5), (105, -6), (118, -3), (117, 6), (108, 1)], [(131, -2), (148, -8), (142, -9)], [(44, -14), (50, -15), (47, -25), (44, -22)], [(130, 32), (141, 42), (139, 35)],
]
def globe(ctx, x, y, r, rot=-78.0, rope=None, stand=True, lift=0.0):
    if stand:
        ellipse(ctx, x, y + r + 112, r*0.62, 22); ctx.set_source_rgba(0, 0, 0, 0.4); ctx.fill()
        rrect(ctx, x - r*0.42, y + r + 84, r*0.84, 30, 10); ctx.set_source(lin(ctx, x - r*0.4, 0, x + r*0.4, 0, [(0, '#6a4210'), (0.4, '#f0c860'), (1, '#7a5010')])); ctx.fill()
        ctx.rectangle(x - 14, y + r + 14, 28, 74); ctx.set_source(lin(ctx, x - 14, 0, x + 14, 0, [(0, '#a8741c'), (0.5, '#f0c860'), (1, '#7a5010')])); ctx.fill()
        ctx.arc(x, y, r + 24, math.pi*0.12, math.pi*0.98); ctx.set_source_rgba(*hexc('#d0a040')); ctx.set_line_width(14); ctx.stroke()
    ctx.arc(x, y, r, 0, 2*math.pi); ctx.set_source(radh(x - r*0.35, y - r*0.4, r*0.1, r*1.1, [(0, '#7ac8ff'), (0.6, '#2a78c8'), (1, '#0c2a5a')])); ctx.fill()
    ctx.save(); ctx.arc(x, y, r, 0, 2*math.pi); ctx.clip()
    for pl in LAND:
        pts = []; vis = False; dense = []
        for i in range(len(pl)):
            a, b_ = pl[i], pl[(i + 1) % len(pl)]
            for k in range(4): dense.append((lerp(a[0], b_[0], k/4), lerp(a[1], b_[1], k/4)))
        for lo, la in dense:
            L_, P = math.radians(lo + rot), math.radians(la); X, Y, Z = math.cos(P)*math.sin(L_), math.sin(P), math.cos(P)*math.cos(L_)
            if Z > 0: vis = True
            else:
                m = math.hypot(X, Y) or 1; X, Y = X/m, Y/m
            pts.append((x + r*X, y - r*Y))
        if vis: poly(ctx, pts); ctx.set_source(lin(ctx, x - r, y - r, x + r, y + r, [(0, '#8ad85a'), (1, '#2a7a3a')])); ctx.fill()
    for la in (-60, -30, 0, 30, 60):
        yy = y - r*math.sin(math.radians(la)); hw = r*math.cos(math.radians(la)); ctx.move_to(x - hw, yy); ctx.line_to(x + hw, yy)
    ctx.set_source_rgba(1, 1, 1, 0.18); ctx.set_line_width(2); ctx.stroke()
    for k in range(6):
        L_ = math.radians((k*30 + rot) % 180 - 90); w = abs(r*math.sin(L_))
        if w > 2: ctx.save(); ctx.translate(x, y); ctx.scale(w/r, 1); ctx.arc(0, 0, r, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(1, 1, 1, 0.14); ctx.stroke()
    ctx.rectangle(x - r, y - r, 2*r, 2*r); ctx.set_source(rad(x - r*0.35, y - r*0.4, r*0.3, r*1.35, [(0, (1, 1, 1, 0.12)), (0.5, (0, 0, 0, 0)), (1, (0, 0, 0.08, 0.6))])); ctx.fill()
    ctx.restore()
    if rope:
        rr = r + lift
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.16); ctx.arc(0, 0, rr, 0, math.pi); ctx.restore(); ctx.set_source_rgba(*hexc('#4a2c08')); ctx.set_line_width(16); ctx.stroke()
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.16); ctx.arc(0, 0, rr, 0, math.pi); ctx.restore(); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.set_line_width(9); ctx.set_dash([18, 7]); ctx.stroke(); ctx.set_dash([])

def gl_world(ctx, t, b, lt_=0.0):
    rbgs.paint(ctx, 'quiz'); board(ctx, 960, 184, 740, 170, 'ശാസ്ത്രമേള', bg='#1a4a9a', size=84)
    glow(ctx, 960, 620, 420, (0.5, 0.75, 1), 0.35)
    globe(ctx, 960, 620, 225, rot=-78 + 14*math.sin(t*0.5), rope=True, lift=8)
    P_(ctx, b, t, 'T', THOMAS, 1420, 1062, 0.68, -1, **PT(b, 'T'))
    if b['spk'] == 'M' or 'gl_two' in b['shots']: meenu(ctx, b, t, 510, 1066, 0.68, 1, expr='laugh')

def section_earth(ctx, x, y, r, gap, t, p=1.0):
    """earth seen from above the pole with the rope ring"""
    globe(ctx, x, y, r, rot=-78 + t*4, stand=False)
    for w, c in ((20, '#4a2c08'), (12, '#ffd23f')):
        ctx.arc(x, y, r + 10 + gap, -math.pi/2, -math.pi/2 + 2*math.pi*p); ctx.set_source_rgba(*hexc(c)); ctx.set_line_width(w); ctx.stroke()

def gl_cards(ctx, t, lt_, name):
    card(ctx, 'card')
    if name == 'gl_rope':
        section_earth(ctx, 700, 560, 330, 0, t, sprog(lt_, 0.2, 2.2))
        tagb(ctx, 1480, 440, 'നിലത്തോട് ചേർന്ന്', prog(lt_, 0.6, 0.3), '#ffffff', size=50); tagb(ctx, 1480, 620, 'കയർ: 40,000 km', prog(lt_, 1.4, 0.3), '#ffd23f', size=62)
    else:
        g = 46*sprog(lt_, 1.2, 1.0); section_earth(ctx, 700, 560, 320, g, t)
        tagb(ctx, 1480, 440, '+ 10 m കയർ', prog(lt_, 0.3, 0.3), '#7aff8a', size=70); tagb(ctx, 1480, 640, 'വിടവ് എത്ര?', prog(lt_, 2.0, 0.3), '#ffd23f', size=58)
        if g > 30: ctx.move_to(700 + 320, 560); ctx.line_to(700 + 330 + g, 560); ctx.set_source_rgba(*hexc('#ff5a4a')); ctx.set_line_width(10); ctx.stroke()

def cat(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); c = '#e89a4a'
    ctx.move_to(-60, -50); ctx.curve_to(-110, -60, -110, -120 + 8*math.sin(t*3), -84, -134); ctx.set_source_rgba(*hexc(c)); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    for dx in (-44, -24, 26, 46): ctx.rectangle(dx - 7, -34, 14, 34); ctx.set_source_rgba(*hexc(dk(c, 0.15))); ctx.fill()
    ellipse(ctx, 0, -52, 66, 30); ctx.set_source(radh(-10, -66, 4, 70, [(0, lt(c, 0.25)), (1, dk(c, 0.2))])); ctx.fill()
    for k in range(3): ctx.move_to(-30 + k*24, -80); ctx.line_to(-26 + k*24, -60); ctx.set_source_rgba(*hexc(dk(c, 0.4))); ctx.set_line_width(6); ctx.stroke()
    for sd in (-1, 1): poly(ctx, [(66 + sd*26, -96), (66 + sd*20, -130), (66 + sd*4, -108)]); ctx.set_source_rgba(*hexc(c)); ctx.fill()
    ctx.arc(66, -88, 32, 0, 2*math.pi); ctx.set_source(radh(58, -98, 4, 36, [(0, lt(c, 0.25)), (1, dk(c, 0.15))])); ctx.fill()
    for dx in (56, 78): ctx.arc(dx, -92, 5, 0, 2*math.pi); ctx.set_source_rgba(0.05, 0.1, 0.05, 1); ctx.fill()
    ctx.arc(68, -80, 4, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e06a7a')); ctx.fill(); ctx.restore()

def a5_10(ctx, t, lt_, step):
    if step < 2: card(ctx, 'card')
    if step == 0:
        ftext(ctx, 'ചുറ്റളവ് = ഏകദേശം 6.28 × ആരം', W/2, 125, 60, '#ffd23f')
        x, y, r = 620, 590, 300; section_earth(ctx, x, y, r, 0, t, sprog(lt_, 0.4, 2.0))
        p = prog(lt_, 2.4, 0.5)
        if p > 0: ctx.move_to(x, y); ctx.line_to(x + (r + 8)*p, y); ctx.set_source_rgba(*hexc('#ff5a4a')); ctx.set_line_width(12); ctx.stroke(); ctx.arc(x, y, 14, 0, 2*math.pi); ctx.fill(); tagb(ctx, x + r*0.5, y - 60, 'ആരം', p, '#ff8a7a', size=44)
        tagb(ctx, 1420, 420, 'ചുറ്റളവ്', prog(lt_, 0.8, 0.3), '#ffd23f', size=56); tagb(ctx, 1420, 580, '= 6.28 × ആരം', prog(lt_, 3.6, 0.3), '#ffffff', size=64)
    elif step == 1:
        ftext(ctx, 'ചുറ്റളവ് 10 m കൂടിയാൽ...', W/2, 125, 60, '#ffd23f')
        section_earth(ctx, 560, 590, 280, 54*sprog(lt_, 0.8, 1.4), t)
        tagb(ctx, 1380, 360, 'ചുറ്റളവ്: + 10 m', prog(lt_, 0.5, 0.3), '#ffd23f', size=58)
        tagb(ctx, 1380, 540, '10 ÷ 6.28 = 1.6', prog(lt_, 3.4, 0.3), '#ffffff', size=70)
        tagb(ctx, 1380, 730, 'ഉയരം: + 1.6 m', prog(lt_, 6.0, 0.3), '#7aff8a', size=64)
    else:
        if lt_ < 4.6:
            card(ctx, 'card'); ftext(ctx, 'വലിപ്പം ഏതായാലും ഉയരം ഒന്നു തന്നെ', W/2, 125, 58, '#ffd23f')
            section_earth(ctx, 560, 560, 270, 40, t); x, y, r = 1400, 600, 90
            ctx.arc(x, y, r, 0, 2*math.pi); ctx.set_source(radh(x - 30, y - 36, 6, r, [(0, '#ffffff'), (1, '#9aa0b0')])); ctx.fill()
            for k in range(5): a = k*2*math.pi/5 - 0.3; ctx.arc(x + 58*math.cos(a), y + 58*math.sin(a), 17, 0, 2*math.pi); ctx.set_source_rgba(0.1, 0.1, 0.14, 1); ctx.fill()
            ctx.arc(x, y, 22, 0, 2*math.pi); ctx.fill()
            for w, c in ((20, '#4a2c08'), (12, '#ffd23f')): ctx.arc(x, y, r + 50, 0, 2*math.pi); ctx.set_source_rgba(*hexc(c)); ctx.set_line_width(w); ctx.stroke()
            for xx, lab, at in ((560, 'ഭൂമി: 1.6 m', 1.2), (1400, 'പന്ത്: 1.6 m', 2.4)): tagb(ctx, xx, 960, lab, prog(lt_, at, 0.3), '#7aff8a', size=56)
            return
        l2 = lt_ - 4.6
        ctx.set_source(lin(ctx, 0, 0, 0, 900, [(0, '#5aa8e8'), (1, '#e8f0d8')])); ctx.paint(); rbgs.cloud(ctx, 400, 160, 1.1); rbgs.cloud(ctx, 1500, 120, 0.9); rbgs.hills(ctx, 800, 90, '#6a9ab0', 5, 200)
        for xx, s in ((140, 0.9), (1780, 1.0)): rbgs.green_palm(ctx, xx, 890, s)
        ctx.arc(W/2, 880 + 9000, 9000, 0, 2*math.pi); ctx.set_source(lin(ctx, 0, 880, 0, H, [(0, '#7ac04a'), (1, '#2a6a24')])); ctx.fill()
        ry = 880 - 440
        for w, c in ((22, '#4a2c08'), (14, '#ffd23f')): ctx.arc(W/2, 880 + 9000, 9440, 0, 2*math.pi); ctx.set_source_rgba(*hexc(c)); ctx.set_line_width(w); ctx.stroke()
        mx = lerp(760, 1120, sprog(l2, 0.2, 4.0))
        po = dict(face=1, walk=1.0, expr='laugh', arm_l='down', arm_r='down')      # bent at the waist
        ctx.save(); ctx.translate(mx, 882); ctx.rectangle(-300, -222, 600, 300); ctx.clip(); human(ctx, 0, 0, 0.56, MEENU, dict(po, arm_l='up', arm_r='up'), t*1.4, shadow=False); ctx.restore()
        ctx.save(); ctx.translate(mx, 882 - 214); ctx.rotate(0.80 + 0.04*math.sin(t*6)); ctx.translate(0, 214); ctx.rectangle(-300, -700, 600, 700 - 200); ctx.clip(); human(ctx, 0, 0, 0.56, MEENU, dict(po, arm_r='point'), t*1.4, shadow=False); ctx.restore()
        cat(ctx, mx - 260, 884, 0.8, t)
        ctx.move_to(1460, 880); ctx.line_to(1460, 455); ctx.set_source_rgba(*hexc('#d8201a')); ctx.set_line_width(7); ctx.stroke()
        for yy, d in ((455, 1), (884, -1)): ctx.move_to(1442, yy + d*24); ctx.line_to(1460, yy); ctx.line_to(1478, yy + d*24); ctx.stroke()
        tagb(ctx, 1600, 670, '1.6 m', 1, '#ffd23f', size=56)
        green_box(ctx, W/2, 200, 'ഉത്തരം – മീനു കുനിഞ്ഞു കടക്കും!', prog(l2, 0.6, 0.35), 58)

# ------------------------------------------------------------------ R6 two phones, 36 floors (Kochi)
FX, FW_, F0, FH = 760, 360, 952, 24.2      # tower x, width, ground line, floor height
def fy(n): return F0 - n*FH
def flat10(ctx):
    ctx.set_source(lin(ctx, 0, 0, 0, 780, [(0, '#1c1c56'), (0.45, '#7a3a7a'), (0.8, '#f0884a'), (1, '#ffd08a')])); ctx.paint()
    rnd = random.Random(12)
    for k in range(60): ctx.arc(rnd.uniform(0, W), rnd.uniform(0, 260), rnd.uniform(1, 2.4), 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, rnd.uniform(0.2, 0.8)); ctx.fill()
    for (x, y, s) in ((300, 210, 1.0), (1500, 170, 1.2), (1720, 330, 0.7)): rbgs.cloud(ctx, x, y, s, 0.35, (1, 0.75, 0.75))
    for lay, (col, lo, hi_, n) in enumerate((('#5a3a6e', 180, 360, 22), ('#33264e', 110, 290, 18))):     # skyline
        for k in range(n):
            w = rnd.uniform(70, 130); x = k*W/n + rnd.uniform(-20, 20); h = rnd.uniform(lo, hi_)
            ctx.rectangle(x, 790 - h, w, h); ctx.set_source_rgba(*hexc(col)); ctx.fill()
            for r_ in range(int(h/24)):
                for c in range(int(w/20)):
                    if rnd.random() < 0.35: ctx.rectangle(x + 6 + c*20, 800 - h + r_*24, 9, 12); ctx.set_source_rgba(1, 0.82, 0.45, 0.55 + 0.2*lay); ctx.fill()
    ctx.rectangle(0, 780, W, 110); ctx.set_source(lin(ctx, 0, 780, 0, 890, [(0, '#d8785a'), (1, '#3a3a6a')])); ctx.fill()         # backwater
    for k in range(30): ctx.rectangle(rnd.uniform(0, W), rnd.uniform(790, 880), rnd.uniform(40, 160), 3); ctx.set_source_rgba(1, 0.9, 0.7, 0.3); ctx.fill()
    ctx.rectangle(0, 880, W, 200); ctx.set_source(lin(ctx, 0, 880, 0, H, [(0, '#5a5e6c'), (1, '#2a2c36')])); ctx.fill(); ctx.rectangle(0, 880, W, 12); ctx.set_source_rgba(*hexc('#b8b0a8')); ctx.fill()
    for (x, s) in ((90, 1.0), (320, 0.8), (1800, 1.05), (1620, 0.8)): rbgs.green_palm(ctx, x, 900, s)
    # tower
    top = fy(36)
    ctx.rectangle(FX - 10, top - 8, FW_ + 70, F0 - top + 8); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    ctx.rectangle(FX, top, FW_, F0 - top); ctx.set_source(lin(ctx, FX, 0, FX + FW_, 0, [(0, '#f0e4d4'), (0.7, '#c8b4a4'), (1, '#8a7a7a')])); ctx.fill()
    poly(ctx, [(FX + FW_, top), (FX + FW_ + 50, top + 26), (FX + FW_ + 50, F0), (FX + FW_, F0)]); ctx.set_source(lin(ctx, 0, top, 0, F0, [(0, '#6a5a6a'), (1, '#3e3448')])); ctx.fill()
    for n in range(36):
        y = fy(n + 1); ctx.rectangle(FX - 6, y + FH - 4, FW_ + 12, 4); ctx.set_source_rgba(*hexc('#8a7a74')); ctx.fill()
        for c in range(7):
            x = FX + 16 + c*49; lit = rnd.random() < 0.5
            ctx.rectangle(x, y + 4, 34, FH - 10); ctx.set_source(lin(ctx, 0, y, 0, y + FH, [(0, '#ffe9a0' if lit else '#3a4a6a'), (1, '#ffb84a' if lit else '#1c2840')])); ctx.fill()
            if c in (1, 5): ctx.rectangle(x - 5, y + FH - 11, 44, 7); ctx.set_source_rgba(*hexc('#5a6a8a')); ctx.fill()
    ctx.rectangle(FX + 120, top - 34, 120, 34); ctx.set_source_rgba(*hexc('#a89888')); ctx.fill(); ctx.rectangle(FX + 176, top - 66, 6, 34); ctx.set_source_rgba(0.8, 0.2, 0.2, 1); ctx.fill()
    rrect(ctx, FX + 90, F0 - 52, 180, 56, 6); ctx.set_source_rgba(*hexc('#2a3a5a')); ctx.fill(); ctx.rectangle(FX + 70, F0 - 62, 220, 14); ctx.set_source_rgba(*hexc('#e0b040')); ctx.fill()
    for k in range(40): ctx.arc(k*50, 898, 24, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1e5a34' if k % 2 else '#2a7040')); (ctx.fill() if not FX - 40 < k*50 < FX + FW_ + 60 else ctx.new_path())
rbgs.BUILDERS['flat10'] = flat10

def phone(ctx, x, y, s, rot=0.0, crack=0.0, n=None):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -70 + 6, -140 + 10, 140, 280, 24); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    rrect(ctx, -70, -140, 140, 280, 24); ctx.set_source(lin(ctx, -70, 0, 70, 0, [(0, '#5a6070'), (0.5, '#20242e'), (1, '#0c0e14')])); ctx.fill()
    rrect(ctx, -60, -128, 120, 256, 16); ctx.set_source(lin(ctx, -60, -128, 60, 128, [(0, '#6a5aff'), (0.5, '#2ab8e8'), (1, '#5affb0')]) if crack < 0.5 else lin(ctx, 0, -128, 0, 128, [(0, '#2a2e3a'), (1, '#12141c')])); ctx.fill()
    ctx.arc(0, -114, 6, 0, 2*math.pi); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
    if crack > 0:
        for k in range(9):
            a = k*0.7 + 0.2; ctx.move_to(12, -20); rr = 0
            for j in range(4): rr += 34; ctx.line_to(max(-58, min(58, 12 + rr*math.cos(a + 0.25*(-1)**j))), max(-126, min(126, -20 + rr*math.sin(a + 0.25*(-1)**j))))
        ctx.set_source_rgba(1, 1, 1, 0.85*crack); ctx.set_line_width(3); ctx.stroke()
    elif n: text(ctx, str(n), 0, 26, 84, '#ffffff')
    ctx.restore()

def fl_world(ctx, t, b, lt_=0.0, drop=None, fl_tag=None, crack=False):
    rbgs.paint(ctx, 'flat10')
    P_(ctx, b, t, 'S', SHIBU, 1400, 1066, 0.60, -1, **PT(b, 'S'))
    if b['spk'] == 'M' or 'fl_two' in b['shots']: meenu(ctx, b, t, 500, 1070, 0.60, 1, expr='smile')
    if fl_tag:
        n, lab = fl_tag; y = fy(n) + FH/2; ctx.move_to(FX - 130, y); ctx.line_to(FX - 8, y); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.set_line_width(6); ctx.stroke(); tagb(ctx, FX - 230, y, lab, prog(lt_, 0.3, 0.3), '#ffd23f', size=34)
    if drop is not None:
        n, f = drop; y0 = fy(n); y = lerp(y0, 985, f*f); x = FX + FW_ + 100
        ctx.set_dash([12, 10]); ctx.move_to(x, y0); ctx.line_to(x, 980); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(4); ctx.stroke(); ctx.set_dash([])
        phone(ctx, x, y, 0.30, rot=f*7 if f < 1 else 1.4, crack=1.0 if (crack and f >= 1) else 0)
        if f >= 1 and crack: glow(ctx, x, 985, 90, (1, 0.5, 0.2), 0.6)

def fl_phone(ctx, t, lt_, b):
    card(ctx, 'card_blue')
    if b['spk'] == 'S':
        globe_ = None; phone(ctx, W/2, 540 + 10*math.sin(t*2), 1.9, rot=0.08*math.sin(t*1.5)); glow(ctx, W/2, 540, 500, (0.4, 0.7, 1), 0.25)
        tagb(ctx, 440, 440, 'പൊട്ടാത്ത ഫോൺ?', prog(lt_, 0.2, 0.3), '#7aff8a', size=52); tagb(ctx, 1480, 640, 'എത്രാം നില വരെ?', prog(lt_, 1.0, 0.3), '#ffd23f', size=52)
        return
    for k in (0, 1):
        p = prog(lt_, 0.2 + k*0.5, 0.35)
        if p > 0: phone(ctx, 640 + k*640, 520, 1.7*back(min(1, p)), n=k + 1)
    tagb(ctx, W/2, 940, 'ആകെ 2 ഫോൺ മാത്രം', prog(lt_, 1.2, 0.3), '#ffd23f', size=60)

STOPS = [8, 15, 21, 26, 30, 33, 35, 36]
def a6_10(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, ['ഫോൺ 1: എട്ടാം നിലയിൽ നിന്ന്', 'പൊട്ടിയില്ലെങ്കിൽ: ഓരോ തവണയും ഒരു നില കുറച്ച്', '8 + 7 + 6 + 5 + 4 + 3 + 2 + 1 = 36'][step], W/2, 115, 58, '#ffd23f')
    bx, bw, by, fh = 330, 170, 1010, 22.6
    def yy(n): return by - n*fh
    for n in range(1, 37):
        on = (step == 0 and ((n == 8 and lt_ > 1.0) or (n < 8 and lt_ > 4.6 + (n - 1)*0.28))) or (step > 0 and n in STOPS[:(1 + int(max(0, lt_ - 0.8)/1.5)) if step == 1 else 8])
        ctx.rectangle(bx, yy(n) + 1.5, bw, fh - 3); c = ('#ffd23f' if n in STOPS else '#ff8a5a') if on else '#4a5a8a'
        ctx.set_source_rgba(*hexc(c)); ctx.fill()
        if n in (1, 8, 36) or (step > 0 and n in STOPS and on): text(ctx, str(n), bx - (88 if n == 35 else 40), yy(n) + fh*0.85, 30, '#ffffff')
    if step == 0:
        f = clamp((lt_ - 1.6)/0.8)
        if lt_ > 0.8: phone(ctx, bx + bw + 70, lerp(yy(8), by - 34, f*f), 0.26, rot=f*6, crack=1.0 if f >= 1 else 0)
        tagb(ctx, 1280, 330, 'ഫോൺ 1: നില 8 (1 തവണ)', prog(lt_, 1.0, 0.3), '#ffd23f', size=52)
        tagb(ctx, 1280, 520, 'പൊട്ടി! ഇനി ഫോൺ 2', prog(lt_, 2.5, 0.3), '#ff8a7a', size=52)
        tagb(ctx, 1280, 700, 'നില 1, 2, 3, 4, 5, 6, 7 (7 തവണ)', prog(lt_, 4.6, 0.3), '#ffb070', size=48)
        tagb(ctx, 1280, 890, '1 + 7 = 8', prog(lt_, 8.0, 0.3), '#7aff8a', size=70)
        return
    nshow = (1 + int(max(0, lt_ - 0.8)/1.5)) if step == 1 else 8
    prev = 0
    for k, s in enumerate(STOPS[:nshow]):
        ya, yb = yy(prev) + fh/2, yy(s) + fh/2; x = bx + bw + 14
        ctx.move_to(x, ya); ctx.curve_to(x + 110, ya, x + 110, yb, x, yb); ctx.set_source_rgba(*hexc('#7ab8ff')); ctx.set_line_width(6); ctx.stroke()
        if s - prev > 1 or step == 2: text(ctx, f'+{s - prev}', x + 130, (ya + yb)/2 + 12, 36 if s - prev > 2 else 24, '#ffffff')
        prev = s
    if step == 1:
        for k in range(min(4, nshow)):
            s = STOPS[k]; tagb(ctx, 1280, 320 + k*160, f'തവണ {k + 1}: നില {s}   (ബാക്കി {8 - k - 1})', 1, '#ffd23f' if k == min(4, nshow) - 1 else '#ffffff', size=50)
    else:
        for k in range(8):
            p = prog(lt_, 0.4 + k*0.35, 0.25)
            if p > 0:
                w = (8 - k)*92; rrect(ctx, 900, 210 + k*74, w*p, 60, 10); ctx.set_source(lin(ctx, 900, 0, 900 + w, 0, [(0, '#2a6ae8'), (1, '#5ac8ff')])); ctx.fill(); text(ctx, str(8 - k), 930, 254 + k*74, 42, '#ffffff')
        tagb(ctx, 1500, 640, 'ആകെ = 36 നില', prog(lt_, 4.2, 0.3), '#ffd23f', size=54)
        green_box(ctx, 1260, 930, 'ഉത്തരം – 8 തവണ', prog(lt_, 7.2, 0.35), 64)

WRONG = {
 'wrong1': wrong_lines([('"രണ്ടാമനെ മറികടന്നാൽ ഒന്നാമത്"', '#ffffff', 0.4), ('ഒന്നാമൻ ഇപ്പോഴും മുന്നിൽ', '#ff8a7a', 2.6), ('കിട്ടുന്നത് രണ്ടാം സ്ഥാനം', '#3fe08a', 4.6)], 1480),
 'wrong2': wrong_lines([('"ചതുരത്തിനുള്ളിൽ മാത്രം"', '#ffffff', 0.4), ('അങ്ങനെ ഒരു നിയമമില്ല', '#ff8a7a', 2.8), ('പുറത്തേക്ക് വരയ്ക്കാം: 4 വര മതി', '#3fe08a', 4.8)], 1460),
 'wrong3': wrong_lines([('"ഗുളിക തിരിച്ചറിയണം"', '#ffffff', 0.4), ('അതിന്റെ ആവശ്യമേ ഇല്ല', '#ff8a7a', 2.4), ('എല്ലാത്തിന്റെയും പകുതി = കൃത്യം', '#3fe08a', 4.0)], 1420),
 'wrong4': wrong_lines([('"31 × 2 = 62, അപ്പോൾ പറ്റും"', '#ffffff', 0.4), ('നിറം നോക്കിയില്ല', '#ff8a7a', 2.4), ('30 വെളുപ്പ്, 32 കറുപ്പ്: പറ്റില്ല', '#3fe08a', 4.2)], 1480),
 'wrong5': wrong_lines([('"ഭൂമി വലുത്, വിടവ് ചെറുത്"', '#ffffff', 0.4), ('വലിപ്പത്തിന് കാര്യമില്ല', '#ff8a7a', 2.8), ('10 ÷ 6.28 = 1.6 m', '#3fe08a', 4.4)], 1460),
 'wrong6': wrong_lines([('"നടുക്ക്, 18-ൽ തുടങ്ങാം"', '#ffffff', 0.4), ('പൊട്ടിയാൽ: 1 + 17 = 18 തവണ', '#ff8a7a', 2.8), ('8-ൽ തുടങ്ങിയാൽ: 8 തവണ മാത്രം', '#3fe08a', 5.8)], 1420),
}

# ------------------------------------------------------------------ shot table
def shot(name, b, t, lt_, dur):
    st = b.get('step', 0)
    fA = face_cam(ARJUN, *ST['A']); fM = face_cam(MEENU, *ST['M'])
    if name == 'title': return (lambda c: title_card(c, t, lt_)), None
    if name.startswith('st_'):
        cams = {'st_wide': [(960, 540, 1.0), (960, 560, 1.15)], 'st_two': [(960, 640, 1.35)], 'st_arjun': [fA, (700, 640, 1.6)], 'st_meenu': [fM, (1230, 660, 1.6)],
                'st_board': [(980, 300, 2.0), (960, 540, 1.0)]}[name]
        return (lambda c: studio_world(c, t, b, lt_)), cams
    if name in WRONG: return (lambda c: WRONG[name](c, lt_)), None
    Q = lambda world, lines: ((lambda c: (world(c), dimq(c), q_overlay(c, lines, lt_))), [(960, 540, 1.0)])
    place = lambda c, x, y, s: tagb(c, x, y, s, prog(lt_, 0.4, 0.3), '#ffd23f', size=30)
    # R1
    if name.startswith('ra_') or name == 'q1':
        mxs = POST if b['spk'] == 'M' else dict(SH=1420, SJ=1180, V=940, F=700, M=430)
        cams = {'ra_wide': [(960, 540, 1.0), (960, 580, 1.12)], 'ra_pan': [(500, 600, 1.4), (1300, 700, 1.4)], 'ra_meenu': [face_cam(MEENU, mxs['M'], RY, 0.5, z=2.6), (mxs['M'] + 40, 760, 1.7)],
                'ra_run': [(760, 720, 1.25), (800, 740, 1.4)], 'ra_meenu2': [(900, 760, 1.6)], 'ra_pass': [(960, 760, 1.5)], 'ra_pass2': [(960, 740, 1.5), (1000, 740, 1.3)], 'ra_cup': [(900, 640, 1.35)]}
        if name == 'q1':
            return Q(lambda c: ra_world(c, t, b, xs=POST), [('മീനു മൂന്നാമതായിരുന്നു', '#ffffff'), ('രണ്ടാമത്തെ ആളെ മറികടന്നു', '#7ab8ff'), ('ഇപ്പോൾ എത്രാം സ്ഥാനം?', '#ffd23f')])
        def d(c):
            if name == 'ra_run': f = sprog(lt_, 0.2, max(1, dur - 0.4)); ra_world(c, t, b, lt_, xs=dict(SH=1400, SJ=1140, V=880, F=620, M=lerp(300, 750, f)))
            elif name == 'ra_meenu2': f = sprog(lt_, 0.2, max(1, dur - 0.4)); ra_world(c, t, b, lt_, xs=dict(SH=1400, SJ=1140, V=lerp(880, 700, f), F=560, M=lerp(750, 920, f)))
            elif name in ('ra_pass', 'ra_pass2'):
                f = sprog(lt_, 0.3, max(1, dur - 0.5))*0.5 + (0.5 if name == 'ra_pass2' else 0)
                ra_world(c, t, b, lt_, xs={k: lerp(PRE[k], POST[k], f) for k in PRE}, ranks=False)
                if name == 'ra_pass': tagb(c, lerp(PRE['SJ'], POST['SJ'], f), 470, 'രണ്ടാമത്', prog(lt_, 0.3, 0.3), '#ffffff', size=34)
            elif name == 'ra_cup': ra_world(c, t, b, lt_, xs=POST, cup=prog(lt_, 0.3, 0.4))
            else: ra_world(c, t, b, lt_, xs=mxs)
            if name == 'ra_pan' and b.get('badge'): place(c, 900, 400, 'മൂന്നാർ')
        return d, cams[name]
    if name == 'a1': return (lambda c: a1_10(c, t, lt_, st)), None
    # R2
    if name in ('lm_top', 'lm_try'):
        def d(c):
            if name == 'lm_top':
                ninecard(c, t, None, 0); ftext(c, '3 വരി × 3 വിളക്ക് = 9', W/2, 125, 60, '#ffd23f')
            else:
                ninecard(c, t, [(0, 0), (2, 0), (2, 2), (0, 2), (0, 1)], 4*clamp((lt_ - 0.1)/max(1.0, dur*0.65)))
                ftext(c, '4 വര കഴിഞ്ഞു...', W/2, 125, 60, '#ffffff')
                p = prog(lt_, dur*0.7, 0.3); x, y = gp((1, 1))
                if p > 0: c.arc(x, y, 64, 0, 2*math.pi); c.set_source_rgba(1, 0.25, 0.2, p); c.set_line_width(10); c.stroke()
                tagb(c, 1470, 480, '1 വിളക്ക് ബാക്കി!', p, '#ff8a7a', size=54)
        return d, None
    if name.startswith('lm_') or name == 'q2':
        cams = {'lm_wide': [(960, 540, 1.0), (1000, 580, 1.14)], 'lm_pan': [(760, 560, 1.4), (1400, 640, 1.4)], 'lm_lamps': [(1240, 890, 2.1), (1240, 870, 1.7)],
                'lm_kunj': [face_cam(KUNJAMMA, 1660, 1066, 0.66, z=2.5), (1560, 780, 1.7)], 'lm_two': [(1260, 780, 1.45)], 'lm_meenu': [face_cam(MEENU, 880, 1070, 0.62, z=2.6), (980, 800, 1.7)]}
        if name == 'q2': return Q(lambda c: lm_world(c, t, b), [('4 നേർവര മാത്രം', '#ffffff'), ('കൈ എടുക്കാൻ പാടില്ല', '#7ab8ff'), ('9 വിളക്കും തൊടണം', '#ffd23f')])
        def d(c):
            lm_world(c, t, b, lt_)
            if name == 'lm_pan' and b.get('badge'): place(c, 1080, 340, 'തൃക്കാർത്തിക')
        return d, cams[name]
    if name == 'a2': return (lambda c: a2_10(c, t, lt_, st)), None
    # R3
    if name == 'tb_rule': return (lambda c: tb_rule(c, t, lt_)), None
    if name == 'tb_plate': return (lambda c: tb_plate(c, t, lt_)), None
    if name.startswith('tb_') or name == 'q3':
        cams = {'tb_wide': [(960, 540, 1.0), (960, 580, 1.12)], 'tb_pan': [(640, 560, 1.4), (1200, 640, 1.4)], 'tb_bottles': [(1270, 790, 2.4), (1260, 760, 1.9)], 'tb_dark': [(1200, 800, 1.35)],
                'tb_amma': [face_cam(SARASWATHI, 830, 1074, 0.74, z=2.4), (900, 720, 1.6)], 'tb_two': [(1250, 740, 1.35)], 'tb_meenu': [face_cam(MEENU, 1690, 1078, 0.72, z=2.4), (1600, 740, 1.6)]}
        if name == 'q3': return Q(lambda c: tb_world(c, t, b), [('ശക്തി 2 + ബുദ്ധി 2, എല്ലാം ഒരുപോലെ', '#ffffff'), ('ഓരോ ദിവസവും ഓരോന്ന് വീതം', '#7ab8ff'), ('2 ദിവസം കൃത്യമായി എങ്ങനെ?', '#ffd23f')])
        def d(c):
            if name == 'tb_dark': tb_world(c, t, b, lt_, dark=1.0 if (lt_ > 0.5 or 0.15 < lt_ < 0.3) else 0.0, fall=clamp((lt_ - 0.6)/1.1) if lt_ > 0.6 else -1)
            else: tb_world(c, t, b, lt_, fall=1.0 if b['spk'] == 'M' else -1)
            if name == 'tb_pan' and b.get('badge'): place(c, 1200, 420, 'പാലക്കാട്')
            if name == 'tb_bottles' and not b.get('badge'): tagb(c, 1270, 612, 'ബാക്കി: 2 + 2', prog(lt_, 0.4, 0.3), '#ffd23f', size=34)
        return d, cams[name]
    if name == 'a3': return (lambda c: a3_10(c, t, lt_, st)), None
    # R4
    if name in ('ch_board2', 'ch_count', 'ch_tiles'): return (lambda c: ch_cards(c, t, lt_, name, dur)), None
    if name.startswith('ch_') or name == 'q4':
        cams = {'ch_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'ch_pan': [(560, 500, 1.4), (1360, 600, 1.4)], 'ch_board': [(960, 900, 2.0), (960, 880, 1.6)],
                'ch_kunj': [face_cam(KUNJAPPAN, 1380, 1180, 0.88, z=2.2), (1260, 700, 1.5)], 'ch_meenu': [face_cam(MEENU, 530, 1180, 0.88, z=2.2), (660, 720, 1.5)], 'ch_two': [(960, 680, 1.25)]}
        if name == 'q4': return Q(lambda c: ch_world(c, t, b), [('ബാക്കി 62 കള്ളി', '#ffffff'), ('31 കട്ട, ഓരോന്നും 2 കള്ളി മൂടും', '#7ab8ff'), ('മുഴുവൻ മൂടാൻ പറ്റുമോ?', '#ffd23f')])
        def d(c):
            ch_world(c, t, b, lt_)
            if name == 'ch_pan' and b.get('badge'): place(c, 960, 300, 'തൃശ്ശൂർ')
        return d, cams[name]
    if name == 'a4': return (lambda c: a4_10(c, t, lt_, st)), None
    # R5
    if name in ('gl_rope', 'gl_rope2'): return (lambda c: gl_cards(c, t, lt_, name)), None
    if name.startswith('gl_') or name == 'q5':
        cams = {'gl_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'gl_pan': [(700, 600, 1.4), (1250, 640, 1.4)], 'gl_globe': [(960, 620, 2.0), (960, 640, 1.7)],
                'gl_thomas': [face_cam(THOMAS, 1420, 1062, 0.68, z=2.5), (1300, 720, 1.6)], 'gl_meenu': [face_cam(MEENU, 510, 1066, 0.68, z=2.5), (640, 740, 1.6)], 'gl_two': [(960, 680, 1.25)]}
        if name == 'q5': return Q(lambda c: gl_world(c, t, b), [('കയർ 40,000 km + 10 m', '#ffffff'), ('മുടിനാര്? പൂച്ച? മീനു?', '#7ab8ff'), ('അടിയിലൂടെ എന്തു കടക്കും?', '#ffd23f')])
        def d(c):
            gl_world(c, t, b, lt_)
            if name == 'gl_pan' and b.get('badge'): place(c, 1250, 330, 'കോട്ടയം')
            if name == 'gl_two': tagb(c, 620, 400, 'മുടിനാര് പോലും കടക്കില്ല!', 1, '#ff8a7a', size=34)
        return d, cams[name]
    if name == 'a5': return (lambda c: a5_10(c, t, lt_, st)), None
    # R6
    if name == 'fl_phone': return (lambda c: fl_phone(c, t, lt_, b)), None
    if name.startswith('fl_') or name == 'q6':
        cams = {'fl_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'fl_pan': [(940, 760, 1.6), (940, 400, 1.6)], 'fl_top': [(860, 200, 2.0), (860, 260, 1.6)],
                'fl_shibu': [face_cam(SHIBU, 1400, 1066, 0.6, z=2.5), (1300, 760, 1.6)], 'fl_drop': [(1080, 760, 1.5)], 'fl_two': [(960, 700, 1.2)], 'fl_meenu': [face_cam(MEENU, 500, 1070, 0.6, z=2.6), (620, 800, 1.6)]}
        if name == 'q6': return Q(lambda c: fl_world(c, t, b), [('36 നില, 2 ഫോൺ', '#ffffff'), ('പൊട്ടിയാൽ ആ ഫോൺ കഴിഞ്ഞു', '#7ab8ff'), ('ഉറപ്പിക്കാൻ എത്ര തവണ ഇടണം?', '#ffd23f')])
        def d(c):
            if name == 'fl_drop': fl_world(c, t, b, lt_, drop=(20, clamp((lt_ - 0.2)/1.3)), crack=True)
            elif name == 'fl_top': fl_world(c, t, b, lt_, fl_tag=(36, '36 നില'))
            elif name == 'fl_two' and b['spk'] == 'M': fl_world(c, t, b, lt_, fl_tag=(18, 'നില 18?'))
            else: fl_world(c, t, b, lt_)
            if name == 'fl_pan' and b.get('badge'): place(c, 560, 520, 'കൊച്ചി')
        return d, cams[name]
    if name == 'a6': return (lambda c: a6_10(c, t, lt_, st)), None
    if name == 'score': return (lambda c: score_card(c, t, lt_)), None
    if name == 'sub': return (lambda c: sub_card(c, t, lt_)), None
    raise KeyError(name)
