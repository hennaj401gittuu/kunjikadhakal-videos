# ====================================================================== Hard Malayalam Riddles #9 (worlds, props, cards, shots) — ALL on-screen text Malayalam
import rbgs2, rbgs3, rbgs4
from rbgs4 import BR_Y
from chars import SHIBU, ANU, THOMAS, LATHA, SAJEEV, VINOD, FAIZAL, MAMMU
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
    ftext(ctx, '#9', 0, 190, 170, '#ffd23f', alpha=prog(lt_, 0.4, 0.3)); ctx.restore()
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
        text(ctx, 'കമന്റ് ചേർക്കൂ...', 520, 885, 34, '#9a9a9a', align='l')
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


# ====================================================================== #9 worlds
def radh(x, y, r0, r1, stops): return rad(x, y, r0, r1, [(o, tuple(hexc(c)) if isinstance(c, str) else c) for o, c in stops])
def _ml(ctx, s, x, y, size, col):
    mlpatch.text(ctx, s, x, y, size, col, align='c')

# ------------------------------------------------------------------ R1 school sports ground
TRK = (880, 985)          # lane feet y (Sajeev lane 1, Vinod lane 2)
def d2x(d): return 300 + d*13.0

def ground9(ctx):
    ctx.set_source(lin(ctx, 0, 0, 0, 640, [(0, '#5aa8e8'), (1, '#e8f0d8')])); ctx.paint()
    rbgs.cloud(ctx, 260, 120, 1.0, 0.85); rbgs.cloud(ctx, 1200, 90, 1.2, 0.8); rbgs.cloud(ctx, 1700, 180, 0.7, 0.7)
    rbgs.hills(ctx, 560, 150, '#7a9ab8', 21, 220); rbgs.hills(ctx, 620, 100, '#5a8a6a', 22, 180)
    # school building (two storeys, tiled roof)
    x0, y0, w, h = 120, 430, 760, 260
    ctx.rectangle(x0, y0, w, h); ctx.set_source(lin(ctx, 0, y0, 0, y0 + h, [(0, '#f4e2b0'), (1, '#d8c088')])); ctx.fill()
    ctx.move_to(x0 - 40, y0 + 10); ctx.line_to(x0 + 60, y0 - 70); ctx.line_to(x0 + w - 60, y0 - 70); ctx.line_to(x0 + w + 40, y0 + 10); ctx.close_path()
    ctx.set_source(lin(ctx, 0, y0 - 70, 0, y0 + 10, [(0, '#c8582a'), (1, '#8a3418')])); ctx.fill()
    for k in range(12):
        ctx.move_to(x0 + 70 + k*55, y0 - 66); ctx.line_to(x0 - 20 + k*68, y0 + 6); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(x0, y0 + 125, w, 14); ctx.set_source_rgba(*hexc('#8a3418')); ctx.fill()
    for r_ in range(2):
        for k in range(8):
            xx = x0 + 40 + k*90; yy = y0 + 30 + r_*130
            ctx.rectangle(xx, yy, 50, 70); ctx.set_source(lin(ctx, 0, yy, 0, yy + 70, [(0, '#3a6a9a'), (1, '#1a3a5a')])); ctx.fill()
            ctx.rectangle(xx + 23, yy, 4, 70); ctx.set_source_rgba(*hexc('#f4e2b0')); ctx.fill()
    # banner
    rrect(ctx, 300, 330, 400, 66, 10); ctx.set_source_rgba(*hexc('#1a5ac8')); ctx.fill()
    _ml(ctx, 'കായികദിനം', 500, 378, 44, '#ffffff')
    for x, s in ((1000, 0.8), (1180, 0.95), (1820, 1.0), (60, 0.7)): rbgs.green_palm(ctx, x, 720, s)
    # spectators' flags string
    for k in range(20):
        x = 900 + k*52; ctx.move_to(x, 520 + 10*math.sin(k*0.9)); ctx.line_to(x + 40, 520 + 10*math.sin(k*0.9 + 0.9)); ctx.line_to(x + 20, 560); ctx.close_path()
        ctx.set_source_rgba(*hexc(['#e84a4a', '#ffd23f', '#3fc76a', '#2a6ae8'][k % 4])); ctx.fill()
    # grass + track
    ctx.rectangle(0, 700, W, 380); ctx.set_source(lin(ctx, 0, 700, 0, H, [(0, '#6ab04a'), (1, '#3a7a2a')])); ctx.fill()
    ctx.rectangle(0, 800, W, 230); ctx.set_source(lin(ctx, 0, 800, 0, 1030, [(0, '#c8583a'), (1, '#a8402a')])); ctx.fill()
    for y in (800, 930, 1030):
        ctx.rectangle(0, y - 3, W, 6); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    for d in range(-10, 101, 10):   # 10 m ticks
        ctx.rectangle(d2x(d) - 2, 1032, 4, 14); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
    ctx.rectangle(d2x(0) - 5, 800, 10, 230); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()        # start line
    for k in range(12):      # chequered finish line
        ctx.rectangle(d2x(100) - 8, 800 + k*19, 8, 19); ctx.set_source_rgba(*(((0.05, 0.05, 0.05, 1), (1, 1, 1, 1))[k % 2])); ctx.fill()
        ctx.rectangle(d2x(100), 800 + k*19, 8, 19); ctx.set_source_rgba(*(((1, 1, 1, 1), (0.05, 0.05, 0.05, 1))[k % 2])); ctx.fill()
    for y in (790, 1040):     # finish posts
        ctx.rectangle(d2x(100) - 6, y - 180, 12, 180); ctx.set_source_rgba(*hexc('#e8e8e8')); ctx.fill()
    _ml(ctx, '0 m', d2x(0), 1070, 30, '#ffffff'); _ml(ctx, '100 m', d2x(100), 1070, 30, '#ffffff')
rbgs.BUILDERS['ground9'] = ground9

def runner(ctx, t, spec, d, lane, run=True, expr='neutral', face=1, talk=0.0, arms=None):
    po = dict(face=face, expr=expr, walk=1.0 if run else 0.0, lean=0.12*face if run else 0.0, talk=talk)
    if arms: po.update(arms)
    human(ctx, d2x(d), TRK[lane], 0.40, spec, po, t*1.6 if run else t)

def gr_world(ctx, t, b, lt_=0.0, ds=(0, 0), run=False, meenu_=False, tags=None, rib=False):
    rbgs.paint(ctx, 'ground9')
    if rib:   # finish ribbon
        ctx.move_to(d2x(100), 640); ctx.line_to(d2x(100), 860); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.set_line_width(6); ctx.stroke()
    runner(ctx, t, SAJEEV, ds[0], 0, run, expr='smile' if not run else 'neutral')
    tv = talk_of(b, 'V', t)
    runner(ctx, t, VINOD, ds[1], 1, run, expr=('shock' if b['spk'] == 'V' else 'neutral'), talk=tv,
           arms=dict(arm_r='point') if b['spk'] == 'V' and not run else None)
    if meenu_ or b['spk'] == 'M': meenu(ctx, b, t, 1780, 1075, 0.55, -1, expr='smug')
    for (x, y, s, col) in (tags or []): tagb(ctx, x, y, s, prog(lt_, 0.3, 0.3), col, size=34)

