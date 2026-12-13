# ================================================================== episode 9 cast / props / worlds / cards
def ftext(ctx, s, x, y, size, col='#ffffff', maxw=1700, alpha=1.0, stroke=None, sw=None):
    while size > 14 and text_w(ctx, s, size) > maxw: size *= 0.93
    return text(ctx, s, x, y, size, col, alpha=alpha, stroke=stroke, sw=sw)

IBRAHIM = dict(name='IBRAHIM', h=0.91, sex='m', skin='#b88458', hair='#d8d6d0', hairstyle='combed_grey', stache=None, beard='short',
               top='work', top_col='#f4f2ea', shirt='#f4f2ea', bottom='mundu', bot_col='#f4f1e8', border='#2a7a5a', shoe='chappal_blue',
               hat=None, glasses='round', build=1.1)
JOSEPH = dict(name='JOSEPH', h=1.0, sex='m', skin='#c08a60', hair='#15110e', hairstyle='short', stache='neat', beard=None,
              top='work', top_col='#7ab89a', shirt='#7ab89a', bottom='trousers', bot_col='#2a2a38', shoe='leather_black',
              hat=None, glasses=None, build=0.98)
RUKHIYA = dict(name='RUKHIYA', h=0.84, sex='f', skin='#c89064', hair='#120e0c', hairstyle='bun', stache=None, beard=None,
               top='kurta', top_col='#6a4a9a', shirt='#ffffff', bottom='churidar', bot_col='#e8e0f0', shoe='flat_sandal',
               hat=None, glasses=None, build=0.95, dupatta='#3a2a6a', scarf='#3a2a6a')
VIVEK = dict(name='VIVEK', h=0.95, sex='m', skin='#9a6440', hair='#15110e', hairstyle='curly', stache='neat', beard=None,
             top='work', top_col='#8a8a92', shirt='#8a8a92', bottom='mundu', bot_col='#3a5a8a', border='#3a5a8a', shoe='barefoot',
             hat=None, glasses=None, build=1.05, hand='#2a2420')
MENON = dict(name='MENON', h=1.0, sex='m', skin='#c8946a', hair='#8a8580', hairstyle='combed_grey', stache='neat', beard=None,
             top='kurta', top_col='#d8c89a', shirt='#ffffff', bottom='churidar', bot_col='#f0ebe0', shoe='leather_black',
             hat=None, glasses='round', build=1.0)
AYESHA = dict(name='AYESHA', h=0.6, sex='f', skin='#c89064', hair='#120e0c', hairstyle='side_ponytail', stache=None, beard=None,
              top='kurta', top_col='#2a6ac8', shirt='#ffffff', bottom='churidar', bot_col='#2a6ac8', shoe='flat_sandal',
              hat=None, glasses=None, build=0.8)
SPEC.update({'A': ARJUN, 'M': MEENU, 'I': IBRAHIM, 'J': JOSEPH, 'R': RUKHIYA, 'V': VIVEK, 'K': MENON, 'P': POLICE, 'Y': AYESHA})
SE = 0.45   # street people scale
SI = 0.62   # shop people scale
F = FLOOR + 10

BRASS = bgs9.BRASS

_orig_prop = chars.draw_prop
def my_prop(ctx, prop, x, y, hh, f, side, t):
    if prop == 'kannadi':
        kannadi(ctx, x, y - hh*0.35, hh/420)
    elif prop == 'tiffin':
        tiffin(ctx, x, y + hh*0.25, hh/300)
    elif prop == 'slip':
        ctx.save(); ctx.translate(x, y - hh*0.1); ctx.rotate(-0.15*f)
        ctx.rectangle(-hh*0.3, -hh*0.18, hh*0.6, hh*0.36); ctx.set_source_rgba(0.98, 0.96, 0.88, 1); ctx.fill_preserve(); outline(ctx, 1.2, 0.4)
        for k in range(3): ctx.rectangle(-hh*0.24, -hh*0.1 + k*hh*0.08, hh*0.4, hh*0.025); ctx.set_source_rgba(0.3, 0.3, 0.5, 0.7); ctx.fill()
        ctx.restore()
    elif prop == 'phone':
        ctx.save(); ctx.translate(x, y - hh*0.1); rrect(ctx, -hh*0.11, -hh*0.2, hh*0.22, hh*0.4, hh*0.04); ctx.set_source_rgba(0.08, 0.08, 0.1, 1); ctx.fill()
        rrect(ctx, -hh*0.09, -hh*0.17, hh*0.18, hh*0.32, hh*0.02); ctx.set_source_rgba(0.4, 0.7, 1, 0.9); ctx.fill(); ctx.restore()
    elif prop == 'rag':
        ctx.save(); ctx.translate(x, y); ellipse(ctx, 0, 0, hh*0.16, hh*0.1); ctx.set_source_rgba(*hexc('#e8e0c8')); ctx.fill(); ctx.restore()
    elif prop == 'polrag':
        ctx.save(); ctx.translate(x, y); ellipse(ctx, 0, 0, hh*0.16, hh*0.1); ctx.set_source_rgba(*hexc('#2a2420')); ctx.fill(); ctx.restore()
    elif prop == 'bag9':
        ctx.save(); ctx.translate(x, y + hh*0.1); rrect(ctx, -hh*0.22, -hh*0.18, hh*0.44, hh*0.36, hh*0.06); ctx.set_source_rgba(*hexc('#d8a12a')); ctx.fill_preserve(); outline(ctx, 1.5, 0.5)
        kannadi(ctx, hh*0.02, -hh*0.25, hh/900); ctx.restore()
    else: _orig_prop(ctx, prop, x, y, hh, f, side, t)
chars.draw_prop = my_prop

_orig_head = chars.head
def my_head(ctx, spec, g, pose, t):
    rx, ry, hc = g['rx'], g['ry'], g['hc']
    if spec.get('scarf'):
        ellipse(ctx, 0, hc + ry*0.1, rx*1.32, ry*1.3); ctx.set_source_rgba(*hexc(dk(spec['scarf'], 0.12))); ctx.fill()
    _orig_head(ctx, spec, g, pose, t)
    if spec.get('scarf'):
        ctx.save(); ctx.translate(0, hc)
        ctx.arc(0, -ry*0.05, rx*1.12, math.pi*1.02, math.pi*1.98); ctx.set_source_rgba(*hexc(spec['scarf'])); ctx.set_line_width(rx*0.34); ctx.stroke()
        ctx.restore()
chars.head = my_head

# ------------------------------------------------------------------ props
def kannadi(ctx, x, y, s=1.0, lamps=0, t=0.0, glow_=0.0, stand=True):
    """Aranmula kannadi: round metal mirror in an ornate brass frame with a crest, on a short stand. (x, y) = mirror centre.
    lamps: 0 = plain, 1 = one hanging-lamp glint (metal mirror), 2 = glint + faint ghost (glass mirror)"""
    R = 100
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if glow_ > 0: glow(ctx, 0, 0, 260, (1, 0.85, 0.5), 0.5*glow_)
    if stand:
        ctx.move_to(-16, R + 6); ctx.line_to(16, R + 6); ctx.line_to(22, R + 70); ctx.line_to(-22, R + 70); ctx.close_path(); ctx.set_source(lin(ctx, -22, 0, 22, 0, BRASS)); ctx.fill()
        ellipse(ctx, 0, R + 80, 70, 16); ctx.set_source(lin(ctx, -70, 0, 70, 0, BRASS)); ctx.fill()
        ellipse(ctx, 0, R + 74, 60, 10); ctx.set_source_rgba(1, 0.95, 0.7, 0.4); ctx.fill()
    # crest (kireedam) on top
    ctx.move_to(0, -R - 78); ctx.curve_to(36, -R - 50, 40, -R - 18, 22, -R + 4); ctx.line_to(-22, -R + 4); ctx.curve_to(-40, -R - 18, -36, -R - 50, 0, -R - 78)
    ctx.set_source(lin(ctx, -40, 0, 40, 0, BRASS)); ctx.fill()
    ctx.arc(0, -R - 34, 10, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#c8302a')); ctx.fill()
    for sx in (-1, 1):
        ctx.move_to(sx*30, -R - 4); ctx.curve_to(sx*70, -R - 30, sx*84, -R + 10, sx*62, -R + 30); ctx.set_source(lin(ctx, -84, 0, 84, 0, BRASS)); ctx.set_line_width(10); ctx.stroke()
    # frame ring with beads
    ctx.arc(0, 0, R + 16, 0, 2*math.pi); ctx.set_source(lin(ctx, -R, -R, R, R, BRASS)); ctx.fill()
    for k in range(28):
        a = k/28*2*math.pi; ctx.arc(math.cos(a)*(R + 10), math.sin(a)*(R + 10), 3.6, 0, 2*math.pi); ctx.set_source_rgba(1, 0.92, 0.6, 0.9); ctx.fill()
    # mirror face (bell-metal: warm silver)
    ctx.arc(0, 0, R, 0, 2*math.pi); ctx.set_source(rad(-30, -40, 5, R*1.2, [(0, (0.97, 0.95, 0.88, 1)), (0.6, (0.82, 0.78, 0.66, 1)), (1, (0.6, 0.55, 0.44, 1))])); ctx.fill()
    ctx.save(); ctx.arc(0, 0, R, 0, 2*math.pi); ctx.clip()
    ctx.move_to(-R, -20); ctx.line_to(-20, -R); ctx.line_to(10, -R); ctx.line_to(-R, 10); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    ctx.move_to(-R, 40); ctx.line_to(40, -R); ctx.line_to(55, -R); ctx.line_to(-R, 55); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.2); ctx.fill()
    if lamps:
        def lampg(lx, ly, a):
            glow(ctx, lx, ly, 46, (1, 0.8, 0.4), 0.7*a)
            ctx.move_to(lx - 26, ly); ctx.curve_to(lx - 20, ly + 18, lx + 20, ly + 18, lx + 26, ly); ctx.close_path(); ctx.set_source_rgba(0.75, 0.55, 0.2, a); ctx.fill()
            for k in range(3):
                ellipse(ctx, lx - 14 + k*14, ly - 8, 4.5, 9); ctx.set_source_rgba(1, 0.85, 0.4, a); ctx.fill()
            ctx.move_to(lx, ly - 18); ctx.line_to(lx, ly - 60); ctx.set_source_rgba(0.4, 0.3, 0.1, 0.6*a); ctx.set_line_width(2.5); ctx.stroke()
        lampg(20, -40, 1.0)
        if lamps == 2: lampg(44, -22, 0.5)
    ctx.restore()
    ctx.restore()

