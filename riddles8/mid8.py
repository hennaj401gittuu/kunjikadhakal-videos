# ====================================================================== Hard Malayalam Riddles #8 (worlds, props, cards, shots) — ALL on-screen text Malayalam
import rbgs2, rbgs3, rbgs4
from rbgs4 import BR_Y
from chars import KUNJAMMA, SHIBU, ANU, THOMAS, LATHA, SAJEEV, VINOD, FAIZAL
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
    ftext(ctx, '#8', 0, 190, 170, '#ffd23f', alpha=prog(lt_, 0.4, 0.3)); ctx.restore()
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

# ------------------------------------------------------------------ R1 ten friends at the stream
FR8 = [RAJU, AMMINI, JOSE, SHIBU, ANU, THOMAS, LATHA, SAJEEV, VINOD, FAIZAL]
FRX = [300, 450, 590, 730, 870, 1010, 1150, 1290, 1430, 1570]
FRY = [1040, 1015, 1035, 1012, 1038, 1014, 1036, 1012, 1038, 1016]
def bank(ctx):
    ctx.move_to(0, 900); ctx.curve_to(500, 860, 1300, 880, W, 905); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path()
    ctx.set_source(lin(ctx, 0, 880, 0, H, [(0, '#d8c08a'), (1, '#a88a58')])); ctx.fill()
    ctx.move_to(0, 900); ctx.curve_to(500, 860, 1300, 880, W, 905); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.set_line_width(6); ctx.stroke()
    rnd = random.Random(8)
    for k in range(26):
        x = rnd.uniform(0, W); y = rnd.uniform(930, 1070); ellipse(ctx, x, y, rnd.uniform(8, 22), rnd.uniform(5, 10)); ctx.set_source_rgba(0.55, 0.5, 0.45, 0.8); ctx.fill()

