
# ================================================================== episode 6 cast / props / worlds / cards
def ftext(ctx, s, x, y, size, col='#ffffff', maxw=1700, alpha=1.0, stroke=None, sw=None):
    while size > 14 and text_w(ctx, s, size) > maxw: size *= 0.93
    return text(ctx, s, x, y, size, col, alpha=alpha, stroke=stroke, sw=sw)

JOY = dict(name='JOY', h=0.95, sex='m', skin='#c08a60', hair='#8a8580', hairstyle='combed_grey', stache='thick_grey', beard=None,
           top='work', top_col='#7aa8d8', shirt='#7aa8d8', bottom='mundu', bot_col='#f4f1e8', border='#c8a23a', shoe='chappal_blue',
           hat=None, glasses=None, build=1.12)
SHAJI = dict(name='SHAJI', h=0.98, sex='m', skin='#a86e46', hair='#15110e', hairstyle='short', stache='neat', beard=None,
             top='work', top_col='#fbfbf6', shirt='#fbfbf6', bottom='trousers', bot_col='#3a3a42', shoe='leather_black',
             hat=None, glasses=None, build=1.05, chef=True)
RESHMA = dict(name='RESHMA', h=0.85, sex='f', skin='#c08458', hair='#120e0c', hairstyle='bun', stache=None, beard=None,
              top='kurta', top_col='#8a2a6a', shirt='#ffffff', bottom='churidar', bot_col='#f0d8e8', shoe='flat_sandal',
              hat=None, glasses=None, build=0.92, dupatta='#f2c84a')
NITHIN = dict(name='NITHIN', h=0.95, sex='m', skin='#b07a50', hair='#15110e', hairstyle='curly', stache=None, beard=None,
              top='work', top_col='#e8402a', shirt='#e8402a', bottom='trousers', bot_col='#2a3a5a', shoe='leather_black',
              hat=None, glasses=None, build=0.95)
VARGHESE = dict(name='VARGHESE', h=0.93, sex='m', skin='#b5784e', hair='#9a9590', hairstyle='receding', stache='thick_grey', beard=None,
                top='work', top_col='#3a7a5a', shirt='#3a7a5a', bottom='mundu', bot_col='#f4f1e8', border='#2a5a3a', shoe='chappal_blue',
                hat=None, glasses=None, build=1.1)
SPEC.update({'A': ARJUN, 'M': MEENU, 'J': JOY, 'S': SHAJI, 'R': RESHMA, 'D': NITHIN, 'V': VARGHESE, 'P': POLICE})
SE = 0.34   # exterior people scale

_orig_prop = chars.draw_prop
def my_prop(ctx, prop, x, y, hh, f, side, t):
    if prop == 'cashwad': money(ctx, x, y, hh/100, 3)
    elif prop == 'bag':      # cake box with red ribbon
        rrect(ctx, x - hh*0.35, y - hh*0.1, hh*0.7, hh*0.45, hh*0.04); ctx.set_source_rgba(*hexc('#fff2e0')); ctx.fill_preserve(); outline(ctx, 1.5, 0.4)
        ctx.rectangle(x - hh*0.05, y - hh*0.1, hh*0.1, hh*0.45); ctx.set_source_rgba(*hexc('#c8202a')); ctx.fill()
    elif prop == 'phone':
        ctx.save(); ctx.translate(x, y - hh*0.15); ctx.rotate(0.1*f)
        rrect(ctx, -hh*0.16, -hh*0.3, hh*0.32, hh*0.6, hh*0.05); ctx.set_source_rgba(*hexc('#1a1a22')); ctx.fill()
        rrect(ctx, -hh*0.13, -hh*0.26, hh*0.26, hh*0.5, hh*0.03); ctx.set_source_rgba(0.5, 0.7, 1, 0.9); ctx.fill(); ctx.restore()
    else: _orig_prop(ctx, prop, x, y, hh, f, side, t)
chars.draw_prop = my_prop

