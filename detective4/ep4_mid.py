
# ================================================================== episode 4 cast / props / worlds / cards
CHACKO = dict(name='CHACKO', h=0.95, sex='m', skin='#b98058', hair='#8a8580', hairstyle='combed_grey', stache='thick_grey', beard=None,
              top='work', top_col='#f4f1e8', shirt='#f4f1e8', bottom='mundu', bot_col='#f4f1e8', border='#d8a83a', shoe='chappal_blue',
              hat=None, glasses=None, build=1.12)
SASI = dict(hand='#1c1c22', name='SASI', h=0.96, sex='m', skin='#8e5a36', hair='#15110e', hairstyle='short', stache='neat', beard=None,
            top='work', top_col='#3a5a8a', shirt='#3a5a8a', bottom='mundu', bot_col='#e8e2cc', border='#6a5a3a', shoe='barefoot',
            hat=None, glasses=None, build=1.05)
SARAMMA = dict(name='SARAMMA', h=0.83, sex='f', skin='#a86e46', hair='#4a4440', hairstyle='bun', stache=None, beard=None,
               top='saree', top_col='#f2ead2', shirt='#2a7a5a', bottom='saree', bot_col='#f2ead2', border='#2a7a5a', shoe='barefoot',
               hat=None, glasses=None, build=1.05)
TONY = dict(name='TONY', h=1.0, sex='m', skin='#a86e46', hair='#15110e', hairstyle='curly', stache='light', beard=None,
            top='work', top_col='#e86a2a', shirt='#e86a2a', bottom='mundu', bot_col='#2a4a8a', border='#1a2a5a', shoe='barefoot',
            hat=None, glasses=None, build=0.98)
RAHUL = dict(name='RAHUL', h=0.99, sex='m', skin='#c8936a', hair='#15110e', hairstyle='short', stache=None, beard='short',
             top='work', top_col='#d83a6a', shirt='#d83a6a', bottom='trousers', bot_col='#c8b48a', shoe='leather_brown',
             hat=None, glasses=None, build=1.0)
PRIYA = dict(ANU, name='PRIYA', top_col='#3a8ad8', bot_col='#e8f0f8', skin='#c8936a')
SPEC.update({'A': ARJUN, 'M': MEENU, 'C': CHACKO, 'D': SASI, 'S': SARAMMA, 'T': TONY, 'R': RAHUL, 'P': POLICE, 'W': PRIYA})
BLACK = dict(TONY, name='SHADOW', skin='#06060c', hair='#06060c', top_col='#06060c', shirt='#06060c', bot_col='#06060c', border='#06060c', stache=None)

