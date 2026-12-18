# ====================================================================== Hard Malayalam Riddles #11 worlds, props, cards, shots (ALL on-screen text Malayalam)
from chars import ANU

def Q11(world, lines, lt_):
    return (lambda c: (world(c), dimq(c), q_overlay(c, lines, lt_))), [(960, 540, 1.0)]

def place11(ctx, lt_, x, y, s): tagb(ctx, x, y, s, prog(lt_, 0.4, 0.3), '#ffd23f', size=30)

def steam(ctx, x, y, t, s=1.0, n=3):
    for k in range(n):
        ph = (t*0.6 + k/n) % 1; yy = y - ph*160*s; a = math.sin(ph*math.pi)*0.5
        ctx.save(); ctx.translate(x + (k - 1)*36*s + 16*s*math.sin(t*2 + k), yy); ctx.scale(s, s)
        ctx.move_to(0, 0); ctx.curve_to(-18, -30, 18, -50, 0, -80); ctx.set_source_rgba(1, 1, 1, a); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke(); ctx.restore()

def uruli(ctx, x, y, s, t):
    """wide brass uruli with payasam + steam; y = base"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 8, 230, 26); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    ctx.move_to(-220, -120); ctx.curve_to(-210, 10, 210, 10, 220, -120); ctx.close_path()
    ctx.set_source(lin(ctx, -220, 0, 220, 0, [(0, '#8a5a10'), (0.35, '#f6d27a'), (0.6, '#d8a030'), (1, '#6a400a')])); ctx.fill()
    ellipse(ctx, 0, -120, 222, 40); ctx.set_source(lin(ctx, 0, -160, 0, -80, [(0, '#f8e08a'), (1, '#a87018')])); ctx.fill()
    ellipse(ctx, 0, -118, 196, 30); ctx.set_source(radh(-40, -125, 10, 200, [(0, '#f6e4c0'), (1, '#c89a5a')])); ctx.fill()
    for (dx, dy) in ((-60, -122), (30, -114), (90, -126), (-110, -112)):
        ellipse(ctx, dx, dy, 14, 6); ctx.set_source_rgba(*hexc('#8a4a1a')); ctx.fill()        # cashew + raisins
    for sd in (-1, 1):
        ctx.arc(sd*240, -110, 24, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#b07a20')); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()
    steam(ctx, x, y - 150*s, t, s*1.1)

def stove(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -260, -40, 520, 140, 12); ctx.set_source(lin(ctx, 0, -40, 0, 100, [(0, '#b4583a'), (1, '#6a2a1a')])); ctx.fill()
    for k in range(-3, 4): ctx.rectangle(k*74 - 30, -40, 4, 140); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
    rrect(ctx, -90, 10, 180, 80, 30); ctx.set_source_rgba(0.1, 0.03, 0.02, 1); ctx.fill()
    for k in range(5):
        fx = -60 + k*30; fh = 40 + 16*math.sin(t*9 + k*1.7)
        ctx.move_to(fx - 16, 86); ctx.curve_to(fx - 14, 86 - fh*0.6, fx, 86 - fh, fx + 2, 86 - fh); ctx.curve_to(fx + 4, 86 - fh*0.6, fx + 16, 70, fx + 16, 86); ctx.close_path()
        ctx.set_source(lin(ctx, 0, 86 - fh, 0, 86, [(0, '#ffe07a'), (1, '#ff5a1a')])); ctx.fill()
    ctx.restore()
    glow(ctx, x, y + 50*s, 140*s, (1, 0.6, 0.2), 0.35)

# ------------------------------------------------------------------ R1 kitchen birthday
def k1_world(ctx, t, b, lt_=0.0):
    rbgs.paint(ctx, 'kitchen')
    for k in range(9):    # birthday bunting
        x = 560 + k*100; y = 120 + 14*math.sin(k*0.9)
        ctx.move_to(x, y); ctx.line_to(x + 80, 120 + 14*math.sin(k*0.9 + 0.7)); ctx.line_to(x + 40, y + 56); ctx.close_path()
        ctx.set_source_rgba(*hexc(['#e84a4a', '#ffd23f', '#3fc76a', '#2a6ae8'][k % 4])); ctx.fill()
    board(ctx, 1000, 250, 560, 96, 'അനുവിന് പിറന്നാൾ ആശംസകൾ', bg='#b8205a', size=44)
    stove(ctx, 330, 900, 0.9, t); uruli(ctx, 330, 900, 0.85, t)
    P_(ctx, b, t, 'SW', SARASWATHI, 840, 1072, 0.70, 1, **({'arm_l': 'point', 'arm_r': 'hip'} if b['spk'] == 'SW' else {}))
    human(ctx, 1110, 1074, 0.50, ANU, dict(face=-1, expr='laugh' if b['spk'] == 'SW' else 'smile', arm_l='down', arm_r='wave' if b['spk'] == 'M' else 'down'), t)
    meenu(ctx, b, t, 1520, 1072, 0.70, -1, expr='smile')

def boxes_row(ctx, x0, y, n, w, col, lab, p, num=None):
    for k in range(n):
        q = clamp(p*n - k)
        if q <= 0: break
        ctx.save(); ctx.translate(x0 + k*(w + 10) + w/2, y); s = back(q); ctx.scale(s, s)
        rrect(ctx, -w/2, -50, w, 100, 12); ctx.set_source(lin(ctx, 0, -50, 0, 50, [(0, lt(col, 0.15)), (1, dk(col, 0.25))])); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(3); rrect(ctx, -w/2, -50, w, 100, 12); ctx.stroke()
        if num: text(ctx, num, 0, 16, 42, '#ffffff')
        ctx.restore()
    ftext(ctx, lab, x0 - 40, y + 20, 52, '#ffffff', align='r', alpha=clamp(p*4))

def a1_11(ctx, t, lt_, step):
    card(ctx, 'card')
    ftext(ctx, ['വർഷം = മാസം', 'പെട്ടി കണക്ക്', 'ഒരു പെട്ടി = ?'][step], W/2, 130, 66, '#ffd23f')
    if step == 0:
        tagb(ctx, W/2, 330, '1 വർഷം = 12 മാസം', prog(lt_, 0.5, 0.3), '#ffffff', size=60)
        tagb(ctx, W/2, 520, 'അമ്മൂമ്മയുടെ വർഷം = അനുവിന്റെ മാസം', prog(lt_, 2.0, 0.3), '#7ab8ff', size=54)
        tagb(ctx, W/2, 720, 'അമ്മൂമ്മ = അനു × 12', prog(lt_, 4.0, 0.3), '#ffd23f', size=72)
        return
    pa = 1 if step == 2 else prog(lt_, 0.6, 0.4); pg = 1 if step == 2 else prog(lt_, 2.4, 1.6)
    num = '6' if step == 2 and lt_ > 4.2 else None
    boxes_row(ctx, 560, 400, 1, 90, '#2a6ae8', 'അനു', pa, num)
    boxes_row(ctx, 560, 560, 12, 90, '#e8802a', 'അമ്മൂമ്മ', pg, num)
    p = 1 if step == 2 else prog(lt_, 4.8, 0.4)
    measure(ctx, 560, 560 + 12*100 - 10, 700, '13 പെട്ടി = 78 വർഷം', p, '#ffd23f')
    if step == 2:
        tagb(ctx, W/2, 830, '78 ÷ 13 = 6', prog(lt_, 1.2, 0.3), '#ffffff', size=64)
        green_box(ctx, W/2, 975, 'ഉത്തരം – അനു 6, അമ്മൂമ്മ 72', prog(lt_, 6.0, 0.35), 54)

# ------------------------------------------------------------------ R2 maths quiz
def desk(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -170, -150, 340, 40, 8); ctx.set_source(lin(ctx, 0, -150, 0, -110, [(0, '#c88a4a'), (1, '#7a4a1a')])); ctx.fill()
    for sd in (-1, 1): ctx.rectangle(sd*140 - 10, -112, 20, 112); ctx.set_source_rgba(*hexc('#5a3412')); ctx.fill()
    ctx.save(); ctx.translate(-20, -156); ctx.rotate(-0.08); rrect(ctx, -60, -10, 120, 16, 3); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill(); ctx.restore()
    ctx.restore()

def qboard(ctx, x, y, s, lt_=10.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sd in (-1, 1): ctx.move_to(sd*150, 0); ctx.line_to(sd*190, 330); ctx.set_source_rgba(*hexc('#6a4220')); ctx.set_line_width(16); ctx.stroke()
    rrect(ctx, -260, -330, 520, 330, 14); ctx.set_source_rgba(*hexc('#8a5a2a')); ctx.fill()
    rrect(ctx, -240, -310, 480, 290, 8); ctx.set_source(lin(ctx, 0, -310, 0, -20, [(0, '#2a5a3a'), (1, '#16382a')])); ctx.fill()
    text(ctx, '1 + 2 + 3 + ...', 0, -210, 54, '#f4f4e8')
    text(ctx, '+ 99 + 100', 0, -130, 54, '#f4f4e8')
    text(ctx, '= ?', 0, -50, 64, '#ffd23f')
    ctx.restore()

def qz_world(ctx, t, b, lt_=0.0):
    rbgs.paint(ctx, 'quiz')
    board(ctx, 960, 180, 470, 110, 'ഗണിത ക്വിസ്', bg='#c8302a', size=62)
    qboard(ctx, 1330, 1000, 1.0, lt_)
    for (x, spec, key) in ((360, FAIZAL, 'F'), (700, SAJEEV, 'SJ')):
        writing = key == 'SJ' and b['spk'] == 'N' and 'qz_sajeev' in b['shots']
        human(ctx, x, 1066, 0.62, spec, dict(face=1, expr='smug' if writing else 'think', arm_l='chin' if not writing else 'down', arm_r='write' if writing else 'down'), t)
        desk(ctx, x + 10, 1080, 0.9)
    P_(ctx, b, t, 'T', THOMAS, 1700, 1066, 0.66, -1, **PT(b, 'T'))
    if b['spk'] == 'M' or 'qz_two' in b['shots']: meenu(ctx, b, t, 1010, 1066, 0.62, -1, expr='smug')

def pair_arc(ctx, x0, x1, y, h, p, col):
    if p <= 0: return
    ctx.set_source_rgba(*hexc(col, p)); ctx.set_line_width(7)
    ctx.move_to(x0, y); ctx.curve_to(x0, y - h*p, x1, y - h*p, x1, y); ctx.stroke()

def a2_11(ctx, t, lt_, step):
    card(ctx, 'card')
    ftext(ctx, ['ജോഡിയാക്കാം', '50 ജോഡി', 'ഒറ്റ ഗുണനം'][step], W/2, 130, 66, '#ffd23f')
    nums = ['1', '2', '3', '...', '50', '51', '...', '98', '99', '100']
    xs = [210 + k*167 for k in range(10)]
    NY = 560
    for k, s_ in enumerate(nums):
        text(ctx, s_, xs[k], NY, 64, '#ffffff', alpha=prog(lt_, 0.2 + 0.08*k, 0.2) if step == 0 else 1)
    pairs = [(0, 9, '#ffd23f', 1.0, 300, '1 + 100 = 101'), (1, 8, '#7ab8ff', 3.0, 220, '2 + 99 = 101'), (2, 7, '#3fe08a', 5.0, 150, '3 + 98 = 101'), (4, 5, '#ff8a7a', 0.6, 70, '50 + 51 = 101')]
    for k, (i, j, col, at, h, lab) in enumerate(pairs):
        last = (i, j) == (4, 5)
        if last and step == 0: continue
        p = (prog(lt_, at, 0.5) if step == 0 else 1) if not last else (prog(lt_, at, 0.5) if step == 1 else 1)
        pair_arc(ctx, xs[i], xs[j], NY - 60, h, p, col)
        ftext(ctx, lab, W/2, 680 + k*64, 46, col, alpha=clamp(p*2 - 1))
    if step >= 1:
        tagb(ctx, W/2, 240, '100 സംഖ്യ = 50 ജോഡി', prog(lt_, 3.0, 0.3) if step == 1 else 1, '#ffffff', size=50)
    if step == 2:
        tagb(ctx, 1500, 930, '50 × 101 = 5050', prog(lt_, 0.4, 0.3), '#ffd23f', size=56)
        green_box(ctx, 480, 930, 'ഉത്തരം – 5050', prog(lt_, 2.6, 0.35), 50)

# ------------------------------------------------------------------ R3 Munnar auto, average speed
def signpost(ctx, x, y, s, lines):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-8, -300, 16, 300); ctx.set_source_rgba(*hexc('#d8d8d0')); ctx.fill()
    rrect(ctx, -170, -400, 340, 140, 14); ctx.set_source_rgba(*hexc('#1a6a3a')); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(5); rrect(ctx, -160, -390, 320, 120, 10); ctx.stroke()
    for k, s_ in enumerate(lines): ftext(ctx, s_, 0, -348 + k*56, 40, '#ffffff', outline_=False, maxw=300)
    ctx.restore()

def au_world(ctx, t, b, lt_=0.0, ax=1180, move=0, face=1, people=True):
    rbgs.paint(ctx, 'race10')
    signpost(ctx, 1720, 900, 0.9, ['ടോപ് സ്റ്റേഷൻ', '60 km'])
    if move:
        for k in range(10):
            x = ((k*260 + t*520*move) % 2600) - 260; rrect(ctx, x, 930, 130, 12, 5); ctx.set_source_rgba(1, 1, 1, 0.75); ctx.fill()
    else:
        for k in range(8): rrect(ctx, k*260, 930, 130, 12, 5); ctx.set_source_rgba(1, 1, 1, 0.75); ctx.fill()
    ctx.save()
    if face == -1: ctx.translate(2*ax, 0); ctx.scale(-1, 1)
    auto(ctx, ax, 1010 - (4*abs(math.sin(t*14)) if move else 0), 0.9, t, roll=t*8*abs(move))
    ctx.restore()
    if people:
        P_(ctx, b, t, 'S', SHIBU, 640, 1066, 0.62, 1, **PT(b, 'S'))
        if b['spk'] == 'M' or 'au_two' in b['shots']: meenu(ctx, b, t, 330, 1070, 0.6, 1, expr='smug')

def a3_11(ctx, t, lt_, step):
    card(ctx, 'card')
    ftext(ctx, ['ഓരോ വഴിക്കും എടുത്ത സമയം', 'ആകെ ദൂരം, ആകെ സമയം', 'ശരാശരി = ദൂരം ÷ സമയം'][step], W/2, 130, 62, '#ffd23f')
    p0 = 1 if step else prog(lt_, 0.4, 0.4); p1 = 1 if step else prog(lt_, 5.5, 0.4)
    # outward: 2 hours, return: 1 hour (bar length = time)
    ftext(ctx, 'പോകാൻ', 330, 350, 50, '#ffffff', align='r', alpha=p0)
    rrect(ctx, 380, 300, 1200*p0, 80, 14); ctx.set_source(lin(ctx, 380, 0, 1580, 0, [(0, '#e8802a'), (1, '#ffb05a')])); ctx.fill()
    if p0 > 0.9: text(ctx, '60 km ÷ 30 = 2 മണിക്കൂർ', 980, 356, 44, '#1a1a1a')
    ftext(ctx, 'തിരിച്ച്', 330, 530, 50, '#ffffff', align='r', alpha=p1)
    rrect(ctx, 380, 480, 600*p1, 80, 14); ctx.set_source(lin(ctx, 380, 0, 980, 0, [(0, '#2a6ae8'), (1, '#5ac8ff')])); ctx.fill()
    if p1 > 0.9: text(ctx, '60 ÷ 60 = 1 മണിക്കൂർ', 680, 536, 40, '#ffffff')
    if step >= 1:
        q = 1 if step == 2 else prog(lt_, 0.6, 0.4)
        measure(ctx, 380, 1580, 650, 'ആകെ: 120 km, 3 മണിക്കൂർ', q, '#ffd23f')
    if step == 2:
        tagb(ctx, W/2, 800, '120 ÷ 3 = 40', prog(lt_, 0.4, 0.3), '#ffffff', size=64)
        tagb(ctx, 1560, 800, '45', prog(lt_, 1.4, 0.3), '#ff8a7a', size=60); xmark(ctx, 1640, 760, 34, prog(lt_, 1.7, 0.3))
        green_box(ctx, W/2, 960, 'ഉത്തരം – 40 km/h', prog(lt_, 4.0, 0.35), 58)

# ------------------------------------------------------------------ R4 reading room, page-number stamps
def obook(ctx, x, y, s, n_left='?', n_right='?'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 30, 330, 30); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    for sd in (-1, 1):
        ctx.move_to(0, 10); ctx.curve_to(sd*100, -20, sd*220, -10, sd*300, 0); ctx.line_to(sd*300, -200); ctx.curve_to(sd*220, -215, sd*100, -225, 0, -190); ctx.close_path()
        ctx.set_source(lin(ctx, 0, 0, sd*300, 0, [(0, '#e8dcc0'), (1, '#fff8e8')])); ctx.fill()
        for k in range(6):
            yy = -165 + k*26; ctx.move_to(sd*40, yy); ctx.line_to(sd*260, yy + 6); ctx.set_source_rgba(0.3, 0.25, 0.2, 0.35); ctx.set_line_width(5); ctx.stroke()
        rrect(ctx, sd*170 - 36, -28, 72, 34, 6); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
        text(ctx, n_left if sd < 0 else n_right, sd*170, -2, 28, '#8a2a1a')
    ctx.move_to(0, 10); ctx.line_to(0, -190); ctx.set_source_rgba(0.5, 0.4, 0.3, 0.6); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()

def rstamp(ctx, x, y, s, lift=0.0):
    ctx.save(); ctx.translate(x, y - lift*60*s); ctx.scale(s, s)
    rrect(ctx, -50, -20, 100, 30, 6); ctx.set_source_rgba(*hexc('#2a2a3a')); ctx.fill()
    rrect(ctx, -46, 6, 92, 10, 3); ctx.set_source_rgba(*hexc('#6a1a8a')); ctx.fill()
    ctx.rectangle(-12, -90, 24, 72); ctx.set_source(lin(ctx, -12, 0, 12, 0, [(0, '#8a5a2a'), (1, '#c88a4a')])); ctx.fill()
    ctx.arc(0, -100, 30, 0, 2*math.pi); ctx.set_source(radh(-8, -110, 4, 30, [(0, '#e0a060'), (1, '#7a4a1a')])); ctx.fill()
    ctx.restore()

def lb_world(ctx, t, b, lt_=0.0):
    rbgs.paint(ctx, 'lib10')
    P_(ctx, b, t, 'KP', KUNJAPPAN, 1380, 1180, 0.88, -1, **PT(b, 'KP'))
    if b['spk'] == 'M' or 'lb_two' in b['shots']: meenu(ctx, b, t, 530, 1180, 0.88, 1, expr='smug')
    else: human(ctx, 530, 1180, 0.88, BABU, dict(face=1, expr='neutral', arm_l='chin', arm_r='down'), t)
    poly(ctx, [(560, 770), (1360, 770), (1520, 1012), (400, 1012)]); ctx.set_source(lin(ctx, 0, 770, 0, 1012, [(0, '#7a4a20'), (1, '#b07a40')])); ctx.fill()
    ctx.rectangle(400, 1012, 1120, 68); ctx.set_source(lin(ctx, 0, 1012, 0, 1080, [(0, '#6a3e18'), (1, '#3a200a')])); ctx.fill()
    stamped = b['spk'] == 'KP' and b['shots'][0] == 'lb_stamp'
    obook(ctx, 900, 950, 1.0, '10' if stamped else '?', '11' if stamped else '?')
    lift = abs(math.sin(t*3.2)) if b['spk'] == 'KP' else 0.6
    rstamp(ctx, 1240, 930, 1.0, lift)
    ellipse(ctx, 1240, 960, 70, 22); ctx.set_source_rgba(*hexc('#3a1a4a')); ctx.fill()   # ink pad

def a4_11(ctx, t, lt_, step):
    card(ctx, 'card')
    ftext(ctx, 'പേജ് നമ്പറിലെ അക്കങ്ങൾ', W/2, 130, 64, '#ffd23f')
    rows = [('1 – 9', '9 പേജ് × 1', '9', '#7ab8ff'), ('10 – 99', '90 പേജ് × 2', '180', '#3fe08a'), ('100 – 300', '201 പേജ് × 3', '603', '#ffb05a')]
    for k, (a_, b_, c_, col) in enumerate(rows):
        if k > step: break
        p = prog(lt_, 0.4, 0.35) if k == step else 1
        y = 330 + k*170
        rrect(ctx, 220, y - 65, 1480, 130, 20); ctx.set_source_rgba(1, 1, 1, 0.08*p); ctx.fill()
        ftext(ctx, a_, 420, y + 22, 60, col, alpha=p)
        ftext(ctx, b_, 940, y + 22, 56, '#ffffff', alpha=p)
        q = prog(lt_, 2.2, 0.3) if k == step else 1
        ftext(ctx, '= ' + c_, 1480, y + 22, 64, '#ffd23f', alpha=q)
    if step == 2:
        tagb(ctx, W/2, 860, '9 + 180 + 603 = 792', prog(lt_, 6.0, 0.3), '#ffffff', size=60)
        green_box(ctx, W/2, 990, 'ഉത്തരം – 792 തവണ', prog(lt_, 7.5, 0.35), 54)

# ------------------------------------------------------------------ R5 railway lunch, shared chapatis
def chapati(ctx, x, y, r, cut=0, hl=()):
    ellipse(ctx, x, y, r, r*0.42); ctx.set_source(radh(x - r*0.3, y - r*0.15, r*0.1, r, [(0, '#f8e0a0'), (1, '#c88a3a')])); ctx.fill()
    rnd = random.Random(int(x*7 + y))
    for k in range(7):
        ellipse(ctx, x + rnd.uniform(-0.6, 0.6)*r, y + rnd.uniform(-0.25, 0.25)*r, r*0.09, r*0.04); ctx.set_source_rgba(0.45, 0.25, 0.08, 0.6); ctx.fill()

def leaf_pack(ctx, x, y, s, n):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-200, 20); ctx.curve_to(-180, -40, 180, -40, 200, 20); ctx.curve_to(150, 60, -150, 60, -200, 20); ctx.close_path()
    ctx.set_source(lin(ctx, 0, -40, 0, 60, [(0, '#5ac85a'), (1, '#1e7a2a')])); ctx.fill()
    ctx.move_to(-190, 18); ctx.line_to(190, 18); ctx.set_source_rgba(0.8, 1, 0.7, 0.6); ctx.set_line_width(3); ctx.stroke()
    for k in range(n): chapati(ctx, 0, 6 - k*16, 120)
    ctx.restore()

def note80(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for k, (dx, val, col) in enumerate(((-30, '50', '#c8a0e0'), (0, '20', '#f0a070'), (30, '10', '#e0b870'))):
        ctx.save(); ctx.translate(dx, -k*14); ctx.rotate(-0.1 + 0.1*k)
        rrect(ctx, -150, -70, 300, 140, 10); ctx.set_source_rgba(*hexc(col)); ctx.fill()
        ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(4); rrect(ctx, -140, -60, 280, 120, 8); ctx.stroke()
        text(ctx, '₹' + val, 60, 20, 56, '#3a2a1a'); ctx.arc(-70, 0, 36, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill(); ctx.restore()
    ctx.restore()

def rl_world(ctx, t, b, lt_=0.0, jose=True):
    rbgs.paint(ctx, 'rail')
    board(ctx, 148, 620, 250, 70, 'ഷൊർണൂർ', bg='#f0d020', fg='#1a1a1a', size=40)
    board(ctx, 1788, 620, 250, 70, 'പട്ടാമ്പി', bg='#f0d020', fg='#1a1a1a', size=40)
    # rail-side stone slab as the lunch table
    rrect(ctx, 700, 960, 560, 70, 16); ctx.set_source(lin(ctx, 0, 960, 0, 1030, [(0, '#b8b0a0'), (1, '#6a645a')])); ctx.fill()
    leaf_pack(ctx, 840, 968, 0.62, 5); leaf_pack(ctx, 1120, 968, 0.62, 3)
    P_(ctx, b, t, 'R', RAJU, 560, 1074, 0.66, 1, **PT(b, 'R'))
    P_(ctx, b, t, 'K', KUTTAN, 1400, 1074, 0.66, -1, **PT(b, 'K'))
    if jose and (b['shots'][0] != 'rl_wide' or not b.get('badge')):
        P_(ctx, b, t, 'J', JOSE, 1720, 1074, 0.66, -1, **({'arm_l': 'point', 'arm_r': 'hip'} if b['spk'] == 'J' else {}))
    for (x, n) in ((840, '5'), (1120, '3')):
        if 'rl_food' in b['shots']: marker(ctx, x, 880, n, prog(lt_, 0.4, 0.3))

def piece_grid(ctx, x0, y, n, give, col, p, gp):
    for k in range(n):
        q = clamp(p*n - k)
        if q <= 0: break
        x = x0 + k*76; given = k >= n - give
        ctx.save(); ctx.translate(x, y + 20 - (34*gp if given else 0)); ctx.scale(back(q), back(q))
        ctx.move_to(0, 0); ctx.arc(0, 0, 44, -math.pi*5/6, -math.pi/6); ctx.close_path()
        c = col if not (given and gp > 0) else '#ffd23f'
        ctx.set_source(radh(0, -10, 2, 30, [(0, '#f8e0a0'), (1, c)])); ctx.fill(); ctx.restore()

def a5_11(ctx, t, lt_, step):
    card(ctx, 'card')
    ftext(ctx, ['ഓരോ ചപ്പാത്തിയും 3 കഷണം', 'ജോസിന് ആര് എത്ര കൊടുത്തു?', 'കഷണത്തിന് ₹10'][step], W/2, 130, 62, '#ffd23f')
    if step == 0:
        for k in range(8):
            x = 330 + k*180; chapati(ctx, x, 380, 70*back(prog(lt_, 0.2 + 0.1*k, 0.3)) + 0.01)
            p = prog(lt_, 1.6 + 0.1*k, 0.3)
            if p > 0:
                for a in (-math.pi/2, math.pi/6, 5*math.pi/6):
                    ctx.move_to(x, 380); ctx.line_to(x + 70*math.cos(a), 380 + 30*math.sin(a)); ctx.set_source_rgba(0.3, 0.15, 0.05, p); ctx.set_line_width(4); ctx.stroke()
        tagb(ctx, W/2, 600, '8 × 3 = 24 കഷണം', prog(lt_, 3.0, 0.3), '#ffffff', size=60)
        tagb(ctx, W/2, 780, '24 ÷ 3 = 8 കഷണം വീതം', prog(lt_, 5.5, 0.3), '#7ab8ff', size=60)
        return
    gp = 1 if step == 2 else prog(lt_, 2.4, 0.4)
    gq = 1 if step == 2 else prog(lt_, 7.0, 0.4)
    ftext(ctx, 'രാജു', 300, 360, 56, '#ffffff', align='r')
    piece_grid(ctx, 360, 340, 15, 7, '#c88a3a', 1 if step == 2 else prog(lt_, 0.3, 1.2), gp)
    tagb(ctx, 1640, 250, 'കൊടുത്തത് 7', gp, '#ffd23f', size=40)
    ftext(ctx, 'കുട്ടൻ', 300, 580, 56, '#ffffff', align='r', alpha=1 if step == 2 else prog(lt_, 4.5, 0.3))
    piece_grid(ctx, 360, 560, 9, 1, '#c88a3a', 1 if step == 2 else prog(lt_, 4.5, 0.8), gq)
    tagb(ctx, 1640, 470, 'കൊടുത്തത് 1', gq, '#ffd23f', size=40)
    if step == 2:
        tagb(ctx, W/2, 720, '₹80 ÷ 8 = ₹10', prog(lt_, 0.4, 0.3), '#ffffff', size=58)
        tagb(ctx, 640, 840, 'രാജു: 7 × 10 = ₹70', prog(lt_, 2.4, 0.3), '#3fe08a', size=50)
        tagb(ctx, 1300, 840, 'കുട്ടൻ: 1 × 10 = ₹10', prog(lt_, 3.2, 0.3), '#3fe08a', size=50)
        green_box(ctx, W/2, 980, 'ഉത്തരം – രാജു ₹70, കുട്ടൻ ₹10', prog(lt_, 5.0, 0.35), 50)

# ------------------------------------------------------------------ R6 census at Babu's house
def veena(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.25)
    ctx.arc(-260, 0, 110, 0, 2*math.pi); ctx.set_source(radh(-290, -30, 10, 110, [(0, '#d88a3a'), (1, '#6a3010')])); ctx.fill()
    ctx.arc(-260, 0, 60, 0, 2*math.pi); ctx.set_source_rgba(0.95, 0.85, 0.5, 0.6); ctx.set_line_width(6); ctx.stroke()
    rrect(ctx, -170, -40, 500, 80, 30); ctx.set_source(lin(ctx, 0, -40, 0, 40, [(0, '#b0602a'), (1, '#5a2a0a')])); ctx.fill()
    ctx.arc(240, 70, 60, 0, 2*math.pi); ctx.set_source(radh(220, 50, 6, 60, [(0, '#e09a4a'), (1, '#6a3010')])); ctx.fill()
    ctx.move_to(330, 0); ctx.curve_to(400, -10, 420, -80, 380, -110); ctx.set_source_rgba(*hexc('#5a2a0a')); ctx.set_line_width(26); ctx.stroke()
    for k in range(4): ctx.move_to(-360, -12 + k*8); ctx.line_to(340, -12 + k*8); ctx.set_source_rgba(0.95, 0.9, 0.7, 0.9); ctx.set_line_width(2); ctx.stroke()
    for k in range(10): ctx.rectangle(-130 + k*42, -44, 6, 10); ctx.set_source_rgba(*hexc('#f6d27a')); ctx.fill()
    ctx.restore()

def plate(ctx, x, y, s, q=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -70, -50, 140, 100, 12); ctx.set_source_rgba(*hexc('#1a3a8a')); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(5); rrect(ctx, -60, -40, 120, 80, 8); ctx.stroke()
    text(ctx, '?' if q else '', 0, 26, 70, '#ffd23f'); ctx.restore()

def wl_world(ctx, t, b, lt_=0.0):
    rbgs.paint(ctx, 'well')
    plate(ctx, 1290, 600, 0.9)
    P_(ctx, b, t, 'V', VINOD, 880, 1070, 0.66, 1, **({'arm_l': 'chin', 'arm_r': 'down', 'expr': 'think'} if ('wl_plate' in b['shots'] and b['spk'] == 'N') else PT(b, 'V')))
    rrect(ctx, 930, 800, 60, 80, 6); ctx.set_source_rgba(*hexc('#c8a070')); ctx.fill(); ctx.rectangle(940, 812, 40, 4); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()   # clipboard
    P_(ctx, b, t, 'B', BABU, 1240, 1070, 0.66, -1, **({'arm_l': 'point', 'arm_r': 'hip'} if b['spk'] == 'B' else {}))
    for k, (x, s) in enumerate(((1480, 0.42), (1580, 0.46), (1700, 0.56))):
        human(ctx, x, 1060, s, ANU, dict(face=-1, expr='smile', arm_l='down', arm_r='down'), t + k)

def a6_11(ctx, t, lt_, step):
    card(ctx, 'card')
    ftext(ctx, ['ഗുണിച്ചാൽ 36: എല്ലാ സാധ്യതകളും', 'ഒരേ തുക രണ്ടു തവണ!', 'മൂത്ത മകൾ ഒരാൾ മാത്രം'][step], W/2, 120, 60, '#ffd23f')
    TR = [(1, 1, 36), (1, 2, 18), (1, 3, 12), (1, 4, 9), (1, 6, 6), (2, 2, 9), (2, 3, 6), (3, 3, 4)]
    for k, tr in enumerate(TR):
        col_, row = k // 4, k % 4
        x = 560 + col_*800; y = 280 + row*150
        p = prog(lt_, 0.3 + 0.35*k, 0.3) if step == 0 else 1
        hit = sum(tr) == 13 and step >= 1
        hp = (prog(lt_, 4.0, 0.3) if step == 1 else 1) if hit else 0
        if hp > 0:
            rrect(ctx, x - 330, y - 60, 660, 110, 18); ctx.set_source_rgba(1, 0.82, 0.2, 0.22*hp); ctx.fill()
            ctx.set_source_rgba(1, 0.82, 0.2, hp); ctx.set_line_width(5); rrect(ctx, x - 330, y - 60, 660, 110, 18); ctx.stroke()
        ftext(ctx, f'{tr[0]} × {tr[1]} × {tr[2]}', x - 90, y + 20, 56, '#ffffff', alpha=p)
        ftext(ctx, f'തുക {sum(tr)}', x + 200, y + 20, 52, '#ffd23f' if hit else '#7ab8ff', alpha=p)
        if step == 2 and tr == (1, 6, 6): xmark(ctx, x - 360, y - 5, 34, prog(lt_, 1.5, 0.3))
        if step == 2 and tr == (2, 2, 9): checkm(ctx, x - 360, y - 5, 34, prog(lt_, 6.5, 0.3))
    if step == 2:
        tagb(ctx, 560, 900, '6, 6: രണ്ടു പേരും മൂത്തവർ', prog(lt_, 2.0, 0.3), '#ff8a7a', size=42)
        green_box(ctx, 1300, 900, 'ഉത്തരം – 2, 2, 9', prog(lt_, 7.5, 0.35), 54)

# ------------------------------------------------------------------ title (#11) + wrong cards
def title_card(ctx, t, lt_):
    rbgs.paint(ctx, 'studio'); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.55); ctx.paint()
    human(ctx, 380, 1080, 0.85, ARJUN, dict(face=1, arm_l='chin', expr='smug'), t)
    human(ctx, 1560, 1080, 0.85, MEENU, dict(face=-1, arm_l='chips', arm_r='eat', expr='smile'), t)
    s = 1 + 0.03*sprog(lt_, 0, 4)
    ctx.save(); ctx.translate(W/2, 380); ctx.scale(s, s)
    ftext(ctx, 'കടുകട്ടി കടങ്കഥകൾ', 0, 0, 120, '#ffffff', alpha=prog(lt_, 0.1, 0.3), maxw=1100)
    ftext(ctx, '#11', 0, 190, 170, '#ffd23f', alpha=prog(lt_, 0.4, 0.3)); ctx.restore()
    tagb(ctx, W/2, 780, '6% പേർക്ക് മാത്രം', prog(lt_, 1.0, 0.4), '#1a1a1a', bg='#ffd23f', size=58)

WRONG = {
 'wrong1': wrong_lines([('"78 ÷ 12"', '#ffffff', 0.4), ('അനു 1 പങ്ക്, അമ്മൂമ്മ 12 പങ്ക്', '#ff8a7a', 2.6), ('ആകെ 13 പങ്ക്: 78 ÷ 13 = 6', '#3fe08a', 5.0)], 1300),
 'wrong2': wrong_lines([('"1 + 2 + 3 + 4 + ..."', '#ffffff', 0.4), ('സമയം പോകും, തെറ്റാനും എളുപ്പം', '#ff8a7a', 1.6), ('50 ജോഡി × 101 = 5050', '#3fe08a', 3.0)], 1420),
 'wrong3': wrong_lines([('"(30 + 60) ÷ 2 = 45"', '#ffffff', 0.4), ('പതുക്കെ പോയ സമയം കൂടുതൽ', '#ff8a7a', 2.6), ('120 km ÷ 3 മണിക്കൂർ = 40', '#3fe08a', 4.8)], 1420),
 'wrong4': wrong_lines([('"100 മുതൽ 300 വരെ 200 പേജ്"', '#ffffff', 0.4), ('300-ഉം കൂട്ടണം', '#ff8a7a', 3.0), ('201 പേജ് × 3 = 603', '#3fe08a', 5.6)], 1480),
 'wrong5': wrong_lines([('"5 : 3 = ₹50, ₹30"', '#ffffff', 0.4), ('ഓരോരുത്തരും 8 കഷണം കഴിച്ചു', '#ff8a7a', 2.6), ('ജോസിന് കൊടുത്തത്: 7, 1', '#3fe08a', 5.0)], 1420),
 'wrong6': wrong_lines([('"വീട്ടുനമ്പർ അറിയില്ലല്ലോ"', '#ffffff', 0.4), ('വിനോദിന്റെ സംശയം = സൂചന', '#ff8a7a', 2.8), ('തുക 13: 2, 2, 9', '#3fe08a', 5.2)], 1460),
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
    # R1
    if name.startswith('k1_') or name == 'q1':
        if name == 'q1': return Q11(lambda c: k1_world(c, t, b), [('അമ്മൂമ്മയുടെ വർഷം = അനുവിന്റെ മാസം', '#ffffff'), ('രണ്ടും കൂട്ടിയാൽ 78', '#7ab8ff'), ('രണ്ടുപേർക്കും എത്ര വയസ്സ്?', '#ffd23f')], lt_)
        cams = {'k1_wide': [(960, 540, 1.0), (960, 580, 1.12)], 'k1_pan': [(600, 620, 1.4), (1300, 640, 1.4)], 'k1_pot': [(330, 800, 2.3), (340, 780, 1.9)],
                'k1_meenu': [face_cam(MEENU, 1520, 1072, 0.70, z=2.5), (1420, 740, 1.6)], 'k1_amma': [face_cam(SARASWATHI, 840, 1072, 0.70, z=2.5), (900, 740, 1.6)],
                'k1_anu': [face_cam(ANU, 1110, 1074, 0.50, z=2.8), (1080, 820, 1.8)], 'k1_two': [(1100, 700, 1.35)]}
        def d(c):
            k1_world(c, t, b, lt_)
            if name == 'k1_pan' and b.get('badge'): place11(c, lt_, 960, 380, 'ആലപ്പുഴ')
            if name == 'k1_anu': tagb(c, 1110, 560, 'അനു', prog(lt_, 0.3, 0.3), '#ffd23f', size=34)
        return d, cams[name]
    if name == 'a1': return (lambda c: a1_11(c, t, lt_, st)), None
    # R2
    if name.startswith('qz_') or name == 'q2':
        if name == 'q2': return Q11(lambda c: qz_world(c, t, b), [('1 + 2 + 3 + ... + 100', '#ffffff'), ('കാൽക്കുലേറ്റർ ഇല്ല, 1 മിനിറ്റ്', '#7ab8ff'), ('ആകെ എത്ര?', '#ffd23f')], lt_)
        cams = {'qz_wide': [(960, 540, 1.0), (960, 580, 1.12)], 'qz_pan': [(600, 620, 1.4), (1400, 640, 1.4)], 'qz_thomas': [face_cam(THOMAS, 1700, 1066, 0.66, z=2.5), (1560, 720, 1.6)],
                'qz_board': [(1330, 840, 2.2), (1330, 820, 1.8)], 'qz_kids': [(540, 820, 1.7)], 'qz_sajeev': [face_cam(SAJEEV, 700, 1066, 0.62, z=2.6), (700, 860, 1.9)],
                'qz_meenu': [face_cam(MEENU, 1010, 1066, 0.62, z=2.6), (1010, 760, 1.7)], 'qz_two': [(900, 700, 1.3)]}
        def d(c):
            qz_world(c, t, b, lt_)
            if name == 'qz_pan' and b.get('badge'): place11(c, lt_, 960, 380, 'കോഴിക്കോട്')
            if name == 'qz_sajeev': tagb(c, 700, 560, '10 സെക്കൻഡ്!', prog(lt_, 0.4, 0.3), '#ffd23f', size=36)
        return d, cams[name]
    if name == 'a2': return (lambda c: a2_11(c, t, lt_, st)), None
    # R3
    if name.startswith('au_') or name == 'q3':
        if name == 'q3': return Q11(lambda c: au_world(c, t, b), [('പോകാൻ 60 km: 30 km/h', '#ffffff'), ('തിരിച്ച് 60 km: 60 km/h', '#7ab8ff'), ('ശരാശരി വേഗം എത്ര?', '#ffd23f')], lt_)
        cams = {'au_wide': [(960, 540, 1.0), (960, 580, 1.12)], 'au_pan': [(700, 640, 1.4), (1400, 640, 1.4)], 'au_auto': [(1180, 820, 1.9), (1160, 800, 1.6)],
                'au_drive': [(960, 640, 1.2)], 'au_speed': [(1100, 700, 1.5)], 'au_back': [(960, 640, 1.2)], 'au_speed2': [(900, 700, 1.5)],
                'au_shibu': [face_cam(SHIBU, 640, 1066, 0.62, z=2.6), (640, 760, 1.7)], 'au_two': [(700, 720, 1.4)]}
        def d(c):
            if name in ('au_drive', 'au_speed'):
                au_world(c, t, b, lt_, ax=1100, move=1, face=-1, people=False)
                tagb(c, 1100, 520, 'കയറ്റം: 30 km/h', prog(lt_, 0.3, 0.3), '#ffd23f', size=44)
            elif name in ('au_back', 'au_speed2'):
                au_world(c, t, b, lt_, ax=900, move=-1, face=1, people=False)
                tagb(c, 900, 520, 'ഇറക്കം: 60 km/h', prog(lt_, 0.3, 0.3), '#7ab8ff', size=44)
            else:
                au_world(c, t, b, lt_)
                if name == 'au_pan' and b.get('badge'): place11(c, lt_, 960, 420, 'മൂന്നാർ')
                if name == 'au_two': tagb(c, 640, 470, '(30 + 60) ÷ 2 = 45?', prog(lt_, 0.3, 0.3), '#ffffff', size=36)
        return d, cams[name]
    if name == 'a3': return (lambda c: a3_11(c, t, lt_, st)), None
    # R4
    if name.startswith('lb_') or name == 'q4':
        if name == 'q4': return Q11(lambda c: lb_world(c, t, b), [('പേജ് 1 മുതൽ 300 വരെ', '#ffffff'), ('ഒരു അക്കത്തിന് ഒരു സീൽ', '#7ab8ff'), ('ആകെ എത്ര തവണ?', '#ffd23f')], lt_)
        cams = {'lb_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'lb_pan': [(560, 500, 1.4), (1360, 600, 1.4)], 'lb_book': [(960, 880, 2.1), (980, 860, 1.7)],
                'lb_stamp': [(1080, 860, 2.0), (1060, 870, 1.7)], 'lb_kunj': [face_cam(KUNJAPPAN, 1380, 1180, 0.88, z=2.2), (1260, 700, 1.5)],
                'lb_meenu': [face_cam(MEENU, 530, 1180, 0.88, z=2.2), (660, 720, 1.5)], 'lb_two': [(960, 680, 1.25)]}
        def d(c):
            lb_world(c, t, b, lt_)
            if name == 'lb_pan' and b.get('badge'): place11(c, lt_, 960, 300, 'പാലക്കാട്')
            if name == 'lb_book': tagb(c, 960, 640, '300 പേജ്', prog(lt_, 0.4, 0.3), '#ffd23f', size=36)
        return d, cams[name]
    if name == 'a4': return (lambda c: a4_11(c, t, lt_, st)), None
    # R5
    if name.startswith('rl_') or name == 'q5':
        if name == 'q5': return Q11(lambda c: rl_world(c, t, b), [('രാജു 5, കുട്ടൻ 3 ചപ്പാത്തി', '#ffffff'), ('മൂന്നുപേരും ഒരുപോലെ കഴിച്ചു', '#7ab8ff'), ('₹80 എങ്ങനെ പങ്കിടും?', '#ffd23f')], lt_)
        cams = {'rl_wide': [(960, 540, 1.0), (960, 580, 1.12)], 'rl_pan': [(500, 600, 1.4), (1400, 640, 1.4)], 'rl_two': [(980, 760, 1.4)], 'rl_food': [(980, 920, 2.4), (980, 900, 2.0)],
                'rl_raju': [face_cam(RAJU, 560, 1074, 0.66, z=2.5), (600, 760, 1.7)], 'rl_jose': [face_cam(JOSE, 1720, 1074, 0.66, z=2.5), (1600, 760, 1.6)],
                'rl_three': [(1140, 720, 1.25)], 'rl_money': [(1600, 700, 1.6)], 'rl_kuttan': [face_cam(KUTTAN, 1400, 1074, 0.66, z=2.5), (1360, 760, 1.6)]}
        def d(c):
            rl_world(c, t, b, lt_)
            if name == 'rl_pan' and b.get('badge'): place11(c, lt_, 960, 300, 'ഷൊർണൂർ')
            if name == 'rl_money': note80(c, 1560, 640, 0.7*back(prog(lt_, 0.2, 0.4)) + 0.01, -0.1)
            if name == 'rl_kuttan': tagb(c, 1400, 470, '₹50 + ₹30?', prog(lt_, 0.4, 0.3), '#ffffff', size=38)
        return d, cams[name]
    if name == 'a5': return (lambda c: a5_11(c, t, lt_, st)), None
    # R6
    if name.startswith('wl_') or name == 'q6':
        if name == 'q6': return Q11(lambda c: wl_world(c, t, b), [('ഗുണിച്ചാൽ 36, കൂട്ടിയാൽ വീട്ടുനമ്പർ', '#ffffff'), ('എന്നിട്ടും സംശയം; മൂത്ത മകൾ വീണ വായിക്കും', '#7ab8ff'), ('മൂന്നു പേരുടെയും പ്രായം?', '#ffd23f')], lt_)
        cams = {'wl_wide': [(960, 540, 1.0), (960, 580, 1.12)], 'wl_pan': [(700, 600, 1.4), (1450, 620, 1.4)], 'wl_house': [(1500, 560, 1.7), (1480, 600, 1.4)],
                'wl_vinod': [face_cam(VINOD, 880, 1070, 0.66, z=2.5), (900, 740, 1.6)], 'wl_babu': [face_cam(BABU, 1240, 1070, 0.66, z=2.5), (1240, 740, 1.6)],
                'wl_two': [(1060, 720, 1.35)], 'wl_plate': [(1290, 600, 2.6), (1150, 640, 1.6)], 'wl_veena': None}
        if name == 'wl_veena':
            def dv(c):
                wl_world(c, t, b, lt_); c.set_source_rgba(0.02, 0.02, 0.08, 0.6); c.paint()
                veena(c, 960, 600, 1.1*back(prog(lt_, 0.2, 0.4)) + 0.01)
                tagb(c, W/2, 900, 'മൂത്ത മകൾ', prog(lt_, 0.8, 0.3), '#ffd23f', size=54)
            return dv, None
        def d(c):
            wl_world(c, t, b, lt_)
            if name == 'wl_pan' and b.get('badge'): place11(c, lt_, 960, 300, 'തൃശ്ശൂർ')
            if name == 'wl_house': tagb(c, 1600, 340, '3 പെൺമക്കൾ', prog(lt_, 0.4, 0.3), '#ffd23f', size=36)
        return d, cams[name]
    if name == 'a6': return (lambda c: a6_11(c, t, lt_, st)), None
    if name == 'score': return (lambda c: score_card(c, t, lt_)), None
    if name == 'sub': return (lambda c: sub_card(c, t, lt_)), None
    raise KeyError(name)
