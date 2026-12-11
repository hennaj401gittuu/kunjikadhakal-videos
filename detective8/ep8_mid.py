# ================================================================== episode 8 cast / props / worlds / cards
def ftext(ctx, s, x, y, size, col='#ffffff', maxw=1700, alpha=1.0, stroke=None, sw=None):
    while size > 14 and text_w(ctx, s, size) > maxw: size *= 0.93
    return text(ctx, s, x, y, size, col, alpha=alpha, stroke=stroke, sw=sw)

MADHAVAN = dict(name='MADHAVAN', h=0.92, sex='m', skin='#b07a50', hair='#e8e6e0', hairstyle='receding', stache='thick_grey', beard=None,
                top='work', top_col='#f6f4ec', shirt='#f6f4ec', bottom='mundu', bot_col='#f4f1e8', border='#d8a83a', shoe='chappal_blue',
                hat=None, glasses=None, build=1.12, tilak=True)
VELAPPAN = dict(name='VELAPPAN', h=0.96, sex='m', skin='#7e4a2a', hair='#15110e', hairstyle='short', stache='thick_grey', beard='short',
                top='work', top_col='#b8502e', shirt='#b8502e', bottom='mundu', bot_col='#e8e0c8', border='#7a5a2a', shoe='barefoot',
                hat=None, glasses=None, build=1.18, towel=True)
SIVAN = dict(name='SIVAN', h=0.93, sex='m', skin='#9a6440', hair='#15110e', hairstyle='curly', stache='neat', beard=None,
             top='work', top_col='#f4f0e4', shirt='#f4f0e4', bottom='mundu', bot_col='#f4f1e8', border='#c8302a', shoe='barefoot',
             hat=None, glasses=None, build=1.0, tilak=True)
SUMATHI = dict(name='SUMATHI', h=0.84, sex='f', skin='#c48a5c', hair='#120e0c', hairstyle='bun', stache=None, beard=None,
               top='saree', top_col='#2a6aa8', shirt='#e8b830', bottom='saree', bot_col='#2a6aa8', border='#e8b830', shoe='flat_sandal',
               hat=None, glasses=None, build=0.95)
PRAKASH = dict(name='PRAKASH', h=0.98, sex='m', skin='#c08a60', hair='#15110e', hairstyle='short', stache='light', beard=None,
               top='work', top_col='#9ab8e0', shirt='#9ab8e0', bottom='trousers', bot_col='#3a3a48', shoe='leather_black',
               hat=None, glasses=None, build=0.95)
SPEC.update({'A': ARJUN, 'M': MEENU, 'D': MADHAVAN, 'V': VELAPPAN, 'S': SIVAN, 'U': SUMATHI, 'R': PRAKASH, 'P': POLICE})
SE = 0.42   # yard people scale
F = FLOOR + 10

_orig_prop = chars.draw_prop
def my_prop(ctx, prop, x, y, hh, f, side, t):
    if prop == 'nbox':          # red velvet box for the nettipattam
        ctx.save(); ctx.translate(x, y - hh*0.15)
        rrect(ctx, -hh*0.5, -hh*0.3, hh*1.0, hh*0.55, hh*0.05); ctx.set_source(lin(ctx, 0, -hh*0.3, 0, hh*0.25, [(0, '#b8202a'), (1, '#6a0a14')])); ctx.fill_preserve(); outline(ctx, 1.5, 0.5)
        ctx.rectangle(-hh*0.5, -hh*0.08, hh*1.0, hh*0.05); ctx.set_source_rgba(*hexc('#e8c040')); ctx.fill(); ctx.restore()
    elif prop == 'ledger':
        ctx.save(); ctx.translate(x, y - hh*0.15); ctx.rotate(0.1*f)
        rrect(ctx, -hh*0.32, -hh*0.42, hh*0.64, hh*0.8, hh*0.04); ctx.set_source_rgba(*hexc('#2a3a7a')); ctx.fill_preserve(); outline(ctx, 1.5, 0.5)
        ctx.rectangle(-hh*0.32, -hh*0.42, hh*0.1, hh*0.8); ctx.set_source_rgba(*hexc('#c8302a')); ctx.fill(); ctx.restore()
    elif prop == 'stick':       # curved chenda stick
        ctx.save(); ctx.translate(x, y); ctx.rotate(-0.6*f)
        ctx.move_to(0, 0); ctx.curve_to(hh*0.1, -hh*0.3, hh*0.3, -hh*0.6, hh*0.2, -hh*0.95); ctx.set_source_rgba(*hexc('#8a5a2a')); ctx.set_line_width(hh*0.07); ctx.stroke(); ctx.restore()
    elif prop == 'palm':        # palm-leaf bundle for the elephant
        ctx.save(); ctx.translate(x, y)
        for k in range(6):
            ctx.move_to(0, 0); ctx.curve_to(f*hh*0.4, -hh*0.2 - k*hh*0.06, f*hh*0.9, -hh*0.1 - k*hh*0.05, f*hh*1.3, hh*0.1 - k*hh*0.08)
            ctx.set_source_rgba(*hexc('#3a8a2a' if k % 2 else '#2a6a1e')); ctx.set_line_width(hh*0.06); ctx.stroke()
        ctx.restore()
    elif prop == 'lock':
        padlock(ctx, x, y - hh*0.1, hh/260, broken=True)
    elif prop == 'chainh':      # chain end held in the hand
        ctx.save(); ctx.translate(x, y)
        for k in range(7):
            ellipse(ctx, f*k*hh*0.13, hh*0.04*math.sin(t*6 + k), hh*0.08, hh*0.045); ctx.set_source_rgba(*hexc('#5a5e66')); ctx.set_line_width(hh*0.03); ctx.stroke()
        ctx.restore()
    elif prop == 'parasol':
        bgs8.parasol_closed(ctx, x, y + hh*0.6, hh*1.6, '#c8202a', 0.55*hh/120)
    else: _orig_prop(ctx, prop, x, y, hh, f, side, t)
chars.draw_prop = my_prop

