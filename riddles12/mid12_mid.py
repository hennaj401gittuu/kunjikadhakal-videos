# ====================================================================== Hard Malayalam Riddles #12 worlds, props, cards, shots (ALL on-screen text Malayalam)
DAYS = ['ഞായർ', 'തിങ്കൾ', 'ചൊവ്വ', 'ബുധൻ', 'വ്യാഴം', 'വെള്ളി', 'ശനി']

def Q12(world, lines, lt_):
    return (lambda c: (world(c), dimq(c), q_overlay(c, lines, lt_))), [(960, 540, 1.0)]

# ------------------------------------------------------------------ R1 Kuttan's bedroom, wind-up alarm clock
def alarm_clock(ctx, x, y, s, hh, mm, t=0.0, ring=0.0):
    """twin-bell wind-up alarm clock; y = feet. ring 0..1 shakes it + sound lines"""
    sh = ring*6*math.sin(t*60)
    ctx.save(); ctx.translate(x + sh, y); ctx.scale(s, s)
    ellipse(ctx, 0, 6, 150, 16); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    for sd in (-1, 1):
        ctx.move_to(sd*70, -40); ctx.line_to(sd*110, 0); ctx.set_source_rgba(*hexc('#3a3a44')); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        ctx.save(); ctx.translate(sd*88, -232); ctx.rotate(sd*0.5)
        ctx.arc(0, 0, 46, math.pi, 2*math.pi); ctx.close_path(); ctx.set_source(lin(ctx, -46, 0, 46, 0, [(0, '#8a1a1a'), (0.4, '#ff5a4a'), (1, '#6a0a0a')])); ctx.fill()
        ctx.restore()
    ctx.move_to(0, -252); ctx.line_to(0, -292); ctx.set_source_rgba(*hexc('#5a5a64')); ctx.set_line_width(10); ctx.stroke()
    ctx.arc(0, -296, 12, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#8a8a94')); ctx.fill()
    ctx.arc(0, -125, 125, 0, 2*math.pi); ctx.set_source(lin(ctx, -125, -250, 125, 0, [(0, '#ff6a5a'), (1, '#8a1010')])); ctx.fill()
    ctx.restore()
    clock_face(ctx, x + sh, y - 125*s, 100*s, hh, mm, 0, True)
    # wind-up key at the back
    ctx.save(); ctx.translate(x + sh + 118*s, y - 150*s); ctx.scale(s, s)
    ctx.rectangle(0, -6, 26, 12); ctx.set_source_rgba(*hexc('#c8a040')); ctx.fill()
    for dy in (-22, 22): ellipse(ctx, 36, dy*0.6, 14, 20); ctx.set_source_rgba(*hexc('#e0b850')); ctx.fill()
    ctx.restore()
    if ring > 0:
        for k in range(3):
            for sd in (-1, 1):
                r = (170 + k*40)*s
                ctx.arc(x, y - 200*s, r, -math.pi/2 + sd*0.9 - 0.3, -math.pi/2 + sd*0.9 + 0.3)
                ctx.set_source_rgba(1, 0.85, 0.2, ring*(0.9 - k*0.25)); ctx.set_line_width(8*s); ctx.stroke()

def stool(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -110, -200, 220, 30, 8); ctx.set_source(lin(ctx, 0, -200, 0, -170, [(0, '#b07a40'), (1, '#6a3e18')])); ctx.fill()
    for sd in (-1, 1): ctx.move_to(sd*80, -172); ctx.line_to(sd*100, 0); ctx.set_source_rgba(*hexc('#5a3412')); ctx.set_line_width(16); ctx.stroke()
    ctx.restore()

def sleeper(ctx, t, lt_):
    """Kuttan asleep on the bed: head on pillow + blanket, floating Zzz"""
    ellipse(ctx, 180, 830, 60, 56); ctx.set_source(radh(165, 815, 4, 60, [(0, '#a06a40'), (1, '#6a3e20')])); ctx.fill()
    ctx.arc(180, 800, 52, math.pi*1.05, math.pi*1.95); ctx.set_source_rgba(*hexc('#9a9590')); ctx.set_line_width(18); ctx.stroke()
    ctx.move_to(215, 830); ctx.line_to(240, 830); ctx.set_source_rgba(0.2, 0.1, 0.05, 1); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(230, 800); ctx.curve_to(400, 740, 560, 760, 640, 860); ctx.line_to(230, 880); ctx.close_path()
    ctx.set_source(lin(ctx, 0, 740, 0, 880, [(0, '#4a7ad8'), (1, '#24408a')])); ctx.fill()
    for k in range(3):
        ph = (t*0.45 + k/3) % 1
        text(ctx, 'z', 300 + ph*160 + k*10, 740 - ph*220, 40 + 40*ph, '#ffffff', alpha=math.sin(ph*math.pi))

def al_world(ctx, t, b, lt_=0.0, hh=8, mm=0, ring=0.0, people=True, night=False):
    rbgs.paint(ctx, 'room')
    stool(ctx, 780, 1010, 1.0)
    alarm_clock(ctx, 780, 812, 0.78, hh, mm, t, ring)
    board(ctx, 1420, 300, 360, 80, 'ചാലക്കുടി', bg='#2a5a8a', size=40)
    if people:
        P_(ctx, b, t, 'K', KUTTAN, 1120, 1070, 0.66, -1, **(PT(b, 'K') if b['spk'] == 'K' else dict(arm_l='down', arm_r='down', expr='sad' if 'al_kuttan' in b['shots'] else 'neutral')))
        if b['spk'] == 'M' or 'al_two' in b['shots']: meenu(ctx, b, t, 1560, 1070, 0.62, -1, expr='laugh')
    else:
        sleeper(ctx, t, lt_)
    if night: ctx.set_source_rgba(0.02, 0.02, 0.12, 0.35); ctx.paint()

def a1_12(ctx, t, lt_, step):
    card(ctx, 'card')
    ftext(ctx, ['12 മണിക്കൂർ ക്ലോക്ക്', 'എട്ടു മണി മുതൽ...', 'അലാറം അടിക്കുന്നത്'][step], W/2, 130, 66, '#ffd23f')
    if step == 0:
        clock_face(ctx, 640, 590, 280, 8, 0, 0, True)
        tagb(ctx, 1330, 380, 'ക്ലോക്കിൽ 12 മണിക്കൂർ മാത്രം', prog(lt_, 0.6, 0.3), '#ffffff', size=50)
        tagb(ctx, 1330, 560, 'രാവിലെ 9 = രാത്രി 9', prog(lt_, 2.6, 0.3), '#7ab8ff', size=54)
        tagb(ctx, 1330, 740, 'ക്ലോക്കിന് അറിയില്ല!', prog(lt_, 4.2, 0.3), '#ff8a7a', size=54)
        return
    if step == 1:
        p = sprog(lt_, 2.0, 3.5); mm = int(60*p)
        clock_face(ctx, 640, 590, 280, 8 + mm/60, mm % 60, 0, True)
        tagb(ctx, 1330, 380, 'കിടന്നത്: രാത്രി 8', prog(lt_, 0.5, 0.3), '#ffffff', size=54)
        tagb(ctx, 1330, 560, '+ 1 മണിക്കൂർ', prog(lt_, 3.0, 0.3), '#ffd23f', size=60)
        tagb(ctx, 1330, 740, 'രാത്രി 9: ട്രിങ്ങ്!', prog(lt_, 5.6, 0.3), '#ff8a7a', size=56)
        return
    alarm_clock(ctx, 600, 960, 1.35, 9, 0, t, ring=0.5 + 0.5*abs(math.sin(t*6)))
    tagb(ctx, 1330, 420, '8 PM – 9 PM', prog(lt_, 0.4, 0.3), '#ffffff', size=60)
    tagb(ctx, 1330, 600, '13 മണിക്കൂർ', prog(lt_, 1.2, 0.3), '#ff8a7a', size=54); xmark(ctx, 1560, 570, 34, prog(lt_, 1.5, 0.3))
    green_box(ctx, 1330, 820, 'ഉത്തരം – 1 മണിക്കൂർ', prog(lt_, 1.6, 0.35), 60)

# ------------------------------------------------------------------ R2 Kunjappan's tea shop
def tea_glass(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-30, -90); ctx.line_to(30, -90); ctx.line_to(24, 0); ctx.line_to(-24, 0); ctx.close_path()
    ctx.set_source_rgba(0.9, 0.95, 1, 0.35); ctx.fill()
    ctx.move_to(-28, -70); ctx.line_to(28, -70); ctx.line_to(24, 0); ctx.line_to(-24, 0); ctx.close_path()
    ctx.set_source(lin(ctx, 0, -70, 0, 0, [(0, '#f0d8a8'), (0.2, '#c8884a'), (1, '#8a5020')])); ctx.fill()
    ctx.restore()

def vada(ctx, x, y, r):
    ctx.arc(x, y, r, 0, 2*math.pi); ctx.set_source(radh(x - r*0.3, y - r*0.3, r*0.1, r, [(0, '#f0b050'), (1, '#8a4a10')])); ctx.fill()
    rnd = random.Random(int(x + y*3))
    for k in range(6): ctx.arc(x + rnd.uniform(-0.6, 0.6)*r, y + rnd.uniform(-0.6, 0.6)*r, r*0.12, 0, 2*math.pi); ctx.set_source_rgba(0.95, 0.75, 0.3, 0.9); ctx.fill()

def ts_world(ctx, t, b, lt_=0.0):
    rbgs.paint(ctx, 'bakery')
    board(ctx, 960, 95, 760, 104, 'കുഞ്ഞപ്പന്റെ ചായക്കട', bg='#b8302a', size=52)
    for k, (x, y) in enumerate(((300, 500), (1620, 500))):
        board(ctx, x, y, 300, 70, ('ചായ ₹12', 'വട ₹10')[k], bg='#1a5a3a', size=38)
    P_(ctx, b, t, 'KP', KUNJAPPAN, 1240, 1000, 0.66, -1, **PT(b, 'KP'))
    # counter top with glasses + vada plate
    rrect(ctx, 120, 820, 1680, 40, 10); ctx.set_source(lin(ctx, 0, 820, 0, 860, [(0, '#c88a4a'), (1, '#7a4a1a')])); ctx.fill()
    for k in range(5): tea_glass(ctx, 780 + k*70, 826, 0.9)
    ellipse(ctx, 1500, 818, 150, 26); ctx.set_source_rgba(*hexc('#e8e8e0')); ctx.fill()
    for k in range(6): vada(ctx, 1400 + (k % 3)*100, 790 - (k//3)*36, 34)
    if b['spk'] == 'M' or 'ts_two' in b['shots']: meenu(ctx, b, t, 620, 1070, 0.62, 1, expr='smile')
    else: human(ctx, 620, 1070, 0.62, FAIZAL, dict(face=1, expr='smile', arm_l='down', arm_r='down'), t)

def a2_12(ctx, t, lt_, step):
    card(ctx, 'card')
    ftext(ctx, ['100 പേരുടെ വരി', 'വട വലത്തു നിന്ന്', 'ഇരട്ടിയായ 50 പേർ'][step], W/2, 130, 66, '#ffd23f')
    x0, x1 = 160, 1760; u = (x1 - x0)/100
    # 100 little people
    for k in range(100):
        x = x0 + (k + 0.5)*u; y = 560
        tea = k < 70; vd = k >= 20
        ptea = 1 if step else prog(lt_, 2.0 + k*0.02, 0.2)
        pv = 0 if step == 0 else (1 if step == 2 else prog(lt_, 1.5 + (99 - k)*0.02, 0.2))
        col = '#7a7a8a'
        if tea and ptea > 0.5 and vd and pv > 0.5: col = '#ffd23f'
        elif tea and ptea > 0.5: col = '#e8802a'
        elif vd and pv > 0.5: col = '#3fc76a'
        ctx.arc(x, y - 42, 6.5, 0, 2*math.pi); ctx.set_source_rgba(*hexc(col)); ctx.fill()
        rrect(ctx, x - 6, y - 34, 12, 34, 5); ctx.fill()
    measure(ctx, x0, x1, 640, '100 പേർ', prog(lt_, 0.5, 0.4) if step == 0 else 1, '#ffffff')
    if step >= 0:
        p = 1 if step else prog(lt_, 3.5, 0.4)
        rrect(ctx, x0, 380, 70*u*p, 60, 10); ctx.set_source_rgba(*hexc('#e8802a', 0.9)); ctx.fill()
        if p > 0.9: text(ctx, 'ചായ 70', x0 + 35*u, 423, 40, '#1a1a1a')
    if step >= 1:
        p = 1 if step == 2 else prog(lt_, 3.5, 0.5)
        rrect(ctx, x1 - 80*u*p, 740, 80*u*p, 60, 10); ctx.set_source_rgba(*hexc('#3fc76a', 0.9)); ctx.fill()
        if p > 0.9: text(ctx, 'വട 80', x1 - 40*u, 783, 40, '#1a1a1a')
    if step == 2:
        ctx.rectangle(x0 + 20*u, 360, 50*u, 460); ctx.set_source_rgba(1, 0.82, 0.2, 0.16 + 0.06*math.sin(t*5)); ctx.fill()
        tagb(ctx, W/2, 900, '70 + 80 = 150;  150 – 100 = 50', prog(lt_, 0.8, 0.3), '#ffffff', size=52)
        green_box(ctx, W/2, 1010, 'ഉത്തരം – 50 പേർ', prog(lt_, 6.5, 0.35), 54)

# ------------------------------------------------------------------ R3 Kumarakom motor boat
def motor(ctx, x, y, s, t, flip=1, spec=None):
    if spec: human(ctx, x - 240*s*flip, y - 20*s, 0.27*s/0.9, spec, dict(face=flip, expr='smile', arm_l='down', arm_r='down'), t)
    boat(ctx, x, y, s, flip)
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
    rrect(ctx, -140, -170, 300, 110, 14); ctx.set_source(lin(ctx, 0, -170, 0, -60, [(0, '#2a8ad8'), (1, '#1a4a8a')])); ctx.fill()
    ctx.rectangle(-170, -180, 360, 16); ctx.set_source_rgba(*hexc('#e8e0c8')); ctx.fill()
    for k in range(3): rrect(ctx, -120 + k*90, -150, 64, 40, 6); ctx.set_source_rgba(0.85, 0.95, 1, 0.85); ctx.fill()
    rrect(ctx, -330, -90, 50, 80, 8); ctx.set_source_rgba(*hexc('#3a3a44')); ctx.fill()     # outboard motor
    ctx.restore()

def flow_arrows(ctx, t, y0=820, dirn=1, n=7, a=0.8):
    for k in range(n):
        x = ((k*300 + t*120*dirn) % 2100) - 90; y = y0 + (k % 3)*70
        ctx.move_to(x - 70, y); ctx.line_to(x + 70, y); ctx.set_source_rgba(1, 1, 1, a*0.7); ctx.set_line_width(6); ctx.stroke()
        ctx.move_to(x + 70*dirn, y); ctx.line_to(x + 40*dirn, y - 16); ctx.line_to(x + 40*dirn, y + 16); ctx.close_path(); ctx.fill()

def bt_world(ctx, t, b, lt_=0.0, bx=1040, move=0, face=-1, raju=True):
    rbgs.paint(ctx, 'river')
    board(ctx, 300, 560, 300, 74, 'കുമരകം', bg='#1a6a3a', size=40)
    flow_arrows(ctx, t, 800, 1, a=0.55)
    x = bx + (move*lt_*60 if move else 0)
    motor(ctx, x, 900 + 6*math.sin(t*2.2), 0.9, t, face, RAJU if raju else None)
    if move:
        for k in range(5):
            ctx.move_to(x - face*(300 + k*50), 905 + k*4); ctx.line_to(x - face*(340 + k*60), 905 + k*4); ctx.set_source_rgba(1, 1, 1, 0.6 - k*0.1); ctx.set_line_width(5); ctx.stroke()
    if b['spk'] == 'M' or 'bt_two' in b['shots']:
        meenu(ctx, b, t, 380, 1070, 0.6, 1, expr='smug')

def a3_12(ctx, t, lt_, step):
    card(ctx, 'card')
    ftext(ctx, ['ഒഴുക്കിനെതിരെ', 'ഒഴുക്കിനൊപ്പം', 'ആകെ സമയം'][step], W/2, 130, 66, '#ffd23f')
    p0 = 1 if step else prog(lt_, 0.4, 0.4); p1 = 1 if step == 2 else (prog(lt_, 0.4, 0.4) if step == 1 else 0)
    ftext(ctx, 'പോകാൻ', 330, 350, 50, '#ffffff', align='r', alpha=p0)
    rrect(ctx, 380, 300, 1200*p0, 80, 14); ctx.set_source(lin(ctx, 380, 0, 1580, 0, [(0, '#e8802a'), (1, '#ffb05a')])); ctx.fill()
    if p0 > 0.9: text(ctx, '10 – 2 = 8 km/h:  24 ÷ 8 = 3 മണിക്കൂർ', 980, 356, 40, '#1a1a1a')
    if step >= 1:
        ftext(ctx, 'തിരിച്ച്', 330, 530, 50, '#ffffff', align='r', alpha=p1)
        rrect(ctx, 380, 480, 800*p1, 80, 14); ctx.set_source(lin(ctx, 380, 0, 1180, 0, [(0, '#2a6ae8'), (1, '#5ac8ff')])); ctx.fill()
        if p1 > 0.9: text(ctx, '10 + 2 = 12:  24 ÷ 12 = 2 മണിക്കൂർ', 780, 534, 36, '#ffffff')
    if step == 0:
        tagb(ctx, W/2, 760, 'ഒഴുക്ക് പിന്നോട്ട് തള്ളുന്നു', prog(lt_, 3.0, 0.3), '#ff8a7a', size=50)
    if step == 2:
        measure(ctx, 380, 1580, 650, '3 + 2 = 5 മണിക്കൂർ', 1, '#ffd23f')
        tagb(ctx, W/2, 800, '48 ÷ 10 = 4 മണി 48 മിനിറ്റ്', prog(lt_, 0.5, 0.3), '#ff8a7a', size=50); xmark(ctx, 1480, 770, 34, prog(lt_, 0.9, 0.3))
        green_box(ctx, W/2, 960, 'ഉത്തരം – 5 മണിക്കൂർ', prog(lt_, 1.4, 0.35), 58)

# ------------------------------------------------------------------ R4 squares on Arjun's chalkboard
def chalk_grid(ctx, x, y, size, n=4, hl=None, col=(1, 0.85, 0.2), a=1.0, lw=6):
    c = size/n
    ctx.set_source_rgba(0.96, 0.96, 0.9, 0.92*a); ctx.set_line_width(lw)
    for k in range(n + 1):
        ctx.move_to(x + k*c, y); ctx.line_to(x + k*c, y + size); ctx.stroke()
        ctx.move_to(x, y + k*c); ctx.line_to(x + size, y + k*c); ctx.stroke()
    if hl:
        for (i, j, k) in hl:
            rrect(ctx, x + i*c + 5, y + j*c + 5, k*c - 10, k*c - 10, 8); ctx.set_source_rgba(*col, 0.25); ctx.fill_preserve()
            ctx.set_source_rgba(*col, 1); ctx.set_line_width(lw + 3); ctx.stroke()

def sq_world(ctx, t, b, lt_=0.0):
    rbgs.paint(ctx, 'studio')
    ctx.save(); rrect(ctx, 690, 170, 580, 280, 8); ctx.clip(); ctx.set_source_rgba(0.08, 0.2, 0.14, 0.92); ctx.paint(); ctx.restore()
    chalk_grid(ctx, 860, 185, 250, 4, lw=4)
    for k, (x, y, s) in ST.items():
        po = poses_for(b, k); po['face'] = 1 if k == 'A' else -1; po['talk'] = talk_of(b, k, t)
        if k == 'A' and b['spk'] == 'A': po.update(arm_r='point', arm_l='hip')
        human(ctx, x, y, s, ARJUN if k == 'A' else MEENU, po, t)

def a4_12(ctx, t, lt_, step):
    card(ctx, 'card')
    ftext(ctx, ['ചെറുതും, 2 × 2 ഉം', '3 × 3 ഉം, വലുതും', 'ആകെ ചതുരങ്ങൾ'][step], W/2, 120, 62, '#ffd23f')
    gx, gy, gs = 260, 230, 640
    sizes = [(1, 16, '#7ab8ff'), (2, 9, '#3fe08a'), (3, 4, '#ffb05a'), (4, 1, '#ff8a7a')]
    show = {0: (0, 1), 1: (2, 3), 2: ()}[step]
    hl = None; hc = (1, 0.85, 0.2)
    if show:
        seg = [0.4, 4.0] if step == 0 else [0.4, 3.2]
        which = show[0] if lt_ < seg[1] else show[1]
        k, n_, col = sizes[which]; cnt = 4 - k + 1
        pos = [(i, j) for j in range(cnt) for i in range(cnt)]
        idx = int(max(0, lt_ - (seg[0] if which == show[0] else seg[1]))*4) % len(pos)
        hl = [(pos[idx][0], pos[idx][1], k)]; hc = tuple(c/255 for c in bytes.fromhex(col[1:]))
    chalk_grid(ctx, gx, gy, gs, 4, hl, hc)
    for r, (k, n_, col) in enumerate(sizes):
        if step == 0 and r > 1: break
        if step == 1 and r > 3: break
        at = {0: (0.6, 4.2), 1: (0.6, 3.4)}.get(step)
        if step == 0: p = prog(lt_, at[r], 0.3)
        elif step == 1: p = 1 if r < 2 else prog(lt_, at[r - 2], 0.3)
        else: p = 1
        tagb(ctx, 1400, 300 + r*150, f'{k} × {k}:  {n_}', p, col, size=60)
    if step == 2:
        tagb(ctx, 1400, 900, '16 + 9 + 4 + 1 = 30', prog(lt_, 0.4, 0.3), '#ffffff', size=56)
        green_box(ctx, W/2, 1000, 'ഉത്തരം – 30 ചതുരം', prog(lt_, 3.0, 0.35), 52)

# ------------------------------------------------------------------ R5 New Year at Saraswathi's home
def wall_cal(ctx, x, y, s, top='ജനുവരി 2027', day='1', wk='വെള്ളി'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -150, -180, 310, 380, 16); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    rrect(ctx, -160, -190, 310, 380, 16); ctx.set_source_rgba(*hexc('#fffaf0')); ctx.fill()
    rrect(ctx, -160, -190, 310, 110, 16); ctx.set_source_rgba(*hexc('#d9283b')); ctx.fill(); ctx.rectangle(-160, -110, 310, 30); ctx.fill()
    for dx in (-90, 70): ctx.arc(dx, -190, 12, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#3a3a44')); ctx.fill()
    ftext(ctx, top, -5, -118, 40, '#ffffff', outline_=False, maxw=280)
    text(ctx, day, -5, 90, 190, '#2b2622')
    ftext(ctx, wk, -5, 165, 50, '#d9283b', outline_=False)
    ctx.restore()

def cl_world(ctx, t, b, lt_=0.0):
    rbgs.paint(ctx, 'kitchen')
    for k in range(9):
        x = 560 + k*100; y = 120 + 14*math.sin(k*0.9)
        ctx.move_to(x, y); ctx.line_to(x + 80, 120 + 14*math.sin(k*0.9 + 0.7)); ctx.line_to(x + 40, y + 56); ctx.close_path()
        ctx.set_source_rgba(*hexc(['#e84a4a', '#ffd23f', '#3fc76a', '#2a6ae8'][k % 4])); ctx.fill()
    board(ctx, 1000, 250, 560, 96, 'പുതുവത്സരാശംസകൾ 2027', bg='#1a5a8a', size=44)
    wall_cal(ctx, 1790, 470, 0.55)
    stove(ctx, 330, 900, 0.9, t); uruli(ctx, 330, 900, 0.85, t)
    P_(ctx, b, t, 'SW', SARASWATHI, 840, 1072, 0.70, 1, **({'arm_l': 'point', 'arm_r': 'hip'} if b['spk'] == 'SW' else {}))
    human(ctx, 1110, 1074, 0.50, ANU, dict(face=-1, expr='laugh' if b['spk'] == 'SW' else 'smile', arm_l='down', arm_r='wave' if b['spk'] == 'M' else 'down'), t)
    meenu(ctx, b, t, 1440, 1072, 0.70, -1, expr='smile')

def week_strip(ctx, y, hi=None, p=1.0, hi_col='#ffd23f'):
    for k, d in enumerate(DAYS):
        x = 300 + k*220
        on = hi is not None and k == hi
        rrect(ctx, x - 95, y - 60, 190, 120, 18); ctx.set_source_rgba(*(hexc(hi_col) if on else (1, 1, 1, 0.1))); ctx.fill()
        ftext(ctx, d, x, y + 18, 44, '#1a1a1a' if on else '#ffffff', outline_=not on, alpha=p)

def hop_arrow(ctx, k0, k1, y, p, col='#ffd23f'):
    if p <= 0: return
    x0 = 300 + k0*220; x1 = 300 + (k0 + (k1 - k0)*p)*220
    ctx.move_to(x0, y); ctx.curve_to(x0, y - 110, x1, y - 110, x1, y - 10); ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(8); ctx.stroke()

def a5_12(ctx, t, lt_, step):
    card(ctx, 'card')
    ftext(ctx, ['സാധാരണ വർഷം', '2028: അധിവർഷം', '1 ജനുവരി 2029'][step], W/2, 120, 66, '#ffd23f')
    if step == 0:
        tagb(ctx, W/2, 300, '365 = 52 × 7 + 1', prog(lt_, 0.6, 0.3), '#ffffff', size=64)
        p = prog(lt_, 5.0, 0.8)
        week_strip(ctx, 700, 5 if p < 1 else 6)
        hop_arrow(ctx, 5, 6, 630, p)
        tagb(ctx, W/2, 900, '1 ജനുവരി 2028 – ശനി', prog(lt_, 7.5, 0.3), '#7ab8ff', size=54)
    elif step == 1:
        tagb(ctx, W/2, 300, 'ഫെബ്രുവരി 29', prog(lt_, 2.0, 0.3), '#ff8a7a', size=60)
        tagb(ctx, W/2, 440, '366 = 52 × 7 + 2', prog(lt_, 4.5, 0.3), '#ffffff', size=64)
        week_strip(ctx, 760, 6)
        tagb(ctx, W/2, 940, '+ 2 ദിവസം', prog(lt_, 7.5, 0.3), '#ffd23f', size=58)
    else:
        p = prog(lt_, 0.6, 1.2)
        week_strip(ctx, 560, 6 if p < 1 else 1, hi_col='#3fe08a' if p >= 1 else '#ffd23f')
        # Saturday (6) -> Sunday (0) -> Monday (1): wrap around
        if p > 0:
            x0 = 300 + 6*220
            ctx.move_to(x0, 490); ctx.curve_to(x0 + 150, 340, x0 + 150, 300, x0 + 100, 300)
            ctx.line_to(300 + 1*220 + 30, 300); ctx.curve_to(300 + 220 - 20, 300, 300 + 220, 360, 300 + 220, 490)
            ctx.set_source_rgba(*hexc('#ffd23f', min(1, p*1.5))); ctx.set_line_width(8); ctx.set_dash([20, 14]); ctx.stroke(); ctx.set_dash([])
        tagb(ctx, W/2, 780, 'ശനി + 2 = തിങ്കൾ', prog(lt_, 2.0, 0.3), '#ffffff', size=60)
        green_box(ctx, W/2, 960, 'ഉത്തരം – തിങ്കളാഴ്ച', prog(lt_, 3.0, 0.35), 58)

# ------------------------------------------------------------------ R6 Thrissur market coconut shop, ages
def ag_world(ctx, t, b, lt_=0.0):
    rbgs.paint(ctx, 'market')
    board(ctx, 640, 430, 470, 84, 'ജോസ് ഷിബു തേങ്ങാക്കട', bg='#1a5a3a', size=38)
    board(ctx, 1560, 330, 320, 74, 'തൃശ്ശൂർ ചന്ത', bg='#8a2a1a', size=40)
    js = 'ag_jose' in b['shots'] and b['spk'] == 'J'
    P_(ctx, b, t, 'J', JOSE, 860, 1070, 0.68, 1, **(dict(arm_l='point', arm_r='hip', expr='smug') if js else {}))
    sh_conf = b['spk'] == 'S' and b['shots'][0] == 'ag_shibu' and 'തല' in b['ml']
    P_(ctx, b, t, 'S', SHIBU, 1240, 1070, 0.68, -1, **(dict(arm_l='up', arm_r='up', expr='shock') if sh_conf else PT(b, 'S')))
    if b['spk'] == 'M' or 'ag_three' in b['shots']: meenu(ctx, b, t, 1620, 1070, 0.6, -1, expr='think')

def a6_12(ctx, t, lt_, step):
    card(ctx, 'card')
    ftext(ctx, ['വ്യത്യാസം = 1 പെട്ടി', 'അന്നും ഇന്നും', '7 പെട്ടി = 63'][step], W/2, 120, 64, '#ffd23f')
    if step == 0:
        tagb(ctx, W/2, 300, 'ജോസ് – ഷിബു = എന്നും ഒരേ വ്യത്യാസം', prog(lt_, 0.5, 0.3), '#ffffff', size=50)
        boxes_row(ctx, 860, 560, 1, 110, '#a86aff', 'വ്യത്യാസം', prog(lt_, 3.0, 0.4))
        tagb(ctx, W/2, 800, '1 പെട്ടി = ? വർഷം', prog(lt_, 4.5, 0.3), '#7ab8ff', size=54)
        return
    if step == 1:
        ftext(ctx, 'അന്ന്', 250, 330, 52, '#7ab8ff', alpha=prog(lt_, 0.3, 0.3))
        boxes_row(ctx, 560, 420, 2, 110, '#2a6ae8', 'ഷിബു', prog(lt_, 5.5, 0.6))
        boxes_row(ctx, 560, 560, 3, 110, '#e8802a', 'ജോസ്', prog(lt_, 5.5, 0.6))
        tagb(ctx, 1400, 420, 'ജോസ് അന്ന് = ഷിബു ഇന്ന്', prog(lt_, 2.0, 0.3), '#ffffff', size=44)
        tagb(ctx, 1400, 560, 'ജോസ് ഇന്ന് = 2 × ഷിബു അന്ന്', prog(lt_, 6.5, 0.3), '#ffd23f', size=44)
        tagb(ctx, W/2, 800, 'ഷിബു അന്ന് = 2 പെട്ടി', prog(lt_, 11.0, 0.3), '#3fe08a', size=54)
        return
    ftext(ctx, 'ഇന്ന്', 250, 330, 52, '#ffd23f')
    boxes_row(ctx, 560, 420, 3, 110, '#2a6ae8', 'ഷിബു', 1, '9' if lt_ > 7.5 else None)
    boxes_row(ctx, 560, 560, 4, 110, '#e8802a', 'ജോസ്', 1, '9' if lt_ > 7.5 else None)
    tagb(ctx, 1450, 490, '7 പെട്ടി = 63', prog(lt_, 3.5, 0.3), '#ffffff', size=54)
    tagb(ctx, 1450, 640, '1 പെട്ടി = 9', prog(lt_, 6.5, 0.3), '#7ab8ff', size=54)
    tagb(ctx, W/2, 820, 'ജോസ് 4 × 9 = 36,  ഷിബു 3 × 9 = 27', prog(lt_, 8.5, 0.3), '#ffffff', size=50)
    green_box(ctx, W/2, 980, 'ഉത്തരം – ജോസ് 36, ഷിബു 27', prog(lt_, 11.0, 0.35), 52)

# ------------------------------------------------------------------ title (#12) + wrong cards
def title_card(ctx, t, lt_):
    rbgs.paint(ctx, 'studio'); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.55); ctx.paint()
    human(ctx, 380, 1080, 0.85, ARJUN, dict(face=1, arm_l='chin', expr='smug'), t)
    human(ctx, 1560, 1080, 0.85, MEENU, dict(face=-1, arm_l='chips', arm_r='eat', expr='smile'), t)
    s = 1 + 0.03*sprog(lt_, 0, 4)
    ctx.save(); ctx.translate(W/2, 380); ctx.scale(s, s)
    ftext(ctx, 'കടുകട്ടി കടങ്കഥകൾ', 0, 0, 120, '#ffffff', alpha=prog(lt_, 0.1, 0.3), maxw=1100)
    ftext(ctx, '#12', 0, 190, 170, '#ffd23f', alpha=prog(lt_, 0.4, 0.3)); ctx.restore()
    tagb(ctx, W/2, 780, '6% പേർക്ക് മാത്രം', prog(lt_, 1.0, 0.4), '#1a1a1a', bg='#ffd23f', size=58)

WRONG = {
 'wrong1': wrong_lines([('"8 PM – 9 AM = 13 മണിക്കൂർ"', '#ffffff', 0.4), ('ക്ലോക്കിന് AM, PM ഇല്ല', '#ff8a7a', 2.4), ('ആദ്യത്തെ 9 മണി: രാത്രി 9', '#3fe08a', 4.6)], 1420),
 'wrong2': wrong_lines([('"കണ്ടുപിടിക്കാൻ പറ്റില്ല"', '#ffffff', 0.4), ('കൃത്യം എണ്ണം വേണ്ട', '#ff8a7a', 2.6), ('കുറഞ്ഞത്: 70 + 80 – 100 = 50', '#3fe08a', 5.2)], 1420),
 'wrong3': wrong_lines([('"48 ÷ 10 = 4.8 മണിക്കൂർ"', '#ffffff', 0.4), ('പതുക്കെ പോയത് 3 മണിക്കൂർ', '#ff8a7a', 3.0), ('3 + 2 = 5 മണിക്കൂർ', '#3fe08a', 6.0)], 1420),
 'wrong4': wrong_lines([('"4 × 4 = 16"', '#ffffff', 0.4), ('വലിയ ചതുരങ്ങൾ ഒളിച്ചിരിക്കുന്നു', '#ff8a7a', 2.6), ('16 + 9 + 4 + 1 = 30', '#3fe08a', 5.0)], 1420),
 'wrong5': wrong_lines([('"വെള്ളി + 2 = ഞായർ"', '#ffffff', 0.4), ('2028-ൽ ഫെബ്രുവരി 29 ഉണ്ട്', '#ff8a7a', 2.0), ('1 + 2 = 3 ദിവസം: തിങ്കൾ', '#3fe08a', 4.0)], 1420),
 'wrong6': wrong_lines([('9 വർഷം മുൻപ്: ജോസ് 27, ഷിബു 18', '#ffffff', 0.6), ('18 × 2 = 36', '#ffd23f', 6.0), ('ശരി!', '#3fe08a', 8.5)], 1460),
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
    if name.startswith('al_') or name == 'q1':
        if name == 'q1': return Q12(lambda c: al_world(c, t, b), [('രാത്രി 8-ന് കിടന്നു', '#ffffff'), ('പഴയ ക്ലോക്കിൽ 9-ന് അലാറം', '#7ab8ff'), ('എത്ര മണിക്കൂർ ഉറങ്ങും?', '#ffd23f')], lt_)
        cams = {'al_wide': [(960, 540, 1.0), (960, 580, 1.12)], 'al_pan': [(600, 560, 1.4), (1300, 600, 1.4)], 'al_kuttan': [face_cam(KUTTAN, 1120, 1070, 0.66, z=2.5), (1100, 740, 1.6)],
                'al_clock8': [(780, 690, 2.6), (780, 700, 2.1)], 'al_bed': [(420, 760, 1.8), (460, 700, 1.5)], 'al_alarm': [(780, 690, 2.4), (900, 700, 1.5)],
                'al_meenu': [face_cam(MEENU, 1560, 1070, 0.62, z=2.6), (1460, 760, 1.7)], 'al_two': [(1200, 700, 1.35)]}
        def d(c):
            if name == 'al_bed':
                al_world(c, t, b, lt_, 8, int(min(59, lt_*2)), people=False, night=True)
                tagb(c, 780, 470, 'രാത്രി 8:00', prog(lt_, 0.3, 0.3), '#ffd23f', size=36)
                return
            al_world(c, t, b, lt_)
            if name == 'al_pan' and b.get('badge'): place11(c, lt_, 960, 380, 'ചാലക്കുടി')
            if name == 'al_kuttan' and b['spk'] == 'N': tagb(c, 1120, 480, 'നാളെ രാവിലെ 9: ഇന്റർവ്യൂ', prog(lt_, 0.4, 0.3), '#ffd23f', size=34)
            if name == 'al_clock8': tagb(c, 780, 470, 'രാത്രി 8:00', prog(lt_, 0.3, 0.3), '#ffd23f', size=36)
            if name == 'al_alarm': tagb(c, 780, 470, 'അലാറം: 9:00', prog(lt_, 0.3, 0.3), '#ffd23f', size=36)
            if name == 'al_two': tagb(c, 1300, 480, '13 മണിക്കൂർ?', prog(lt_, 0.5, 0.3), '#ffffff', size=38)
        return d, cams[name]
    if name == 'a1': return (lambda c: a1_12(c, t, lt_, st)), None
    # R2
    if name.startswith('ts_') or name == 'q2':
        if name == 'q2': return Q12(lambda c: ts_world(c, t, b), [('100 പേർ: 70 ചായ, 80 വട', '#ffffff'), ('ചിലർ രണ്ടും കഴിച്ചു', '#7ab8ff'), ('രണ്ടും കഴിച്ചവർ, കുറഞ്ഞത് എത്ര?', '#ffd23f')], lt_)
        cams = {'ts_wide': [(960, 540, 1.0), (960, 580, 1.12)], 'ts_pan': [(560, 560, 1.4), (1400, 600, 1.4)], 'ts_counter': [(960, 780, 1.9), (1200, 760, 1.6)],
                'ts_kunj': [face_cam(KUNJAPPAN, 1240, 1000, 0.66, z=2.5), (1200, 700, 1.6)], 'ts_tea': [(920, 760, 2.4), (900, 740, 2.0)], 'ts_vada': [(1500, 760, 2.4), (1480, 740, 2.0)],
                'ts_meenu': [face_cam(MEENU, 620, 1070, 0.62, z=2.6), (700, 760, 1.7)], 'ts_two': [(930, 700, 1.3)]}
        def d(c):
            ts_world(c, t, b, lt_)
            if name == 'ts_pan' and b.get('badge'): place11(c, lt_, 960, 300, 'കോട്ടയം')
            if name == 'ts_kunj' and b['spk'] == 'KP' and b['shots'][1] == 'ts_tea': tagb(c, 1240, 440, '100 പേർ', prog(lt_, 0.4, 0.3), '#ffd23f', size=36)
            if name == 'ts_tea': tagb(c, 920, 640, '70 ചായ', prog(lt_, 0.3, 0.3), '#ffd23f', size=34)
            if name == 'ts_vada': tagb(c, 1500, 640, '80 വട', prog(lt_, 0.3, 0.3), '#ffd23f', size=34)
        return d, cams[name]
    if name == 'a2': return (lambda c: a2_12(c, t, lt_, st)), None
    # R3
    if name.startswith('bt_') or name == 'q3':
        if name == 'q3': return Q12(lambda c: bt_world(c, t, b), [('ബോട്ട് 10 km/h, ഒഴുക്ക് 2 km/h', '#ffffff'), ('24 km പോയി, 24 km തിരിച്ച്', '#7ab8ff'), ('ആകെ എത്ര സമയം?', '#ffd23f')], lt_)
        cams = {'bt_wide': [(960, 540, 1.0), (960, 580, 1.12)], 'bt_pan': [(500, 600, 1.4), (1300, 640, 1.4)], 'bt_boat': [(1040, 800, 2.0), (1040, 780, 1.6)],
                'bt_speed': [(1040, 760, 1.6)], 'bt_flow': [(960, 860, 1.8)], 'bt_up': [(960, 700, 1.2)], 'bt_down': [(960, 700, 1.2)],
                'bt_raju': [(1256, 790, 2.6), (1150, 760, 1.8)], 'bt_two': [(760, 760, 1.3)]}
        def d(c):
            if name == 'bt_up':
                bt_world(c, t, b, lt_, bx=1500, move=-1, face=-1)
                tagb(c, 960, 420, 'ഒഴുക്കിനെതിരെ', prog(lt_, 0.3, 0.3), '#ff8a7a', size=44)
            elif name == 'bt_down':
                bt_world(c, t, b, lt_, bx=300, move=3, face=1)
                tagb(c, 960, 420, 'ഒഴുക്കിനൊപ്പം', prog(lt_, 0.3, 0.3), '#3fe08a', size=44)
            else:
                bt_world(c, t, b, lt_)
                if name == 'bt_pan' and b.get('badge'): place11(c, lt_, 960, 380, 'കുമരകം')
                if name == 'bt_boat': tagb(c, 1040, 560, '24 km', prog(lt_, 0.4, 0.3), '#ffd23f', size=36)
                if name == 'bt_speed': tagb(c, 1040, 560, 'ബോട്ട്: 10 km/h', prog(lt_, 0.3, 0.3), '#ffd23f', size=40)
                if name == 'bt_flow': tagb(c, 960, 700, 'ഒഴുക്ക്: 2 km/h', prog(lt_, 0.3, 0.3), '#7ab8ff', size=40)
                if name == 'bt_two': tagb(c, 900, 500, '48 ÷ 10 = 4.8?', prog(lt_, 0.4, 0.3), '#ffffff', size=38)
        return d, cams[name]
    if name == 'a3': return (lambda c: a3_12(c, t, lt_, st)), None
    # R4
    if name.startswith('sq_') or name == 'q4':
        if name == 'q4': return Q12(lambda c: sq_world(c, t, b), [('4 വരി, 4 നിര: ഒരു വലിയ ചതുരം', '#ffffff'), ('എല്ലാ വലുപ്പവും എണ്ണണം', '#7ab8ff'), ('ആകെ എത്ര ചതുരങ്ങൾ?', '#ffd23f')], lt_)
        if name == 'sq_grid':
            def dg(c):
                card(c, 'card_green'); chalk_grid(c, 660, 140, 600, 4, lw=8)
                if b['spk'] == 'M': tagb(c, W/2, 880, '4 × 4 = 16 + 1 = 17?', prog(lt_, 2.0, 0.3), '#ffffff', size=54)
                else: tagb(c, W/2, 880, '?', prog(lt_, 0.5, 0.3), '#ffd23f', size=70)
            return dg, None
        cams = {'sq_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'sq_board': [(980, 310, 2.4), (980, 320, 2.0)], 'sq_arjun': [fA, (700, 640, 1.6)],
                'sq_meenu': [fM, (1230, 660, 1.6)], 'sq_two': [(960, 640, 1.35)]}
        def d(c):
            sq_world(c, t, b, lt_)
            if name == 'sq_wide' and b.get('badge'): place11(c, lt_, 960, 560, 'അർജുന്റെ ഓഫീസ്')
        return d, cams[name]
    if name == 'a4': return (lambda c: a4_12(c, t, lt_, st)), None
    # R5
    if name.startswith('cl_') or name == 'q5':
        if name == 'q5': return Q12(lambda c: cl_world(c, t, b), [('1 ജനുവരി 2027: വെള്ളി', '#ffffff'), ('2 വർഷം കഴിഞ്ഞ്', '#7ab8ff'), ('1 ജനുവരി 2029: ഏത് ദിവസം?', '#ffd23f')], lt_)
        cams = {'cl_wide': [(960, 540, 1.0), (960, 580, 1.12)], 'cl_pan': [(600, 620, 1.4), (1300, 640, 1.4)], 'cl_cal': [(1760, 480, 2.6), (1700, 520, 2.1)],
                'cl_amma': [face_cam(SARASWATHI, 840, 1072, 0.70, z=2.5), (900, 740, 1.6)], 'cl_meenu': [face_cam(MEENU, 1440, 1072, 0.70, z=2.5), (1380, 740, 1.6)],
                'cl_two': [(1140, 700, 1.35)]}
        def d(c):
            cl_world(c, t, b, lt_)
            if name == 'cl_pan' and b.get('badge'): place11(c, lt_, 960, 380, 'ആലപ്പുഴ')
            if name == 'cl_cal' and b['spk'] == 'SW': tagb(c, 1700, 300, '2029 – ?', prog(lt_, 0.4, 0.3), '#ffd23f', size=36)
        return d, cams[name]
    if name == 'a5': return (lambda c: a5_12(c, t, lt_, st)), None
    # R6
    if name.startswith('ag_') or name == 'q6':
        if name == 'q6': return Q12(lambda c: ag_world(c, t, b), [('ഞാൻ നിന്റെ പ്രായത്തിൽ ആയിരുന്നപ്പോൾ...', '#ffffff'), ('...നിന്റെ പ്രായത്തിന്റെ ഇരട്ടി ഇപ്പോൾ എനിക്ക്', '#7ab8ff'), ('ആകെ 63: രണ്ടുപേരുടെയും പ്രായം?', '#ffd23f')], lt_)
        cams = {'ag_wide': [(960, 540, 1.0), (960, 580, 1.12)], 'ag_pan': [(600, 560, 1.4), (1400, 600, 1.4)], 'ag_shop': [(640, 600, 1.9), (700, 640, 1.6)],
                'ag_jose': [face_cam(JOSE, 860, 1070, 0.68, z=2.5), (900, 740, 1.6)], 'ag_shibu': [face_cam(SHIBU, 1240, 1070, 0.68, z=2.5), (1200, 740, 1.6)],
                'ag_two': [(1050, 700, 1.35)]}
        def d(c):
            ag_world(c, t, b, lt_)
            if name == 'ag_pan' and b.get('badge'): place11(c, lt_, 960, 300, 'തൃശ്ശൂർ')
            if name == 'ag_shibu' and 'അറുപത്തിമൂന്ന്' in b['ml']: tagb(c, 1240, 470, 'ആകെ 63', prog(lt_, 3.0, 0.3), '#ffd23f', size=40)
            if name == 'ag_jose': tagb(c, 860, 470, 'ഇരട്ടി!', prog(lt_, 4.0, 0.3), '#ffd23f', size=40)
        return d, cams[name]
    if name == 'a6': return (lambda c: a6_12(c, t, lt_, st)), None
    if name == 'score': return (lambda c: score_card(c, t, lt_)), None
    if name == 'sub': return (lambda c: sub_card(c, t, lt_)), None
    raise KeyError(name)
