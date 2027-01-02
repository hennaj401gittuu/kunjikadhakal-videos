import mltext
# ================================================================== episode 14 cast / props / worlds / cards
def ftext(ctx, s, x, y, size, col='#ffffff', maxw=1700, alpha=1.0, stroke=None, sw=None):
    while size > 14 and text_w(ctx, s, size) > maxw: size *= 0.93
    return text(ctx, s, x, y, size, col, alpha=alpha, stroke=stroke, sw=sw)

RADHA = dict(name='RADHAKRISHNAN', h=0.95, sex='m', skin='#b98058', hair='#d8d4cc', hairstyle='combed_grey', stache='thick_grey', beard=None,
             top='work', top_col='#f2efe6', shirt='#f2efe6', bottom='mundu', bot_col='#faf6ea', border='#d8a83a', shoe='chappal_blue',
             hat=None, glasses='round', build=1.05)
VIVEK = dict(name='VIVEK', h=0.99, sex='m', skin='#c48c62', hair='#15110e', hairstyle='short', stache='light', beard='short',
             top='work', top_col='#3a6ab0', shirt='#3a6ab0', bottom='trousers', bot_col='#2a2c36', shoe='leather_black',
             hat=None, glasses=None, build=1.0, watch='R')
SREE = dict(name='SREELATHA', h=0.85, sex='f', skin='#c48a5c', hair='#120e0c', hairstyle='bun', stache=None, beard=None,
            top='saree', top_col='#2a7a9a', shirt='#e0b23a', bottom='saree', bot_col='#2a7a9a', border='#e0b23a', shoe='flat_sandal',
            hat=None, glasses=None, build=0.95, watch='L', watch_col='#e0b23a')
KUNJ = dict(name='KUNJUMON', h=0.92, sex='m', skin='#9a6440', hair='#15110e', hairstyle='short', stache='neat', beard=None,
            top='work', top_col='#e8dcc0', shirt='#e8dcc0', bottom='mundu', bot_col='#f4f1e8', border='#2a6a4a', shoe='chappal_blue',
            hat=None, glasses=None, build=1.0, watch='R')
AYYA = dict(name='AYYAPPAN', h=0.93, sex='m', skin='#8e5a36', hair='#8a8580', hairstyle='receding', stache='thick_grey', beard=None,
            top='uniform', top_col='#8a7a4a', shirt='#8a7a4a', bottom='trousers', bot_col='#6a5a3a', shoe='leather_black',
            hat=None, glasses=None, build=1.05)
SPEC.update({'A': ARJUN, 'M': MEENU, 'R': RADHA, 'V': VIVEK, 'L': SREE, 'K': KUNJ, 'Y': AYYA, 'P': POLICE})
SI = 0.62; F = FLOOR + 14
NIGHT = (11, 5)

# ------------------------------------------------------------------ small art
def sparkles(ctx, x, y, w, h, t, n=24, seed=1, s=1.0, a=1.0):
    rnd = random.Random(seed)
    for k in range(n):
        px, py = x + rnd.uniform(0, w), y + rnd.uniform(0, h); ph = rnd.uniform(0, 6.28); sp = rnd.uniform(3, 7)
        q = (0.5 + 0.5*math.sin(t*sp + ph))**3*a
        if q < 0.05: continue
        r = rnd.uniform(3, 7)*s*(0.6 + 0.6*q)
        ctx.move_to(px - r*2, py); ctx.line_to(px + r*2, py); ctx.move_to(px, py - r*2); ctx.line_to(px, py + r*2)
        ctx.set_source_rgba(0.95, 0.97, 1, q); ctx.set_line_width(max(1, r*0.4)); ctx.stroke()

def hands(ctx, cx, cy, r, hm):
    h_, m_ = hm; am = (m_/60)*2*math.pi - math.pi/2; ah = ((h_ % 12) + m_/60)/12*2*math.pi - math.pi/2
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(cx, cy); ctx.line_to(cx + r*0.5*math.cos(ah), cy + r*0.5*math.sin(ah)); ctx.set_source_rgba(0.1, 0.07, 0.04, 1); ctx.set_line_width(max(2, r*0.11)); ctx.stroke()
    ctx.move_to(cx, cy); ctx.line_to(cx + r*0.8*math.cos(am), cy + r*0.8*math.sin(am)); ctx.set_line_width(max(1.5, r*0.07)); ctx.stroke()
    ctx.arc(cx, cy, max(2, r*0.08), 0, 2*math.pi); ctx.set_source_rgba(0.6, 0.1, 0.1, 1); ctx.fill()

def clockface(ctx, x, y, r, hm, lit=True):
    bgs14.tower_clock_face(ctx, x, y, r, lit); hands(ctx, x, y, r, hm)