_orig_head = chars.head
def my_head(ctx, spec, g, pose, t):
    rx, ry, hc = g['rx'], g['ry'], g['hc']
    _orig_head(ctx, spec, g, pose, t)
    if spec.get('tilak'):      # sandal-paste stripe on the forehead
        ctx.save(); rrect(ctx, -rx*0.07, hc - ry*0.62, rx*0.14, ry*0.32, rx*0.05); ctx.set_source_rgba(*hexc('#f0d890', 0.95)); ctx.fill()
        ctx.arc(0, hc - ry*0.36, rx*0.06, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#c8202a')); ctx.fill(); ctx.restore()
    if spec.get('towel'):      # thorthu on the shoulder
        ctx.save(); ctx.translate(-rx*1.6, hc + ry*1.75); ctx.rotate(0.2)
        rrect(ctx, -rx*0.35, 0, rx*0.7, ry*2.2, rx*0.1); ctx.set_source_rgba(*hexc('#e8e0c8')); ctx.fill()
        for k in range(3): ctx.rectangle(-rx*0.35, ry*(0.3 + k*0.25), rx*0.7, ry*0.07); ctx.set_source_rgba(*hexc('#c8302a')); ctx.fill()
        ctx.restore()
chars.head = my_head

# ------------------------------------------------------------------ props
def nett(ctx, x, y, s=1.0, glow_=0.0, t=0.0):
    """golden nettipattam (elephant forehead caparison); (x, y) = top centre, ~420 tall at s=1"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if glow_ > 0: glow(ctx, 0, 200, 330, (1, 0.85, 0.35), 0.45*glow_)
    def outline_path(m):
        ctx.move_to(-130*m, 0); ctx.curve_to(-40*m, -26*m, 40*m, -26*m, 130*m, 0)
        ctx.line_to(110*m, 140*m); ctx.curve_to(90*m, 260*m, 50*m, 340*m, 0, 420*m); ctx.curve_to(-50*m, 340*m, -90*m, 260*m, -110*m, 140*m); ctx.close_path()
    outline_path(1.06); ctx.set_source(lin(ctx, -140, 0, 140, 0, [(0, '#5a0a10'), (0.5, '#b8202a'), (1, '#4a0a0e')])); ctx.fill()
    outline_path(1.0); ctx.set_source(lin(ctx, -130, 0, 130, 420, [(0, '#c89018'), (0.35, '#fff0a0'), (0.6, '#e8b830'), (1, '#8a5a10')])); ctx.fill()
    ctx.save(); outline_path(1.0); ctx.clip()
    rows = [(30, 7), (80, 7), (130, 6), (180, 5), (228, 5), (275, 4), (320, 3), (362, 2)]
    for (yy, n) in rows:
        wid = {7: 210, 6: 190, 5: 160, 4: 120, 3: 84, 2: 50}[n]
        for k in range(n):
            xx = -wid/2 + wid*k/max(1, n - 1)
            ctx.arc(xx, yy, 15, 0, 2*math.pi); ctx.set_source(rad(xx - 5, yy - 5, 1, 16, [(0, (1, 0.98, 0.8, 1)), (0.6, (0.95, 0.75, 0.2, 1)), (1, (0.55, 0.35, 0.05, 1))])); ctx.fill()
    ctx.restore()
    # central crescent + red stone boss
    ctx.arc(0, 150, 46, 0.15*math.pi, 0.85*math.pi); ctx.set_source_rgba(*hexc('#fff6c0')); ctx.set_line_width(12); ctx.stroke()
    ctx.arc(0, 120, 22, 0, 2*math.pi); ctx.set_source(rad(-6, 114, 2, 24, [(0, (1, 0.5, 0.5, 1)), (1, (0.6, 0.02, 0.08, 1))])); ctx.fill()
    for k in range(5):   # tassel bells at the top edge
        xx = -100 + k*50; ctx.move_to(xx, -12); ctx.line_to(xx, -46); ctx.set_source_rgba(*hexc('#e8c040')); ctx.set_line_width(4); ctx.stroke()
        ctx.arc(xx, -52, 9, 0, 2*math.pi); ctx.set_source(rad(xx - 3, -55, 1, 10, [(0, (1, 0.95, 0.7, 1)), (1, (0.7, 0.5, 0.1, 1))])); ctx.fill()
    if glow_ > 0 and (t*2.5) % 1 < 0.5:
        for (sx, sy) in ((-70, 60), (60, 200), (-20, 300)):
            ctx.move_to(sx - 16, sy); ctx.line_to(sx + 16, sy); ctx.move_to(sx, sy - 16); ctx.line_to(sx, sy + 16)
            ctx.set_source_rgba(1, 1, 1, 0.95); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def elephant8(ctx, x, y, s, face=1, t=0.0, gold=False, scared=0.0, chain=True, parasol=False):
    """temple tusker, side view, feet on y, facing face (+1 right). scared 0..1 raises the trunk (trumpet)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s*face, s)
    sw = 6*math.sin(t*1.5 + x*0.01) + scared*8*math.sin(t*14)
    ellipse(ctx, 0, 4, 250, 26); ctx.set_source_rgba(0, 0, 0, 0.28); ctx.fill()
    body = '#5e5a5c'
    for k, (lx, dk_) in enumerate(((-150, 0.25), (110, 0.25), (-100, 0.0), (160, 0.0))):
        rrect(ctx, lx - 40, -240, 80, 240, 28); ctx.set_source(lin(ctx, lx - 40, 0, lx + 40, 0, [(0, dk(body, 0.2 + dk_)), (0.5, lt(body, 0.12 - dk_)), (1, dk(body, 0.38 + dk_))])); ctx.fill()
        for j in range(3): ctx.move_to(lx - 30, -40 - j*50); ctx.curve_to(lx - 10, -34 - j*50, lx + 10, -34 - j*50, lx + 30, -40 - j*50); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.set_line_width(2); ctx.stroke()
        for nx in (-20, 0, 20): ctx.arc(lx + nx, -6, 8, math.pi, 2*math.pi); ctx.set_source_rgba(0.9, 0.88, 0.82, 0.85); ctx.fill()
    ellipse(ctx, 0, -310, 240, 160); ctx.set_source(rad(-60, -400, 20, 320, [(0, hexc(lt(body, 0.28))), (0.7, hexc(body)), (1, hexc(dk(body, 0.35)))])); ctx.fill()
    for j in range(5):   # skin wrinkles
        ctx.move_to(-150 + j*55, -200); ctx.curve_to(-140 + j*55, -260, -150 + j*55, -320, -135 + j*55, -380); ctx.set_source_rgba(0, 0, 0, 0.08); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(-235, -310); ctx.curve_to(-262, -270, -270, -230, -262, -190); ctx.set_source_rgba(*hexc(dk(body, 0.3))); ctx.set_line_width(10); ctx.stroke()
    ctx.move_to(-262, -190); ctx.line_to(-270, -165); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.set_line_width(6); ctx.stroke()
    # head
    ellipse(ctx, 215, -400, 125, 125); ctx.set_source(rad(185, -450, 10, 155, [(0, hexc(lt(body, 0.28))), (1, hexc(dk(body, 0.28)))])); ctx.fill()
    ellipse(ctx, 200, -500, 70, 34); ctx.set_source(rad(195, -510, 5, 70, [(0, hexc(lt(body, 0.3))), (1, hexc(dk(body, 0.1)))])); ctx.fill()   # domed forehead
    # trunk: hangs down, or curls up when scared
    if scared > 0.3:
        ctx.move_to(300, -380); ctx.curve_to(380, -420, 420 + sw, -520, 380 + sw, -600); ctx.curve_to(355 + sw, -630, 330 + sw, -610, 345 + sw, -585)
    else:
        ctx.move_to(295, -380); ctx.curve_to(345, -300, 338 + sw, -170, 305 + sw, -70)
    ctx.set_source_rgba(*hexc(dk(body, 0.08))); ctx.set_line_width(58); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke_preserve()
    ctx.set_source_rgba(0, 0, 0, 0.12); ctx.set_line_width(4); ctx.set_dash([4, 14]); ctx.stroke(); ctx.set_dash([])
    if scared > 0.3:   # open mouth
        ellipse(ctx, 270, -310, 26, 18); ctx.set_source_rgba(*hexc('#a84a5a')); ctx.fill()
    # tusk
    ctx.move_to(262, -318); ctx.curve_to(305, -262, 340, -252, 385, -280); ctx.set_source_rgba(*hexc('#f6efdc')); ctx.set_line_width(20); ctx.stroke()
    ctx.move_to(270, -310); ctx.curve_to(305, -268, 335, -262, 375, -282); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(5); ctx.stroke()
    # ear (flaps; spread when scared)
    spread = 30*scared + 6*math.sin(t*2)
    ctx.move_to(150, -480); ctx.curve_to(50 - spread, -500 - spread*0.5, 20 - spread, -340, 85, -260); ctx.curve_to(130, -240, 175, -300, 175, -370); ctx.close_path()
    ctx.set_source(lin(ctx, 20, 0, 175, 0, [(0, dk(body, 0.32)), (1, lt(body, 0.06))])); ctx.fill()
    for k in range(3): ctx.move_to(70 - k*10, -430 + k*50); ctx.curve_to(110, -420 + k*50, 140, -410 + k*50, 160, -400 + k*50); ctx.set_source_rgba(0, 0, 0, 0.1); ctx.set_line_width(2); ctx.stroke()
    # eye
    ctx.arc(258, -432, 10, 0, 2*math.pi); ctx.set_source_rgba(0.05, 0.05, 0.05, 1); ctx.fill()
    ctx.arc(261, -435, 3.5, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ctx.move_to(240, -448); ctx.curve_to(255, -455 - 6*scared, 270, -452 - 6*scared, 280, -442); ctx.set_source_rgba(0, 0, 0, 0.4); ctx.set_line_width(3); ctx.stroke()
    if gold:
        ctx.save(); ctx.translate(262, -540); ctx.rotate(0.22); ctx.scale(0.62, 0.62); nett(ctx, 0, 0, 1.0, 0.0, t); ctx.restore()
        ctx.move_to(-170, -455); ctx.curve_to(-60, -482, 60, -482, 150, -455); ctx.set_source_rgba(*hexc('#e8b830')); ctx.set_line_width(14); ctx.stroke()
        for k in range(8): ctx.arc(-150 + k*42, -440, 7, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#c8202a' if k % 2 else '#e8b830')); ctx.fill()
    if chain:   # chain from the front-left leg to the post
        for k in range(9):
            ellipse(ctx, 160 + k*14, -18 + 3*math.sin(t*2 + k), 9, 5); ctx.set_source_rgba(*hexc('#4a4e56')); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    if parasol:
        px = x + face*s*40; py = y - s*560
        ctx.save(); ctx.translate(px, py)
        ctx.rectangle(-4, -10, 8, 140*s); ctx.set_source_rgba(*hexc('#8a5a2a')); ctx.fill()
        ctx.move_to(-140*s, 0); ctx.curve_to(-120*s, -110*s, 120*s, -110*s, 140*s, 0); ctx.close_path()
        ctx.set_source(lin(ctx, -140*s, 0, 140*s, 0, [(0, '#8a0a14'), (0.5, '#e8303a'), (1, '#7a0a10')])); ctx.fill()
        for k in range(13):
            xx = -132*s + k*22*s; ctx.move_to(xx, 0); ctx.line_to(xx, 34*s); ctx.set_source_rgba(*hexc('#f8d040')); ctx.set_line_width(4); ctx.stroke()
            ctx.arc(xx, 38*s, 4*s, 0, 2*math.pi); ctx.fill()
        ctx.restore()

def padlock(ctx, x, y, s=1.0, broken=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if broken:
        ctx.save(); ctx.translate(30, -70); ctx.rotate(0.7)
        ctx.arc(0, 0, 40, math.pi, 2*math.pi); ctx.set_source(lin(ctx, -40, 0, 40, 0, [(0, '#6a6e76'), (0.5, '#d8dce2'), (1, '#5a5e66')])); ctx.set_line_width(16); ctx.stroke(); ctx.restore()
    else:
        ctx.arc(0, -70, 40, math.pi, 2*math.pi); ctx.set_source(lin(ctx, -40, 0, 40, 0, [(0, '#6a6e76'), (0.5, '#d8dce2'), (1, '#5a5e66')])); ctx.set_line_width(16); ctx.stroke()
        ctx.move_to(-40, -70); ctx.line_to(-40, -40); ctx.move_to(40, -70); ctx.line_to(40, -40); ctx.stroke()
    rrect(ctx, -62, -46, 124, 110, 16); ctx.set_source(lin(ctx, -62, 0, 62, 0, [(0, '#8a6a18'), (0.4, '#f8d878'), (1, '#6a4a10')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.5)
    ctx.arc(0, 0, 10, 0, 2*math.pi); ctx.set_source_rgba(0.15, 0.1, 0.05, 1); ctx.fill(); ctx.rectangle(-4, 0, 8, 26); ctx.fill()
    if broken:   # dents + cracks
        for (dx, dy) in ((-30, -20), (24, 30), (-10, 40)):
            ellipse(ctx, dx, dy, 12, 7); ctx.set_source_rgba(0.3, 0.2, 0.05, 0.5); ctx.fill()
        ctx.move_to(40, -46); ctx.line_to(22, -10); ctx.line_to(36, 14); ctx.set_source_rgba(0.2, 0.12, 0.04, 0.9); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def stone(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 4, 90, 16); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    ctx.move_to(-80, 0); ctx.curve_to(-90, -60, -30, -100, 20, -90); ctx.curve_to(80, -80, 95, -30, 80, 0); ctx.close_path()
    ctx.set_source(rad(-20, -70, 5, 110, [(0, (0.75, 0.72, 0.68, 1)), (1, (0.35, 0.33, 0.32, 1))])); ctx.fill()
    for k in range(6):
        ctx.arc(-40 + k*15, -40 + (k % 3)*12, 3, 0, 2*math.pi); ctx.set_source_rgba(0.2, 0.2, 0.2, 0.4); ctx.fill()
    ctx.restore()

def wbox(ctx, x, y, s=1.0, state='closed', t=0.0):
    """old wooden box, bottom centre (x, y). state: closed | open | full (open, nettipattam inside)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 4, 130, 14); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    if state in ('open', 'full'):
        ctx.move_to(-115, -120); ctx.line_to(115, -120); ctx.line_to(100, -230); ctx.line_to(-100, -230); ctx.close_path()
        ctx.set_source(lin(ctx, 0, -230, 0, -120, [(0, '#8a5a30'), (1, '#5a3a1e')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
        ctx.rectangle(-108, -126, 216, 14); ctx.set_source_rgba(0.1, 0.05, 0.02, 0.9); ctx.fill()
        if state == 'full':
            glow(ctx, 0, -130, 150, (1, 0.85, 0.35), 0.7)
            ctx.save(); ctx.rectangle(-108, -200, 216, 90); ctx.clip(); nett(ctx, 0, -175, 0.42, 0.0, t); ctx.restore()
        else:
            ctx.rectangle(-108, -126, 216, 10); ctx.set_source_rgba(*hexc('#8a1a2a')); ctx.fill()   # empty red velvet lining
    rrect(ctx, -120, -120, 240, 120, 8); ctx.set_source(lin(ctx, -120, -120, 120, 0, [(0, '#9a6a3a'), (1, '#4a2c16')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.55)
    for k in range(1, 3): ctx.rectangle(-120, -120 + k*40, 240, 3); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    for (cx, cy) in ((-120, -120), (100, -120), (-120, -20), (100, -20)):
        ctx.rectangle(cx, cy, 20, 20); ctx.set_source(lin(ctx, cx, cy, cx + 20, cy + 20, [(0, '#f8d878'), (1, '#8a6a18')])); ctx.fill()
    if state == 'closed':
        ctx.move_to(-122, -122); ctx.line_to(122, -122); ctx.line_to(110, -150); ctx.line_to(-110, -150); ctx.close_path()
        ctx.set_source(lin(ctx, 0, -150, 0, -122, [(0, '#a8784a'), (1, '#6a4428')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
        rrect(ctx, -14, -132, 28, 26, 4); ctx.set_source_rgba(*hexc('#c8a040')); ctx.fill()
    ctx.restore()

def door_leaf(ctx, rect, state='closed', t=0.0, inside=False):
    """door leaf in its frame. state: closed (locked) | open (ajar, broken lock lying below)"""
    x, y, w_, h_ = rect
    if state == 'closed':
        ctx.rectangle(x, y, w_, h_); ctx.set_source(lin(ctx, x, 0, x + w_, 0, [(0, '#7a4a28'), (0.5, '#9a6a3a'), (1, '#6a3a20')])); ctx.fill()
        for k in range(3): rrect(ctx, x + 18, y + 20 + k*h_/3, w_ - 36, h_/3 - 30, 8); ctx.set_source_rgba(0, 0, 0, 0.14); ctx.set_line_width(4); ctx.stroke()
        if not inside:
            ctx.rectangle(x + w_ - 40, y + h_*0.45, 60, 14); ctx.set_source_rgba(*hexc('#4a4e56')); ctx.fill()
            padlock(ctx, x + w_ - 4, y + h_*0.45 + 70, 0.42*w_/160)
    else:
        lightc = (1, 0.92, 0.75) if not inside else (1, 0.95, 0.85)
        ctx.rectangle(x, y, w_, h_); ctx.set_source_rgba(*lightc, 0.9 if inside else 0.35); ctx.fill()
        if inside: glow(ctx, x + w_/2, y + h_*0.6, w_*1.4, (1, 0.9, 0.7), 0.25)
        ctx.move_to(x, y); ctx.line_to(x + w_*0.28, y + h_*0.06); ctx.line_to(x + w_*0.28, y + h_*0.94); ctx.line_to(x, y + h_); ctx.close_path()
        ctx.set_source(lin(ctx, x, 0, x + w_*0.28, 0, [(0, '#5a3a1e'), (1, '#8a5a32')])); ctx.fill()

def chenda(ctx, x, y, s=1.0, t=0.0, hit=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -60, -200, 120, 200, 20); ctx.set_source(lin(ctx, -60, 0, 60, 0, [(0, '#6a3a1a'), (0.5, '#b8783a'), (1, '#5a2a10')])); ctx.fill()
    for k in range(8): ctx.move_to(-60, -190 + k*25); ctx.line_to(60, -170 + k*25); ctx.set_source_rgba(*hexc('#e8d8b0', 0.7)); ctx.set_line_width(3); ctx.stroke()
    ellipse(ctx, 0, -200, 62, 16); ctx.set_source_rgba(*hexc('#f0e6cc')); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    if hit > 0:
        for k in range(3): ctx.arc(0, -200, 30 + k*25 + hit*20, math.pi*1.1, math.pi*1.9); ctx.set_source_rgba(1, 1, 1, 0.5*(1 - k*0.3)); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()

FW_COLS = ['#ff3a4a', '#3aff6a', '#ffd23f', '#4ac8ff', '#ff6af0']
def fireworks(ctx, t, kind='white', x0=0, x1=W, y0=80, y1=520, n=6, seed=1, a=1.0):
    """sound-cracker rehearsal = white flashes + smoke only; 'colour' = coloured amittu shells"""
    rnd = random.Random(seed)
    for k in range(n):
        per = rnd.uniform(1.3, 2.2); ph = rnd.random()*per
        cyc = int((t + ph)/per); lt2 = ((t + ph) % per)/per
        r2 = random.Random(seed*100 + k*7 + cyc)
        x = r2.uniform(x0, x1); y = r2.uniform(y0, y1)
        if kind == 'white':
            if lt2 < 0.5:
                q = 1 - lt2/0.5
                glow(ctx, x, y, 140 + 120*(1 - q), (1, 1, 0.95), 0.75*q*a)
                for j in range(10):
                    an = j/10*2*math.pi; rr = 30 + 50*(1 - q)
                    ctx.move_to(x + math.cos(an)*10, y + math.sin(an)*10); ctx.line_to(x + math.cos(an)*rr, y + math.sin(an)*rr)
                ctx.set_source_rgba(1, 1, 1, 0.9*q*a); ctx.set_line_width(3); ctx.stroke()
            ctx.arc(x, y + 20*lt2, 40 + 60*lt2, 0, 2*math.pi); ctx.set_source_rgba(0.7, 0.7, 0.75, 0.18*(1 - lt2)*a); ctx.fill()
        else:
            col = hexc(r2.choice(FW_COLS))[:3]; rr = 40 + 180*min(1, lt2*1.6); q = 1 - lt2
            glow(ctx, x, y, rr*1.2, col, 0.35*q*a)
            for j in range(26):
                an = j/26*2*math.pi
                ctx.move_to(x + math.cos(an)*rr*0.75, y + math.sin(an)*rr*0.75 + 30*lt2*lt2); ctx.line_to(x + math.cos(an)*rr, y + math.sin(an)*rr + 40*lt2*lt2)
            ctx.set_source_rgba(*col, 0.95*q*a); ctx.set_line_width(4); ctx.stroke()

def crowd(ctx, y, t, n=40, seed=2, dark=True):
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(-20, W + 20); yy = y + rnd.uniform(0, 70); s_ = rnd.uniform(0.8, 1.2)
        col = (0.03, 0.03, 0.06) if dark else (0.2, 0.15, 0.2)
        ellipse(ctx, x, yy - 60*s_, 22*s_, 26*s_); ctx.set_source_rgba(*col, 1); ctx.fill()
        rrect(ctx, x - 40*s_, yy - 34*s_, 80*s_, 120*s_, 30*s_); ctx.fill()

def stamp(ctx, lab, x=1740, y=90):
    w = text_w(ctx, lab, 34) + 40; x = min(x, W - w/2 - 24)
    rrect(ctx, x - w/2, y - 40, w, 64, 12); ctx.set_source_rgba(0.03, 0.03, 0.08, 0.78); ctx.fill()
    text(ctx, lab, x, y + 6, 34, '#ffd23f')

def sepia(ctx):
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.55, 0.4, 0.2, 0.18); ctx.fill()

def nightwash(ctx, a=0.45):
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.04, 0.06, 0.2, a); ctx.fill()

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

def ear_icon(ctx, x, y, s=1.0, crossed=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(10, 60); ctx.curve_to(-50, 60, -50, -60, 0, -60); ctx.curve_to(50, -60, 55, 0, 20, 20); ctx.curve_to(5, 32, 20, 55, 10, 60)
    ctx.set_source_rgba(*hexc('#f0c8a0')); ctx.fill_preserve(); outline(ctx, 3, 0.6)
    ctx.move_to(0, -30); ctx.curve_to(25, -30, 25, 0, 5, 10); ctx.set_source_rgba(0.5, 0.3, 0.2, 0.8); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()
    if crossed: xmark(ctx, x, y, 60*s, 1.0)

def clock_face(ctx, x, y, r, hh, mm, lab=None):
    ctx.arc(x, y, r, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fbf6e6')); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#2a2a3a')); ctx.set_line_width(r*0.08); ctx.stroke()
    for k in range(12):
        a = k/12*2*math.pi; ctx.move_to(x + math.sin(a)*r*0.8, y - math.cos(a)*r*0.8); ctx.line_to(x + math.sin(a)*r*0.92, y - math.cos(a)*r*0.92)
        ctx.set_source_rgba(0.2, 0.2, 0.25, 1); ctx.set_line_width(r*0.04); ctx.stroke()
    am = mm/60*2*math.pi; ah = ((hh % 12) + mm/60)/12*2*math.pi
    ctx.move_to(x, y); ctx.line_to(x + math.sin(ah)*r*0.5, y - math.cos(ah)*r*0.5); ctx.set_line_width(r*0.09); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.move_to(x, y); ctx.line_to(x + math.sin(am)*r*0.78, y - math.cos(am)*r*0.78); ctx.set_line_width(r*0.05); ctx.stroke()
    ctx.arc(x, y, r*0.06, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#c8302a')); ctx.fill()
    if lab: ftext(ctx, lab, x, y + r + 60, 46, '#ffd23f', r*3)

def panel(ctx, x, y, w_, h_, col='#24305a', edge='#1e6ae8'):
    rrect(ctx, x, y, w_, h_, 26); ctx.set_source(lin(ctx, 0, y, 0, y + h_, [(0, col), (1, dk(col, 0.45))])); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(edge)); ctx.set_line_width(5); ctx.stroke()

# ------------------------------------------------------------------ worlds
def yard_world(ctx, t, b, mode='eve', people=(), door='closed', scared=0.0, gold=False, el=True, parasol=False):
    bgs.paint(ctx, 'yard8_' + mode)
    if mode == 'fest': fireworks(ctx, t, 'colour', 200, 1700, 60, 330, 4, seed=5, a=0.8)
    door_leaf(ctx, DOOR, door, t)
    if door == 'open': padlock(ctx, DOOR[0] + DOOR[2] + 40, DOOR[1] + DOOR[3] + 10, 0.4, broken=True)
    if el: elephant8(ctx, SHED_EL[0] + (60 if gold else 0), SHED_EL[1] + (50 if gold else 0), 1.15 if gold else 1.05, 1, t, gold=gold, scared=scared, chain=not gold, parasol=parasol)
    people_draw(ctx, t, b, people, YARD)
    if mode == 'night': nightwash(ctx, 0.12)

def room_world(ctx, t, b, mode='lit', people=(), box='closed', door='closed', stone_=False, lock_floor=False):
    bgs.paint(ctx, {'lit': 'room8', 'dark': 'room8_dark', 'dawn': 'room8_dawn'}[mode])
    door_leaf(ctx, RDOOR, door, t, inside=True)
    if lock_floor: padlock(ctx, RDOOR[0] - 70, F + 20, 0.45, broken=True)
    if stone_: stone(ctx, RDOOR[0] - 170, F + 30, 0.6)
    if box: wbox(ctx, BOX[0], BOX[1], 0.62, box, t)
    people_draw(ctx, t, b, people, F)
    if mode == 'dark': nightwash(ctx, 0.25)

def ground_world(ctx, t, b, mode='night', people=(), kind='white', drums=False):
    bgs.paint(ctx, 'ground8_' + mode)
    if mode == 'night': fireworks(ctx, t, kind, 900, 1800, 80, 420, 6, seed=3)
    if drums:
        for k in range(7):
            x = 700 + k*150; hit = abs(math.sin(t*6 + k))
            human(ctx, x, 900 + (k % 2)*20, 0.36, dict(SIVAN, name='DRUMMER', top_col='#f4f0e4', tilak=False, stache='light' if k % 2 else 'neat'), dict(face=-1, arm_r='hold', hold_prop='stick', arm_l='down'), t + k)
            chenda(ctx, x - 40, 880 + (k % 2)*20, 0.42, t, hit)
    if mode == 'night': crowd(ctx, 1030, t, 46)
    people_draw(ctx, t, b, people, 1000)

def terrace_world(ctx, t, b, people=(), colours=False):
    bgs.paint(ctx, 'terrace8')
    if colours: fireworks(ctx, t, 'colour', 900, 1700, 200, 560, 5, seed=9)
    people_draw(ctx, t, b, people, 1000)

LX = {'V': 480, 'U': 960, 'R': 1440}
LLAB = {'V': 'പാപ്പാൻ', 'U': 'കുട തുന്നുന്നയാൾ', 'R': 'ഖജാൻജി'}
LNAME = {'V': 'വേലപ്പൻ', 'U': 'സുമതി', 'R': 'പ്രകാശ്', 'S': 'ശിവൻ'}
def lineup_world(ctx, t, b, focus=None, poses=None):
    bgs.paint(ctx, 'lineup')
    poses = poses or {}
    for k in ('V', 'U', 'R'):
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
    nett(ctx, W/2 - 330, 470, 1.0*back(prog(lt_, 0.1, 0.5)) + 0.001, 1.0, t)
    text(ctx, '?', W/2 + 520, 820 + 12*math.sin(t*3), 220, '#ffd23f')
    ftext(ctx, 'ഡിറ്റക്ടീവ് അർജുൻ', W/2, 150, 50, '#f0c860', alpha=prog(lt_, 0.1, 0.4))
    s = 1 + 0.03*sprog(lt_, 0, 3)
    ctx.save(); ctx.translate(W/2 + 260, 640); ctx.scale(s, s)
    ftext(ctx, 'ആരാണ് സ്വർണ്ണ', 0, 0, 100, '#ffffff', 1000, alpha=prog(lt_, 0.2, 0.3))
    ftext(ctx, 'നെറ്റിപ്പട്ടം', 0, 130, 110, '#ffd23f', 1000, alpha=prog(lt_, 0.4, 0.3))
    ftext(ctx, 'മോഷ്ടിച്ചത്?', 0, 260, 100, '#ffffff', 1000, alpha=prog(lt_, 0.6, 0.3)); ctx.restore()

def nett_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    nett(ctx, 620, 250, 1.45*back(prog(lt_, 0.1, 0.5)) + 0.001, 1.0, t)
    ctx.save(); ctx.translate(1330, 500); sc = back(prog(lt_, 0.8, 0.4)); ctx.scale(sc + 0.001, sc + 0.001)
    ftext(ctx, '₹15 ലക്ഷം', 0, 0, 140, '#ffd23f'); ctx.restore()
    ftext(ctx, 'തനി സ്വർണ്ണം', 1330, 640, 70, '#ffffff', 800, alpha=prog(lt_, 1.4, 0.4))
    ftext(ctx, 'സ്വർണ്ണ നെറ്റിപ്പട്ടം', 1330, 300, 60, '#f0c860', 800, alpha=prog(lt_, 0.4, 0.4))

def who_card(ctx, t, lt_, b, keys, crossed=None, qmark=(), title=None, eyes=False):
    bgs.paint(ctx, 'card')
    n = len(keys); crossed = crossed or {}
    for i, k in enumerate(keys):
        x = W/2 + (i - (n - 1)/2)*(1500/max(n, 1) if n > 3 else 460)
        q = prog(lt_, 0.1 + i*0.25, 0.4)
        glow(ctx, x, 560, 260, (1, 0.9, 0.6), 0.18*q)
        if k in crossed: ctx.push_group()
        human(ctx, x, 930, 0.8, SPEC[k], dict(face=1 if x < W/2 else -1, expr='scared' if k in qmark else 'neutral'), t)
        if k in crossed: ctx.pop_group_to_source(); ctx.paint_with_alpha(0.35)
        if eyes: eye_icon(ctx, x, 230, 1.1*back(q) + 0.001)
        rrect(ctx, x - 190, 950, 380, 96, 14); ctx.set_source_rgba(0.05, 0.05, 0.12, 0.9); ctx.fill()
        text(ctx, LNAME[k], x, 992, 36, '#ffffff'); ftext(ctx, LLAB.get(k, 'ചെണ്ട പ്രമാണി'), x, 1032, 28, '#ffd23f', 360)
        if k in crossed: xmark(ctx, x, 560, 120, crossed[k])
        if k in qmark: text(ctx, '?', x, 230 + 10*math.sin(t*3 + i), 140, '#ffd23f')
    if title: ftext(ctx, title, W/2, 120, 60, '#ffffff', 1600)

def lock_card(ctx, t, lt_, mode):
    """q | explain | explain2"""
    bgs.paint(ctx, 'card_blue')
    if mode == 'q':
        glow(ctx, 560, 560, 380, (0.6, 0.8, 1), 0.15)
        padlock(ctx, 520, 600, 2.4, broken=True); stone(ctx, 760, 900, 1.5)
        marker(ctx, 380, 360, 1, 'ഇടിച്ച് പൊട്ടിച്ചു', prog(lt_, 0.5, 0.3), -1)
        panel(ctx, 1060, 260, 720, 520)
        ear_icon(ctx, 1260, 440, 1.6, crossed=lt_ > 0.8)
        ftext(ctx, 'ആരും ഒന്നും', 1560, 420, 54, '#ffffff', 400); ftext(ctx, 'കേട്ടില്ല!', 1560, 500, 60, '#ff8a7a', 400)
        clock_face(ctx, 1420, 650, 80, 0, 0); text(ctx, '?', 1420, 680, 90, '#c8302a')
    elif mode == 'explain':
        panel(ctx, 120, 200, 820, 640, '#3a2a10', '#ffd23f')
        fireworks(ctx, t, 'white', 200, 860, 260, 520, 4, seed=11)
        ftext(ctx, 'ഠോ! ഠോ!', 530, 720, 120, '#ffffff', 700)
        ftext(ctx, 'വെടിക്കെട്ട് – വലിയ ശബ്ദം', 530, 800, 40, '#ffd23f', 760)
        panel(ctx, 980, 200, 820, 640)
        padlock(ctx, 1300, 600, 1.3, broken=lt_ > 1.5); stone(ctx, 1540, 520 + 30*abs(math.sin(t*6)), 0.9)
        ftext(ctx, 'ടക്...', 1600, 700, 60, '#9ab0d0', 300)
        ftext(ctx, 'കല്ലിന്റെ ചെറിയ ശബ്ദം', 1390, 800, 40, '#ffffff', 760)
        ftext(ctx, 'ഒരേ സമയം!', W/2, 960, 70, '#2ad06a', alpha=prog(lt_, 1.2, 0.4))
    else:
        ftext(ctx, 'ഇന്നലെ രാത്രി', W/2, 140, 64, '#ffffff')
        ctx.move_to(200, 560); ctx.line_to(1720, 560); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(8); ctx.stroke()
        for i, (x, hh, mm, lab, col) in enumerate(((330, 8, 0, 'പെട്ടി ഒളിപ്പിച്ചു', '#4ac8ff'), (960, 11, 30, 'വെടിക്കെട്ട് + മോഷണം', '#ff6a5a'), (1590, 6, 0, 'മോഷണം കണ്ടു', '#ffd23f'))):
            q = prog(lt_, 0.2 + i*0.5, 0.4)
            ctx.arc(x, 560, 22, 0, 2*math.pi); ctx.set_source_rgba(*hexc(col, q)); ctx.fill()
            if q > 0: clock_face(ctx, x, 380, 110*back(q) + 0.001, hh, mm)
            ftext(ctx, lab, x, 680, 42, col, 520, alpha=q)
            ftext(ctx, ('രാത്രി 8:00', 'രാത്രി 11:30', 'രാവിലെ 6:00')[i], x, 750, 38, '#ffffff', 520, alpha=q)
        if lt_ > 1.4:
            ctx.save(); ctx.translate(960, 900); elephant8(ctx, -30, 120, 0.3, 1, t, scared=1.0, chain=False); ctx.restore()

def plan_card(ctx, t, lt_, mode):
    """top-down plan of the office: door, almirah, dusty boxes, parasols, hidden box; mode q | path | explain"""
    bgs.paint(ctx, 'card')
    X0, Y0, Wd, Hd = 360, 170, 1200, 760
    rrect(ctx, X0, Y0, Wd, Hd, 10); ctx.set_source_rgba(*hexc('#a8483a', 0.9)); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(10); ctx.stroke()
    for k in range(1, 12): ctx.move_to(X0 + k*100, Y0); ctx.line_to(X0 + k*100, Y0 + Hd); ctx.set_source_rgba(0, 0, 0, 0.08); ctx.set_line_width(2); ctx.stroke()
    # door (right wall)
    ctx.rectangle(X0 + Wd - 6, Y0 + 520, 16, 160); ctx.set_source_rgba(*hexc('#ffd890')); ctx.fill()
    ftext(ctx, 'വാതിൽ', X0 + Wd + 90, Y0 + 610, 34, '#ffffff', 160)
    # almirah
    rrect(ctx, X0 + 40, Y0 + 40, 220, 110, 8); ctx.set_source_rgba(*hexc('#9aa2aa')); ctx.fill(); ftext(ctx, 'അലമാര', X0 + 150, Y0 + 108, 32, '#1a1a2a', 200)
    # dusty boxes (grey dust intact)
    for k in range(6):
        bx = X0 + 320 + (k % 3)*130; by = Y0 + 40 + (k//3)*120
        rrect(ctx, bx, by, 110, 100, 8); ctx.set_source_rgba(*hexc('#7a5030')); ctx.fill()
        rrect(ctx, bx + 6, by + 6, 98, 88, 6); ctx.set_source_rgba(0.85, 0.82, 0.75, 0.75); ctx.fill()
    ftext(ctx, 'പൊടി അങ്ങനെ തന്നെ', X0 + 515, Y0 + 300, 36, '#ffffff', 420)
    # parasols + hidden box
    for k in range(5): ctx.arc(X0 + 780 + k*48, Y0 + 90, 26, 0, 2*math.pi); ctx.set_source_rgba(*hexc(['#c8202a', '#2a6ad8', '#e8a020', '#18a060', '#c8208a'][k])); ctx.fill()
    hb = (X0 + 860, Y0 + 150, 160, 90)
    rrect(ctx, *hb, 8); ctx.set_source_rgba(*hexc('#5a3a1e')); ctx.fill()
    if mode == 'explain' or lt_ > 0.6:
        ctx.save(); ctx.set_source_rgba(*hexc('#2ad06a')); ctx.set_line_width(8); rrect(ctx, hb[0] - 10, hb[1] - 10, hb[2] + 20, hb[3] + 20, 12); ctx.stroke(); ctx.restore()
    ftext(ctx, 'ഒളിപ്പിച്ച പെട്ടി', hb[0] + 80, hb[1] + 140, 36, '#ffd23f', 360)
    # footprint path from the door straight to the hidden box
    if mode in ('path', 'explain', 'q'):
        p = prog(lt_, 0.3, 2.0) if mode != 'explain' else 1.0
        pts = []; sx, sy = X0 + Wd - 30, Y0 + 600; ex, ey = hb[0] + 80, hb[1] + hb[3] + 20
        n = 10
        for k in range(int(n*p)):
            u = k/n; x = lerp(sx, ex, u) + (12 if k % 2 else -12); y = lerp(sy, ey, u)
            ctx.save(); ctx.translate(x, y); ctx.rotate(math.atan2(ey - sy, ex - sx) + math.pi/2)
            ellipse(ctx, 0, 0, 10, 18); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill(); ctx.restore()
    if mode == 'explain':
        for k, x in enumerate((X0 + 150, X0 + 515)):
            xmark(ctx, x, Y0 + (95 if k == 0 else 160), 50, prog(lt_, 0.4 + k*0.3, 0.3))
        eye_icon(ctx, hb[0] + 80, hb[1] - 70, 0.9*back(prog(lt_, 1.0, 0.4)) + 0.001)

def hands_card(ctx, t, lt_, mode='q'):
    bgs.paint(ctx, 'card_blue')
    def palm_(x, y, s, flip=1):
        ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
        ctx.move_to(-110, 160); ctx.curve_to(-140, 60, -130, -40, -100, -70)
        for k, (fx, fl) in enumerate(((-90, 150), (-35, 190), (20, 180), (70, 140))):
            ctx.line_to(fx - 22, -70); ctx.line_to(fx - 22, -70 - fl); ctx.curve_to(fx - 20, -90 - fl, fx + 20, -90 - fl, fx + 22, -70 - fl); ctx.line_to(fx + 22, -70)
        ctx.curve_to(110, -40, 160, -10, 170, 40); ctx.curve_to(150, 60, 120, 60, 100, 80); ctx.line_to(100, 160); ctx.close_path()
        ctx.set_source(rad(0, 0, 20, 260, [(0, (0.72, 0.5, 0.36, 1)), (1, (0.45, 0.28, 0.18, 1))])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
        for k in range(5):   # red chain-link marks across the palm
            ellipse(ctx, -80 + k*42, 20 + k*6, 24, 12); ctx.set_source_rgba(0.85, 0.15, 0.15, 0.75); ctx.set_line_width(7); ctx.stroke()
        ctx.restore()
    palm_(560, 640, 1.4, 1); palm_(1060, 640, 1.4, -1)
    marker(ctx, 360, 520, 1, 'ചങ്ങലയുടെ പാട്', prog(lt_, 0.5, 0.3), -1)
    ftext(ctx, 'വേലപ്പന്റെ കൈകൾ', 810, 140, 60, '#ffffff', 900)
    if mode == 'q':
        panel(ctx, 1380, 330, 420, 400); ftext(ctx, 'പുതിയ', 1590, 470, 56, '#ffffff', 380); ftext(ctx, 'ചുവന്ന പാടുകൾ', 1590, 560, 50, '#ff8a7a', 380)
    else:
        panel(ctx, 1330, 240, 520, 600, '#1a3a2a', '#2ad06a')
        ctx.save(); ctx.translate(1590, 700); elephant8(ctx, -80, 0, 0.42, -1, t, scared=1.0, chain=False); ctx.restore()
        for k in range(6): ellipse(ctx, 1470 + k*30, 690, 14, 8); ctx.set_source_rgba(*hexc('#6a6e76')); ctx.set_line_width(5); ctx.stroke()
        human(ctx, 1400, 820, 0.32, VELAPPAN, dict(face=1, arm_r='hold', hold_prop='chainh', arm_l='up', expr='scared'), t)
        tick(ctx, 1760, 320, 50, prog(lt_, 1.0, 0.3))

def shawl_card(ctx, t, lt_, mode='q'):
    bgs.paint(ctx, 'card_blue')
    x0, y0 = 300, 230
    ctx.save(); ctx.translate(x0, y0)
    ctx.move_to(0, 0)
    for k in range(9): ctx.line_to(k*110, 20*math.sin(k*1.1 + t*0.8))
    ctx.line_to(880, 600); ctx.line_to(0, 620); ctx.close_path()
    ctx.set_source(lin(ctx, 0, 0, 880, 600, [(0, '#e8c0d0'), (0.5, '#f8d8e4'), (1, '#c8a0b0')])); ctx.fill()
    for k in range(12): ctx.move_to(0, 50 + k*50); ctx.line_to(880, 50 + k*50); ctx.set_source_rgba(0.6, 0.3, 0.4, 0.12); ctx.set_line_width(3); ctx.stroke()
    rnd = random.Random(4)
    for k in range(22):
        x = rnd.uniform(60, 820); y = rnd.uniform(60, 560); r = rnd.uniform(5, 13)
        ctx.arc(x, y, r + 5, 0, 2*math.pi); ctx.set_source_rgba(0.35, 0.2, 0.1, 0.7); ctx.fill()
        ctx.arc(x, y, r, 0, 2*math.pi); ctx.set_source_rgba(0.05, 0.05, 0.12, 1); ctx.fill()
    ctx.restore()
    marker(ctx, 300, 210, 1, 'കരിഞ്ഞ ദ്വാരങ്ങൾ', prog(lt_, 0.5, 0.3), 1)
    ftext(ctx, 'സുമതിയുടെ ഷാൾ', 740, 140, 60, '#ffffff', 800)
    if mode == 'q':
        panel(ctx, 1320, 330, 480, 400); ftext(ctx, 'വെടിമരുന്നിന്റെ', 1560, 480, 48, '#ffffff', 440); ftext(ctx, 'മണം', 1560, 570, 60, '#ffd23f', 440)
    else:
        panel(ctx, 1290, 220, 560, 640, '#1a3a2a', '#2ad06a')
        q = (t*1.3) % 1
        glow(ctx, 1570, 330, 140, (1, 1, 0.9), 0.6*(1 - q))
        for k in range(14):
            an = 0.6 + k*0.14; r = 60 + 300*q
            ctx.arc(1570 + math.cos(an)*r*0.6, 330 + math.sin(an)*r, 5, 0, 2*math.pi); ctx.set_source_rgba(1, 0.7, 0.2, 1 - q); ctx.fill()
        human(ctx, 1570, 830, 0.38, SUMATHI, dict(face=1, expr='shock', arm_l='up'), t)
        tick(ctx, 1790, 300, 50, prog(lt_, 1.0, 0.3))

def marks_q_card(ctx, t, lt_):
    bgs.paint(ctx, 'card')
    for i, (x, k, lab) in enumerate(((520, 'V', 'ചങ്ങലയുടെ പാട്'), (1400, 'U', 'തീപ്പൊരി ദ്വാരങ്ങൾ'))):
        panel(ctx, x - 380, 280, 760, 620)
        human(ctx, x - 150, 860, 0.62, SPEC[k], dict(face=1, expr='neutral'), t)
        ftext(ctx, LNAME[k], x - 150, 340, 44, '#ffd23f', 300)
        if k == 'V':
            for j in range(4): ellipse(ctx, x + 130 + j*40, 560, 22, 12); ctx.set_source_rgba(0.85, 0.15, 0.15, 0.85); ctx.set_line_width(7); ctx.stroke()
        else:
            rnd = random.Random(2)
            rrect(ctx, x + 60, 450, 260, 220, 12); ctx.set_source_rgba(*hexc('#f8d8e4')); ctx.fill()
            for j in range(9):
                ctx.arc(x + 80 + rnd.uniform(0, 220), 470 + rnd.uniform(0, 180), rnd.uniform(5, 10), 0, 2*math.pi); ctx.set_source_rgba(0.05, 0.05, 0.1, 1); ctx.fill()
        ftext(ctx, lab, x + 190, 760, 38, '#ffffff', 340)
        text(ctx, '?', x + 190, 420 + 10*math.sin(t*3 + i), 120, '#ffd23f')

def notebook_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    ctx.save(); ctx.translate(W/2, 560); ctx.rotate(-0.03)
    rrect(ctx, -560, -380, 1120, 760, 20); ctx.set_source_rgba(*hexc('#5a3a22')); ctx.fill()
    rrect(ctx, -530, -350, 1060, 700, 14); ctx.set_source_rgba(*hexc('#f6efdc')); ctx.fill()
    for k in range(10): ctx.rectangle(-490, -260 + k*62, 980, 2); ctx.set_source_rgba(0.3, 0.35, 0.6, 0.35); ctx.fill()
    ctx.rectangle(-420, -350, 3, 700); ctx.set_source_rgba(0.85, 0.2, 0.2, 0.5); ctx.fill()
    lines = [('പ്രകാശ് – 11:30', '#1a2a6a'), ('വീട്ടിൽ, 2 km അകലെ', '#1a2a6a'), ('ടെറസിൽ നിന്ന് വെടിക്കെട്ട് കണ്ടു', '#1a2a6a'),
             ('ചുവപ്പ്, പച്ച, സ്വർണ്ണ നിറം അമിട്ടുകൾ!', '#b8202a')]
    for k, (s_, c) in enumerate(lines):
        q = prog(lt_, 0.2 + k*0.4, 0.3)
        if q > 0:
            w_ = text_w(ctx, s_, 52); sz = 52 if w_ < 860 else 52*860/w_
            text(ctx, s_, -380 + min(w_, 860)/2, -200 + k*120, sz, c, alpha=q)
    if lt_ > 2.2:
        ctx.move_to(-390, 190); ctx.line_to(-390 + 820*prog(lt_, 2.2, 0.6), 190); ctx.set_source_rgba(*hexc('#ffd23f', 0.6)); ctx.set_line_width(26); ctx.stroke()
    ctx.restore()

def colours_card(ctx, t, lt_, mode):
    """q | explain | explain2"""
    bgs.paint(ctx, 'card')
    if mode == 'q':
        panel(ctx, 120, 200, 1000, 660, '#0a1030', '#ffd23f')
        ctx.save(); rrect(ctx, 120, 200, 1000, 660, 26); ctx.clip(); fireworks(ctx, t, 'colour', 220, 1020, 260, 620, 5, seed=9); ctx.restore()
        human(ctx, 400, 860, 0.42, PRAKASH, dict(face=1, expr='smile', arm_r='up'), t)
        ftext(ctx, 'പ്രകാശ് പറഞ്ഞത്', 760, 820, 46, '#ffd23f', 600)
        panel(ctx, 1200, 200, 600, 660)
        text(ctx, '?', 1500, 620 + 12*math.sin(t*3), 300, '#ffd23f')
    elif mode == 'explain':
        for i, (x, kind, lab, sub) in enumerate(((120, 'white', 'ഇന്നലെ രാത്രി', 'ഓലപ്പടക്കം – വെളുത്ത മിന്നൽ മാത്രം'), (1000, 'colour', 'ഇന്ന് രാത്രി', 'നിറമുള്ള അമിട്ടുകൾ'))):
            q = prog(lt_, 0.2 + i*0.8, 0.4)
            ctx.push_group()
            panel(ctx, x, 200, 800, 640, '#0a1030', '#2ad06a' if i == 0 else '#ffd23f')
            ctx.save(); rrect(ctx, x, 200, 800, 640, 26); ctx.clip(); fireworks(ctx, t, kind, x + 80, x + 720, 280, 560, 4, seed=13 + i); ctx.restore()
            ftext(ctx, lab, x + 400, 280, 56, '#ffffff', 700); ftext(ctx, sub, x + 400, 790, 38, '#ffd23f', 740)
            ctx.pop_group_to_source(); ctx.paint_with_alpha(q)
        ftext(ctx, 'നിറങ്ങൾ ഇന്നലെ ഇല്ല!', W/2, 960, 66, '#ff8a7a', 1500, alpha=prog(lt_, 2.0, 0.4))
    else:
        terrace_world(ctx, t, {'spk': 'N', 't0': 0, 't1': 0, 'env': []}, [('R', 760, 1000, 0.55, dict(face=1, expr='smile', arm_r='up'))], colours=True)
        sepia(ctx)
        q = prog(lt_, 0.6, 0.35)
        if q > 0:
            ctx.save(); ctx.translate(W/2, 520); sc = 1 + 1.2*(1 - clamp(q*1.5)); ctx.scale(sc, sc); ctx.rotate(-0.12)
            w_ = text_w(ctx, 'കള്ളം!', 170) + 120
            rrect(ctx, -w_/2, -130, w_, 220, 24); ctx.set_source_rgba(*hexc('#e8283a', 0.9*q)); ctx.set_line_width(16); ctx.stroke()
            text(ctx, 'കള്ളം!', 0, 40, 170, '#e8283a', alpha=q); ctx.restore()
        stamp(ctx, 'പ്രകാശ് പറഞ്ഞത്')

def recap_card(ctx, t, lt_, b, hl=None):
    bgs.paint(ctx, 'card')
    if not b.get('card'): text(ctx, 'തെളിവുകൾ', W/2, 130, 70, '#ffd23f')
    labs = ['11:30 – വെടിക്കെട്ടിന്റെ മറവിൽ', 'രഹസ്യം അറിയാവുന്നയാൾ', 'ചങ്ങലപ്പാട്, തീപ്പൊരി – സത്യം', 'ഇന്നലെ നിറമുള്ള അമിട്ട് ഇല്ല']
    for i, lab in enumerate(labs):
        x = 270 + i*460
        q = prog(lt_, 0.2 + i*0.45, 0.35) if hl is None else 1.0
        ctx.save(); ctx.translate(x, 570); sc = back(q)*(1.08 if hl == i else 1.0) + 0.001; ctx.scale(sc, sc)
        if hl is not None and hl != i: ctx.push_group()
        rrect(ctx, -210, -300, 420, 600, 30); ctx.set_source(lin(ctx, 0, -300, 0, 300, [(0, '#24305a'), (1, '#121a36')])); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc('#2ad06a' if hl == i else '#1e6ae8')); ctx.set_line_width(7 if hl == i else 5); ctx.stroke()
        ctx.arc(-160, -240, 30, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1e6ae8')); ctx.fill(); text(ctx, str(i + 1), -160, -228, 34, '#ffffff')
        if i == 0:
            ctx.save(); rrect(ctx, -180, -200, 360, 380, 20); ctx.clip(); ctx.set_source_rgba(*hexc('#060a20')); ctx.paint()
            fireworks(ctx, t, 'white', -150, 150, -170, 0, 3, seed=21); padlock(ctx, 0, 120, 0.8, broken=True); ctx.restore()
        elif i == 1:
            wbox(ctx, 0, 120, 0.9, 'open', t); eye_icon(ctx, 0, -120, 1.0)
        elif i == 2:
            for j in range(4): ellipse(ctx, -90 + j*45, -100, 22, 12); ctx.set_source_rgba(0.85, 0.15, 0.15, 0.85); ctx.set_line_width(7); ctx.stroke()
            rnd = random.Random(3); rrect(ctx, -140, -20, 280, 170, 12); ctx.set_source_rgba(*hexc('#f8d8e4')); ctx.fill()
            for j in range(8): ctx.arc(-120 + rnd.uniform(0, 240), 0 + rnd.uniform(0, 130), rnd.uniform(5, 9), 0, 2*math.pi); ctx.set_source_rgba(0.05, 0.05, 0.1, 1); ctx.fill()
        else:
            ctx.save(); rrect(ctx, -180, -200, 360, 380, 20); ctx.clip(); ctx.set_source_rgba(*hexc('#060a20')); ctx.paint()
            fireworks(ctx, t, 'colour', -150, 150, -170, 60, 3, seed=23); ctx.restore(); xmark(ctx, 0, 0, 110, 1.0)
        ftext(ctx, lab, 0, 250, 30, '#ffffff', 390)
        if hl is not None and hl != i: ctx.pop_group_to_source(); ctx.paint_with_alpha(0.35)
        ctx.restore()

def sack_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_red')
    q = sprog(lt_, 0.4, 1.0)
    glow(ctx, 960, 560, 600, (1, 0.85, 0.4), 0.3*q)
    ctx.save(); ctx.translate(960, 1000)
    ctx.move_to(-300, 0); ctx.curve_to(-340, -300, -300, -560, -200, -600); ctx.line_to(200, -600); ctx.curve_to(300, -560, 340, -300, 300, 0); ctx.close_path()
    ctx.set_source(lin(ctx, -300, 0, 300, 0, [(0, '#a8946a'), (0.5, '#e8dcb8'), (1, '#988460')])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
    for k in range(14): ctx.move_to(-280 + k*40, -580); ctx.line_to(-290 + k*42, -10); ctx.set_source_rgba(0, 0, 0, 0.06); ctx.set_line_width(3); ctx.stroke()
    ftext(ctx, 'അരി', 0, -250, 90, '#2a6a3a', 300)
    ctx.restore()
    nett(ctx, 960, 500 - 260*q, 0.9, q, t)
    for k in range(20):
        rnd = random.Random(k); ctx.save(); ctx.translate(700 + rnd.uniform(0, 520), 420 + rnd.uniform(0, 120)); ctx.rotate(rnd.uniform(0, 3))
        ellipse(ctx, 0, 0, 7, 3); ctx.set_source_rgba(1, 0.98, 0.92, 0.9); ctx.fill(); ctx.restore()
    ftext(ctx, 'അരിച്ചാക്കിനുള്ളിൽ!', W/2, 150, 80, '#ffd23f', 1500, alpha=prog(lt_, 1.0, 0.4))

def end_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    nett(ctx, 960, 760, 0.6, 0.6, t)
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

# ------------------------------------------------------------------ shots
def sub_index(lt_, dur, n_sub): return min(n_sub - 1, int(lt_/(dur/n_sub)))

def fcam(k, x, z=3.0, floor=F, s=0.62, dy=40):
    g = geo(SPEC[k]); return (x, floor + g['hc']*s + dy*(3.0/z), z)

YARD_SHOTS = ('yard_eve', 'temple_cu', 'shed_wide', 'elephant_cu', 'velappan_feed', 'velappan_cu', 'office_ext', 'prakash_ext', 'prakash_cu',
              'madhavan_arrive', 'fb_lock', 'lock_cu', 'shed_night', 'elephant_scared', 'dawn_yard', 'dawn_door', 'yard_arrive', 'meenu_elephant',
              'yard_houses', 'police_away', 'fest_wide', 'fest_elephant', 'madhavan_happy', 'meenu_end', 'fest_fw', 'fb_velappan')
ROOM_SHOTS = ('sumathi_sew', 'madhavan_box', 'fb_meeting', 'fb_meeting_two', 'fb_hide', 'box_hide_cu', 'fb_madhavan_cu', 'room_empty', 'box_empty',
              'madhavan_shock', 'room_arrive', 'meenu_cu', 'arjun_cu', 'arjun_cu2', 'room_two', 'madhavan_cu', 'lock_broken', 'stone_cu', 'arjun_lock',
              'key_cu', 'meenu_wow', 'room_boxes', 'boxes_cu', 'dust_cu', 'hands_look', 'shawl_look', 'arjun_read', 'point_wide', 'prakash_shock',
              'prakash_confess', 'prakash_down')

def shot(name, b, t, lt_, dur):
    sec = b['sec']; bt = t - b['t0']
    meenu_pose = dict(arm_l='chips', arm_r='eat' if b.get('meenu_eat') else 'down', expr='smile' if b['spk'] == 'M' else 'neutral')
    arjun_pose = dict(arm_l='notebook', arm_r='write' if b['spk'] != 'A' else 'chin', expr='think')
    Y = YARD
    # ----- temple yard
    if name in YARD_SHOTS:
        mode = 'eve'; door = 'closed'; scared = 0.0; gold = False; par = False; people = []; fl = False
        if name in ('yard_eve', 'temple_cu', 'shed_wide', 'elephant_cu'):
            people = [('V', 860, Y, SE, dict(face=-1, expr='smile', arm_r='hold', hold_prop='palm'))] if name != 'temple_cu' else []
        if name in ('velappan_feed', 'velappan_cu'):
            people = [('V', 860, Y, SE, dict(face=-1, expr='smile', arm_r='give', give_prop='palm', arm_l='down'))]
        if name == 'office_ext':
            people = [('U', 1420, Y, SE, dict(face=1, expr='smile', arm_r='hold', hold_prop='parasol'))]
        if name in ('prakash_ext', 'prakash_cu'):
            p = prog(bt, 0.2, 2.5)
            people = [('R', lerp(1100, 1380, p) if name == 'prakash_ext' else 1380, Y, SE, dict(face=1, walk=0.6 if (p < 1 and name == 'prakash_ext') else 0, expr='smile', arm_l='hold', hold_prop='ledger'))]
        if name == 'madhavan_arrive':
            p = prog(bt, 0.2, 3.5)
            people = [('D', lerp(900, 1480, p), Y, SE, dict(face=1, walk=0.6 if p < 1 else 0, expr='smile', arm_r='hold', hold_prop='nbox'))]
        if name in ('fb_lock', 'lock_cu'):
            mode = 'night'; fl = True
            p = prog(bt, 2.0, 3.0)
            people = [('D', lerp(1500, 1100, p) if name == 'fb_lock' else 1500, Y, SE, dict(face=-1 if p > 0 else 1, walk=0.6 if 0 < p < 1 else 0, arm_r='hold', hold_prop='key'))]
        if name in ('shed_night', 'elephant_scared', 'fb_velappan'):
            mode = 'night'; scared = 1.0
            people = [('V', 860, Y, SE, dict(face=-1, expr='scared', arm_r='hold', hold_prop='chainh', arm_l='up'))] if name != 'elephant_scared' or True else []
            fl = name == 'fb_velappan'
        if name in ('dawn_yard', 'dawn_door', 'yard_houses'):
            mode = 'dawn'; door = 'open' if name != 'dawn_yard' or bt > 2.5 else 'closed'
            p = prog(bt, 0.0, 2.5)
            people = [('D', lerp(1000, 1430, p) if name == 'dawn_yard' else 1430, Y, SE, dict(face=1, walk=0.6 if (p < 1 and name == 'dawn_yard') else 0,
                       expr='shock' if name == 'dawn_door' else 'neutral', arm_r='up' if name == 'dawn_door' else 'down'))]
            if name == 'yard_houses': people = [('A', 1250, Y, SE, dict(face=-1, arm_l='hip', arm_r='chin', expr='think')), ('M', 1110, Y + 4, SE, dict(face=-1, arm_l='chips'))]; door = 'open'
        if name in ('yard_arrive', 'meenu_elephant'):
            mode = 'dawn'; door = 'open'
            p = prog(bt, 0, 3.5); wk = 0.6 if (p < 1 and name == 'yard_arrive') else 0
            if name == 'yard_arrive':
                people = [('A', lerp(1900, 1250, p), Y, SE, dict(face=-1, walk=wk)), ('M', lerp(2050, 1400, p), Y + 4, SE, dict(face=-1, walk=wk, arm_l='chips', arm_r='eat')),
                          ('D', 1560, Y - 10, SE, dict(face=-1, expr='sad', arm_r='wave'))]
            else:
                people = [('M', 930, Y + 4, SE, dict(face=-1, expr='laugh', arm_l='chips', arm_r='give', give_prop='chip')), ('A', 1150, Y, SE, dict(face=-1, arm_l='hip', expr='smile'))]
        if name == 'police_away':
            mode = 'dawn'; door = 'open'
            p = prog(bt, 0.4, 4.0)
            people = [('P', lerp(1250, 1750, p), Y, SE, dict(face=1, walk=0.6 if p < 1 else 0)), ('R', lerp(1100, 1600, p), Y, SE, dict(face=1, expr='sad', arm_l='cuffed', arm_r='cuffed', walk=0.6 if p < 1 else 0, tilt=0.12, look=(0, 0.8))),
                      ('A', 900, Y, SE, dict(face=1, arm_l='hip')), ('M', 780, Y + 4, SE, dict(face=1, arm_l='chips', arm_r='eat', expr='smile')), ('D', 1020, Y - 6, SE, dict(face=1, expr='neutral'))]
        if name in ('fest_wide', 'fest_elephant', 'madhavan_happy', 'meenu_end', 'fest_fw'):
            mode = 'fest'; gold = True; par = True
            people = [('D', 1000, Y, SE, dict(face=1 if name != 'madhavan_happy' else 1, expr='laugh', arm_r='wave' if name == 'madhavan_happy' else 'down')),
                      ('A', 1180, Y, SE, dict(face=-1, expr='smile', arm_l='hip')), ('M', 1320, Y + 4, SE, dict(face=-1, expr='laugh', arm_l='chips', arm_r='eat' if name != 'meenu_end' else 'up')),
                      ('V', 840, Y, SE, dict(face=-1, expr='smile', arm_r='hold', hold_prop='chainh')), ('U', 1480, Y, SE, dict(face=-1, expr='smile')), ('S', 1640, Y, SE, dict(face=-1, expr='smile', arm_r='hold', hold_prop='stick'))]
        def d(ctx):
            yard_world(ctx, t, b, mode, people, door, scared, gold, True, par)
            if mode == 'fest': crowd(ctx, 1030, t, 26, seed=8, dark=True)
            if name == 'fest_fw': fireworks(ctx, t, 'colour', 200, 1700, 40, 300, 7, seed=17)
            if name in ('shed_night', 'elephant_scared', 'fb_velappan'):
                fireworks(ctx, t, 'white', 900, 1800, 40, 250, 3, seed=4, a=0.8)
                if name != 'fb_velappan': stamp(ctx, 'രാത്രി 11:30')
            if fl: sepia(ctx)
            if name == 'fb_lock': stamp(ctx, 'രാത്രി 8:30')
            if name == 'fb_velappan': stamp(ctx, 'വേലപ്പൻ പറഞ്ഞത്')
            if name == 'yard_eve': stamp(ctx, 'ഉത്സവത്തലേന്ന്')
            if name == 'dawn_yard': stamp(ctx, 'രാവിലെ 6:00')
            if name == 'dawn_door': marker(ctx, DOOR[0] - 30, DOOR[1] + 140, 1, 'പൂട്ട് തകർത്തു!', prog(lt_, 0.4, 0.3), -1)
            if name == 'lock_cu': marker(ctx, DOOR[0] + DOOR[2] + 70, DOOR[1] + DOOR[3]*0.45 + 40, 1, 'താക്കോൽ മാധവന്റെ കയ്യിൽ', prog(lt_, 0.4, 0.3))
            if name == 'shed_wide': marker(ctx, 600, 420, 1, 'കണ്ണൻ', prog(lt_, 0.4, 0.3))
        pos = {p[0]: p[1] for p in people}
        def fc(k, z=3.0): return fcam(k, pos.get(k, 960), z, Y + (4 if k == 'M' else 0), SE)
        cams = {'yard_eve': [(960, 540, 1.0), (940, 560, 1.12)], 'temple_cu': [(960, 440, 2.0)], 'shed_wide': [(420, 600, 1.5)], 'elephant_cu': [(620, 520, 2.4)],
                'velappan_feed': [(680, 640, 1.6)], 'velappan_cu': [fc('V', 4.2)], 'office_ext': [(1560, 680, 1.8)], 'prakash_ext': [(1250, 700, 1.6)],
                'prakash_cu': [fc('R', 4.2)], 'madhavan_arrive': [(1200, 680, 1.4)], 'fb_lock': [(1350, 690, 1.6)], 'lock_cu': [(DOOR[0] + DOOR[2], DOOR[1] + DOOR[3]*0.55, 4.0)],
                'shed_night': [(560, 560, 1.4), (960, 540, 1.0)], 'elephant_scared': [(600, 480, 2.2)], 'fb_velappan': [(640, 580, 1.5)],
                'dawn_yard': [(960, 540, 1.0), (1300, 680, 1.4)], 'dawn_door': [(DOOR[0] + 40, DOOR[1] + 160, 2.4), fc('D', 3.6)], 'yard_houses': [(960, 540, 1.0), (1200, 700, 1.5)],
                'yard_arrive': [(1300, 680, 1.3)], 'meenu_elephant': [(820, 600, 1.7), fc('M', 3.6)], 'police_away': [(1200, 680, 1.3)],
                'fest_wide': [(960, 540, 1.0), (900, 560, 1.15)], 'fest_elephant': [(560, 460, 2.0)], 'madhavan_happy': [fc('D', 3.6)],
                'meenu_end': [fc('M', 3.6), (1200, 640, 1.6)], 'fest_fw': [(960, 400, 1.3)]}[name]
        return d, cams
    # ----- office interior
    if name in ROOM_SHOTS:
        mode = 'dawn'; box = 'open'; door = 'open'; stone_ = True; lockf = True; fl = False
        A_ = ('A', 900, F, 0.62, dict(arjun_pose, face=1)); M_ = ('M', 660, F + 6, 0.62, dict(meenu_pose, face=1)); D_ = ('D', 1180, F, 0.62, dict(face=-1, expr='sad'))
        people = [A_, M_, D_]
        if name in ('sumathi_sew', 'madhavan_box'):
            mode = 'lit'; box = 'closed'; door = 'closed'; stone_ = lockf = False
            people = [('U', 760, F, 0.62, dict(face=1, expr='smile', arm_r='hold', hold_prop='parasol', arm_l='down'))]
            if name == 'madhavan_box': people.append(('D', 1080, F, 0.62, dict(face=-1, expr='smile', arm_r='hold', hold_prop='nbox')))
        if name in ('fb_meeting', 'fb_meeting_two', 'fb_hide', 'box_hide_cu', 'fb_madhavan_cu'):
            mode = 'lit'; door = 'closed'; stone_ = lockf = False; fl = True
            box = 'full' if (name in ('fb_hide', 'box_hide_cu') and bt < dur*0.7) else 'closed'
            dx = 1200 if name in ('fb_hide', 'box_hide_cu') else 1060
            people = [('D', dx, F, 0.62, dict(face=1 if name in ('fb_hide', 'box_hide_cu') else -1, expr='neutral', arm_r='point' if name == 'fb_hide' else 'down')),
                      ('V', 420 + 300, F, 0.62, dict(face=1, expr='neutral')), ('U', 560, F, 0.62, dict(face=1, expr='smile')), ('R', 860, F, 0.62, dict(face=1, expr='smug' if name == 'fb_hide' else 'neutral', arm_l='hold', hold_prop='ledger'))]
            people[1] = ('V', 380, F, 0.62, dict(face=1, expr='neutral'))
        if name in ('room_empty', 'box_empty', 'madhavan_shock'):
            people = [('D', 1060, F, 0.62, dict(face=1, expr='shock', arm_r='up' if name == 'madhavan_shock' else 'down', arm_l='up' if name == 'madhavan_shock' else 'down'))]
        if name == 'room_arrive':
            p = prog(bt, 0.2, 2.5)
            people = [('A', lerp(1800, 900, p), F, 0.62, dict(face=-1, walk=0.6 if p < 1 else 0)), ('M', lerp(1950, 660, p), F + 6, 0.62, dict(face=-1, walk=0.6 if p < 1 else 0, arm_l='chips', arm_r='eat')), D_]
        if name in ('lock_broken', 'stone_cu', 'arjun_lock', 'key_cu'):
            people = [('A', 1200, F, 0.62, dict(face=1, arm_r='hold' if name == 'arjun_lock' else 'point', hold_prop='lock', arm_l='hip', expr='think')),
                      ('M', 900, F + 6, 0.62, dict(meenu_pose, face=1)), ('D', 660, F, 0.62, dict(face=1, expr='sad', arm_r='hold' if name == 'key_cu' else 'down', hold_prop='key'))]
            if name == 'arjun_lock': lockf = False
        if name in ('room_boxes', 'boxes_cu', 'dust_cu'):
            people = [('A', 300, F, 0.62, dict(face=1, arm_r='point', arm_l='hip', expr='think')), ('M', 1580, F + 6, 0.62, dict(meenu_pose, face=-1)), ('D', 1750, F, 0.62, dict(face=-1, expr='sad'))]
        if name == 'hands_look':
            people = [('A', 760, F, 0.62, dict(face=1, arm_l='hip', arm_r='chin', expr='think')), ('V', 1020, F, 0.62, dict(face=-1, expr='neutral', arm_r='give', give_prop=None)), M_]
            people[2] = ('M', 520, F + 6, 0.62, dict(meenu_pose, face=1))
        if name == 'shawl_look':
            people = [('A', 760, F, 0.62, dict(face=1, arm_l='hip', arm_r='chin', expr='think')), ('U', 1020, F, 0.62, dict(face=-1, expr='scared')), ('M', 520, F + 6, 0.62, dict(meenu_pose, face=1))]
        if name == 'arjun_read':
            people = [('A', 900, F, 0.62, dict(face=1, arm_l='notebook', arm_r='chin', expr='think')), ('M', 660, F + 6, 0.62, dict(meenu_pose, face=1)), ('R', 1300, F, 0.62, dict(face=-1, expr='smug', arm_l='hip'))]
        if name in ('point_wide', 'prakash_shock', 'prakash_confess', 'prakash_down'):
            people = [('A', 760, F, 0.62, dict(face=1, arm_l='hip', arm_r='point' if name in ('point_wide', 'prakash_shock') else 'chin', expr='smug' if name == 'point_wide' else 'think')),
                      ('M', 520, F + 6, 0.62, dict(meenu_pose, face=1, expr='shock' if name == 'point_wide' else 'neutral')),
                      ('R', 1080, F, 0.62, dict(face=-1, expr='shock' if name in ('point_wide', 'prakash_shock') else 'sad', **({'tilt': 0.15, 'look': (0, 0.9)} if name in ('prakash_down', 'prakash_confess') else {}))),
                      ('V', 1300, F, 0.62, dict(face=-1, expr='angry')), ('U', 1460, F, 0.62, dict(face=-1, expr='shock')), ('D', 1640, F, 0.62, dict(face=-1, expr='angry'))]
        def d(ctx):
            room_world(ctx, t, b, mode, people, box, door, stone_, lockf)
            if fl: sepia(ctx); stamp(ctx, 'ഇന്നലെ രാത്രി 8:00')
            if name == 'box_empty': marker(ctx, BOX[0] - 120, BOX[1] - 200, 1, 'നെറ്റിപ്പട്ടം ഇല്ല!', prog(lt_, 0.4, 0.3), -1)
            if name == 'stone_cu': marker(ctx, RDOOR[0] - 170, F - 60, 1, 'വലിയ കല്ല്', prog(lt_, 0.4, 0.3), -1)
            if name == 'lock_broken': marker(ctx, RDOOR[0] - 70, F - 60, 1, 'തകർന്ന പൂട്ട്', prog(lt_, 0.4, 0.3), -1)
            if name == 'dust_cu': marker(ctx, ALM[0] + ALM[2] + 40, ALM[1] + 20, 1, 'പൊടി – തൊട്ടിട്ടില്ല', prog(lt_, 0.4, 0.3))
            if name == 'boxes_cu':
                for k in range(3): marker(ctx, STACK[0] + 70 + k*150, FLOOR - 250, k + 1, None, prog(lt_, 0.3 + k*0.25, 0.3))
            if name == 'box_hide_cu': marker(ctx, BOX[0] + 120, BOX[1] - 180, 1, 'ഒളിപ്പിച്ച പെട്ടി', prog(lt_, 0.4, 0.3))
        pos = {p[0]: p[1] for p in people}
        def fc(k, z=3.0): return fcam(k, pos.get(k, 960), z, F + (6 if k == 'M' else 0), 0.62)
        cams = {'sumathi_sew': [(760, 620, 1.6), fc('U', 2.6)], 'madhavan_box': [(950, 620, 1.4), fc('D', 2.6)], 'fb_meeting': [(960, 560, 1.05), (800, 600, 1.3)],
                'fb_meeting_two': [fc('R', 2.4), fc('U', 2.4)], 'fb_hide': [(1250, 700, 1.6)], 'box_hide_cu': [(BOX[0], BOX[1] - 120, 3.4)], 'fb_madhavan_cu': [fc('D', 2.6)],
                'room_empty': [(1100, 560, 1.15), (1300, 760, 1.8)], 'box_empty': [(BOX[0], BOX[1] - 110, 3.6)], 'madhavan_shock': [fc('D'), fc('D', 2.2)],
                'room_arrive': [(960, 600, 1.2)], 'meenu_cu': [fc('M'), fc('M', 2.3)], 'arjun_cu': [fc('A'), fc('A', 2.3)], 'arjun_cu2': [fc('A', 2.6)],
                'room_two': [(800, 620, 1.5)], 'madhavan_cu': [fc('D'), fc('D', 2.3)], 'lock_broken': [(RDOOR[0] - 90, F - 40, 3.6)], 'stone_cu': [(RDOOR[0] - 160, F - 30, 4.0)],
                'arjun_lock': [fc('A', 2.6)], 'key_cu': [fc('D', 2.8)], 'meenu_wow': [fc('M', 2.6)], 'room_boxes': [(960, 560, 1.05), (900, 700, 1.5)],
                'boxes_cu': [(STACK[0] + STACK[2]/2, FLOOR - 200, 2.6)], 'dust_cu': [(ALM[0] + ALM[2] + 160, ALM[1] + 120, 2.5)],
                'hands_look': [(880, 620, 1.6), fc('V', 2.6)], 'shawl_look': [(880, 620, 1.6), fc('U', 2.6)], 'arjun_read': [(1000, 620, 1.4), fc('A', 2.6)],
                'point_wide': [(1000, 600, 1.1), (900, 620, 1.5)], 'prakash_shock': [fc('R'), fc('R', 2.2)], 'prakash_confess': [fc('R', 2.6), (1000, 620, 1.3)],
                'prakash_down': [fc('R', 2.4)]}[name]
        return d, cams
    # ----- field behind the temple / terrace
    if name in ('drum_ground', 'sivan_cu', 'fw_wide', 'fw_sky', 'fb_sumathi', 'crowd_cu'):
        mode = 'eve' if name in ('drum_ground', 'sivan_cu') else 'night'
        people = []
        if mode == 'eve': people = [('S', 520, 960, 0.5, dict(face=1, expr='smile', arm_r='hold', hold_prop='stick', arm_l='up'))]
        if name in ('fb_sumathi', 'crowd_cu'): people = [('U', 900, 1010, 0.5, dict(face=1, expr='smile', look=(0.5, -0.6)))]
        def d(ctx):
            ground_world(ctx, t, b, mode, people, 'white', drums=(mode == 'eve'))
            if name == 'fw_wide': stamp(ctx, 'രാത്രി 11:30')
            if name == 'fb_sumathi': sepia(ctx); stamp(ctx, 'സുമതി പറഞ്ഞത്')
            if name == 'drum_ground' and sec == 'intro' and b['spk'] == 'D': stamp(ctx, 'ശിവൻ – 20 പേർ കൂടെ')
        cams = {'drum_ground': [(960, 600, 1.0), (900, 700, 1.4)], 'sivan_cu': [fcam('S', 520, 3.6, 960, 0.5)], 'fw_wide': [(960, 540, 1.0)],
                'fw_sky': [(1300, 300, 1.8)], 'fb_sumathi': [(960, 640, 1.3)], 'crowd_cu': [(960, 700, 1.6), fcam('U', 900, 3.2, 1010, 0.5)]}[name]
        return d, cams
    if name in ('fb_prakash', 'fb_prakash_colors'):
        people = [('R', 760, 1000, 0.55, dict(face=1, expr='smile', arm_r='up' if name == 'fb_prakash_colors' else 'down', look=(0.5, -0.6)))]
        def d(ctx):
            terrace_world(ctx, t, b, people, colours=(name == 'fb_prakash_colors'))
            sepia(ctx); stamp(ctx, 'പ്രകാശ് പറഞ്ഞത്')
        cams = {'fb_prakash': [(900, 600, 1.15)], 'fb_prakash_colors': [(1100, 420, 1.3)]}[name]
        return d, cams
    # ----- line-up
    if name.startswith('lineup') or name == 'prakash_cu2':
        foc = {'lineup_V': 'V', 'lineup_U': 'U', 'lineup_R': 'R', 'prakash_cu2': 'R'}.get(name)
        po = {'V': dict(expr='neutral', arm_l='hip'), 'U': dict(expr='sad'), 'R': dict(expr='smile', arm_l='hold', hold_prop='ledger')}
        def d(ctx): lineup_world(ctx, t, b, focus=foc, poses=po)
        cams = {'lineup_wide': [(960, 560, 1.0)], 'lineup_pan': [(600, 600, 1.6), (1300, 600, 1.6)],
                'lineup_V': [lineup_head_cam('V', 2.4), lineup_head_cam('V', 1.6)], 'lineup_U': [lineup_head_cam('U', 2.4), lineup_head_cam('U', 1.6)],
                'lineup_R': [lineup_head_cam('R', 2.4), lineup_head_cam('R', 1.6)], 'prakash_cu2': [lineup_head_cam('R', 2.8)]}[name]
        return d, cams
    cards = {
        'title': lambda ctx: title_card(ctx, t, lt_), 'nett_card': lambda ctx: nett_card(ctx, t, lt_),
        'three_card': lambda ctx: who_card(ctx, t, lt_, b, ['V', 'U', 'R'], title='പെട്ടി ഒളിപ്പിച്ചത് കണ്ടവർ: 3 പേർ', eyes=True),
        'q_lock': lambda ctx: lock_card(ctx, t, lt_, 'q'), 'lock_explain': lambda ctx: lock_card(ctx, t, lt_, 'explain'), 'lock_explain2': lambda ctx: lock_card(ctx, t, lt_, 'explain2'),
        'path_plan': lambda ctx: plan_card(ctx, t, lt_, 'path'), 'q_boxes': lambda ctx: plan_card(ctx, t, lt_, 'q'), 'boxes_explain': lambda ctx: plan_card(ctx, t, lt_, 'explain'),
        'know_card': lambda ctx: who_card(ctx, t, lt_, b, ['S', 'V', 'U', 'R'], crossed={'S': prog(lt_, 0.8, 0.35)}, title='രഹസ്യം അറിയാവുന്നവർ'),
        'know_card2': lambda ctx: who_card(ctx, t, lt_, b, ['S', 'V', 'U', 'R'], crossed={'S': 1.0}, qmark=('V', 'U', 'R'), title='ബാക്കി: 3 പേർ'),
        'hands_card': lambda ctx: hands_card(ctx, t, lt_, 'q'), 'hands_explain': lambda ctx: hands_card(ctx, t, lt_, 'explain'),
        'shawl_card': lambda ctx: shawl_card(ctx, t, lt_, 'q'), 'shawl_explain': lambda ctx: shawl_card(ctx, t, lt_, 'explain'), 'q_marks': lambda ctx: marks_q_card(ctx, t, lt_),
        'notebook_cu': lambda ctx: notebook_card(ctx, t, lt_),
        'q_colors': lambda ctx: colours_card(ctx, t, lt_, 'q'), 'colors_explain': lambda ctx: colours_card(ctx, t, lt_, 'explain'), 'colors_explain2': lambda ctx: colours_card(ctx, t, lt_, 'explain2'),
        'recap': lambda ctx: recap_card(ctx, t, lt_, b), 'recap_1': lambda ctx: recap_card(ctx, t, lt_, b, 0), 'recap_2': lambda ctx: recap_card(ctx, t, lt_, b, 1),
        'recap_3': lambda ctx: recap_card(ctx, t, lt_, b, 2), 'recap_4': lambda ctx: recap_card(ctx, t, lt_, b, 3),
        'sack_reveal': lambda ctx: sack_card(ctx, t, lt_), 'end_card': lambda ctx: end_card(ctx, t, lt_),
    }
    return cards[name], None