def a1_9(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, ['ഓട്ടം 1: സജീവ് 100 m = വിനോദ് 90 m', 'ഓട്ടം 2: സജീവ് 100 m ഓടുമ്പോൾ...', 'അവസാന 10 m: വേഗം കൂടിയ ആൾ മുന്നിൽ'][step], W/2, 125, 56, '#ffd23f')
    X0, X1 = 360, 1700
    def dx(d): return X0 + (d + 10)*(X1 - X0)/110.0
    for k, (y, spec, lab) in enumerate(((430, SAJEEV, 'സജീവ്'), (740, VINOD, 'വിനോദ്'))):
        rrect(ctx, X0 - 20, y - 40, X1 - X0 + 40, 80, 20); ctx.set_source_rgba(0.75, 0.3, 0.2, 0.9); ctx.fill()
        ftext(ctx, lab, X0 - 50, y + 16, 40, '#ffffff', align='r')
        for d in (0, 100): ctx.rectangle(dx(d) - 4, y - 40, 8, 80); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        if step == 0: f = sprog(lt_, 0.5, 5.0); d = (100 if k == 0 else 90)*f; st = 0
        elif step == 1: f = sprog(lt_, 0.5, 5.5); d = (-10 + 100*f) if k == 0 else 90*f
        else: f = sprog(lt_, 0.4, 4.0); d = (90 + 10*f) if k == 0 else (90 + 9*f)
        human(ctx, dx(d), y + 30, 0.3, spec, dict(face=1, walk=1.0 if 0 < f < 1 else 0.0, lean=0.1), t*1.6)
        if step == 1 and k == 0: tagb(ctx, dx(-10), y - 80, '–10 m', 1, '#ff8a7a', size=30)
    ftext(ctx, '0', dx(0), 870, 34, '#ffffff'); ftext(ctx, '100 m', dx(100), 870, 34, '#ffffff')
    if step == 0: measure(ctx, dx(90), dx(100), 830, '10 m', prog(lt_, 5.6, 0.4), '#ff8a7a')
    if step == 1:
        if lt_ > 6.0:
            ctx.set_source_rgba(*hexc('#7aff8a')); ctx.set_line_width(5); ctx.set_dash([14, 10])
            ctx.move_to(dx(90), 360); ctx.line_to(dx(90), 820); ctx.stroke(); ctx.set_dash([])
        tagb(ctx, dx(90) - 60, 590, 'ഒപ്പത്തിനൊപ്പം!', prog(lt_, 6.2, 0.3), '#7aff8a', size=44)
        measure(ctx, dx(90), dx(100), 960, 'ബാക്കി 10 m', prog(lt_, 7.5, 0.4), '#ffd23f')
    if step == 2:
        tagb(ctx, dx(99), 650, '99 m', prog(lt_, 4.2, 0.3), '#ff8a7a', size=34)
        green_box(ctx, W/2, 990, 'ഉത്തരം – സജീവ് ജയിക്കും (1 m)', prog(lt_, 5.0, 0.35), 54)