def case9(ctx, state='real', lid=0.0, t=0.0, prints=False):
    """glass display case content + glass. state: real | fake | empty"""
    x, y, w, h = CASE
    # velvet lining
    rrect(ctx, x + 14, y + 14, w - 28, h - 14, 6); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#f8f6f0'), (1, '#dcd8cc')])); ctx.fill()
    for k in range(6):
        ctx.move_to(x + 30 + k*55, y + 20); ctx.curve_to(x + 40 + k*55, y + 120, x + 20 + k*55, y + 200, x + 34 + k*55, y + h - 4)
        ctx.set_source_rgba(0.7, 0.68, 0.6, 0.25); ctx.set_line_width(3); ctx.stroke()
    if prints:
        for (px, py, rot) in ((x + 90, y + h - 40, -0.3), (x + w - 90, y + h - 50, 0.3)):
            ctx.save(); ctx.translate(px, py); ctx.rotate(rot)
            ellipse(ctx, 0, 0, 26, 18); ctx.set_source_rgba(0.1, 0.08, 0.06, 0.75); ctx.fill()
            for j in range(4): ellipse(ctx, -18 + j*12, -24, 6, 10); ctx.fill()
            ctx.restore()
    if state in ('real', 'fake'):
        kannadi(ctx, MIR[0], MIR[1] - 20, 0.62)
    else:
        ellipse(ctx, MIR[0], MIR[1] + 52, 46, 9); ctx.set_source_rgba(0.6, 0.58, 0.5, 0.35); ctx.fill()
    # glass
    ctx.rectangle(x, y, w, h); ctx.set_source_rgba(0.75, 0.9, 1, 0.12); ctx.fill()
    for (a, b_) in ((0.1, 0.22), (0.55, 0.62)):
        ctx.move_to(x + w*a, y); ctx.line_to(x + w*b_, y); ctx.line_to(x + w*b_ - 60, y + h); ctx.line_to(x + w*a - 60, y + h); ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.12); ctx.fill()
    ctx.rectangle(x, y, w, h); ctx.set_source(lin(ctx, x, 0, x + w, 0, BRASS)); ctx.set_line_width(8); ctx.stroke()
    # lid (top) - lifts when open
    ly = y - 160*lid
    ctx.save(); ctx.translate(x + w/2, y); ctx.rotate(-0.0); ctx.restore()
    ctx.rectangle(x - 6, ly - 10, w + 12, 14); ctx.set_source(lin(ctx, x, 0, x + w, 0, BRASS)); ctx.fill()
    # small lock
    rrect(ctx, x + w/2 - 18, y + h - 34, 36, 30, 5); ctx.set_source(lin(ctx, x + w/2 - 18, 0, x + w/2 + 18, 0, BRASS)); ctx.fill()
    ctx.arc(x + w/2, y + h - 20, 5, 0, 2*math.pi); ctx.set_source_rgba(0.15, 0.1, 0.05, 1); ctx.fill()