def packet(ctx, x, y, s=1.0, state='sealed', ang=0.0):
    """brown question-paper packet; state sealed / cut (seal cut, taped) / open"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    rrect(ctx, -160, -110, 320, 220, 8); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    rrect(ctx, -165, -118, 320, 220, 8); ctx.set_source(lin(ctx, 0, -118, 0, 102, [(0, '#c89a5a'), (1, '#9a6a34')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.6)
    ctx.move_to(-165, -118); ctx.line_to(-5, -20); ctx.line_to(155, -118); ctx.set_source_rgba(0.35, 0.2, 0.08, 0.5); ctx.set_line_width(3); ctx.stroke()
    rrect(ctx, -120, 30, 230, 50, 6); ctx.set_source_rgba(1, 0.98, 0.9, 0.95); ctx.fill()
    mltext.draw(ctx, 'രഹസ്യം', -5, 55, 30, color=hexc('#c8302a')[:3], stroke=None, max_w=210, max_lines=1)
    if state == 'sealed':
        ctx.arc(-5, -30, 34, 0, 2*math.pi); ctx.set_source(rad(-15, -40, 4, 36, [(0, hexc('#ff5a4a')), (1, hexc('#8a1010'))])); ctx.fill()
        ctx.arc(-5, -30, 22, 0, 2*math.pi); ctx.set_source_rgba(0.5, 0.05, 0.05, 0.6); ctx.set_line_width(3); ctx.stroke()
        text(ctx, 'U', -5, -19, 28, '#ffd0c0')
    else:
        ctx.save(); ctx.translate(-5, -30); ctx.rotate(-0.25)
        rrect(ctx, -70, -16, 140, 32, 3); ctx.set_source_rgba(0.85, 0.85, 0.75, 0.75); ctx.fill_preserve(); outline(ctx, 1.5, 0.4)   # tape over the cut
        ctx.restore()
        ctx.move_to(-40, -34); ctx.line_to(30, -26); ctx.set_source_rgba(0.5, 0.05, 0.05, 0.9); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()

def qpaper(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    rrect(ctx, -200, -270, 400, 540, 4); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    rrect(ctx, -205, -278, 400, 540, 4); ctx.set_source(lin(ctx, 0, -278, 0, 262, [(0, '#ffffff'), (1, '#e4e2da')])); ctx.fill_preserve(); outline(ctx, 2, 0.4)
    mltext.draw(ctx, 'ചോദ്യപേപ്പർ', -5, -225, 44, color=(0.1, 0.1, 0.2), stroke=None, max_w=360, max_lines=1)
    ctx.rectangle(-170, -195, 330, 3); ctx.set_source_rgba(0.2, 0.2, 0.3, 0.6); ctx.fill()
    for k in range(8):
        yy = -160 + k*52; text(ctx, f'{k + 1}.', -165, yy + 8, 24, '#1a1a2a', align='l')
        ctx.rectangle(-135, yy - 4, 290 - (k % 3)*50, 6); ctx.set_source_rgba(0.2, 0.2, 0.3, 0.45); ctx.fill()
        ctx.rectangle(-135, yy + 12, 200 - (k % 2)*60, 6); ctx.set_source_rgba(0.2, 0.2, 0.3, 0.3); ctx.fill()
    ctx.restore()

def desk14(ctx, lamp=True, x=960, top=DESK14[1]):
    ctx.rectangle(x - 380, top, 760, 26); ctx.set_source(lin(ctx, 0, top, 0, top + 26, [(0, '#8a5a34'), (1, '#5a3418')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.6)
    ctx.rectangle(x - 360, top + 26, 720, F - top - 20); ctx.set_source(lin(ctx, 0, top + 26, 0, F, [(0, '#6a4020'), (1, '#3a2010')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.6)
    for k in (-1, 1): rrect(ctx, x + k*200 - 120, top + 60, 240, 90, 6); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill(); ctx.arc(x + k*200, top + 105, 8, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d8a83a')); ctx.fill()
    rrect(ctx, x - 110, top - 44, 220, 44, 6); ctx.set_source(lin(ctx, 0, top - 44, 0, top, [(0, '#3a3a40'), (1, '#1a1a1e')])); ctx.fill()
    mltext.draw(ctx, 'പ്രിൻസിപ്പൽ', x, top - 22, 26, color=(1, 0.85, 0.4), stroke=None, max_w=200, max_lines=1)
    # green banker's lamp
    lx = x + 250
    if lamp: glow(ctx, lx, top - 60, 260, (1, 0.95, 0.7), 0.5)
    rrect(ctx, lx - 50, top - 14, 100, 14, 4); ctx.set_source_rgba(*hexc('#c8a050')); ctx.fill()
    ctx.rectangle(lx - 5, top - 90, 10, 80); ctx.set_source_rgba(*hexc('#c8a050')); ctx.fill()
    ctx.move_to(lx - 80, top - 80); ctx.curve_to(lx - 70, top - 130, lx + 70, top - 130, lx + 80, top - 80); ctx.close_path()
    ctx.set_source(lin(ctx, 0, top - 130, 0, top - 80, [(0, '#2a8a4a'), (1, '#0e4a22')])); ctx.fill_preserve(); outline(ctx, 2, 0.6)
    if lamp: ellipse(ctx, lx, top - 80, 70, 8); ctx.set_source_rgba(1, 0.95, 0.7, 0.9); ctx.fill()

def almirah(ctx, open_=0.0, state='sealed', packet_in=True):
    ax, ay, aw, ah = ALM
    ctx.rectangle(ax, ay, aw, ah); ctx.set_source(lin(ctx, ax, 0, ax + aw, 0, [(0, '#6a7480'), (0.5, '#a8b2bc'), (1, '#5a646e')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
    ctx.rectangle(ax - 6, ay - 12, aw + 12, 14); ctx.set_source_rgba(*hexc('#4a525c')); ctx.fill()
    if open_ > 0:
        ctx.rectangle(ax + 12, ay + 14, aw - 24, ah - 28); ctx.set_source_rgba(*hexc('#2a2e36')); ctx.fill()
        for k in range(3):
            yy = ay + 190 + k*190; ctx.rectangle(ax + 12, yy, aw - 24, 10); ctx.set_source_rgba(*hexc('#8a929c')); ctx.fill()
            for j in range(5): rrect(ctx, ax + 24 + j*44, yy - 110 + (j % 2)*10, 36, 110 - (j % 2)*10, 3); ctx.set_source_rgba(*hexc(('#c8a05a', '#e8e0c8', '#8a6a3a')[(j + k) % 3])); ctx.fill()
        if packet_in: packet(ctx, ax + aw/2, ay + 380 - 60, 0.36, state)
        for sd, px in ((-1, ax), (1, ax + aw)):   # doors swung open (seen edge-on)
            dw = aw/2*(1 - open_*0.8)
            x0 = px if sd < 0 else px - dw
            ctx.rectangle(x0 - sd*aw/2*open_*0.35, ay + 6, dw, ah - 12); ctx.set_source(lin(ctx, x0, 0, x0 + dw, 0, [(0, '#8a949e'), (1, '#c8d0d8')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    else:
        ctx.rectangle(ax + aw/2 - 2, ay + 10, 4, ah - 20); ctx.set_source_rgba(0.2, 0.22, 0.26, 0.9); ctx.fill()
        for sd in (-1, 1):
            rrect(ctx, ax + aw/2 + sd*22 - 6, ay + 300, 12, 90, 5); ctx.set_source(lin(ctx, 0, ay + 300, 0, ay + 390, [(0, '#e8eef4'), (1, '#6a727c')])); ctx.fill()
        ctx.arc(ax + aw/2 + 50, ay + 345, 12, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d8a83a')); ctx.fill()
        ctx.arc(ax + aw/2 + 50, ay + 345, 4, 0, 2*math.pi); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.fill()
        for k in range(3): rrect(ctx, ax + 30, ay + 80 + k*8, aw - 60, 2, 1); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()

def calendar(ctx, x, y, w, h, hi=0.0, q=False):
    """wall calendar page: 5x7 grid, day 7 = Amavasi (black dot), 21 = Pournami (white dot); yesterday = 7"""
    rrect(ctx, x + 6, y + 8, w, h, 6); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    rrect(ctx, x, y, w, h, 6); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); outline(ctx, 2, 0.4)
    ctx.rectangle(x, y, w, h*0.2); ctx.set_source_rgba(*hexc('#c8302a')); ctx.fill()
    mltext.draw(ctx, 'കലണ്ടർ 2027', x + w/2, y + h*0.1, h*0.1, color=(1, 1, 1), stroke=None, max_w=w*0.9, max_lines=1)
    cw, chh = w/7, h*0.8/5.6
    days = 'ഞ തി ചൊ ബു വ്യാ വെ ശ'.split()
    for k, dname in enumerate(days): mltext.draw(ctx, dname, x + cw*(k + 0.5), y + h*0.2 + chh*0.35, chh*0.36, color=(0.3, 0.3, 0.4), stroke=None, max_w=cw*0.95, max_lines=1)
    for d_ in range(1, 32):
        r_, c_ = (d_ + 3)//7, (d_ + 3) % 7
        cx_, cy_ = x + cw*(c_ + 0.5), y + h*0.2 + chh*(r_ + 1.2)
        if d_ == 7:
            if hi > 0: ctx.arc(cx_, cy_, cw*0.55, 0, 2*math.pi); ctx.set_source_rgba(1, 0.82, 0.2, 0.6*hi); ctx.fill()
            ctx.arc(cx_ + cw*0.28, cy_ - chh*0.28, cw*0.13, 0, 2*math.pi); ctx.set_source_rgba(0.05, 0.05, 0.08, 1); ctx.fill()
        if d_ == 21:
            ctx.arc(cx_ + cw*0.28, cy_ - chh*0.28, cw*0.13, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgba(0.3, 0.3, 0.3, 1); ctx.set_line_width(max(1, cw*0.03)); ctx.stroke()
        col = '#c8302a' if c_ == 0 else '#1a1a2a'
        text(ctx, str(d_), cx_, cy_ + chh*0.18, chh*0.5, col)
        if d_ == 8:
            ctx.rectangle(cx_ - cw*0.45, cy_ - chh*0.42, cw*0.9, chh*0.84); ctx.set_source_rgba(0.2, 0.5, 1, 0.9); ctx.set_line_width(max(1.5, cw*0.05)); ctx.stroke()

def phone(ctx, x, y, s, content=None, light=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -160, -320, 320, 640, 40); ctx.set_source_rgba(*hexc('#14161c')); ctx.fill_preserve(); outline(ctx, 3, 0.7)
    rrect(ctx, -144, -296, 288, 592, 26); ctx.set_source_rgba(*hexc('#0e2a22')); ctx.fill()
    if content:
        ctx.save(); rrect(ctx, -144, -296, 288, 592, 26); ctx.clip(); content(ctx); ctx.restore()
    rrect(ctx, -40, -310, 80, 12, 6); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
    if light > 0: glow(ctx, 0, 0, 300, (0.9, 0.95, 1), 0.4*light)
    ctx.restore()

# the leaked photo: local coords 1000 x 700
PH_CLOCK = (210, 150, 40)
PH_WATCH = (760, 560)
def leak_photo(ctx, x, y, w, h, t, mode='show'):
    ctx.save(); ctx.translate(x, y); ctx.scale(w/1000, h/700)
    ctx.rectangle(0, 0, 1000, 700); ctx.clip()
    ctx.rectangle(0, 0, 1000, 700); ctx.set_source(lin(ctx, 0, 0, 0, 700, [(0, '#2a2a30'), (1, '#121216')])); ctx.fill()
    # barred window with the distant tower clock
    rrect(ctx, 60, 30, 330, 250, 4); ctx.set_source_rgba(*hexc('#3a2410')); ctx.fill()
    ctx.rectangle(80, 50, 290, 210); ctx.set_source(lin(ctx, 0, 50, 0, 260, [(0, '#050822'), (1, '#181840')])); ctx.fill()
    cx, cy, r = PH_CLOCK
    ctx.rectangle(cx - 50, cy + 20, 100, 140); ctx.set_source_rgba(*hexc('#4a2010')); ctx.fill()
    clockface(ctx, cx, cy, r, NIGHT, True)
    for k in range(1, 4): ctx.rectangle(80 + 290*k/4 - 4, 50, 8, 210); ctx.set_source_rgba(*hexc('#3a3e46')); ctx.fill()
    ctx.rectangle(80, 151, 290, 7); ctx.set_source_rgba(*hexc('#3a2410')); ctx.fill()
    # desk surface in perspective
    ctx.move_to(0, 330); ctx.line_to(1000, 300); ctx.line_to(1000, 700); ctx.line_to(0, 700); ctx.close_path()
    ctx.set_source(lin(ctx, 0, 300, 0, 700, [(0, '#5a3418'), (1, '#8a5a34')])); ctx.fill()
    glow(ctx, 540, 470, 420, (1, 1, 0.95), 0.55)          # phone torch light
    qpaper(ctx, 540, 470, 0.62, -0.06)
    # thief's RIGHT hand from the bottom-right, palm down, thumb on the left side; steel watch on the wrist
    skin = KUNJ['skin']
    ctx.save(); ctx.translate(680, 480); ctx.rotate(0.5)
    ctx.move_to(40, 20); ctx.line_to(420, -10); ctx.line_to(440, 120); ctx.line_to(40, 110); ctx.close_path()
    ctx.set_source(lin(ctx, 0, 0, 0, 120, [(0, lt(skin, 0.1)), (1, dk(skin, 0.2))])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    ctx.move_to(420, -10); ctx.line_to(700, -30); ctx.line_to(720, 140); ctx.line_to(440, 120); ctx.close_path(); ctx.set_source_rgba(*hexc('#e8dcc0')); ctx.fill_preserve(); outline(ctx, 2, 0.5)   # shirt sleeve
    rrect(ctx, -70, -10, 150, 130, 50); ctx.set_source(lin(ctx, 0, -10, 0, 120, [(0, lt(skin, 0.12)), (1, dk(skin, 0.15))])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    for k, (fy, L) in enumerate(((-6, 120), (26, 140), (58, 135), (90, 110))):
        rrect(ctx, -70 - L, fy, L + 30, 30, 15); ctx.set_source(lin(ctx, 0, fy, 0, fy + 30, [(0, lt(skin, 0.14)), (1, dk(skin, 0.14))])); ctx.fill_preserve(); outline(ctx, 1.5, 0.5)
    ctx.save(); ctx.translate(-30, 130); ctx.rotate(-2.2); rrect(ctx, -16, -100, 32, 100, 16); ctx.set_source_rgba(*hexc(skin)); ctx.fill_preserve(); outline(ctx, 1.5, 0.5); ctx.restore()
    ctx.rectangle(150, 12, 40, 104); ctx.set_source(lin(ctx, 150, 0, 190, 0, [(0, '#8a929c'), (0.5, '#f0f4f8'), (1, '#7a828c')])); ctx.fill_preserve(); outline(ctx, 1.5, 0.5)
    ctx.arc(170, 64, 40, 0, 2*math.pi); ctx.set_source(lin(ctx, 130, 0, 210, 0, [(0, '#8a929c'), (0.5, '#f0f4f8'), (1, '#7a828c')])); ctx.fill()
    ctx.arc(170, 64, 31, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1a1e2a')); ctx.fill()
    ctx.move_to(170, 64); ctx.line_to(170, 42); ctx.move_to(170, 64); ctx.line_to(186, 64); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()
    # phone-photo look: slight noise + timestamp-free
    rnd = random.Random(int(t*8) % 5)
    for k in range(120): ctx.rectangle(rnd.uniform(0, 1000), rnd.uniform(0, 700), 2, 2); ctx.set_source_rgba(1, 1, 1, 0.05); ctx.fill()
    ctx.restore()

def keybox(ctx, x, y, s=1.0, hi=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -260, -200, 520, 400, 14); ctx.set_source(lin(ctx, 0, -200, 0, 200, [(0, '#8a5a2e'), (1, '#5a3418')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
    rrect(ctx, -230, -170, 460, 340, 8); ctx.set_source_rgba(*hexc('#e8d8b8')); ctx.fill()
    labs = ['ഓഫീസ്', 'അലമാര', 'ലാബ്', 'ലൈബ്രറി', 'സ്റ്റാഫ്', 'ഗേറ്റ്']
    for k, lb in enumerate(labs):
        cx, cy = -150 + (k % 3)*150, -70 + (k//3)*170
        ctx.arc(cx, cy - 40, 8, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#3a3a3a')); ctx.fill()
        if k < 2 and hi > 0: glow(ctx, cx, cy + 10, 90, (1, 0.85, 0.3), 0.5*hi)
        ctx.arc(cx, cy, 22, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d8a83a')); ctx.set_line_width(8); ctx.stroke()
        rrect(ctx, cx - 6, cy + 18, 12, 46, 3); ctx.set_source_rgba(*hexc('#d8a83a')); ctx.fill()
        mltext.draw(ctx, lb, cx, cy + 90, 26, color=(0.15, 0.1, 0.05), stroke=None, max_w=140, max_lines=1)
    ctx.restore()

def wrist(ctx, x, y, s, skin, sleeve, watch, wcol='#c8ccd4'):
    """forearm + hand pointing up; watch True/False"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-70, 60, 140, 260); ctx.set_source(lin(ctx, -70, 0, 70, 0, [(0, dk(skin, 0.15)), (0.5, lt(skin, 0.1)), (1, dk(skin, 0.2))])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    ctx.rectangle(-80, 250, 160, 100); ctx.set_source_rgba(*hexc(sleeve)); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    rrect(ctx, -85, -130, 170, 200, 60); ctx.set_source(lin(ctx, -85, 0, 85, 0, [(0, dk(skin, 0.15)), (0.5, lt(skin, 0.1)), (1, dk(skin, 0.2))])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    for k, (fx, L) in enumerate(((-60, 100), (-20, 125), (20, 130), (58, 105))):
        rrect(ctx, fx - 18, -130 - L + 20, 36, L + 10, 18); ctx.set_source(lin(ctx, fx - 18, 0, fx + 18, 0, [(0, dk(skin, 0.12)), (0.5, lt(skin, 0.12)), (1, dk(skin, 0.18))])); ctx.fill_preserve(); outline(ctx, 1.8, 0.5)
    if watch:
        ctx.rectangle(-74, 110, 148, 50); ctx.set_source(lin(ctx, -74, 0, 74, 0, [(0, dk(wcol, 0.3)), (0.5, lt(wcol, 0.3)), (1, dk(wcol, 0.3))])); ctx.fill()
        ctx.arc(0, 135, 46, 0, 2*math.pi); ctx.set_source(lin(ctx, -46, 0, 46, 0, [(0, dk(wcol, 0.3)), (0.5, lt(wcol, 0.35)), (1, dk(wcol, 0.3))])); ctx.fill()
        ctx.arc(0, 135, 36, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1a1e2a')); ctx.fill()
        ctx.move_to(0, 135); ctx.line_to(0, 112); ctx.move_to(0, 135); ctx.line_to(18, 135); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()

def fullmoon(ctx, x, y, r, a=1.0):
    glow(ctx, x, y, r*5, (0.95, 0.95, 1), 0.45*a)
    ctx.arc(x, y, r, 0, 2*math.pi); ctx.set_source(rad(x - r*0.3, y - r*0.3, 2, r, [(0, (1, 1, 0.95, a)), (1, (0.85, 0.85, 0.75, a))])); ctx.fill()
    for (dx, dy, rr) in ((-0.3, -0.1, 0.18), (0.25, 0.2, 0.14), (0.1, -0.35, 0.1)):
        ctx.arc(x + dx*r, y + dy*r, rr*r, 0, 2*math.pi); ctx.set_source_rgba(0.7, 0.7, 0.62, 0.45*a); ctx.fill()

def fish_bucket(ctx, x, y, s=1.0, n=3):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-70, -120); ctx.line_to(70, -120); ctx.line_to(55, 0); ctx.line_to(-55, 0); ctx.close_path()
    ctx.set_source(lin(ctx, -70, 0, 70, 0, [(0, '#2a5a9a'), (0.5, '#5a8ad0'), (1, '#1a3a6a')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    for k in range(n):
        ctx.save(); ctx.translate(-30 + k*30, -130); ctx.rotate(-0.6 + k*0.6)
        ellipse(ctx, 0, 0, 14, 34); ctx.set_source(lin(ctx, -14, 0, 14, 0, [(0, '#3a4a3a'), (0.5, '#8a9a7a'), (1, '#2a3a2a')])); ctx.fill_preserve(); outline(ctx, 1.5, 0.5)
        ctx.move_to(0, -30); ctx.line_to(-12, -50); ctx.line_to(12, -50); ctx.close_path(); ctx.set_source_rgba(*hexc('#2a3a2a')); ctx.fill()
        ctx.restore()
    ctx.restore()

def tiffin_bag(ctx, x, y, s=1.0, open_=0.0, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 6, 170, 18); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    ctx.move_to(-150, 0); ctx.line_to(-130, -230); ctx.line_to(130, -230); ctx.line_to(150, 0); ctx.close_path()
    ctx.set_source(lin(ctx, -150, 0, 150, 0, [(0, '#1a4a3a'), (0.5, '#2a7a5a'), (1, '#143a2c')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.6)
    for sd in (-1, 1):
        ctx.move_to(sd*90, -230); ctx.curve_to(sd*90, -330, sd*20, -330, sd*10, -230); ctx.set_source_rgba(*hexc('#143a2c')); ctx.set_line_width(14); ctx.stroke()
    # steel tiffin peeking + the cut seal strip
    ctx.rectangle(-70, -290, 140, 70); ctx.set_source(lin(ctx, -70, 0, 70, 0, [(0, '#8a929c'), (0.5, '#f0f4f8'), (1, '#7a828c')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    if open_ > 0:
        ctx.save(); ctx.translate(40 + 60*open_, -240 - 140*open_); ctx.rotate(-0.3 + 0.2*open_)
        rrect(ctx, -90, -22, 180, 44, 4); ctx.set_source(lin(ctx, 0, -22, 0, 22, [(0, '#c89a5a'), (1, '#9a6a34')])); ctx.fill_preserve(); outline(ctx, 1.5, 0.5)
        ctx.arc(0, 0, 30, 0, 2*math.pi); ctx.set_source(rad(-8, -8, 4, 32, [(0, hexc('#ff5a4a')), (1, hexc('#8a1010'))])); ctx.fill()
        text(ctx, 'U', 0, 10, 26, '#ffd0c0')
        ctx.restore()
        if open_ > 0.6: sparkles(ctx, -60, -460, 260, 200, t, 10, 3, 1.0, (open_ - 0.6)/0.4)
    ctx.restore()

def laptop(ctx, x, y, s, t, mode='call'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-260, 0); ctx.line_to(260, 0); ctx.line_to(300, 30); ctx.line_to(-300, 30); ctx.close_path(); ctx.set_source_rgba(*hexc('#8a8e98')); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    rrect(ctx, -250, -330, 500, 330, 14); ctx.set_source_rgba(*hexc('#1a1c22')); ctx.fill_preserve(); outline(ctx, 2, 0.6)
    rrect(ctx, -232, -312, 464, 294, 6); ctx.set_source_rgba(*hexc('#203a5a')); ctx.fill()
    if mode == 'call':
        for k, (nm, col) in enumerate((('വിവേക്', '#c48c62'), ('കൺട്രോളർ', '#b07a50'), ('', '#9a6440'), ('', '#c88c5e'))):
            px, py = -230 + (k % 2)*232, -310 + (k//2)*146
            rrect(ctx, px + 4, py + 4, 224, 138, 6); ctx.set_source_rgba(*hexc('#2a4a6a')); ctx.fill()
            ctx.arc(px + 116, py + 60, 28, 0, 2*math.pi); ctx.set_source_rgba(*hexc(col)); ctx.fill()
            ellipse(ctx, px + 116, py + 122, 52, 30); ctx.set_source_rgba(*hexc('#3a6ab0' if k == 0 else '#5a5a6a')); ctx.fill()
            if nm: rrect(ctx, px + 10, py + 110, 110, 26, 4); ctx.set_source_rgba(0, 0, 0, 0.6); ctx.fill(); mltext.draw(ctx, nm, px + 65, py + 123, 18, color=(1, 1, 1), stroke=None, max_w=104, max_lines=1)
        ctx.arc(210, -300, 7, 0, 2*math.pi); ctx.set_source_rgba(1, 0.2, 0.2, 0.5 + 0.5*math.sin(t*5)); ctx.fill()
    ctx.restore()

_orig_prop = chars.draw_prop
def my_prop(ctx, prop, x, y, hh, f, side, t):
    if prop == 'phone':
        rrect(ctx, x - hh*0.09, y - hh*0.32, hh*0.18, hh*0.34, hh*0.03); ctx.set_source_rgba(*hexc('#14161c')); ctx.fill()
        rrect(ctx, x - hh*0.075, y - hh*0.3, hh*0.15, hh*0.29, hh*0.02); ctx.set_source_rgba(*hexc('#4a8ad0')); ctx.fill()
    elif prop == 'phonelight':
        rrect(ctx, x - hh*0.09, y - hh*0.32, hh*0.18, hh*0.34, hh*0.03); ctx.set_source_rgba(*hexc('#14161c')); ctx.fill()
        glow(ctx, x, y - hh*0.1, hh*2.2, (0.9, 0.95, 1), 0.55)
    elif prop == 'packet': packet(ctx, x + f*hh*0.3, y - hh*0.1, hh/520, 'sealed')
    elif prop == 'rod':
        ctx.move_to(x, y); ctx.line_to(x + f*hh*2.6, y - hh*2.0); ctx.set_source_rgba(*hexc('#8a6a3a')); ctx.set_line_width(hh*0.05); ctx.stroke()
        ctx.move_to(x + f*hh*2.6, y - hh*2.0); ctx.line_to(x + f*hh*2.9, y + hh*1.5); ctx.set_source_rgba(0.9, 0.9, 0.9, 0.5); ctx.set_line_width(1.5); ctx.stroke()
    elif prop == 'lathi':
        ctx.move_to(x, y + hh*0.6); ctx.line_to(x + f*hh*0.2, y - hh*1.2); ctx.set_source_rgba(*hexc('#6a4a2a')); ctx.set_line_width(hh*0.07); ctx.stroke()
    else: _orig_prop(ctx, prop, x, y, hh, f, side, t)
chars.draw_prop = my_prop

_ST = []
def stamp(ctx, lab, x=1740, y=90): _ST.append(lab)
def stamp_now(ctx, lab, x=1740, y=90):
    w = text_w(ctx, lab, 34) + 40; x = min(x, W - w/2 - 30)
    rrect(ctx, x - w/2, y - 34, w, 62, 10); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.78); ctx.fill(); text(ctx, lab, x, y + 10, 34, '#ffd23f')
def sepia(ctx): ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.55, 0.38, 0.15, 0.30); ctx.fill()
def darkness(ctx, a, torch=None, r=260):
    ctx.push_group(); ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.01, 0.015, 0.05, a); ctx.fill()
    if torch:
        ctx.set_operator(cairo.OPERATOR_DEST_OUT); ctx.arc(torch[0], torch[1], r, 0, 2*math.pi); ctx.set_source(rad(torch[0], torch[1], 10, r, [(0, (0, 0, 0, 0.95)), (1, (0, 0, 0, 0))])); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint()

def people_draw(ctx, t, b, people, floor_default):
    for (k, x, y, s, po) in sorted(people, key=lambda p: (p[2] if p[2] is not None else floor_default, p[1])):
        pp = dict(face=1, expr='neutral'); pp.update(po); pp['talk'] = talk_of(b, k, t)
        human(ctx, x, y if y is not None else floor_default, s, SPEC[k], pp, t)

def panel(ctx, x, y, w_, h_, col='#24305a', edge='#1e6ae8'):
    rrect(ctx, x, y, w_, h_, 26); ctx.set_source(lin(ctx, 0, y, 0, y + h_, [(0, col), (1, dk(col, 0.45))])); ctx.fill_preserve(); ctx.set_source_rgba(*hexc(edge)); ctx.set_line_width(5); ctx.stroke()

# ------------------------------------------------------------------ worlds
E_OFF = F + 40
def off_world(ctx, t, b, people=(), alm=0.0, pstate='sealed', lamp=True, dark=0.0, torch=None, clock=(12, 15), packet_desk=None, paper_desk=False, cal_hi=0.0):
    bgs.paint(ctx, 'off14')
    cx, cy, r = WCLK; hands(ctx, cx, cy, r, clock)
    calendar(ctx, *CAL, hi=cal_hi)
    almirah(ctx, alm, pstate, packet_in=packet_desk is None)
    desk14(ctx, lamp)
    if packet_desk: packet(ctx, 990, DESK14[1] - 20, 0.5, packet_desk, -0.05)
    if paper_desk: qpaper(ctx, 1000, DESK14[1] - 10, 0.35, 1.2)
    people_draw(ctx, t, b, people, E_OFF)
    if dark > 0: darkness(ctx, dark, torch, 300)

E_COL = bgs14.EDGE_Y + 40
def col_world(ctx, t, b, people=(), clock=(12, 15), dawn=0.0):
    bgs.paint(ctx, 'col14')
    tx, ty, r = TOWER; hands(ctx, tx, ty, r, clock)
    if dawn > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source(lin(ctx, 0, 0, 0, H, [(0, (1, 0.55, 0.3, 0.45*dawn)), (0.6, (1, 0.75, 0.5, 0.25*dawn)), (1, (0.3, 0.2, 0.2, 0.1*dawn))])); ctx.fill()
        glow(ctx, 1500, 700, 600, (1, 0.7, 0.4), 0.5*dawn)
    people_draw(ctx, t, b, people, E_COL)

def pond_world(ctx, t, b, people=(), moon=False, sep=False, fish=0):
    bgs.paint(ctx, 'pond14')
    if moon:
        fullmoon(ctx, 1100, 250, 80)
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.6, 0.65, 0.9, 0.12); ctx.fill()
        for k in range(14): ctx.rectangle(1100 - 60 + k*3, 660 + k*18, 120 - k*4, 6); ctx.set_source_rgba(1, 1, 0.9, 0.35 - k*0.02); ctx.fill()
    people_draw(ctx, t, b, people, 1010)
    if fish: fish_bucket(ctx, 1040, 1010, 0.9, fish)
    if not moon: darkness(ctx, 0.35)
    if sep: sepia(ctx)

def host_world(ctx, t, b, people=(), lap=True):
    bgs.paint(ctx, 'hostel14')
    ctx.rectangle(760, 760, 560, 24); ctx.set_source(lin(ctx, 0, 760, 0, 784, [(0, '#8a5a34'), (1, '#5a3418')])); ctx.fill()
    for lx in (780, 1290): ctx.rectangle(lx, 784, 18, 230); ctx.set_source_rgba(*hexc('#4a2a10')); ctx.fill()
    if lap: laptop(ctx, 1040, 760, 0.6, t)
    people_draw(ctx, t, b, people, 1040)
    darkness(ctx, 0.2)

LX = {'V': 380, 'L': 800, 'Y': 1220, 'K': 1620}
LLAB = {'V': 'അധ്യാപകൻ', 'L': 'ക്ലർക്ക്', 'Y': 'കാവൽക്കാരൻ', 'K': 'ഓഫീസ് അറ്റൻഡർ'}
LNAME = {'V': 'വിവേക്', 'L': 'ശ്രീലത', 'Y': 'അയ്യപ്പൻ', 'K': 'കുഞ്ഞുമോൻ'}
def lineup_world(ctx, t, b, focus=None, poses=None):
    bgs.paint(ctx, 'lineup'); poses = poses or {}
    for k in ('V', 'L', 'Y', 'K'):
        x = LX[k]; po = dict(face=1 if x < 960 else -1, expr='neutral'); po.update(poses.get(k, {})); po['talk'] = talk_of(b, k, t)
        if focus and k != focus: ctx.push_group(); human(ctx, x, bgs.LINE_FLOOR, bgs.LINE_S, SPEC[k], po, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.45)
        else:
            if focus: glow(ctx, x, 600, 300, (1, 0.95, 0.75), 0.2)
            human(ctx, x, bgs.LINE_FLOOR, bgs.LINE_S, SPEC[k], po, t)
        rrect(ctx, x - 195, bgs.LINE_FLOOR + 8, 390, 70, 12); ctx.set_source_rgba(0.03, 0.03, 0.08, 0.9); ctx.fill(); ftext(ctx, LNAME[k] + ' – ' + LLAB[k], x, bgs.LINE_FLOOR + 54, 30, '#ffd23f', 370)
def lineup_head_cam(k, z=2.6): g = geo(SPEC[k]); return (LX[k], bgs.LINE_FLOOR + g['hc']*bgs.LINE_S + 15, z)

# ------------------------------------------------------------------ cards
def bigmark(ctx, x, y, n, label, p, side=1, k=1.5):
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); marker(ctx, 0, 0, n, label, p, side); ctx.restore()

def lab(ctx, s, x, y, p, col='#ffffff', size=44, bg=(0.02, 0.03, 0.1, 0.85), maxw=700):
    if p <= 0.01: return
    w = min(text_w(ctx, s, size), maxw) + 50; ctx.save(); ctx.translate(x, y); sc = back(clamp(p)); ctx.scale(sc, sc)
    rrect(ctx, -w/2, -size*0.95, w, size*1.6, 14); ctx.set_source_rgba(*bg); ctx.fill(); ftext(ctx, s, 0, size*0.32, size, col, maxw); ctx.restore()

def title_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_red'); glow(ctx, 540, 600, 520, (1, 0.85, 0.45), 0.4); q = back(prog(lt_, 0.1, 0.5)) + 0.001
    ctx.save(); ctx.translate(540, 640); ctx.scale(q*1.4, q*1.4); qpaper(ctx, 40, 20, 0.8, 0.08); packet(ctx, -40, 160, 0.9, 'cut', -0.1); ctx.restore()
    text(ctx, '?', 540, 300 + 12*math.sin(t*3), 200, '#ffd23f'); ftext(ctx, 'ഡിറ്റക്ടീവ് അർജുൻ', 1340, 190, 56, '#f0c860', alpha=prog(lt_, 0.1, 0.4))
    for k, (tx, yy, sz, c) in enumerate((('ആരാണ്', 400, 100, '#ffffff'), ('ചോദ്യപേപ്പർ', 560, 124, '#ffd23f'), ('മോഷ്ടിച്ചത്?', 710, 100, '#ffffff'))): ftext(ctx, tx, 1340, yy, sz, c, 900, alpha=prog(lt_, 0.4 + k*0.3, 0.3))

def keybox_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    q = back(prog(lt_, 0.0, 0.4)) + 0.001
    ctx.save(); ctx.translate(960, 560); ctx.scale(q*1.3, q*1.3); keybox(ctx, 0, 0, 1.0, prog(lt_, 1.2, 0.4)); ctx.restore()
    lab(ctx, 'സ്റ്റാഫ് റൂമിലെ താക്കോൽപ്പെട്ടി', 960, 140, prog(lt_, 0.6, 0.3), '#ffd23f', 54)
    lab(ctx, 'ജീവനക്കാർക്കെല്ലാം അറിയാം', 960, 960, prog(lt_, 2.4, 0.3), '#ffffff', 48)

def wa_screen(t, with_photo=True):
    def c(ctx):
        ctx.rectangle(-144, -296, 288, 592); ctx.set_source_rgba(*hexc('#e8ddd0')); ctx.fill()
        ctx.rectangle(-144, -296, 288, 70); ctx.set_source_rgba(*hexc('#0e5a4a')); ctx.fill()
        mltext.draw(ctx, 'ബി.എ. ക്ലാസ് ഗ്രൂപ്പ്', 0, -258, 24, color=(1, 1, 1), stroke=None, max_w=250, max_lines=1)
        rrect(ctx, -130, -200, 200, 40, 8); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        mltext.draw(ctx, 'നാളെ പരീക്ഷ!', -30, -180, 18, color=(0.2, 0.2, 0.2), stroke=None, max_w=180, max_lines=1)
        if with_photo:
            rrect(ctx, -110, -140, 240, 240, 10); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
            leak_photo(ctx, -100, -130, 220, 154, t)
            mltext.draw(ctx, 'അജ്ഞാത നമ്പർ', 10, 50, 18, color=(0.8, 0.2, 0.2), stroke=None, max_w=200, max_lines=1)
            text(ctx, '11:20 PM', 80, 85, 16, '#6a6a6a')
    return c

def leak_card(ctx, t, lt_):
    bgs.paint(ctx, 'card')
    q = back(prog(lt_, 0.0, 0.4)) + 0.001
    ctx.save(); ctx.translate(700, 560); ctx.scale(q*1.35, q*1.35); phone(ctx, 0, 0, 1.0, wa_screen(t, lt_ > 0.8)); ctx.restore()
    lab(ctx, 'രാത്രി 11:20', 1400, 420, prog(lt_, 1.2, 0.3), '#ffd23f', 64)
    lab(ctx, 'ചോദ്യപേപ്പർ ചോർന്നു!', 1400, 600, prog(lt_, 2.2, 0.3), '#ff8a7a', 60)

PHX, PHY, PHW, PHH = 310, 190, 1300, 910
def photo_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card')
    rrect(ctx, PHX - 16, PHY - 16, PHW + 32, PHH*0.78 + 32, 18); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ph = PHH*0.78
    leak_photo(ctx, PHX, PHY, PHW, ph, t)
    sx, sy = PHW/1000, ph/700
    ccx, ccy = PHX + PH_CLOCK[0]*sx, PHY + PH_CLOCK[1]*sy
    wx, wy = PHX + 800*sx, PHY + 615*sy
    if mode == 'show':
        bigmark(ctx, PHX + 240*sx, PHY + 40*sy, 1, 'ജനൽ', prog(lt_, 0.6, 0.3), 1, 1.3)
        bigmark(ctx, PHX + 520*sx, PHY + 330*sy, 2, 'ചോദ്യപേപ്പർ', prog(lt_, 1.4, 0.3), 1, 1.3)
    if mode == 'e1':
        p = prog(lt_, 0.3, 0.5)
        ctx.arc(ccx, ccy, 80, 0, 2*math.pi*p); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.set_line_width(8); ctx.stroke()
        q = back(prog(lt_, 0.8, 0.4))
        if q > 0.02:
            ctx.save(); ctx.translate(1480, 420); ctx.scale(q, q)
            ctx.arc(0, 0, 190, 0, 2*math.pi); ctx.set_source_rgba(0.02, 0.03, 0.1, 0.9); ctx.fill()
            clockface(ctx, 0, 0, 150, NIGHT, True); ctx.restore()
            ctx.move_to(ccx + 80, ccy); ctx.line_to(1480 - 190*q, 420); ctx.set_source_rgba(*hexc('#ffd23f', q)); ctx.set_line_width(5); ctx.stroke()
        lab(ctx, 'ടവർ ക്ലോക്ക്: 11:05', 1480, 700, prog(lt_, 1.8, 0.3), '#ffd23f', 52)
    if mode in ('hand', 'e2'):
        p = prog(lt_, 0.3, 0.5)
        ctx.arc(wx, wy, 150, 0, 2*math.pi*p); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.set_line_width(8); ctx.stroke()
        if mode == 'hand': bigmark(ctx, wx - 240, wy - 170, 3, 'കള്ളന്റെ കൈ', prog(lt_, 0.8, 0.3), -1, 1.3)
    if mode == 'e2':
        lab(ctx, 'വലതു കൈ', wx - 120, wy - 240, prog(lt_, 1.0, 0.3), '#ffffff', 50)
        lab(ctx, 'സ്റ്റീൽ വാച്ച്!', 760, PHY + ph + 80, prog(lt_, 2.2, 0.3), '#ffd23f', 58)
    if mode in ('q1', 'q2'):
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()

def window_match(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    for i, head in enumerate(('ഫോട്ടോയിലെ ജനൽ', 'പ്രിൻസിപ്പലിന്റെ ഓഫീസ്')):
        x = 110 + i*880; q = prog(lt_, 0.2 + i*1.0, 0.4)
        if q <= 0: continue
        ctx.push_group()
        ctx.save(); rrect(ctx, x, 230, 820, 560, 24); ctx.clip()
        if i == 0: leak_photo(ctx, x - 80, 180, 1800, 1260, t)
        else:
            ctx.translate(x, 230); ctx.scale(820/560, 820/560); ctx.translate(-OFFWIN14[0] + 20, -OFFWIN14[1] + 40); bgs.paint(ctx, 'off14'); hands(ctx, *WCLK, (11, 5))
        ctx.restore()
        rrect(ctx, x, 230, 820, 560, 24); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.set_line_width(6); ctx.stroke()
        lab(ctx, head, x + 410, 170, 1.0, '#ffd23f', 44, maxw=760)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(q)
    lab(ctx, 'ഒരേ ഇരുമ്പഴി ജനൽ, ഒരേ ക്ലോക്ക്!', 960, 860, prog(lt_, 2.6, 0.3), '#2ad06a', 50)

WR = [('വിവേക്', 'V', True, 'വലതു കൈ'), ('ശ്രീലത', 'L', False, 'ഇടതു കൈ'), ('അയ്യപ്പൻ', 'Y', False, 'വാച്ച് ഇല്ല'), ('കുഞ്ഞുമോൻ', 'K', True, 'വലതു കൈ')]
def watch_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card')
    for i, (nm, k, right, sub) in enumerate(WR):
        x = 60 + i*460; q = prog(lt_, 0.1 + i*0.35, 0.3) if mode == 'all' else 1.0
        if mode == 'two' and not right: q *= 0.35
        if q <= 0: continue
        sp = SPEC[k]; sleeve = sp['shirt'] if sp['top'] != 'saree' else sp['top_col']
        ctx.push_group(); panel(ctx, x, 140, 420, 820, '#24305a', '#2ad06a' if (mode == 'two' and right) else '#1e6ae8')
        wrist(ctx, x + 210, 560, 0.95, sp['skin'], sleeve, sp.get('watch') is not None, sp.get('watch_col', '#c8ccd4'))
        ftext(ctx, nm, x + 210, 240, 56, '#ffffff', 380); lab(ctx, 'വാച്ച്: ' + sub if sp.get('watch') else sub, x + 210, 890, 1.0, '#ffd23f' if right else '#9ad0ff', 38, maxw=370)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(q)
    if mode == 'two':
        for i in (0, 3): tick(ctx, 60 + i*460 + 210, 330, 55, prog(lt_, 0.5, 0.3))
        lab(ctx, 'വലതു കൈയിൽ വാച്ച്: 2 പേർ', 960, 1030, prog(lt_, 1.0, 0.3), '#2ad06a', 44, maxw=900)

def watch_match(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    rrect(ctx, 110, 240, 820, 580, 24); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ctx.save(); rrect(ctx, 120, 250, 800, 560, 20); ctx.clip(); leak_photo(ctx, -560, -290, 1700, 1190, t); ctx.restore()
    lab(ctx, 'ഫോട്ടോയിലെ കൈ', 520, 180, 1.0, '#ffd23f', 44)
    q = prog(lt_, 0.8, 0.4)
    ctx.push_group(); panel(ctx, 1080, 160, 720, 760, '#24305a', '#2ad06a'); wrist(ctx, 1440, 560, 0.95, KUNJ['skin'], KUNJ['shirt'], True); ftext(ctx, 'കുഞ്ഞുമോൻ', 1440, 250, 56, '#ffffff', 600)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(q)
    lab(ctx, 'ഒരേ സ്റ്റീൽ വാച്ച്, വലതു കൈയിൽ!', 960, 990, prog(lt_, 2.0, 0.3), '#2ad06a', 52)

def cal_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card')
    calendar(ctx, 560, 110, 800, 880, hi=prog(lt_, 0.4, 0.4) if mode == 'e' else 0.0)
    if mode == 'show':
        cw, chh = 800/7, 880*0.8/5.6
        bigmark(ctx, 560 + cw*3.5 - 60, 110 + 880*0.2 + chh*2.2 - 80, 1, 'ഇന്നലെ', prog(lt_, 0.8, 0.3), -1, 1.2)
        bigmark(ctx, 560 + cw*4.5 + 60, 110 + 880*0.2 + chh*2.2 - 80, 2, 'ഇന്ന്', prog(lt_, 1.6, 0.3), 1, 1.2)
    if mode == 'e':
        q = back(prog(lt_, 1.0, 0.4))
        if q > 0.02:
            ctx.save(); ctx.translate(250, 520); ctx.scale(q, q); ctx.arc(0, 0, 130, 0, 2*math.pi); ctx.set_source_rgba(0.02, 0.02, 0.04, 1); ctx.fill_preserve(); ctx.set_source_rgba(0.5, 0.5, 0.6, 1); ctx.set_line_width(4); ctx.stroke(); ctx.restore()
            lab(ctx, 'അമാവാസി', 250, 740, q, '#ffd23f', 52)
        q2 = back(prog(lt_, 2.0, 0.4))
        if q2 > 0.02:
            ctx.save(); ctx.translate(1660, 520); ctx.scale(q2, q2); fullmoon(ctx, 0, 0, 120, 0.9); ctx.restore(); xmark(ctx, 1660, 520, 120, prog(lt_, 2.6, 0.3))
            lab(ctx, 'ചന്ദ്രനില്ല!', 1660, 740, q2, '#ff8a7a', 52)

def call_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    q = back(prog(lt_, 0.0, 0.4)) + 0.001
    ctx.save(); ctx.translate(700, 760); ctx.scale(q*1.5, q*1.5); laptop(ctx, 0, 0, 1.0, t); ctx.restore()
    lab(ctx, 'യൂണിവേഴ്സിറ്റി മീറ്റിംഗ്', 1460, 330, prog(lt_, 0.8, 0.3), '#ffffff', 46)
    lab(ctx, '10:32 – 11:28', 1460, 470, prog(lt_, 1.6, 0.3), '#ffd23f', 64)
    lab(ctx, 'കൺട്രോളർ ഉറപ്പിച്ചു', 1460, 620, prog(lt_, 3.6, 0.3), '#2ad06a', 46)
    tick(ctx, 1460, 770, 60, prog(lt_, 4.2, 0.3))

def wedding_card(ctx, t, lt_):
    bgs.paint(ctx, 'card')
    q = back(prog(lt_, 0.0, 0.4)) + 0.001
    ctx.save(); ctx.translate(760, 560); ctx.scale(q, q); ctx.rotate(-0.04)
    rrect(ctx, -430, -330, 860, 660, 10); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ctx.rectangle(-400, -300, 800, 560); ctx.set_source(lin(ctx, 0, -300, 0, 260, [(0, '#8a1a2a'), (1, '#4a0a14')])); ctx.fill()
    for k in range(14): ctx.arc(-380 + k*58, -270, 10, 0, 2*math.pi); ctx.set_source_rgba(1, 0.85, 0.4, 0.9); ctx.fill()
    for k in range(5): ctx.move_to(-380 + k*190, -300); ctx.curve_to(-350 + k*190, -200, -320 + k*190, -200, -290 + k*190, -300); ctx.set_source_rgba(1, 0.6, 0.1, 0.9); ctx.set_line_width(10); ctx.stroke()
    ctx.save(); ctx.rectangle(-400, -300, 800, 560); ctx.clip()
    human(ctx, -140, 380, 0.62, SREE, dict(face=1, expr='smile'), t, shadow=False)
    human(ctx, 80, 380, 0.6, dict(SREE, top_col='#e0b23a', bot_col='#e0b23a', shirt='#c8302a', border='#c8302a', name='BRIDE', watch=None), dict(face=-1, expr='smile'), t, shadow=False)
    human(ctx, 240, 380, 0.64, RADHA | dict(name='GROOM', hair='#15110e', hairstyle='short', stache='light', glasses=None, top_col='#f8f0d8', shirt='#f8f0d8'), dict(face=-1, expr='smile'), t, shadow=False)
    ctx.restore()
    text(ctx, '11:05 PM', 300, 300, 30, '#ff9a2a')
    ctx.restore()
    lab(ctx, 'തൃശ്ശൂർ, കല്യാണ റിസപ്ഷൻ', 1500, 420, prog(lt_, 1.0, 0.3), '#ffd23f', 44, maxw=640)
    lab(ctx, 'ഫോട്ടോയിൽ സമയം: 11:05', 1500, 580, prog(lt_, 2.2, 0.3), '#ffffff', 44, maxw=640)

def lie_card(ctx, t, lt_):
    bgs.paint(ctx, 'card')
    for i, (moon, head, col) in enumerate(((True, 'കുഞ്ഞുമോൻ പറഞ്ഞത്: പൂർണ്ണചന്ദ്രൻ', '#ffd23f'), (False, 'സത്യം: അമാവാസി, കൂരിരുട്ട്', '#2ad06a'))):
        x = 80 + i*900; q = prog(lt_, 0.2 + i*1.4, 0.4)
        if q <= 0: continue
        ctx.push_group()
        ctx.save(); rrect(ctx, x, 220, 860, 520, 24); ctx.clip(); ctx.translate(x, 220); ctx.scale(860/W, 520/H)
        pond_world(ctx, t, B[0], [('K', 760, 1010, SI*1.2, dict(face=1, expr='smile', arm_r='hold', hold_prop='rod'))] if moon else [], moon, sep=moon, fish=3 if moon else 0)
        if not moon: darkness(ctx, 0.2); lab(ctx, 'കൂരിരുട്ട്', W/2, H/2, 1.0, '#9ad0ff', 90)
        ctx.restore()
        rrect(ctx, x, 220, 860, 520, 24); ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(6); ctx.stroke()
        lab(ctx, head, x + 430, 160, 1.0, col, 40, maxw=820)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(q)
    xmark(ctx, 510, 480, 160, prog(lt_, 2.8, 0.3))
    lab(ctx, 'അസാധ്യം! കുഞ്ഞുമോൻ കള്ളം പറഞ്ഞു', 960, 880, prog(lt_, 3.4, 0.3), '#ff8a7a', 56)

def evidence_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue'); glow(ctx, 760, 640, 520, (1, 0.9, 0.6), 0.35)
    ctx.save(); ctx.translate(700, 940); ctx.scale(1.5, 1.5); tiffin_bag(ctx, 0, 0, 1.0, sprog(lt_, 0.4, 1.2), t); ctx.restore()
    q = back(prog(lt_, 2.0, 0.4)) + 0.001
    ctx.save(); ctx.translate(1450, 560); ctx.scale(q*1.15, q*1.15); phone(ctx, 0, 0, 1.0, wa_screen(t, True)); ctx.restore()
    lab(ctx, 'മുറിച്ച യൂണിവേഴ്സിറ്റി സീൽ!', 700, 140, prog(lt_, 1.4, 0.3), '#2ad06a', 56)
    lab(ctx, 'ഫോണിൽ അതേ ഫോട്ടോ', 1450, 1000, prog(lt_, 2.6, 0.3), '#ffd23f', 44)

def recap_card(ctx, t, lt_):
    bgs.paint(ctx, 'card')
    tiles = [('ഫോട്ടോയിലെ ക്ലോക്ക്', 'ഓഫീസിൽ, രാത്രി 11:05'), ('വാച്ച് വലതു കൈയിൽ', 'വിവേക്, കുഞ്ഞുമോൻ'), ('കലണ്ടർ', 'ഇന്നലെ അമാവാസി'), ('നാലു പേരുടെ മൊഴി', 'ആരാണ് കള്ളം പറഞ്ഞത്?')]
    for i, (a, b2) in enumerate(tiles):
        x = 140 + (i % 2)*840; y = 250 + (i//2)*325; q = prog(lt_, 0.1 + i*0.2, 0.3); panel(ctx, x, y, 800, 300)
        ctx.save(); rrect(ctx, x + 40, y + 40, 330, 220, 14); ctx.clip()
        ctx.rectangle(x + 40, y + 40, 330, 220); ctx.set_source_rgba(*hexc('#101830')); ctx.fill()
        if i == 0: ctx.translate(x + 205, y + 150); clockface(ctx, 0, 0, 90, NIGHT, True)
        elif i == 1: ctx.translate(x + 205, y + 150); wrist(ctx, 0, 30, 0.42, KUNJ['skin'], '#8a8a9a', True)
        elif i == 2: calendar(ctx, x + 95, y + 45, 220, 210)
        else: ctx.translate(x + 40, y + 40); ctx.scale(330/W, 220/H); lineup_world(ctx, t, B[0])
        ctx.restore()
        ftext(ctx, a, x + 590, y + 120, 40, '#ffffff', 380, alpha=q); ftext(ctx, b2, x + 590, y + 200, 34, '#ffd23f', 380, alpha=q)

def end_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    ctx.save(); ctx.translate(960, 820); ctx.scale(0.9, 0.9); clockface(ctx, 0, 0, 150, (6, 0), True); ctx.restore()
    human(ctx, 330, 1040, 0.95, ARJUN, dict(face=1, expr='smile', arm_r='wave'), t); human(ctx, 1590, 1040, 0.95, MEENU, dict(face=-1, expr='laugh', arm_l='chips', arm_r='eat'), t)
    ftext(ctx, 'നിങ്ങൾ കള്ളനെ കണ്ടുപിടിച്ചോ?', W/2, 200, 70, '#ffffff', 1100, alpha=prog(lt_, 0.1, 0.4)); ftext(ctx, 'ഉത്തരം കമന്റ് ചെയ്യൂ!', W/2, 300, 58, '#ffd23f', 1100, alpha=prog(lt_, 1.0, 0.4))
    q = prog(lt_, 2.5, 0.4); pp = 1 + 0.05*math.sin(t*6); ctx.save(); ctx.translate(W/2, 440); ctx.scale(back(q)*pp + 0.001, back(q)*pp + 0.001); rrect(ctx, -330, -70, 660, 140, 70); ctx.set_source_rgba(*hexc('#e62117')); ctx.fill()
    ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(66); e = ctx.text_extents('SUBSCRIBE'); ctx.move_to(-e.width/2 - e.x_bearing, 24); ctx.set_source_rgba(1, 1, 1, 1); ctx.show_text('SUBSCRIBE'); ctx.restore()
    ftext(ctx, 'കൂടുതൽ രഹസ്യങ്ങൾക്ക്', W/2, 585, 50, '#ffffff', 1000, alpha=q)

# ------------------------------------------------------------------ shots
def sub_index(lt_, dur, n_sub): return min(n_sub - 1, int(lt_/(dur/n_sub)))
def fcam(k, x, z=3.0, floor=F, s=SI, dy=40): g = geo(SPEC[k]); return (x, floor + g['hc']*s + dy*(3.0/z), z)
def wk(p): return 0.6 if 0 < p < 1 else 0

OFF = ('off_seal', 'alm_cu', 'r_seal_cu', 'packet_sealed', 'off_dark', 'dark_cu', 'off_group', 'packet_cut', 'arjun_phone', 'y_cu', 'meenu_cu', 'fb_torch',
       'staff_wide', 'l_cu', 'y_cu2', 'v_cu', 'k_cu', 'meenu_cu2', 'cal_wide', 'r_cu', 'y_cu3', 'meenu_dark', 'arjun_smile',
       'point_wide', 'k_shock', 'k_angry', 'k_angry2', 'arjun_point_cu', 'bag_open', 'k_confess', 'police_take', 'r_thanks', 'end_group', 're_photo', 're_photo_cu', 're_tape')
COL = ('col_wide', 'tower_cu', 'col_night', 'gate_y', 'arrive_col', 'arrive_cu', 'meenu_col', 'arjun_col', 'gate_y2', 're_wall', 'dawn_col', 'meenu_end', 'meenu_end_cu', 'arjun_laugh', 'fb_dark_sky')
HOST = ('fb_vivek_phone', 'r_shock', 'fb_hostel')
POND = ('fb_pond', 'fb_pond2')

def shot(name, b, t, lt_, dur):
    mp = dict(arm_l='chips', arm_r='eat' if b.get('meenu_eat') else 'down', expr='smile' if b['spk'] == 'M' else 'neutral')
    ap = dict(arm_l='notebook', arm_r='write' if b['spk'] != 'A' else 'chin', expr='think')
    if name in OFF:
        E = E_OFF; people = []; alm = 0.0; pst = 'cut'; lamp = True; dark = 0.0; torch = None; clock = (12, 20); pdesk = None; paper = False; st = None; sep = False; cal_hi = 0.0
        group = [('R', 300, E, SI, dict(face=1, expr='sad')), ('A', 560, E, SI, dict(ap, face=1)), ('M', 760, E, SI, dict(mp, face=1)),
                 ('V', 1180, E, SI, dict(face=-1, expr='neutral')), ('L', 1370, E, SI, dict(face=-1, expr='neutral')), ('K', 1560, E, SI, dict(face=-1, expr='neutral')), ('Y', 1760, E, SI, dict(face=-1, expr='neutral'))]
        if name in ('off_seal', 'alm_cu', 'r_seal_cu', 'packet_sealed'):
            clock = (6, 0); pst = 'sealed'; st = 'വൈകുന്നേരം 6:00'
            alm = 1.0 if name != 'off_seal' or lt_ < dur*0.65 else 1 - sprog(lt_, dur*0.65, 0.6)
            pin = name == 'r_seal_cu' and lt_ < dur*0.5
            people = [('R', 1300, E, SI, dict(face=1, expr='neutral', arm_r='give' if name != 'r_seal_cu' else 'hold', give_prop='packet' if pin else None, hold_prop='packet' if pin else None))]
            if name == 'packet_sealed': pdesk = 'sealed'
        if name in ('off_dark', 'dark_cu'):
            clock = (11, 0 + int(clamp(lt_/dur)*5)); lamp = False; dark = 0.82; st = 'രാത്രി 11:00'
            sx_ = lerp(1500, 1100, sprog(lt_, 0.2, dur*0.8)); torch = (sx_, 640)
            people = [('K', sx_, E, SI, dict(face=-1, expr='neutral', arm_r='torch'))] if name == 'off_dark' else []
            if name == 'dark_cu': alm = 1.0; torch = (ALM[0] + ALM[2]/2, 600)
            def d(ctx):
                off_world(ctx, t, b, (), alm, 'sealed', lamp, 0.0, None, clock)
                ctx.push_group()
                if name == 'off_dark': human(ctx, sx_, E, SI, KUNJ, dict(face=-1, arm_r='hold', hold_prop='phonelight'), t)
                ctx.pop_group_to_source(); ctx.paint_with_alpha(0.35)
                darkness(ctx, dark, torch, 240)
                stamp(ctx, st)
            cams = {'off_dark': [(960, 580, 1.05), (1200, 620, 1.5)], 'dark_cu': [(ALM[0] + ALM[2]/2, 600, 2.2)]}[name]
            return d, cams
        if name == 'fb_torch':
            clock = (11, 6); lamp = False; dark = 0.55; sep = True; st = 'രാത്രി 11:06'
            p = sprog(lt_, 0.3, dur*0.7); people = [('Y', lerp(1900, 1250, p), E, SI, dict(face=-1, expr='think', arm_r='torch', walk=wk(p)))]; torch = (lerp(1700, 1000, p), 640)
        if name in ('off_group', 'packet_cut', 'arjun_phone', 'y_cu', 'meenu_cu', 'staff_wide', 'l_cu', 'y_cu2', 'v_cu', 'k_cu', 'meenu_cu2', 'cal_wide', 'r_cu', 'y_cu3', 'meenu_dark', 'arjun_smile'):
            people = [list(p_) for p_ in group]; st = 'രാത്രി 12:20'
            for p_ in people:
                k = p_[0]
                if k == 'A' and name == 'arjun_phone': p_[4] = dict(face=1, expr='think', arm_r='hold', hold_prop='phone', arm_l='chin')
                if k == 'A' and name == 'cal_wide': p_[4] = dict(face=1, expr='think', arm_r='point', arm_l='hip')
                if k == 'A' and name == 'arjun_smile': p_[4] = dict(face=1, expr='smile', arm_r='chin', arm_l='hip')
                if k == 'Y' and name.startswith('y_cu'): p_[4] = dict(face=-1, expr='neutral', arm_r='torch')
                if k == 'V' and name == 'v_cu': p_[4] = dict(face=-1, expr='sad', arm_r='up')
                if k == 'K' and name == 'k_cu': p_[4] = dict(face=-1, expr='neutral', arm_r='up')
                if k == 'L' and name == 'l_cu': p_[4] = dict(face=-1, expr='smile', arm_r='up')
                if k == 'M' and name == 'meenu_dark': p_[4] = dict(mp, face=1, expr='laugh')
                if k == 'R' and name == 'r_cu': p_[4] = dict(face=1, expr='neutral', arm_r='point')
            people = [tuple(p_) for p_ in people]
            if name in ('off_group', 'packet_cut'): alm = 1.0
            if name == 'packet_cut': alm = 1.0; pdesk = 'cut'
            if name == 'cal_wide': cal_hi = prog(lt_, 0.8, 0.4)
            if name == 'meenu_dark': lamp = False; dark = 0.7; torch = (760, 560)
        if name in ('re_photo', 're_photo_cu', 're_tape'):
            clock = (11, 5) if name != 're_tape' else (11, 8); lamp = False; sep = True; st = 'സംഭവിച്ചത്'; dark = 0.7; alm = 1.0
            pdesk = 'cut'; paper = name != 're_tape'; torch = (1000, 760)
            people = [('K', 1150, E, SI, dict(face=-1, expr='smug', arm_r='hold', hold_prop='phonelight', arm_l='down'))]
            if name == 're_tape': torch = (1700, 640); people = [('K', 760, E, SI, dict(face=1, expr='scared', arm_r='down'))]
        if name in ('point_wide', 'k_shock', 'k_angry', 'k_angry2', 'arjun_point_cu', 'bag_open', 'k_confess'):
            st = 'രാത്രി 12:50'
            ke = {'point_wide': 'shock', 'k_shock': 'shock', 'k_angry': 'angry', 'k_angry2': 'angry', 'arjun_point_cu': 'scared', 'bag_open': 'scared', 'k_confess': 'sad'}[name]
            people = [('R', 300, E, SI, dict(face=1, expr='angry')), ('M', 520, E, SI, dict(mp, face=1, expr='shock' if name == 'point_wide' else 'smile')),
                      ('A', 760, E, SI, dict(face=1, arm_l='hip', arm_r='point' if name in ('point_wide', 'k_shock', 'arjun_point_cu', 'bag_open') else 'chin', expr='neutral')),
                      ('K', 1180, E, SI, dict(face=-1, expr=ke, arm_l='up' if ke == 'shock' else ('hip' if ke == 'angry' else 'down'), look=(0, 0.9) if ke == 'sad' else (0, 0))),
                      ('V', 1430, E, SI, dict(face=-1, expr='shock')), ('L', 1620, E, SI, dict(face=-1, expr='shock')), ('Y', 1800, E, SI, dict(face=-1, expr='shock'))]
        if name == 'police_take':
            st = 'രാത്രി 1:10'; p = prog(lt_, 0.1, 3.2)
            people = [('P', lerp(1200, 360, p), E, SI, dict(face=-1, walk=wk(p))), ('K', lerp(1400, 560, p), E, SI, dict(face=-1, expr='sad', arm_l='cuffed', arm_r='cuffed', walk=wk(p), look=(0, 0.8))),
                      ('A', 1500, E, SI, dict(face=-1, expr='neutral', arm_l='hip')), ('M', 1700, E, SI, dict(mp, face=-1))]
        if name in ('r_thanks', 'end_group'):
            st = 'രാത്രി 1:20'; lamp = True
            people = [('R', 520, E, SI, dict(face=1, expr='laugh', arm_l='up', arm_r='up')), ('V', 300, E, SI, dict(face=1, expr='smile')), ('A', 1300, E, SI, dict(face=-1, expr='smile', arm_l='hip')),
                      ('M', 1520, E, SI, dict(mp, face=-1, expr='laugh')), ('L', 1720, E, SI, dict(face=-1, expr='smile'))]
        def d(ctx):
            off_world(ctx, t, b, people, alm, pst, lamp, 0.0, None, clock, pdesk, paper, cal_hi)
            if name == 'bag_open': tiffin_bag(ctx, 1180, DESK14[1] - 4, 0.55, sprog(lt_, 0.8, 1.0), t)
            if dark > 0: darkness(ctx, dark, torch, 300)
            if name == 'packet_cut': marker(ctx, 930, DESK14[1] - 150, 1, 'സീൽ മുറിച്ചു, ടേപ്പ് ഒട്ടിച്ചു', prog(lt_, 0.4, 0.3), 1)
            if name == 'cal_wide': marker(ctx, CAL[0] + CAL[2] + 40, CAL[1] + 120, 1, 'കലണ്ടർ', prog(lt_, 0.5, 0.3), 1)
            if sep: sepia(ctx)
            if st: stamp(ctx, st)
        pos = {p_[0]: p_[1] for p_ in people}
        def fc(k, z=2.4, fl=E): return fcam(k, pos.get(k, 960), z, fl)
        ALMC = (ALM[0] + ALM[2]/2, 600, 2.0)
        cams = {'off_seal': [(1100, 600, 1.3), ALMC], 'alm_cu': [ALMC, (ALM[0] + ALM[2]/2, 560, 2.6)], 'r_seal_cu': [fc('R', 2.4), (1350, 600, 1.6)], 'packet_sealed': [(990, DESK14[1] - 40, 3.6)],
                'fb_torch': [(1300, 600, 1.2), (1200, 620, 1.6)], 'off_group': [(960, 600, 1.05), (1300, 600, 1.4)], 'packet_cut': [(1040, DESK14[1] - 60, 3.0), (960, 700, 2.0)],
                'arjun_phone': [fc('A', 2.4), (640, 640, 1.6)], 'y_cu': [fc('Y', 2.4)], 'meenu_cu': [fc('M', 2.4)], 'staff_wide': [(1300, 600, 1.3), (960, 600, 1.05)],
                'l_cu': [fc('L', 2.4)], 'y_cu2': [fc('Y', 2.4)], 'v_cu': [fc('V', 2.4), (1250, 620, 1.6)], 'k_cu': [fc('K', 2.4)], 'meenu_cu2': [fc('M', 2.4)],
                'cal_wide': [(1100, 450, 1.5), (CAL[0] + CAL[2]/2, CAL[1] + CAL[3]/2, 2.8)], 'r_cu': [fc('R', 2.4)], 'y_cu3': [fc('Y', 2.4)], 'meenu_dark': [fc('M', 2.2)], 'arjun_smile': [fc('A', 2.4)],
                're_photo': [(1050, 650, 1.5), (1000, DESK14[1] - 40, 3.0)], 're_photo_cu': [(1000, DESK14[1] - 40, 3.4)], 're_tape': [(900, 620, 1.4), (1300, 620, 1.2)],
                'point_wide': [(960, 600, 1.08), (980, 620, 1.45)], 'k_shock': [fc('K', 2.5)], 'k_angry': [fc('K', 2.4), (1000, 620, 1.6)], 'k_angry2': [fc('K', 2.4)],
                'arjun_point_cu': [fc('A', 2.4), (980, 640, 1.6)], 'bag_open': [(1180, DESK14[1] - 60, 3.0)], 'k_confess': [fc('K', 2.4), (1100, 640, 1.6)],
                'police_take': [(960, 580, 1.1), (760, 640, 1.5)], 'r_thanks': [fc('R', 2.2), (760, 640, 1.5)], 'end_group': [(1000, 600, 1.1)]}[name]
        return d, cams
    if name in COL:
        people = []; clock = (12, 10); st = None; sep = False; dawn = 0.0; E = E_COL
        if name == 'col_wide': clock = (5, 50); st = 'പാലക്കാട്'
        if name == 'tower_cu': clock = (5, 52)
        if name in ('col_night', 'gate_y', 'fb_dark_sky'): clock = (10, 45); st = 'രാത്രി 10:45'
        if name in ('gate_y', 'gate_y2'): people = [('Y', 1520, E, SI*1.05, dict(face=-1, expr='neutral', arm_r='torch', arm_l='hold', hold_prop='lathi'))]
        if name == 'gate_y2': clock = (11, 0); sep = True; st = 'രാത്രി 11:00'
        if name in ('arrive_col', 'arrive_cu', 'meenu_col', 'arjun_col'):
            p = prog(lt_, 0, 3.0) if name == 'arrive_col' else 1.0; clock = (12, 5); st = 'രാത്രി 12:05'
            people = [('A', lerp(200, 900, p), E, SI*1.05, dict(ap, face=1, walk=wk(p)) if name != 'arjun_col' else dict(face=1, expr='smile', arm_r='chin', arm_l='hip')),
                      ('M', lerp(40, 700, p), E, SI*1.05, dict(mp, face=1, walk=wk(p))), ('R', 1220, E, SI*1.05, dict(face=-1, expr='sad')), ('Y', 1420, E, SI*1.05, dict(face=-1, expr='neutral', arm_r='torch'))]
        if name == 're_wall':
            clock = (11, 0); sep = True; st = 'സംഭവിച്ചത്'; p = prog(lt_, 0.3, 3.2)
            people = [('K', lerp(120, 700, p), E, SI*1.05, dict(face=1, expr='smug', walk=wk(p), arm_r='hold', hold_prop='phone'))]
        if name in ('dawn_col', 'meenu_end', 'meenu_end_cu', 'arjun_laugh'):
            clock = (6, 0); dawn = 1.0; st = 'രാവിലെ 6:00'
            if name != 'dawn_col':
                people = [('A', 820, E, SI*1.1, dict(face=1, expr='laugh' if name == 'arjun_laugh' else 'smile', arm_l='hip')), ('M', 1060, E, SI*1.1, dict(mp, face=-1 if name != 'arjun_laugh' else 1, expr='laugh'))]
        def d(ctx):
            col_world(ctx, t, b, people, clock, dawn)
            if name in ('col_night', 'fb_dark_sky', 'gate_y', 'gate_y2', 're_wall'): darkness(ctx, 0.45 if name != 'fb_dark_sky' else 0.6, (1520, 700) if name.startswith('gate') else None, 220)
            if name == 'fb_dark_sky': lab(ctx, 'ചന്ദ്രനില്ല', 960, 160, prog(lt_, 0.6, 0.3), '#ffd23f', 56)
            if sep: sepia(ctx)
            if st: stamp(ctx, st)
        pos = {p_[0]: p_[1] for p_ in people}
        def fc(k, z=2.4): return fcam(k, pos.get(k, 960), z, E, SI*1.05)
        tw = (TOWER[0], TOWER[1] + 40, 3.0)
        cams = {'col_wide': [(960, 540, 1.0), (960, 500, 1.2)], 'tower_cu': [tw, (TOWER[0], TOWER[1] + 100, 2.0)], 'col_night': [(960, 540, 1.0), (700, 560, 1.3)], 'gate_y': [(1600, 700, 1.8), fc('Y', 2.4)],
                'fb_dark_sky': [(960, 400, 1.2), (960, 540, 1.0)], 'gate_y2': [(1600, 700, 1.7)], 'arrive_col': [(800, 620, 1.25)], 'arrive_cu': [fc('A', 2.3), fc('R', 2.3)], 'meenu_col': [fc('M', 2.4), (900, 640, 1.5)],
                'arjun_col': [fc('A', 2.4)], 're_wall': [(500, 620, 1.3), (700, 640, 1.6)], 'dawn_col': [(960, 540, 1.0), tw], 'meenu_end': [(940, 700, 1.6)], 'meenu_end_cu': [fc('M', 2.4), fc('M', 2.0)], 'arjun_laugh': [fc('A', 2.4)]}[name]
        return d, cams
    if name in HOST:
        E = 1040
        if name == 'fb_vivek_phone': people = [('V', 700, E, SI*1.05, dict(face=1, expr='shock', arm_r='hold', hold_prop='phone'))]; st = 'രാത്രി 11:30'; lap = True
        elif name == 'r_shock': people = [('R', 900, E, SI*1.05, dict(face=1, expr='shock', arm_r='hold', hold_prop='phone', arm_l='up'))]; st = 'രാത്രി 11:32'; lap = False
        else: people = [('V', 700, E, SI*1.05, dict(face=1, expr='neutral', arm_r='write', arm_l='notebook'))]; st = 'രാത്രി 10:30 – 11:28'; lap = True
        def d(ctx):
            host_world(ctx, t, b, people, lap)
            if name == 'fb_hostel': sepia(ctx)
            stamp(ctx, st)
        pos = {p_[0]: p_[1] for p_ in people}
        def fc(k, z=2.4): return fcam(k, pos.get(k, 960), z, E, SI*1.05)
        cams = {'fb_vivek_phone': [(900, 620, 1.4), fc('V', 2.4)], 'r_shock': [fc('R', 2.4), fc('R', 2.8)], 'fb_hostel': [(900, 620, 1.3), (1040, 600, 2.0)]}[name]
        return d, cams
    if name in POND:
        def d(ctx):
            pond_world(ctx, t, b, [('K', 760, 1010, SI*1.1, dict(face=1, expr='smile', arm_r='hold', hold_prop='rod'))], True, sep=True, fish=3 if name == 'fb_pond2' else 0)
            stamp(ctx, 'കുഞ്ഞുമോൻ പറഞ്ഞത്')
        cams = {'fb_pond': [(900, 600, 1.15), (850, 560, 1.4)], 'fb_pond2': [(1000, 420, 1.5), (900, 640, 1.5)]}[name]
        return d, cams
    if name.startswith('lineup') or name == 'k_cu2':
        foc = {'lineup_V': 'V', 'lineup_L': 'L', 'lineup_Y': 'Y', 'lineup_K': 'K', 'k_cu2': 'K'}.get(name)
        po = {'V': dict(expr='neutral'), 'L': dict(expr='smile', arm_l='hip'), 'Y': dict(expr='neutral', arm_r='torch'), 'K': dict(expr='smug' if name == 'k_cu2' else 'neutral', arm_l='hip')}
        def d(ctx): lineup_world(ctx, t, b, focus=foc, poses=po)
        return d, ([(960, 560, 1.0)] if not foc else [lineup_head_cam(foc, 2.4), lineup_head_cam(foc, 1.6)])
    C = {
        'title': lambda c: title_card(c, t, lt_), 'keybox_card': lambda c: keybox_card(c, t, lt_), 'leak_card': lambda c: leak_card(c, t, lt_),
        'photo_show': lambda c: photo_card(c, t, lt_, 'show'), 'photo_q1': lambda c: photo_card(c, t, lt_, 'q1'), 'photo_e1': lambda c: photo_card(c, t, lt_, 'e1'),
        'window_match': lambda c: window_match(c, t, lt_), 'photo_hand': lambda c: photo_card(c, t, lt_, 'hand'), 'photo_q2': lambda c: photo_card(c, t, lt_, 'q2'),
        'photo_e2': lambda c: photo_card(c, t, lt_, 'e2'), 'watch_card': lambda c: watch_card(c, t, lt_, 'all'), 'watch_two': lambda c: watch_card(c, t, lt_, 'two'),
        'cal_show': lambda c: cal_card(c, t, lt_, 'show'), 'cal_q': lambda c: cal_card(c, t, lt_, 'q'), 'cal_e': lambda c: cal_card(c, t, lt_, 'e'),
        'call_card': lambda c: call_card(c, t, lt_), 'wedding_card': lambda c: wedding_card(c, t, lt_), 'recap': lambda c: recap_card(c, t, lt_),
        'lie_card': lambda c: lie_card(c, t, lt_), 'watch_match': lambda c: watch_match(c, t, lt_), 'evidence_card': lambda c: evidence_card(c, t, lt_), 'end_card': lambda c: end_card(c, t, lt_),
    }
    return C[name], None
