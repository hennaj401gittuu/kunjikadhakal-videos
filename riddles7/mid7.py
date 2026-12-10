# ====================================================================== Hard Malayalam Riddles #7 (worlds, props, cards, shots) — ALL on-screen text Malayalam
import rbgs2, rbgs3, rbgs4
from chars import BABU, KUNJAMMA, VELU, SHIBU, ANU, VINOD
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

SON = dict(SHIBU); SON.update(name='SON', h=0.95, stache='light', beard=None, camera=False)
PAINTER = dict(SHIBU); PAINTER.update(name='PAINTER', camera=False)
VELU7 = dict(RAJU); VELU7.update(name='VELU7')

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
    ftext(ctx, '#7', 0, 190, 170, '#ffd23f', alpha=prog(lt_, 0.4, 0.3)); ctx.restore()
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
        parts = ['', '4/6', '4/6 കിട്ടി!']; n = int(clamp((lt_ - 3.3)/1.2)*2.999)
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

# ------------------------------------------------------------------ R1 photo on the wall
PH = (1000, 330)
def photo_frame(ctx, x, y, s, t=0.0, glow=0.0):
    """old framed portrait (young man, the SON) on the wall; centre (x, y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -190); ctx.line_to(-60, -150); ctx.move_to(0, -190); ctx.line_to(60, -150); ctx.set_source_rgba(0.2, 0.15, 0.1, 1); ctx.set_line_width(3); ctx.stroke()
    ctx.arc(0, -192, 6, 0, 2*math.pi); ctx.set_source_rgba(0.7, 0.6, 0.4, 1); ctx.fill()
    if glow > 0:
        ctx.rectangle(-150, -170, 300, 360); ctx.set_source(rad(0, 10, 50, 300, [(0, (1, 0.85, 0.4, 0.5*glow)), (1, (1, 0.8, 0.3, 0))])); ctx.fill()
    rrect(ctx, -120, -150, 240, 310, 8); ctx.set_source(lin(ctx, -120, -150, 120, 160, [(0, '#c8963a'), (0.5, '#f0cc70'), (1, '#8a5a1a')])); ctx.fill()
    ctx.rectangle(-96, -126, 192, 262); ctx.set_source(lin(ctx, 0, -126, 0, 136, [(0, '#e8d8b0'), (1, '#b89a70')])); ctx.fill()
    ctx.save(); ctx.rectangle(-96, -126, 192, 262); ctx.clip()
    human(ctx, 0, 520, 0.55, SON, dict(face=1, expr='smile', arm_l='down', arm_r='down'), 0.0)
    ctx.rectangle(-96, -126, 192, 262); ctx.set_source_rgba(0.55, 0.35, 0.15, 0.22); ctx.fill()   # sepia
    ctx.restore()
    ctx.move_to(-96, -126); ctx.line_to(96, -126); ctx.line_to(96, 136); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()

def rm_world(ctx, t, b, lt_=0.0, glow=0.0):
    rbgs.paint(ctx, 'room')
    photo_frame(ctx, PH[0], PH[1], 0.85, t, glow)
    # night lamp glow on the wall
    ctx.rectangle(0, 0, W, H); ctx.set_source(rad(1000, 420, 50, 600, [(0, (1, 0.85, 0.5, 0.18)), (1, (1, 0.8, 0.4, 0))])); ctx.fill()
    P_(ctx, b, t, 'B', BABU, 720, 1065, 0.64, 1, **({'arm_r': 'point'} if b['spk'] == 'B' else {'arm_l': 'chin', 'expr': 'think'}))
    meenu(ctx, b, t, 330, 1070, 0.6, 1, expr='shock')

def tree_box(ctx, x, y, lab, col, p=1.0, cross=False, w=420):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(min(1, p)); ctx.scale(sc, sc)
    rrect(ctx, -w/2, -60, w, 120, 20); ctx.set_source_rgba(*hexc(col, 0.25)); ctx.fill()
    rrect(ctx, -w/2, -60, w, 120, 20); ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(6); ctx.stroke()
    ftext(ctx, lab, 0, 18, 46, '#ffffff', maxw=w - 30)
    if cross:
        ctx.set_source_rgba(*hexc('#e2362c')); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-w/2 + 30, -40); ctx.line_to(w/2 - 30, 40); ctx.move_to(w/2 - 30, -40); ctx.line_to(-w/2 + 30, 40); ctx.stroke()
    ctx.restore()

def down_arrow(ctx, x, y0, y1, p, col='#ffffff'):
    if p <= 0: return
    y1_ = lerp(y0, y1, min(1, p))
    ctx.move_to(x, y0); ctx.line_to(x, y1_); ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(8); ctx.stroke()
    ctx.move_to(x - 22, y1_ - 26); ctx.line_to(x, y1_); ctx.line_to(x + 22, y1_ - 26); ctx.stroke()

def a1_7(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, ['"എന്റെ അച്ഛന്റെ മകൻ" = ബാബു', '"ആളുടെ അച്ഛൻ" = ബാബു', 'ഫോട്ടോയിൽ: ബാബുവിന്റെ മകൻ'][step], W/2, 130, 62, '#ffd23f')
    X = 760
    tree_box(ctx, X, 300, 'ബാബുവിന്റെ അച്ഛൻ', '#8a8af0', prog(lt_, 0.3, 0.3) if step == 0 else 1)
    down_arrow(ctx, X, 365, 470, prog(lt_, 0.8, 0.4) if step == 0 else 1)
    tree_box(ctx, X, 540, 'ബാബു', '#ffd23f', prog(lt_, 1.2, 0.3) if step == 0 else 1)
    for k, lab in enumerate(('ചേട്ടൻ', 'അനിയൻ', 'പെങ്ങൾ')):
        if step == 2: break
        tree_box(ctx, 1260 + k*0, 420 + k*130, lab, '#888888', prog(lt_, 2.2 + 0.5*k, 0.3) if step == 0 else 1, cross=True, w=300)
    if step == 0: tagb(ctx, X, 680, 'അച്ഛന്റെ ഒരേയൊരു മകൻ', prog(lt_, 4.5, 0.3), '#7aff8a', size=44)
    if step >= 1:
        down_arrow(ctx, X, 605, 720, prog(lt_, 0.5, 0.4) if step == 1 else 1)
        tree_box(ctx, X, 790, 'ഫോട്ടോയിലെ ആൾ', '#3fe08a', prog(lt_, 1.0, 0.3) if step == 1 else 1)
        if step == 1: tagb(ctx, 1300, 700, 'ആളുടെ അച്ഛൻ = ബാബു', prog(lt_, 2.0, 0.3), '#7aff8a', size=44)
    if step == 2:
        photo_frame(ctx, 1460, 640, 1.0, t, glow=prog(lt_, 0.5, 0.5))
        tagb(ctx, 1460, 880, 'മകൻ', prog(lt_, 1.5, 0.3), '#7aff8a', size=48)
        green_box(ctx, W/2, 990, 'ഉത്തരം – ബാബുവിന്റെ മകൻ', prog(lt_, 4.0, 0.35), 52)

# ------------------------------------------------------------------ R2 fish
FISH_L = 900
def fish(ctx, x, y, L, t=0.0, parts=None, ice=False):
    """big seer fish (side view) from head tip x to tail tip x + L; parts: highlight head/body/tail with colours"""
    h = L*0.11; xh = x + L*9/72; xb = x + L*45/72; xt = x + L
    ctx.save()
    wig = 3*math.sin(t*2)
    def body_path():
        ctx.move_to(x, y); ctx.curve_to(x + L*0.04, y - h*0.9, xh, y - h*1.1, x + L*0.35, y - h*1.05)
        ctx.curve_to(x + L*0.55, y - h*0.95, xb, y - h*0.5, xb + L*0.06, y - h*0.22)
        ctx.line_to(xb + L*0.06, y + h*0.22)
        ctx.curve_to(xb, y + h*0.5, x + L*0.55, y + h*0.95, x + L*0.35, y + h*1.0)
        ctx.curve_to(xh, y + h*1.0, x + L*0.04, y + h*0.8, x, y); ctx.close_path()
    # tail (forked)
    ctx.move_to(xb + L*0.04, y - h*0.18); ctx.curve_to(xb + L*0.2, y - h*0.4, xt - L*0.06, y - h*1.6 + wig, xt, y - h*1.9 + wig)
    ctx.curve_to(xt - L*0.08, y - h*0.6, xt - L*0.08, y + h*0.6, xt, y + h*1.9 - wig)
    ctx.curve_to(xt - L*0.06, y + h*1.6 - wig, xb + L*0.2, y + h*0.4, xb + L*0.04, y + h*0.18); ctx.close_path()
    ctx.set_source(lin(ctx, xb, 0, xt, 0, [(0, '#5a7a96'), (1, '#2a4a66')])); ctx.fill()
    body_path(); ctx.set_source(lin(ctx, 0, y - h, 0, y + h, [(0, '#3a5a7a'), (0.45, '#9ab8d0'), (0.55, '#dfe8ef'), (1, '#f4f6f8')])); ctx.fill()
    # fins + lateral line + spots
    ctx.move_to(x + L*0.3, y - h*1.02); ctx.line_to(x + L*0.36, y - h*1.6); ctx.line_to(x + L*0.44, y - h*1.0); ctx.close_path(); ctx.set_source_rgba(*hexc('#3a5a7a')); ctx.fill()
    ctx.move_to(x + L*0.18, y + h*0.2); ctx.line_to(x + L*0.27, y + h*0.6); ctx.line_to(x + L*0.24, y + h*0.15); ctx.close_path(); ctx.set_source_rgba(*hexc('#6a8aa6')); ctx.fill()
    ctx.move_to(xh, y - h*0.1); ctx.curve_to(x + L*0.35, y - h*0.25, x + L*0.5, y - h*0.1, xb + L*0.05, y); ctx.set_source_rgba(0.2, 0.3, 0.45, 0.6); ctx.set_line_width(3); ctx.stroke()
    for k in range(12):
        sx = x + L*(0.2 + k*0.03); ctx.arc(sx, y - h*0.45 + (k % 2)*h*0.15, h*0.06, 0, 2*math.pi); ctx.set_source_rgba(0.2, 0.3, 0.45, 0.5); ctx.fill()
    # gill + eye + mouth
    ctx.move_to(xh, y - h*0.9); ctx.curve_to(xh - L*0.02, y - h*0.3, xh - L*0.02, y + h*0.3, xh, y + h*0.85); ctx.set_source_rgba(0.15, 0.2, 0.3, 0.7); ctx.set_line_width(4); ctx.stroke()
    ctx.arc(x + L*0.055, y - h*0.3, h*0.2, 0, 2*math.pi); ctx.set_source_rgba(0.95, 0.9, 0.7, 1); ctx.fill()
    ctx.arc(x + L*0.055, y - h*0.3, h*0.11, 0, 2*math.pi); ctx.set_source_rgba(0.05, 0.05, 0.08, 1); ctx.fill()
    ctx.arc(x + L*0.05, y - h*0.34, h*0.04, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ctx.move_to(x + L*0.005, y + h*0.05); ctx.line_to(x + L*0.04, y + h*0.12); ctx.set_source_rgba(0.1, 0.1, 0.15, 1); ctx.set_line_width(3); ctx.stroke()
    if parts:
        for (a, z, col) in parts:
            ctx.save(); ctx.rectangle(x + L*a/72, y - h*2.2, L*(z - a)/72, h*4.4); ctx.clip()
            body_path(); ctx.set_source_rgba(*hexc(col, 0.45)); ctx.fill()
            ctx.move_to(xb + L*0.04, y - h*0.18); ctx.curve_to(xb + L*0.2, y - h*0.4, xt - L*0.06, y - h*1.6, xt, y - h*1.9)
            ctx.curve_to(xt - L*0.08, y - h*0.6, xt - L*0.08, y + h*0.6, xt, y + h*1.9); ctx.curve_to(xt - L*0.06, y + h*1.6, xb + L*0.2, y + h*0.4, xb + L*0.04, y + h*0.18)
            ctx.close_path(); ctx.set_source_rgba(*hexc(col, 0.45)); ctx.fill(); ctx.restore()
    ctx.restore()

def fm_world(ctx, t, b, lt_=0.0, parts=None):
    rbgs.paint(ctx, 'market')
    board(ctx, 640, 428, 440, 92, 'കുട്ടന്റെ മീൻകട', bg='#1a5a3a', size=46)
    P_(ctx, b, t, 'K', KUTTAN, 1660, 1030, 0.66, -1)
    # fish table with ice in front
    rrect(ctx, 380, 760, 1160, 60, 10); ctx.set_source(lin(ctx, 0, 760, 0, 820, [(0, '#b0bcc8'), (1, '#6a7682')])); ctx.fill()
    for k in range(40):
        rnd = random.Random(k); ctx.arc(400 + rnd.uniform(0, 1120), 762 + rnd.uniform(-8, 6), rnd.uniform(8, 16), 0, 2*math.pi); ctx.set_source_rgba(0.9, 0.96, 1, 0.85); ctx.fill()
    ctx.rectangle(400, 820, 1120, 260); ctx.set_source(lin(ctx, 0, 820, 0, 1080, [(0, '#3a6aa0'), (1, '#1a3a60')])); ctx.fill()
    for k in range(8): ctx.rectangle(400 + k*140, 820, 6, 260); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.fill()
    fish(ctx, 520, 730, FISH_L, t, parts)
    meenu(ctx, b, t, 220, 1075, 0.6, 1, expr='shock')

PARTS = [(0, 9, '#ff6a6a'), (9, 45, '#ffd23f'), (45, 72, '#3fe08a')]
def a2_7(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, ['ഉടൽ = തല + വാൽ  –  ഉടൽ = പകുതി', 'വാൽ = 9 + ഉടലിന്റെ പകുതി', '9 + 27 + 36 = 72'][step], W/2, 130, 60, '#ffd23f')
    X0, L, Y = 240, 1440, 470
    fish(ctx, X0, Y, L, t, PARTS)
    xs = [X0 + L*v/72 for v in (0, 9, 45, 72)]
    labs = [('തല', '#ff8a8a'), ('ഉടൽ', '#ffd23f'), ('വാൽ', '#7aff8a')]
    vals = ['9', '36', '27']
    for k in range(3):
        show = (step == 2) or (step == 1 and lt_ > 4.5 + k*0.3) or k == 0
        lab = labs[k][0] + ((' – ' + vals[k]) if show else ' – ?')
        measure(ctx, xs[k] + 6, xs[k + 1] - 6, 690, lab, 1.0, labs[k][1])
    if step == 0:
        # body = head + tail -> two equal halves
        q = prog(lt_, 1.5, 0.4)
        measure(ctx, xs[0], xs[1] + 0.0, 820, '', 0.0)
        tagb(ctx, (xs[1] + xs[2])/2, 860, 'ഉടൽ', q, '#ffd23f', size=46)
        tagb(ctx, W/2, 860, '=', q, '#ffffff', size=46)
        tagb(ctx, 1330, 860, 'തല + വാൽ', q, '#ffffff', size=46)
        tagb(ctx, W/2, 990, 'ഉടൽ = മീനിന്റെ പകുതി', prog(lt_, 4.0, 0.3), '#7aff8a', size=50)
    if step == 1:
        for k, (s, at) in enumerate((('വാൽ = 9 + ഉടൽ ÷ 2', 0.5), ('ഉടൽ = 9 + വാൽ', 1.5), ('ഉടൽ ÷ 2 = 18  –  ഉടൽ = 36', 3.0))):
            tagb(ctx, W/2, 830 + k*95, s, prog(lt_, at, 0.3), '#ffffff' if k < 2 else '#7aff8a', size=44)
    if step == 2:
        tagb(ctx, W/2, 850, 'വാൽ = 9 + 18 = 27', prog(lt_, 0.4, 0.3), '#7aff8a', size=46)
        green_box(ctx, W/2, 990, 'ഉത്തരം – 72 സെ.മീ', prog(lt_, 4.5, 0.35), 54)

# ------------------------------------------------------------------ R3 house numbers
def num_plate(ctx, x, y, s, n, wet=0.0, p=1.0):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*back(min(1, p)), s*back(min(1, p)))
    rrect(ctx, -90, -60, 180, 120, 14); ctx.set_source(lin(ctx, 0, -60, 0, 60, [(0, '#1a3a7a'), (1, '#0a1a4a')])); ctx.fill()
    rrect(ctx, -82, -52, 164, 104, 10); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(4); ctx.stroke()
    text(ctx, str(n), 0, 30, 78, '#ffffff')
    if wet > 0:
        for k in range(3): ctx.move_to(-30 + k*30, 52); ctx.line_to(-30 + k*30, 52 + 30*wet); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()

def paint_pot(ctx, x, y, s, col='#ffffff'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -40, -70, 80, 70, 8); ctx.set_source(lin(ctx, -40, 0, 40, 0, [(0, '#8a96a2'), (0.5, '#d8e0e8'), (1, '#6a7682')])); ctx.fill()
    ellipse(ctx, 0, -70, 40, 10); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ctx.move_to(-10, -70); ctx.line_to(40, -150); ctx.set_source_rgba(*hexc('#8a5a2a')); ctx.set_line_width(8); ctx.stroke()
    ctx.arc(0, -70, 44, math.pi, 2*math.pi); ctx.set_source_rgba(0.3, 0.3, 0.34, 1); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()

def hs_world(ctx, t, b, lt_=0.0, paint=0.0):
    rbgs.paint(ctx, 'well')
    num_plate(ctx, 1330, 500, 0.8, 99 if paint >= 1 else (9 if paint > 0.4 else ''), wet=1.0 if paint > 0 else 0)
    # row of colony gates with numbers in the distance
    for k, n in enumerate((96, 97, 98)):
        x = 140 + k*150
        rrect(ctx, x - 50, 640, 100, 150, 6); ctx.set_source(lin(ctx, 0, 640, 0, 790, [(0, '#e8dcc0'), (1, '#b8a888')])); ctx.fill()
        num_plate(ctx, x, 690, 0.4, n)
    paint_pot(ctx, 1530, 1040, 0.9)
    P_(ctx, b, t, 'S', PAINTER, 1140, 1060, 0.64, 1, **({'arm_r': 'up'} if b['spk'] != 'S' else {}))
    meenu(ctx, b, t, 560, 1070, 0.6, 1, expr='smug')

def a3_7(ctx, t, lt_, step):
    card(ctx, 'card_green')
    ftext(ctx, ['ഒറ്റയുടെ സ്ഥാനത്ത് 9: 10 തവണ', 'പത്തിന്റെ സ്ഥാനത്ത് 9: 10 തവണ', '10 + 10 = 20'][step], W/2, 115, 58, '#ffd23f')
    X0, Y0, cw, ch = 560, 170, 80, 74
    for n in range(1, 101):
        r, c = (n - 1)//10, (n - 1) % 10
        x, y = X0 + c*cw, Y0 + r*ch
        s = str(n)
        unit9 = s[-1] == '9'; ten9 = len(s) == 2 and s[0] == '9'
        hu = unit9 and (step >= 1 or prog(lt_, 1.0 + r*0.35, 0.2) > 0)
        ht = ten9 and step >= 1 and (step == 2 or prog(lt_, 1.0 + c*0.3, 0.2) > 0)
        bg = '#14302a'
        if hu and ht: bg = '#8a4a10'
        elif hu: bg = '#1a4a8a'
        elif ht: bg = '#6a1a6a'
        rrect(ctx, x + 3, y + 3, cw - 6, ch - 6, 8); ctx.set_source_rgba(*hexc(bg)); ctx.fill()
        if len(s) == 2 and (hu or ht):
            w0 = text_w(ctx, s, 40); xl = x + cw/2 - w0/2
            text(ctx, s[0], xl + text_w(ctx, s[0], 40)/2, y + ch/2 + 15, 40, '#ffd23f' if ht else '#ffffff')
            text(ctx, s[1], xl + text_w(ctx, s[0], 40) + text_w(ctx, s[1], 40)/2, y + ch/2 + 15, 40, '#ffd23f' if hu else '#ffffff')
        else:
            text(ctx, s, x + cw/2, y + ch/2 + 15, 40 if n < 100 else 34, '#ffd23f' if (hu and len(s) == 1) else '#cfe8d8')
    if step == 0: tagb(ctx, 1620, 500, '9, 19, 29 ... 99', prog(lt_, 4.5, 0.3), '#7ab8ff', size=40); tagb(ctx, 1620, 620, '= 10', prog(lt_, 5.5, 0.3), '#7aff8a', size=48)
    if step == 1: tagb(ctx, 1620, 500, '90, 91 ... 99', prog(lt_, 4.0, 0.3), '#e08ae0', size=40); tagb(ctx, 1620, 620, '= 10', prog(lt_, 5.0, 0.3), '#7aff8a', size=48)
    if step == 2:
        tagb(ctx, 1640, 520, '99: രണ്ട് ഒൻപത്!', prog(lt_, 2.5, 0.3), '#ffb070', size=40)
        green_box(ctx, 290, 560, 'ഉത്തരം – 20', prog(lt_, 4.5, 0.35), 50)

# ------------------------------------------------------------------ R4 birthday at the bakery
def calendar(ctx, x, y, s, mon, day, p=1.0, hl=False):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = s*back(min(1, p)); ctx.scale(sc, sc)
    rrect(ctx, -110 + 6, -120 + 8, 220, 250, 16); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    rrect(ctx, -110, -120, 220, 250, 16); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ctx.save(); rrect(ctx, -110, -120, 220, 250, 16); ctx.clip(); ctx.rectangle(-110, -120, 220, 70); ctx.set_source_rgba(*hexc('#d8342a')); ctx.fill(); ctx.restore()
    for dx in (-60, 60): rrect(ctx, dx - 8, -140, 16, 40, 6); ctx.set_source_rgba(0.3, 0.3, 0.35, 1); ctx.fill()
    ftext(ctx, mon, 0, -70, 40, '#ffffff', outline_=False, maxw=190)
    text(ctx, str(day), 0, 85, 110, '#1a1a1a')
    if hl: rrect(ctx, -110, -120, 220, 250, 16); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()

def cake(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 170, 26); ctx.set_source(lin(ctx, -170, 0, 170, 0, [(0, '#c8c8d0'), (0.5, '#ffffff'), (1, '#9a9aa8')])); ctx.fill()
    for k, (hh, w, c) in enumerate(((90, 140, '#f6d0e0'), (70, 100, '#f8e0ec'))):
        y0 = -10 - k*90
        ctx.rectangle(-w, y0 - hh, 2*w, hh); ctx.set_source(lin(ctx, -w, 0, w, 0, [(0, dk(c, 0.12)), (0.5, c), (1, dk(c, 0.2))])); ctx.fill()
        ellipse(ctx, 0, y0 - hh, w, 18); ctx.set_source_rgba(*hexc(lt(c, 0.3))); ctx.fill()
        for j in range(9): ctx.arc(-w + j*w/4, y0 - hh + 6, 10, 0, math.pi); ctx.set_source_rgba(*hexc('#e8708a')); ctx.fill()
    for j in range(3):   # candles
        cx = -40 + j*40; ctx.rectangle(cx - 6, -250, 12, 60); ctx.set_source_rgba(*hexc(['#4a8ae8', '#ffd23f', '#3fc76a'][j])); ctx.fill()
        ellipse(ctx, cx, -262, 7, 13); ctx.set_source_rgba(1, 0.8, 0.2, 0.95); ctx.fill()
    ctx.restore()

def bk_world(ctx, t, b, lt_=0.0):
    rbgs.paint(ctx, 'bakery')
    board(ctx, 960, 94, 720, 116, 'അമ്മിണി ബേക്കറി', size=62)
    calendar(ctx, 300, 420, 0.8, 'ജനുവരി', 1)
    cake(ctx, 960, 930, 0.9)
    P_(ctx, b, t, 'AN', ANU, 1350, 1070, 0.64, -1)
    human(ctx, 1700, 1070, 0.6, AMMINI, dict(face=-1, expr='smile' if b['spk'] != 'M' else 'laugh', arm_l='hip', arm_r='down'), t)
    meenu(ctx, b, t, 560, 1070, 0.6, 1, expr='shock')

def a4_7(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, ['പറഞ്ഞത്: ജനുവരി 1  •  പിറന്നാൾ: ഡിസംബർ 31', 'മിനിഞ്ഞാന്ന് 25, ഇന്നലെ 26', 'ഈ വർഷം 27, അടുത്ത വർഷം 28'][step], W/2, 120, 54, '#ffd23f', maxw=1800)
    days = [('ഡിസംബർ', 30, '25', 'മിനിഞ്ഞാന്ന്'), ('ഡിസംബർ', 31, '26', 'ഇന്നലെ'), ('ജനുവരി', 1, '?', 'ഇന്ന്'), ('ഡിസംബർ', 31, '27', 'ഈ വർഷം'), ('ഡിസംബർ', 31, '28', 'അടുത്ത വർഷം')]
    xs = [260, 610, 960, 1310, 1660]
    for k, (mon, d, age, lab) in enumerate(days):
        if step == 0: p = prog(lt_, 0.4 + k*0.25, 0.3) if k in (1, 2) else 0
        elif step == 1: p = 1 if k in (1, 2) else (prog(lt_, 0.4, 0.3) if k == 0 else 0)
        else: p = 1 if k < 3 else prog(lt_, 0.8 + (k - 3)*2.5, 0.3)
        if p <= 0: continue
        calendar(ctx, xs[k], 440, 1.25, mon, d, p, hl=(k == 2 or (step == 0 and k == 1)))
        tagb(ctx, xs[k], 670, lab, p, '#ffffff', size=40)
        if not (step == 0) and age != '?':
            tagb(ctx, xs[k], 780, 'വയസ്സ് ' + age, p if step != 1 or k != 1 else prog(lt_, 2.5, 0.3), '#7aff8a' if age != '25' else '#7ab8ff', size=44)
        if step == 0 and k == 1: tagb(ctx, xs[k], 780, 'പിറന്നാൾ', p, '#ffb070', size=44)
        if step == 0 and k == 2: tagb(ctx, xs[k], 780, 'ഇത് പറഞ്ഞ ദിവസം', p, '#ffd23f', size=38)
    if step >= 1:
        ctx.move_to(xs[0], 870); ctx.line_to(xs[-1] if step == 2 else xs[2], 870); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(6); ctx.stroke()
    if step == 2: green_box(ctx, W/2, 985, 'ഉത്തരം – പിറന്നാൾ ഡിസംബർ 31, പറഞ്ഞത് ജനുവരി 1', prog(lt_, 7.0, 0.35), 44)

# ------------------------------------------------------------------ R5 hourglasses in the kitchen
def hourglass(ctx, x, y, s, top_frac, lab=None, flow=True, t=0.0, flip=0.0):
    """y = base; top_frac = fraction of sand still in the upper bulb. flip in 0..1 rotates (animation)."""
    ctx.save(); ctx.translate(x, y - 150*s); ctx.rotate(math.pi*flip); ctx.scale(s, s)
    for yy in (-150, 150):
        rrect(ctx, -95, yy - 14, 190, 28, 8); ctx.set_source(lin(ctx, 0, yy - 14, 0, yy + 14, [(0, '#a8743e'), (1, '#5a3a18')])); ctx.fill()
    for dx in (-80, 80): ctx.rectangle(dx - 7, -140, 14, 280); ctx.set_source(lin(ctx, dx - 7, 0, dx + 7, 0, [(0, '#8a5a2a'), (1, '#4a2e14')])); ctx.fill()
    def bulb(sign):
        ctx.move_to(-62, sign*136); ctx.curve_to(-66, sign*60, -10, sign*30, -7, 0); ctx.line_to(7, 0); ctx.curve_to(10, sign*30, 66, sign*60, 62, sign*136); ctx.close_path()
    # sand
    sand = '#f0c060'
    if top_frac > 0.001:
        ctx.save(); bulb(-1); ctx.clip(); hh = 120*math.sqrt(top_frac)
        ctx.rectangle(-70, -hh - 4, 140, hh + 4); ctx.set_source(lin(ctx, 0, -130, 0, 0, [(0, lt(sand, 0.2)), (1, dk(sand, 0.2))])); ctx.fill(); ctx.restore()
    bot = 1 - top_frac
    if bot > 0.001:
        ctx.save(); bulb(1); ctx.clip(); hh = 125*(1 - math.sqrt(1 - bot))
        ctx.move_to(-70, 136); ctx.line_to(-70, 136 - hh*0.6); ctx.curve_to(-30, 136 - hh*0.9, 30, 136 - hh*0.9, 70, 136 - hh*0.6); ctx.line_to(70, 136); ctx.close_path()
        ctx.set_source(lin(ctx, 0, 0, 0, 136, [(0, lt(sand, 0.1)), (1, dk(sand, 0.25))])); ctx.fill(); ctx.restore()
    if flow and 0.001 < top_frac < 0.999 and flip == 0:
        ctx.rectangle(-2, 0, 4, 130); ctx.set_source_rgba(*hexc(sand, 0.9)); ctx.fill()
    bulb(-1); bulb(1); ctx.set_source_rgba(0.8, 0.92, 1, 0.22); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(-44, -110); ctx.curve_to(-46, -60, -24, -40, -16, -24); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()
    if lab: tagb(ctx, x, y + 40*s, lab, 1.0, '#ffd23f', size=int(40*s) + 6)

def uruli(ctx, x, y, s, t=0.0, steam=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-200, -80); ctx.curve_to(-190, 20, 190, 20, 200, -80); ctx.close_path()
    ctx.set_source(lin(ctx, -200, 0, 200, 0, [(0, '#8a5a1a'), (0.4, '#f0c060'), (1, '#6a3e10')])); ctx.fill()
    ellipse(ctx, 0, -80, 200, 30); ctx.set_source(lin(ctx, 0, -110, 0, -50, [(0, '#f0c060'), (1, '#a8741e')])); ctx.fill()
    ellipse(ctx, 0, -78, 180, 22); ctx.set_source(lin(ctx, -180, 0, 180, 0, [(0, '#c8884a'), (1, '#e8b070')])); ctx.fill()
    for k in range(6):
        bx = -120 + k*48; by = -78 + 6*math.sin(t*3 + k)
        ctx.arc(bx, by, 6 + 3*abs(math.sin(t*2 + k)), 0, 2*math.pi); ctx.set_source_rgba(1, 0.9, 0.7, 0.6); ctx.fill()
    for hx in (-215, 215): ellipse(ctx, hx, -70, 22, 16); ctx.set_source_rgba(*hexc('#a8741e')); ctx.set_line_width(8); ctx.stroke()
    if steam:
        for k in range(4):
            ph = (t*0.5 + k*0.25) % 1
            ctx.move_to(-90 + k*60, -110 - ph*160); ctx.curve_to(-70 + k*60, -150 - ph*160, -110 + k*60, -190 - ph*160, -90 + k*60, -230 - ph*160)
            ctx.set_source_rgba(1, 1, 1, 0.35*(1 - ph)); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()

def kt_world(ctx, t, b, lt_=0.0, sand=(1.0, 1.0)):
    rbgs.paint(ctx, 'kitchen')
    uruli(ctx, 1110, 880, 0.9, t)
    # small wooden table with the two hourglasses
    rrect(ctx, 220, 840, 520, 40, 8); ctx.set_source(lin(ctx, 0, 840, 0, 880, [(0, '#b07a48'), (1, '#6a4220')])); ctx.fill()
    for lx in (250, 690): ctx.rectangle(lx, 880, 24, 200); ctx.set_source_rgba(*hexc('#5a3818')); ctx.fill()
    hourglass(ctx, 360, 840, 0.6, sand[0], '7 മിനിറ്റ്', t=t)
    hourglass(ctx, 600, 840, 0.75, sand[1], '11 മിനിറ്റ്', t=t)
    P_(ctx, b, t, 'KJ', KUNJAMMA, 1550, 1065, 0.62, -1)
    meenu(ctx, b, t, 860, 1072, 0.58, -1, expr='think', arm_l='chin')

def a5_7(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, ['0 മിനിറ്റ്: രണ്ടും തിരിക്കുക', '7-ാം മിനിറ്റ്: 7 വീണ്ടും തിരിക്കുക', '11-ാം മിനിറ്റ്: 7 വീണ്ടും തിരിക്കുക', '11 + 4 = 15 മിനിറ്റ്'][step], W/2, 120, 58, '#ffd23f')
    # timeline 0..15
    X0, X1, TY = 260, 1660, 900
    sc_ = (X1 - X0)/15
    ctx.move_to(X0, TY); ctx.line_to(X1, TY); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(6); ctx.stroke()
    for m in (0, 7, 11, 15):
        x = X0 + m*sc_; ctx.move_to(x, TY - 18); ctx.line_to(x, TY + 18); ctx.stroke(); text(ctx, str(m), x, TY + 70, 44, '#ffffff')
    # current time per step animation
    if step == 0: tm = 0 + 0.0
    elif step == 1: tm = 7
    elif step == 2: tm = 7 + 4*sprog(lt_, 0.8, 3.0)
    else: tm = 11 + 4*sprog(lt_, 0.8, 3.5)
    ctx.rectangle(X0, TY - 10, tm*sc_, 20); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
    ctx.arc(X0 + tm*sc_, TY, 18, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ff6a3a')); ctx.fill()
    # sand state
    if tm < 7: s7 = 1 - tm/7
    elif tm < 11: s7 = 1 - (tm - 7)/7
    else: s7 = (4 - (tm - 11))/7
    s11 = max(0.0, 1 - tm/11)
    f7 = 0.0
    if step == 1: f7 = sprog(lt_, 2.5, 0.8) if lt_ < 3.3 else 0.0
    if step == 2: f7 = 0.0
    if step == 1:  # at 7: show the 7 empty then flipped (full again)
        s7 = 0.0 if lt_ < 3.3 else 1.0
    if step == 2 and lt_ > 4.0:
        s7 = 4/7 if lt_ < 6.0 else 3/7; f7 = 0.0
    hourglass(ctx, 640, 700, 1.3, clamp(s7), '7 മിനിറ്റ്', t=t, flip=f7)
    hourglass(ctx, 1280, 700, 1.3, clamp(s11), '11 മിനിറ്റ്', t=t)
    if step == 1: tagb(ctx, 1280, 260, 'ബാക്കി 4 മിനിറ്റ്', prog(lt_, 1.5, 0.3), '#7aff8a', size=44)
    if step == 2:
        tagb(ctx, 640, 260, 'താഴെ 4 മിനിറ്റ് മണൽ', prog(lt_, 4.0, 0.3), '#7aff8a', size=44)
        tagb(ctx, 1280, 260, 'തീർന്നു!', prog(lt_, 3.6, 0.3), '#ff8a7a', size=44)
    if step == 3:
        tagb(ctx, 640, 260, '4 മിനിറ്റ് കൂടി', prog(lt_, 0.5, 0.3), '#7aff8a', size=44)
        green_box(ctx, W/2, 1010, 'ഉത്തരം – 7 + 4 + 4 = 15', prog(lt_, 4.6, 0.35), 50)

# ------------------------------------------------------------------ R6 weights at Velu's paddy shop
def nsack(ctx, x, y, s, lab='നെല്ല്'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, 0); ctx.curve_to(-75, -60, -60, -120, -40, -140); ctx.line_to(40, -140); ctx.curve_to(60, -120, 75, -60, 60, 0); ctx.close_path()
    shade(ctx, '#d8c08a', -70, 70); ctx.fill_preserve(); outline(ctx, 2, 0.4)
    ctx.move_to(-40, -140); ctx.curve_to(-30, -165, 30, -165, 40, -140); ctx.set_source_rgba(*hexc('#c8a870')); ctx.fill()
    ctx.move_to(-38, -142); ctx.line_to(38, -142); ctx.set_source_rgba(*hexc('#8a6a3a')); ctx.set_line_width(6); ctx.stroke()
    if lab: text(ctx, lab, 0, -50, 30, '#7a3a1a')
    ctx.restore()

def weight(ctx, x, y, s, kg, glow=False):
    """iron weight standing on y (bottom), label kg"""
    ctx.save(); ctx.translate(x, y); sz = (0.55 + 0.45*math.log(kg + 1, 28))*s
    ctx.scale(sz, sz)
    ctx.move_to(-48, 0); ctx.line_to(-38, -70); ctx.line_to(38, -70); ctx.line_to(48, 0); ctx.close_path()
    ctx.set_source(lin(ctx, -48, 0, 48, 0, [(0, '#3a3a42'), (0.45, '#8a8a96'), (1, '#24242a')])); ctx.fill()
    ellipse(ctx, 0, -76, 16, 9); ctx.set_source_rgba(0.3, 0.3, 0.35, 1); ctx.set_line_width(6); ctx.stroke()
    if glow: ctx.move_to(-48, 0); ctx.line_to(-38, -70); ctx.line_to(38, -70); ctx.line_to(48, 0); ctx.close_path(); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()
    text(ctx, str(kg), x, y - 22*sz, 30*sz, '#ffffff')

def scale2(ctx, x, y, s, tilt=0.0, left=(), right=()):
    """two-pan balance; left/right = lists of ('w', kg) or ('r', label). tilt>0: left side goes down."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -130, -26, 260, 26, 8); shade(ctx, '#8a5a2a', -130, 130); ctx.fill()
    ctx.rectangle(-14, -380, 28, 356); shade(ctx, '#d8a83a', -14, 14); ctx.fill()
    ctx.arc(0, -392, 24, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f0c84a')); ctx.fill()
    a = -0.16*tilt
    ctx.save(); ctx.translate(0, -392); ctx.rotate(a)
    rrect(ctx, -300, -10, 600, 20, 8); shade(ctx, '#e0b040', -300, 300); ctx.fill(); ctx.restore()
    ctx.move_to(0, -392); ctx.line_to(0, -440); ctx.set_source_rgba(*hexc('#c8922a')); ctx.set_line_width(8); ctx.stroke()
    for k, items in enumerate((left, right)):
        ex = -290 if k == 0 else 290
        px = ex*math.cos(a); py = -392 + ex*math.sin(a)
        for dx in (-90, 90): ctx.move_to(px, py); ctx.line_to(px + dx, py + 200); ctx.set_source_rgba(0.6, 0.45, 0.15, 1); ctx.set_line_width(3); ctx.stroke()
        ellipse(ctx, px, py + 205, 120, 22); ctx.set_source(lin(ctx, px - 120, 0, px + 120, 0, [(0, '#f0c84a'), (1, '#8a6018')])); ctx.fill()
        n = len(items); xx = px - (n - 1)*62
        for j, (kind, v) in enumerate(items):
            if kind == 'w': weight(ctx, xx + j*124, py + 205, 1.5, v)
            else:
                ctx.save(); ctx.translate(xx + j*124, py + 205)
                ctx.move_to(-70, 0); ctx.curve_to(-60, -80, 60, -80, 70, 0); ctx.close_path(); ctx.set_source(lin(ctx, 0, -70, 0, 0, [(0, '#f6e8b0'), (1, '#c8a850')])); ctx.fill()
                for q in range(14):
                    rnd = random.Random(q); ctx.save(); ctx.translate(rnd.uniform(-50, 50), rnd.uniform(-50, -8)); ctx.rotate(rnd.uniform(0, 3)); ellipse(ctx, 0, 0, 7, 3); ctx.restore(); ctx.set_source_rgba(0.75, 0.58, 0.25, 0.8); ctx.fill()
                ctx.restore()
                text(ctx, v, xx + j*124, py + 205 - 85, 40, '#ffd23f')
    ctx.restore()

def wy_world(ctx, t, b, lt_=0.0):
    rbgs.paint(ctx, 'church')
    # Velu's paddy stall in front: awning + counter
    ctx.move_to(240, 470); ctx.line_to(1680, 470); ctx.line_to(1620, 400); ctx.line_to(300, 400); ctx.close_path()
    ctx.set_source(lin(ctx, 0, 400, 0, 470, [(0, '#2a8a4a'), (1, '#1a5a2a')])); ctx.fill()
    for k in range(12): ctx.move_to(300 + k*115, 400); ctx.line_to(260 + k*120, 470); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(14); ctx.stroke()
    for px in (280, 1640): ctx.rectangle(px - 10, 470, 20, 440); ctx.set_source_rgba(*hexc('#5a3818')); ctx.fill()
    board(ctx, 960, 530, 520, 90, 'വേലുവിന്റെ നെല്ലുകട', bg='#1a5a3a', size=46)
    for k in range(5): nsack(ctx, 330 + k*95, 900 - (k % 2)*10, 0.8)
    rrect(ctx, 760, 860, 900, 40, 8); ctx.set_source(lin(ctx, 0, 860, 0, 900, [(0, '#b07a48'), (1, '#6a4220')])); ctx.fill()
    ctx.rectangle(780, 900, 860, 180); ctx.set_source(lin(ctx, 0, 900, 0, 1080, [(0, '#8a5a30'), (1, '#4a2e14')])); ctx.fill()
    scale2(ctx, 1210, 862, 0.62, 0.0, [('r', '?')], [])
    P_(ctx, b, t, 'V', VELU7, 1500, 1050, 0.62, -1)
    meenu(ctx, b, t, 560, 1072, 0.6, 1, expr='smug')

def a6_7(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, ['കട്ടി രണ്ടു തട്ടിലും വെക്കാം!', '3 – 1 = 2 കിലോ', '27 – (1 + 3 + 9) = 14 കിലോ', '1 + 3 + 9 + 27 = 40'][step], W/2, 120, 60, '#ffd23f')
    if step == 0:
        tl = 0.6*sprog(lt_, 1.2, 1.0) - 0.6*sprog(lt_, 3.2, 1.0)
        scale2(ctx, W/2, 900, 1.25, tl, [('r', 'നെല്ല്'), ('w', 1)], [('w', 3)])
        tagb(ctx, 420, 300, 'കട്ടി നെല്ലിന്റെ കൂടെ', prog(lt_, 2.0, 0.3), '#7aff8a', size=44)
        tagb(ctx, 420, 400, '= കുറയ്ക്കൽ', prog(lt_, 3.0, 0.3), '#ffffff', size=44)
        return
    if step == 1:
        scale2(ctx, W/2 - 200, 900, 1.1, 0.0, [('r', '2'), ('w', 1)], [('w', 3)])
        for k, (s, at) in enumerate((('1 കിലോ: 1', 0.5), ('2 കിലോ: 3 – 1', 4.0), ('3 കിലോ: 3', 5.5), ('4 കിലോ: 3 + 1', 6.5))):
            tagb(ctx, 1600, 330 + k*120, s, prog(lt_, at, 0.3), '#ffffff' if k != 1 else '#7aff8a', size=44)
        return
    if step == 2:
        for k, kg in enumerate((1, 3, 9, 27)):
            weight(ctx, 560 + k*270, 420, 2.0, kg)
            tagb(ctx, 560 + k*270, 480, ['', '× 3', '× 3', '× 3'][k] or 'തുടക്കം', prog(lt_, 0.5 + k*0.8, 0.3), '#ffd23f', size=36)
        if lt_ > 4.0:
            ctx.set_source_rgba(0, 0, 0, 0.55*prog(lt_, 4.0, 0.4)); ctx.paint()
            scale2(ctx, W/2, 1000, 1.05, 0.0, [('r', '14'), ('w', 1), ('w', 3), ('w', 9)], [('w', 27)])
        return
    for k, kg in enumerate((1, 3, 9, 27)):
        weight(ctx, 500 + k*300, 560, 2.2, kg, glow=lt_ > 1.0 + k*0.6)
    tagb(ctx, W/2, 700, 'നാലു കട്ടി: 1 മുതൽ 40 വരെ എല്ലാം', prog(lt_, 3.5, 0.3), '#7aff8a', size=48)
    green_box(ctx, W/2, 900, 'ഉത്തരം – 4 കട്ടി: 1, 3, 9, 27', prog(lt_, 5.0, 0.35), 52)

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

WRONG = {
 'wrong1': wrong_lines([('"ഫോട്ടോയിൽ ബാബു തന്നെ"', '#ffffff', 0.4), ('അപ്പോൾ ആളുടെ അച്ഛൻ = ബാബുവിന്റെ അച്ഛൻ', '#ff8a7a', 3.0), ('ശരി: ബാബുവിന്റെ മകൻ', '#3fe08a', 6.0)], 1330),
 'wrong2': wrong_lines([('"9 മാത്രം വെച്ച് ഊഹം"', '#ffffff', 0.4), ('ഉടൽ = മീനിന്റെ പകുതി', '#3fe08a', 3.0), ('9 + 27 + 36 = 72', '#3fe08a', 5.5)], 1250),
 'wrong3': wrong_lines([('"10 തവണ"', '#ffffff', 0.4), ('90 മുതൽ 99 വരെ മുന്നിലും 9', '#ff8a7a', 2.8), ('10 + 10 = 20', '#3fe08a', 5.0)], 1150),
 'wrong4': wrong_lines([('"ഒരു വർഷം = 12 മാസം"', '#ffffff', 0.4), ('ഇവിടെ കലണ്ടർ വർഷം', '#ff8a7a', 3.5), ('ഡിസംബർ 31 – ജനുവരി 1', '#3fe08a', 6.5)], 1250),
 'wrong5': wrong_lines([('"7 + 7 = 14"', '#ffffff', 0.4), ('4 മിനിറ്റ് എങ്ങനെ കിട്ടും?', '#ff8a7a', 3.5), ('11 – 7 = 4, വീണ്ടും തിരിക്കുക', '#3fe08a', 6.5)], 1200),
 'wrong6': wrong_lines([('"1, 2, 4, 8, 16 ..."', '#ffffff', 0.4), ('ഒരു തട്ടിൽ മാത്രം = 2 ഇരട്ടി', '#ff8a7a', 3.0), ('രണ്ടു തട്ടിലും = 3 ഇരട്ടി', '#3fe08a', 5.5)], 1250),
}

def q_overlay(ctx, lines, lt_):
    for k, (s, col) in enumerate(lines):
        tagb(ctx, W/2, 340 + k*110, s, prog(lt_, 0.3 + 0.35*k, 0.3), col, size=50)

def dimq(c): c.set_source_rgba(0, 0, 0, 0.58); c.paint()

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
    # R1 room
    if name.startswith('rm_') or name == 'q1':
        cams = {'rm_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'rm_pan': [(600, 620, 1.5), (1150, 560, 1.5)], 'rm_photo': [(PH[0], PH[1] + 20, 2.6), (PH[0], PH[1] + 40, 2.1)],
                'rm_babu': [face_cam(BABU, 720, 1065, 0.64, z=2.5), (840, 700, 1.6)], 'rm_meenu': [face_cam(MEENU, 330, 1070, 0.6, z=2.6), (480, 780, 1.7)],
                'rm_two': [(960, 700, 1.2)]}
        if name == 'q1':
            return Q(lambda c: rm_world(c, t, b), [('ബാബുവിന് സഹോദരങ്ങൾ ഇല്ല', '#ffffff'), ('"ഈ ആളുടെ അച്ഛൻ, എന്റെ അച്ഛന്റെ മകൻ"', '#7ab8ff'), ('ഫോട്ടോയിൽ ആരാണ്?', '#ffd23f')])
        def d(c):
            rm_world(c, t, b, lt_)
            if name == 'rm_photo' and b['spk'] == 'N': tagb(c, PH[0], PH[1] + 190, 'ആരാണിത്?', prog(lt_, 0.5, 0.3), '#ffd23f', size=34)
            if name == 'rm_babu' and b['spk'] == 'B': tagb(c, 720, 420, 'സഹോദരങ്ങൾ ഇല്ല', prog(lt_, 0.4, 0.3), '#ffd23f', size=32)
        return d, cams[name]
    if name == 'a1': return (lambda c: a1_7(c, t, lt_, st)), None
    # R2 fish market
    if name.startswith('fm_') or name == 'q2':
        FX = 520 + FISH_L/2
        cams = {'fm_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'fm_pan': [(600, 640, 1.5), (1300, 640, 1.5)], 'fm_fish': [(FX, 740, 1.9), (FX, 740, 1.6)],
                'fm_fish2': [(FX, 740, 1.8)], 'fm_kuttan': [face_cam(KUTTAN, 1660, 1030, 0.66, z=2.5), (1550, 700, 1.6)],
                'fm_meenu': [face_cam(MEENU, 220, 1075, 0.6, z=2.6), (340, 800, 1.7)], 'fm_two': [(800, 700, 1.15)]}
        if name == 'q2':
            return Q(lambda c: fm_world(c, t, b), [('തല = 9 സെ.മീ', '#ff8a8a'), ('വാൽ = തല + ഉടലിന്റെ പകുതി', '#7aff8a'), ('ഉടൽ = തല + വാൽ', '#ffd23f'), ('മീനിന് ആകെ എത്ര നീളം?', '#ffffff')])
        def d(c):
            parts = None
            if name == 'fm_fish' and b['spk'] == 'K' and 'തലയ്ക്ക്' in b['ml']: parts = [(0, 9, '#ff6a6a')]
            if name == 'fm_fish2' or (name == 'fm_fish' and b['spk'] == 'K' and 'വാലിന്റെ' in b['ml']): parts = PARTS
            fm_world(c, t, b, lt_, parts)
            if parts == [(0, 9, '#ff6a6a')]: tagb(c, 520 + FISH_L*4.5/72, 620, 'തല 9 സെ.മീ', prog(lt_, 0.3, 0.3), '#ff8a8a', size=28)
            if parts == PARTS:
                for (a, z, col), lab in zip(PARTS, ('തല', 'ഉടൽ', 'വാൽ')): tagb(c, 520 + FISH_L*(a + z)/144, 620, lab, prog(lt_, 0.3, 0.3), col, size=28)
        return d, cams[name]
    if name == 'a2': return (lambda c: a2_7(c, t, lt_, st)), None
    # R3 house numbers
    if name.startswith('hs_') or name == 'q3':
        cams = {'hs_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'hs_pan': [(400, 700, 1.6), (1300, 600, 1.5)], 'hs_wall': [(1330, 520, 2.6), (1300, 560, 2.0)],
                'hs_shibu': [face_cam(PAINTER, 1140, 1060, 0.64, z=2.5), (1200, 720, 1.6)], 'hs_paint': [(1300, 560, 2.2)],
                'hs_meenu': [face_cam(MEENU, 560, 1070, 0.6, z=2.6), (640, 780, 1.7)], 'hs_two': [(900, 720, 1.2)]}
        if name == 'q3':
            return Q(lambda c: hs_world(c, t, b, paint=1.0), [('വീട്ടു നമ്പർ 1 മുതൽ 100 വരെ', '#ffffff'), ('ഓരോ അക്കവും ഓരോന്നായി വരയ്ക്കും', '#7ab8ff'), ('9 എന്ന അക്കം എത്ര തവണ?', '#ffd23f')])
        def d(c):
            paint = sprog(lt_, 0.3, max(1.0, dur - 0.6)) if name == 'hs_paint' else (1.0 if b['sec'] == 'r3' and b['spk'] in ('M',) else 0.0)
            hs_world(c, t, b, lt_, paint)
            if name == 'hs_wall' and b.get('badge'): tagb(c, 1330, 640, '1 മുതൽ 100 വരെ', prog(lt_, 0.5, 0.3), '#ffd23f', size=30)
        return d, cams[name]
    if name == 'a3': return (lambda c: a3_7(c, t, lt_, st)), None
    # R4 bakery birthday
    if name.startswith('bk_') or name == 'q4':
        cams = {'bk_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'bk_pan': [(600, 640, 1.5), (1300, 640, 1.5)], 'bk_cake': [(960, 820, 2.3), (960, 800, 1.8)],
                'bk_anu': [face_cam(ANU, 1350, 1070, 0.64, z=2.5), (1350, 760, 1.6)], 'bk_cal': [(300, 430, 2.8), (300, 440, 2.2)],
                'bk_meenu': [face_cam(MEENU, 560, 1070, 0.6, z=2.6), (640, 780, 1.7)], 'bk_two': [(960, 720, 1.2)]}
        if name == 'q4':
            return Q(lambda c: bk_world(c, t, b), [('മിനിഞ്ഞാന്ന്: 25 വയസ്സ്', '#ffffff'), ('അടുത്ത വർഷം: 28 വയസ്സ്', '#7ab8ff'), ('പിറന്നാൾ എന്ന്? ഇത് പറഞ്ഞത് എന്ന്?', '#ffd23f')])
        def d(c):
            bk_world(c, t, b, lt_)
            if name == 'bk_anu' and b['spk'] == 'AN':
                tagb(c, 1350, 430, 'മിനിഞ്ഞാന്ന്: 25', prog(lt_, 0.4, 0.3), '#7ab8ff', size=30); tagb(c, 1350, 500, 'അടുത്ത വർഷം: 28', prog(lt_, 2.4, 0.3), '#ffd23f', size=30)
            if name == 'bk_two' and b['spk'] == 'M': tagb(c, 560, 560, '1 വർഷം = 3 വയസ്സ്?', 1, '#ff8a7a', size=34)
            if name == 'bk_cal' and b['spk'] == 'N': tagb(c, 300, 590, 'സത്യം!', prog(lt_, 0.4, 0.3), '#7aff8a', size=30)
        return d, cams[name]
    if name == 'a4': return (lambda c: a4_7(c, t, lt_, st)), None
    # R5 kitchen hourglasses
    if name.startswith('kt_') or name == 'q5':
        cams = {'kt_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'kt_pan': [(600, 700, 1.5), (1300, 700, 1.5)], 'kt_pot': [(1110, 780, 2.2), (1110, 760, 1.8)],
                'kt_kunjamma': [face_cam(KUNJAMMA, 1550, 1065, 0.62, z=2.5), (1450, 760, 1.6)], 'kt_glass': [(480, 720, 2.4), (480, 720, 2.0)], 'kt_glass2': [(360, 720, 3.0), (600, 700, 2.8)],
                'kt_meenu': [face_cam(MEENU, 860, 1072, 0.58, z=2.6), (860, 780, 1.7)], 'kt_two': [(700, 760, 1.25)]}
        if name == 'q5':
            return Q(lambda c: kt_world(c, t, b), [('പായസം: കൃത്യം 15 മിനിറ്റ്', '#ffffff'), ('മണൽഘടികാരം: 7 മിനിറ്റ്, 11 മിനിറ്റ്', '#7ab8ff'), ('കൃത്യം 15 മിനിറ്റ് എങ്ങനെ അളക്കും?', '#ffd23f')])
        def d(c):
            kt_world(c, t, b, lt_)
            if name == 'kt_pot' and b['spk'] == 'KJ': tagb(c, 1110, 560, 'കൃത്യം 15 മിനിറ്റ്', prog(lt_, 0.4, 0.3), '#ffd23f', size=30)
        return d, cams[name]
    if name == 'a5': return (lambda c: a5_7(c, t, lt_, st)), None
    # R6 weights
    if name.startswith('wy_') or name == 'q6':
        cams = {'wy_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'wy_pan': [(600, 760, 1.6), (1300, 740, 1.6)], 'wy_scale': [(1210, 760, 2.2), (1210, 740, 1.8)],
                'wy_velu': [face_cam(VELU7, 1500, 1050, 0.62, z=2.5), (1450, 760, 1.6)], 'wy_sacks': [(520, 820, 2.2), (520, 800, 1.8)],
                'wy_meenu': [face_cam(MEENU, 560, 1072, 0.6, z=2.6), (640, 780, 1.7)], 'wy_two': [(960, 760, 1.2)]}
        if name == 'q6':
            return Q(lambda c: wy_world(c, t, b), [('1 മുതൽ 40 കിലോ വരെ എല്ലാ തൂക്കവും', '#ffffff'), ('കട്ടികൾ രണ്ടു തട്ടിലും വെക്കാം', '#7ab8ff'), ('ഏറ്റവും കുറഞ്ഞത് എത്ര കട്ടികൾ? ഏതൊക്കെ?', '#ffd23f')])
        def d(c):
            wy_world(c, t, b, lt_)
            if name == 'wy_sacks': tagb(c, 520, 640, '1 – 40 കിലോ', prog(lt_, 0.4, 0.3), '#ffd23f', size=30)
            if name == 'wy_two' and b['spk'] == 'M': tagb(c, 560, 560, '1, 2, 4, 8, 16, 24 ?', 1, '#ff8a7a', size=34)
        return d, cams[name]
    if name == 'a6': return (lambda c: a6_7(c, t, lt_, st)), None
    if name == 'score': return (lambda c: score_card(c, t, lt_)), None
    if name == 'sub': return (lambda c: sub_card(c, t, lt_)), None
    raise KeyError(name)