def tiffin(ctx, x, y, s=1.0, open_=False, t=0.0, k_up=0.0):
    """steel 3-tier tiffin carrier, (x, y) bottom centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    steel = [(0, '#6a6e76'), (0.35, '#f0f2f6'), (0.7, '#a8acb4'), (1, '#4a4e56')]
    ellipse(ctx, 0, 4, 110, 18); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    tiers = 3 if not open_ else 2
    for k in range(tiers):
        yy = -k*90
        rrect(ctx, -90, yy - 86, 180, 86, 12); ctx.set_source(lin(ctx, -90, 0, 90, 0, steel)); ctx.fill()
        ctx.rectangle(-92, yy - 90, 184, 8); ctx.set_source_rgba(0.5, 0.52, 0.58, 1); ctx.fill()
    if open_:
        ellipse(ctx, 0, -tiers*90 + 4, 90, 18); ctx.set_source_rgba(0.25, 0.26, 0.3, 1); ctx.fill()
        kannadi(ctx, 0, -tiers*90 - 90 - 120*k_up, 0.7, lamps=1, glow_=1.0)
    else:
        ctx.move_to(-96, -tiers*90 + 20); ctx.line_to(-96, -tiers*90 - 60); ctx.curve_to(-96, -tiers*90 - 130, 96, -tiers*90 - 130, 96, -tiers*90 - 60); ctx.line_to(96, -tiers*90 + 20)
        ctx.set_source_rgba(0.45, 0.47, 0.52, 1); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()

def palms(ctx, x, y, s=1.0, col='#2a2420', skin='#9a6440'):
    """two open palms facing the viewer; col = stain colour (None = clean)"""
    for sx in (-1, 1):
        ctx.save(); ctx.translate(x + sx*120*s, y); ctx.scale(s*sx, s)
        ctx.move_to(-60, 120); ctx.curve_to(-75, 40, -70, -20, -60, -40); ctx.line_to(60, -40); ctx.curve_to(70, 0, 70, 60, 50, 120); ctx.close_path()
        ctx.set_source_rgba(*hexc(skin)); ctx.fill()
        for j, (fx_, L) in enumerate(((-48, 70), (-16, 92), (16, 98), (46, 80))):
            rrect(ctx, fx_ - 14, -40 - L, 28, L + 10, 14); ctx.set_source_rgba(*hexc(skin)); ctx.fill()
        rrect(ctx, 54, -10, 70, 30, 15); ctx.set_source_rgba(*hexc(skin)); ctx.fill()
        if col:
            rnd = random.Random(3 + sx)
            for k in range(16):
                ellipse(ctx, rnd.uniform(-55, 55), rnd.uniform(-120, 100), rnd.uniform(10, 26), rnd.uniform(6, 18)); ctx.set_source_rgba(*hexc(col, 0.75)); ctx.fill()
            for (fx_, L) in ((-48, 70), (-16, 92), (16, 98), (46, 80)):
                ellipse(ctx, fx_, -40 - L + 16, 13, 14); ctx.set_source_rgba(*hexc(col, 0.9)); ctx.fill()
        ctx.restore()

def stamp(ctx, lab, x=1740, y=90):
    w = text_w(ctx, lab, 34) + 40
    rrect(ctx, x - w/2, y - 34, w, 62, 10); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.78); ctx.fill()
    text(ctx, lab, x, y + 10, 34, '#ffd23f')

def sepia(ctx):
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.55, 0.38, 0.15, 0.32); ctx.fill()

def nightwash(ctx, a=0.45):
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.02, 0.04, 0.16, a); ctx.fill()

def people_draw(ctx, t, b, people, floor_default):
    for (k, x, y, s, po) in sorted(people, key=lambda p: (p[2] if p[2] is not None else floor_default, p[1])):
        pp = dict(face=1, expr='neutral'); pp.update(po); pp['talk'] = talk_of(b, k, t)
        human(ctx, x, y if y is not None else floor_default, s, SPEC[k], pp, t)

def eye_icon(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, 0); ctx.curve_to(-30, -40, 30, -40, 60, 0); ctx.curve_to(30, 40, -30, 40, -60, 0); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ctx.arc(0, 0, 22, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2a6ac8')); ctx.fill(); ctx.arc(0, 0, 10, 0, 2*math.pi); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
    ctx.restore()

def panel(ctx, x, y, w_, h_, col='#24305a', edge='#1e6ae8'):
    rrect(ctx, x, y, w_, h_, 26); ctx.set_source(lin(ctx, 0, y, 0, y + h_, [(0, col), (1, dk(col, 0.45))])); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(edge)); ctx.set_line_width(5); ctx.stroke()

def repaint(ctx, name, rect):
    """paint part of a cached background again (to put people BEHIND the counter)"""
    ctx.save(); ctx.rectangle(*rect); ctx.clip(); bgs.paint(ctx, name); ctx.restore()

# ------------------------------------------------------------------ worlds
COUNTER_FRONT = (COUNTER[0] - 22, COUNTER[1] - 26, COUNTER[2] + 44, COUNTER[3] + 30)
def street_world(ctx, t, b, mode='eve', people=()):
    bgs.paint(ctx, 'street9_' + mode)
    people_draw(ctx, t, b, people, STREET)

def shop_world(ctx, t, b, mode='day', people=(), behind=(), state='real', lid=0.0, prints=False, drawer=False):
    name = 'shop9' if mode == 'day' else 'shop9_eve'
    bgs.paint(ctx, name)
    case9(ctx, state, lid, t, prints)
    if behind:
        people_draw(ctx, t, b, behind, F - 60)
        repaint(ctx, name, COUNTER_FRONT)
    if drawer:
        dx, dy, dw, dh = DRAWER
        rrect(ctx, dx - 10, dy + dh - 6, dw + 20, 46, 4); ctx.set_source(lin(ctx, 0, dy, 0, dy + 50, [(0, '#9a6a3a'), (1, '#5a3418')])); ctx.fill()
        ctx.save(); ctx.translate(dx + dw/2, dy + dh + 10); ctx.rotate(0.2)
        ctx.arc(-26, 0, 12, 0, 2*math.pi); ctx.set_source(lin(ctx, -40, 0, 40, 0, BRASS)); ctx.set_line_width(6); ctx.stroke()
        ctx.rectangle(-14, -4, 40, 8); ctx.fill(); ctx.restore()
    people_draw(ctx, t, b, people, F)

def back_world(ctx, t, b, people=(), shine=1.0):
    bgs.paint(ctx, 'back9')
    brass_lamp(ctx, 1000, BENCH[1] - 30, 0.95, shine)
    people_draw(ctx, t, b, people, F)

def school_world(ctx, t, b, people=()):
    bgs.paint(ctx, 'school9')
    people_draw(ctx, t, b, people, 1000)

LX = {'V': 480, 'R': 960, 'J': 1440}
LLAB = {'V': 'പിച്ചളപ്പണിക്കാരൻ', 'R': 'ശുചീകരണം', 'J': 'വിൽപ്പനക്കാരൻ'}
LNAME = {'V': 'വിവേക്', 'R': 'റുഖിയ', 'J': 'ജോസഫ്'}
def lineup_world(ctx, t, b, focus=None, poses=None):
    bgs.paint(ctx, 'lineup')
    poses = poses or {}
    for k in ('V', 'R', 'J'):
        x = LX[k]
        po = dict(face=1 if x < 960 else (-1 if x > 960 else 1), expr='neutral'); po.update(poses.get(k, {})); po['talk'] = talk_of(b, k, t)
        if focus and k != focus:
            ctx.push_group(); human(ctx, x, bgs.LINE_FLOOR, bgs.LINE_S, SPEC[k], po, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.45)
        else:
            if focus: glow(ctx, x, 600, 300, (1, 0.95, 0.75), 0.2)
            human(ctx, x, bgs.LINE_FLOOR, bgs.LINE_S, SPEC[k], po, t)
        rrect(ctx, x - 200, bgs.LINE_FLOOR + 8, 400, 70, 12); ctx.set_source_rgba(0.03, 0.03, 0.08, 0.9); ctx.fill()
        ftext(ctx, LNAME[k] + ' – ' + LLAB[k], x, bgs.LINE_FLOOR + 54, 30, '#ffd23f', 380)

def lineup_head_cam(k, z=2.6):
    g = geo(SPEC[k]); return (LX[k], bgs.LINE_FLOOR + g['hc']*bgs.LINE_S + 80, z)

# ------------------------------------------------------------------ cards
def title_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_red')
    kannadi(ctx, 520, 560, 2.0*back(prog(lt_, 0.1, 0.5)) + 0.001, lamps=1, glow_=0.8)
    text(ctx, '?', W/2 + 680, 860 + 12*math.sin(t*3), 200, '#ffd23f')
    ftext(ctx, 'ഡിറ്റക്ടീവ് അർജുൻ', W/2, 150, 50, '#f0c860', alpha=prog(lt_, 0.1, 0.4))
    s = 1 + 0.03*sprog(lt_, 0, 3)
    ctx.save(); ctx.translate(W/2 + 330, 560); ctx.scale(s, s)
    ftext(ctx, 'ആരാണ്', 0, 0, 100, '#ffffff', 1000, alpha=prog(lt_, 0.2, 0.3))
    ftext(ctx, 'ആറന്മുള കണ്ണാടി', 0, 140, 110, '#ffd23f', 1000, alpha=prog(lt_, 0.4, 0.3))
    ftext(ctx, 'മോഷ്ടിച്ചത്?', 0, 280, 100, '#ffffff', 1000, alpha=prog(lt_, 0.6, 0.3)); ctx.restore()

def kannadi_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    kannadi(ctx, 600, 500, 2.4*back(prog(lt_, 0.1, 0.5)) + 0.001, lamps=1, glow_=0.6)
    ctx.save(); ctx.translate(1330, 470); sc = back(prog(lt_, 0.9, 0.4)); ctx.scale(sc + 0.001, sc + 0.001)
    ftext(ctx, '₹10 ലക്ഷം', 0, 0, 140, '#ffd23f'); ctx.restore()
    ftext(ctx, 'ആറന്മുള കണ്ണാടി', 1330, 280, 70, '#f0c860', 800, alpha=prog(lt_, 0.3, 0.4))
    ftext(ctx, 'ചില്ലല്ല – ലോഹക്കണ്ണാടി', 1330, 620, 56, '#ffffff', 800, alpha=prog(lt_, 0.5, 0.4))
    ftext(ctx, '200 വർഷം പഴക്കം', 1330, 720, 52, '#9ad0ff', 800, alpha=prog(lt_, 1.6, 0.4))

def finger_lens(ctx, cx, cy, r, gap, lab, col, t, p=1.0, arrow=False):
    """lens view: a finger touching a mirror and its reflection; gap 0 = touching (metal), >0 = glass"""
    if p <= 0.02: return
    ctx.save(); ctx.translate(cx, cy); s = back(clamp(p)); ctx.scale(s, s)
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source(rad(-60, -80, 10, r*1.2, [(0, (0.95, 0.93, 0.86, 1)), (1, (0.62, 0.58, 0.48, 1))])); ctx.fill()
    ctx.save(); ctx.arc(0, 0, r, 0, 2*math.pi); ctx.clip()
    skin = '#d49a6a'
    a = math.radians(40); dx, dy = math.cos(a), -math.sin(a)
    for sign_, alpha in ((-1, 0.5), (1, 1.0)):          # reflection (bottom-left, dimmer) then the real finger (top-right)
        ctx.save(); ctx.translate(sign_*dx*gap/2, sign_*dy*gap/2)
        ctx.rotate(math.atan2(sign_*dy, sign_*dx))
        rrect(ctx, 0, -34, r*1.4, 68, 34); ctx.set_source_rgba(*hexc(skin if sign_ > 0 else dk(skin, 0.3), alpha)); ctx.fill()
        rrect(ctx, 6, -24, 46, 48, 18); ctx.set_source_rgba(1, 0.9, 0.85, 0.7*alpha); ctx.fill()
        ctx.restore()
    ctx.restore()
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source(lin(ctx, -r, -r, r, r, BRASS)); ctx.set_line_width(18); ctx.stroke()
    if arrow and gap > 0:
        ctx.save(); ctx.rotate(-a)
        ctx.set_source_rgba(*hexc('#e8283a')); ctx.set_line_width(6)
        for sgn in (-1, 1):
            ctx.move_to(sgn*gap/2, -90); ctx.line_to(sgn*gap/2, 90); ctx.stroke()
        ctx.restore()
    ctx.restore()
    ftext(ctx, lab, cx, cy + r + 80, 52, col, 2*r + 120, alpha=p)

def finger_card(ctx, t, lt_, mode):
    """two | q | explain | explain2"""
    bgs.paint(ctx, 'card_blue')
    r = 280
    finger_lens(ctx, 520, 430, r, 0, 'കണ്ണാടി 1: ഹാജിയാരുടെ വീട്ടിലെ' if mode in ('two', 'q') else 'ആറന്മുള: ലോഹം', '#ffffff' if mode in ('two', 'q') else '#2ad06a', t, prog(lt_, 0.1, 0.4))
    finger_lens(ctx, 1400, 430, r, 90, 'കണ്ണാടി 2: കടയിലെ' if mode in ('two', 'q') else 'ചില്ല് കണ്ണാടി', '#ffffff' if mode in ('two', 'q') else '#ff6a6a', t, prog(lt_, 0.4, 0.4), arrow=mode == 'explain2')
    if mode == 'explain':
        tick(ctx, 700, 640, 60, prog(lt_, 0.8, 0.3))
        marker(ctx, 650, 290, 1, 'തൊട്ടുനിൽക്കുന്നു', prog(lt_, 1.2, 0.3))
    if mode == 'explain2':
        xmark(ctx, 1600, 650, 50, prog(lt_, 1.6, 0.3))
        marker(ctx, 1560, 230, 2, 'വിടവ്!', prog(lt_, 0.6, 0.3))
        # cross-section diagram
        q = prog(lt_, 2.4, 0.4)
        if q > 0:
            panel(ctx, 1080, 840, 640, 170, '#24305a', '#ffd23f')
            ctx.rectangle(1300, 865, 40, 120); ctx.set_source_rgba(0.75, 0.9, 1, 0.6*q); ctx.fill()
            ctx.rectangle(1340, 865, 10, 120); ctx.set_source_rgba(0.85, 0.85, 0.9, q); ctx.fill()
            ftext(ctx, 'ചില്ല്', 1210, 920, 34, '#9ad0ff', 200, alpha=q); ftext(ctx, 'രസം', 1440, 920, 34, '#ffffff', 200, alpha=q)
            ftext(ctx, 'ചില്ലിന്റെ കനം = വിടവ്', 1400, 995, 30, '#ffd23f', 600, alpha=q)

def swap_card(ctx, t, lt_):
    bgs.paint(ctx, 'card')
    p1 = prog(lt_, 0.3, 1.0); p2 = prog(lt_, 1.6, 1.0)
    panel(ctx, 700, 260, 520, 560, '#2a2030', '#ffd23f')
    ftext(ctx, 'ചില്ലുപെട്ടി', 960, 320, 44, '#ffd23f', 480)
    kannadi(ctx, lerp(960, 360, sprog(lt_, 0.3, 1.0)), 560, 1.0, lamps=1, glow_=0.6)
    if p2 > 0: kannadi(ctx, lerp(1560, 960, sprog(lt_, 1.6, 1.0)), 560, 1.0, lamps=2)
    ftext(ctx, 'യഥാർത്ഥം – പുറത്ത്', 360, 820, 44, '#2ad06a', 520, alpha=p1)
    ftext(ctx, 'ചില്ല് കണ്ണാടി – അകത്ത്', 1560, 820, 44, '#ff8a7a', 600, alpha=prog(lt_, 1.6, 0.3))
    ftext(ctx, 'പൂട്ട് പൊട്ടിച്ചില്ല – താക്കോൽ കൊണ്ട് തുറന്നു', 960, 980, 46, '#ffffff', 1500, alpha=prog(lt_, 2.6, 0.4))

def phone_photo(ctx, x, y, w_, h_, kind, lab, p=1.0, zoom=False):
    """phone frame with a photo of the case; kind 1 = one lamp glint, 2 = two"""
    if p <= 0.02: return
    ctx.save(); ctx.translate(x + w_/2, y + h_/2); s = back(clamp(p)); ctx.scale(s, s); ctx.translate(-w_/2, -h_/2)
    rrect(ctx, -24, -60, w_ + 48, h_ + 120, 44); ctx.set_source_rgba(0.07, 0.07, 0.09, 1); ctx.fill()
    ctx.save(); rrect(ctx, 0, 0, w_, h_, 12); ctx.clip()
    ctx.rectangle(0, 0, w_, h_); ctx.set_source(lin(ctx, 0, 0, 0, h_, [(0, '#c8884a'), (1, '#6a3a18')])); ctx.fill()
    rrect(ctx, w_*0.1, h_*0.12, w_*0.8, h_*0.7, 6); ctx.set_source_rgba(0.96, 0.95, 0.9, 1); ctx.fill()
    kannadi(ctx, w_/2, h_*0.5, w_/520, lamps=kind)
    ctx.move_to(w_/2, 0); ctx.line_to(w_/2, 40); ctx.set_source_rgba(0.4, 0.3, 0.1, 1); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(w_/2 - 40, 44); ctx.curve_to(w_/2 - 34, 70, w_/2 + 34, 70, w_/2 + 40, 44); ctx.close_path(); ctx.set_source(lin(ctx, w_/2 - 40, 0, w_/2 + 40, 0, BRASS)); ctx.fill()
    for k in range(3): glow(ctx, w_/2 - 20 + k*20, 38, 20, (1, 0.8, 0.4), 0.6)
    ctx.rectangle(0, h_ - 90, w_, 90); ctx.set_source_rgba(0, 0, 0, 0.55); ctx.fill()
    text(ctx, lab, w_/2, h_ - 32, 40, '#ffffff')
    ctx.restore(); ctx.restore()

def photos_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card_blue')
    phone_photo(ctx, 300, 120, 480, 620, 1, 'രാവിലെ 11:00', prog(lt_, 0.1, 0.4))
    phone_photo(ctx, 1140, 120, 480, 620, 2, 'വൈകുന്നേരം 4:00', prog(lt_, 0.4, 0.4))
    if mode in ('explain', 'explain2'):
        for (cx, n, ok) in ((540, '1 വിളക്ക്', True), (1380, '2 വിളക്ക്', False)):
            q = prog(lt_, 0.6 if ok else 1.6, 0.3)
            ctx.arc(cx + 30, 120 + 310 - 30, 70, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffd23f', q)); ctx.set_line_width(8); ctx.stroke()
            ftext(ctx, n + (' – ലോഹം' if ok else ' – ചില്ല്') if mode == 'explain2' else n, cx, 880, 52, '#2ad06a' if ok else '#ff6a6a', 500, alpha=q)
            (tick if ok else xmark)(ctx, cx + 230, 170, 50, q)

def tl_x(hh, mm=0): return 180 + (hh + mm/60 - 10)*(1560/7.0)
def timeline_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card')
    y = 560
    ctx.rectangle(tl_x(10), y - 14, tl_x(17) - tl_x(10), 28); ctx.set_source_rgba(0.3, 0.32, 0.45, 1); ctx.fill()
    for h_ in range(10, 18):
        x = tl_x(h_); ctx.rectangle(x - 2, y - 30, 4, 60); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
        ftext(ctx, f'{h_ if h_ <= 12 else h_ - 12}:00', x, y + 80, 34, '#ffffff', 160)
    q = prog(lt_, 0.4, 0.4)
    x0, x1 = tl_x(13), tl_x(14, 30)
    rrect(ctx, x0, y - 40, x1 - x0, 80, 12); ctx.set_source_rgba(*hexc('#ffd23f', 0.85*q)); ctx.fill()
    ftext(ctx, 'ഹാജിയാർ ഊണിന് – താക്കോൽ വലിപ്പിൽ', (x0 + x1)/2, y - 90, 40, '#ffd23f', 700, alpha=q)
    for (h_, ok, lab) in ((11, True, 'യഥാർത്ഥം'), (16, False, 'ചില്ല്')):
        x = tl_x(h_); p = prog(lt_, 0.1, 0.3)
        kannadi(ctx, x, 300, 0.55, lamps=1 if ok else 2)
        ftext(ctx, lab, x, 460, 36, '#2ad06a' if ok else '#ff6a6a', 300, alpha=p)
    ftext(ctx, 'ബാക്കി സമയം: ഹാജിയാർ പെട്ടിക്കരികെ', 960, 760, 40, '#ffffff', 1200, alpha=prog(lt_, 1.2, 0.4))
    if mode == 'two':
        q2 = prog(lt_, 0.3, 0.4)
        ctx.set_source_rgba(*hexc('#e8283a', q2)); ctx.set_line_width(8); rrect(ctx, x0 - 14, y - 54, x1 - x0 + 28, 108, 16); ctx.stroke()
        ftext(ctx, 'മോഷണം ഇവിടെ!', (x0 + x1)/2, y + 160, 60, '#ff6a6a', 800, alpha=q2)

def who_card(ctx, t, lt_, b, keys, crossed=None, qmark=(), title=None, eyes=False):
    bgs.paint(ctx, 'card')
    n = len(keys); crossed = crossed or {}
    for i, k in enumerate(keys):
        x = W/2 + (i - (n - 1)/2)*460
        q = prog(lt_, 0.1 + i*0.25, 0.4)
        glow(ctx, x, 560, 260, (1, 0.9, 0.6), 0.18*q)
        if k in crossed: ctx.push_group()
        human(ctx, x, 930, 0.8, SPEC[k], dict(face=1 if x < W/2 else -1, expr='scared' if k in qmark else 'neutral'), t)
        if k in crossed: ctx.pop_group_to_source(); ctx.paint_with_alpha(0.35)
        if eyes: eye_icon(ctx, x, 230, 1.1*back(q) + 0.001)
        rrect(ctx, x - 190, 950, 380, 96, 14); ctx.set_source_rgba(0.05, 0.05, 0.12, 0.9); ctx.fill()
        text(ctx, LNAME[k], x, 992, 36, '#ffffff'); ftext(ctx, LLAB[k], x, 1032, 28, '#ffd23f', 360)
        if k in crossed: xmark(ctx, x, 560, 120, crossed[k])
        if k in qmark: text(ctx, '?', x, 230 + 10*math.sin(t*3 + i), 140, '#ffd23f')
    if title: ftext(ctx, title, W/2, 120, 60, '#ffffff', 1600)

def lining_card(ctx, t, lt_, mode):
    """q | explain | explain2"""
    bgs.paint(ctx, 'card_blue')
    # lining close-up panel
    def lining(x, y, w_, h_, dirty, p):
        if p <= 0.02: return
        rrect(ctx, x, y, w_, h_, 18); ctx.set_source(lin(ctx, 0, y, 0, y + h_, [(0, '#fbfaf6'), (1, '#e0dcd0')])); ctx.fill()
        for k in range(8):
            ctx.move_to(x + 40 + k*(w_ - 80)/7, y + 10); ctx.curve_to(x + 60 + k*(w_ - 80)/7, y + h_*0.4, x + 30 + k*(w_ - 80)/7, y + h_*0.7, x + 45 + k*(w_ - 80)/7, y + h_ - 10)
            ctx.set_source_rgba(0.7, 0.68, 0.6, 0.3); ctx.set_line_width(4); ctx.stroke()
        kannadi(ctx, x + w_/2, y + h_*0.42, 0.9, stand=True) if not dirty else None
        if dirty:
            rnd = random.Random(8)
            for (px, py, rot) in ((x + w_*0.3, y + h_*0.7, -0.4), (x + w_*0.7, y + h_*0.72, 0.4), (x + w_*0.5, y + h_*0.3, 0.1)):
                ctx.save(); ctx.translate(px, py); ctx.rotate(rot)
                ellipse(ctx, 0, 0, 50, 34); ctx.set_source_rgba(0.12, 0.1, 0.08, 0.8); ctx.fill()
                for j in range(4): ellipse(ctx, -36 + j*24, -48, 11, 18); ctx.fill()
                ctx.restore()
        ctx.set_source_rgba(*hexc('#c8a040')); ctx.set_line_width(10); rrect(ctx, x, y, w_, h_, 18); ctx.stroke()
    if mode == 'q':
        lining(150, 180, 760, 720, False, prog(lt_, 0.1, 0.3))
        ftext(ctx, 'പെട്ടിയിലെ തുണി: തൂവെള്ള', 530, 980, 46, '#ffffff', 760, alpha=prog(lt_, 0.3, 0.3))
        panel(ctx, 1020, 180, 760, 720, '#2a2420', '#ffd23f')
        palms(ctx, 1400, 560, 1.4, '#1a1612', VIVEK['skin'])
        ftext(ctx, 'വിവേകിന്റെ കൈകൾ: കറുപ്പ്', 1400, 980, 46, '#ffd23f', 760, alpha=prog(lt_, 0.6, 0.3))
    else:
        lining(150, 180, 760, 720, True, prog(lt_, 0.1, 0.3))
        ftext(ctx, 'വിവേക് തൊട്ടിരുന്നെങ്കിൽ...', 530, 980, 46, '#ff8a7a', 760, alpha=prog(lt_, 0.3, 0.3))
        xmark(ctx, 530, 540, 90, prog(lt_, 1.0, 0.3) if mode == 'explain2' else 0)
        lining(1010, 180, 760, 720, False, prog(lt_, 0.4, 0.3))
        ftext(ctx, 'പക്ഷേ തുണി: തൂവെള്ള', 1390, 980, 46, '#2ad06a', 760, alpha=prog(lt_, 0.6, 0.3))
        tick(ctx, 1700, 260, 50, prog(lt_, 0.9, 0.3))

def register_card(ctx, t, lt_, mode):
    """show | q | explain | explain2"""
    bgs.paint(ctx, 'card')
    # register book
    x, y, w_, h_ = 140, 230, 1000, 660
    rrect(ctx, x - 20, y - 20, w_ + 40, h_ + 40, 16); ctx.set_source_rgba(*hexc('#2a4a8a')); ctx.fill()
    ctx.rectangle(x, y, w_, h_); ctx.set_source_rgba(0.98, 0.97, 0.92, 1); ctx.fill()
    ftext(ctx, 'ഗേറ്റ് രജിസ്റ്റർ – ഇന്നലെ', x + w_/2, y + 70, 48, '#1a2a5a', w_ - 60)
    cols = [x + 110, x + 370, x + 640, x + 880]
    for c, lab in zip(cols, ('സമയം', 'പേര്', 'കുട്ടി', '')):
        if lab: ftext(ctx, lab, c, y + 150, 36, '#c8302a', 240)
    rows = [('12:50', 'ലത', 'മനു 3A', 'വന്നു'), ('1:20', 'റുഖിയ', 'ആയിഷ 5B', 'വന്നു'), ('1:45', 'ബിന്ദു', 'അമൽ 2C', 'പോയി'), ('2:10', 'റുഖിയ', 'ആയിഷ 5B', 'പോയി'), ('2:40', 'ജമീല', 'സന', 'വന്നു')]
    for i, row in enumerate(rows):
        ry = y + 210 + i*100
        ctx.move_to(x + 20, ry + 30); ctx.line_to(x + w_ - 20, ry + 30); ctx.set_source_rgba(0.5, 0.6, 0.8, 0.5); ctx.set_line_width(2); ctx.stroke()
        hl = mode in ('explain', 'explain2') and row[1] == 'റുഖിയ'
        if hl:
            q = prog(lt_, 0.3 + (0.6 if row[0] == '2:10' else 0), 0.3)
            rrect(ctx, x + 20, ry - 50, w_ - 40, 80, 10); ctx.set_source_rgba(1, 0.85, 0.2, 0.45*q); ctx.fill()
        for c, val in zip(cols, row):
            ftext(ctx, val, c, ry, 40, '#1a1a3a' if not hl else '#000000', 240)
    # map: shop <-> school
    panel(ctx, 1230, 200, 560, 640)
    ftext(ctx, 'കട', 1360, 300, 44, '#ffd23f', 200); ftext(ctx, 'സ്കൂൾ', 1660, 300, 44, '#ffd23f', 200)
    for (cx, col) in ((1360, '#c8884a'), (1660, '#e8d890')):
        rrect(ctx, cx - 70, 340, 140, 110, 10); ctx.set_source_rgba(*hexc(col)); ctx.fill()
        ctx.move_to(cx - 85, 345); ctx.line_to(cx, 300 + 20); ctx.line_to(cx + 85, 345); ctx.close_path(); ctx.set_source_rgba(*hexc('#8a3a22')); ctx.fill()
    ctx.set_dash([18, 12]); ctx.move_to(1440, 400); ctx.line_to(1580, 400); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(6); ctx.stroke(); ctx.set_dash([])
    ftext(ctx, 'ബസ്: 20 മിനിറ്റ്', 1510, 530, 46, '#ffffff', 500)
    if mode == 'explain2':
        segs = [((13, 0), (13, 20), 'ബസ്', '#4a8ad8'), ((13, 20), (14, 10), 'സ്കൂളിൽ', '#2ad06a'), ((14, 10), (14, 30), 'ബസ്', '#4a8ad8')]
        q = prog(lt_, 0.3, 0.4)
        for k, ((h0, m0), (h1, m1), lab, col) in enumerate(segs):
            x0 = 1270 + ((h0*60 + m0) - 780)/90*480; x1 = 1270 + ((h1*60 + m1) - 780)/90*480
            rrect(ctx, x0, 620, x1 - x0 - 4, 70, 10); ctx.set_source_rgba(*hexc(col, q)); ctx.fill()
            ftext(ctx, lab, (x0 + x1)/2, 668, 26, '#ffffff', x1 - x0 - 10, alpha=q)
        ftext(ctx, '1:00', 1270, 740, 30, '#ffffff', 120, alpha=q); ftext(ctx, '2:30', 1750, 740, 30, '#ffffff', 120, alpha=q)
        ftext(ctx, 'കടയിൽ ഇല്ല!', 1510, 800, 46, '#ffd23f', 500, alpha=prog(lt_, 1.2, 0.3))

def slip_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    ctx.save(); ctx.translate(560, 520); ctx.rotate(-0.04); s = back(prog(lt_, 0.1, 0.4)); ctx.scale(s + 0.001, s + 0.001)
    ctx.rectangle(-320, -360, 640, 720); ctx.set_source_rgba(0.98, 0.97, 0.9, 1); ctx.fill_preserve(); outline(ctx, 2, 0.4)
    ftext(ctx, 'സഹകരണ ബാങ്ക്', 0, -270, 46, '#1a3a7a', 560); ftext(ctx, 'മട്ടാഞ്ചേരി', 0, -210, 36, '#1a3a7a', 560)
    ctx.move_to(-280, -170); ctx.line_to(280, -170); ctx.set_source_rgba(0.3, 0.3, 0.5, 0.6); ctx.set_line_width(2); ctx.stroke()
    ftext(ctx, 'നിക്ഷേപം', -150, -90, 38, '#333344', 260); ftext(ctx, '₹25,000', 150, -90, 40, '#000000', 260)
    ftext(ctx, 'സമയം', -150, 10, 38, '#333344', 260); ftext(ctx, '13:40', 150, 10, 48, '#c8302a', 260)
    ftext(ctx, 'ഇബ്രാഹിം ആന്റിക്സ്', 0, 120, 36, '#333344', 560)
    ctx.restore()
    q = prog(lt_, 1.0, 0.4)
    y = 520
    for (h0, m0, h1, m1, lab, col) in ((13, 0, 13, 30, 'ജോസഫ് ഒറ്റയ്ക്ക്', '#e8283a'), (13, 30, 14, 0, 'ബാങ്ക്', '#4a8ad8'), (14, 0, 14, 30, 'കടയിൽ', '#c8884a')):
        x0 = 1050 + ((h0*60 + m0) - 780)/90*760; x1 = 1050 + ((h1*60 + m1) - 780)/90*760
        rrect(ctx, x0, y - 50, x1 - x0 - 6, 100, 12); ctx.set_source_rgba(*hexc(col, q)); ctx.fill()
        ftext(ctx, lab, (x0 + x1)/2, y + 12, 34, '#ffffff', x1 - x0 - 16, alpha=q)
    for lab, mm in (('1:00', 780), ('1:30', 810), ('2:00', 840), ('2:30', 870)):
        ftext(ctx, lab, 1050 + (mm - 780)/90*760, y + 110, 32, '#ffffff', 120, alpha=q)
    ftext(ctx, 'വിവേക് – പിന്നിലെ മുറിയിൽ', 1430, 780, 38, '#ffd23f', 760, alpha=prog(lt_, 2.0, 0.3))
    ftext(ctx, 'റുഖിയ – സ്കൂളിൽ', 1430, 850, 38, '#ffd23f', 760, alpha=prog(lt_, 2.4, 0.3))

def quote_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_red')
    human(ctx, 420, 1040, 0.95, JOSEPH, dict(face=1, expr='neutral', talk=0.5*abs(math.sin(t*8)) if lt_ < 2 else 0), t)
    q = back(prog(lt_, 0.2, 0.4))
    ctx.save(); ctx.translate(1180, 420); ctx.scale(q + 0.001, q + 0.001)
    rrect(ctx, -520, -170, 1040, 340, 40); ctx.set_source_rgba(1, 1, 1, 0.96); ctx.fill()
    ctx.move_to(-520, 60); ctx.line_to(-640, 160); ctx.line_to(-480, 110); ctx.close_path(); ctx.fill()
    ftext(ctx, '"ആ ചില്ല് കണ്ണാടി', 0, -40, 66, '#1a1a2a', 960)
    ftext(ctx, 'ആര് വെച്ചു എന്ന്', 0, 50, 66, '#1a1a2a', 960)
    ftext(ctx, 'എനിക്കറിയില്ല!"', 0, 140, 60, '#1a1a2a', 960)
    p2 = prog(lt_, 1.4, 0.4)
    if p2 > 0:
        ctx.set_source_rgba(*hexc('#e8283a', p2)); ctx.set_line_width(9); ellipse(ctx, -60, -60, 190, 60); ctx.stroke()
    ctx.restore()

def secret_card(ctx, t, lt_):
    bgs.paint(ctx, 'card')
    panel(ctx, 100, 160, 820, 700, '#2a2030', '#ffd23f')
    ftext(ctx, 'ജോലിക്കാരോട് പറഞ്ഞത്', 510, 240, 44, '#ffd23f', 760)
    ctx.save(); ctx.translate(510, 560); ctx.scale(0.9, 0.9)
    rrect(ctx, -200, -170, 400, 300, 8); ctx.set_source_rgba(0.98, 0.97, 0.94, 1); ctx.fill(); ctx.set_source_rgba(*hexc('#c8a040')); ctx.set_line_width(10); ctx.stroke()
    ftext(ctx, '?', 0, 40, 160, '#c8302a')
    ctx.restore()
    ftext(ctx, '"കണ്ണാടി മോഷണം പോയി"', 510, 790, 46, '#ffffff', 760)
    q = prog(lt_, 1.2, 0.4)
    panel(ctx, 1000, 160, 820, 700, '#14301e', '#2ad06a')
    ftext(ctx, 'ചില്ല് കണ്ണാടി – മീനുവിന്റെ ബാഗിൽ', 1410, 240, 40, '#2ad06a', 760, alpha=q)
    if q > 0.05:
        ctx.save(); ctx.translate(1410, 600); ctx.scale(q, q)
        rrect(ctx, -170, -60, 340, 240, 30); ctx.set_source_rgba(*hexc('#d8a12a')); ctx.fill()
        kannadi(ctx, 0, -110, 0.8, lamps=2)
        rrect(ctx, -170, -60, 340, 120, 30); ctx.set_source_rgba(*hexc('#c8901a')); ctx.fill()
        ctx.restore()
    ftext(ctx, 'ഇത് അറിയാവുന്നത്: കള്ളന് മാത്രം!', 960, 980, 58, '#ffd23f', 1700, alpha=prog(lt_, 2.4, 0.4))

def recap_card(ctx, t, lt_, b, hl=None):
    bgs.paint(ctx, 'card')
    tiles = [('വിരലിൽ വിടവ്', 'ചില്ല് കണ്ണാടി'), ('രണ്ട് ഫോട്ടോകൾ', 'ഉച്ചയ്ക്ക് 1:00–2:30'), ('വെളുത്ത തുണി', 'വിവേക് അല്ല'), ('സ്കൂൾ രജിസ്റ്റർ', 'റുഖിയ അല്ല')]
    for i, (a, b2) in enumerate(tiles):
        x = 140 + (i % 2)*840; y = 250 + (i // 2)*400
        q = prog(lt_, 0.1 + i*0.2, 0.3)
        on = hl is None or hl == i
        panel(ctx, x, y, 800, 360, '#24305a' if on else '#1a1a2a', '#ffd23f' if hl == i else '#1e6ae8')
        marker(ctx, x + 60, y + 60, i + 1, None, q)
        if i == 0: finger_lens(ctx, x + 220, y + 200, 120, 40, '', '#ffffff', t, q)
        elif i == 1: kannadi(ctx, x + 220, y + 190, 0.8, lamps=2)
        elif i == 2: palms(ctx, x + 220, y + 200, 0.55, '#1a1612', VIVEK['skin'])
        else:
            rrect(ctx, x + 110, y + 90, 220, 220, 10); ctx.set_source_rgba(0.98, 0.97, 0.92, 1); ctx.fill()
            for k in range(5): ctx.rectangle(x + 130, y + 120 + k*38, 180, 4); ctx.set_source_rgba(0.5, 0.6, 0.8, 0.7); ctx.fill()
        ftext(ctx, a, x + 560, y + 170, 40, '#ffffff' if on else '#888899', 420, alpha=q)
        ftext(ctx, b2, x + 560, y + 250, 46, '#ffd23f' if on else '#777788', 420, alpha=q)

def tiffin_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    glow(ctx, 960, 560, 500, (1, 0.85, 0.5), 0.2)
    tiffin(ctx, 960, 960, 1.4, open_=True, t=t, k_up=sprog(lt_, 0.5, 1.5))
    ftext(ctx, 'ജോസഫിന്റെ ടിഫിൻ പാത്രം', 960, 120, 56, '#ffffff', 1400, alpha=prog(lt_, 0.2, 0.3))
    ftext(ctx, 'യഥാർത്ഥ ആറന്മുള കണ്ണാടി!', 1500, 520, 52, '#ffd23f', 700, alpha=prog(lt_, 1.6, 0.3))

def end_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    kannadi(ctx, 960, 860, 0.8, lamps=1, glow_=0.5)
    human(ctx, 230, 1040, 0.95, ARJUN, dict(face=1, expr='smile', arm_r='wave'), t)
    human(ctx, 1640, 1040, 0.95, MEENU, dict(face=-1, expr='laugh', arm_l='chips', arm_r='eat'), t)
    ftext(ctx, 'നിങ്ങൾ കള്ളനെ കണ്ടുപിടിച്ചോ?', W/2, 300, 70, '#ffffff', 1200, alpha=prog(lt_, 0.1, 0.4))
    ftext(ctx, 'ഉത്തരം കമന്റ് ചെയ്യൂ!', W/2, 410, 58, '#ffd23f', 1200, alpha=prog(lt_, 0.6, 0.4))
    q = prog(lt_, 2.5, 0.4); pp = 1 + 0.05*math.sin(t*6)
    ctx.save(); ctx.translate(W/2, 570); ctx.scale(back(q)*pp + 0.001, back(q)*pp + 0.001)
    rrect(ctx, -330, -70, 660, 140, 70); ctx.set_source_rgba(*hexc('#e62117')); ctx.fill()
    ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(66)
    e = ctx.text_extents('SUBSCRIBE'); ctx.move_to(-e.width/2 - e.x_bearing, 24); ctx.set_source_rgba(1, 1, 1, 1); ctx.show_text('SUBSCRIBE'); ctx.restore()
    ftext(ctx, 'കൂടുതൽ രഹസ്യങ്ങൾക്ക്', W/2, 720, 50, '#ffffff', 1000, alpha=q)

def phone_screen_card(ctx, t, lt_):
    bgs.paint(ctx, 'card')
    ctx.save(); ctx.translate(960, 560); s = back(prog(lt_, 0.1, 0.4)); ctx.scale(s + 0.001, s + 0.001)
    rrect(ctx, -280, -480, 560, 960, 60); ctx.set_source_rgba(0.07, 0.07, 0.09, 1); ctx.fill()
    rrect(ctx, -250, -430, 500, 860, 20); ctx.set_source_rgba(0.97, 0.97, 0.98, 1); ctx.fill()
    ctx.arc(-190, -370, 34, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d8a868')); ctx.fill()
    ftext(ctx, 'ഇബ്രാഹിം ആന്റിക്സ്', 30, -358, 34, '#1a1a2a', 380)
    for k in range(4):
        x = -240 + (k % 2)*245; y = -300 + (k // 2)*250
        rrect(ctx, x, y, 235, 235, 6); ctx.set_source_rgba(*hexc(['#c8884a', '#a86a3a', '#c8884a', '#8a5a2a'][k])); ctx.fill()
        if k in (0, 3): kannadi(ctx, x + 117, y + 110, 0.55)
        else: bgs9.brass_lamp(ctx, x + 117, y + 225, 0.35, 1.0)
    ctx.restore()

# ------------------------------------------------------------------ shots
def sub_index(lt_, dur, n_sub): return min(n_sub - 1, int(lt_/(dur/n_sub)))

def fcam(k, x, z=3.0, floor=F, s=SI, dy=40):
    g = geo(SPEC[k]); return (x, floor + g['hc']*s + dy*(3.0/z), z)

STREET_SHOTS = ('street_eve', 'shop_ext', 'shop_close', 'street_night', 'street_day', 'menon_arrive', 'street_arrive', 'staff_arrive', 'police_away', 'street_end', 'fb_joseph')
SHOP_SHOTS = ('ibrahim_shop', 'ibrahim_cu', 'case_wide', 'kannadi_cu', 'ibrahim_phone', 'joseph_counter', 'joseph_cu', 'rukhiya_clean', 'rukhiya_cu', 'case_lock', 'key_cu',
              'drawer_cu', 'menon_case', 'finger_menon', 'menon_shock', 'ibrahim_shock', 'shop_arrive', 'meenu_shop', 'meenu_cu', 'arjun_finger', 'meenu_wow', 'hide_fake',
              'arjun_cu', 'arjun_cu2', 'case_empty', 'ibrahim_tells', 'staff_shock', 'ibrahim_phone2', 'joseph_cu2', 'case_open', 'lining_cu', 'vivek_look', 'meenu_phone',
              'meenu_think', 'point_wide', 'joseph_shock', 'joseph_slip', 'joseph_confess', 'joseph_down', 'meenu_bag', 'menon_happy', 'meenu_end', 'end_group', 'arjun_laugh',
              'vivek_relief')

def shot(name, b, t, lt_, dur):
    sec = b['sec']; bt = t - b['t0']
    meenu_pose = dict(arm_l='chips', arm_r='eat' if b.get('meenu_eat') else 'down', expr='smile' if b['spk'] == 'M' else 'neutral')
    arjun_pose = dict(arm_l='notebook', arm_r='write' if b['spk'] != 'A' else 'chin', expr='think')
    Y = STREET
    # ----- street
    if name in STREET_SHOTS:
        mode = 'eve'; people = []; fl = False; st = None
        if name in ('street_eve', 'shop_ext'):
            people = [('I', 1460, Y, SE, dict(face=-1, expr='smile', arm_r='hold', hold_prop='rag'))] if name == 'shop_ext' else []
            if name == 'street_eve': st = 'മട്ടാഞ്ചേരി, കൊച്ചി'
        if name in ('shop_close', 'street_night'):
            mode = 'eve' if name == 'shop_close' else 'night'
            p = prog(bt, 0.3, 3.0)
            people = [('I', lerp(1230, 700, p) if name == 'street_night' else 1240, Y, SE, dict(face=-1, walk=0.6 if (0 < p < 1 and name == 'street_night') else 0, arm_r='hold', hold_prop='key'))]
            st = 'രാത്രി 8:00' if name == 'shop_close' else None
        if name in ('street_day', 'menon_arrive'):
            mode = 'day'; p = prog(bt, 0.0, 3.0)
            people = [('K', lerp(300, 1000, p), Y, SE, dict(face=1, walk=0.6 if p < 1 else 0, expr='smile')), ('I', 1260, Y, SE, dict(face=-1, expr='smile', arm_r='wave'))]
            st = 'പിറ്റേന്ന് രാവിലെ 10:00' if name == 'street_day' else None
        if name == 'street_arrive':
            mode = 'day'; p = prog(bt, 0.0, 3.2); wk = 0.6 if p < 1 else 0
            people = [('A', lerp(200, 900, p), Y, SE, dict(face=1, walk=wk)), ('M', lerp(60, 760, p), Y + 4, SE, dict(face=1, walk=wk, arm_l='chips', arm_r='eat')),
                      ('I', 1260, Y, SE, dict(face=-1, expr='sad', arm_r='wave'))]
        if name == 'staff_arrive':
            mode = 'day'; p = prog(bt, 0.0, 3.0); wk = 0.6 if p < 1 else 0
            people = [('J', lerp(1950, 1300, p), Y, SE, dict(face=-1, walk=wk)), ('R', lerp(2100, 1460, p), Y + 4, SE, dict(face=-1, walk=wk)),
                      ('V', lerp(2250, 1620, p), Y, SE, dict(face=-1, walk=wk))]
            st = 'രാവിലെ 10:30'
        if name == 'fb_joseph':
            mode = 'day'; fl = True; p = prog(bt, 0.2, 4.0)
            people = [('J', lerp(1200, 300, p), Y, SE, dict(face=-1, walk=0.6 if p < 1 else 0, arm_r='hold', hold_prop='slip'))]
        if name == 'police_away':
            mode = 'day'; p = prog(bt, 0.4, 4.0)
            people = [('P', lerp(1150, 1800, p), Y, SE, dict(face=1, walk=0.6 if p < 1 else 0)), ('J', lerp(1000, 1650, p), Y, SE, dict(face=1, expr='sad', arm_l='cuffed', arm_r='cuffed', walk=0.6 if p < 1 else 0, tilt=0.12, look=(0, 0.8))),
                      ('A', 700, Y, SE, dict(face=1, arm_l='hip')), ('M', 580, Y + 4, SE, dict(face=1, arm_l='chips', arm_r='eat', expr='smile')), ('I', 840, Y - 6, SE, dict(face=1, expr='neutral'))]
        if name == 'street_end':
            mode = 'eve'
            people = [('K', 1100, Y, SE, dict(face=-1, expr='laugh', arm_r='hold', hold_prop='kannadi')), ('I', 1250, Y, SE, dict(face=-1, expr='smile')),
                      ('A', 900, Y, SE, dict(face=1, expr='smile', arm_l='hip')), ('M', 760, Y + 4, SE, dict(face=1, expr='laugh', arm_l='chips', arm_r='eat'))]
        def d(ctx):
            street_world(ctx, t, b, mode, people)
            if fl: sepia(ctx); stamp(ctx, 'ജോസഫ് പറഞ്ഞത്')
            if st: stamp(ctx, st)
        pos = {p[0]: p[1] for p in people}
        def fc(k, z=3.0): return fcam(k, pos.get(k, 960), z, Y + (4 if k == 'M' else 0), SE)
        cams = {'street_eve': [(960, 540, 1.0), (1100, 520, 1.25)], 'shop_ext': [(1230, 560, 1.6), fc('I', 3.6)], 'shop_close': [(1230, 640, 1.5)],
                'street_night': [(960, 540, 1.0), (800, 640, 1.3)], 'street_day': [(960, 540, 1.0), (1000, 640, 1.3)], 'menon_arrive': [(1100, 680, 1.5), fc('K', 3.4)],
                'street_arrive': [(800, 680, 1.3)], 'staff_arrive': [(1350, 680, 1.4)], 'fb_joseph': [(800, 640, 1.2)], 'police_away': [(1100, 680, 1.3)],
                'street_end': [(1000, 680, 1.5), fc('K', 3.4)]}[name]
        return d, cams
    # ----- shop interior
    if name in SHOP_SHOTS:
        mode = 'day'; state = 'empty'; lid = 0.0; prints = False; drawer = False; fl = False; st = None; behind = []
        A_ = ('A', 820, F, SI, dict(arjun_pose, face=1)); M_ = ('M', 600, F + 6, SI, dict(meenu_pose, face=1)); I_ = ('I', 1580, F, SI, dict(face=-1, expr='sad'))
        K_ = ('K', 1720, F, SI, dict(face=-1, expr='neutral'))
        people = [A_, M_, I_]
        yesterday = name in ('ibrahim_shop', 'ibrahim_cu', 'case_wide', 'kannadi_cu', 'ibrahim_phone', 'joseph_counter', 'joseph_cu', 'rukhiya_clean', 'rukhiya_cu', 'case_lock', 'key_cu', 'drawer_cu')
        if yesterday:
            state = 'real'; people = [('I', 1560, F, SI, dict(face=-1, expr='smile'))]
            if name == 'ibrahim_phone': people = [('I', 1560, F, SI, dict(face=-1, expr='smile', arm_r='hold', hold_prop='phone'))]
            if name in ('joseph_counter', 'joseph_cu'):
                behind = [('J', 400, F - 60, SI, dict(face=1, expr='smile', arm_r='give', give_prop=None))]
                people = [('Y', 760, F, 0.5, dict(face=-1, expr='smile'))] if False else []
            if name in ('rukhiya_clean', 'rukhiya_cu'):
                people = [('R', 980, F, SI, dict(face=1, expr='neutral', arm_r='mop'))]
            if name in ('case_lock', 'key_cu'):
                people = [('I', 1560, F, SI, dict(face=-1, expr='neutral', arm_r='hold' if name == 'key_cu' else 'point', hold_prop='key'))]
            if name == 'drawer_cu':
                drawer = True; behind = [('I', 420, F - 60, SI, dict(face=1, expr='neutral', arm_r='point'))]; people = []
        if name in ('menon_case', 'finger_menon', 'menon_shock', 'ibrahim_shock'):
            state = 'fake'; lid = 1.0 if name != 'menon_case' or bt > 2.0 else prog(bt, 0.5, 1.5)
            people = [('K', 1520, F, SI, dict(face=-1, expr='shock' if name == 'menon_shock' else 'neutral', arm_r='point' if name == 'finger_menon' else ('up' if name == 'menon_shock' else 'down'))),
                      ('I', 1000, F, SI, dict(face=1, expr='shock' if name in ('menon_shock', 'ibrahim_shock') else 'smile', arm_r='up' if name == 'ibrahim_shock' else 'down', arm_l='up' if name == 'ibrahim_shock' else 'down'))]
        if name in ('shop_arrive', 'meenu_shop', 'meenu_cu', 'arjun_finger', 'meenu_wow', 'hide_fake', 'arjun_cu', 'arjun_cu2', 'meenu_bag'):
            state = 'fake' if name not in ('hide_fake', 'arjun_cu', 'arjun_cu2', 'meenu_bag') or (name == 'hide_fake' and bt < 1.5) else 'empty'
            if sec in ('sus', 'c3', 'c4', 'who', 'rev'): state = 'empty'
            lid = 1.0
            people = [('A', 960, F, SI, dict(arjun_pose, face=1)), ('M', 760, F + 6, SI, dict(meenu_pose, face=1)), ('I', 1580, F, SI, dict(face=-1, expr='sad')), K_]
            if name == 'shop_arrive':
                p = prog(bt, 0.2, 2.5)
                people[0] = ('A', lerp(-100, 960, p), F, SI, dict(face=1, walk=0.6 if p < 1 else 0)); people[1] = ('M', lerp(-260, 760, p), F + 6, SI, dict(face=1, walk=0.6 if p < 1 else 0, arm_l='chips', arm_r='eat'))
            if name == 'meenu_shop': people[1] = ('M', 600, F + 6, SI, dict(meenu_pose, face=1, expr='laugh', look=(-0.5, -0.4)))
            if name == 'arjun_finger': people[0] = ('A', 1000, F, SI, dict(face=1, arm_r='point', arm_l='hip', expr='think'))
            if name == 'hide_fake':
                people[0] = ('A', 1000, F, SI, dict(face=-1, arm_l='give', give_prop='kannadi' if bt < 1.5 else None, expr='neutral'))
                people[1] = ('M', 760, F + 6, SI, dict(face=1, arm_l='hold', hold_prop='bag9', expr='shock'))
            if name == 'meenu_bag': people[1] = ('M', 760, F + 6, SI, dict(face=1, arm_l='hold', hold_prop='bag9', expr='smug'))
        if name in ('case_empty', 'ibrahim_tells', 'staff_shock'):
            state = 'empty'
            people = [('I', 1580, F, SI, dict(face=-1, expr='sad', arm_r='point' if name == 'ibrahim_tells' else 'down')),
                      ('J', 620, F, SI, dict(face=1, expr='shock' if name == 'staff_shock' else 'neutral')), ('R', 820, F + 4, SI, dict(face=1, expr='shock' if name == 'staff_shock' else 'neutral')),
                      ('V', 420, F, SI, dict(face=1, expr='shock' if name == 'staff_shock' else 'neutral')), ('A', 1820, F, SI, dict(face=-1, arm_l='hip', expr='think'))]
            if name == 'case_empty': people = [p_ for p_ in people if p_[0] in ('I', 'A')]
        if name in ('ibrahim_phone2',):
            state = 'empty'; people = [('I', 1560, F, SI, dict(face=-1, expr='neutral', arm_r='hold', hold_prop='phone')), A_, M_]
        if name in ('joseph_cu2',):
            state = 'empty'; people = [('J', 900, F, SI, dict(face=-1, expr='smug', arm_l='hip')), ('A', 640, F, SI, dict(face=1, arm_l='notebook', arm_r='write', expr='think'))]
        if name in ('case_open', 'lining_cu'):
            state = 'empty'; lid = 1.0
            people = [('A', 900, F, SI, dict(face=1, arm_r='point', arm_l='hip', expr='think')), ('M', 680, F + 6, SI, dict(meenu_pose, face=1))]
        if name in ('vivek_look', 'vivek_relief'):
            state = 'empty'
            people = [('A', 760, F, SI, dict(face=1, arm_l='hip', arm_r='chin', expr='think')), ('V', 1000, F, SI, dict(face=-1, expr='smile' if name == 'vivek_relief' else 'scared', arm_r='give', give_prop=None, arm_l='up' if name == 'vivek_relief' else 'down')),
                      ('M', 540, F + 6, SI, dict(meenu_pose, face=1, expr='laugh' if name == 'vivek_relief' else 'neutral'))]
        if name in ('meenu_phone', 'meenu_think'):
            state = 'empty'
            people = [('M', 760, F + 6, SI, dict(face=1, arm_r='hold' if name == 'meenu_phone' else 'chin', hold_prop='phone', arm_l='chips', expr='think' if name == 'meenu_think' else 'smile')), ('A', 980, F, SI, dict(face=-1, arm_l='hip', expr='neutral'))]
        if name in ('point_wide', 'joseph_shock', 'joseph_slip', 'joseph_confess', 'joseph_down'):
            state = 'empty'
            people = [('A', 600, F, SI, dict(face=1, arm_l='hip', arm_r='point' if name in ('point_wide', 'joseph_shock') else 'chin', expr='smug' if name == 'point_wide' else 'think')),
                      ('M', 400, F + 6, SI, dict(meenu_pose, face=1, expr='shock' if name == 'point_wide' else 'neutral')),
                      ('J', 900, F, SI, dict(face=-1, expr='shock' if name in ('point_wide', 'joseph_shock', 'joseph_slip') else 'sad', arm_r='give' if name == 'joseph_slip' else 'down', give_prop='slip',
                                             **({'tilt': 0.15, 'look': (0, 0.9)} if name in ('joseph_down', 'joseph_confess') else {}))),
                      ('V', 1180, F, SI, dict(face=-1, expr='angry')), ('R', 1340, F + 4, SI, dict(face=-1, expr='shock')), ('I', 1560, F, SI, dict(face=-1, expr='angry')), K_]
        if name in ('menon_happy', 'meenu_end', 'end_group', 'arjun_laugh'):
            state = 'real'; mode = 'eve'
            people = [('A', 820, F, SI, dict(face=1, expr='laugh' if name == 'arjun_laugh' else 'smile', arm_l='hip', arm_r='wave' if name == 'arjun_laugh' else 'down')),
                      ('M', 600, F + 6, SI, dict(face=1, expr='laugh', arm_l='chips', arm_r='eat' if name != 'meenu_end' else 'up')),
                      ('I', 1580, F, SI, dict(face=-1, expr='laugh')), ('K', 1740, F, SI, dict(face=-1, expr='smile', arm_r='wave' if name == 'menon_happy' else 'down')),
                      ('V', 380, F, SI, dict(face=1, expr='smile')), ('R', 220, F + 4, SI, dict(face=1, expr='smile'))]
        def d(ctx):
            shop_world(ctx, t, b, mode, people, behind, state, lid, prints, drawer)
            if yesterday: stamp(ctx, 'ഇന്നലെ')
            if name == 'kannadi_cu': marker(ctx, MIR[0] - 90, MIR[1] - 150, 1, 'ആറന്മുള കണ്ണാടി', prog(lt_, 0.4, 0.3), -1)
            if name == 'case_lock': marker(ctx, CASE[0] + CASE[2]/2 + 30, CASE[1] + CASE[3] - 20, 1, 'പൂട്ട്', prog(lt_, 0.4, 0.3))
            if name == 'drawer_cu': marker(ctx, DRAWER[0] - 40, DRAWER[1] + 30, 1, 'താക്കോൽ ഇവിടെ', prog(lt_, 0.4, 0.3), -1)
            if name == 'case_empty': marker(ctx, MIR[0] + 120, MIR[1] - 60, 1, 'കാലി!', prog(lt_, 0.4, 0.3))
            if name == 'lining_cu': marker(ctx, CASE[0] + 60, CASE[1] + CASE[3] - 60, 1, 'തൂവെള്ള', prog(lt_, 0.4, 0.3), -1)
            if name == 'meenu_bag': marker(ctx, 760 + 140, F - 300, 1, 'ചില്ല് കണ്ണാടി', prog(lt_, 0.4, 0.3))
        pos = {p[0]: p[1] for p in people + behind}
        def fc(k, z=3.0):
            fl_ = F - 60 if any(p_[0] == k for p_ in behind) else F + (6 if k == 'M' else 0)
            return fcam(k, pos.get(k, 960), z, fl_, SI)
        cams = {'ibrahim_shop': [(960, 540, 1.0), (1200, 600, 1.3)], 'ibrahim_cu': [fc('I', 2.6)], 'case_wide': [(1270, 560, 1.6), (1270, 560, 1.9)], 'kannadi_cu': [(MIR[0], MIR[1] - 30, 4.2)],
                'ibrahim_phone': [(1400, 600, 1.6), fc('I', 2.6)], 'joseph_counter': [(560, 600, 1.5)], 'joseph_cu': [fc('J', 2.6)], 'rukhiya_clean': [(980, 600, 1.4)], 'rukhiya_cu': [fc('R', 2.6)],
                'case_lock': [(1300, 640, 2.0)], 'key_cu': [fc('I', 2.6)], 'drawer_cu': [(DRAWER[0] + 100, DRAWER[1] + 20, 3.0), (480, 600, 1.6)],
                'menon_case': [(1270, 600, 1.4)], 'finger_menon': [(MIR[0] + 60, MIR[1] - 60, 3.0)], 'menon_shock': [fc('K', 2.4), fc('K', 3.0)], 'ibrahim_shock': [fc('I', 2.4)],
                'shop_arrive': [(960, 560, 1.1)], 'meenu_shop': [(960, 540, 1.0), fc('M', 2.6)], 'meenu_cu': [fc('M'), fc('M', 2.3)], 'arjun_finger': [(1180, 600, 1.8), (MIR[0], MIR[1] - 40, 3.4)],
                'meenu_wow': [fc('M', 2.6)], 'hide_fake': [(880, 620, 1.7)], 'arjun_cu': [fc('A'), fc('A', 2.3)], 'arjun_cu2': [fc('A', 2.6)], 'meenu_bag': [(880, 640, 1.8)],
                'case_empty': [(1270, 560, 1.6)], 'ibrahim_tells': [(1100, 600, 1.15), fc('I', 2.5)], 'staff_shock': [(640, 620, 1.6), fc('J', 2.6)], 'ibrahim_phone2': [(1300, 600, 1.4), fc('I', 2.6)],
                'joseph_cu2': [fc('J', 2.6), fc('J', 3.2)], 'case_open': [(1150, 600, 1.5)], 'lining_cu': [(1270, 600, 3.0)], 'vivek_look': [(880, 620, 1.6), fc('V', 2.6)], 'vivek_relief': [fc('V', 2.4)],
                'meenu_phone': [(860, 620, 1.7), fc('M', 2.6)], 'meenu_think': [fc('M', 2.6)], 'point_wide': [(1000, 600, 1.05), (800, 620, 1.5)], 'joseph_shock': [fc('J'), fc('J', 2.3)],
                'joseph_slip': [fc('J', 2.4)], 'joseph_confess': [fc('J', 2.6), (900, 620, 1.4)], 'joseph_down': [fc('J', 2.4)], 'menon_happy': [fc('K', 2.4), (1300, 600, 1.3)],
                'meenu_end': [fc('M', 2.4), (900, 600, 1.2)], 'end_group': [(960, 560, 1.0)], 'arjun_laugh': [fc('A', 2.4)]}[name]
        return d, cams
    # ----- back room / school
    if name in ('back_wide', 'vivek_cu', 'fb_vivek'):
        people = [('V', 760, F, SI, dict(face=1, expr='smile' if name != 'fb_vivek' else 'neutral', arm_r='hold', hold_prop='polrag', arm_l='down'))]
        shine = 0.4 + 0.6*clamp(bt/6) if name == 'fb_vivek' else 0.5
        def d(ctx):
            back_world(ctx, t, b, people, shine)
            if name == 'fb_vivek': sepia(ctx); stamp(ctx, 'വിവേക് പറഞ്ഞത്')
        cams = {'back_wide': [(960, 540, 1.0), (900, 600, 1.3)], 'vivek_cu': [fcam('V', 760, 2.6)], 'fb_vivek': [(880, 600, 1.4)]}[name]
        return d, cams
    if name in ('school_ext', 'fb_rukhiya'):
        p = prog(bt, 0.3, 3.5)
        people = [] if name == 'school_ext' else [('R', lerp(1000, 400, p), 1000, 0.5, dict(face=-1, walk=0.6 if p < 1 else 0, expr='smile')), ('Y', lerp(1100, 500, p), 1004, 0.5, dict(face=-1, walk=0.6 if p < 1 else 0, expr='smile'))]
        def d(ctx):
            school_world(ctx, t, b, people)
            if name == 'fb_rukhiya': sepia(ctx); stamp(ctx, 'റുഖിയ പറഞ്ഞത്')
        cams = {'school_ext': [(960, 540, 1.0), (1500, 700, 2.0)], 'fb_rukhiya': [(800, 640, 1.3)]}[name]
        return d, cams
    # ----- line-up
    if name.startswith('lineup'):
        foc = {'lineup_V': 'V', 'lineup_R': 'R', 'lineup_J': 'J'}.get(name)
        po = {'V': dict(expr='neutral', arm_l='hip'), 'R': dict(expr='sad'), 'J': dict(expr='smile', arm_l='hip')}
        def d(ctx): lineup_world(ctx, t, b, focus=foc, poses=po)
        cams = {'lineup_wide': [(960, 560, 1.0)], 'lineup_pan': [(600, 600, 1.6), (1300, 600, 1.6)],
                'lineup_V': [lineup_head_cam('V', 2.4), lineup_head_cam('V', 1.6)], 'lineup_R': [lineup_head_cam('R', 2.4), lineup_head_cam('R', 1.6)],
                'lineup_J': [lineup_head_cam('J', 2.4), lineup_head_cam('J', 1.6)]}[name]
        return d, cams
    cards = {
        'title': lambda ctx: title_card(ctx, t, lt_), 'kannadi_card': lambda ctx: kannadi_card(ctx, t, lt_),
        'finger_two': lambda ctx: finger_card(ctx, t, lt_, 'two'), 'q_finger': lambda ctx: finger_card(ctx, t, lt_, 'q'),
        'finger_explain': lambda ctx: finger_card(ctx, t, lt_, 'explain'), 'finger_explain2': lambda ctx: finger_card(ctx, t, lt_, 'explain2'),
        'swap_card': lambda ctx: swap_card(ctx, t, lt_), 'phone_cu': lambda ctx: phone_screen_card(ctx, t, lt_),
        'photos_card': lambda ctx: photos_card(ctx, t, lt_, 'show'), 'q_photos': lambda ctx: photos_card(ctx, t, lt_, 'q'),
        'photos_explain': lambda ctx: photos_card(ctx, t, lt_, 'explain'), 'photos_explain2': lambda ctx: photos_card(ctx, t, lt_, 'explain2'),
        'timeline_card': lambda ctx: timeline_card(ctx, t, lt_, 'one'), 'timeline_card2': lambda ctx: timeline_card(ctx, t, lt_, 'two'),
        'three_card': lambda ctx: who_card(ctx, t, lt_, b, ['V', 'R', 'J'], title='താക്കോൽ എവിടെയെന്ന് അറിയാവുന്നവർ: 3 പേർ', eyes=True),
        'know_card': lambda ctx: who_card(ctx, t, lt_, b, ['V', 'R', 'J'], crossed={'V': 1.0, 'R': prog(lt_, 0.5, 0.35)}, qmark=('J',), title='ബാക്കി: ഒരാൾ'),
        'hands_card': lambda ctx: lining_card(ctx, t, lt_, 'q'), 'q_lining': lambda ctx: lining_card(ctx, t, lt_, 'q'),
        'lining_explain': lambda ctx: lining_card(ctx, t, lt_, 'explain'), 'lining_explain2': lambda ctx: lining_card(ctx, t, lt_, 'explain2'),
        'register_card': lambda ctx: register_card(ctx, t, lt_, 'show'), 'q_register': lambda ctx: register_card(ctx, t, lt_, 'q'),
        'register_explain': lambda ctx: register_card(ctx, t, lt_, 'explain'), 'register_explain2': lambda ctx: register_card(ctx, t, lt_, 'explain2'),
        'recap': lambda ctx: recap_card(ctx, t, lt_, b), 'recap_1': lambda ctx: recap_card(ctx, t, lt_, b, 1), 'recap_2': lambda ctx: quote_card(ctx, t, lt_),
        'slip_card': lambda ctx: slip_card(ctx, t, lt_), 'secret_card': lambda ctx: secret_card(ctx, t, lt_),
        'tiffin_reveal': lambda ctx: tiffin_card(ctx, t, lt_), 'end_card': lambda ctx: end_card(ctx, t, lt_),
    }
    return cards[name], None