# ------------------------------------------------------------------ R2 auto-rickshaw at the church
AX, AY = 1180, 1010
def tyre(ctx, x, y, r, rot=0.0, worn=0.0):
    ctx.arc(x, y, r, 0, 2*math.pi); ctx.set_source(radh(x, y, r*0.5, r, [(0, '#3a3a40'), (1, '#121214')])); ctx.fill()
    for k in range(10):
        a = rot + k*math.pi/5
        ctx.move_to(x + r*0.82*math.cos(a), y + r*0.82*math.sin(a)); ctx.line_to(x + r*0.98*math.cos(a + 0.12), y + r*0.98*math.sin(a + 0.12))
        ctx.set_source_rgba(0.5, 0.5, 0.55, 0.5); ctx.set_line_width(r*0.07); ctx.stroke()
    ctx.arc(x, y, r*0.5, 0, 2*math.pi); ctx.set_source(lin(ctx, x - r, y - r, x + r, y + r, [(0, '#e8e8f0'), (1, '#8a8a96')])); ctx.fill()
    ctx.arc(x, y, r*0.16, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#4a4a52')); ctx.fill()

def auto(ctx, x, y, s, t=0.0, roll=0.0, spare_glow=0.0, nums=0.0):
    """side view Kerala auto-rickshaw facing left, wheels on y"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 8, 330, 22); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    # lower body (black) with yellow canopy
    ctx.move_to(-300, -60); ctx.curve_to(-310, -200, -250, -250, -200, -255); ctx.line_to(-170, -255); ctx.line_to(-170, -60); ctx.close_path()
    ctx.set_source(lin(ctx, -310, 0, -170, 0, [(0, '#2a2a2e'), (1, '#121214')])); ctx.fill()                    # front cowl
    ctx.rectangle(-180, -130, 420, 80); ctx.set_source(lin(ctx, 0, -130, 0, -50, [(0, '#2a2a30'), (1, '#0e0e10')])); ctx.fill()
    ctx.move_to(-205, -250); ctx.curve_to(-180, -400, 220, -420, 260, -330); ctx.line_to(270, -130); ctx.line_to(-150, -130); ctx.close_path()
    ctx.set_source(lin(ctx, 0, -420, 0, -130, [(0, '#ffe04a'), (1, '#e0a810')])); ctx.fill()
    ctx.move_to(-150, -330); ctx.line_to(200, -340); ctx.line_to(230, -150); ctx.line_to(-140, -150); ctx.close_path(); ctx.set_source_rgba(0.08, 0.08, 0.1, 0.92); ctx.fill()   # open side
    ctx.rectangle(-60, -330, 14, 190); ctx.set_source_rgba(*hexc('#e0a810')); ctx.fill()
    rrect(ctx, 0, -230, 210, 80, 18); ctx.set_source(lin(ctx, 0, -230, 0, -150, [(0, '#7a4a2a'), (1, '#4a2a14')])); ctx.fill()   # seat
    ctx.move_to(-300, -60); ctx.line_to(-330, -40); ctx.set_source_rgba(0.6, 0.6, 0.62, 1); ctx.set_line_width(8); ctx.stroke()
    ctx.arc(-305, -150, 18, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff6c8')); ctx.fill()      # headlight
    ctx.rectangle(-190, -110, 60, 22); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
    # spare tyre on the back
    tyre(ctx, 300, -190, 70, roll*0.3)
    if spare_glow > 0:
        ctx.arc(300, -190, 92, 0, 2*math.pi); ctx.set_source_rgba(0.3, 1, 0.5, spare_glow); ctx.set_line_width(8); ctx.stroke()
    tyre(ctx, -250, -50, 58, roll); tyre(ctx, 170, -50, 58, roll)
    ctx.restore()
    if nums > 0:
        for k, (px, py) in enumerate(((-250, -50), (170, -50), (170, -50), (300, -190))):
            if k == 2: continue
            marker(ctx, x + px*s, y + py*s - 110*s, {0: 1, 1: 2, 3: 4}[k], nums)
        tagb(ctx, x + 170*s, y + 60, 'മറുവശത്ത് 3', nums, '#ffffff', size=28)

def au_world(ctx, t, b, lt_=0.0, nums=0.0, glow_=0.0, roll=0.0):
    rbgs.paint(ctx, 'church')
    # auto stand sign
    ctx.rectangle(1640, 640, 14, 360); ctx.set_source_rgba(*hexc('#5a5a62')); ctx.fill()
    rrect(ctx, 1520, 560, 260, 100, 14); ctx.set_source_rgba(*hexc('#1a3a7a')); ctx.fill()
    ftext(ctx, 'ഓട്ടോ സ്റ്റാൻഡ്', 1650, 625, 36, '#ffffff', outline_=False, maxw=230)
    auto(ctx, AX, AY, 0.95, t, roll, glow_, nums)
    P_(ctx, b, t, 'K', KUTTAN, 640, 1060, 0.62, 1, **({'arm_r': 'point'} if b['spk'] == 'K' else {}))
    if b['spk'] == 'M' or b['sec'] == 'r2' and 'au_two' in b['shots']: meenu(ctx, b, t, 300, 1070, 0.58, 1, expr='smug')

def odometer(ctx, x, y, val, p=1.0):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(min(1, p)); ctx.scale(sc, sc)
    rrect(ctx, -300, -90, 600, 180, 30); ctx.set_source_rgba(*hexc('#141826')); ctx.fill()
    ctx.set_source_rgba(*hexc('#ffd23f')); ctx.set_line_width(6); rrect(ctx, -300, -90, 600, 180, 30); ctx.stroke()
    text(ctx, f'{int(val):,} km', 0, 34, 92, '#5aff8a'); ctx.restore()

def topview(ctx, x, y, s, spare_i, t):
    """auto top view: 3 tyre slots (front, rear left, rear right) + spare slot; 4 numbered tyres rotate"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-260, 0); ctx.line_to(160, -150); ctx.line_to(200, -150); ctx.line_to(200, 150); ctx.line_to(160, 150); ctx.close_path()
    ctx.set_source(lin(ctx, -260, 0, 200, 0, [(0, '#ffe04a'), (1, '#e0a810')])); ctx.fill()
    ctx.restore()
    slots = [(-250, 0), (170, -170), (170, 170), (330, 0)]   # front, rear L, rear R, spare
    cols = ['#e84a4a', '#2a6ae8', '#3fc76a', '#e8a02a']
    for k in range(4):
        slot = (k - spare_i) % 4
        sx, sy = slots[slot]
        X, Y = x + sx*s, y + sy*s
        rrect(ctx, X - 55*s, Y - 32*s, 110*s, 64*s, 16*s); ctx.set_source_rgba(*hexc('#1a1a1e')); ctx.fill()
        ctx.set_source_rgba(*hexc(cols[k])); ctx.set_line_width(7*s); rrect(ctx, X - 55*s, Y - 32*s, 110*s, 64*s, 16*s); ctx.stroke()
        text(ctx, str(k + 1), X, Y + 14*s, 40*s, '#ffffff')
        if slot == 3: tagb(ctx, X + 40*s, Y - 80*s, 'വിശ്രമം', 1, '#ffd23f', size=int(30*s) + 6)

def a2_9(ctx, t, lt_, step):
    card(ctx, 'card_green')
    ftext(ctx, ['റോഡിൽ എപ്പോഴും 3 ടയർ മാത്രം', '20,000 × 3 = 60,000 km', '60,000 ÷ 4 = 15,000 km'][step], W/2, 125, 58, '#ffd23f')
    if step == 0:
        si = int(lt_/1.6) % 4
        topview(ctx, 760, 560, 1.15, si, t)
        tagb(ctx, 1520, 420, 'റോഡിൽ: 3', prog(lt_, 1.0, 0.3), '#ffffff', size=48)
        tagb(ctx, 1520, 560, 'സ്റ്റെപ്പിനി: 1', prog(lt_, 2.2, 0.3), '#ffd23f', size=48)
        tagb(ctx, 1520, 700, 'മാറി മാറി', prog(lt_, 4.0, 0.3), '#7aff8a', size=48)
        return
    if step == 1:
        for k in range(3):
            p = prog(lt_, 0.6 + k*0.9, 0.4)
            rrect(ctx, 360, 300 + k*150, 1200*p, 100, 16); ctx.set_source_rgba(*hexc('#2a6ae8')); ctx.fill()
            if p > 0.5: text(ctx, '20,000 km', 360 + 600*p, 368 + k*150, 54, '#ffffff')
        tagb(ctx, W/2, 860, 'ആകെ ടയർ ഓട്ടം = 60,000 km', prog(lt_, 4.5, 0.3), '#7aff8a', size=52)
        return
    cols = ['#e84a4a', '#2a6ae8', '#3fc76a', '#e8a02a']
    for k in range(4):
        p = prog(lt_, 0.6 + k*0.6, 0.4)
        x = 330 + k*420
        tyre(ctx, x, 460, 110*back(min(1, p)) + 0.01, t*0.5)
        ctx.arc(x, 460, 125, 0, 2*math.pi); ctx.set_source_rgba(*hexc(cols[k], p)); ctx.set_line_width(8); ctx.stroke()
        tagb(ctx, x, 680, '15,000', prog(lt_, 3.5 + k*0.3, 0.3), '#ffffff', size=50)
    green_box(ctx, W/2, 940, 'ഉത്തരം – 15,000 km', prog(lt_, 6.5, 0.35), 58)

# ------------------------------------------------------------------ R3 river crossing with an 80 kg boat
FAM = {'R': (RAJU, 0.55), 'A': (ANU, 0.44), 'L': (LATHA, 0.44)}
def rv_world(ctx, t, b, lt_=0.0, wts=False, sign=True):
    rbgs.paint(ctx, 'river')
    bob = 6*math.sin(t*2)
    boat(ctx, 900, 930 + bob, 0.8)
    ctx.move_to(1080, 700 + bob); ctx.line_to(1130, 990 + bob); ctx.set_source_rgba(*hexc('#6a4a2a')); ctx.set_line_width(9); ctx.stroke()  # oar
    if sign:
        ctx.rectangle(1302, 800, 14, 230); ctx.set_source_rgba(*hexc('#5a3818')); ctx.fill()
        rrect(ctx, 1170, 710, 280, 110, 14); ctx.set_source_rgba(*hexc('#fff4d8')); ctx.fill()
        ctx.set_source_rgba(*hexc('#c8302a')); ctx.set_line_width(6); rrect(ctx, 1170, 710, 280, 110, 14); ctx.stroke()
        ftext(ctx, 'പരമാവധി', 1310, 755, 32, '#7a2a1a', outline_=False)
        ftext(ctx, '80 കിലോ', 1310, 805, 44, '#c8302a', outline_=False)
    for k, (key, x) in enumerate((('R', 300), ('A', 480), ('L', 620))):
        spec, s = FAM[key]
        po = dict(face=1, expr='neutral', arm_l='down', arm_r='down')
        if key == 'R':
            po.update(talk=talk_of(b, 'R', t), expr='smile' if b['spk'] == 'R' else 'think', arm_r='point' if b['spk'] == 'R' else 'down', arm_l='hip')
        human(ctx, x, 1050, s, spec, po, t)
        if wts: tagb(ctx, x, 1050 - 700*s - 40, ('80 കിലോ' if key == 'R' else '40 കിലോ'), prog(lt_, 0.4 + k*0.6, 0.3), '#ffd23f', size=30)
    if b['spk'] == 'M' or 'rv_mtwo' in b['shots']: meenu(ctx, b, t, 1780, 1075, 0.55, -1, expr='shock')

CROSS = [('AL', 1), ('A', -1), ('R', 1), ('L', -1), ('AL', 1)]
def cross_state(n):
    """after n crossings: (set on left bank, boat side 0=left 1=right)"""
    left = set('RAL'); side = 0
    for who, d in CROSS[:n]:
        for c in who: (left.discard(c) if d > 0 else left.add(c))
        side = 1 if d > 0 else 0
    return left, side

def a3_9(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, ['1. അനു + ലത അക്കരെ   2. അനു തിരികെ', '3. രാജു അക്കരെ   4. ലത തിരികെ', '5. അനു + ലത അക്കരെ = 5 തവണ'][step], W/2, 120, 56, '#ffd23f')
    # river + banks
    ctx.rectangle(560, 260, 800, 520); ctx.set_source(lin(ctx, 0, 260, 0, 780, [(0, '#3a8ac8'), (1, '#1a5a8a')])); ctx.fill()
    for xb, lab in ((300, 'ഇക്കര'), (1620, 'അക്കരെ')):
        rrect(ctx, xb - 260, 260, 520, 520, 20); ctx.set_source_rgba(*hexc('#8ab05a')); ctx.fill()
        tagb(ctx, xb, 830, lab, 1, '#ffffff', size=40)
    seq = {0: (0, 2), 1: (2, 4), 2: (4, 5)}[step]
    per = 3.2
    k = min(seq[1] - 1, seq[0] + int(lt_/per)); f = sprog(lt_ - (k - seq[0])*per, 0.3, 2.2)
    left, side = cross_state(k)
    who, d = CROSS[k]
    bx0, bx1 = (700, 1220) if d > 0 else (1220, 700)
    bx = lerp(bx0, bx1, f)
    boat(ctx, bx, 580, 0.7)
    order = {'R': 0, 'A': 1, 'L': 2}
    for c in 'RAL':
        spec, s = FAM[c]; ss = s*0.7
        if c in who:
            human(ctx, bx - 70 + 110*who.index(c), 565, ss, spec, dict(face=1 if d > 0 else -1), t)
        elif c in left:
            human(ctx, 130 + order[c]*120, 700, ss, spec, dict(face=1), t)
        else:
            human(ctx, 1450 + order[c]*120, 700, ss, spec, dict(face=-1), t)
    for j in range(5):
        done = j < k or (j == k and f > 0.95)
        x = 560 + j*200
        ctx.arc(x, 960, 46, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2fa86a' if done else '#2a2f45')); ctx.fill()
        text(ctx, str(j + 1), x, 978, 50, '#ffffff')
    if step == 2: green_box(ctx, W/2, 960, 'ഉത്തരം – 5 തവണ', prog(lt_, 3.8, 0.35), 56)

# ------------------------------------------------------------------ R4 the stone in the boat (Kumarakom pond)
WL = 760      # pond water line
def pond9(ctx):
    ctx.set_source(lin(ctx, 0, 0, 0, 560, [(0, '#6ab0e8'), (1, '#f0e4c0')])); ctx.paint()
    rbgs.cloud(ctx, 360, 120, 1.0, 0.85); rbgs.cloud(ctx, 1500, 100, 1.1, 0.8)
    rbgs.hills(ctx, 520, 90, '#6a9a7a', 31, 200)
    ctx.rectangle(0, 500, W, 120); ctx.set_source(lin(ctx, 0, 500, 0, 620, [(0, '#5a9a4a'), (1, '#3a7a32')])); ctx.fill()
    # house with tiled roof behind
    ctx.rectangle(1300, 420, 380, 170); ctx.set_source(lin(ctx, 0, 420, 0, 590, [(0, '#f4ead0'), (1, '#d8c8a0')])); ctx.fill()
    ctx.move_to(1260, 430); ctx.line_to(1340, 350); ctx.line_to(1640, 350); ctx.line_to(1720, 430); ctx.close_path(); ctx.set_source(lin(ctx, 0, 350, 0, 430, [(0, '#c8582a'), (1, '#8a3418')])); ctx.fill()
    ctx.rectangle(1450, 480, 70, 110); ctx.set_source_rgba(*hexc('#5a3818')); ctx.fill()
    for x, s in ((120, 0.9), (330, 0.75), (1150, 0.8), (1800, 1.0), (980, 0.7)): rbgs.green_palm(ctx, x, 640, s)
    # laterite steps of the pond (back side)
    for k in range(4):
        y = 600 + k*40; ctx.rectangle(0, y, W, 40); ctx.set_source(lin(ctx, 0, y, 0, y + 40, [(0, '#c86a3a'), (1, '#8a4222')])); ctx.fill()
        for j in range(24): ctx.rectangle(j*82 + (k % 2)*40, y, 3, 40); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.fill()
    ctx.rectangle(0, WL, W, H - WL); ctx.set_source(lin(ctx, 0, WL, 0, H, [(0, '#3a8a9a'), (1, '#0e3a4a')])); ctx.fill()
    for k in range(10):
        y = WL + 20 + k*28; ctx.move_to(100 + (k*173) % 1500, y); ctx.line_to(260 + (k*173) % 1500, y); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.set_line_width(3); ctx.stroke()
    # front step (near bank)
    ctx.rectangle(0, 1040, W, 40); ctx.set_source(lin(ctx, 0, 1040, 0, 1080, [(0, '#c86a3a'), (1, '#7a3a1a')])); ctx.fill()
rbgs.BUILDERS['pond9'] = pond9

STX = 1700
def stick(ctx, level_cm=100.0, hl=0.0):
    """measuring post in the water at the right; water line WL = level_cm"""
    ctx.rectangle(STX - 22, 520, 44, 520); ctx.set_source(lin(ctx, STX - 22, 0, STX + 22, 0, [(0, '#f4f4f0'), (1, '#b8b8b0')])); ctx.fill()
    for k in range(-4, 9):
        y = WL - k*40 - (level_cm - 100)*4
        if 520 < y < 1040:
            ctx.rectangle(STX - 22, y - 2, 30 if k % 2 == 0 else 18, 4); ctx.set_source_rgba(*hexc('#c8302a')); ctx.fill()
            if k % 2 == 0: text(ctx, str(100 + k*10), STX + 60, y + 12, 26, '#ffffff')
    if hl > 0:
        ctx.rectangle(STX - 40, WL - 3, 80, 6); ctx.set_source_rgba(1, 0.85, 0.2, hl); ctx.fill()

def stone(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, 10); ctx.curve_to(-70, -40, -20, -66, 20, -60); ctx.curve_to(66, -52, 74, -10, 60, 14); ctx.curve_to(30, 30, -30, 30, -60, 10); ctx.close_path()
    ctx.set_source(radh(-15, -30, 5, 80, [(0, '#9a9aa2'), (1, '#3a3a42')])); ctx.fill()
    ctx.move_to(-30, -30); ctx.line_to(-5, -15); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()

def pd_world(ctx, t, b, lt_=0.0, throw=0.0, level=100.0, hl=0.0, tags=None):
    rbgs.paint(ctx, 'pond9')
    stick(ctx, level, hl)
    bob = 5*math.sin(t*2)
    bx, by = 900, WL + 40 + bob
    js = b['spk'] == 'J'
    up = throw > 0
    human(ctx, bx + 60, by - 5, 0.36, JOSE, dict(face=-1, talk=talk_of(b, 'J', t), expr='smug' if js else 'neutral', arm_r='up' if up else ('point' if js else 'down'), arm_l='hip'), t)
    boat(ctx, bx, by + 10, 1.0)
    if throw <= 0: stone(ctx, bx - 120, by - 20, 0.8)
    elif throw < 1:
        f = throw; sx = lerp(bx - 60, bx - 420, f); sy = lerp(by - 200, WL + 10, f) - 260*math.sin(math.pi*f)
        stone(ctx, sx, sy, 0.75)
    else:
        f = clamp(throw - 1)
        for k in range(3):
            r = 30 + (f*2 + k*0.3) % 1*160
            ctx.save(); ctx.translate(bx - 420, WL + 10); ctx.scale(1, 0.2); ctx.arc(0, 0, r, 0, 2*math.pi); ctx.restore()
            ctx.set_source_rgba(1, 1, 1, 0.5*(1 - ((f*2 + k*0.3) % 1))); ctx.set_line_width(4); ctx.stroke()
    if b['spk'] == 'M' or 'pd_mtwo' in b['shots']: meenu(ctx, b, t, 260, 1078, 0.58, 1, expr='smug')
    for (x, y, s, col) in (tags or []): tagb(ctx, x, y, s, prog(lt_, 0.3, 0.3), col, size=34)

def a4_9(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, ['വള്ളത്തിൽ: 30 കിലോ = 30 ലിറ്റർ തള്ളും', 'അടിയിൽ: വലിപ്പം മാത്രം = 12 ലിറ്റർ', '30 ലിറ്റർ → 12 ലിറ്റർ: വെള്ളം താഴും'][step], W/2, 125, 56, '#ffd23f')
    for i, (x, lab) in enumerate(((520, 'കല്ല് വള്ളത്തിൽ'), (1400, 'കല്ല് അടിയിൽ'))):
        if i == 1 and step == 0: continue
        lvl = 520 if i == 0 else (520 if step == 1 else lerp(520, 556, sprog(lt_, 0.5, 2.0)))
        rrect(ctx, x - 330, 260, 660, 560, 24); ctx.set_source_rgba(1, 1, 1, 0.08); ctx.fill()
        ctx.rectangle(x - 300, lvl, 600, 790 - lvl); ctx.set_source(lin(ctx, 0, lvl, 0, 790, [(0, '#3a9ad8'), (1, '#0e4a7a')])); ctx.fill()
        ctx.rectangle(x - 300, 790, 600, 24); ctx.set_source_rgba(*hexc('#7a5a3a')); ctx.fill()
        boat(ctx, x, lvl + 10, 0.55)
        if i == 0:
            stone(ctx, x - 20, lvl - 30, 0.8)
            tagb(ctx, x, 360, '30 ലിറ്റർ', prog(lt_, 2.0, 0.3) if step == 0 else 1, '#7ab8ff', size=48)
        else:
            stone(ctx, x + 120, 788, 0.8)
            tagb(ctx, x + 120, 700, '12 ലിറ്റർ', prog(lt_, 3.0, 0.3) if step == 1 else 1, '#ffb070', size=40)
        ftext(ctx, lab, x, 880, 40, '#ffffff')
        ctx.set_dash([12, 8]); ctx.move_to(x - 320, 520); ctx.line_to(x + 320, 520); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(3); ctx.stroke(); ctx.set_dash([])
    if step == 1: tagb(ctx, W/2, 960, 'കല്ലിന് വെള്ളത്തിന്റെ 2.5 ഇരട്ടി കനം: 30 ÷ 2.5 = 12', prog(lt_, 5.5, 0.3), '#ffffff', size=40)
    if step == 2:
        xmark(ctx, 1740, 520, 0, 0)
        ctx.move_to(1760, 480); ctx.line_to(1760, 600); ctx.line_to(1740, 575); ctx.move_to(1760, 600); ctx.line_to(1780, 575)
        ctx.set_source_rgba(*hexc('#ff8a7a', prog(lt_, 2.4, 0.3))); ctx.set_line_width(8); ctx.stroke()
        green_box(ctx, W/2, 990, 'ഉത്തരം – വെള്ളം താഴും', prog(lt_, 3.6, 0.35), 56)

# ------------------------------------------------------------------ R5 ten sacks, one weighing (Faizal Jewellery)
SKX = [300 + k*112 for k in range(10)]
def sack(ctx, x, y, s, n, hl=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-48, 0); ctx.curve_to(-60, -60, -45, -110, -24, -122); ctx.line_to(24, -122); ctx.curve_to(45, -110, 60, -60, 48, 0); ctx.close_path()
    ctx.set_source(lin(ctx, -60, 0, 60, 0, [(0, '#a8844a'), (0.5, '#e0c080'), (1, '#8a6a3a')])); ctx.fill()
    for k in range(5): ctx.move_to(-40 + k*20, -110); ctx.line_to(-44 + k*22, -4); ctx.set_source_rgba(0.4, 0.3, 0.1, 0.25); ctx.set_line_width(2); ctx.stroke()
    ctx.move_to(-26, -122); ctx.curve_to(-10, -140, 10, -140, 26, -122); ctx.set_source_rgba(*hexc('#6a4a1a')); ctx.set_line_width(6); ctx.stroke()
    if hl > 0:
        ctx.move_to(-48, 0); ctx.curve_to(-60, -60, -45, -110, -24, -122); ctx.line_to(24, -122); ctx.curve_to(45, -110, 60, -60, 48, 0); ctx.close_path()
        ctx.set_source_rgba(1, 0.3, 0.2, hl); ctx.set_line_width(8); ctx.stroke()
    ctx.arc(0, -55, 24, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffffff')); ctx.fill()
    text(ctx, str(n), 0, -44, 30, '#1a1a1a'); ctx.restore()

def silver(ctx, x, y, r, glint=0.0):
    ctx.arc(x, y, r, 0, 2*math.pi); ctx.set_source(radh(x - r*0.3, y - r*0.3, r*0.1, r, [(0, '#ffffff'), (0.5, '#d0d4dc'), (1, '#7a7e8a')])); ctx.fill()
    ctx.arc(x, y, r*0.78, 0, 2*math.pi); ctx.set_source_rgba(0.4, 0.42, 0.5, 0.6); ctx.set_line_width(max(1, r*0.08)); ctx.stroke()

def dscale(ctx, x, y, s, reading='', p=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -150, -40, 300, 50, 10); ctx.set_source(lin(ctx, 0, -40, 0, 10, [(0, '#e8e8ee'), (1, '#8a8a96')])); ctx.fill()
    rrect(ctx, -170, -70, 340, 36, 10); ctx.set_source(lin(ctx, 0, -70, 0, -34, [(0, '#f6f6fa'), (1, '#c0c0c8')])); ctx.fill()
    rrect(ctx, -90, -30, 180, 34, 6); ctx.set_source_rgba(*hexc('#10201a')); ctx.fill()
    if reading: text(ctx, reading, 0, -4, 28, '#5aff8a')
    ctx.restore()

def jw_world(ctx, t, b, lt_=0.0, hl=None, coins=False, reading=''):
    rbgs.paint(ctx, 'jewel')
    board(ctx, 960, 90, 640, 108, 'ഫൈസൽ ജ്വല്ലറി', bg='#8a5a10', size=56)
    human(ctx, 1460, 1120, 0.72, FAIZAL, dict(face=-1, talk=talk_of(b, 'FA', t), expr='think' if b['spk'] == 'FA' else 'neutral', arm_r='point' if b['spk'] == 'FA' else 'down', arm_l='chin' if b['spk'] == 'FA' else 'hip'), t)
    paint_clip(ctx, 'jewel', 762)
    for k, x in enumerate(SKX): sack(ctx, x, 775, 0.9, k + 1, 1.0 if hl == k + 1 else 0.0)
    dscale(ctx, 1600, 780, 1.1, reading)
    if coins:
        for k in range(12): silver(ctx, 1520 + (k % 6)*30, 700 - (k // 6)*16, 16)
    if b['spk'] == 'M' or 'jw_mtwo' in b['shots']: meenu(ctx, b, t, 170, 1090, 0.72, 1, expr='shock')

def a5_9(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, ['ചാക്ക് 1-ൽ നിന്ന് 1, ചാക്ക് 2-ൽ നിന്ന് 2 ... ചാക്ക് 10-ൽ നിന്ന് 10', '1 + 2 + ... + 10 = 55 നാണയം = 550 ഗ്രാം', '550 – 543 = 7 ഗ്രാം കുറവ് = ചാക്ക് 7'][step], W/2, 120, 52, '#ffd23f')
    for k in range(10):
        x = 200 + k*170
        hl = 1.0 if (step == 2 and k == 6 and lt_ > 4.5) else 0.0
        sack(ctx, x, 460, 1.15, k + 1, hl)
        n = k + 1
        shown = n if step > 0 else int(clamp((lt_ - 0.6 - k*0.6)/0.5)*n + 0.999) if lt_ > 0.6 + k*0.6 else 0
        for j in range(shown):
            silver(ctx, x - 22 + (j % 2)*44, 560 + (j // 2)*36, 18)
        if shown: text(ctx, str(n), x, 800, 40, '#ffffff')
    if step >= 1:
        dscale(ctx, W/2, 960, 1.6, '550 g' if step == 1 else ('543 g' if lt_ > 1.0 else ''), 1)
        if step == 1: tagb(ctx, 1500, 900, 'എല്ലാം ശരിയെങ്കിൽ', prog(lt_, 3.0, 0.3), '#ffffff', size=36)
    if step == 2:
        tagb(ctx, 420, 920, '7 ഗ്രാം കുറവ്', prog(lt_, 3.0, 0.3), '#ff8a7a', size=44)
        green_box(ctx, 1480, 930, 'ഉത്തരം – കുറവ് = ചാക്ക് നമ്പർ', prog(lt_, 6.0, 0.35), 44)

# ------------------------------------------------------------------ R6 watermelons (Mammu's fruit stall)
def melon(ctx, x, y, r, rot=0.0, cut=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(1, 0.82)
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source(radh(-r*0.3, -r*0.35, r*0.1, r, [(0, '#5ac85a'), (1, '#1a5a22')])); ctx.fill()
    for k in range(-3, 4):
        ctx.move_to(k*r*0.28, -r*0.95); ctx.curve_to(k*r*0.42, -r*0.3, k*r*0.42, r*0.3, k*r*0.28, r*0.95)
        ctx.set_source_rgba(0.05, 0.25, 0.08, 0.7); ctx.set_line_width(r*0.1); ctx.stroke()
    ctx.restore()
    if cut:
        ctx.save(); ctx.translate(x, y)
        ctx.move_to(-r, 0); ctx.arc_negative(0, 0, r, math.pi, 0); ctx.close_path(); ctx.set_source_rgba(*hexc('#1a5a22')); ctx.fill()
        ctx.move_to(-r*0.9, 0); ctx.arc_negative(0, 0, r*0.9, math.pi, 0); ctx.close_path(); ctx.set_source_rgba(*hexc('#f2f6d8')); ctx.fill()
        ctx.move_to(-r*0.8, 0); ctx.arc_negative(0, 0, r*0.8, math.pi, 0); ctx.close_path(); ctx.set_source_rgba(*hexc('#e8323a')); ctx.fill()
        for k in range(7): ellipse(ctx, -r*0.5 + k*r*0.17, -r*0.35 - (k % 2)*r*0.15, r*0.04, r*0.07); ctx.set_source_rgba(0.1, 0.05, 0.05, 1); ctx.fill()
        ctx.restore()

MELONS = []
for row in range(4):
    for k in range(7 - row):
        MELONS.append((300 + k*92 + row*46, 1000 - row*62, 52 - row*2, (k*0.7 + row) % 1.0 - 0.5))
def mk_world(ctx, t, b, lt_=0.0, shrink=0.0, sun=0.0, tag=None):
    rbgs.paint(ctx, 'market')
    board(ctx, 640, 428, 440, 92, 'മമ്മുക്കയുടെ പഴക്കട', bg='#1a6a3a', size=44)
    if sun > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 0.6, 0.1, 0.18*sun); ctx.fill()
        ctx.arc(1560, 150, 90, 0, 2*math.pi); ctx.set_source_rgba(1, 0.9, 0.4, sun); ctx.fill()
        glow(ctx, 1560, 150, 380, (1, 0.8, 0.3), 0.5*sun)
        for k in range(10):
            a = k*math.pi/5 + t*0.3; ctx.move_to(1560 + 120*math.cos(a), 150 + 120*math.sin(a)); ctx.line_to(1560 + 170*math.cos(a), 150 + 170*math.sin(a))
            ctx.set_source_rgba(1, 0.85, 0.3, sun); ctx.set_line_width(8); ctx.stroke()
    rrect(ctx, 240, 1010, 760, 70, 8); ctx.set_source(lin(ctx, 0, 1010, 0, 1080, [(0, '#8a5a30'), (1, '#4a2e14')])); ctx.fill()
    sc_ = 1 - 0.22*shrink
    for (x, y, r, rot) in MELONS: melon(ctx, x, y, r*sc_, rot)
    melon(ctx, 1000, 1000, 60*sc_, 0, cut=True)
    if sun > 0:
        for k in range(6):
            x = 320 + k*120; ph = (t*0.8 + k*0.3) % 1
            ctx.move_to(x, 760 - ph*160); ctx.curve_to(x + 15, 740 - ph*160, x - 15, 720 - ph*160, x, 700 - ph*160)
            ctx.set_source_rgba(1, 1, 1, 0.5*(1 - ph)); ctx.set_line_width(4); ctx.stroke()
    P_(ctx, b, t, 'MM', MAMMU, 1250, 1050, 0.66, -1, **({'arm_r': 'point'} if b['spk'] == 'MM' else {}))
    if b['spk'] == 'M' or 'mk_mtwo' in b['shots']: meenu(ctx, b, t, 1720, 1066, 0.6, -1, expr='smug')
    if tag: tagb(ctx, 650, 640, tag, prog(lt_, 0.3, 0.3), '#ffd23f', size=40)

def a6_9(ctx, t, lt_, step):
    card(ctx, 'card_green')
    ftext(ctx, ['100 കിലോ: വെള്ളം 99 + ബാക്കി 1', 'പിറ്റേന്ന്: ആ 1 കിലോ = 2%', '2% = 1 കിലോ  →  100% = 50 കിലോ'][step], W/2, 125, 58, '#ffd23f')
    X0, L = 260, 1400
    def bar(y, total_w, water_frac, lab_w, lab_d, p):
        if p <= 0: return
        w = total_w*p
        rrect(ctx, X0, y, w*water_frac, 130, 14); ctx.set_source_rgba(*hexc('#2a8ae8')); ctx.fill()
        ctx.rectangle(X0 + w*water_frac, y, w*(1 - water_frac), 130); ctx.set_source_rgba(*hexc('#ff8a3a')); ctx.fill()
        if p > 0.6:
            text(ctx, lab_w, X0 + w*water_frac/2, y + 82, 52, '#ffffff')
            tagb(ctx, X0 + w + 120, y + 65, lab_d, 1, '#ffb070', size=38)
    if step == 0:
        bar(320, L, 0.99, 'വെള്ളം 99 കിലോ', 'ബാക്കി 1 കിലോ', prog(lt_, 0.5, 0.8))
        melon(ctx, W/2, 760, 140, 0, cut=True)
        tagb(ctx, W/2, 960, 'ഈ 1 കിലോ മാറില്ല', prog(lt_, 5.5, 0.3), '#7aff8a', size=48)
        return
    bar(300, L, 0.99, 'ഇന്നലെ: 100 കിലോ', '1 കിലോ', 1)
    if step == 1:
        bar(560, L, 0.98, 'വെള്ളം 98%', '1 കിലോ = 2%', prog(lt_, 0.8, 0.8))
        tagb(ctx, W/2, 850, 'ബാക്കി: 1% ൽ നിന്ന് 2% ആയി', prog(lt_, 4.0, 0.3), '#ffffff', size=46)
        return
    f = sprog(lt_, 1.0, 2.5)
    bar(560, L*lerp(1, 0.5, f), 0.98, '49 കിലോ', '1 കിലോ', 1)
    measure(ctx, X0, X0 + L*lerp(1, 0.5, f), 780, 'ആകെ ' + ('50' if f > 0.95 else '?') + ' കിലോ', 1, '#7aff8a')
    green_box(ctx, W/2, 960, 'ഉത്തരം – 50 കിലോ', prog(lt_, 5.5, 0.35), 58)

WRONG = {
 'wrong1': wrong_lines([('"10 m പിന്നിൽ = സമനില"', '#ffffff', 0.4), ('90 m-ൽ രണ്ടുപേരും ഒപ്പം', '#ff8a7a', 3.0), ('അവസാന 10 m: സജീവ് ജയിക്കും', '#3fe08a', 5.5)], 1380),
 'wrong2': wrong_lines([('"ഓരോ ടയറും 20,000 km"', '#ffffff', 0.4), ('റോഡിൽ ഒരേസമയം 3 മാത്രം', '#ff8a7a', 3.0), ('20,000 × 3 ÷ 4 = 15,000', '#3fe08a', 5.0)], 1360),
 'wrong3': wrong_lines([('"3 തവണ മതി"', '#ffffff', 0.4), ('വള്ളം തിരികെ കൊണ്ടുവരണം', '#ff8a7a', 2.8), ('ശരി: 5 തവണ', '#3fe08a', 5.0)], 1180),
 'wrong4': wrong_lines([('"കല്ല് വീണാൽ വെള്ളം പൊങ്ങും"', '#ffffff', 0.4), ('വള്ളത്തിൽ: ഭാരത്തിനു തുല്യം 30 L', '#ff8a7a', 3.0), ('അടിയിൽ: വലിപ്പം മാത്രം 12 L', '#3fe08a', 5.5)], 1440),
 'wrong5': wrong_lines([('"ഓരോ ചാക്കും തൂക്കണം"', '#ffffff', 0.4), ('ഓരോ ചാക്കിൽ നിന്നും വേറെ എണ്ണം', '#ff8a7a', 3.0), ('കുറവുള്ള ഗ്രാം = ചാക്ക് നമ്പർ', '#3fe08a', 6.0)], 1360),
 'wrong6': wrong_lines([('"99 കിലോ"', '#ffffff', 0.4), ('ബാക്കി 1 കിലോ: 1% → 2%', '#ff8a7a', 3.5), ('ആകെ പകുതി: 50 കിലോ', '#3fe08a', 6.5)], 1180),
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
    fr = clamp(lt_/max(1.0, dur))
    # R1 ground
    if name.startswith('gr_') or name == 'q1':
        cams = {'gr_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'gr_pan': [(600, 600, 1.5), (1300, 760, 1.5)], 'gr_two': [(340, 760, 1.9), (320, 760, 1.6)],
                'gr_race1': [(960, 700, 1.25), (1100, 720, 1.4)], 'gr_finish': [(1520, 760, 1.9), (1500, 760, 1.6)],
                'gr_vinod': [face_cam(VINOD, d2x(90), TRK[1], 0.4, z=2.6), (d2x(90), 760, 1.8)], 'gr_start2': [(300, 760, 1.8), (500, 700, 1.3)],
                'gr_meenu': [face_cam(MEENU, 1780, 1075, 0.55, z=2.6), (1650, 840, 1.8)], 'gr_mtwo': [(1300, 760, 1.3)]}
        if name == 'q1':
            return Q(lambda c: gr_world(c, t, b, ds=(-10, 0), meenu_=True), [('ഓട്ടം 1: സജീവ് 10 m-ന് ജയിച്ചു', '#ffffff'), ('ഓട്ടം 2: സജീവ് 10 m പിന്നിൽ നിന്ന്', '#7ab8ff'), ('ആരു ജയിക്കും? സമനിലയോ?', '#ffd23f')])
        def d(c):
            if name == 'gr_race1':
                f = sprog(lt_, 0.2, max(1.0, dur - 0.3)); gr_world(c, t, b, lt_, ds=(100*f, 90*f), run=f < 1)
            elif name == 'gr_finish':
                gr_world(c, t, b, lt_, ds=(100, 90), rib=True); measure(c, d2x(90), d2x(100), 1000, '10 m', prog(lt_, 0.4, 0.4), '#ffd23f')
            elif name == 'gr_vinod': gr_world(c, t, b, lt_, ds=(100, 90))
            elif name == 'gr_start2':
                gr_world(c, t, b, lt_, ds=(-10, 0), tags=[(d2x(-10), 760, '110 m', '#ffd23f'), (d2x(0) + 80, 860, '100 m', '#7ab8ff')])
            elif name in ('gr_meenu', 'gr_mtwo'):
                gr_world(c, t, b, lt_, ds=(-10, 0), meenu_=True)
                if name == 'gr_mtwo': tagb(c, 1500, 560, 'സമനില?', 1, '#ff8a7a', size=40)
            else: gr_world(c, t, b, lt_, ds=(0, 0))
            if name == 'gr_two' and b.get('badge'): tagb(c, 340, 520, 'കോട്ടയം', prog(lt_, 0.4, 0.3), '#ffd23f', size=30)
        return d, cams[name]
    if name == 'a1': return (lambda c: a1_9(c, t, lt_, st)), None
    # R2 auto
    if name.startswith('au_') or name == 'q2':
        cams = {'au_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'au_pan': [(700, 500, 1.5), (1250, 700, 1.5)], 'au_auto': [(AX, AY - 180, 2.0), (AX, AY - 160, 1.7)],
                'au_kuttan': [face_cam(KUTTAN, 640, 1060, 0.62, z=2.5), (700, 760, 1.6)], 'au_tyres': [(AX + 20, AY - 160, 1.9)], 'au_swap': [(AX + 120, AY - 160, 2.2), (AX, AY - 160, 1.8)],
                'au_meter': [(AX - 100, 600, 1.5)], 'au_meenu': [face_cam(MEENU, 300, 1070, 0.58, z=2.6), (420, 780, 1.7)], 'au_two': [(900, 700, 1.15)]}
        if name == 'q2':
            return Q(lambda c: au_world(c, t, b), [('3 ചക്രം + 1 സ്റ്റെപ്പിനി = 4 ടയർ', '#ffffff'), ('ഓട്ടോ ഓടിയത്: 20,000 km', '#7ab8ff'), ('ഓരോ ടയറും എത്ര km?', '#ffd23f')])
        def d(c):
            au_world(c, t, b, lt_, nums=prog(lt_, 0.4, 0.4) if name == 'au_tyres' else 0.0, glow_=0.6 + 0.4*math.sin(t*5) if name == 'au_swap' else 0.0,
                     roll=t*2 if name == 'au_swap' else 0.0)
            if name == 'au_swap': tagb(c, AX + 120, AY - 420, 'ടയറുകൾ മാറ്റിയിടും', prog(lt_, 0.3, 0.3), '#7aff8a', size=34)
            if name == 'au_meter': odometer(c, AX - 100, 560, 20000*sprog(lt_, 0.3, 2.5), prog(lt_, 0.1, 0.3))
            if name == 'au_two' and b['spk'] == 'M': tagb(c, 420, 560, 'ഓരോ ടയറും 20,000?', 1, '#ff8a7a', size=34)
        return d, cams[name]
    if name == 'a2': return (lambda c: a2_9(c, t, lt_, st)), None
    # R3 river
    if name.startswith('rv_') or name == 'q3':
        cams = {'rv_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'rv_pan': [(600, 700, 1.5), (1300, 640, 1.5)], 'rv_family': [(470, 780, 1.6), (480, 800, 1.4)],
                'rv_boat': [(900, 880, 2.0), (950, 860, 1.7)], 'rv_sign': [(1310, 780, 2.4), (1200, 800, 1.7)],
                'rv_raju': [face_cam(RAJU, 300, 1050, 0.55, z=2.5), (380, 800, 1.6)], 'rv_meenu': [face_cam(MEENU, 1780, 1075, 0.55, z=2.6), (1650, 840, 1.8)],
                'rv_mtwo': [(1200, 780, 1.3)]}
        if name == 'q3':
            return Q(lambda c: rv_world(c, t, b, wts=True), [('വള്ളം: പരമാവധി 80 കിലോ', '#ffffff'), ('രാജു 80 – അനു 40 – ലത 40', '#7ab8ff'), ('വള്ളം എത്ര തവണ പുഴ കടക്കണം?', '#ffd23f')])
        def d(c):
            rv_world(c, t, b, lt_, wts=name in ('rv_raju', 'rv_family') and b['spk'] == 'R')
            if name == 'rv_family' and b.get('badge'): tagb(c, 470, 420, 'ആലുവ', prog(lt_, 0.4, 0.3), '#ffd23f', size=30)
            if name == 'rv_mtwo': tagb(c, 1500, 560, '80 + 40 = 120?', 1, '#ff8a7a', size=36)
        return d, cams[name]
    if name == 'a3': return (lambda c: a3_9(c, t, lt_, st)), None
    # R4 pond
    if name.startswith('pd_') or name == 'q4':
        cams = {'pd_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'pd_pan': [(600, 640, 1.5), (1300, 640, 1.5)], 'pd_boat': [(900, 700, 2.0), (880, 720, 1.7)],
                'pd_stick': [(STX - 60, WL - 40, 2.6), (STX - 120, WL - 40, 2.0)], 'pd_jose': [face_cam(JOSE, 940, WL + 20, 0.42, z=2.6), (900, 640, 1.8)],
                'pd_throw': [(760, 680, 1.4)], 'pd_meenu': [face_cam(MEENU, 260, 1078, 0.58, z=2.6), (400, 800, 1.7)], 'pd_mtwo': [(700, 760, 1.25)]}
        if name == 'q4':
            return Q(lambda c: pd_world(c, t, b), [('വള്ളത്തിൽ 30 കിലോ കല്ല്', '#ffffff'), ('കല്ല് കുളത്തിന്റെ അടിയിലേക്ക്', '#7ab8ff'), ('വെള്ളം പൊങ്ങുമോ, താഴുമോ?', '#ffd23f')])
        def d(c):
            if name == 'pd_throw': pd_world(c, t, b, lt_, throw=clamp((lt_ - 0.5)/1.2*1.0) if lt_ < 1.7 else 1 + clamp((lt_ - 1.7)/2))
            elif name == 'pd_stick': pd_world(c, t, b, lt_, hl=prog(lt_, 0.4, 0.4), tags=[(STX - 180, WL - 60, '100 cm', '#ffd23f')])
            else: pd_world(c, t, b, lt_)
            if name == 'pd_boat' and b.get('badge'): tagb(c, 900, 520, 'കുമരകം', prog(lt_, 0.4, 0.3), '#ffd23f', size=30)
            if name == 'pd_boat' and not b.get('badge'): tagb(c, 810, 640, '30 കിലോ', prog(lt_, 0.4, 0.3), '#ffd23f', size=30)
            if name == 'pd_mtwo': tagb(c, 420, 560, 'പൊങ്ങും!', 1, '#ff8a7a', size=40)
        return d, cams[name]
    if name == 'a4': return (lambda c: a4_9(c, t, lt_, st)), None
    # R5 jewellery
    if name.startswith('jw_') or name == 'q5':
        cams = {'jw_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'jw_pan': [(600, 640, 1.5), (1300, 640, 1.5)], 'jw_sacks': [(800, 700, 1.7), (850, 690, 1.45)],
                'jw_coin': [(960, 540, 1.0)], 'jw_faizal': [face_cam(FAIZAL, 1460, 1120, 0.72, z=2.4), (1400, 640, 1.6)], 'jw_scale': [(1600, 720, 2.6), (1550, 720, 2.0)],
                'jw_meenu': [face_cam(MEENU, 170, 1090, 0.72, z=2.4), (320, 700, 1.7)], 'jw_mtwo': [(700, 640, 1.2)]}
        if name == 'q5':
            return Q(lambda c: jw_world(c, t, b), [('10 ചാക്ക് – ഒന്നിൽ 9 ഗ്രാം നാണയം', '#ffffff'), ('ശരിയായ നാണയം: 10 ഗ്രാം', '#7ab8ff'), ('ഒറ്റ തൂക്കം – വ്യാജ ചാക്ക് ഏത്?', '#ffd23f')])
        def d(c):
            if name == 'jw_coin':
                card(c, 'card_blue')
                for i, (x, lab, col, r) in enumerate(((620, 'ശരി: 10 ഗ്രാം', '#7aff8a', 170), (1300, 'വ്യാജം: 9 ഗ്രാം', '#ff8a7a', 160))):
                    p = prog(lt_, 0.3 + i*1.5, 0.35)
                    if p <= 0: continue
                    silver(c, x, 480, r*back(min(1, p)))
                    tagb(c, x, 790, lab, p, col, size=54)
                return
            jw_world(c, t, b, lt_, coins=(name == 'jw_scale'), reading='0 g' if name == 'jw_scale' else '')
            if name == 'jw_sacks' and b.get('badge'): tagb(c, 800, 560, 'കോഴിക്കോട്', prog(lt_, 0.4, 0.3), '#ffd23f', size=30)
            if name == 'jw_sacks' and not b.get('badge'): tagb(c, 800, 560, 'ഒരു ചാക്ക് വ്യാജം', prog(lt_, 0.4, 0.3), '#ff8a7a', size=30)
            if name == 'jw_mtwo': tagb(c, 420, 560, 'അസാധ്യം!', 1, '#ff8a7a', size=40)
        return d, cams[name]
    if name == 'a5': return (lambda c: a5_9(c, t, lt_, st)), None
    # R6 market
    if name.startswith('mk_') or name == 'q6':
        cams = {'mk_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'mk_pan': [(600, 640, 1.5), (1300, 640, 1.5)], 'mk_melons': [(640, 880, 2.0), (660, 880, 1.7)],
                'mk_mammu': [face_cam(MAMMU, 1250, 1050, 0.66, z=2.5), (1200, 760, 1.6)], 'mk_sun': [(1000, 500, 1.15)],
                'mk_meenu': [face_cam(MEENU, 1720, 1066, 0.6, z=2.6), (1600, 780, 1.7)], 'mk_mtwo': [(1200, 720, 1.2)]}
        if name == 'q6':
            return Q(lambda c: mk_world(c, t, b), [('100 കിലോ – 99% വെള്ളം', '#ffffff'), ('പിറ്റേന്ന്: 98% വെള്ളം', '#7ab8ff'), ('ആകെ ഭാരം എത്ര കിലോ?', '#ffd23f')])
        def d(c):
            if name == 'mk_sun': mk_world(c, t, b, lt_, shrink=sprog(lt_, 0.5, 3.0), sun=prog(lt_, 0.1, 0.6))
            elif name == 'mk_melons' and b['spk'] == 'MM': mk_world(c, t, b, lt_, tag='100 കിലോ – 99% വെള്ളം')
            elif name == 'mk_melons' and b['spk'] == 'N' and not b.get('badge'): mk_world(c, t, b, lt_, shrink=1.0, tag='പിറ്റേന്ന്: 98% വെള്ളം')
            else: mk_world(c, t, b, lt_, shrink=1.0 if b['spk'] == 'M' else 0.0)
            if name == 'mk_melons' and b.get('badge'): tagb(c, 640, 640, 'കോഴിക്കോട്', prog(lt_, 0.4, 0.3), '#ffd23f', size=30)
            if name == 'mk_mtwo': tagb(c, 1500, 560, '99 കിലോ?', 1, '#ff8a7a', size=40)
        return d, cams[name]
    if name == 'a6': return (lambda c: a6_9(c, t, lt_, st)), None
    if name == 'score': return (lambda c: score_card(c, t, lt_)), None
    if name == 'sub': return (lambda c: sub_card(c, t, lt_)), None
    raise KeyError(name)