_orig_head = chars.head
def my_head(ctx, spec, g, pose, t):
    _orig_head(ctx, spec, g, pose, t)
    if spec.get('chef'):
        rx, ry, hc = g['rx'], g['ry'], g['hc']
        ctx.rectangle(-rx*0.95, hc - ry*1.05, rx*1.9, ry*0.32); ctx.set_source_rgba(0.97, 0.97, 0.95, 1); ctx.fill_preserve(); outline(ctx, 1.5, 0.3)
        for dx in (-0.55, 0, 0.55):
            ctx.arc(rx*dx, hc - ry*1.35, rx*0.48, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        for dx in (-0.55, 0, 0.55):
            ctx.arc(rx*dx, hc - ry*1.35, rx*0.48, math.pi*0.1, math.pi*0.9); ctx.set_source_rgba(0.8, 0.8, 0.82, 0.6); ctx.set_line_width(rx*0.05); ctx.stroke()
chars.head = my_head

def money(ctx, x, y, s=1.0, n=3, flour=0.0):
    for k in range(n):
        ctx.save(); ctx.translate(x + k*6*s, y - k*14*s)
        rrect(ctx, -60*s, -14*s, 120*s, 28*s, 3*s); ctx.set_source(lin(ctx, 0, -14*s, 0, 14*s, [(0, '#a888d8'), (1, '#6a4aa8')])); ctx.fill_preserve(); outline(ctx, max(1, 1.5*s), 0.5)
        ctx.rectangle(-12*s, -15*s, 24*s, 30*s); ctx.set_source_rgba(0.95, 0.9, 0.7, 1); ctx.fill()
        if flour: rrect(ctx, -60*s, -14*s, 120*s, 28*s, 3*s); ctx.set_source_rgba(1, 1, 0.97, 0.45*flour); ctx.fill()
        ctx.restore()

def cashbox(ctx, x, y, s=1.0, opened=False, cash=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, 0.2); ctx.arc(0, 0, 130, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    rrect(ctx, -120, -110, 240, 110, 10); ctx.set_source(lin(ctx, -120, 0, 120, 0, [(0, '#5a6a78'), (0.4, '#a8b4c0'), (1, '#4a5a68')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.5)
    if opened:
        ctx.move_to(-120, -110); ctx.line_to(-110, -200); ctx.line_to(130, -200); ctx.line_to(120, -110); ctx.close_path()
        ctx.set_source(lin(ctx, 0, -200, 0, -110, [(0, '#8a96a2'), (1, '#5a6672')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
        if cash: money(ctx, -30, -110, 0.9, 4)
    else:
        rrect(ctx, -120, -130, 240, 30, 8); ctx.set_source(lin(ctx, 0, -130, 0, -100, [(0, '#c0cad4'), (1, '#7a8692')])); ctx.fill()
    rrect(ctx, -22, -80, 44, 40, 6); ctx.set_source_rgba(*hexc('#d8b040')); ctx.fill()
    ctx.arc(0, -64, 6, 0, 2*math.pi); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.fill()
    ctx.restore()

def umbrella(ctx, x, y, s=1.0, t=0.0, wet=True, col='#d8487a'):
    """closed folding umbrella, hanging, tip at (x, y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(-26, -150); ctx.line_to(26, -150); ctx.close_path(); ctx.set_source(lin(ctx, -26, 0, 26, 0, [(0, dk(col, 0.2)), (0.5, lt(col, 0.15)), (1, dk(col, 0.3))])); ctx.fill()
    ctx.rectangle(-4, -200, 8, 50); ctx.set_source_rgba(*hexc('#3a2a20')); ctx.fill()
    ctx.arc(10, -200, 14, math.pi, 2*math.pi); ctx.set_line_width(7); ctx.stroke()
    if wet:
        for k in range(3):
            dy = ((t*1.3 + k*0.33) % 1)*70
            ellipse(ctx, 0, 10 + dy, 5, 7); ctx.set_source_rgba(0.6, 0.85, 1, 1 - dy/70); ctx.fill()
    ctx.restore()

def drop(ctx, x, y, r, a=1.0):
    ellipse(ctx, x, y, r*1.6, r*0.7); ctx.set_source_rgba(0.55, 0.75, 0.95, 0.55*a); ctx.fill()
    ellipse(ctx, x - r*0.4, y - r*0.2, r*0.5, r*0.2); ctx.set_source_rgba(1, 1, 1, 0.8*a); ctx.fill()

TRAIL = [(300 + k*34, FLOOR + 40 - k*1.2) for k in range(13)] + [(742 + k*40, FLOOR + 22 + 0.4*k) for k in range(25)]
def drops(ctx, p=1.0, a=1.0, glow_=False):
    n = int(len(TRAIL)*clamp(p))
    for k, (x, y) in enumerate(TRAIL[:n]):
        if glow_: glow(ctx, x, y, 40, (0.5, 0.8, 1), 0.25)
        drop(ctx, x, y + (6 if k % 2 else -4), 9, a)

def oven_panel(ctx, mode='run', t=0.0, x=None, y=None, s=1.0, mins=None):
    """display panel of the big oven: run (counting), stop (35:00 red), off (dark)"""
    ox, oy, ow, oh = OVEN
    x = ox + 30 if x is None else x; y = oy + 30 if y is None else y
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, 0, 0, ow - 60, 100, 10); ctx.set_source_rgba(*hexc('#0a0e12')); ctx.fill()
    if mode != 'off':
        lab = '35:00' if mode == 'stop' else (mins or '60:00')
        col = '#ff3a2a' if mode == 'stop' else '#3aff7a'
        if True:
            glow(ctx, (ow - 60)/2, 50, 120, hexc(col)[:3], 0.25)
            text(ctx, lab, (ow - 60)/2, 74, 64, col)
    ctx.restore()

def phone_app(ctx, x, y, s=1.0, hl=False, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -190, -360, 380, 720, 40); ctx.set_source_rgba(*hexc('#14141a')); ctx.fill()
    rrect(ctx, -172, -330, 344, 660, 26); ctx.set_source(lin(ctx, 0, -330, 0, 330, [(0, '#f8f8fc'), (1, '#e4e8f0')])); ctx.fill()
    rrect(ctx, -172, -330, 344, 90, 26); ctx.set_source_rgba(*hexc('#e8402a')); ctx.fill()
    ftext(ctx, 'ഡെലിവറികൾ', 0, -272, 40, '#ffffff', 300)
    rows = [('9:05', 'പൂങ്കുന്നം'), ('9:25', 'ഒല്ലൂർ'), ('9:45', 'കുരിയച്ചിറ'), ('9:58', 'ഒല്ലൂർ')]
    for i, (tm, pl) in enumerate(rows[:3]):
        yy = -170 + i*150
        on = hl and i == 1
        rrect(ctx, -156, yy - 60, 312, 126, 16); ctx.set_source_rgba(*hexc('#fff4c8' if on else '#ffffff')); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc('#e8402a' if on else '#c8ccd8')); ctx.set_line_width(5 if on else 2); ctx.stroke()
        text(ctx, tm, -80, yy - 2, 48, '#1a1a22')
        ftext(ctx, pl, 60, yy - 4, 34, '#3a3a48', 150)
        ctx.arc(-120, yy + 36, 14, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2ad06a')); ctx.fill()
        ctx.move_to(-127, yy + 36); ctx.line_to(-121, yy + 42); ctx.line_to(-112, yy + 30); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(4); ctx.stroke()
        ctx.move_to(-40, yy + 40)
        for k in range(8): ctx.line_to(-40 + k*20, yy + 40 + (8 if k % 2 else -8))
        ctx.set_source_rgba(0.2, 0.3, 0.7, 0.8); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()

def ticket(ctx, x, y, s=1.0, rot=0.0, hl=False, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-150, -230)
    for k in range(16): ctx.line_to(-150 + k*20 + 10, -238 if k % 2 == 0 else -230)
    ctx.line_to(150, -230); ctx.line_to(150, 230)
    for k in range(16): ctx.line_to(150 - k*20 - 10, 238 if k % 2 == 0 else 230)
    ctx.line_to(-150, 230); ctx.close_path()
    ctx.set_source(lin(ctx, 0, -230, 0, 230, [(0, '#fdfcf4'), (1, '#ece8d8')])); ctx.fill_preserve(); outline(ctx, 2, 0.35)
    ftext(ctx, 'സെന്റ് മേരീസ് ബസ്', 0, -180, 32, '#2a2a40', 270)
    ctx.rectangle(-130, -160, 260, 2); ctx.set_source_rgba(0.3, 0.3, 0.3, 0.6); ctx.fill()
    ftext(ctx, 'ജോയ് ബേക്കറി ജം.', 0, -110, 32, '#2a2a40', 270)
    text(ctx, '–', 0, -72, 30, '#2a2a40')
    ftext(ctx, 'കൂർക്കഞ്ചേരി', 0, -30, 32, '#2a2a40', 270)
    text(ctx, '07-12-2026', 0, 30, 32, '#2a2a40')
    if hl:
        glow(ctx, 0, 90, 150, (1, 0.3, 0.2), 0.25)
    text(ctx, '21:40', 0, 118, 76, '#c81e1e' if hl else '#2a2a40')
    if hl:
        ctx.set_source_rgba(*hexc('#e8283a')); ctx.set_line_width(6); ellipse(ctx, 0, 92, 120, 52); ctx.stroke()
    text(ctx, '₹ 13', 0, 190, 34, '#2a2a40')
    ctx.restore()

def scooter(ctx, x, y, s=1.0, face=1, t=0.0, boxes=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*face, s)
    ctx.save(); ctx.scale(1, 0.15); ctx.arc(0, 0, 230, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    for wx in (-150, 150):
        ctx.arc(wx, -60, 60, 0, 2*math.pi); ctx.set_source_rgba(0.08, 0.08, 0.1, 1); ctx.fill()
        ctx.arc(wx, -60, 28, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#a8a8b0')); ctx.fill()
    ctx.move_to(-200, -90); ctx.curve_to(-200, -200, -40, -200, 0, -150); ctx.line_to(90, -150); ctx.line_to(150, -300); ctx.line_to(190, -300)
    ctx.line_to(150, -110); ctx.curve_to(100, -70, -150, -70, -200, -90); ctx.close_path()
    ctx.set_source(lin(ctx, 0, -300, 0, -70, [(0, '#5ab0e8'), (1, '#1a5a98')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.5)
    rrect(ctx, -190, -230, 170, 40, 16); ctx.set_source_rgba(*hexc('#1a1a22')); ctx.fill()
    ctx.move_to(150, -300); ctx.line_to(120, -350); ctx.set_source_rgba(0.15, 0.15, 0.18, 1); ctx.set_line_width(10); ctx.stroke()
    ellipse(ctx, 190, -260, 14, 20); ctx.set_source_rgba(1, 0.95, 0.7, 1); ctx.fill(); glow(ctx, 230, -250, 160, (1, 0.95, 0.7), 0.3)
    if boxes:
        for k in range(3):
            rrect(ctx, -230 + k*6, -330 - k*58, 150, 58, 4); ctx.set_source(lin(ctx, 0, -330 - k*58, 0, -272 - k*58, [(0, '#fff2e0'), (1, '#e8c8a0')])); ctx.fill_preserve(); outline(ctx, 1.5, 0.4)
            ctx.rectangle(-230 + k*6 + 68, -330 - k*58, 14, 58); ctx.set_source_rgba(*hexc('#c8202a')); ctx.fill()
    ctx.restore()

def flour_bin(ctx, x, y, s=1.0, cash=0.0, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, 0.2); ctx.arc(0, 0, 150, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    rrect(ctx, -120, -300, 240, 300, 26); ctx.set_source(lin(ctx, -120, 0, 120, 0, [(0, '#1a4a98'), (0.45, '#5a9ae8'), (1, '#143a78')])); ctx.fill()
    for yy in (-240, -80): ctx.rectangle(-120, yy, 240, 14); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.fill()
    ellipse(ctx, 0, -300, 120, 26); ctx.set_source_rgba(*hexc('#f8f4ea')); ctx.fill()
    if cash > 0:
        for k in range(4):
            money(ctx, -70 + k*44, -300 - 60*cash + (k % 2)*16, 0.75, 2, flour=1.0)
        rnd = random.Random(3)
        for k in range(30):
            ctx.arc(rnd.uniform(-140, 140), -300 - rnd.uniform(0, 160)*cash, rnd.uniform(3, 9), 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.5*cash); ctx.fill()
    text(ctx, 'മൈദ', 0, -140, 44, '#ffffff')
    ctx.restore()

def stamp(ctx, lab, x=1740, y=90):
    w = text_w(ctx, lab, 34) + 40
    rrect(ctx, x - w/2, y - 40, w, 64, 12); ctx.set_source_rgba(0.03, 0.03, 0.08, 0.78); ctx.fill()
    text(ctx, lab, x, y + 6, 34, '#ffd23f')

def flash(ctx, lt_, at=0.6):
    q = clamp(1 - abs(lt_ - at)/0.12)
    if q > 0: ctx.set_source_rgba(0.9, 0.92, 1, 0.6*q); ctx.paint()

def sepia(ctx):
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.55, 0.4, 0.2, 0.18); ctx.fill()

def people_draw(ctx, t, b, people, floor_default):
    for (k, x, y, s, po) in sorted(people, key=lambda p: (p[2], p[1])):
        pp = dict(face=1, expr='neutral'); pp.update(po); pp['talk'] = talk_of(b, k, t)
        human(ctx, x, y if y is not None else floor_default, s, SPEC[k], pp, t)

# ------------------------------------------------------------------ worlds
def ext_world(ctx, t, b, mode='night', people=(), rain_a=0.0, scooter_x=None, scooter_face=1, umbrella_x=None):
    bgs.paint(ctx, {'eve': 'ext_eve', 'night': 'ext_night', 'rain': 'ext_rain'}[mode])
    # gently swinging star (live glow pulse)
    glow(ctx, 300, 590, 160, (1, 0.85, 0.3), 0.12 + 0.06*math.sin(t*2))
    if scooter_x is not None: scooter(ctx, scooter_x, EXT_FLOOR + 50, 0.5, scooter_face, t)
    people_draw(ctx, t, b, people, EXT_FLOOR + 30)
    if rain_a: rain(ctx, t, rain_a)

def bak_world(ctx, t, b, lit=True, people=(), oven='run', trail=0.0, trail_glow=False, bin_cash=0.0, ticket_at=None, mins=None):
    bgs.paint(ctx, 'bak' if lit else 'bak_dark')
    oven_panel(ctx, oven, t, mins=mins)
    if trail: drops(ctx, trail, 1.0 if lit else 0.6, trail_glow)
    if bin_cash: flour_bin(ctx, 310, 1000, 0.5, bin_cash, t)
    people_draw(ctx, t, b, people, FLOOR + 10)
    if ticket_at: ticket(ctx, ticket_at[0], ticket_at[1], 0.16, 0.5)

def office_world(ctx, t, b, people=(), box='there', lit=True):
    bgs.paint(ctx, 'off6')
    x, y, w_, h_ = CUP
    if box == 'there': cashbox(ctx, x + w_/2, y + 300, 0.85, opened=False)
    elif box == 'money': cashbox(ctx, x + w_/2, y + 300, 0.85, opened=True, cash=True)
    else:
        ctx.rectangle(x + 40, y + 250, w_ - 80, 50); ctx.set_source_rgba(0.6, 0.65, 0.7, 0.15); ctx.fill()   # dust outline where the box stood
        ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(3); ctx.set_dash([10, 8]); ctx.rectangle(x + 78, y + 190, w_ - 156, 110); ctx.stroke(); ctx.set_dash([])
    people_draw(ctx, t, b, people, FLOOR + 10)
    if not lit: ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.02, 0.03, 0.1, 0.55); ctx.fill()

def church_world(ctx, t, b, people=()):
    bgs.paint(ctx, 'church')
    for k in range(7):   # choir members (silhouettes behind)
        x = 300 + k*220; ctx.save(); ctx.translate(x, FLOOR - 60)
        ellipse(ctx, 0, -300, 38, 46); ctx.set_source_rgba(0.18, 0.12, 0.16, 0.85); ctx.fill()
        rrect(ctx, -70, -250, 140, 250, 40); ctx.fill(); ctx.restore()
    people_draw(ctx, t, b, people, FLOOR + 20)
    for k in range(4):   # music notes
        ph = (t*0.4 + k*0.25) % 1
        text(ctx, '♪', 500 + k*300 + 30*math.sin(t + k), 700 - ph*400, 60, '#ffd23f', alpha=1 - ph)

def road_world(ctx, t, b, x=None, rain_a=0.45):
    bgs.paint(ctx, 'road6')
    sx = lerp(-200, 2100, ((t - b['t0'])*0.12) % 1) if x is None else x
    human(ctx, sx - 40, 960, 0.5, NITHIN, dict(face=1, arm_r='point', arm_l='down', expr='neutral'), t)
    scooter(ctx, sx, 1010, 0.62, 1, t)
    if rain_a: rain(ctx, t, rain_a)

def bus_world(ctx, t, b, people=()):
    bgs.paint(ctx, 'bus6')
    people_draw(ctx, t, b, people, 930)

LX = {'S': 330, 'R': 750, 'D': 1170, 'V': 1590}
LLAB = {'S': 'ബേക്കർ', 'R': 'കാഷ്യർ', 'D': 'ഡെലിവറി ബോയ്', 'V': 'നക്ഷത്രക്കട'}
LNAME = {'S': 'ഷാജി', 'R': 'രേഷ്മ', 'D': 'നിധിൻ', 'V': 'വർഗീസ്'}
def lineup_world(ctx, t, b, focus=None, poses=None, dim=()):
    bgs.paint(ctx, 'lineup')
    poses = poses or {}
    for k in ('S', 'R', 'D', 'V'):
        x = LX[k]
        po = dict(face=1 if x < 960 else -1, expr='neutral'); po.update(poses.get(k, {})); po['talk'] = talk_of(b, k, t)
        if (focus and k != focus) or k in dim:
            ctx.push_group(); human(ctx, x, bgs.LINE_FLOOR, bgs.LINE_S, SPEC[k], po, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.45)
        else:
            if focus: glow(ctx, x, 600, 300, (1, 0.95, 0.75), 0.2)
            human(ctx, x, bgs.LINE_FLOOR, bgs.LINE_S, SPEC[k], po, t)
        rrect(ctx, x - 175, bgs.LINE_FLOOR + 8, 350, 70, 12); ctx.set_source_rgba(0.03, 0.03, 0.08, 0.9); ctx.fill()
        ftext(ctx, LNAME[k] + ' – ' + LLAB[k], x, bgs.LINE_FLOOR + 54, 30, '#ffd23f', 330)

def lineup_head_cam(k, z=2.6):
    g = geo(SPEC[k]); return (LX[k], bgs.LINE_FLOOR + g['hc']*bgs.LINE_S + 80, z)

# ------------------------------------------------------------------ cards
def title_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_red')
    glow(ctx, W/2, 760, 520, (1, 0.8, 0.5), 0.25)
    star(ctx, 380, 520, 90, '#ffd23f'); star(ctx, 1540, 520, 90, '#ff4a6a')
    cashbox(ctx, W/2, 900, 1.3, opened=True, cash=False)
    text(ctx, '?', W/2 + 230, 760 + 12*math.sin(t*3), 170, '#ffd23f')
    ftext(ctx, 'ഡിറ്റക്ടീവ് അർജുൻ', W/2, 150, 50, '#f0c860', alpha=prog(lt_, 0.1, 0.4))
    s = 1 + 0.03*sprog(lt_, 0, 3)
    ctx.save(); ctx.translate(W/2, 300); ctx.scale(s, s)
    ftext(ctx, 'ആരാണ് ബേക്കറിയിലെ', 0, 0, 96, '#ffffff', 1700, alpha=prog(lt_, 0.2, 0.3))
    ftext(ctx, 'ക്രിസ്മസ് പണം മോഷ്ടിച്ചത്?', 0, 130, 104, '#ffd23f', 1750, alpha=prog(lt_, 0.5, 0.3)); ctx.restore()

def cash_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    cashbox(ctx, W/2, 760, 1.6, opened=True, cash=True)
    ftext(ctx, 'ഇന്നത്തെ കച്ചവടം', W/2, 200, 76, '#ffd23f', alpha=prog(lt_, 0.1, 0.3))
    text(ctx, '₹ 2,00,000', W/2, 960, 110, '#ffffff', alpha=prog(lt_, 0.8, 0.3))

KEYS4 = [('J', 'ജോയ്', 'ഉടമ'), ('S', 'ഷാജി', 'ബേക്കർ'), ('R', 'രേഷ്മ', 'കാഷ്യർ'), ('D', 'നിധിൻ', 'ഡെലിവറി')]
def key_icon(ctx, x, y, s=1.0, col='#ffd23f'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(-40, 0, 26, 0, 2*math.pi); ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(12); ctx.stroke()
    ctx.rectangle(-14, -7, 90, 14); ctx.fill()
    ctx.rectangle(50, 7, 12, 20); ctx.rectangle(70, 7, 12, 14); ctx.fill(); ctx.restore()

def keys_card(ctx, t, lt_, b, reveal=True):
    bgs.paint(ctx, 'card')
    dur = b['t1'] - b['t0']
    for i, (k, nm, role) in enumerate(KEYS4):
        x = 330 + i*420; at = 0.05 + i*0.2
        q = prog(lt_, at*dur, 0.5)
        glow(ctx, x, 560, 260, (1, 0.9, 0.6), 0.18*q)
        human(ctx, x, 930, 0.8, SPEC[k], dict(face=1 if i < 2 else -1, expr='neutral'), t)
        key_icon(ctx, x, 300, 1.3*back(q))
        rrect(ctx, x - 190, 950, 380, 96, 14); ctx.set_source_rgba(0.05, 0.05, 0.12, 0.9*q); ctx.fill()
        text(ctx, nm, x, 992, 36, '#ffffff', alpha=q); text(ctx, role, x, 1032, 28, '#ffd23f', alpha=q)
    ftext(ctx, 'പിൻവാതിലിന്റെ താക്കോൽ: 4 പേർക്ക്', W/2, 130, 60, '#ffffff')

def oven_card(ctx, t, lt_, mode):
    """q | math | math2"""
    bgs.paint(ctx, 'card_blue')
    if mode == 'q':
        ox, oy, ow, oh = OVEN
        ctx.save(); ctx.translate(W/2 - 2.2*(ow/2), 300); ctx.scale(2.2, 2.2); ctx.translate(-ox, -oy)
        ctx.rectangle(ox, oy, ow, 300); ctx.clip(); bgs.paint(ctx, 'bak'); oven_panel(ctx, 'stop', t); ctx.restore()
        rrect(ctx, 260, 880, 600, 90, 16); ctx.set_source_rgba(0.04, 0.08, 0.2, 0.9); ctx.fill(); ftext(ctx, 'ടൈമർ: 9:00ന് 60 മിനിറ്റ്', 560, 940, 40, '#ffffff', 560)
        rrect(ctx, 1060, 880, 600, 90, 16); ctx.set_source_rgba(0.04, 0.08, 0.2, 0.9); ctx.fill(); ftext(ctx, 'നിന്നപ്പോൾ ബാക്കി: 35:00', 1360, 940, 40, '#ff6a5a', 560)
    else:
        rows = [('60 – 35', '= 25 മിനിറ്റ്', 0.2), ('9:00 + 25', '= 9:25', 1.4)] if mode == 'math2' else [('ടൈമർ', '60:00', 0.2), ('ബാക്കി', '35:00', 1.0), ('ഓടിയത്', '?', 1.8)]
        for i, (a, b_, at) in enumerate(rows):
            q = prog(lt_, at, 0.35); y = 330 + i*190
            rrect(ctx, 360, y - 90, 1200, 150, 20); ctx.set_source_rgba(0.06, 0.1, 0.22, 0.92*q); ctx.fill()
            ftext(ctx, a, 700, y + 18, 80, '#ffffff', 600, alpha=q); ftext(ctx, b_, 1250, y + 18, 80, '#ffd23f', 600, alpha=q)
        if mode == 'math2': green_box(ctx, 900, 520, 700, 170, prog(lt_, 2.0, 0.3))
        oven_panel(ctx, 'stop', t, x=1600, y=60, s=0.9)

def drops_card(ctx, t, lt_, mode):
    """q | explain | explain2 : top-down plan of the bakery with the drip trail"""
    bgs.paint(ctx, 'card')
    x0, y0, w_, h_ = 260, 220, 1400, 700
    rrect(ctx, x0, y0, w_, h_, 20); ctx.set_source(lin(ctx, 0, y0, 0, y0 + h_, [(0, '#d8c8a8'), (1, '#b8a888')])); ctx.fill()
    ctx.set_source_rgba(*hexc('#5a3a20')); ctx.set_line_width(14); rrect(ctx, x0, y0, w_, h_, 20); ctx.stroke()
    # plan items
    def box(x, y, w, h, lab, col):
        rrect(ctx, x, y, w, h, 10); ctx.set_source_rgba(*hexc(col)); ctx.fill(); ftext(ctx, lab, x + w/2, y + h/2 + 14, 34, '#ffffff', w - 10)
    box(x0 - 10, y0 + 260, 60, 180, '', '#3a5a7a'); ftext(ctx, 'പിൻവാതിൽ', x0 + 110, y0 + 470, 32, '#3a2a1a', 260)
    box(x0 + 300, y0 + 60, 260, 120, 'മാവ് റാക്ക്', '#7a7e88')
    box(x0 + 570, y0 + 40, 90, 70, '', '#c8202a'); ftext(ctx, 'സ്വിച്ച്', x0 + 615, y0 + 150, 30, '#c8202a', 160)
    box(x0 + 760, y0 + 470, 360, 120, 'കൗണ്ടർ', '#6a9aa8')
    box(x0 + 1150, y0 + 60, 200, 140, 'ഓവൻ', '#8a8e98')
    box(x0 + 1290, y0 + 320, 110, 200, '', '#a8703a'); ftext(ctx, 'ഓഫീസ്', x0 + 1230, y0 + 560, 32, '#3a2a1a', 200)
    pts = [(x0 + 60, y0 + 350), (x0 + 220, y0 + 260), (x0 + 400, y0 + 220), (x0 + 600, y0 + 140), (x0 + 700, y0 + 260), (x0 + 900, y0 + 340), (x0 + 1100, y0 + 400), (x0 + 1280, y0 + 420)]
    n = 24; p = sprog(lt_, 0.2, 2.5) if mode == 'q' else 1.0
    for k in range(int(n*p)):
        u = k/(n - 1)*(len(pts) - 1); j = min(int(u), len(pts) - 2); f = u - j
        x = lerp(pts[j][0], pts[j + 1][0], f); y = lerp(pts[j][1], pts[j + 1][1], f)
        drop(ctx, x, y, 11)
    if mode in ('explain', 'explain2'):
        q = prog(lt_, 0.3, 0.4)
        umbrella(ctx, x0 + 60, y0 + 300, 0.9*back(q), t)
        rrect(ctx, 380, 950, 1160, 90, 18); ctx.set_source_rgba(0.04, 0.08, 0.2, 0.92*q); ctx.fill()
        ftext(ctx, '1. മഴ: 9:15 മുതൽ – കള്ളൻ പുറത്തു നിന്ന്, കുടയുമായി', W/2, 1010, 40, '#ffffff', 1100, alpha=q)
    if mode == 'explain2':
        q = prog(lt_, 0.3, 0.4)
        ctx.set_source_rgba(*hexc('#2ad06a', q)); ctx.set_line_width(8); ctx.arc(x0 + 615, y0 + 75, 80, 0, 2*math.pi); ctx.stroke()
        key_icon(ctx, x0 + 120, y0 + 160, 0.9*back(q))
        rrect(ctx, 380, 100, 1160, 90, 18); ctx.set_source_rgba(0.04, 0.2, 0.1, 0.92*q); ctx.fill()
        ftext(ctx, '2. നേരെ ഒളിച്ച സ്വിച്ചിലേക്ക് + താക്കോൽ', W/2, 160, 44, '#ffffff', 1100, alpha=q)

def out_two_card(ctx, t, lt_):
    bgs.paint(ctx, 'card')
    items = [('S', 'ഷാജി', True, 'പള്ളിയിൽ'), ('R', 'രേഷ്മ', False, ''), ('D', 'നിധിൻ', False, ''), ('V', 'വർഗീസ്', True, 'താക്കോൽ ഇല്ല')]
    for i, (k, nm, out, why) in enumerate(items):
        x = 330 + i*420
        if out: ctx.push_group()
        human(ctx, x, 900, 0.75, SPEC[k], dict(face=1 if i < 2 else -1, expr='neutral'), t)
        if out: ctx.pop_group_to_source(); ctx.paint_with_alpha(0.35)
        text(ctx, nm, x, 990, 44, '#ffffff')
        if out:
            xmark(ctx, x, 560, 110, prog(lt_, 0.4 + i*0.2, 0.3)); ftext(ctx, why, x, 1050, 32, '#ff8a7a', 360)
        else: text(ctx, '?', x, 240, 120, '#ffd23f', alpha=prog(lt_, 1.2, 0.3))
    ftext(ctx, 'ബാക്കി 2 പേർ', W/2, 120, 70, '#ffd23f')

def out_card(ctx, t, lt_):
    bgs.paint(ctx, 'card')
    items = [('S', 'ഷാജി', 'പള്ളിയിൽ'), ('D', 'നിധിൻ', 'ഒല്ലൂരിൽ'), ('V', 'വർഗീസ്', 'താക്കോൽ ഇല്ല'), ('R', 'രേഷ്മ', '')]
    for i, (k, nm, why) in enumerate(items):
        x = 330 + i*420; out = bool(why)
        if out: ctx.push_group()
        human(ctx, x, 900, 0.75, SPEC[k], dict(face=1 if i < 2 else -1, expr='scared' if not out else 'neutral'), t)
        if out: ctx.pop_group_to_source(); ctx.paint_with_alpha(0.35)
        text(ctx, nm, x, 990, 44, '#ffffff')
        if out: xmark(ctx, x, 560, 110, 1.0); ftext(ctx, why, x, 1050, 32, '#ff8a7a', 360)
        else:
            glow(ctx, x, 560, 300, (1, 0.85, 0.4), 0.3*prog(lt_, 0.5, 0.5)); text(ctx, '?', x, 240, 140, '#ffd23f', alpha=prog(lt_, 0.5, 0.3))
    ftext(ctx, 'ബാക്കി ഒരാൾ മാത്രം', W/2, 120, 70, '#ffd23f')

def app_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card_blue')
    phone_app(ctx, 560, 560, 1.15, hl=mode == 'explain', t=t)
    if mode == 'explain':
        q = prog(lt_, 0.3, 0.4)
        rrect(ctx, 920, 380, 820, 300, 24); ctx.set_source_rgba(0.04, 0.2, 0.1, 0.92*q); ctx.fill()
        ftext(ctx, '9:25 – നിധിൻ ഒല്ലൂരിൽ', 1330, 500, 58, '#ffffff', 760, alpha=q)
        ftext(ctx, 'കസ്റ്റമർ ഉറപ്പിച്ചു', 1330, 600, 46, '#7aff9a', 760, alpha=prog(lt_, 0.9, 0.4))
    elif mode == 'cu':
        ftext(ctx, 'നിധിന്റെ ഡെലിവറി ആപ്പ്', 1330, 300, 56, '#ffd23f', 760)

def map_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card_blue')
    rrect(ctx, 160, 160, 1600, 800, 30); ctx.set_source(lin(ctx, 0, 160, 0, 960, [(0, '#e8eedc'), (1, '#c8d4bc')])); ctx.fill()
    for k in range(9): ctx.move_to(160 + k*200, 160); ctx.line_to(260 + k*180, 960); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(10); ctx.stroke()
    ax, ay, bx, by = 420, 420, 1500, 760
    ctx.move_to(ax, ay); ctx.curve_to(800, 380, 1100, 820, bx, by); ctx.set_source_rgba(*hexc('#e8402a')); ctx.set_line_width(12); ctx.set_dash([28, 16]); ctx.stroke(); ctx.set_dash([])
    for (x, y, lab, col) in ((ax, ay, 'ജോയ് ബേക്കറി', '#c8202a'), (bx, by, 'ഒല്ലൂർ', '#1e6ae8')):
        ctx.arc(x, y, 30, 0, 2*math.pi); ctx.set_source_rgba(*hexc(col)); ctx.fill(); ctx.arc(x, y, 12, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        rrect(ctx, x - 170, y - 110, 340, 64, 12); ctx.set_source_rgba(0.05, 0.05, 0.12, 0.88); ctx.fill(); ftext(ctx, lab, x, y - 64, 36, '#ffffff', 320)
    rrect(ctx, 830, 520, 260, 80, 14); ctx.set_source_rgba(*hexc('#e8402a')); ctx.fill(); text(ctx, '9 km', 960, 576, 50, '#ffffff')
    p = sprog(lt_, 0.3, 2.5)
    scooter(ctx, lerp(ax + 60, bx - 80, p), lerp(ay + 120, by + 40, p), 0.3, 1, t)
    if mode == 'explain':
        q = prog(lt_, 0.4, 0.4)
        stamp(ctx, '9:25: നിധിൻ ഒല്ലൂരിൽ', W/2, 1030)

def ticket_card(ctx, t, lt_, mode):
    """cu | q | explain | time"""
    bgs.paint(ctx, 'card_blue' if mode != 'time' else 'card')
    if mode in ('cu', 'q'):
        ticket(ctx, W/2, 620 if mode == 'q' else 560, 1.5 if mode == 'q' else 1.55 + 0.05*sprog(lt_, 0, 3), 0.04, hl=False, t=t)
        if mode == 'cu':
            marker(ctx, W/2 + 290, 760, 1, 'സമയം', prog(lt_, 1.5, 0.3))
    elif mode == 'explain':
        ticket(ctx, 520, 560, 1.4, 0.04, hl=True, t=t)
        q = prog(lt_, 0.4, 0.4)
        rrect(ctx, 960, 300, 820, 460, 26); ctx.set_source_rgba(0.06, 0.1, 0.22, 0.94*q); ctx.fill()
        ftext(ctx, '24 മണിക്കൂർ സമയം', 1370, 400, 54, '#ffd23f', 760, alpha=q)
        ftext(ctx, '21:40', 1370, 540, 96, '#ffffff', 760, alpha=prog(lt_, 1.0, 0.3))
        ftext(ctx, '= രാത്രി 9:40', 1370, 680, 80, '#7aff9a', 760, alpha=prog(lt_, 2.0, 0.3))
    else:
        rows = [('രേഷ്മ പറഞ്ഞത്', '8:50 ബസ്', '#ff8a7a'), ('ടിക്കറ്റ്', '9:40 ബസ്', '#7aff9a'), ('മോഷണം', '9:25', '#ffd23f')]
        for i, (a, b_, col) in enumerate(rows):
            q = prog(lt_, 0.2 + i*0.7, 0.35); y = 320 + i*200
            rrect(ctx, 300, y - 95, 1320, 160, 22); ctx.set_source_rgba(0.06, 0.1, 0.22, 0.92*q); ctx.fill()
            ftext(ctx, a, 700, y + 15, 64, '#ffffff', 700, alpha=q); ftext(ctx, b_, 1300, y + 15, 72, col, 560, alpha=q)
        xmark(ctx, 1560, 320, 50, prog(lt_, 2.4, 0.3))

REC = ['ഓവൻ നിന്നത് 9:25ന്', 'നേരെ സ്വിച്ചിലേക്ക് തുള്ളികൾ', '9:25ന് നിധിൻ ഒല്ലൂരിൽ', 'ടിക്കറ്റ്: 21:40']
def recap_card(ctx, t, lt_, b, hl=None):
    bgs.paint(ctx, 'card')
    text(ctx, 'തെളിവുകൾ', W/2, 130, 70, '#ffd23f')
    for i, lab in enumerate(REC):
        x = 270 + i*460
        q = prog(lt_, 0.2 + i*0.45, 0.35) if hl is None else 1.0
        ctx.save(); ctx.translate(x, 570); sc = back(q)*(1.08 if hl == i else 1.0); ctx.scale(sc, sc)
        if hl is not None and hl != i: ctx.push_group()
        rrect(ctx, -210, -300, 420, 600, 30); ctx.set_source(lin(ctx, 0, -300, 0, 300, [(0, '#24305a'), (1, '#121a36')])); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc('#2ad06a' if hl == i else '#1e6ae8')); ctx.set_line_width(7 if hl == i else 5); ctx.stroke()
        ctx.arc(-160, -240, 30, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1e6ae8')); ctx.fill(); text(ctx, str(i + 1), -160, -228, 34, '#ffffff')
        if i == 0: oven_panel(ctx, 'stop', t, x=-115, y=-90, s=1.0)
        elif i == 1:
            for k in range(7): drop(ctx, -140 + k*45, 20 - k*14, 13)
            umbrella(ctx, 130, 40, 0.8, t)
        elif i == 2: phone_app(ctx, 0, -20, 0.5, hl=True, t=t)
        else: ticket(ctx, 0, -20, 0.85, 0.05, hl=True, t=t)
        ftext(ctx, lab, 0, 250, 30, '#ffffff', 390)
        if hl is not None and hl != i: ctx.pop_group_to_source(); ctx.paint_with_alpha(0.35)
        ctx.restore()

def flour_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_red')
    glow(ctx, 960, 560, 600, (1, 0.85, 0.4), 0.35*prog(lt_, 0.6, 0.6))
    flour_bin(ctx, 960, 1040, 2.3, sprog(lt_, 0.4, 1.2), t)
    ftext(ctx, 'മാവിനടിയിൽ പണം!', W/2, 150, 80, '#ffd23f', 1500, alpha=prog(lt_, 1.2, 0.4))

def end_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    star(ctx, 960, 900, 70, '#ffd23f')
    human(ctx, 230, 1040, 0.95, ARJUN, dict(face=1, expr='smile', arm_r='wave'), t)
    human(ctx, 1640, 1040, 0.95, MEENU, dict(face=-1, expr='laugh', arm_l='chips', arm_r='eat'), t)
    ftext(ctx, 'നിങ്ങൾ കള്ളനെ കണ്ടുപിടിച്ചോ?', W/2, 300, 70, '#ffffff', 1200, alpha=prog(lt_, 0.1, 0.4))
    ftext(ctx, 'ഉത്തരം കമന്റ് ചെയ്യൂ!', W/2, 410, 58, '#ffd23f', 1200, alpha=prog(lt_, 0.6, 0.4))
    q = prog(lt_, 2.5, 0.4); pp = 1 + 0.05*math.sin(t*6)
    ctx.save(); ctx.translate(W/2, 570); ctx.scale(back(q)*pp, back(q)*pp)
    rrect(ctx, -330, -70, 660, 140, 70); ctx.set_source_rgba(*hexc('#e62117')); ctx.fill()
    ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(66)
    e = ctx.text_extents('SUBSCRIBE'); ctx.move_to(-e.width/2 - e.x_bearing, 24); ctx.set_source_rgba(1, 1, 1, 1); ctx.show_text('SUBSCRIBE'); ctx.restore()
    ftext(ctx, 'കൂടുതൽ രഹസ്യങ്ങൾക്ക്', W/2, 720, 50, '#ffffff', 1000, alpha=q)

# ------------------------------------------------------------------ shots
def sub_index(lt_, dur, n_sub): return min(n_sub - 1, int(lt_/(dur/n_sub)))

def fcam(k, x, z=3.0, floor=FLOOR + 10, s=SW, dy=40):
    g = geo(SPEC[k]); return (x, floor + g['hc']*s + dy*(3.0/z), z)

def shot(name, b, t, lt_, dur):
    sec = b['sec']; bt = t - b['t0']
    meenu_pose = dict(arm_l='chips', arm_r='eat' if b.get('meenu_eat') else 'down', expr='smile' if b['spk'] == 'M' else 'neutral')
    arjun_pose = dict(arm_l='notebook', arm_r='write' if b['spk'] != 'A' else 'chin', expr='think')
    EF = EXT_FLOOR + 30
    # ----- exterior
    if name.startswith('ext_') or name in ('varghese_cu', 'reshma_leave', 'scooter_cu'):
        mode = 'eve' if name in ('ext_eve', 'ext_stars', 'ext_varghese', 'varghese_cu', 'reshma_leave', 'ext_reshma', 'ext_scooter', 'scooter_cu') else ('rain' if name in ('ext_rain', 'ext_arrive') else 'night')
        people = []; ra = 0.0; sx = None; sf_ = 1
        if name in ('ext_eve', 'ext_stars'):
            people = [('V', 1500, EF, SE, dict(face=-1, expr='smile', arm_r='up'))]
        if name in ('ext_varghese', 'varghese_cu'):
            people = [('V', 1500, EF, SE, dict(face=-1, expr='smile', arm_r='point'))]
        if name in ('reshma_leave', 'ext_reshma'):
            p = prog(bt, 0.2, 4.0)
            people = [('R', lerp(700, 1150, p), EF, SE, dict(face=1, walk=0.6 if p < 1 else 0, expr='smile', arm_r='wave' if name == 'reshma_leave' else 'down')),
                      ('V', 1560, EF, SE, dict(face=-1, expr='neutral'))]
        if name in ('ext_scooter', 'scooter_cu'):
            sx = lerp(760, 1900, prog(bt, 0.5, 4.0)) if name == 'ext_scooter' else 760
            people = [('D', (sx or 760) - 10, EF - 35, SE*0.95, dict(face=1, arm_r='point', expr='smile'))]
        if name == 'ext_lock':
            p = prog(bt, 0.6, 3.5)
            people = [('J', lerp(300, 650, p), EF, SE, dict(face=1, walk=0.6 if 0 < p < 1 else 0, arm_r='hold', hold_prop='key', expr='smile')),
                      ('S', lerp(180, 520, p), EF, SE, dict(face=1, walk=0.6 if 0 < p < 1 else 0, expr='smile'))]
        if name == 'ext_rain': ra = 0.5
        if name == 'ext_arrive':
            p = prog(bt, 0, 3.5); wk = 0.6 if p < 1 else 0
            people = [('A', lerp(1700, 1000, p), EF, SE, dict(face=-1, walk=wk)), ('M', lerp(1850, 1150, p), EF + 4, SE, dict(face=-1, walk=wk, arm_l='chips', arm_r='eat')),
                      ('J', 640, EF, SE, dict(face=1, expr='sad'))]
            ra = 0.25
        def d(ctx):
            ext_world(ctx, t, b, mode, people, ra, sx, sf_)
            if name == 'ext_rain': flash(ctx, lt_, 0.5); stamp(ctx, 'രാത്രി 9:15')
            if name in ('reshma_leave',): stamp(ctx, 'രാത്രി 8:45')
            if name == 'ext_scooter': stamp(ctx, 'രാത്രി 8:55')
            if name == 'ext_lock': stamp(ctx, 'രാത്രി 9:00')
        cams = {'ext_eve': [(960, 540, 1.0), (900, 560, 1.12)], 'ext_stars': [(1580, 560, 1.9)], 'ext_varghese': [(1450, 640, 1.5)],
                'varghese_cu': [fcam('V', 1500, 5.2, EF, SE)], 'reshma_leave': [(860, 700, 2.0)], 'ext_reshma': [(1000, 640, 1.4)],
                'ext_scooter': [(1100, 700, 1.5)], 'scooter_cu': [(760, 790, 3.0)], 'ext_lock': [(600, 680, 1.7)],
                'ext_rain': [(960, 540, 1.0), (700, 600, 1.4)], 'ext_arrive': [(960, 620, 1.3)]}[name]
        return d, cams
    # ----- church
    if name in ('church_wide', 'church_sing'):
        people = [('J', 820, None, SW, dict(face=1, expr='smile', arm_l='notebook', talk=0)), ('S', 1100, None, SW, dict(face=-1, expr='smile', arm_l='notebook'))]
        def d(ctx):
            church_world(ctx, t, b, people)
            stamp(ctx, 'രാത്രി 9:00 – 10:00')
        cams = {'church_wide': [(960, 540, 1.0)], 'church_sing': [(960, 600, 1.5), fcam('S', 1100, 2.8, FLOOR + 20)]}[name]
        return d, cams
    # ----- road (Nithin's story)
    if name == 'road_rain':
        def d(ctx): road_world(ctx, t, b); stamp(ctx, 'നിധിൻ പറഞ്ഞത്')
        return d, [(960, 560, 1.1)]
    # ----- bus stop (Reshma's story)
    if name == 'bus_story':
        def d(ctx):
            bus_world(ctx, t, b, [('R', 560, 930, 0.5, dict(face=1, expr='smile'))]); sepia(ctx); stamp(ctx, 'രേഷ്മ പറഞ്ഞത്: 8:50')
        return d, [(900, 600, 1.2)]
    # ----- office
    if name in ('fb_cash', 'dark_office', 'joy_shock'):
        box = 'money' if name == 'fb_cash' else ('there' if name == 'fb_office' else 'gone')
        people = [('J', 900 if name != 'joy_shock' else 1000, None, SW, dict(face=1, expr='smile' if name.startswith('fb') else 'shock',
                   arm_r='hold' if name == 'fb_cash' else ('up' if name == 'joy_shock' else 'down'), hold_prop='key', arm_l='up' if name == 'joy_shock' else 'down'))]
        if name == 'dark_office': people.append(('S', 600, None, SW, dict(face=1, expr='shock')))
        def d(ctx):
            office_world(ctx, t, b, people, box, True)
            if name.startswith('fb'): sepia(ctx); stamp(ctx, 'രാത്രി 9:00')
            else: stamp(ctx, 'രാത്രി 10:00')
            if name == 'dark_office': marker(ctx, CUP[0] + CUP[2]/2, CUP[1] + 150, 1, 'പെട്ടി ഇല്ല!', prog(lt_, 0.4, 0.3))
        cams = {'fb_cash': [(1150, 600, 1.4), (CUP[0] + 180, 640, 2.0)], 'dark_office': [(1000, 560, 1.1), (CUP[0] + 180, 600, 1.8)],
                'joy_shock': [fcam('J', 1000, 3.0), fcam('J', 1000, 2.2)]}[name]
        return d, cams
    # ----- bakery interior
    bak_names = ('bak_busy', 'cake_cu', 'bak_staff', 'bak_staff2', 'fb_oven', 'oven_cu', 'dark_enter', 'bak_arrive', 'meenu_cu', 'bak_two', 'joy_cu',
                 'backdoor_cu', 'arjun_cu', 'arjun_note', 'bak_oven', 'oven_screen', 'shaji_cu', 'bak_drops', 'drops_cu', 'drops_rack', 'switch_cu',
                 'nithin_give', 'phone_hand', 'bak_reshma', 'ticket_fall', 'reshma_cu', 'point_wide', 'reshma_shock', 'fb_reshma_door', 'flour_bin',
                 'reshma_down', 'bak_group', 'police_away', 'end_three', 'joy_happy', 'meenu_end', 'arjun_smile')
    if name in bak_names:
        F = FLOOR + 10
        lit = True; oven = 'stop'; trail = 1.0; tglow = False; bincash = 0.0; tk = None; mins = None
        A_, M_, J_, S_ = ('A', 860, F, SW, dict(arjun_pose, face=1)), ('M', 620, F + 6, SW, dict(meenu_pose, face=1)), ('J', 1460, F, SW, dict(face=-1, expr='sad')), ('S', 1180, F, SW, dict(face=-1, expr='neutral'))
        people = [A_, M_, J_, S_]
        if name in ('bak_busy', 'cake_cu', 'bak_staff', 'bak_staff2'):
            oven = 'run'; trail = 0; mins = '%02d:%02d' % (59 - int(bt) % 60, 59 - int(bt*7) % 60)
            people = [('J', 1050, F, SW, dict(face=1, expr='smile', arm_r='hold', hold_prop='cashwad')), ('S', 1450, F, SW, dict(face=-1, expr='smile', arm_l='hip')),
                      ('R', 640, F, SW, dict(face=1, expr='smile', arm_l='notebook', arm_r='write')), ('D', 260, F, SW, dict(face=1, expr='smile', arm_r='hold', hold_prop='bag'))]
        if name in ('fb_oven', 'oven_cu'):
            oven = 'run'; trail = 0; mins = '60:00'
            people = [('J', 1150, F, SW, dict(face=1, expr='smile', arm_r='point')), ('S', 900, F, SW, dict(face=1, expr='smile'))]
        if name == 'dark_enter':
            lit = False; oven = 'off'; trail = 0.0
            p = prog(bt, 0, 2.5)
            people = [('J', lerp(150, 700, p), F, SW, dict(face=1, walk=0.6 if p < 1 else 0, arm_r='torch', expr='shock')), ('S', lerp(0, 480, p), F, SW, dict(face=1, walk=0.6 if p < 1 else 0, expr='scared'))]
        if name == 'bak_arrive':
            p = prog(bt, 0.2, 2.5)
            people = [('A', lerp(150, 860, p), F, SW, dict(face=1, walk=0.6 if p < 1 else 0)), ('M', lerp(0, 620, p), F + 6, SW, dict(face=1, walk=0.6 if p < 1 else 0, arm_l='chips', arm_r='eat')), J_, S_]
        if sec == 'intro': oven = 'off' if name not in ('bak_busy', 'cake_cu', 'bak_staff', 'bak_staff2', 'fb_oven', 'oven_cu') else oven
        if sec == 'intro' and name not in ('bak_busy', 'cake_cu', 'bak_staff', 'bak_staff2', 'fb_oven', 'oven_cu', 'dark_enter'): trail = 0.0
        if sec == 'c1' and name in ('bak_oven',): oven = 'off' if lt_ < dur*0.4 else 'stop'
        if sec == 'c1': trail = 0.0
        if name in ('bak_drops', 'drops_cu', 'drops_rack', 'switch_cu') and sec == 'c2':
            trail = sprog(lt_, 0.2, dur*0.8) if name == 'bak_drops' else 1.0; tglow = True
            people = [('A', 560, F, SW, dict(face=1, arm_r='torch', arm_l='hip', expr='think')), ('M', 380, F + 6, SW, dict(meenu_pose, face=1)), J_, S_]
        if sec in ('c3',) or name in ('nithin_give', 'phone_hand'):
            people = [('A', 860, F, SW, dict(face=1, arm_l='hip', arm_r='chin', expr='think')), ('M', 620, F + 6, SW, dict(meenu_pose, face=1)),
                      ('D', 1120, F, SW, dict(face=-1, arm_r='give', give_prop='phone', expr='neutral')), J_]
        if sec == 'c4' or name in ('bak_reshma', 'ticket_fall', 'reshma_cu'):
            tf = prog(bt, 0.6, 1.2) if name == 'ticket_fall' else (1.0 if name != 'bak_reshma' else 0.0)
            tk = (lerp(1130, 1060, tf), lerp(F - 260, F + 30, tf)) if tf > 0 else None
            people = [('A', 860, F, SW, dict(face=1, arm_l='hip', arm_r='chin', expr='think')), ('M', 620, F + 6, SW, dict(meenu_pose, face=1)),
                      ('R', 1150, F, SW, dict(face=-1, arm_r='hold', hold_prop='phone', expr='scared' if name != 'bak_reshma' else 'neutral')), J_]
        if sec == 'rev':
            people = [('A', 860, F, SW, dict(face=1, arm_l='hip', arm_r='point' if name in ('point_wide', 'flour_bin') else 'chin', expr='smug' if name == 'point_wide' else 'think')),
                      ('M', 640, F + 6, SW, dict(meenu_pose, face=1)), ('J', 1460, F, SW, dict(face=-1, expr='angry' if name in ('point_wide', 'reshma_shock') else 'neutral')),
                      ('R', 1180, F, SW, dict(face=-1, expr='shock' if name in ('point_wide', 'reshma_shock', 'flour_bin') else 'sad', **({'tilt': 0.15, 'look': (0, 0.9)} if name in ('reshma_down', 'bak_group') else {})))]
            if name in ('reshma_down', 'bak_group'): bincash = 1.0
            if name == 'flour_bin': bincash = 0.0
            if name == 'fb_reshma_door':
                lit = False; oven = 'run'; trail = sprog(bt, 0.5, 4.0); mins = '35:%02d' % (59 - int(bt*7) % 60)
                p = prog(bt, 0.2, 4.0)
                people = [('R', lerp(220, 760, p), F, SW, dict(face=1, walk=0.6 if p < 1 else 0, expr='neutral', arm_r='hold', hold_prop='key'))]
            if name == 'police_away':
                p = prog(bt, 0.4, 4.0)
                people = [('P', lerp(560, 200, p), F, SW, dict(face=-1, walk=0.6 if p < 1 else 0)), ('R', lerp(760, 380, p), F, SW, dict(face=-1, expr='sad', arm_l='cuffed', arm_r='cuffed', walk=0.6 if p < 1 else 0, tilt=0.12, look=(0, 0.8))),
                          ('A', 1060, F, SW, dict(face=-1, arm_l='hip')), ('M', 1250, F + 6, SW, dict(face=-1, arm_l='chips', arm_r='eat', expr='smile')), ('J', 1500, F, SW, dict(face=-1, expr='neutral'))]
            if name in ('end_three', 'joy_happy', 'meenu_end', 'arjun_smile'):
                people = [('A', 860, F, SW, dict(face=1, expr='laugh' if name == 'arjun_smile' else 'smile', arm_l='hip')), ('M', 640, F + 6, SW, dict(face=1, arm_l='chips', arm_r='eat', expr='laugh')),
                          ('J', 1180, F, SW, dict(face=-1, expr='smile', arm_r='hold', hold_prop='cashwad')), ('S', 1460, F, SW, dict(face=-1, expr='smile'))]
        if sec in ('c2', 'c3', 'c4', 'rev') and oven == 'stop' and name not in ('fb_reshma_door',): pass
        def d(ctx):
            bak_world(ctx, t, b, lit, people, oven, trail, tglow, bincash, tk, mins)
            if name == 'fb_reshma_door':
                rain(ctx, t, 0.15, 60, 9, -200, 320); sepia(ctx); stamp(ctx, 'രാത്രി 9:25')
                umbrella(ctx, lerp(300, 840, prog(bt, 0.2, 4.0)) + 60, F - 150, 0.6, t)
            if name in ('fb_oven', 'oven_cu'): sepia(ctx); stamp(ctx, 'രാത്രി 9:00')
            if name == 'dark_enter': glow(ctx, 900, 640, 260, (1, 0.95, 0.75), 0.4); stamp(ctx, 'രാത്രി 10:00')
            if name == 'backdoor_cu': marker(ctx, BACKDOOR[0] + BACKDOOR[2] - 30, BACKDOOR[1] + 230, 1, 'പൊളിച്ചിട്ടില്ല', prog(lt_, 0.4, 0.3))
            if name == 'oven_screen': marker(ctx, OVEN[0] + OVEN[2] - 10, OVEN[1] + 80, 1, 'ബാക്കി 35:00', prog(lt_, 0.4, 0.3))
            if name == 'switch_cu': marker(ctx, SWITCH[0] + SWITCH[2] + 20, SWITCH[1] + 40, 1, 'മെയിൻ സ്വിച്ച്', prog(lt_, 0.4, 0.3))
            if name == 'drops_cu': marker(ctx, 420, FLOOR - 30, 1, 'നനഞ്ഞ തുള്ളികൾ', prog(lt_, 0.4, 0.3))
            if name == 'drops_rack': marker(ctx, 740, FLOOR - 40, 2, 'നേരെ സ്വിച്ചിലേക്ക്', prog(lt_, 0.4, 0.3))
            if name == 'ticket_fall' and lt_ > 1.8: marker(ctx, 1060, F - 40, 1, 'ബസ് ടിക്കറ്റ്', prog(lt_, 1.8, 0.3))
            if name == 'cake_cu': marker(ctx, COUNTER[0] + 120, COUNTER[1] - 30, 1, 'പ്ലം കേക്ക്', prog(lt_, 0.4, 0.3))
            if name == 'bak_staff2':
                for k, x in (('R', 640), ('D', 260), ('J', 1050), ('S', 1450)):
                    nm = {'R': 'രേഷ്മ', 'D': 'നിധിൻ', 'J': 'ജോയ്', 'S': 'ഷാജി'}[k]
                    rrect(ctx, x - 90, 330, 180, 56, 12); ctx.set_source_rgba(0.03, 0.03, 0.08, 0.85); ctx.fill(); text(ctx, nm, x, 370, 34, '#ffd23f')
        pos = {p[0]: p[1] for p in people}
        def fc(k, z=3.0): return fcam(k, pos.get(k, 960), z, F + (6 if k == 'M' else 0))
        cams = {'bak_busy': [(960, 540, 1.0), (1000, 560, 1.15)], 'cake_cu': [(COUNTER[0] + 230, COUNTER[1] + 100, 2.6)], 'bak_staff': [(860, 600, 1.2)],
                'bak_staff2': [(860, 560, 1.05)], 'fb_oven': [(1200, 600, 1.4)], 'oven_cu': [(OVEN[0] + OVEN[2]/2, OVEN[1] + 80, 4.0)],
                'dark_enter': [(800, 600, 1.2)], 'bak_arrive': [(900, 600, 1.2)], 'meenu_cu': [fc('M'), fc('M', 2.3)], 'bak_two': [(760, 620, 1.5)],
                'joy_cu': [fc('J'), fc('J', 2.3)], 'backdoor_cu': [(BACKDOOR[0] + 120, BACKDOOR[1] + 250, 2.4)], 'arjun_cu': [fc('A'), fc('A', 2.3)],
                'arjun_note': [fc('A', 2.2)], 'bak_oven': [(1300, 560, 1.4)], 'oven_screen': [(OVEN[0] + OVEN[2]/2, OVEN[1] + 80, 4.2)], 'shaji_cu': [fc('S'), fc('S', 2.3)],
                'bak_drops': [(800, 700, 1.3)], 'drops_cu': [(420, FLOOR + 20, 4.0)], 'drops_rack': [(720, 820, 2.2)], 'switch_cu': [(SWITCH[0] + 48, SWITCH[1] + 75, 4.5)],
                'nithin_give': [(950, 600, 1.4)], 'phone_hand': [(1000, 640, 2.4)], 'bak_reshma': [(1000, 600, 1.4)], 'ticket_fall': [(1080, 820, 2.4)],
                'reshma_cu': [fc('R'), fc('R', 2.3)], 'point_wide': [(960, 600, 1.1), (1100, 620, 1.5)], 'reshma_shock': [fc('R')],
                'fb_reshma_door': [(600, 620, 1.3)], 'flour_bin': [(500, 760, 1.8)], 'reshma_down': [fc('R', 2.6), (1000, 620, 1.3)], 'bak_group': [(960, 600, 1.1)],
                'police_away': [(800, 600, 1.2)], 'end_three': [(1000, 620, 1.3)], 'joy_happy': [fc('J', 2.8)], 'meenu_end': [fc('M')], 'arjun_smile': [fc('A')]}[name]
        return d, cams
    # ----- line-up
    if name.startswith('lineup') or name.startswith('sus_') or name in ('replay_four', 'who_card'):
        po = {}; foc = b.get('focus')
        if foc == 'S': po['S'] = dict(expr='smile', arm_l='notebook')
        if foc == 'R': po['R'] = dict(expr='smile', arm_l='hip')
        if foc == 'D': po['D'] = dict(expr='neutral', arm_r='hold', hold_prop='phone')
        if foc == 'V': po['V'] = dict(expr='neutral', arm_l='hip')
        def d(ctx):
            lineup_world(ctx, t, b, focus=foc if name.startswith('sus_') else None, poses=po)
            if name in ('replay_four', 'who_card'):
                for i, k in enumerate(('S', 'R', 'D', 'V')): text(ctx, '?', LX[k], 200 + 10*math.sin(t*3 + i), 110, '#ffd23f', alpha=prog(bt, 0.3 + i*0.3, 0.3) if name == 'replay_four' else 1.0)
        cams = {'lineup_wide': [(960, 560, 1.0)], 'lineup_pan': [(500, 600, 1.6), (1400, 600, 1.6)],
                'sus_s': [lineup_head_cam('S', 2.4), lineup_head_cam('S', 1.6)], 'sus_r': [lineup_head_cam('R', 2.4), lineup_head_cam('R', 1.6)],
                'sus_d': [lineup_head_cam('D', 2.4), lineup_head_cam('D', 1.6)], 'sus_v': [lineup_head_cam('V', 2.4), lineup_head_cam('V', 1.6)],
                'replay_four': [(960, 560, 1.0)], 'who_card': [(960, 560, 1.0)]}[name]
        return d, cams
    cards = {
        'title': lambda ctx: title_card(ctx, t, lt_), 'fb_office': lambda ctx: cash_card(ctx, t, lt_), 'four_reveal': lambda ctx: keys_card(ctx, t, lt_, b),
        'q_oven': lambda ctx: oven_card(ctx, t, lt_, 'q'), 'oven_math': lambda ctx: oven_card(ctx, t, lt_, 'math'), 'oven_math2': lambda ctx: oven_card(ctx, t, lt_, 'math2'),
        'q_drops': lambda ctx: drops_card(ctx, t, lt_, 'q'), 'drops_explain': lambda ctx: drops_card(ctx, t, lt_, 'explain'), 'drops_explain2': lambda ctx: drops_card(ctx, t, lt_, 'explain2'),
        'key_card': lambda ctx: keys_card(ctx, t, lt_, b), 'out_two': lambda ctx: out_two_card(ctx, t, lt_),
        'app_cu': lambda ctx: app_card(ctx, t, lt_, 'cu'), 'q_app': lambda ctx: app_card(ctx, t, lt_, 'q'), 'app_explain': lambda ctx: app_card(ctx, t, lt_, 'explain'),
        'map_card': lambda ctx: map_card(ctx, t, lt_, 'show'), 'map_explain': lambda ctx: map_card(ctx, t, lt_, 'explain'), 'out_card': lambda ctx: out_card(ctx, t, lt_),
        'ticket_cu': lambda ctx: ticket_card(ctx, t, lt_, 'cu'), 'q_ticket': lambda ctx: ticket_card(ctx, t, lt_, 'q'), 'ticket_explain': lambda ctx: ticket_card(ctx, t, lt_, 'explain'),
        'ticket_time': lambda ctx: ticket_card(ctx, t, lt_, 'time'),
        'recap': lambda ctx: recap_card(ctx, t, lt_, b), 'recap_1': lambda ctx: recap_card(ctx, t, lt_, b, 3), 'recap_2': lambda ctx: recap_card(ctx, t, lt_, b, 0),
        'recap_3': lambda ctx: recap_card(ctx, t, lt_, b, 1), 'flour_reveal': lambda ctx: flour_card(ctx, t, lt_), 'end_card': lambda ctx: end_card(ctx, t, lt_),
    }
    return cards[name], None