def rv_world(ctx, t, b, lt_=0.0, nums=0, me=False):
    rbgs.paint(ctx, 'river')
    # forest + waterfall hint on the far bank
    for k in range(5):
        x = 1250 + k*120; ctx.arc(x, 560 - 30*math.sin(k), 90, math.pi, 2*math.pi); ctx.set_source_rgba(*hexc('#2a6a3a')); ctx.fill()
    ctx.rectangle(1500, 420, 60, 160); ctx.set_source(lin(ctx, 0, 420, 0, 580, [(0, (1, 1, 1, 0.9)), (1, (0.8, 0.9, 1, 0.5))])); ctx.fill()
    for k in range(6):   # stream ripples
        y = 700 + k*30; ctx.move_to(200 + (t*40 + k*90) % 400, y); ctx.line_to(260 + (t*40 + k*90) % 400, y); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(3); ctx.stroke()
    bank(ctx)
    order = sorted(range(10), key=lambda k: FRY[k])
    for k in order:
        po = dict(face=1 if k < 5 else -1, expr='neutral', arm_l='down', arm_r='down')
        if k == 0:
            po.update(face=1, talk=talk_of(b, 'R', t), expr='shock' if b['spk'] == 'R' else 'think', arm_r='point' if b['spk'] == 'R' else 'down', arm_l='chin' if b['spk'] != 'R' else 'hip')
        elif b['sec'] == 'r1' and b['spk'] == 'N' and 'പേടിച്ച്' in b['ml']:
            po.update(expr='scared', arm_r='point')
        human(ctx, FRX[k], FRY[k], 0.42, FR8[k], po, t)
    for k in range(1, 10):
        if k <= nums:
            hx, hy = FRX[k], FRY[k] - 430
            ctx.arc(hx, hy, 30, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2a6ae8')); ctx.fill()
            ctx.arc(hx, hy, 30, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(4); ctx.stroke()
            text(ctx, str(k), hx, hy + 12, 34, '#ffffff')
    if me: ftext(ctx, '?', FRX[0], FRY[0] - 440, 70, '#ff6a5a')
    meenu(ctx, b, t, 1780, 1070, 0.5, -1, expr='shock')

def a1_8(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, ['രാജു എണ്ണിയത്: മറ്റുള്ളവരെ മാത്രം', '9 കൂട്ടുകാർ + എണ്ണുന്ന ആൾ', '9 + 1 = 10'][step], W/2, 130, 62, '#ffd23f')
    for k in range(10):
        x = 230 + k*162; y = 820
        hl = (k == 0)
        if hl and step >= 1:
            ctx.arc(x, y - 200, 150, 0, 2*math.pi); ctx.set_source(rad(x, y - 200, 20, 150, [(0, (0.3, 1, 0.5, 0.35)), (1, (0.3, 1, 0.5, 0))])); ctx.fill()
        human(ctx, x, y, 0.38, FR8[k], dict(face=1 if k < 5 else -1, expr='smile' if (hl and step >= 1) else ('shock' if hl else 'neutral'), arm_r='point' if hl else 'down'), t)
        if k > 0:
            p = prog(lt_, 0.6 + k*0.35, 0.25) if step == 0 else 1
            marker(ctx, x, 360, k, p)
        else:
            if step == 0: ftext(ctx, '?', x, 385, 80, '#ff6a5a', alpha=prog(lt_, 4.2, 0.3))
            else:
                ctx.save(); ctx.translate(x, 360); sc = back(min(1, prog(lt_, 0.8, 0.3) if step == 1 else 1)); ctx.scale(sc, sc)
                ctx.arc(0, 0, 34, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2fa86a')); ctx.fill(); text(ctx, '10', 0, 13, 34, '#ffffff'); ctx.restore()
    if step == 0: tagb(ctx, 230, 900, 'രാജു: സ്വയം എണ്ണിയില്ല', prog(lt_, 4.5, 0.3), '#ff8a7a', size=40)
    if step == 1: tagb(ctx, 230, 900, 'ഞാനും!', prog(lt_, 1.5, 0.3), '#7aff8a', size=44); tagb(ctx, 1200, 900, 'എല്ലാവരും ഇതേ തെറ്റ് ചെയ്തു', prog(lt_, 3.5, 0.3), '#ffffff', size=40)
    if step == 2: green_box(ctx, W/2, 990, 'ഉത്തരം – ആരും കാണാതായില്ല', prog(lt_, 3.5, 0.35), 52)

# ------------------------------------------------------------------ R2 umbrella shop
def umbrella(ctx, x, y, s, col, opened=True, cover=False, p=1.0):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = s*back(min(1, p)); ctx.scale(sc, sc)
    if opened:
        ctx.move_to(-160, 0); ctx.curve_to(-150, -120, 150, -120, 160, 0)
        n = 6
        for k in range(n):   # scalloped edge
            x0 = 160 - k*320/n; x1 = 160 - (k + 1)*320/n
            ctx.curve_to(x0 - 10, 22, x1 + 10, 22, x1, 0)
        ctx.close_path(); ctx.set_source(lin(ctx, -160, 0, 160, 0, [(0, dk(col, 0.25)), (0.45, lt(col, 0.25)), (1, dk(col, 0.35))])); ctx.fill()
        for k in range(1, 6):
            xx = -160 + k*320/6; ctx.move_to(0, -95); ctx.curve_to(xx*0.5, -80, xx*0.9, -40, xx, 4); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(3); ctx.stroke()
        ctx.rectangle(-4, -112, 8, 20); ctx.set_source_rgba(0.2, 0.2, 0.2, 1); ctx.fill()
        ctx.move_to(0, -95); ctx.line_to(0, 150); ctx.set_source_rgba(0.25, 0.25, 0.28, 1); ctx.set_line_width(7); ctx.stroke()
        ctx.arc(-22, 150, 22, 0, math.pi); ctx.set_source_rgba(*hexc('#5a3a1a')); ctx.set_line_width(12); ctx.stroke()
    else:
        ctx.move_to(-22, -200); ctx.line_to(22, -200); ctx.line_to(8, 120); ctx.line_to(-8, 120); ctx.close_path()
        ctx.set_source(lin(ctx, -22, 0, 22, 0, [(0, dk(col, 0.3)), (0.5, col), (1, dk(col, 0.4))])); ctx.fill()
        ctx.arc(-18, -215, 18, math.pi, 2*math.pi); ctx.set_source_rgba(*hexc('#5a3a1a')); ctx.set_line_width(10); ctx.stroke()
        if cover:
            rrect(ctx, -30, -170, 60, 280, 14); ctx.set_source(lin(ctx, -30, 0, 30, 0, [(0, '#1a1a22'), (0.5, '#4a4a58'), (1, '#121218')])); ctx.fill()
            rrect(ctx, -30, -170, 60, 30, 10); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
    ctx.restore()

def rain(ctx, t, a=0.5):
    rnd = random.Random(3)
    for k in range(90):
        x = (rnd.uniform(0, W) + t*60) % W; y = (rnd.uniform(0, H) + t*900) % H
        ctx.move_to(x, y); ctx.line_to(x - 6, y + 34); ctx.set_source_rgba(0.85, 0.9, 1, a*0.6); ctx.set_line_width(2); ctx.stroke()

def mk_world(ctx, t, b, lt_=0.0, tags=0):
    rbgs.paint(ctx, 'market'); ctx.set_source_rgba(0.1, 0.15, 0.3, 0.28); ctx.paint()   # monsoon light
    board(ctx, 640, 428, 440, 92, 'ജോസിന്റെ കുടക്കട', bg='#1a3a7a', size=46)
    # umbrella display: open umbrellas on a rack + covered umbrellas
    rrect(ctx, 900, 560, 560, 20, 6); ctx.set_source_rgba(*hexc('#5a3818')); ctx.fill()
    for k, col in enumerate(('#d83a3a', '#2a6ae8', '#2a9a5a', '#e8a02a')):
        umbrella(ctx, 980 + k*140, 690 + 10*math.sin(t*1.5 + k), 0.42, col)
    for k in range(6): umbrella(ctx, 960 + k*60, 940, 0.7, '#202028', opened=False, cover=True)
    rrect(ctx, 880, 960, 600, 120, 8); ctx.set_source(lin(ctx, 0, 960, 0, 1080, [(0, '#8a5a30'), (1, '#4a2e14')])); ctx.fill()
    if tags:
        tagb(ctx, 1250, 520, 'കുട + കവർ = ₹110', prog(lt_, 0.4, 0.3), '#ffd23f', size=40)
        if tags > 1: tagb(ctx, 1250, 450, 'കുട = കവർ + ₹100', prog(lt_, 0.4, 0.3), '#7ab8ff', size=40)
    P_(ctx, b, t, 'J', JOSE, 1640, 1050, 0.64, -1)
    meenu(ctx, b, t, 380, 1070, 0.6, 1, expr='smug')
    rain(ctx, t, 0.6)

def a2_8(ctx, t, lt_, step):
    card(ctx, 'card_green')
    ftext(ctx, ['മീനുവിന്റെ ഊഹം: വ്യത്യാസം 90 മാത്രം', '2 പെട്ടി + 100 = 110', '2 പെട്ടി = 10  –  1 പെട്ടി = 5'][step], W/2, 130, 60, '#ffd23f')
    if step == 0:
        for k, (lab, col, at) in enumerate((('കുട = ₹100', '#7ab8ff', 0.3), ('കവർ = ₹10', '#ffffff', 1.0), ('വ്യത്യാസം = ₹90', '#ff8a7a', 3.0))):
            tagb(ctx, 700, 330 + k*170, lab, prog(lt_, at, 0.3), col, size=58)
        umbrella(ctx, 1400, 560, 0.9, '#2a6ae8', p=prog(lt_, 0.5, 0.3))
        xmark(ctx, 1080, 670, 60, prog(lt_, 4.0, 0.3))
        return
    X0, BW, PH = 360, 260, 120
    def boxbar(y, n_box, extra, lab, p):
        if p <= 0: return
        x = X0
        ftext(ctx, lab, X0 - 40, y + 82, 48, '#ffffff', align='r')
        for k in range(n_box):
            rrect(ctx, x, y, BW*p, PH, 14); ctx.set_source_rgba(*hexc('#e8a02a')); ctx.fill()
            text(ctx, '?' if step == 1 else '5', x + BW/2, y + 82, 60, '#1a1a1a', alpha=p); x += BW + 12
        if extra:
            rrect(ctx, x, y, 900*p, PH, 14); ctx.set_source_rgba(*hexc('#2a6ae8')); ctx.fill()
            text(ctx, '₹100', x + 450, y + 82, 58, '#ffffff', alpha=p)
    boxbar(300, 1, False, 'കവർ', prog(lt_, 0.4, 0.4) if step == 1 else 1)
    boxbar(470, 1, True, 'കുട', prog(lt_, 2.0, 0.4) if step == 1 else 1)
    measure(ctx, X0, X0 + BW*2 + 12 + 900 + 12, 680, 'ആകെ ₹110', prog(lt_, 4.5, 0.4) if step == 1 else 1, '#7aff8a')
    if step == 2:
        tagb(ctx, W/2, 800, '₹110 – ₹100 = ₹10 = 2 പെട്ടി', prog(lt_, 0.4, 0.3), '#ffffff', size=48)
        tagb(ctx, W/2, 890, 'കവർ ₹5, കുട ₹105', prog(lt_, 3.0, 0.3), '#7aff8a', size=48)
        green_box(ctx, W/2, 1000, 'ഉത്തരം – ₹5', prog(lt_, 5.5, 0.35), 56)

# ------------------------------------------------------------------ R3 grandma's 70th birthday
PH8 = (1040, 420)
def photo_two(ctx, x, y, s, glow=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -190); ctx.line_to(-60, -150); ctx.move_to(0, -190); ctx.line_to(60, -150); ctx.set_source_rgba(0.2, 0.15, 0.1, 1); ctx.set_line_width(3); ctx.stroke()
    if glow > 0:
        ctx.rectangle(-170, -180, 340, 380); ctx.set_source(rad(0, 10, 50, 300, [(0, (1, 0.85, 0.4, 0.5*glow)), (1, (1, 0.8, 0.3, 0))])); ctx.fill()
    rrect(ctx, -130, -150, 260, 310, 8); ctx.set_source(lin(ctx, -130, -150, 130, 160, [(0, '#c8963a'), (0.5, '#f0cc70'), (1, '#8a5a1a')])); ctx.fill()
    ctx.rectangle(-106, -126, 212, 262); ctx.set_source(lin(ctx, 0, -126, 0, 136, [(0, '#e8d8b0'), (1, '#b89a70')])); ctx.fill()
    ctx.save(); ctx.rectangle(-106, -126, 212, 262); ctx.clip()
    human(ctx, -40, 130, 0.27, ANU, dict(face=1, expr='smile'), 0.0)
    human(ctx, 50, 130, 0.17, LATHA, dict(face=-1, expr='laugh'), 0.0)
    ctx.rectangle(-106, -126, 212, 262); ctx.set_source_rgba(0.55, 0.35, 0.15, 0.25); ctx.fill()
    ctx.restore(); ctx.restore()

def cake70(ctx, x, y, s, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 170, 26); ctx.set_source(lin(ctx, -170, 0, 170, 0, [(0, '#c8c8d0'), (0.5, '#ffffff'), (1, '#9a9aa8')])); ctx.fill()
    ctx.rectangle(-140, -110, 280, 100); ctx.set_source(lin(ctx, -140, 0, 140, 0, [(0, '#c88a4a'), (0.5, '#f0c890'), (1, '#a86a3a')])); ctx.fill()
    ellipse(ctx, 0, -110, 140, 22); ctx.set_source_rgba(*hexc('#fff0e0')); ctx.fill()
    for j in range(9): ctx.arc(-140 + j*35, -104, 11, 0, math.pi); ctx.set_source_rgba(*hexc('#e8708a')); ctx.fill()
    for j, d in enumerate('70'):
        cx = -40 + j*80
        ctx.save(); ctx.translate(cx, -175)
        text(ctx, d, 0, 30, 110, '#ffd23f'); ctx.restore()
        ellipse(ctx, cx, -265 + 3*math.sin(t*9 + j), 9, 16); ctx.set_source_rgba(1, 0.8, 0.2, 0.95); ctx.fill()
    ctx.restore()

def rm_world(ctx, t, b, lt_=0.0, glow=0.0):
    rbgs.paint(ctx, 'room')
    photo_two(ctx, PH8[0], PH8[1], 0.75, glow)
    ctx.rectangle(0, 0, W, H); ctx.set_source(rad(900, 700, 50, 700, [(0, (1, 0.85, 0.5, 0.16)), (1, (1, 0.8, 0.4, 0))])); ctx.fill()
    for k in range(9):   # festive paper bunting
        x = 120 + k*200; ctx.move_to(x, 60); ctx.line_to(x + 100, 60); ctx.line_to(x + 50, 130); ctx.close_path()
        ctx.set_source_rgba(*hexc(['#e84a4a', '#ffd23f', '#3fc76a'][k % 3])); ctx.fill()
    rrect(ctx, 640, 860, 420, 30, 8); ctx.set_source(lin(ctx, 0, 860, 0, 890, [(0, '#b07a48'), (1, '#6a4220')])); ctx.fill()
    for lx in (670, 1010): ctx.rectangle(lx, 890, 22, 190); ctx.set_source_rgba(*hexc('#5a3818')); ctx.fill()
    cake70(ctx, 850, 860, 0.8, t)
    P_(ctx, b, t, 'KJ', KUNJAMMA, 1350, 1062, 0.62, -1, **({'arm_r': 'point'} if b['spk'] == 'KJ' else {}))
    meenu(ctx, b, t, 420, 1070, 0.6, 1, expr='smug')

def a3_8(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, ['അന്ന്: കുഞ്ഞമ്മ 6, ലീല 3', 'വ്യത്യാസം 3 – എന്നും 3', '70 – 3 = 67'][step], W/2, 130, 62, '#ffd23f')
    for col, (lab, x) in enumerate((('അന്ന്', 560), ('ഇന്ന്', 1360))):
        if col == 1 and step < 2: continue
        tagb(ctx, x, 260, lab, 1 if step > 0 or col == 0 else 1, '#ffffff', size=48)
        for r, (name, v, c) in enumerate((('കുഞ്ഞമ്മ', (6, 70)[col], '#e8a02a'), ('ലീല', (3, 67)[col], '#3fc76a'))):
            y = 380 + r*170
            p = 1.0
            if step == 0: p = prog(lt_, 0.4 + r*2.0, 0.4)
            if step == 2 and col == 1: p = prog(lt_, 0.8 + r*3.0, 0.4)
            if p <= 0: continue
            L = (v/(70 if col else 6))*520
            ftext(ctx, name, x - 300, y + 60, 40, '#ffffff', align='r', alpha=p)
            rrect(ctx, x - 280, y, L*p, 90, 14); ctx.set_source_rgba(*hexc(c)); ctx.fill()
            text(ctx, str(v) if p > 0.6 else '', x - 280 + L*p - 50, y + 64, 52, '#1a1a1a')
    if step >= 1:
        tagb(ctx, 560, 780, 'വ്യത്യാസം = 3', prog(lt_, 0.6, 0.3) if step == 1 else 1, '#7aff8a', size=50)
    if step == 1:
        for k, (a, bb) in enumerate(((10, 7), (30, 27), (50, 47))):
            tagb(ctx, 1360, 380 + k*140, f'{a} – {bb}', prog(lt_, 2.5 + k*0.8, 0.3), '#ffffff', size=50)
    if step == 2: green_box(ctx, W/2, 960, 'ഉത്തരം – 67 വയസ്സ്', prog(lt_, 6.5, 0.35), 54)

# ------------------------------------------------------------------ R4 bakery cake, 3 cuts
def round_cake(ctx, x, y, r, hgt, cuts=0, hcut=False, t=0.0, glow=0.0):
    """3/4 view round cake standing on y (bottom centre). cuts: 0..2 vertical diameters drawn on top; hcut: horizontal mid cut on the side"""
    ry = r*0.32
    ctx.save()
    ellipse(ctx, x, y + 8, r*1.18, ry*1.18); ctx.set_source(lin(ctx, x - r, 0, x + r, 0, [(0, '#c8c8d0'), (0.5, '#ffffff'), (1, '#9a9aa8')])); ctx.fill()
    ctx.move_to(x - r, y - hgt); ctx.line_to(x - r, y)
    ctx.save(); ctx.translate(x, y); ctx.scale(1, ry/r); ctx.arc_negative(0, 0, r, math.pi, 0); ctx.restore()
    ctx.line_to(x + r, y - hgt); ctx.close_path()
    ctx.set_source(lin(ctx, x - r, 0, x + r, 0, [(0, '#7a3a1a'), (0.4, '#b8683a'), (1, '#5a2a10')])); ctx.fill()
    for k in range(3):   # cream layers on the side
        yy = y - hgt*(0.3 + k*0.3)
        ctx.save(); ctx.translate(x, yy); ctx.scale(1, ry/r); ctx.arc(0, 0, r, 0.05, math.pi - 0.05); ctx.restore()
        ctx.set_source_rgba(1, 0.95, 0.88, 0.7); ctx.set_line_width(6); ctx.stroke()
    ellipse(ctx, x, y - hgt, r, ry); ctx.set_source(rad(x - r*0.3, y - hgt - ry*0.3, 10, r, [(0, (1, 0.96, 0.92, 1)), (1, (0.95, 0.82, 0.78, 1))])); ctx.fill()
    for j in range(14):   # piping + cherries round the rim
        a = j*2*math.pi/14
        px, py = x + r*0.86*math.cos(a), y - hgt + ry*0.86*math.sin(a)
        ctx.arc(px, py, r*0.06, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        if j % 2 == 0: ctx.arc(px, py - r*0.05, r*0.035, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d8203a')); ctx.fill()
    if glow > 0:
        ellipse(ctx, x, y - hgt/2, r*1.3, hgt); ctx.set_source_rgba(1, 0.9, 0.4, 0.2*glow); ctx.fill()
    ctx.set_source_rgba(*hexc('#ff3a3a')); ctx.set_line_width(max(3, r*0.025)); ctx.set_dash([r*0.07, r*0.05])
    if cuts >= 1: ctx.move_to(x - r, y - hgt); ctx.line_to(x + r, y - hgt); ctx.stroke()
    if cuts >= 2: ctx.move_to(x, y - hgt - ry); ctx.line_to(x, y - hgt + ry); ctx.stroke()
    if hcut:
        ctx.set_source_rgba(*hexc('#3aff6a'))
        ctx.save(); ctx.translate(x, y - hgt/2); ctx.scale(1, ry/r); ctx.arc(0, 0, r, 0, math.pi); ctx.restore(); ctx.stroke()
        ctx.move_to(x - r, y - hgt/2); ctx.line_to(x - r - r*0.1, y - hgt/2); ctx.stroke()
    ctx.set_dash([]); ctx.restore()

def knife(ctx, x, y, ang, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(0, -12); ctx.line_to(260, -12); ctx.curve_to(300, -8, 300, 8, 260, 14); ctx.line_to(0, 14); ctx.close_path()
    ctx.set_source(lin(ctx, 0, -12, 0, 14, [(0, '#f4f6fa'), (1, '#8a8e98')])); ctx.fill()
    rrect(ctx, -140, -18, 140, 36, 10); ctx.set_source_rgba(*hexc('#3a2a1a')); ctx.fill()
    ctx.restore()

def bk_world(ctx, t, b, lt_=0.0, cuts=0, hcut=False):
    rbgs.paint(ctx, 'bakery')
    board(ctx, 960, 94, 720, 116, 'ലീല ബേക്കറി', size=62)
    human(ctx, 1500, 1150, 0.95, AMMINI, dict(face=-1, talk=talk_of(b, 'AM', t), expr='smug' if b['spk'] == 'AM' else 'smile', arm_l='hip', arm_r='point' if b['spk'] == 'AM' else 'down'), t)
    P_(ctx, b, t, 'AN', ANU, 600, 1150, 0.92, 1, **({'arm_l': 'chin', 'expr': 'think'} if b['spk'] == 'AN' else {}))
    meenu(ctx, b, t, 260, 1150, 0.9, 1, expr='shock')
    paint_clip(ctx, 'bakery', 770)
    round_cake(ctx, 1040, 810, 200, 130, cuts, hcut, t)
    knife(ctx, 1290, 700, -0.5, 0.8)

def a4_8(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, ['മുറിവ് 1: മുകളിൽ നിന്ന്, നടുവിലൂടെ', 'മുറിവ് 2: കുറുകെ – 4 കഷണം', 'മുറിവ് 3: വശത്തു നിന്ന്, ഉയരത്തിന്റെ പകുതി', 'മുകളിൽ 4 + താഴെ 4 = 8'][step], W/2, 120, 58, '#ffd23f')
    # top view
    CX, CY, R = 560, 560, 270
    ctx.arc(CX, CY, R, 0, 2*math.pi); ctx.set_source(rad(CX - 60, CY - 60, 20, R, [(0, (1, 0.96, 0.92, 1)), (1, (0.92, 0.78, 0.74, 1))])); ctx.fill()
    for j in range(16):
        a = j*2*math.pi/16; ctx.arc(CX + R*0.88*math.cos(a), CY + R*0.88*math.sin(a), 13, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d8203a' if j % 2 else '#ffffff')); ctx.fill()
    tagb(ctx, CX, CY + R + 70, 'മുകളിൽ നിന്ന്', 1, '#ffffff', size=36)
    ctx.set_source_rgba(*hexc('#ff3a3a')); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    p1 = prog(lt_, 0.8, 1.0) if step == 0 else 1
    ctx.move_to(CX - R*p1, CY); ctx.line_to(CX + R*p1, CY); ctx.stroke()
    if step >= 1:
        p2 = prog(lt_, 0.8, 1.0) if step == 1 else 1
        ctx.move_to(CX, CY - R*p2); ctx.line_to(CX, CY + R*p2); ctx.stroke()
        if step == 1 or step == 3:
            for k, (dx, dy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
                text(ctx, str(k + 1), CX + dx*R*0.42, CY + dy*R*0.42 + 20, 64, '#2a1a12', alpha=prog(lt_, 2.0 + k*0.3, 0.3) if step == 1 else 1)
    # side view
    SX, SY = 1390, 700
    round_cake(ctx, SX, SY, 300, 260, 2 if step >= 1 else (1 if step == 0 else 0), hcut=(step >= 2 and (step == 3 or lt_ > 3.0)), t=t)
    tagb(ctx, SX, SY + 150, 'വശത്തു നിന്ന്', 1, '#ffffff', size=36)
    if step == 2:
        knife(ctx, lerp(1900, SX + 340, sprog(lt_, 1.0, 1.8)), SY - 130, 0.0, 1.0)
        tagb(ctx, SX, 300, 'ഉയരത്തിന്റെ പകുതി', prog(lt_, 3.5, 0.3), '#7aff8a', size=42)
    if step == 3:
        tagb(ctx, SX + 230, SY - 210, 'മുകളിൽ 4', prog(lt_, 0.5, 0.3), '#7aff8a', size=40)
        tagb(ctx, SX + 230, SY - 60, 'താഴെ 4', prog(lt_, 1.5, 0.3), '#7aff8a', size=40)
        green_box(ctx, W/2, 1000, 'ഉത്തരം – 2 കുറുകെ + 1 വശത്തുനിന്ന് = 8', prog(lt_, 4.0, 0.35), 48)

# ------------------------------------------------------------------ R5 church clock
def ch_world(ctx, t, b, lt_=0.0, hh=12, mm=0.0):
    rbgs.paint(ctx, 'church')
    cx, cy, r = CLOCK; clock_face(ctx, cx, cy, r, hh, mm)
    P_(ctx, b, t, 'T', THOMAS, 640, 1060, 0.62, 1, **({'arm_r': 'up'} if b['spk'] == 'T' else {}))
    meenu(ctx, b, t, 1300, 1066, 0.58, -1, expr='smug')

OV = [k*720/11 for k in range(1, 12)]      # minutes after 12:00
def hm(m):
    hh = int(m//60); mm = int(round(m - hh*60))
    if mm == 60: hh += 1; mm = 0
    return f'{hh if hh else 12}:{mm:02d}'

def a5_8(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, ['1 മണി കഴിഞ്ഞ് ഏകദേശം 1:05', 'ഓരോ തവണയും കുറച്ചു കൂടി വൈകും', '11 മണിക്കും 12-നും ഇടയിൽ – ഇല്ല!', '10 + 1 = 11 തവണ'][step], W/2, 120, 58, '#ffd23f')
    if step == 0: m = lerp(60, OV[0], sprog(lt_, 1.0, 5.0))
    elif step == 1:
        k = min(9, int(lt_/max(0.6, 0.9)))
        m = OV[min(9, 1 + int(lt_/0.9))] if lt_ > 0.5 else OV[0]
    elif step == 2: m = lerp(OV[9], 720, sprog(lt_, 0.5, 5.0))
    else: m = 720
    clock_face(ctx, 560, 580, 330, int(m//60) % 12, m - 60*int(m//60))
    on = min(abs(m - o) for o in [0] + OV) < 0.6
    if on: ctx.arc(560, 580, 380, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#3fe08a')); ctx.set_line_width(10); ctx.stroke()
    shown = 0
    if step == 0: shown = 1 if lt_ > 6.0 else 0
    elif step == 1: shown = min(10, 1 + int(max(0, lt_ - 0.5)/0.9))
    else: shown = 10
    for k in range(shown):
        col, row = k // 5, k % 5
        tagb(ctx, 1150 + col*330, 320 + row*120, hm(OV[k]), 1, '#ffffff', size=48)
    if step >= 2:
        tagb(ctx, 1480, 960, '11:00 – 12:00', prog(lt_, 1.5, 0.3) if step == 2 else 1, '#ff8a7a', size=44)
        xmark(ctx, 1730, 960, 36, prog(lt_, 2.2, 0.3) if step == 2 else 1)
    if step == 3:
        tagb(ctx, 1150, 960, '12:00', prog(lt_, 0.5, 0.3), '#7aff8a', size=48)
        green_box(ctx, 560, 1000, 'ഉത്തരം – 11 തവണ', prog(lt_, 3.5, 0.35), 54)

# ------------------------------------------------------------------ R6 cap in the river (Alappuzha bridge)
WY = 985
def cap_hat(ctx, x, y, s, rot=0.0, wet=False):
    """Kerala palm-leaf hat (palathoppi), wide flat cone"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 90, 22); ctx.set_source(lin(ctx, -90, 0, 90, 0, [(0, '#a8823a'), (0.5, '#f0d08a'), (1, '#8a6a2a')])); ctx.fill()
    ctx.move_to(-70, -4); ctx.curve_to(-40, -50, 40, -50, 70, -4); ctx.close_path(); ctx.set_source(lin(ctx, -70, 0, 70, 0, [(0, '#b89040'), (0.5, '#f6dc9a'), (1, '#9a7a30')])); ctx.fill()
    for k in range(-3, 4): ctx.move_to(k*18, -36 + abs(k)*3); ctx.line_to(k*28, 0); ctx.set_source_rgba(0.5, 0.35, 0.1, 0.5); ctx.set_line_width(2); ctx.stroke()
    ctx.restore()

def kut_boat(ctx, b, t, x, face=-1, hat=True, expr=None, row=True):
    bob = 5*math.sin(t*2 + x*0.01)
    po = dict(face=face, talk=talk_of(b, 'K', t), expr=expr or ('shock' if b['spk'] == 'K' else 'neutral'), arm_l='hold', arm_r='hold')
    human(ctx, x, WY - 20 + bob, 0.4, KUTTAN, po, t)
    fx, fy, _ = face_cam(KUTTAN, x, WY - 20 + bob, 0.4)
    if hat: cap_hat(ctx, fx, fy - 62, 0.75)
    # paddle
    a = 0.5*math.sin(t*3) if row else 0.2
    ctx.move_to(x - 30, WY - 170 + bob); ctx.line_to(x - 30 - 140*math.sin(0.6 + a), WY + 40 + bob); ctx.set_source_rgba(*hexc('#6a4a2a')); ctx.set_line_width(9); ctx.stroke()
    boat(ctx, x, WY + 20 + bob, 0.55, 1)

def flow_arrows(ctx, t, a=0.6):
    for k in range(7):
        x = (k*300 + t*80) % (W + 300) - 150; y = 1030 + (k % 2)*25
        ctx.move_to(x, y); ctx.line_to(x + 90, y); ctx.line_to(x + 70, y - 12); ctx.move_to(x + 90, y); ctx.line_to(x + 70, y + 12)
        ctx.set_source_rgba(1, 1, 1, 0.35*a); ctx.set_line_width(5); ctx.stroke()

def br_world(ctx, t, b, lt_=0.0, boat_x=1100, cap_x=None, hat=True, face=-1, expr=None, sign=False):
    rbgs.paint(ctx, 'bridge')
    flow_arrows(ctx, t)
    if sign:
        ctx.rectangle(1795, 760, 14, 200); ctx.set_source_rgba(*hexc('#5a3818')); ctx.fill()
        rrect(ctx, 1640, 690, 300, 90, 12); ctx.set_source_rgba(*hexc('#fff4d8')); ctx.fill()
        ftext(ctx, 'പാലത്തിൽ നിന്ന് 1 km', 1790, 748, 34, '#7a2a1a', outline_=False, maxw=280)
    if cap_x is not None: cap_hat(ctx, cap_x, WY + 30 + 4*math.sin(t*2.5), 0.6, 0.15*math.sin(t*2))
    kut_boat(ctx, b, t, boat_x, face, hat, expr)

def br_meenu_world(ctx, t, b, lt_=0.0):
    rbgs.paint(ctx, 'bridge'); flow_arrows(ctx, t)
    rrect(ctx, 0, 940, W, 140, 0); ctx.set_source(lin(ctx, 0, 940, 0, 1080, [(0, '#6a8a4a'), (1, '#3a5a2a')])); ctx.fill()   # river bank
    meenu(ctx, b, t, 700, 1075, 0.62, 1, expr='think', arm_l='chin')
    human(ctx, 1250, 1075, 0.64, ARJUN, dict(face=-1, expr='smug', arm_l='chin', arm_r='down', talk=talk_of(b, 'A', t)), t)

def a6_8(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, ['വെള്ളത്തിൽ നിന്ന് നോക്കൂ: തൊപ്പി അനങ്ങുന്നില്ല', '10 മിനിറ്റ് അകലേക്ക്, 10 മിനിറ്റ് തിരികെ', 'ആകെ 20 മിനിറ്റ് – തൊപ്പി 1 km ഒഴുകി', '1 km ÷ 20 മിനിറ്റ് = 3 km/h'][step], W/2, 115, 56, '#ffd23f')
    # strip A: water frame (cap fixed in the middle)
    def strip(y, lab):
        rrect(ctx, 120, y - 90, 1680, 180, 20); ctx.set_source(lin(ctx, 0, y - 90, 0, y + 90, [(0, '#3a7ab8'), (1, '#1a4a7a')])); ctx.fill()
        tagb(ctx, 1600, y - 120, lab, 1, '#ffffff', size=34)
    if step <= 1:
        strip(480, 'വെള്ളത്തിന്റെ കണ്ണിൽ')
        CXp = 1300
        cap_hat(ctx, CXp, 500, 0.7)
        ph = (lt_ % 6.0)/6.0 if step == 0 else min(1.0, lt_/6.0)
        d = (ph*2 if ph < 0.5 else 2 - ph*2)
        bx = CXp - 30 - 800*d
        boat(ctx, bx, 520, 0.6, 1); human(ctx, bx, 505, 0.16, KUTTAN, dict(face=-1 if ph < 0.5 else 1), t)
        tagb(ctx, bx, 400, 'വള്ളം', 1, '#ffb070', size=30)
        if step == 1:
            ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(6)
            measure(ctx, CXp - 830, CXp - 30, 680, '10 മിനിറ്റ് അകലേക്ക്', prog(lt_, 0.5, 0.4), '#ffb070')
            measure(ctx, CXp - 830, CXp - 30, 800, '10 മിനിറ്റ് തിരികെ', prog(lt_, 3.0, 0.4), '#7aff8a')
            tagb(ctx, W/2, 940, 'ഒരേ ശക്തി = ഒരേ സമയം', prog(lt_, 5.0, 0.3), '#ffffff', size=44)
        else:
            tagb(ctx, CXp, 330, 'തൊപ്പി', 1, '#ffd23f', size=36)
            tagb(ctx, W/2, 760, 'വെള്ളവും തൊപ്പിയും ഒരുമിച്ച് ഒഴുകുന്നു', prog(lt_, 3.0, 0.3), '#7aff8a', size=44)
        return
    # strip B: from the bank (bridge at the left, cap drifts 1 km)
    strip(470, 'കരയിൽ നിന്ന്')
    X0, X1 = 300, 1500
    for px in (X0 - 20, X0 + 20): ctx.rectangle(px - 8, 360, 16, 220); ctx.set_source_rgba(*hexc('#b8b0a0')); ctx.fill()
    ctx.rectangle(X0 - 80, 350, 160, 20); ctx.set_source_rgba(*hexc('#5a5a62')); ctx.fill()
    tagb(ctx, X0, 300, 'പാലം', 1, '#ffffff', size=34)
    f = sprog(lt_, 0.8, 5.0) if step == 2 else 1.0
    cap_hat(ctx, lerp(X0, X1, f), 490, 0.6)
    measure(ctx, X0, X1, 650, '1 km', prog(lt_, 5.5, 0.4) if step == 2 else 1, '#7aff8a')
    tagb(ctx, W/2, 780, '10 + 10 = 20 മിനിറ്റ്', prog(lt_, 1.0, 0.3) if step == 2 else 1, '#ffd23f', size=50)
    if step == 3:
        tagb(ctx, W/2, 880, '20 മിനിറ്റ് = 1 km  –  60 മിനിറ്റ് = 3 km', prog(lt_, 0.8, 0.3), '#ffffff', size=46)
        green_box(ctx, W/2, 1000, 'ഉത്തരം – 3 km/h', prog(lt_, 4.5, 0.35), 56)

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
 'wrong1': wrong_lines([('"ഒരാളെ വെള്ളം കൊണ്ടുപോയി"', '#ffffff', 0.4), ('എണ്ണിയ ആൾ സ്വയം എണ്ണിയില്ല', '#ff8a7a', 2.8), ('9 + 1 = 10, എല്ലാവരും ഉണ്ട്', '#3fe08a', 5.0)], 1420),
 'wrong2': wrong_lines([('"കവർ ₹10"', '#ffffff', 0.4), ('100 – 10 = 90, 100 അല്ല!', '#ff8a7a', 3.0), ('കവർ ₹5, കുട ₹105', '#3fe08a', 6.0)], 1180),
 'wrong3': wrong_lines([('"70-ന്റെ പകുതി = 35"', '#ffffff', 0.4), ('പകുതി അന്ന് മാത്രം', '#ff8a7a', 3.5), ('വ്യത്യാസം എന്നും 3: 67', '#3fe08a', 6.5)], 1300),
 'wrong4': wrong_lines([('"3 മുറിവ് = 6 കഷണം"', '#ffffff', 0.4), ('കേക്കിന് ഉയരവുമുണ്ട്!', '#ff8a7a', 2.5), ('2 + 1 വശത്തുനിന്ന് = 8', '#3fe08a', 4.5)], 1260),
 'wrong5': wrong_lines([('"ഓരോ മണിക്കൂറിലും 1 = 12"', '#ffffff', 0.4), ('11 മുതൽ 12 വരെ ഒന്നിക്കില്ല', '#ff8a7a', 4.0), ('ശരി: 11 തവണ', '#3fe08a', 7.0)], 1360),
 'wrong6': wrong_lines([('"തുഴയുന്ന വേഗം വേണം"', '#ffffff', 0.4), ('വെള്ളത്തിൽ: 10 + 10 = 20 മിനിറ്റ്', '#ff8a7a', 3.0), ('1 km / 20 മിനിറ്റ് = 3 km/h', '#3fe08a', 5.5)], 1300),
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
    # R1 stream
    if name.startswith('rv_') or name == 'q1':
        cams = {'rv_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'rv_pan': [(600, 760, 1.5), (1300, 760, 1.5)], 'rv_group': [(940, 800, 1.35), (960, 780, 1.2)],
                'rv_raju': [face_cam(RAJU, FRX[0], FRY[0], 0.42, z=2.6), (420, 820, 1.8)], 'rv_count': [(940, 780, 1.3)],
                'rv_meenu': [face_cam(MEENU, 1780, 1070, 0.5, z=2.6), (1650, 840, 1.8)], 'rv_two': [(1300, 800, 1.3)]}
        if name == 'q1':
            return Q(lambda c: rv_world(c, t, b, nums=9, me=True), [('10 കൂട്ടുകാർ അരുവി കടന്നു', '#ffffff'), ('ഓരോരുത്തരും എണ്ണി: 9 മാത്രം', '#7ab8ff'), ('ആരാണ് കാണാതായത്?', '#ffd23f')])
        def d(c):
            nums = 0
            if name == 'rv_count': nums = int(clamp(lt_/max(1.0, dur*0.75))*9.999)
            rv_world(c, t, b, lt_, nums, me=(name == 'rv_count' and lt_ > dur*0.75))
            if name == 'rv_group' and b.get('badge'): tagb(c, 940, 440, 'അതിരപ്പിള്ളി', prog(lt_, 0.4, 0.3), '#ffd23f', size=34)
        return d, cams[name]
    if name == 'a1': return (lambda c: a1_8(c, t, lt_, st)), None
    # R2 umbrella shop
    if name.startswith('mk_') or name == 'q2':
        cams = {'mk_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'mk_pan': [(600, 640, 1.5), (1300, 640, 1.5)], 'mk_umb': [(1180, 700, 1.9), (1180, 720, 1.6)],
                'mk_jose': [(1380, 640, 1.6), face_cam(JOSE, 1640, 1050, 0.64, z=2.5)], 'mk_meenu': [face_cam(MEENU, 380, 1070, 0.6, z=2.6), (480, 780, 1.7)],
                'mk_two': [(900, 700, 1.15)]}
        if name == 'q2':
            return Q(lambda c: mk_world(c, t, b), [('കുട + കവർ = ₹110', '#ffffff'), ('കുടയ്ക്ക് കവറിനേക്കാൾ ₹100 കൂടുതൽ', '#7ab8ff'), ('കവറിന് എത്ര രൂപ?', '#ffd23f')])
        def d(c):
            tags = 0
            if b['spk'] == 'J': tags = 1 if '110' in b['ml'] or 'നൂറ്റിപ്പത്ത്' in b['ml'] else 2
            if b['spk'] == 'M': tags = 2
            mk_world(c, t, b, lt_, tags)
            if name == 'mk_two' and b['spk'] == 'M': tagb(c, 380, 560, 'കുട 100, കവർ 10?', 1, '#ff8a7a', size=34)
        return d, cams[name]
    if name == 'a2': return (lambda c: a2_8(c, t, lt_, st)), None
    # R3 room
    if name.startswith('rm_') or name == 'q3':
        cams = {'rm_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'rm_pan': [(600, 640, 1.5), (1250, 600, 1.5)], 'rm_cake': [(850, 760, 2.3), (850, 760, 1.9)],
                'rm_photo': [(PH8[0], PH8[1] + 20, 2.8), (PH8[0], PH8[1] + 40, 2.2)], 'rm_kj': [face_cam(KUNJAMMA, 1350, 1062, 0.62, z=2.5), (1300, 760, 1.6)],
                'rm_meenu': [face_cam(MEENU, 420, 1070, 0.6, z=2.6), (520, 780, 1.7)], 'rm_two': [(900, 700, 1.2)]}
        if name == 'q3':
            return Q(lambda c: rm_world(c, t, b), [('കുഞ്ഞമ്മ 6 – ലീല പകുതി', '#ffffff'), ('ഇന്ന് കുഞ്ഞമ്മ 70', '#7ab8ff'), ('ലീലയ്ക്ക് ഇന്ന് എത്ര വയസ്സ്?', '#ffd23f')])
        def d(c):
            rm_world(c, t, b, lt_, glow=prog(lt_, 0.3, 0.6) if name == 'rm_photo' else 0.0)
            if name == 'rm_photo' and b['spk'] == 'KJ':
                tagb(c, PH8[0] - 40, PH8[1] + 160, '6', prog(lt_, 0.8, 0.3), '#ffd23f', size=30); tagb(c, PH8[0] + 50, PH8[1] + 160, '3', prog(lt_, 2.5, 0.3), '#7aff8a', size=30)
            if name == 'rm_two' and b['spk'] == 'M': tagb(c, 420, 560, '70 ÷ 2 = 35?', 1, '#ff8a7a', size=34)
        return d, cams[name]
    if name == 'a3': return (lambda c: a3_8(c, t, lt_, st)), None
    # R4 bakery
    if name.startswith('bk_') or name == 'q4':
        cams = {'bk_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'bk_pan': [(600, 640, 1.5), (1300, 640, 1.5)], 'bk_cake': [(1040, 700, 2.2), (1040, 700, 1.8)],
                'bk_am': [face_cam(AMMINI, 1500, 1150, 0.95, z=2.4), (1400, 600, 1.6)], 'bk_anu': [face_cam(ANU, 600, 1150, 0.92, z=2.4), (600, 600, 1.6)],
                'bk_meenu': [face_cam(MEENU, 260, 1150, 0.9, z=2.5), (400, 620, 1.7)], 'bk_two': [(700, 600, 1.3)]}
        if name == 'q4':
            return Q(lambda c: bk_world(c, t, b), [('3 നേർമുറിവുകൾ മാത്രം', '#ffffff'), ('കഷണങ്ങൾ അനക്കരുത്', '#7ab8ff'), ('8 തുല്യ കഷണങ്ങൾ എങ്ങനെ?', '#ffd23f')])
        def d(c):
            cuts = 2 if (name == 'bk_two' and b['spk'] == 'AN') else 0
            bk_world(c, t, b, lt_, cuts)
            if name == 'bk_cake' and b['spk'] == 'AM':
                tagb(c, 1040, 520, '3 മുറിവ് = 8 കഷണം', prog(lt_, 0.4, 0.3), '#ffd23f', size=30)
            if name == 'bk_two' and b['spk'] == 'AN': tagb(c, 1040, 520, '2 മുറിവ് = 4', 1, '#ffffff', size=32)
        return d, cams[name]
    if name == 'a4': return (lambda c: a4_8(c, t, lt_, st)), None
    # R5 church clock
    if name.startswith('ch_') or name == 'q5':
        cx, cy, r = CLOCK
        cams = {'ch_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'ch_pan': [(700, 700, 1.5), (1250, 600, 1.5)], 'ch_clock': [(cx, cy + 20, 3.0), (cx, cy + 40, 2.3)],
                'ch_thomas': [face_cam(THOMAS, 640, 1060, 0.62, z=2.5), (700, 760, 1.6)], 'ch_meenu': [face_cam(MEENU, 1300, 1066, 0.58, z=2.6), (1250, 780, 1.7)],
                'ch_two': [(960, 720, 1.15)]}
        if name == 'q5':
            return Q(lambda c: ch_world(c, t, b), [('12 മണിക്ക് സൂചികൾ ഒന്നിച്ച്', '#ffffff'), ('രാത്രി 12 വരെ (12 ഉൾപ്പെടെ)', '#7ab8ff'), ('എത്ര തവണ ഒന്നിക്കും?', '#ffd23f')])
        def d(c):
            ch_world(c, t, b, lt_)
            if name == 'ch_clock' and b['spk'] == 'T': tagb(c, cx, cy + 150, 'ഉച്ചയ്ക്ക് 12', prog(lt_, 0.4, 0.3), '#ffd23f', size=26)
            if name == 'ch_two' and b['spk'] == 'M': tagb(c, 1300, 560, '12 തവണ?', 1, '#ff8a7a', size=34)
        return d, cams[name]
    if name == 'a5': return (lambda c: a5_8(c, t, lt_, st)), None
    # R6 bridge
    if name.startswith('br_') or name == 'q6':
        cams = {'br_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'br_pan': [(1300, 760, 1.5), (700, 760, 1.5)], 'br_boat': [(1000, 860, 2.0), (960, 860, 1.7)],
                'br_cap': [(960, 880, 2.1), (1050, 900, 1.8)], 'br_kuttan': [(440, 820, 2.2)], 'br_far': [(960, 820, 1.1)], 'br_catch': [(1500, 860, 1.6), (1550, 860, 1.9)],
                'br_meenu': [face_cam(MEENU, 700, 1075, 0.62, z=2.5), (800, 760, 1.6)], 'br_two': [(960, 760, 1.2)]}
        if name in ('br_meenu', 'br_two'): return (lambda c: br_meenu_world(c, t, b, lt_)), cams[name]
        if name == 'q6':
            return Q(lambda c: br_world(c, t, b, boat_x=1500, cap_x=1780, hat=False, face=1, sign=True), [('10 മിനിറ്റ് കഴിഞ്ഞ് അറിഞ്ഞു', '#ffffff'), ('തൊപ്പി കിട്ടിയത്: പാലത്തിൽ നിന്ന് 1 km താഴെ', '#7ab8ff'), ('ഒഴുക്കിന്റെ വേഗം എത്ര?', '#ffd23f')])
        def d(c):
            if name in ('br_wide', 'br_pan', 'br_boat'):
                br_world(c, t, b, lt_, boat_x=lerp(1250, 900, clamp(lt_/max(1, dur))))
            elif name == 'br_cap':
                f = sprog(lt_, 0.3, 1.0)
                br_world(c, t, b, lt_, boat_x=lerp(960, 820, clamp(lt_/max(1, dur))), hat=False,
                         cap_x=lerp(960, 1080, clamp((lt_ - 1.3)/max(1, dur))) if lt_ > 1.3 else None)
                if lt_ <= 1.3:
                    fx, fy, _ = face_cam(KUTTAN, 960, WY - 20, 0.4)
                    cap_hat(c, lerp(fx, 990, f), lerp(fy - 62, WY + 30, f), 0.6, f*1.2)
                tagb(c, 960, 560, 'തൊപ്പി വീണു!', prog(lt_, 1.2, 0.3), '#ffd23f', size=30)
            elif name in ('br_kuttan', 'br_far'):
                br_world(c, t, b, lt_, boat_x=380, cap_x=1250, hat=False, expr='shock')
                if name == 'br_far': tagb(c, 380, 640, '10 മിനിറ്റ് കഴിഞ്ഞ്', prog(lt_, 0.3, 0.3), '#ffb070', size=34)
            else:   # br_catch
                f = sprog(lt_, 0.0, max(1.0, dur - 0.5))
                br_world(c, t, b, lt_, boat_x=lerp(1200, 1700, f), cap_x=1780, hat=False, face=1, sign=True, expr='smile')
        return d, cams[name]
    if name == 'a6': return (lambda c: a6_8(c, t, lt_, st)), None
    if name == 'score': return (lambda c: score_card(c, t, lt_)), None
    if name == 'sub': return (lambda c: sub_card(c, t, lt_)), None
    raise KeyError(name)