# ---- new hand props (patched into chars.draw_prop)
_orig_prop = chars.draw_prop
def fish_shape(ctx, x, y, L, col='#7a8a70', turmeric=False, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    body = '#e8b020' if turmeric else col
    ctx.move_to(-L*0.5, 0); ctx.curve_to(-L*0.3, -L*0.32, L*0.25, -L*0.3, L*0.38, 0); ctx.curve_to(L*0.25, L*0.3, -L*0.3, L*0.32, -L*0.5, 0); ctx.close_path()
    ctx.set_source(lin(ctx, 0, -L*0.3, 0, L*0.3, [(0, dk(body, 0.25)), (0.5, lt(body, 0.15)), (1, dk(body, 0.35))])); ctx.fill_preserve(); outline(ctx, max(1, L*0.02), 0.5)
    ctx.move_to(L*0.36, 0); ctx.line_to(L*0.55, -L*0.2); ctx.line_to(L*0.55, L*0.2); ctx.close_path(); ctx.set_source_rgba(*hexc(dk(body, 0.3))); ctx.fill()
    for k in range(5): ctx.move_to(-L*0.25 + k*L*0.11, -L*0.22); ctx.line_to(-L*0.25 + k*L*0.11, L*0.22); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(max(1, L*0.025)); ctx.stroke()
    ctx.arc(-L*0.38, -L*0.05, L*0.045, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill(); ctx.arc(-L*0.38, -L*0.05, L*0.022, 0, 2*math.pi); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
    ctx.restore()

def cash_box(ctx, x, y, s=1.0, open_=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -60, -70, 120, 70, 6); ctx.set_source(lin(ctx, 0, -70, 0, 0, [(0, '#5a6a7a'), (1, '#2a3440')])); ctx.fill_preserve(); outline(ctx, 2, 0.6)
    rrect(ctx, -64, -84, 128, 22, 5); ctx.set_source(lin(ctx, 0, -84, 0, -62, [(0, '#7a8a9a'), (1, '#3a4450')])); ctx.fill_preserve(); outline(ctx, 2, 0.6)
    ctx.rectangle(-14, -48, 28, 20); ctx.set_source_rgba(*hexc('#d8a83a')); ctx.fill()
    ctx.arc(0, -84, 14, math.pi, 2*math.pi); ctx.set_source_rgba(0.15, 0.15, 0.2, 1); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()

def my_prop(ctx, prop, x, y, hh, f, side, t):
    if prop == 'fish': fish_shape(ctx, x + f*hh*0.25, y, hh*0.9, turmeric=True, rot=-0.15*f)
    elif prop == 'rawfish': fish_shape(ctx, x + f*hh*0.25, y, hh*0.9, rot=-0.15*f)
    elif prop == 'phone':
        ctx.save(); ctx.translate(x, y - hh*0.15); ctx.rotate(0.1*f)
        rrect(ctx, -hh*0.16, -hh*0.3, hh*0.32, hh*0.6, hh*0.05); ctx.set_source_rgba(*hexc('#1a1a22')); ctx.fill()
        rrect(ctx, -hh*0.13, -hh*0.26, hh*0.26, hh*0.5, hh*0.03); ctx.set_source_rgba(0.5, 0.7, 1, 0.9); ctx.fill(); ctx.restore()
    elif prop == 'ladle':
        ctx.move_to(x, y); ctx.line_to(x + f*hh*0.2, y - hh*0.6); ctx.set_source_rgba(*hexc('#a0a4ac')); ctx.set_line_width(hh*0.06); ctx.stroke()
        ellipse(ctx, x - f*hh*0.05, y + hh*0.1, hh*0.16, hh*0.1); ctx.set_source_rgba(*hexc('#c0c4cc')); ctx.fill()
    elif prop == 'rag':
        ellipse(ctx, x, y + hh*0.05, hh*0.22, hh*0.14); ctx.set_source_rgba(*hexc('#3a3a3a')); ctx.fill()
    elif prop == 'box': cash_box(ctx, x, y + hh*0.35, hh/120)
    elif prop == 'cash':
        for k in range(3):
            ctx.save(); ctx.translate(x + k*hh*0.05, y - k*hh*0.04); ctx.rotate(-0.2 + k*0.1)
            rrect(ctx, -hh*0.3, -hh*0.14, hh*0.6, hh*0.28, hh*0.03); ctx.set_source_rgba(*hexc('#7a5ab8')); ctx.fill_preserve(); outline(ctx, 1, 0.4); ctx.restore()
    else: _orig_prop(ctx, prop, x, y, hh, f, side, t)
chars.draw_prop = my_prop

# ------------------------------------------------------------------ dynamic scene props
def grease_hands(ctx, hx, hy, r):
    ctx.arc(hx, hy, r, 0, 2*math.pi); ctx.set_source_rgba(0.05, 0.05, 0.06, 0.85); ctx.fill()

def panel_state(ctx, t, mode, mark=False, cam_glow=False):
    """mode: 'closed' | 'box' (open with the cash box) | 'open' (open, empty)"""
    px, py, pw, ph = PANEL
    if mode == 'closed':
        if mark: turmeric_mark(ctx, px + pw - 40, py + ph*0.55, 1.0)
        return
    ctx.rectangle(px, py, pw, ph); ctx.set_source(lin(ctx, 0, py, 0, py + ph, [(0, '#120a04'), (1, '#2a1a0c')])); ctx.fill()
    ctx.rectangle(px + 10, py + ph*0.62, pw - 20, 10); ctx.set_source_rgba(*hexc('#5a3418')); ctx.fill()
    if mode == 'box':
        glow(ctx, px + pw/2, py + ph*0.5, 160, (0.8, 0.85, 1), 0.2); cash_box(ctx, px + pw/2, py + ph*0.62, 1.2)
    else:
        ellipse(ctx, px + pw/2, py + ph*0.62 - 2, 70, 6); ctx.set_source_rgba(0.6, 0.5, 0.35, 0.3); ctx.fill()
    # the door swung open towards the viewer (left hinge)
    ctx.move_to(px, py); ctx.line_to(px - 120, py - 30); ctx.line_to(px - 120, py + ph + 30); ctx.line_to(px, py + ph); ctx.close_path()
    ctx.set_source(lin(ctx, px - 120, 0, px, 0, [(0, '#fbf6ea'), (1, '#d8ceb8')])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
    if mark: turmeric_mark(ctx, px - 95, py + ph*0.5, 0.9)
    for hy in (py + 30, py + ph - 40): rrect(ctx, px - 6, hy, 12, 24, 3); ctx.set_source_rgba(*hexc('#b8a070')); ctx.fill()

def turmeric_mark(ctx, x, y, s=1.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(5):
        ellipse(ctx, 0, 0, 13 - k*2.2, 17 - k*2.8); ctx.set_source_rgba(0.92, 0.66, 0.02, (0.25 + 0.15*k)*a); ctx.set_line_width(2.2); ctx.stroke()
    ellipse(ctx, 0, 0, 13, 17); ctx.set_source_rgba(0.95, 0.72, 0.05, 0.28*a); ctx.fill()
    ctx.restore()

def table_items(ctx, t):
    tx, ty, tw = TABLE
    # leather bag
    rrect(ctx, tx + 20, ty - 90, 140, 90, 14); ctx.set_source(lin(ctx, 0, ty - 90, 0, ty, [(0, '#8a4a22'), (1, '#4a2410')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    ctx.move_to(tx + 50, ty - 90); ctx.curve_to(tx + 60, ty - 140, tx + 120, ty - 140, tx + 130, ty - 90); ctx.set_source_rgba(*hexc('#4a2410')); ctx.set_line_width(7); ctx.stroke()
    ctx.rectangle(tx + 80, ty - 70, 20, 14); ctx.set_source_rgba(*hexc('#d8a83a')); ctx.fill()
    # gold watch
    ellipse(ctx, tx + 205, ty - 8, 34, 9); ctx.set_source_rgba(*hexc('#b8902a')); ctx.set_line_width(6); ctx.stroke()
    ctx.arc(tx + 205, ty - 16, 15, 0, 2*math.pi); ctx.set_source(lin(ctx, 0, ty - 31, 0, ty - 1, [(0, '#ffe08a'), (1, '#b8862a')])); ctx.fill()
    ctx.arc(tx + 205, ty - 16, 10, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 0.95, 1); ctx.fill()
    # phone
    rrect(ctx, tx + 245, ty - 10, 46, 9, 2); ctx.set_source_rgba(*hexc('#1a1a22')); ctx.fill()
    ctx.rectangle(tx + 250, ty - 9, 36, 3); ctx.set_source_rgba(0.4, 0.6, 1, 0.8); ctx.fill()

def cabin_world(ctx, t, b, lit=True, who=(), poses=None, pos=None, panel='open', mark=True, items=True):
    bgs.paint(ctx, 'hb_cabin' if lit else 'hb_cabin_dark')
    if lit:
        panel_state(ctx, t, panel, mark)
        if items: table_items(ctx, t)
    else:
        ctx.push_group(); panel_state(ctx, t, panel, False)
        if items: table_items(ctx, t)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(0.35)
    poses = poses or {}; pos = pos or {}
    base = {'C': 1180, 'A': 1420, 'M': 1640, 'T': 900}
    order = sorted(who, key=lambda k: pos.get(k, base.get(k, 960)))
    for k in order:
        x = pos.get(k, base.get(k, 960)); po = dict(face=1 if x < 960 else -1, expr='neutral'); po.update(poses.get(k, {}))
        po['talk'] = talk_of(b, k, t)
        human(ctx, x, FLOOR + (8 if k in 'MA' else 0), SW, SPEC[k], po, t)

def face_cam(k, x, z=3.0, dy=40, floor=FLOOR, s=SW):
    g = geo(SPEC[k]); return (x, floor + g['hc']*s + dy*(3.0/z), z)

def rod(ctx, x0, y0, x1, y1, t, hook_pack=True, line_to=None, s=1.0, ps=None):
    ps = ps or s
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.set_source_rgba(*hexc('#2a2a30')); ctx.set_line_width(9*s); ctx.stroke()
    ctx.move_to(x0, y0); ctx.line_to(lerp(x0, x1, 0.35), lerp(y0, y1, 0.35)); ctx.set_source_rgba(*hexc('#a0402a')); ctx.set_line_width(12*s); ctx.stroke()
    rx, ry = lerp(x0, x1, 0.22), lerp(y0, y1, 0.22)
    ctx.arc(rx, ry + 16*s, 16*s, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#7a7e88')); ctx.fill()
    ex, ey = line_to if line_to else (x1 + 10*s, y1 + 90*s)
    ctx.move_to(x1, y1); ctx.line_to(ex, ey); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.set_line_width(1.5*s); ctx.stroke()
    if hook_pack:   # hook still sealed in its little plastic packet, dangling
        rrect(ctx, ex - 14*ps, ey, 28*ps, 40*ps, 4*ps); ctx.set_source_rgba(0.85, 0.92, 1, 0.55); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(1.5*ps); ctx.stroke()
        ctx.arc(ex, ey + 22*ps, 7*ps, 0, math.pi); ctx.set_source_rgba(0.3, 0.3, 0.35, 1); ctx.set_line_width(2*ps); ctx.stroke()

def bucket(ctx, x, y, s=1.0, fish=True, ice=False, box=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if box > 0:
        cash_box(ctx, 0, -110 - 60*box, 0.9)
    ctx.move_to(-70, -130); ctx.line_to(70, -130); ctx.line_to(55, 0); ctx.line_to(-55, 0); ctx.close_path()
    ctx.set_source(lin(ctx, -70, 0, 70, 0, [(0, '#1a5ab8'), (0.5, '#4a8ae8'), (1, '#1a4a98')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    ellipse(ctx, 0, -130, 70, 14); ctx.set_source_rgba(*hexc('#0a2a5a')); ctx.fill()
    if ice:
        for k in range(7): rrect(ctx, -55 + k*15, -146 + (k % 2)*6, 22, 18, 4); ctx.set_source_rgba(0.85, 0.95, 1, 0.9); ctx.fill()
    if fish: fish_shape(ctx, 10, -150, 90, turmeric=True, rot=-0.3)
    ctx.move_to(-70, -128); ctx.curve_to(-60, -210, 60, -210, 70, -128); ctx.set_source_rgba(0.2, 0.2, 0.25, 1); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def jetty_world(ctx, t, b, people=(), rod_on=True, bucket_on=True, box=0.0, police=False):
    bgs.paint(ctx, 'hb_jetty')
    if police: police_boat(ctx, t, lerp(1100, 1350, prog(t - b['t0'], 0.0, 4.0)), 930)
    if rod_on: rod(ctx, 1080, 1000, 1330, 640, t, line_to=(1420, 900))
    if bucket_on: bucket(ctx, 960, 1020, 0.75, ice=True, box=box)
    for (k, x, y, s, po) in sorted(people, key=lambda p: p[2]):
        pp = dict(face=1, expr='neutral'); pp.update(po); pp['talk'] = talk_of(b, k, t)
        human(ctx, x, y, s, SPEC[k], pp, t)

def police_boat(ctx, t, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-260, -40); ctx.line_to(260, -40); ctx.curve_to(240, 10, 200, 30, 150, 30); ctx.line_to(-200, 30); ctx.curve_to(-240, 20, -260, -10, -260, -40); ctx.close_path()
    ctx.set_source(lin(ctx, 0, -40, 0, 30, [(0, '#f4f4f8'), (1, '#9aa0b0')])); ctx.fill()
    ctx.rectangle(-240, -20, 470, 16); ctx.set_source_rgba(*hexc('#1a3a8a')); ctx.fill()
    rrect(ctx, -120, -150, 220, 110, 10); ctx.set_source(lin(ctx, 0, -150, 0, -40, [(0, '#e8e8f0'), (1, '#b8bcc8')])); ctx.fill()
    ctx.rectangle(-100, -130, 80, 50); ctx.rectangle(0, -130, 80, 50); ctx.set_source_rgba(*hexc('#3a4a6a')); ctx.fill()
    text(ctx, 'POLICE', -10, -52, 30, '#1a3a8a')
    on = int(t*4) % 2
    ctx.rectangle(-60, -172, 50, 20); ctx.set_source_rgba(1, 0.1, 0.1, 1 if on else 0.3); ctx.fill()
    ctx.rectangle(-10, -172, 50, 20); ctx.set_source_rgba(0.2, 0.4, 1, 0.3 if on else 1); ctx.fill()
    glow(ctx, -35 if on else 15, -162, 380, (1, 0.1, 0.1) if on else (0.2, 0.4, 1), 0.3)
    ctx.restore()

def deck_world(ctx, t, b, who=(), poses=None, pos=None, far=None, photo=False):
    """far = None | 'tony' (Tony sitting at the far rod) | 'empty' (rod alone)"""
    bgs.paint(ctx, 'hb_deck')
    if far:
        fx, fy = 1470, FAR_JETTY[1] + 40
        rod(ctx, fx - 10, fy - 4, fx + 60, fy - 70, t, hook_pack=False, line_to=(fx + 90, fy + 50), s=0.35)
        if far == 'tony': human(ctx, fx - 30, fy, 0.11, TONY, dict(face=1, arm_r='hold', hold_prop='phone'), t, shadow=False)
    poses = poses or {}; pos = pos or {}
    base = {'R': 330, 'W': 520, 'C': 820, 'S': 1530, 'A': 1000, 'M': 1220}
    for k in sorted(who, key=lambda k: pos.get(k, base.get(k, 960))):
        x = pos.get(k, base.get(k, 960)); po = dict(face=1 if x < 960 else -1, expr='neutral'); po.update(poses.get(k, {}))
        po['talk'] = talk_of(b, k, t)
        human(ctx, x, FLOOR + 6, SW, SPEC[k], po, t)

def kitchen_world(ctx, t, b, who=('S', 'T'), poses=None):
    bgs.paint(ctx, 'hb_kitchen')
    poses = poses or {}
    pos = {'S': 640, 'T': 1060}
    for k in who:
        po = dict(face=-1 if k == 'S' else 1, expr='smile'); po.update(poses.get(k, {})); po['talk'] = talk_of(b, k, t)
        human(ctx, pos[k], FLOOR, SW, SPEC[k], po, t)
    # fish on the board in front of Tony
    for k in range(3): fish_shape(ctx, 900 + k*110, 694, 90, turmeric=(k < 2), rot=0.05)

LX = {'D': 330, 'S': 750, 'T': 1170, 'R': 1590}
LLAB = {'D': 'DRIVER', 'S': 'COOK', 'T': 'DECKHAND', 'R': 'GUEST'}
LNAME = {'D': 'SASI', 'S': 'SARAMMA', 'T': 'TONY', 'R': 'RAHUL'}
def lineup_world(ctx, t, b, focus=None, poses=None, dim=()):
    bgs.paint(ctx, 'lineup')
    poses = poses or {}
    for k in ('D', 'S', 'T', 'R'):
        x = LX[k]
        po = dict(face=1 if x < 960 else -1, expr='neutral'); po.update(poses.get(k, {})); po['talk'] = talk_of(b, k, t)
        if (focus and k != focus) or k in dim:
            ctx.push_group(); human(ctx, x, bgs.LINE_FLOOR, bgs.LINE_S, SPEC[k], po, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.45)
        else:
            if focus: glow(ctx, x, 600, 300, (1, 0.95, 0.75), 0.2)
            human(ctx, x, bgs.LINE_FLOOR, bgs.LINE_S, SPEC[k], po, t)
        rrect(ctx, x - 175, bgs.LINE_FLOOR + 14, 350, 62, 12); ctx.set_source_rgba(0.03, 0.03, 0.08, 0.9); ctx.fill()
        text(ctx, LLAB[k], x, bgs.LINE_FLOOR + 56, 30, '#ffd23f')

def lineup_head_cam(k, z=2.6):
    g = geo(SPEC[k]); return (LX[k], bgs.LINE_FLOOR + g['hc']*bgs.LINE_S + 80, z)

# ------------------------------------------------------------------ cards
def title_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_red')
    glow(ctx, W/2, 760, 520, (0.7, 0.8, 1), 0.25)
    houseboat(ctx, W/2, 900, 0.7)
    cash_box(ctx, W/2, 700, 2.2)
    text(ctx, '?', W/2 + 210, 600 + 12*math.sin(t*3), 160, '#ffd23f')
    text(ctx, 'DETECTIVE ARJUN', W/2, 150, 46, '#f0c860', alpha=prog(lt_, 0.1, 0.4))
    s = 1 + 0.03*sprog(lt_, 0, 3)
    ctx.save(); ctx.translate(W/2, 290); ctx.scale(s, s)
    text(ctx, 'WHO STOLE THE', 0, 0, 92, '#ffffff', alpha=prog(lt_, 0.2, 0.3))
    text(ctx, 'HOUSEBOAT CASH BOX?', 0, 110, 104, '#ffd23f', alpha=prog(lt_, 0.5, 0.3)); ctx.restore()
    text(ctx, 'A Malayalam detective riddle', W/2, 1040, 34, '#e0c8d0', alpha=prog(lt_, 1.0, 0.5))

SUS4 = [('D', 'SASI', 'DRIVER', 0.05), ('S', 'SARAMMA', 'COOK', 0.25), ('T', 'TONY', 'DECKHAND', 0.48), ('R', 'RAHUL', 'GUEST', 0.72)]
def four_card(ctx, t, lt_, b, reveal):
    bgs.paint(ctx, 'card')
    dur = b['t1'] - b['t0']
    for i, (k, nm, role, at) in enumerate(SUS4):
        x = 330 + i*420; spec = SPEC[k]
        on = reveal and lt_ > at*dur
        q = prog(lt_, at*dur, 0.5) if reveal else 0
        glow(ctx, x, 560, 260, (1, 0.9, 0.6), 0.18*q)
        sp = spec if on else dict(spec, skin='#0c0a14', hair='#0c0a14', top_col='#0c0a14', shirt='#0c0a14', bot_col='#0c0a14', border='#0c0a14', stache=None, beard=None)
        human(ctx, x, 930, 0.8, sp, dict(face=1 if i < 2 else -1, expr='neutral'), t, shadow=True)
        if not on: text(ctx, '?', x, 330, 120, '#ffd23f', alpha=0.9)
        else:
            rrect(ctx, x - 190, 950, 380, 96, 14); ctx.set_source_rgba(0.05, 0.05, 0.12, 0.9*q); ctx.fill()
            text(ctx, nm, x, 992, 34, '#ffffff', alpha=q); text(ctx, role, x, 1030, 26, '#ffd23f', alpha=q)
    text(ctx, '4 PEOPLE ON BOARD. 1 THIEF.', W/2, 120, 60, '#ffffff')

def room_card(ctx, t, lt_, mode):
    cabin_world(ctx, t, None if False else B[0], True, (), panel='open', mark=False)
    tx, ty, tw = TABLE
    if mode in ('explain', 'arrow'):
        items = [(tx + 90, ty - 120, 'BAG'), (tx + 205, ty - 60, 'GOLD WATCH'), (tx + 268, ty - 40, 'PHONE'), (330, 640, 'BED'), (1710, 700, 'ALMIRAH')]
        for i, (x, y, lab) in enumerate(items):
            q = prog(lt_, 0.3 + i*0.35, 0.3)
            tick(ctx, x, y, 34, q)
            if q > 0: rrect(ctx, x - text_w(ctx, lab, 26)/2 - 14, y + 30, text_w(ctx, lab, 26) + 28, 42, 10); ctx.set_source_rgba(0.04, 0.2, 0.08, 0.85*q); ctx.fill(); text(ctx, lab, x, y + 60, 26, '#ffffff', alpha=q)
        text(ctx, 'NOT TOUCHED', W/2, 1060, 46, '#7ef0a0', alpha=prog(lt_, 2.0, 0.3))
    if mode == 'arrow':
        p = sprog(lt_, 0.3, 1.8)
        pts = [(1900, 940), (1300, 880), (PANEL[0] + PANEL[2]/2, PANEL[1] + PANEL[3]*0.7)]
        ctx.set_source_rgba(*hexc('#ff5a5a')); ctx.set_line_width(10); ctx.set_dash([24, 14]); ctx.move_to(*pts[0])
        for i in range(1, 3):
            seg = clamp(p*2 - (i - 1))
            if seg <= 0: break
            ctx.line_to(lerp(pts[i-1][0], pts[i][0], seg), lerp(pts[i-1][1], pts[i][1], seg))
        ctx.stroke(); ctx.set_dash([])
        green_box(ctx, PANEL[0] - 140, PANEL[1] - 50, PANEL[2] + 170, PANEL[3] + 100, prog(lt_, 2.2, 0.3))
        marker(ctx, PANEL[0] + PANEL[2] + 40, PANEL[1] - 10, 1, 'STRAIGHT TO THE PANEL', prog(lt_, 2.4, 0.3))

KNEW = [('D', 'SASI', True), ('S', 'SARAMMA', True), ('T', 'TONY', True), ('R', 'RAHUL', False)]
def knew_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card_blue')
    text(ctx, 'WHO KNEW THE SECRET PANEL?', W/2, 140, 58, '#ffd23f')
    for i, (k, nm, knows) in enumerate(KNEW):
        x = 300 + i*440
        q = prog(lt_, 0.2 + i*0.35, 0.35)
        ctx.save(); ctx.rectangle(x - 190, 220, 380, 640); ctx.clip()
        rrect(ctx, x - 190, 220, 380, 640, 26); ctx.set_source(lin(ctx, 0, 220, 0, 860, [(0, '#24305a'), (1, '#121a36')])); ctx.fill()
        human(ctx, x, 1140, 1.0, SPEC[k], dict(face=1 if i < 2 else -1, expr='neutral' if knows else 'sad'), t)
        ctx.restore()
        text(ctx, nm, x, 920, 44, '#ffffff', alpha=q)
        if knows: tick(ctx, x + 130, 280, 44, prog(lt_, 0.4 + i*0.35, 0.3))
        elif mode == 'x':
            xmark(ctx, x, 540, 120, prog(lt_, 0.8, 0.3))
            q2 = prog(lt_, 1.1, 0.3); rrect(ctx, x - 200, 960, 400, 80, 14); ctx.set_source_rgba(*hexc('#e8283a', q2)); ctx.fill()
            text(ctx, 'BOARDED TODAY', x, 1012, 32, '#ffffff', alpha=q2)
        else: text(ctx, '?', x + 130, 300, 70, '#ffd23f', alpha=q)

def mark_card(ctx, t, lt_, mode):
    """big close-up of the white panel door with the yellow fingermark"""
    ctx.set_source(lin(ctx, 0, 0, 0, H, [(0, '#f4efe2'), (1, '#d6ccb6')])); ctx.paint()
    for k in range(1, 6): ctx.rectangle(0, k*H/6, W, 6); ctx.set_source_rgba(0.6, 0.5, 0.35, 0.25); ctx.fill()
    ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, H/2, 300, 1100, [(0, (0, 0, 0, 0)), (1, (0, 0, 0, 0.45))])); ctx.fill()
    if mode == 'explain':
        # left: chip smear, right: turmeric
        for i, (lab, col, a) in enumerate((('BANANA CHIP: OILY, PALE', (0.95, 0.85, 0.5), 0.35), ('TURMERIC: DEEP YELLOW', None, 1.0))):
            cx = 560 + i*800; q = prog(lt_, 0.3 + i*1.2, 0.4)
            rrect(ctx, cx - 330, 180, 660, 700, 30); ctx.set_source_rgba(0.05, 0.05, 0.12, 0.8*q); ctx.fill()
            if i == 0:
                ellipse(ctx, cx, 500, 90, 110); ctx.set_source_rgba(0.9, 0.85, 0.55, 0.35*q); ctx.fill()
                ellipse(ctx, cx - 200, 300, 70, 46); ctx.set_source_rgba(*hexc('#ecc65a', q)); ctx.fill()
            else:
                turmeric_mark(ctx, cx, 500, 6.0, q)
                ellipse(ctx, cx - 200, 300, 70, 30); ctx.set_source_rgba(*hexc('#f2b80a', q)); ctx.fill()
            text(ctx, lab, cx, 820, 40, '#ffffff', alpha=q)
        green_box(ctx, 1360 - 340, 170, 680, 720, prog(lt_, 2.6, 0.3))
        text(ctx, 'IT SMELLS OF TURMERIC', W/2, 1000, 50, '#ffd23f', alpha=prog(lt_, 2.8, 0.3))
        return
    turmeric_mark(ctx, W/2, 520, 13.0)
    if mode == 'cu':
        marker(ctx, W/2 + 260, 300, 1, 'YELLOW FINGERMARK', prog(lt_, 0.5, 0.3))
    # magnifier
    mx, my = W/2 + 330 + 30*math.sin(t*1.2), 640 + 20*math.cos(t*1.1)
    ctx.arc(mx, my, 150, 0, 2*math.pi); ctx.set_source_rgba(0.8, 0.9, 1, 0.18); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#2a2a30')); ctx.set_line_width(22); ctx.stroke()
    ctx.move_to(mx + 110, my + 110); ctx.line_to(mx + 250, my + 250); ctx.set_line_width(40); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc('#5a3418')); ctx.stroke()

HANDS = [('D', 'SASI', 'ENGINE GREASE', '#141418'), ('S', 'SARAMMA', 'FISH CURRY', '#e8a810'), ('T', 'TONY', 'TURMERIC ON FISH', '#f2b80a'), ('R', 'RAHUL', 'ATE CURRY BY HAND', '#e0a818')]
def hand_icon(ctx, x, y, s, skin, stain, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k, (fx, fl) in enumerate(((-66, 110), (-22, 140), (22, 146), (64, 124))):
        rrect(ctx, fx - 20, -fl - 20, 40, fl + 40, 20); ctx.set_source_rgba(*hexc(skin, a)); ctx.fill()
        rrect(ctx, fx - 20, -fl - 20, 40, 60, 20); ctx.set_source_rgba(*hexc(stain, 0.85*a)); ctx.fill()
    ctx.save(); ctx.translate(-100, 40); ctx.rotate(-0.7); rrect(ctx, -20, -80, 40, 110, 20); ctx.set_source_rgba(*hexc(skin, a)); ctx.fill(); ctx.restore()
    rrect(ctx, -90, -30, 180, 180, 60); ctx.set_source_rgba(*hexc(skin, a)); ctx.fill()
    for k in range(5):
        ellipse(ctx, -40 + k*22, 30 + (k % 2)*30, 30, 22); ctx.set_source_rgba(*hexc(stain, 0.7*a)); ctx.fill()
    ctx.restore()

def hands_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card_blue')
    text(ctx, 'WHOSE HANDS WERE YELLOW?', W/2, 130, 58, '#ffd23f')
    for i, (k, nm, lab, stain) in enumerate(HANDS):
        x = 300 + i*440
        show = mode in ('yellow', 'black') and (k != 'D' or mode == 'black')
        q = prog(lt_, 0.2 + i*0.4, 0.35) if show else 0.0
        rrect(ctx, x - 190, 200, 380, 760, 26); ctx.set_source(lin(ctx, 0, 200, 0, 960, [(0, '#24305a'), (1, '#121a36')])); ctx.fill()
        ctx.save(); ctx.rectangle(x - 190, 200, 380, 330); ctx.clip()
        human(ctx, x, 1060, 0.95, SPEC[k], dict(face=1 if i < 2 else -1, expr='neutral'), t); ctx.restore()
        hand_icon(ctx, x, 760, 0.95, SPEC[k]['skin'], stain if show else SPEC[k]['skin'])
        text(ctx, nm, x, 580, 40, '#ffffff')
        if show:
            rrect(ctx, x - 180, 880, 360, 60, 12); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.85*q); ctx.fill()
            text(ctx, lab, x, 922, 26, '#ffffff', alpha=q)
            if k == 'D' and mode == 'black':
                xmark(ctx, x, 720, 120, prog(lt_, 1.2, 0.3))
            elif k != 'D': tick(ctx, x + 140, 640, 36, q)
        else: text(ctx, '?', x, 760, 120, '#ffd23f', alpha=0.85)
    if mode == 'black':
        q = prog(lt_, 2.2, 0.3)
        rrect(ctx, 500, 990, 920, 70, 16); ctx.set_source_rgba(*hexc('#e8283a', 0.92*q)); ctx.fill()
        text(ctx, 'GREASE WOULD LEAVE A BLACK MARK', W/2, 1038, 38, '#ffffff', alpha=q)

def rod_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'hb_jetty')
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0.05, 0.5); ctx.fill()
    glow(ctx, 760, 560, 700, (1, 0.9, 0.7), 0.25)
    # big rod across the left, hook packet hanging
    rod(ctx, 150, 1000, 900, 180, t, line_to=(980, 360), s=2.2, ps=4.0)
    # bait tin (sealed) + bucket with yellow fish
    rrect(ctx, 260, 820, 220, 150, 20); ctx.set_source(lin(ctx, 260, 0, 480, 0, [(0, '#8a8e98'), (0.5, '#e8eaf0'), (1, '#7a7e88')])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
    text(ctx, 'BAIT', 370, 912, 44, '#2a2a30'); ctx.rectangle(260, 840, 220, 10); ctx.set_source_rgba(*hexc('#e8283a')); ctx.fill()
    bucket(ctx, 1450, 1010, 2.4, ice=True)
    if mode == 'explain':
        marker(ctx, 1100, 440, 1, 'HOOK STILL IN ITS PACKET', prog(lt_, 0.4, 0.3))
        marker(ctx, 500, 800, 2, 'BAIT TIN NEVER OPENED', prog(lt_, 1.6, 0.3))
        green_box(ctx, 900, 340, 160, 220, prog(lt_, 0.8, 0.3))
    if mode in ('fish', 'explain2'):
        marker(ctx, 1560, 520, 1, 'THE FISH', prog(lt_, 0.3, 0.3), side=-1)

def fish_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card_blue')
    if mode == 'cu':
        fish_shape(ctx, W/2, 560, 900, turmeric=True, rot=-0.08)
        text(ctx, "TONY'S 'CATCH'", W/2, 150, 60, '#ffffff'); return
    for i, (lab, tur) in enumerate((('FISH FROM THE LAKE', False), ("TONY'S FISH", True))):
        cx = 520 + i*880; q = prog(lt_, 0.2 + i*1.0, 0.4)
        rrect(ctx, cx - 400, 200, 800, 640, 30); ctx.set_source_rgba(0.08, 0.12, 0.26, 0.9*q); ctx.fill()
        fish_shape(ctx, cx, 520, 560*max(0.01, back(q)), turmeric=tur)
        text(ctx, lab, cx, 780, 44, '#ffffff', alpha=q)
    green_box(ctx, 1400 - 410, 190, 820, 660, prog(lt_, 2.0, 0.3))
    q = prog(lt_, 2.4, 0.3)
    rrect(ctx, 460, 900, 1000, 100, 20); ctx.set_source_rgba(*hexc('#e8283a', 0.92*q)); ctx.fill()
    text(ctx, 'TURMERIC = FROM THE KITCHEN', W/2, 966, 48, '#ffffff', alpha=q)

PH = [('10:00 PM', 'tony'), ('10:15 PM', 'empty'), ('10:30 PM', 'tony')]
_photo_cache = {}
def photo_surf(far):
    if far not in _photo_cache:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W//2, H//2); c = cairo.Context(s); c.scale(0.5, 0.5)
        fake = dict(B[0]); fake['t0'] = -99; fake['t1'] = -98
        deck_world(c, 3.0, fake, ('S', 'C', 'W'), poses={'S': dict(arm_r='hold', hold_prop='ladle', expr='smile', face=-1), 'C': dict(expr='smile', face=1), 'W': dict(expr='laugh', face=1, arm_r='eat')},
                   pos={'S': 1180, 'C': 760, 'W': 420}, far=far)
        s.flush(); _photo_cache[far] = s
    return _photo_cache[far]

def photo(ctx, x, y, w_, far, stamp, a=1.0):
    h_ = w_*9/16
    ctx.save(); ctx.translate(x, y)
    rrect(ctx, -10, -10, w_ + 20, h_ + 20, 10); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
    ctx.save(); ctx.rectangle(0, 0, w_, h_); ctx.clip(); ctx.scale(w_/(W/2), w_/(W/2)); ctx.set_source_surface(photo_surf(far), 0, 0); ctx.paint_with_alpha(a); ctx.restore()
    rrect(ctx, w_ - 200, h_ - 62, 190, 52, 10); ctx.set_source_rgba(0, 0, 0, 0.7*a); ctx.fill()
    text(ctx, stamp, w_ - 105, h_ - 24, 32, '#ffd23f', alpha=a)
    ctx.restore()

def photos_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card')
    text(ctx, "RAHUL'S PHONE: 3 PHOTOS", W/2, 120, 56, '#ffffff')
    for i, (stamp, far) in enumerate(PH):
        q = prog(lt_, 0.2 + i*0.6, 0.35)
        if q <= 0: continue
        x = 70 + i*610
        photo(ctx, x, 330, 560, far, stamp, q)
        if mode == 'explain':
            marker(ctx, x + 560*1180/1920, 330 + 560*9/16*0.52, i + 1, 'SARAMMA' if i == 0 else None, prog(lt_, 0.5 + i*0.5, 0.3))
    if mode == 'explain':
        q = prog(lt_, 2.2, 0.3)
        rrect(ctx, 380, 820, 1160, 100, 20); ctx.set_source_rgba(0.04, 0.24, 0.12, 0.92*q); ctx.fill()
        text(ctx, 'SARAMMA NEVER LEFT THE DECK', W/2, 886, 52, '#ffffff', alpha=q)

def photo_zoom_card(ctx, t, lt_):
    ctx.set_source_rgba(0, 0, 0, 1); ctx.paint()
    z = lerp(1.0, 3.2, sprog(lt_, 0.4, 2.0))
    fx, fy = 1470, FAR_JETTY[1] + 10
    ctx.save(); ctx.translate(W/2, H/2); ctx.scale(z, z); ctx.translate(-lerp(W/2, fx, sprog(lt_, 0.4, 2.0)), -lerp(H/2, fy, sprog(lt_, 0.4, 2.0)))
    ctx.scale(2, 2); ctx.set_source_surface(photo_surf('empty'), 0, 0); ctx.paint(); ctx.restore()
    q = prog(lt_, 2.4, 0.3)
    if q > 0:
        ctx.arc(W/2, H/2, 200, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e8283a', q)); ctx.set_line_width(10); ctx.stroke()
        rrect(ctx, W/2 - 330, H/2 + 230, 660, 90, 18); ctx.set_source_rgba(*hexc('#e8283a', 0.92*q)); ctx.fill()
        text(ctx, 'ROD ALONE. NO TONY!', W/2, H/2 + 292, 50, '#ffffff', alpha=q)
    rrect(ctx, W - 300, 30, 260, 70, 12); ctx.set_source_rgba(0, 0, 0, 0.7); ctx.fill(); text(ctx, '10:15 PM', W - 170, 80, 40, '#ffd23f')

REC = ('KNEW THE SECRET PANEL', 'TURMERIC ON HIS HANDS', 'NOBODY SAW HIM 10:00-10:30')
def recap_card(ctx, t, lt_, b, hl=None):
    bgs.paint(ctx, 'card')
    text(ctx, 'THE CLUES', W/2, 150, 70, '#ffd23f')
    for i, lab in enumerate(REC):
        x = 360 + i*600
        q = prog(lt_, 0.2 + i*0.5, 0.35) if hl is None else 1.0
        ctx.save(); ctx.translate(x, 560); sc = back(q)*(1.08 if hl == i else 1.0); ctx.scale(sc, sc)
        if hl is not None and hl != i: ctx.push_group()
        rrect(ctx, -260, -300, 520, 600, 30); ctx.set_source(lin(ctx, 0, -300, 0, 300, [(0, '#24305a'), (1, '#121a36')])); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc('#2ad06a' if hl == i else '#1e6ae8')); ctx.set_line_width(7 if hl == i else 5); ctx.stroke()
        ctx.arc(-200, -240, 32, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1e6ae8')); ctx.fill(); text(ctx, str(i + 1), -200, -228, 36, '#ffffff')
        if i == 0:
            ctx.rectangle(-90, -170, 180, 220); ctx.set_source_rgba(*hexc('#120a04')); ctx.fill()
            ctx.move_to(-90, -170); ctx.line_to(-170, -190); ctx.line_to(-170, 70); ctx.line_to(-90, 50); ctx.close_path(); ctx.set_source_rgba(*hexc('#efe8d8')); ctx.fill()
            text(ctx, '?', 0, -10, 120, '#ffd23f')
        elif i == 1: hand_icon(ctx, 0, -20, 0.9, TONY['skin'], '#f2b80a')
        else:
            rod(ctx, -150, 120, 120, -200, t, line_to=(150, -40), s=0.9); text(ctx, '10:15', 60, 90, 50, '#e8283a')
        text(ctx, lab, 0, 250, 30 if len(lab) < 22 else 25, '#ffffff')
        if hl is not None and hl != i: ctx.pop_group_to_source(); ctx.paint_with_alpha(0.35)
        ctx.restore()

def bucket_card(ctx, t, lt_):
    bgs.paint(ctx, 'hb_jetty')
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0.05, 0.45); ctx.fill()
    glow(ctx, 960, 600, 600, (1, 0.85, 0.4), 0.35*prog(lt_, 0.6, 0.6))
    bucket(ctx, 960, 1060, 3.4, fish=lt_ < 0.6, ice=True, box=sprog(lt_, 0.4, 1.2))
    text(ctx, 'FOUND UNDER THE ICE!', W/2, 160, 72, '#ffd23f', alpha=prog(lt_, 1.2, 0.4))

def end_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    human(ctx, 230, 1040, 0.95, ARJUN, dict(face=1, expr='smile', arm_r='wave'), t)
    human(ctx, 1640, 1040, 0.95, MEENU, dict(face=-1, expr='laugh', arm_l='chips', arm_r='eat'), t)
    cash_box(ctx, W/2, 1000, 1.6)
    text(ctx, 'DID YOU CATCH THE CULPRIT?', W/2, 300, 64, '#ffffff', alpha=prog(lt_, 0.1, 0.4))
    text(ctx, 'Comment your answer!', W/2, 400, 56, '#ffd23f', alpha=prog(lt_, 0.6, 0.4))
    q = prog(lt_, 2.5, 0.4); pp = 1 + 0.05*math.sin(t*6)
    ctx.save(); ctx.translate(W/2, 560); ctx.scale(back(q)*pp, back(q)*pp)
    rrect(ctx, -330, -70, 660, 140, 70); ctx.set_source_rgba(*hexc('#e62117')); ctx.fill()
    text(ctx, 'SUBSCRIBE', 0, 22, 66, '#ffffff'); ctx.restore()
    text(ctx, 'for more mysteries!', W/2, 710, 48, '#ffffff', alpha=q)

# ------------------------------------------------------------------ shots
def sub_index(lt_, dur, n_sub): return min(n_sub - 1, int(lt_/(dur/n_sub)))

def shot(name, b, t, lt_, dur):
    sec = b['sec']; bt = t - b['t0']
    meenu_pose = dict(arm_l='chips', arm_r='eat' if b.get('meenu_eat') else 'down', expr='smile' if b['spk'] == 'M' else 'neutral')
    arjun_pose = dict(arm_l='notebook', arm_r='write' if b['spk'] != 'A' else 'chin', expr='think')
    # ----- exterior wide
    if name.startswith('ext'):
        def d(ctx):
            bgs.paint(ctx, 'hb_ext')
            if name == 'ext_arrive':
                p = prog(bt, 0, 5.0); cx = lerp(-120, 420, p)
                ctx.save(); ctx.translate(cx, 880)
                ctx.move_to(-130, -10); ctx.line_to(130, -10); ctx.curve_to(110, 20, 60, 26, 0, 26); ctx.curve_to(-60, 26, -110, 20, -130, -10); ctx.close_path()
                ctx.set_source_rgba(*hexc('#3a220e')); ctx.fill(); ctx.restore()
                human(ctx, cx - 40, 870, 0.26, ARJUN, dict(face=1), t, shadow=False)
                human(ctx, cx + 40, 872, 0.26, MEENU, dict(face=1, arm_l='chips', arm_r='eat'), t, shadow=False)
        cams = {'ext_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'ext_moon': [(1400, 300, 1.6)], 'ext_boat': [(1160, 650, 1.35)],
                'ext_lanterns': [(1000, 560, 2.0), (1500, 600, 1.8)], 'ext_arrive': [(500, 780, 1.6)]}[name]
        return d, cams
    # ----- deck
    if name.startswith('deck') or name in ('rahul_cu', 'phone_hand', 'meenu_deck', 'arjun_deck'):
        who = ('R', 'W', 'C'); po = {'R': dict(expr='smile', face=1), 'W': dict(expr='laugh', face=1), 'C': dict(expr='smile', face=1)}; pos = {}
        if sec == 'intro' and name in ('deck_guests', 'deck_table', 'deck_rahul_eat'):
            who = ('R', 'W'); po['R'] = dict(expr='smile', arm_r='eat', face=1); pos = {'R': 330, 'W': 600}
        if name == 'deck_fry':
            who = ('S', 'R', 'W', 'C'); po['S'] = dict(arm_r='hold', hold_prop='ladle', expr='smile', face=-1)
        if name == 'deck_photo':
            who = ('R', 'W', 'S'); po['R'] = dict(arm_r='hold', hold_prop='phone', expr='smile', face=1); po['S'] = dict(arm_r='hold', hold_prop='ladle', face=-1)
        if name in ('deck_give', 'rahul_cu', 'phone_hand', 'meenu_deck', 'arjun_deck'):
            who = ('R', 'A', 'M'); pos = {'R': 760, 'A': 1060, 'M': 1300}
            po['R'] = dict(arm_r='give', give_prop='phone', expr='smile' if b['spk'] == 'R' else 'neutral', face=1)
            po['A'] = dict(arm_l='hip', arm_r='chin', expr='think', face=-1); po['M'] = dict(meenu_pose, face=-1)
            if name == 'meenu_deck': po['M'] = dict(arm_l='chips', arm_r='eat', expr='laugh', face=-1)
        def d(ctx):
            deck_world(ctx, t, b, who, po, pos)
        rx = pos.get('R', 330)
        cams = {'deck_guests': [(700, 600, 1.15)], 'deck_table': [(420, 720, 1.9)], 'deck_rahul_eat': [face_cam('R', rx, 2.6), (420, 720, 1.7)],
                'deck_fry': [(1300, 700, 1.7), face_cam('S', 1530, 2.6)], 'deck_photo': [face_cam('R', 330, 2.4), (700, 640, 1.3)],
                'deck_give': [(960, 640, 1.5)], 'rahul_cu': [face_cam('R', 760, 2.8)], 'phone_hand': [(900, 760, 2.6)],
                'meenu_deck': [face_cam('M', 1300, 2.8)], 'arjun_deck': [face_cam('A', 1060, 3.0), face_cam('A', 1060, 2.3)]}[name]
        return d, cams
    # ----- kitchen (9:45 flashback)
    if name.startswith('kit_'):
        def d(ctx):
            kitchen_world(ctx, t, b, ('S', 'T'), {'S': dict(arm_r='hold', hold_prop='ladle', expr='smile'), 'T': dict(arm_r='hold', hold_prop='fish', expr='smile', face=1)})
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.55, 0.4, 0.2, 0.2); ctx.fill()
            text(ctx, '9:45 PM', 1760, 90, 46, '#ffffff')
            if name == 'kit_turmeric': marker(ctx, 1380, 630, 1, 'TURMERIC', prog(lt_, 0.4, 0.3))
        cams = {'kit_wide': [(960, 560, 1.05)], 'kit_tony': [face_cam('T', 1060, 2.5), (1060, 700, 1.8)], 'kit_turmeric': [(1150, 690, 2.4)]}[name]
        return d, cams
    # ----- jetty close
    if name.startswith('jetty') or name in ('sasi_hands', 'tony_cu', 'tony_shock', 'tony_down', 'police_away', 'end_three', 'chacko_happy', 'meenu_end', 'arjun_smile', 'meenu_jetty', 'point_wide', 'arjun_jetty'):
        people = []
        y0 = 1010
        if name in ('jetty_sasi', 'sasi_hands'):
            people = [('D', 1500, y0, 0.5, dict(face=-1, arm_r='hold', hold_prop='rag', expr='neutral'))]
        elif name in ('jetty_arrive', 'jetty_meenu', 'jetty_two'):
            p = prog(bt, 0, 3.0) if name == 'jetty_arrive' else 1
            wk = 0.6 if p < 1 else 0
            people = [('A', lerp(300, 620, p), y0 + 10, 0.5, dict(face=1, walk=wk, **({} if wk else dict(arm_l='hip')))), ('M', lerp(160, 460, p), y0 + 20, 0.5, dict(face=1, walk=wk, arm_l='chips', arm_r='eat', expr='smile')),
                      ('C', 1450, y0, 0.5, dict(face=-1, expr='sad'))]
        elif name == 'jetty_tony':
            people = [('T', 1180, y0, 0.5, dict(face=-1, arm_r='hold', hold_prop='fish', expr='smile'))]
        else:
            tp = dict(face=-1, expr='smug' if sec != 'rev' else 'shock', arm_l='hip', arm_r='hold', hold_prop='fish')
            if name == 'tony_down': tp = dict(face=-1, expr='sad', tilt=0.15, look=(0, 0.9))
            people = [('A', 560, y0 + 10, 0.5, dict(face=1, **(dict(arm_r='point', arm_l='hip', expr='smug') if sec == 'rev' else dict(arjun_pose)))),
                      ('M', 360, y0 + 20, 0.5, dict(face=1, **meenu_pose)), ('T', 1250, y0, 0.5, tp)]
            if sec == 'rev': people.append(('C', 1500, y0 - 10, 0.5, dict(face=-1, expr='angry' if name in ('point_wide', 'tony_shock') else 'smile')))
            if name in ('end_three', 'chacko_happy', 'meenu_end', 'arjun_smile'):
                people = [('A', 700, y0 + 10, 0.5, dict(face=1, expr='laugh' if name == 'arjun_smile' else 'smile', arm_l='hip')),
                          ('M', 480, y0 + 20, 0.5, dict(face=1, arm_l='chips', arm_r='eat', expr='laugh')),
                          ('C', 1000, y0, 0.5, dict(face=-1, expr='smile', arm_r='hold', hold_prop='box'))]
            if name == 'police_away':
                p = prog(bt, 0.2, 5.0)
                people = [('P', lerp(1150, 1420, p), y0 - 20, 0.48, dict(face=1, walk=0.6 if p < 1 else 0)),
                          ('T', lerp(1000, 1270, p), y0 - 10, 0.5, dict(face=1, expr='sad', arm_l='cuffed', arm_r='cuffed', walk=0.6 if p < 1 else 0, tilt=0.12, look=(0, 0.8))),
                          ('A', 520, y0 + 10, 0.5, dict(face=1, arm_l='hip')), ('M', 330, y0 + 20, 0.5, dict(face=1, arm_l='chips', arm_r='eat', expr='smile'))]
            if name == 'jetty_bucket':
                people = [('A', 560, y0 + 10, 0.5, dict(face=1, arm_r='point', arm_l='hip')), ('C', 1180, y0, 0.5, dict(face=-1, expr='shock')), ('T', 1500, y0 - 10, 0.5, dict(face=-1, expr='scared'))]
        boxp = 0.0
        def d(ctx):
            jetty_world(ctx, t, b, people, rod_on=name not in ('jetty_sasi', 'sasi_hands', 'end_three', 'chacko_happy', 'meenu_end', 'arjun_smile', 'police_away'),
                        bucket_on=name not in ('jetty_sasi', 'sasi_hands', 'end_three', 'chacko_happy', 'meenu_end', 'arjun_smile', 'police_away'), box=boxp, police=name == 'police_away')
            if name in ('jetty_sasi', 'sasi_hands'):
                rrect(ctx, 1640, 880, 170, 130, 12); ctx.set_source(lin(ctx, 0, 880, 0, 1010, [(0, '#5a5e68'), (1, '#2a2e36')])); ctx.fill()
                for k in range(4): ctx.rectangle(1660 + k*38, 900, 20, 60); ctx.set_source_rgba(0, 0, 0, 0.4); ctx.fill()
                text(ctx, '9:45 PM', 1760, 90, 46, '#ffffff')
                if name == 'sasi_hands': marker(ctx, 1320, 780, 1, 'BLACK ENGINE GREASE', prog(lt_, 0.4, 0.3), side=-1)
        g = 0.5
        cams = {'jetty_sasi': [(1450, 760, 1.6)], 'sasi_hands': [(1480, 820, 2.6)],
                'jetty_arrive': [(700, 700, 1.3)], 'jetty_meenu': [face_cam('M', 460, 3.0, floor=y0 + 20, s=g)], 'jetty_two': [(900, 720, 1.4)],
                'jetty_tony': [face_cam('T', 1180, 2.6, floor=y0, s=g), (1180, 760, 1.6)], 'tony_cu': [face_cam('T', 1250, 3.0, floor=y0, s=g)],
                'jetty_rod': [(960, 720, 1.25)], 'arjun_jetty': [face_cam('A', 560, 3.0, floor=y0 + 10, s=g), face_cam('A', 560, 2.3, floor=y0 + 10, s=g)], 'meenu_jetty': [face_cam('M', 360, 2.8, floor=y0 + 20, s=g)],
                'point_wide': [(960, 680, 1.15), (900, 720, 1.4)], 'tony_shock': [face_cam('T', 1250, 3.0, floor=y0, s=g)], 'tony_down': [face_cam('T', 1250, 2.6, floor=y0, s=g), (1100, 760, 1.5)],
                'jetty_bucket': [(960, 760, 1.4), (980, 900, 2.2)], 'jetty_group': [(960, 700, 1.2)],
                'police_away': [(1000, 760, 1.3)], 'end_three': [(760, 700, 1.4)], 'chacko_happy': [face_cam('C', 1000, 2.8, floor=y0, s=g)],
                'meenu_end': [face_cam('M', 480, 3.0, floor=y0 + 20, s=g)], 'arjun_smile': [face_cam('A', 700, 3.0, floor=y0 + 10, s=g)]}[name]
        return d, cams
    # ----- cabin: flashback (10 PM), dark (10:30), investigation
    if name.startswith('fb_'):
        held = 'cash' if name == 'fb_count' else ('box' if name == 'fb_cash' else None)
        po = {'C': dict(face=-1, expr='smile', **(dict(arm_r='hold', hold_prop=held) if held else dict(arm_r='down')))}
        pos = {'C': 1060 if name != 'fb_panel' else 1020}
        def d(ctx):
            cabin_world(ctx, t, b, True, ('C',), po, pos, panel='box' if name == 'fb_panel' else 'closed', mark=False)
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.55, 0.4, 0.2, 0.22); ctx.fill()
            text(ctx, '10:00 PM', 1740, 90, 46, '#ffffff')
        cams = {'fb_count': [face_cam('C', 1060, 2.4), (1100, 720, 2.0)], 'fb_cash': [(1000, 700, 2.2)], 'fb_panel': [(860, 560, 1.9), (800, 540, 2.6)], 'fb_wide': [(960, 560, 1.05)]}[name]
        return d, cams
    if name.startswith('dark_') or name == 'chacko_shock':
        def d(ctx):
            cabin_world(ctx, t, b, name != 'dark_enter', ('C',), {'C': dict(face=-1, expr='shock', arm_l='up' if name == 'chacko_shock' else 'down', arm_r='up' if name == 'chacko_shock' else 'torch')},
                        {'C': lerp(1700, 1250, prog(bt, 0, 2.5)) if name == 'dark_enter' else 1250}, panel='open', mark=False)
            if name == 'dark_enter': glow(ctx, 1000, 640, 260, (1, 0.95, 0.75), 0.4)
            text(ctx, '10:30 PM', 1740, 90, 46, '#ffffff')
        cams = {'dark_enter': [(1300, 600, 1.3)], 'dark_panel': [(PANEL[0] + PANEL[2]/2 - 40, PANEL[1] + PANEL[3]/2, 2.4)], 'chacko_shock': [face_cam('C', 1250, 3.0), face_cam('C', 1250, 2.3)]}[name]
        return d, cams
    cab_names = ('cab_meet', 'chacko_cu', 'arjun_cu', 'arjun_note', 'arjun_stroke', 'cab_wide', 'cab_walk', 'cab_panel', 'table_cu', 'table_cu2',
                 'meenu_cu', 'meenu_chips', 'meenu_note', 'panel_mark', 'mark_cu')
    if name in cab_names:
        who = ('C', 'A', 'M'); pos = {}; po = {'A': dict(arjun_pose), 'M': dict(meenu_pose), 'C': dict(expr='sad' if b['spk'] == 'C' and sec == 'intro' else 'neutral', arm_l='down')}
        if name == 'arjun_stroke': po['A'] = dict(arm_l='hip', arm_r='chin', expr='think')
        if name == 'meenu_note': po['M'] = dict(arm_l='notebook', arm_r='write', expr='smile')
        if name == 'cab_walk':
            p = prog(bt, 0.2, 2.5); pos['A'] = lerp(1420, 1200, p); po['A'] = dict(walk=0.6 if p < 1 else 0, expr='think', face=-1)
        if name in ('panel_mark', 'mark_cu') or sec == 'c2':
            pos = {'A': 1150, 'M': 1380, 'C': 1640}
            po['A'] = dict(arm_l='hip', arm_r='point', expr='think', face=-1)
        if name in ('table_cu', 'table_cu2'): who = ()
        def d(ctx):
            cabin_world(ctx, t, b, True, who, po, pos, panel='open', mark=True)
            if name == 'table_cu2': marker(ctx, TABLE[0] + 205, TABLE[1] - 70, 1, 'GOLD WATCH', prog(lt_, 0.3, 0.3)); marker(ctx, TABLE[0] + 268, TABLE[1] - 30, 2, 'PHONE', prog(lt_, 0.8, 0.3))
            if name == 'cab_panel': marker(ctx, PANEL[0] + PANEL[2] + 40, PANEL[1] + 30, 1, 'SECRET PANEL', prog(lt_, 0.4, 0.3))
            if name == 'panel_mark': marker(ctx, PANEL[0] - 95, PANEL[1] - 20, 1, 'YELLOW MARK', prog(lt_, 0.6, 0.3))
        a_x = pos.get('A', 1420); m_x = pos.get('M', 1640); c_x = pos.get('C', 1180)
        cams = {'cab_meet': [(1300, 620, 1.3)], 'chacko_cu': [face_cam('C', c_x, 3.0), face_cam('C', c_x, 2.3)], 'arjun_cu': [face_cam('A', a_x, 3.0), face_cam('A', a_x, 2.3)],
                'arjun_note': [face_cam('A', a_x, 2.2)], 'arjun_stroke': [face_cam('A', a_x, 3.1)], 'cab_wide': [(960, 560, 1.0), (1000, 600, 1.25)],
                'cab_walk': [(1200, 620, 1.35)], 'cab_panel': [(820, 560, 2.0)], 'table_cu': [(TABLE[0] + 150, TABLE[1] - 60, 3.4)], 'table_cu2': [(TABLE[0] + 200, TABLE[1] - 40, 4.2)],
                'meenu_cu': [face_cam('M', m_x, 3.0), face_cam('M', m_x, 2.3)], 'meenu_chips': [face_cam('M', m_x, 2.5)], 'meenu_note': [face_cam('M', m_x, 2.3)],
                'panel_mark': [(820, 560, 1.8)], 'mark_cu': [(PANEL[0] - 90, PANEL[1] + PANEL[3]*0.5, 5.0)]}[name]
        return d, cams
    # ----- line-up
    if name.startswith('lineup') or name.startswith('sus_') or name in ('replay_two', 'who_card'):
        po = {}; foc = b.get('focus'); dim = ()
        if foc == 'D': po['D'] = dict(expr='neutral', arm_r='hold', hold_prop='rag')
        if foc == 'S': po['S'] = dict(expr='smile', arm_r='hold', hold_prop='ladle')
        if foc == 'T': po['T'] = dict(expr='smug', arm_r='hold', hold_prop='fish')
        if foc == 'R': po['R'] = dict(expr='smile', arm_r='hold', hold_prop='phone')
        if name == 'replay_two': dim = ('D', 'R')
        def d(ctx):
            lineup_world(ctx, t, b, focus=foc if name.startswith('sus_') else None, poses=po, dim=dim)
            if name == 'sus_d_hands': marker(ctx, LX['D'] + 120, bgs.LINE_FLOOR - 330, 1, 'GREASY HANDS', prog(bt, 0.4, 0.3))
            if name == 'replay_two':
                for i, k in enumerate(('D', 'R')): xmark(ctx, LX[k], bgs.LINE_FLOOR - 330, 90, prog(bt, 0.5 + i*0.5, 0.3))
                for i, k in enumerate(('S', 'T')): green_box(ctx, LX[k] - 170, 120, 340, bgs.LINE_FLOOR - 90, prog(bt, 1.6 + i*0.6, 0.3))
            if name == 'who_card':
                for k in LX: text(ctx, '?', LX[k], 220 + 10*math.sin(t*3 + LX[k]), 110, '#ffd23f')
        cams = {'lineup_wide': [(960, 560, 1.0)], 'lineup_pan': [(500, 600, 1.6), (1400, 600, 1.6)],
                'sus_d': [lineup_head_cam('D', 2.4), lineup_head_cam('D', 1.6)], 'sus_s': [lineup_head_cam('S', 2.4), lineup_head_cam('S', 1.6)],
                'sus_t': [lineup_head_cam('T', 2.4), lineup_head_cam('T', 1.6)], 'sus_r': [lineup_head_cam('R', 2.4), lineup_head_cam('R', 1.6)],
                'sus_d_hands': [(LX['D'] + 60, 700, 2.2)], 'replay_two': [(960, 560, 1.0)], 'who_card': [(960, 560, 1.0)]}[name]
        return d, cams
    cards = {
        'title': lambda ctx: title_card(ctx, t, lt_),
        'four_sil': lambda ctx: four_card(ctx, t, lt_, b, False), 'four_reveal': lambda ctx: four_card(ctx, t, lt_, b, True),
        'q_room': lambda ctx: room_card(ctx, t, lt_, 'q'), 'room_explain': lambda ctx: room_card(ctx, t, lt_, 'explain'), 'room_arrow': lambda ctx: room_card(ctx, t, lt_, 'arrow'),
        'knew_card': lambda ctx: knew_card(ctx, t, lt_, 'q'), 'knew_x': lambda ctx: knew_card(ctx, t, lt_, 'x'),
        'q_mark': lambda ctx: mark_card(ctx, t, lt_, 'q'), 'mark_explain': lambda ctx: mark_card(ctx, t, lt_, 'explain'),
        'hands_q': lambda ctx: hands_card(ctx, t, lt_, 'q'), 'hands_yellow': lambda ctx: hands_card(ctx, t, lt_, 'yellow'), 'hands_black': lambda ctx: hands_card(ctx, t, lt_, 'black'),
        'rod_cu': lambda ctx: rod_card(ctx, t, lt_, 'cu'), 'q_rod': lambda ctx: rod_card(ctx, t, lt_, 'q'), 'rod_explain': lambda ctx: rod_card(ctx, t, lt_, 'explain'),
        'fish_cu': lambda ctx: fish_card(ctx, t, lt_, 'cu'), 'fish_explain': lambda ctx: fish_card(ctx, t, lt_, 'explain'),
        'photos3': lambda ctx: photos_card(ctx, t, lt_, 'show'), 'q_photo': lambda ctx: photos_card(ctx, t, lt_, 'q'), 'photo_explain': lambda ctx: photos_card(ctx, t, lt_, 'explain'),
        'photo_zoom': lambda ctx: photo_zoom_card(ctx, t, lt_),
        'recap': lambda ctx: recap_card(ctx, t, lt_, b), 'recap_1': lambda ctx: recap_card(ctx, t, lt_, b, 0), 'recap_2': lambda ctx: recap_card(ctx, t, lt_, b, 1),
        'recap_3': lambda ctx: recap_card(ctx, t, lt_, b, 2), 'bucket_reveal': lambda ctx: bucket_card(ctx, t, lt_), 'end_card': lambda ctx: end_card(ctx, t, lt_),
    }
    return cards[name], None
