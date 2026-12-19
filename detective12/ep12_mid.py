# ================================================================== episode 12 cast / props / worlds / cards
def ftext(ctx, s, x, y, size, col='#ffffff', maxw=1700, alpha=1.0, stroke=None, sw=None):
    while size > 14 and text_w(ctx, s, size) > maxw: size *= 0.93
    return text(ctx, s, x, y, size, col, alpha=alpha, stroke=stroke, sw=sw)

VARMA = dict(name='VARMA', h=0.92, sex='m', skin='#c89468', hair='#e8e6e0', hairstyle='receding', stache='thick_grey', beard=None,
             top='work', top_col='#f4ecd8', shirt='#f4ecd8', bottom='mundu', bot_col='#faf6ea', border='#d8a83a', shoe='chappal_blue',
             hat=None, glasses='round', build=1.0)
GOPI = dict(name='GOPI', h=0.93, sex='m', skin='#9a6440', hair='#5a5450', hairstyle='short', stache='thick_grey', beard=None,
            top='uniform', top_col='#8a7a4a', shirt='#8a7a4a', bottom='trousers', bot_col='#5a4a2e', shoe='leather_black',
            hat=None, glasses=None, build=1.02)
NISHA = dict(name='NISHA', h=0.86, sex='f', skin='#c89060', hair='#120e0c', hairstyle='bun', stache=None, beard=None,
             top='kurta', top_col='#e8a020', shirt='#ffffff', bottom='churidar', bot_col='#34386a', shoe='flat_tan',
             hat=None, glasses=None, build=0.9, dupatta='#c83a5a')
RAJEEV = dict(name='RAJEEVAN', h=0.97, sex='m', skin='#a8704a', hair='#15110e', hairstyle='curly', stache='light', beard=None,
              top='work', top_col='#2a5aa0', shirt='#2a5aa0', bottom='trousers', bot_col='#2a2a30', shoe='leather_black',
              hat=None, glasses=None, build=1.02)
ALEX = dict(name='ALEX', h=1.0, sex='m', skin='#c8946a', hair='#17120f', hairstyle='short', stache=None, beard='short',
            top='blazer', top_col='#3a3e4e', shirt='#f4f4f4', tie='#2a6ab0', bottom='trousers', bot_col='#23232a', shoe='leather_black',
            hat=None, glasses=None, build=1.0)
SASI = dict(name='SASI', h=0.92, sex='m', skin='#8e5a36', hair='#15110e', hairstyle='receding', stache='thick_grey', beard=None,
            top='work', top_col='#f4f1e8', shirt='#f4f1e8', bottom='mundu', bot_col='#f4f1e8', border='#2a7a4a', shoe='chappal_blue',
            hat=None, glasses=None, build=1.05)
SPEC.update({'A': ARJUN, 'M': MEENU, 'V': VARMA, 'G': GOPI, 'I': NISHA, 'R': RAJEEV, 'X': ALEX, 'S': SASI, 'P': POLICE})
SI = 0.62; F = FLOOR + 14

# ------------------------------------------------------------------ paintings (art drawn inside a frame's inner rect)
def strokes(ctx, x, y, w, h, seed, a=0.07):
    rnd = random.Random(seed)
    for k in range(int(w*h/1400)):
        px, py = x + rnd.uniform(0, w), y + rnd.uniform(0, h); L = rnd.uniform(8, 22); an = rnd.uniform(-0.6, 0.6)
        ctx.move_to(px, py); ctx.line_to(px + L*math.cos(an), py + L*math.sin(an)); ctx.set_source_rgba(1, 1, 1, a) if k % 2 else ctx.set_source_rgba(0, 0, 0, a); ctx.set_line_width(3); ctx.stroke()

def art_nila(ctx, x, y, w, h, t=0.0, unfinished=0.0):
    ctx.rectangle(x, y, w, h); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#0c1238'), (0.6, '#25306a'), (1, '#3a2a4a')])); ctx.fill()
    mx, my, mr = x + w*0.76, y + h*0.18, w*0.13
    glow(ctx, mx, my, mr*3, (0.95, 0.95, 0.8), 0.35); ctx.arc(mx, my, mr, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f6f0d0')); ctx.fill()
    cx = x + w*0.45; s = w/340.0
    # temple pillar on the left + floor
    ctx.rectangle(x, y + h*0.82, w, h*0.18); ctx.set_source(lin(ctx, 0, y + h*0.82, 0, y + h, [(0, '#4a2a1a'), (1, '#2a1408')])); ctx.fill()
    ctx.rectangle(x + w*0.04, y + h*0.1, w*0.1, h*0.72); ctx.set_source(lin(ctx, x + w*0.04, 0, x + w*0.14, 0, [(0, '#6a4a2a'), (1, '#2a1a0a')])); ctx.fill()
    # body: kasavu saree
    ctx.move_to(cx - 70*s, y + h*0.86); ctx.curve_to(cx - 80*s, y + h*0.6, cx - 58*s, y + h*0.42, cx - 40*s, y + h*0.36); ctx.line_to(cx + 40*s, y + h*0.36)
    ctx.curve_to(cx + 60*s, y + h*0.44, cx + 82*s, y + h*0.6, cx + 74*s, y + h*0.86); ctx.close_path()
    ctx.set_source(lin(ctx, cx - 80*s, 0, cx + 80*s, 0, [(0, '#c8bca0'), (0.45, '#fbf6e6'), (1, '#a89a7a')])); ctx.fill()
    ctx.move_to(cx - 70*s, y + h*0.84); ctx.line_to(cx + 74*s, y + h*0.84); ctx.set_source_rgba(*hexc('#d8a83a')); ctx.set_line_width(9*s); ctx.stroke()
    ctx.move_to(cx - 36*s, y + h*0.37); ctx.curve_to(cx, y + h*0.5, cx + 30*s, y + h*0.62, cx + 60*s, y + h*0.8); ctx.set_source_rgba(*hexc('#d8a83a')); ctx.set_line_width(8*s); ctx.stroke()
    # neck + face
    ctx.rectangle(cx - 9*s, y + h*0.30, 18*s, h*0.07); ctx.set_source_rgba(*hexc('#c08a5a')); ctx.fill()
    ellipse(ctx, cx, y + h*0.255, 26*s, 33*s); ctx.set_source(rad(cx - 6*s, y + h*0.24, 2, 34*s, [(0, hexc('#e8b080')), (1, hexc('#b07a4a'))])); ctx.fill()
    ctx.arc(cx, y + h*0.21, 30*s, math.pi*1.05, math.pi*1.95); ctx.set_source_rgba(*hexc('#120c0a')); ctx.set_line_width(14*s); ctx.stroke()
    ctx.arc(cx + 26*s, y + h*0.2, 18*s, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#120c0a')); ctx.fill()
    for k in range(5): ctx.arc(cx + 26*s + 15*s*math.cos(k*1.2), y + h*0.2 + 15*s*math.sin(k*1.2), 4*s, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 0.95, 1); ctx.fill()
    for ex in (-9, 9): ellipse(ctx, cx + ex*s, y + h*0.25, 5*s, 2.4*s); ctx.set_source_rgba(*hexc('#1a0c06')); ctx.fill()
    ctx.arc(cx, y + h*0.232, 2.6*s, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#c0202a')); ctx.fill()
    ctx.move_to(cx - 7*s, y + h*0.285); ctx.curve_to(cx - 2*s, y + h*0.293, cx + 2*s, y + h*0.293, cx + 7*s, y + h*0.285); ctx.set_source_rgba(*hexc('#8a2a2a')); ctx.set_line_width(2.4*s); ctx.stroke()
    # hands + brass lamp with flame
    lx, ly = cx + 8*s, y + h*0.52
    ctx.move_to(cx - 44*s, y + h*0.42); ctx.curve_to(cx - 36*s, y + h*0.5, cx - 16*s, ly + 4*s, lx - 6*s, ly + 4*s); ctx.set_source_rgba(*hexc('#c08a5a')); ctx.set_line_width(12*s); ctx.stroke()
    ellipse(ctx, lx, ly, 30*s, 8*s); ctx.set_source(lin(ctx, lx - 30*s, 0, lx + 30*s, 0, [(0, '#8a5a10'), (0.5, '#f8d868'), (1, '#7a4a0c')])); ctx.fill()
    ctx.rectangle(lx - 4*s, ly, 8*s, 26*s); ctx.fill()
    f = 1 + 0.08*math.sin(t*9)
    glow(ctx, lx, ly - 24*s, 90*s, (1, 0.75, 0.3), 0.6)
    ctx.move_to(lx, ly - 40*s*f); ctx.curve_to(lx + 10*s, ly - 20*s, lx + 8*s, ly - 6*s, lx, ly - 4*s); ctx.curve_to(lx - 8*s, ly - 6*s, lx - 10*s, ly - 20*s, lx, ly - 40*s*f); ctx.set_source_rgba(*hexc('#ffd24a')); ctx.fill()
    if unfinished > 0:
        ctx.rectangle(x + w*(1 - unfinished), y, w*unfinished, h); ctx.set_source_rgba(*hexc('#f2ecdc')); ctx.fill()
        for k in range(6): ctx.move_to(x + w*(1 - unfinished) + k*9, y + h*0.2 + k*20); ctx.line_to(x + w*(1 - unfinished) + 60 + k*10, y + h*0.4 + k*30); ctx.set_source_rgba(0.3, 0.3, 0.4, 0.25); ctx.set_line_width(2); ctx.stroke()
    strokes(ctx, x, y, w, h, 3)

def art_temple(ctx, x, y, w, h, t=0.0):
    ctx.rectangle(x, y, w, h); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#f0a050'), (0.6, '#e8603a'), (1, '#6a2a2a')])); ctx.fill()
    ctx.arc(x + w*0.5, y + h*0.55, w*0.2, 0, 2*math.pi); ctx.set_source_rgba(1, 0.9, 0.6, 0.8); ctx.fill()
    cx, by = x + w*0.5, y + h*0.82
    for k, (ww, hh) in enumerate(((0.8, 0.14), (0.6, 0.12), (0.4, 0.1))):
        yy = by - h*0.28 - k*h*0.13; ctx.move_to(cx - w*ww/2, yy); ctx.line_to(cx, yy - h*hh); ctx.line_to(cx + w*ww/2, yy); ctx.close_path(); ctx.set_source_rgba(*hexc('#2a0c0c')); ctx.fill()
    ctx.rectangle(cx - w*0.3, by - h*0.28, w*0.6, h*0.28); ctx.set_source_rgba(*hexc('#3a1410')); ctx.fill()
    ctx.rectangle(x, by, w, y + h - by); ctx.set_source_rgba(*hexc('#2a0c0c')); ctx.fill(); strokes(ctx, x, y, w, h, 5)

def art_boats(ctx, x, y, w, h, t=0.0):
    ctx.rectangle(x, y, w, h); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#8ad0f0'), (0.55, '#f0e0b0'), (0.56, '#3a8aa8'), (1, '#1a4a6a')])); ctx.fill()
    for k in range(3):
        px = x + w*(0.15 + k*0.32); ctx.move_to(px, y + h*0.56); ctx.curve_to(px + 6, y + h*0.4, px - 4, y + h*0.3, px + 10, y + h*0.2); ctx.set_source_rgba(*hexc('#2a3a1a')); ctx.set_line_width(5); ctx.stroke()
        for j in range(5): a = -math.pi/2 + (j - 2)*0.6; ctx.move_to(px + 10, y + h*0.2); ctx.line_to(px + 10 + 40*math.cos(a), y + h*0.2 + 26 + 30*math.sin(a)); ctx.set_line_width(5); ctx.stroke()
    bx, by = x + w*0.5, y + h*0.72; ctx.move_to(bx - w*0.3, by); ctx.curve_to(bx - w*0.1, by + 24, bx + w*0.1, by + 24, bx + w*0.3, by); ctx.close_path(); ctx.set_source_rgba(*hexc('#3a2010')); ctx.fill()
    strokes(ctx, x, y, w, h, 7)

def art_elephant(ctx, x, y, w, h, t=0.0):
    ctx.rectangle(x, y, w, h); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#e8a83a'), (1, '#a8502a')])); ctx.fill()
    cx, cy = x + w*0.5, y + h*0.55; s = w/240
    ellipse(ctx, cx, cy, 70*s, 50*s); ctx.set_source_rgba(*hexc('#4a4a52')); ctx.fill()
    ellipse(ctx, cx - 60*s, cy - 30*s, 34*s, 38*s); ctx.fill()
    for lx in (-40, -10, 25, 50): ctx.rectangle(cx + lx*s, cy + 30*s, 18*s, 50*s); ctx.fill()
    ctx.move_to(cx - 84*s, cy - 20*s); ctx.curve_to(cx - 100*s, cy + 20*s, cx - 90*s, cy + 60*s, cx - 80*s, cy + 70*s); ctx.set_source_rgba(*hexc('#4a4a52')); ctx.set_line_width(14*s); ctx.stroke()
    ctx.move_to(cx - 80*s, cy - 70*s); ctx.line_to(cx - 40*s, cy - 70*s); ctx.line_to(cx - 60*s, cy - 10*s); ctx.close_path(); ctx.set_source_rgba(*hexc('#f2c84a')); ctx.fill()
    strokes(ctx, x, y, w, h, 9)

def art_lotus(ctx, x, y, w, h, t=0.0):
    ctx.rectangle(x, y, w, h); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#2a6a5a'), (1, '#0e3a3a')])); ctx.fill()
    for k, (px, py, r) in enumerate(((0.3, 0.7, 0.16), (0.7, 0.78, 0.13), (0.55, 0.45, 0.1))):
        ellipse(ctx, x + w*px, y + h*py, w*r*1.3, w*r*0.4); ctx.set_source_rgba(*hexc('#3a8a4a')); ctx.fill()
    cx, cy = x + w*0.5, y + h*0.58
    for k in range(7):
        a = math.pi + k*math.pi/6; ctx.save(); ctx.translate(cx, cy); ctx.rotate(a + math.pi/2); ellipse(ctx, 0, -w*0.08, w*0.04, w*0.09); ctx.set_source_rgba(*hexc('#f08ab0')); ctx.fill(); ctx.restore()
    strokes(ctx, x, y, w, h, 11)

ARTS = {'nila': art_nila, 'temple': art_temple, 'boats': art_boats, 'elephant': art_elephant, 'lotus': art_lotus}
GOLDF = [(0, '#6a4a12'), (0.3, '#f2cf6a'), (0.55, '#c8962e'), (0.8, '#f8e08a'), (1, '#5a3c0c')]
def gframe(ctx, cx, cy, w, h, art, t=0.0, cut=False, off=0.0, lift=0.0, shadow=True, b=22):
    """gilded frame centred at (cx, cy); off = distance from the wall (wider shadow); lift raises + tilts the frame"""
    if shadow:
        sw_ = 10 + off*2.2
        for k in range(4):
            rrect(ctx, cx - w/2 + sw_*0.9 - k*2, cy - h/2 + sw_ - k*2, w + k*4, h + k*4, 6); ctx.set_source_rgba(0, 0, 0, 0.16); ctx.fill()
    ctx.save(); ctx.translate(cx, cy - lift*120); ctx.rotate(-0.12*lift)
    rrect(ctx, -w/2, -h/2, w, h, 4); ctx.set_source(lin(ctx, -w/2, -h/2, w/2, h/2, GOLDF)); ctx.fill_preserve(); outline(ctx, 2.5, 0.6)
    rrect(ctx, -w/2 + b*0.45, -h/2 + b*0.45, w - b*0.9, h - b*0.9, 3); ctx.set_source_rgba(0.35, 0.22, 0.04, 0.5); ctx.set_line_width(3); ctx.stroke()
    ix, iy, iw, ih = -w/2 + b, -h/2 + b, w - 2*b, h - 2*b
    ctx.save(); ctx.rectangle(ix, iy, iw, ih); ctx.clip()
    if cut:
        ctx.rectangle(ix, iy, iw, ih); ctx.set_source(lin(ctx, ix, 0, ix + iw, 0, [(0, '#5a3a1e'), (1, '#3a2410')])); ctx.fill()
        for k in range(5): ctx.rectangle(ix, iy + k*ih/5, iw, 3); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
        rnd = random.Random(4); m = 14
        ctx.move_to(ix, iy); ctx.line_to(ix + iw, iy); ctx.line_to(ix + iw, iy + ih); ctx.line_to(ix, iy + ih); ctx.close_path()
        ctx.move_to(ix + m, iy + m)
        for k in range(12): ctx.line_to(ix + m + iw*k/12 - 2*m*k/12, iy + m + rnd.uniform(-4, 4))
        ctx.line_to(ix + iw - m, iy + ih - m); ctx.line_to(ix + m, iy + ih - m); ctx.close_path()
        ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ctx.set_source_rgba(*hexc('#1e2a5a')); ctx.fill(); ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    else:
        ARTS[art](ctx, ix, iy, iw, ih, t)
        ctx.rectangle(ix, iy, iw, ih); ctx.set_source(lin(ctx, ix, iy, ix + iw, iy + ih, [(0, (1, 1, 1, 0.10)), (0.5, (1, 1, 1, 0)), (1, (0, 0, 0, 0.12))])); ctx.fill()
    ctx.restore(); ctx.restore()

def canvas_roll(ctx, x, y, w, h, t):
    """the cut Nila canvas taped flat to the wall"""
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip(); art_nila(ctx, x, y, w, h, t); ctx.restore()
    for (px, py) in ((x, y), (x + w, y), (x, y + h), (x + w, y + h)):
        ctx.save(); ctx.translate(px, py); ctx.rotate(0.7); rrect(ctx, -26, -9, 52, 18, 2); ctx.set_source_rgba(0.9, 0.85, 0.7, 0.85); ctx.fill(); ctx.restore()

def blade_tip(ctx, x, y, s=1.0, rot=0.3):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-30, -10); ctx.line_to(30, -10); ctx.line_to(14, 10); ctx.line_to(-30, 10); ctx.close_path()
    ctx.set_source(lin(ctx, 0, -10, 0, 10, [(0, '#f4f6fa'), (0.5, '#a8acb8'), (1, '#6a6e78')])); ctx.fill_preserve(); outline(ctx, 1.5, 0.6)
    ctx.move_to(-30, 8); ctx.line_to(16, 8); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(1.5); ctx.stroke(); ctx.restore()

def cutter(ctx, x, y, s=1.0, broken=True, ext=1.0):
    """yellow snap-off cutter, blade pointing right; (x, y) = body centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    L = 120*ext; ctx.move_to(150, -18); ctx.line_to(150 + L, -18)
    if broken: ctx.line_to(150 + L, 18)
    else: ctx.line_to(150 + L + 40, -18); ctx.line_to(150 + L, 18)
    ctx.line_to(150, 18); ctx.close_path(); ctx.set_source(lin(ctx, 0, -18, 0, 18, [(0, '#f4f6fa'), (0.5, '#a8acb8'), (1, '#6a6e78')])); ctx.fill_preserve(); outline(ctx, 2, 0.6)
    for k in range(1, 5): ctx.move_to(150 + k*L/5, -18); ctx.line_to(150 + k*L/5 - 14, 18); ctx.set_source_rgba(0.3, 0.3, 0.35, 0.6); ctx.set_line_width(1.5); ctx.stroke()
    rrect(ctx, -160, -40, 320, 80, 30); ctx.set_source(lin(ctx, 0, -40, 0, 40, [(0, '#fff07a'), (0.5, '#f2c81a'), (1, '#a8820a')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.6)
    rrect(ctx, -110, -44, 70, 22, 8); ctx.set_source_rgba(*hexc('#2a2a30')); ctx.fill()
    for k in range(6): ctx.rectangle(-140 + k*20, 4, 10, 26); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
    ctx.restore()

def window_live(ctx, t, opened=True, pots=True):
    x, y, w, h = WIN12
    if opened:
        for sx in (-1, 1):
            hx = x if sx < 0 else x + w
            ctx.move_to(hx, y); ctx.line_to(hx - sx*60, y + 30); ctx.line_to(hx - sx*60, y + h - 30); ctx.line_to(hx, y + h); ctx.close_path()
            ctx.set_source(lin(ctx, hx, 0, hx - sx*60, 0, [(0, '#e8dcc0'), (1, '#9a8e74')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.5)
            ctx.move_to(hx - sx*12, y + 40); ctx.line_to(hx - sx*48, y + 58); ctx.line_to(hx - sx*48, y + h - 58); ctx.line_to(hx - sx*12, y + h - 40); ctx.close_path(); ctx.set_source_rgba(0.6, 0.75, 0.9, 0.35); ctx.fill()
    else:
        ctx.rectangle(x, y, w, h); ctx.set_source_rgba(0.6, 0.75, 0.9, 0.22); ctx.fill(); ctx.move_to(x + w/2, y); ctx.line_to(x + w/2, y + h); ctx.set_source_rgba(*hexc('#e8dcc0')); ctx.set_line_width(10); ctx.stroke()
    for k in range(1, 8):
        bx = x + k*w/8; ctx.rectangle(bx - 5, y, 10, h); ctx.set_source(lin(ctx, bx - 5, 0, bx + 5, 0, [(0, '#5a5e68'), (0.5, '#b8bcc8'), (1, '#2a2c34')])); ctx.fill()
    ctx.rectangle(x, y + h*0.5 - 5, w, 10); ctx.set_source(lin(ctx, 0, y + h*0.5 - 5, 0, y + h*0.5 + 5, [(0, '#b8bcc8'), (1, '#2a2c34')])); ctx.fill()
    if pots:
        for k in range(4): pot(ctx, x + 40 + k*84, y + h + 20, 0.8, t, k)

def pot(ctx, x, y, s, t, k=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for j in range(7):
        a = -math.pi/2 + (j - 3)*0.42 + 0.03*math.sin(t*1.5 + j + k); ctx.move_to(0, -44); ctx.curve_to(14*math.cos(a), -44 + 30*math.sin(a), 34*math.cos(a), -54 + 40*math.sin(a), 40*math.cos(a), -50 + 50*math.sin(a))
        ctx.set_source_rgba(*hexc('#2a7a3a')); ctx.set_line_width(5); ctx.stroke()
        ellipse(ctx, 40*math.cos(a), -50 + 50*math.sin(a), 10, 6); ctx.set_source_rgba(*hexc('#3a9a4a')); ctx.fill()
        if j % 2 == 0: ctx.arc(34*math.cos(a), -56 + 44*math.sin(a), 6, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 0.97, 1); ctx.fill()
    ctx.move_to(-28, -46); ctx.line_to(28, -46); ctx.line_to(20, 0); ctx.line_to(-20, 0); ctx.close_path(); ctx.set_source(lin(ctx, -28, 0, 28, 0, [(0, '#d8743a'), (1, '#8a3a1a')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    rrect(ctx, -32, -52, 64, 12, 3); ctx.set_source_rgba(*hexc('#c8642a')); ctx.fill()
    ctx.restore()

def fan(ctx, x, y, t, on=True, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-5, -120, 10, 120); ctx.set_source_rgba(*hexc('#4a4a52')); ctx.fill()
    ang = t*14 if on else 0.4
    ctx.save(); ctx.scale(1, 0.25)
    for k in range(3):
        a = ang + k*2*math.pi/3; ctx.save(); ctx.rotate(a); rrect(ctx, 20, -26, 240, 52, 24); ctx.set_source_rgba(0.95, 0.95, 0.92, 0.35 if on else 1); ctx.fill(); ctx.restore()
    if on:
        ctx.arc(0, 0, 255, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.fill()
    ctx.restore()
    ellipse(ctx, 0, 0, 40, 18); ctx.set_source(lin(ctx, -40, 0, 40, 0, [(0, '#f4f4f0'), (1, '#9a9a94')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    if on:
        for k in range(3): ctx.arc(0, 0, 280 + k*18, math.pi*0.15 + k*0.1 + t*2, math.pi*0.35 + k*0.1 + t*2); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def desk_lamp(ctx, x, y, on=True, s=1.0):
    if on: glow(ctx, x + 40*s, y - 120*s, 300*s, (1, 0.85, 0.5), 0.55)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 50, 12); ctx.set_source_rgba(*hexc('#2a6a4a')); ctx.fill()
    ctx.move_to(0, 0); ctx.line_to(-20, -110); ctx.line_to(40, -170); ctx.set_source_rgba(*hexc('#2a6a4a')); ctx.set_line_width(10); ctx.stroke()
    ctx.move_to(10, -190); ctx.line_to(90, -150); ctx.line_to(70, -110); ctx.line_to(-10, -150); ctx.close_path(); ctx.set_source_rgba(*hexc('#2f8a5a')); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    ellipse(ctx, 60, -128, 26, 10); ctx.set_source_rgba(*(hexc('#fff6c8') if on else hexc('#5a5a5a'))); ctx.fill()
    ctx.restore()

def laptop(ctx, x, y, s=1.0, glow_=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-130, 0); ctx.line_to(130, 0); ctx.line_to(150, 14); ctx.line_to(-150, 14); ctx.close_path(); ctx.set_source_rgba(*hexc('#8a8e98')); ctx.fill()
    ctx.move_to(-120, 0); ctx.line_to(-110, -160); ctx.line_to(110, -160); ctx.line_to(120, 0); ctx.close_path(); ctx.set_source_rgba(*hexc('#3a3e48')); ctx.fill_preserve(); outline(ctx, 2, 0.6)
    ctx.restore()

def desk_front(ctx):
    ctx.rectangle(500, 760, 900, 40); ctx.set_source(lin(ctx, 0, 760, 0, 800, [(0, '#9a5a2a'), (1, '#5a2e10')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
    ctx.rectangle(520, 800, 860, 200); ctx.set_source(lin(ctx, 520, 0, 1380, 0, [(0, '#7a4220'), (1, '#4a2410')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
    for k in range(3):
        rrect(ctx, 1150, 820 + k*58, 200, 48, 6); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.fill(); rrect(ctx, 1225, 838 + k*58, 50, 10, 4); ctx.set_source(lin(ctx, 0, 0, 1, 0, [(0, '#f2cf6a'), (1, '#8a6a20')])); ctx.fill()

def easel(ctx, x, y, t, art_w=300, unfinished=0.35):
    ctx.set_source_rgba(*hexc('#8a5a2a')); ctx.set_line_width(14)
    ctx.move_to(x - 120, y); ctx.line_to(x, y - 640); ctx.line_to(x + 120, y); ctx.stroke(); ctx.move_to(x, y - 640); ctx.line_to(x, y - 40); ctx.stroke()
    ctx.rectangle(x - 170, y - 300, 340, 20); ctx.set_source_rgba(*hexc('#6a3a1a')); ctx.fill()
    ctx.save(); ctx.rectangle(x - art_w/2, y - 300 - art_w*1.2, art_w, art_w*1.2); ctx.clip(); art_nila(ctx, x - art_w/2, y - 300 - art_w*1.2, art_w, art_w*1.2, t, unfinished); ctx.restore()
    ctx.rectangle(x - art_w/2, y - 300 - art_w*1.2, art_w, art_w*1.2); ctx.set_source_rgba(*hexc('#f2ecdc')); ctx.set_line_width(6); ctx.stroke()

def ladder(ctx, x, y, h=560):
    for sx in (-1, 1):
        ctx.move_to(x + sx*110, y); ctx.line_to(x + sx*30, y - h); ctx.set_source(lin(ctx, 0, 0, 1, 0, [(0, '#c8ccd4'), (1, '#8a8e98')])); ctx.set_line_width(14); ctx.stroke()
    for k in range(1, 6):
        yy = y - k*h/6; dx = 110 - 80*k/6
        ctx.move_to(x - dx, yy); ctx.line_to(x + dx, yy); ctx.set_source_rgba(*hexc('#a8acb8')); ctx.set_line_width(9); ctx.stroke()

def generator(ctx, x, y, t, on=False):
    j = 2*math.sin(t*60) if on else 0
    ctx.save(); ctx.translate(x + j, y)
    rrect(ctx, -170, -190, 340, 190, 14); ctx.set_source(lin(ctx, 0, -190, 0, 0, [(0, '#f0c020'), (1, '#a87a10')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
    for k in range(6): ctx.rectangle(-140 + k*30, -160, 14, 80); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    rrect(ctx, 60, -150, 80, 50, 6); ctx.set_source_rgba(*hexc('#1a1a1a')); ctx.fill()
    ctx.arc(100, -125, 10, 0, 2*math.pi); ctx.set_source_rgba(*(hexc('#3aff6a') if on else hexc('#4a1a1a'))); ctx.fill()
    if on:
        for k in range(3): u = (t*0.8 + k/3) % 1; ellipse(ctx, -120 - 30*u, -210 - 120*u, 20 + 30*u, 14 + 20*u); ctx.set_source_rgba(0.6, 0.6, 0.65, 0.35*(1 - u)); ctx.fill()
    ctx.restore()

# ------------------------------------------------------------------ props in hands
_orig_prop = chars.draw_prop
def my_prop(ctx, prop, x, y, hh, f, side, t):
    if prop == 'phone12':
        ctx.save(); ctx.translate(x, y - hh*0.1); rrect(ctx, -hh*0.12, -hh*0.22, hh*0.24, hh*0.44, hh*0.04); ctx.set_source_rgba(0.06, 0.06, 0.09, 1); ctx.fill(); ctx.restore()
        glow(ctx, x + f*hh*0.4, y - hh*0.2, hh*1.6, (1, 1, 0.9), 0.35)
    elif prop == 'cutter': cutter(ctx, x + f*hh*0.3, y - hh*0.05, hh/420, True)
    elif prop == 'brush':
        ctx.move_to(x, y); ctx.line_to(x + f*hh*0.5, y - hh*0.45); ctx.set_source_rgba(*hexc('#8a5a2a')); ctx.set_line_width(hh*0.06); ctx.stroke(); ctx.arc(x + f*hh*0.5, y - hh*0.45, hh*0.05, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2a6ae0')); ctx.fill()
    elif prop == 'canvas': ctx.save(); ctx.translate(x, y); ctx.rotate(0.15*f); ctx.rectangle(-hh*0.6, -hh*1.3, hh*1.2, hh*1.5); ctx.clip(); art_nila(ctx, -hh*0.6, -hh*1.3, hh*1.2, hh*1.5, t); ctx.restore()
    elif prop == 'teaglass':
        ctx.move_to(x - hh*0.1, y - hh*0.3); ctx.line_to(x + hh*0.1, y - hh*0.3); ctx.line_to(x + hh*0.08, y); ctx.line_to(x - hh*0.08, y); ctx.close_path(); ctx.set_source_rgba(0.85, 0.9, 1, 0.55); ctx.fill()
        ctx.rectangle(x - hh*0.085, y - hh*0.22, hh*0.17, hh*0.22); ctx.set_source_rgba(*hexc('#b8742a', 0.9)); ctx.fill()
    else: _orig_prop(ctx, prop, x, y, hh, f, side, t)
chars.draw_prop = my_prop

_ST = []
def stamp(ctx, lab, x=1740, y=90): _ST.append(lab)
def stamp_now(ctx, lab, x=1740, y=90):
    w = text_w(ctx, lab, 34) + 40; x = min(x, W - w/2 - 30)
    rrect(ctx, x - w/2, y - 34, w, 62, 10); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.78); ctx.fill(); text(ctx, lab, x, y + 10, 34, '#ffd23f')
def sepia(ctx): ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.55, 0.38, 0.15, 0.30); ctx.fill()
def nightwash(ctx, a=0.45): ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.02, 0.03, 0.10, a); ctx.fill()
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
E_H = F + 26     # hall feet line
def hall_world(ctx, t, b, people=(), state='before', opened=False, dark=0.0, torch=None, sw_down=False):
    bgs.paint(ctx, 'hall12')
    gframe(ctx, 560, 470, 200, 250, 'temple', t)
    gframe(ctx, CENTER[0], CENTER[1], 340, 420, 'nila', t, cut=(state != 'before'))
    if sw_down:
        sx, sy = SWB; rrect(ctx, sx - 12, sy - 10, 24, 60, 6); ctx.set_source_rgba(*hexc('#c8202a')); ctx.fill()
    window_live(ctx, t, opened)
    people_draw(ctx, t, b, people, E_H)
    if dark > 0: darkness(ctx, dark, torch)

def hall2_world(ctx, t, b, people=(), lift=0.0, hidden=True, dark=0.0, torch=None, blade=True):
    bgs.paint(ctx, 'hall12b')
    gframe(ctx, 520, 470, 240, 300, 'boats', t)
    if hidden and lift > 0: canvas_roll(ctx, 860 - 150, 470 - 180, 300, 360, t)
    gframe(ctx, 860, 470, 300, 380, 'elephant', t, off=16 if hidden else 0, lift=lift)
    gframe(ctx, 1200, 470, 240, 300, 'lotus', t)
    if blade: blade_tip(ctx, 905, 1010, 0.5)
    people_draw(ctx, t, b, people, E_H)
    if dark > 0: darkness(ctx, dark, torch)

def off_world(ctx, t, b, people=(), fan_on=False, lamp_on=False, dark=0.0, drawer=0.0, seat=None):
    bgs.paint(ctx, 'off12')
    if seat: people_draw(ctx, t, b, [seat], 1000)
    desk_front(ctx)
    if drawer > 0:
        rrect(ctx, 1140, 878 + 40*drawer, 220, 56, 6); ctx.set_source(lin(ctx, 0, 0, 1, 0, [(0, '#8a4a22'), (1, '#5a2a10')])); ctx.fill_preserve(); outline(ctx, 2, 0.6)
        cutter(ctx, 1235, 900 + 40*drawer, 0.28, True)
    laptop(ctx, 960, 760, 0.9); desk_lamp(ctx, 640, 760, lamp_on, 0.9)
    fan(ctx, 960, 190, t, fan_on, 0.9)
    people_draw(ctx, t, b, people, 1050)
    if dark > 0: darkness(ctx, dark, (960, 680), 300)

def studio_world(ctx, t, b, people=(), dark=0.0, torch=None, raj_up=False):
    bgs.paint(ctx, 'studio12')
    easel(ctx, 520, 1000, t)
    ladder(ctx, 960, 1000, 560)
    people_draw(ctx, t, b, people, E_H)
    if raj_up: human(ctx, 960, 1000 - 330, SI, RAJEEV, dict(face=1, expr='scared' if dark else 'neutral', arm_l='up', arm_r='up', talk=talk_of(b, 'R', t)), t, shadow=False)
    if dark > 0: darkness(ctx, dark, torch, 330)

def ext_world(ctx, t, b, people=(), dark=False, sasi=False):
    bgs.paint(ctx, 'ext12_dark' if dark else 'ext12')
    if sasi:
        human(ctx, 1600, 905, SI*0.74, SASI, dict(face=-1, expr='smile', arm_r='give', give_prop='teaglass', talk=talk_of(b, 'S', t)), t, shadow=False)
        ctx.rectangle(1380, 790, 480, 110); ctx.set_source(lin(ctx, 0, 790, 0, 900, [(0, '#8a5a30'), (1, '#4a2a14')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
    people_draw(ctx, t, b, people, 960)

def yard_world(ctx, t, b, people=(), gen_on=False, sasi=True, sep=False):
    bgs.paint(ctx, 'yard12')
    generator(ctx, 860, 1010, t, gen_on)
    if sasi:
        ctx.save(); ctx.rectangle(1150, 0, 770, 600); ctx.clip()
        human(ctx, 1420, 1000, SI, SASI, dict(face=-1, expr='smile', arm_l='up', talk=talk_of(b, 'S', t)), t, shadow=False); ctx.restore()
    people_draw(ctx, t, b, people, 1040)
    if sep: sepia(ctx)

LX = {'I': 520, 'R': 960, 'X': 1400}
LLAB = {'I': 'വിദ്യാർത്ഥിനി', 'R': 'ഇലക്ട്രീഷ്യൻ', 'X': 'മാനേജർ'}
LNAME = {'I': 'നിഷ', 'R': 'രാജീവൻ', 'X': 'അലക്സ്'}
def lineup_world(ctx, t, b, focus=None, poses=None):
    bgs.paint(ctx, 'lineup'); poses = poses or {}
    for k in ('I', 'R', 'X'):
        x = LX[k]; po = dict(face=1 if x < 960 else (-1 if x > 960 else 1), expr='neutral'); po.update(poses.get(k, {})); po['talk'] = talk_of(b, k, t)
        if focus and k != focus: ctx.push_group(); human(ctx, x, bgs.LINE_FLOOR, bgs.LINE_S, SPEC[k], po, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.45)
        else:
            if focus: glow(ctx, x, 600, 300, (1, 0.95, 0.75), 0.2)
            human(ctx, x, bgs.LINE_FLOOR, bgs.LINE_S, SPEC[k], po, t)
        rrect(ctx, x - 198, bgs.LINE_FLOOR + 8, 396, 70, 12); ctx.set_source_rgba(0.03, 0.03, 0.08, 0.9); ctx.fill(); ftext(ctx, LNAME[k] + ' – ' + LLAB[k], x, bgs.LINE_FLOOR + 54, 30, '#ffd23f', 376)
def lineup_head_cam(k, z=2.6): g = geo(SPEC[k]); return (LX[k], bgs.LINE_FLOOR + g['hc']*bgs.LINE_S + 80, z)

# ------------------------------------------------------------------ cards
def bigmark(ctx, x, y, n, label, p, side=1, k=1.5):
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); marker(ctx, 0, 0, n, label, p, side); ctx.restore()

def lab(ctx, s, x, y, p, col='#ffffff', size=44, bg=(0.02, 0.03, 0.1, 0.85), maxw=700):
    if p <= 0.01: return
    w = min(text_w(ctx, s, size), maxw) + 50; ctx.save(); ctx.translate(x, y); sc = back(clamp(p)); ctx.scale(sc, sc)
    rrect(ctx, -w/2, -size*0.95, w, size*1.6, 14); ctx.set_source_rgba(*bg); ctx.fill(); ftext(ctx, s, 0, size*0.32, size, col, maxw); ctx.restore()

def title_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_red'); glow(ctx, 520, 540, 520, (1, 0.85, 0.45), 0.4); q = back(prog(lt_, 0.1, 0.5)) + 0.001
    ctx.save(); ctx.translate(520, 540); ctx.scale(q, q); gframe(ctx, 0, 0, 520, 640, 'nila', t, cut=True); ctx.restore()
    text(ctx, '?', 520, 600 + 12*math.sin(t*3), 220, '#ffd23f'); ftext(ctx, 'ഡിറ്റക്ടീവ് അർജുൻ', 1340, 190, 56, '#f0c860', alpha=prog(lt_, 0.1, 0.4))
    for k, (tx, yy, sz, c) in enumerate((('ആരാണ്', 400, 100, '#ffffff'), ('രാജകീയ ചിത്രം', 560, 130, '#ffd23f'), ('മോഷ്ടിച്ചത്?', 710, 100, '#ffffff'))): ftext(ctx, tx, 1340, yy, sz, c, 900, alpha=prog(lt_, 0.2 + k*0.2, 0.3))

def paint_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue'); glow(ctx, 600, 540, 560, (1, 0.85, 0.45), 0.35); q = back(prog(lt_, 0.0, 0.45)) + 0.001
    ctx.save(); ctx.translate(600, 540); ctx.scale(q, q); gframe(ctx, 0, 0, 560, 700, 'nila', t); ctx.restore()
    ftext(ctx, '"നിലാവ്"', 1360, 300, 96, '#ffd23f', 900, alpha=prog(lt_, 0.2, 0.3)); ftext(ctx, '150 വർഷം പഴക്കം', 1360, 420, 58, '#9ad0ff', 900, alpha=prog(lt_, 0.4, 0.3))
    ftext(ctx, 'വിളക്കുമായി രാജകുമാരി', 1360, 520, 52, '#ffffff', 900, alpha=prog(lt_, 0.6, 0.3))
    sc = back(prog(lt_, 1.8, 0.4)) + 0.001; ctx.save(); ctx.translate(1360, 730); ctx.scale(sc, sc); rrect(ctx, -300, -100, 600, 180, 30); ctx.set_source_rgba(0.04, 0.24, 0.12, 0.95); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#2ad06a')); ctx.set_line_width(8); ctx.stroke(); ftext(ctx, '₹5 കോടി', 0, 25, 120, '#ffffff', 540); ctx.restore()

def win_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card')
    ctx.save(); ctx.translate(960, 520); ctx.scale(1.7, 1.7); ctx.translate(-1615, -540)
    x, y, w, h = WIN12; ctx.rectangle(x - 26, y - 26, w + 52, h + 70); ctx.set_source_rgba(*hexc('#7a2a34')); ctx.fill()
    ctx.rectangle(x, y, w, h); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#0a1030'), (1, '#1e2a50')])); ctx.fill()
    ctx.rectangle(x - 36, y + h + 20, w + 72, 22); ctx.set_source(lin(ctx, 0, y + h + 20, 0, y + h + 42, [(0, '#f4ead4'), (1, '#b8ac94')])); ctx.fill()
    rnd = random.Random(5)
    for k in range(120): ctx.arc(x - 30 + rnd.uniform(0, w + 60), y + h + 24 + rnd.uniform(0, 14), 1.2, 0, 2*math.pi); ctx.set_source_rgba(0.45, 0.38, 0.3, 0.6); ctx.fill()
    window_live(ctx, t, True)
    ctx.restore()
    if mode == 'show': bigmark(ctx, 1420, 260, 1, 'ഇരുമ്പ് അഴികൾ', prog(lt_, 0.5, 0.3), -1); bigmark(ctx, 1500, 900, 2, 'മുല്ലച്ചട്ടികൾ', prog(lt_, 1.2, 0.3), -1)
    if mode == 'e1':
        p = prog(lt_, 0.3, 0.4); bx0 = 960 + (1450 + 3*330/8 - 1615)*1.7; bx1 = bx0 + 330/8*1.7
        ctx.move_to(bx0 + 6, 520); ctx.line_to(bx1 - 6, 520); ctx.set_source_rgba(*hexc('#ffd23f', p)); ctx.set_line_width(6); ctx.stroke()
        lab(ctx, '10 സെ.മീ', (bx0 + bx1)/2, 450, p, '#ffd23f', 46)
        q = prog(lt_, 1.5, 0.4); ctx.save(); ctx.translate(380, 560); ctx.scale(back(q) + 0.001, back(q) + 0.001); ctx.arc(0, 0, 120, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e8b080')); ctx.fill(); ctx.restore()
        lab(ctx, 'ഒരാളുടെ തല: 15 സെ.മീ', 380, 760, q, '#ffffff', 40); xmark(ctx, 380, 560, 120, prog(lt_, 2.6, 0.3))
    if mode == 'e2':
        for k in range(4): tick(ctx, 960 + (1450 + 40 + k*84 - 1615)*1.7, 1000, 34, prog(lt_, 0.3 + k*0.25, 0.3))
        lab(ctx, 'ഒന്നും അനങ്ങിയിട്ടില്ല', 960, 160, prog(lt_, 1.4, 0.3), '#2ad06a', 50)
        lab(ctx, 'അകത്തു നിന്ന് തുറന്നു', 960, 300, prog(lt_, 3.2, 0.3), '#ffd23f', 50)

def street_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card')
    for i, (cx, src, crop, title_, col) in enumerate(((490, 'ext12_dark', (240, 300), 'ഗാലറി', '#ff6a5a'), (1430, 'ext12', (980, 330), 'ചായക്കടയും തെരുവും', '#2ad06a'))):
        panel(ctx, cx - 420, 180, 840, 640, '#141a30', col)
        ctx.save(); rrect(ctx, cx - 405, 195, 810, 610, 18); ctx.clip(); ctx.translate(cx - 405, 195); ctx.scale(0.75, 0.75); ctx.translate(-crop[0], -crop[1] + 40); bgs.paint(ctx, src); ctx.restore()
        ftext(ctx, title_, cx, 880, 52, '#ffffff', 800)
        if mode == 'e':
            lab(ctx, 'ഇരുട്ട്' if i == 0 else 'കറന്റ് ഉണ്ട്', cx, 990, prog(lt_, 0.3 + i*0.6, 0.3), col, 54)

def switch_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    ctx.save(); ctx.translate(700, 560); ctx.scale(3.2, 3.2)
    rrect(ctx, -60, -90, 120, 180, 10); ctx.set_source(lin(ctx, -60, 0, 60, 0, [(0, '#d8dce4'), (1, '#6a6e78')])); ctx.fill_preserve(); outline(ctx, 2, 0.6)
    rrect(ctx, -30, -60, 60, 120, 8); ctx.set_source_rgba(*hexc('#2a2a30')); ctx.fill()
    p = sprog(lt_, 0.8, 0.6); yy = -40 + 70*p
    rrect(ctx, -16, yy - 18, 32, 36, 6); ctx.set_source_rgba(*hexc('#d8202a')); ctx.fill()
    ftext(ctx, 'ഓൺ', 0, -70, 13, '#2a2a30'); ftext(ctx, 'ഓഫ്', 0, 84, 13, '#2a2a30')
    ctx.restore()
    hx = 760; hy = 560 - 128 + 224*sprog(lt_, 0.8, 0.6)
    ctx.move_to(hx + 420, hy + 400); ctx.line_to(hx + 60, hy + 30); ctx.set_source_rgba(*hexc('#16161f')); ctx.set_line_width(90); ctx.stroke()
    ellipse(ctx, hx + 40, hy + 10, 60, 44); ctx.set_source_rgba(*hexc('#c08a5a')); ctx.fill()
    ftext(ctx, 'മെയിൻ സ്വിച്ച്', 1420, 380, 70, '#ffffff', 800); lab(ctx, 'കൈ കൊണ്ട് ഓഫാക്കി!', 1420, 560, prog(lt_, 1.6, 0.3), '#ffd23f', 58)
    lab(ctx, 'നേരത്തെ ഒരുക്കിയ പദ്ധതി', 1420, 740, prog(lt_, 2.6, 0.3), '#ff8a7a', 50)

def frames_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'hall12b')
    gframe(ctx, 520, 470, 240, 300, 'boats', t); gframe(ctx, 860, 470, 300, 380, 'elephant', t, off=16); gframe(ctx, 1200, 470, 240, 300, 'lotus', t)
    for i, x in enumerate((520, 860, 1200)): bigmark(ctx, x, 230 if i != 1 else 200, i + 1, None, prog(lt_, 0.2 + i*0.2, 0.3), 1, 1.2)
    if mode == 'e':
        for i, (x, w_, wd) in enumerate(((520, 240, 10), (860, 300, 44), (1200, 240, 10))):
            x1 = x + w_/2; p = prog(lt_, 0.4 + i*0.5, 0.3)
            ctx.rectangle(x1, 650 if i != 1 else 690, wd, 14); ctx.set_source_rgba(*hexc('#ffd23f', p)); ctx.fill()
            lab(ctx, 'ഇരട്ടി നിഴൽ' if i == 1 else 'നേർത്ത നിഴൽ', x, 790 if i != 1 else 830, p, '#ffd23f' if i == 1 else '#ffffff', 36, maxw=300)

def side_card(ctx, t, lt_):
    bgs.paint(ctx, 'card'); ftext(ctx, 'മുകളിൽ നിന്ന് നോക്കിയാൽ', 960, 140, 60, '#ffffff', 1200)
    ctx.rectangle(160, 640, 1600, 70); ctx.set_source(lin(ctx, 0, 640, 0, 710, [(0, '#2e6a5a'), (1, '#1e4a3e')])); ctx.fill(); lab(ctx, 'ചുമര്', 960, 790, 1, '#ffffff', 40)
    for i, (cx, w_, gap) in enumerate(((420, 300, 0), (960, 380, 70), (1500, 300, 0))):
        p = prog(lt_, 0.2 + i*0.3, 0.3)
        if gap:
            q = prog(lt_, 1.6, 0.4); rrect(ctx, cx - w_/2 + 20, 600, w_ - 40, 30, 6); ctx.set_source_rgba(*hexc('#3a4aaa', q)); ctx.fill(); lab(ctx, 'നിലാവ് ചിത്രം', cx + 330, 600, q, '#9ad0ff', 40)
        rrect(ctx, cx - w_/2, 640 - gap - 40, w_, 40, 6); ctx.set_source(lin(ctx, 0, 0, 1, 0, GOLDF)); ctx.fill_preserve(); outline(ctx, 2, 0.6)
        ctx.rectangle(cx + w_/2, 640 - gap - 2, 14 + gap*0.6, gap + 2) if gap else ctx.rectangle(cx + w_/2, 638, 12, 2); ctx.set_source_rgba(0, 0, 0, 0.5); ctx.fill()
        marker(ctx, cx, 640 - gap - 90, i + 1, None, p)
    lab(ctx, 'ഫ്രെയിം ചുമരിൽ നിന്ന് അകന്നു', 960, 900, prog(lt_, 0.8, 0.3), '#ffd23f', 46)
    lab(ctx, 'പിന്നിൽ, എന്തോ ഉണ്ട്!', 960, 1010, prog(lt_, 2.4, 0.3), '#ff8a7a', 50)

def blade_card(ctx, t, lt_):
    bgs.paint(ctx, 'card')
    panel(ctx, 160, 200, 760, 680, '#3a2414', '#e0a040'); ctx.save(); rrect(ctx, 175, 215, 730, 650, 18); ctx.clip()
    ctx.rectangle(175, 215, 730, 650); ctx.set_source(lin(ctx, 0, 215, 0, 865, [(0, '#7a4a26'), (1, '#5a3418')])); ctx.fill()
    for k in range(8): ctx.rectangle(175, 215 + k*84, 730, 4); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    blade_tip(ctx, 540, 540, 3.2, 0.4); glow(ctx, 540, 540, 200, (1, 1, 1), 0.2); ctx.restore()
    marker(ctx, 680, 430, 1, None, prog(lt_, 0.3, 0.3))
    ftext(ctx, 'സ്നാപ്പ് കട്ടർ ബ്ലേഡ്', 1400, 300, 54, '#ffffff', 800)
    cutter(ctx, 1240, 520, 0.8, False)
    q = prog(lt_, 1.0, 0.4); ctx.save(); ctx.translate(1240 + 0.8*(150 + 120 + 20), 520); ctx.arc(0, 0, 50, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffd23f', q)); ctx.set_line_width(6); ctx.stroke(); ctx.restore()
    lab(ctx, 'ഒടിഞ്ഞ മുന', 1400, 720, q, '#ffd23f', 54)

def search_card(ctx, t, lt_):
    bgs.paint(ctx, 'card')
    items = [('നിഷയുടെ ബാഗ്', '#c83a5a'), ('രാജീവന്റെ ടൂൾ ബോക്സ്', '#2a5aa0'), ('അലക്സിന്റെ ബ്രീഫ്കേസ്', '#3a3e4e'), ('ഗോപിയുടെ ബാഗ്', '#8a7a4a')]
    for i, (s, col) in enumerate(items):
        x = 140 + (i % 2)*840; y = 170 + (i//2)*400; q = prog(lt_, 0.1 + i*0.3, 0.3); panel(ctx, x, y, 800, 360)
        rrect(ctx, x + 80, y + 110, 240, 180, 24); ctx.set_source(lin(ctx, 0, y + 110, 0, y + 290, [(0, lt(col, 0.2)), (1, dk(col, 0.3))])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
        ctx.arc(x + 200, y + 110, 50, math.pi, 2*math.pi); ctx.set_source_rgba(*hexc(dk(col, 0.4))); ctx.set_line_width(14); ctx.stroke()
        ftext(ctx, s, x + 540, y + 150, 40, '#ffffff', 420, alpha=q); lab(ctx, 'ചിത്രമില്ല', x + 540, y + 260, prog(lt_, 0.4 + i*0.3, 0.3), '#ff8a7a', 44); xmark(ctx, x + 200, y + 200, 70, prog(lt_, 0.5 + i*0.3, 0.3))

def video_scene(ctx, t, fan_on=True, lamp_on=True):
    """what Alex's recording shows (office, Alex sitting at the laptop, talking)"""
    bgs.paint(ctx, 'off12'); fan(ctx, 960, 190, t, fan_on, 0.9)
    human(ctx, 960, 1060, SI*1.05, ALEX, dict(face=1, expr='smile', talk=0.5 + 0.5*math.sin(t*9), arm_r='up' if math.sin(t*1.3) > 0.6 else 'down'), t)
    desk_front(ctx); desk_lamp(ctx, 640, 760, lamp_on, 0.9)

def phone_frame(ctx, t, lt_, marks=0):
    bgs.paint(ctx, 'card_blue')
    x0, y0, w0, h0 = 300, 110, 1320, 780
    rrect(ctx, x0 - 30, y0 - 30, w0 + 60, h0 + 60, 50); ctx.set_source_rgba(0.06, 0.06, 0.09, 1); ctx.fill()
    ctx.save(); ctx.rectangle(x0, y0, w0, h0); ctx.clip(); ctx.translate(x0, y0); ctx.scale(w0/W, h0/H); video_scene(ctx, t); ctx.restore()
    ctx.arc(x0 + 50, y0 + 50, 14, 0, 2*math.pi); ctx.set_source_rgba(1, 0.15, 0.15, 0.6 + 0.4*math.sin(t*6)); ctx.fill()
    rrect(ctx, x0 + w0 - 330, y0 + 20, 310, 60, 10); ctx.set_source_rgba(0, 0, 0, 0.6); ctx.fill(); ftext(ctx, 'രാത്രി 10:35', x0 + w0 - 175, y0 + 62, 38, '#ffffff', 290)
    rrect(ctx, x0 + 20, y0 + h0 - 80, 520, 60, 10); ctx.set_source_rgba(0, 0, 0, 0.6); ctx.fill(); ftext(ctx, 'വീഡിയോ കോൾ – ദുബായ്', x0 + 280, y0 + h0 - 38, 34, '#ffffff', 500)
    if marks:
        fx, fy = x0 + 960*w0/W, y0 + 190*h0/H; lx, ly = x0 + 690*w0/W, y0 + 640*h0/H
        for (px, py, r, s, d) in ((fx, fy, 190, 'ഫാൻ കറങ്ങുന്നു!', 0.3), (lx, ly, 110, 'വിളക്ക് കത്തുന്നു!', 1.6)):
            q = prog(lt_, d, 0.3)
            if q > 0: ctx.arc(px, py, r, 0, 2*math.pi*q); ctx.set_source_rgba(*hexc('#ff3a3a')); ctx.set_line_width(9); ctx.stroke()
            lab(ctx, s, px + (330 if px > 900 else -180), py + (0 if px > 900 else 170), q, '#ffd23f', 44)
    ftext(ctx, 'അലക്സിന്റെ റെക്കോർഡിങ്', 960, 990, 44, '#9ad0ff', 1000)

def timeline_card(ctx, t, lt_):
    bgs.paint(ctx, 'card'); ftext(ctx, 'സമയരേഖ', 960, 150, 64, '#ffffff', 800)
    x0, x1, y = 260, 1660, 560
    def X(m): return x0 + (x1 - x0)*(m - 10)/40
    ctx.rectangle(x0, y - 4, x1 - x0, 8); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    for m in (10, 15, 20, 25, 30, 35, 40, 45, 50):
        ctx.rectangle(X(m) - 2, y - 18, 4, 36); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill(); ftext(ctx, f'10:{m:02d}', X(m), y + 70, 30, '#ffffff', 140)
    p = prog(lt_, 0.3, 0.6); rrect(ctx, X(15), y - 190, (X(45) - X(15))*p, 80, 14); ctx.set_source_rgba(*hexc('#2a6ae0')); ctx.fill()
    lab(ctx, 'വീഡിയോ കോൾ (അലക്സ് പറഞ്ഞത്)', (X(15) + X(45))/2, y - 250, p, '#9ad0ff', 36)
    q = prog(lt_, 1.4, 0.5); rrect(ctx, X(30), y + 120, X(40) - X(30), 80, 14); ctx.set_source_rgba(0.05, 0.05, 0.05, q); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#ff5a4a', q)); ctx.set_line_width(4); ctx.stroke()
    lab(ctx, 'ഗാലറിയിൽ കറന്റില്ല', (X(30) + X(40))/2, y + 260, q, '#ff8a7a', 40)
    r = prog(lt_, 2.6, 0.4); ctx.move_to(X(35), y - 110); ctx.line_to(X(35), y + 120); ctx.set_source_rgba(*hexc('#ffd23f', r)); ctx.set_line_width(6); ctx.set_dash([14, 10]); ctx.stroke(); ctx.set_dash([])
    lab(ctx, '10:35', X(35), y - 80, r, '#ffd23f', 40)

def cutter_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue'); ftext(ctx, 'അലക്സിന്റെ മേശവലിപ്പിൽ', 960, 150, 60, '#ffffff', 1200)
    cutter(ctx, 760, 520, 1.3, True)
    p = sprog(lt_, 1.2, 1.0); tx = lerp(1500, 760 + 1.3*(150 + 120) + 22, p); ty = lerp(820, 520, p)
    blade_tip(ctx, tx, ty, 1.3, lerp(0.8, 0.0, p))
    if p >= 1: tick(ctx, 1360, 360, 50, prog(lt_, 2.3, 0.3)); lab(ctx, 'കൃത്യമായി ചേരുന്നു!', 960, 860, prog(lt_, 2.4, 0.3), '#2ad06a', 60)
    lab(ctx, 'നിലത്തു കിട്ടിയ കഷണം', 1500, 930, 1 - p, '#ffd23f', 36)

def recap_card(ctx, t, lt_):
    bgs.paint(ctx, 'card')
    tiles = [('ജനലിലെ അഴികൾ', 'ആരും കടന്നിട്ടില്ല'), ('തെരുവിൽ കറന്റ്', 'സ്വിച്ച് ഓഫാക്കി'), ('ഫ്രെയിമിന്റെ നിഴൽ', 'ചിത്രം പിന്നിൽ'), ('അലക്സിന്റെ വീഡിയോ', 'രാത്രി 10:35')]
    for i, (a, b2) in enumerate(tiles):
        x = 140 + (i % 2)*840; y = 250 + (i//2)*325; q = prog(lt_, 0.1 + i*0.2, 0.3); panel(ctx, x, y, 800, 300)
        ctx.save(); rrect(ctx, x + 40, y + 40, 330, 220, 14); ctx.clip()
        if i == 0: ctx.translate(x + 40, y + 40); ctx.scale(0.5, 0.5); ctx.translate(-1400, -260); bgs.paint(ctx, 'hall12'); window_live(ctx, t, True)
        elif i == 1: ctx.translate(x + 40, y + 40); ctx.scale(0.4, 0.4); ctx.translate(-1300, -420); bgs.paint(ctx, 'ext12')
        elif i == 2: ctx.translate(x + 40, y + 40); ctx.scale(0.42, 0.42); ctx.translate(-480, -180); bgs.paint(ctx, 'hall12b'); gframe(ctx, 860, 470, 300, 380, 'elephant', t, off=10)
        else: ctx.translate(x + 40, y + 40); ctx.scale(330/W, 220/H*1.0); video_scene(ctx, t)
        ctx.restore()
        marker(ctx, x + 50, y + 50, i + 1, None, q); ftext(ctx, a, x + 590, y + 135, 40, '#ffffff', 390, alpha=q); ftext(ctx, b2, x + 590, y + 210, 44, '#ffd23f', 390, alpha=q)

def end_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue'); glow(ctx, 960, 830, 300, (1, 0.85, 0.45), 0.4); gframe(ctx, 960, 830, 260, 320, 'nila', t)
    human(ctx, 230, 1040, 0.95, ARJUN, dict(face=1, expr='smile', arm_r='wave'), t); human(ctx, 1640, 1040, 0.95, MEENU, dict(face=-1, expr='laugh', arm_l='chips', arm_r='eat'), t)
    ftext(ctx, 'നിങ്ങൾ കള്ളനെ കണ്ടുപിടിച്ചോ?', W/2, 200, 70, '#ffffff', 1100, alpha=prog(lt_, 0.1, 0.4)); ftext(ctx, 'ഉത്തരം കമന്റ് ചെയ്യൂ!', W/2, 300, 58, '#ffd23f', 1100, alpha=prog(lt_, 0.6, 0.4))
    q = prog(lt_, 2.5, 0.4); pp = 1 + 0.05*math.sin(t*6); ctx.save(); ctx.translate(W/2, 440); ctx.scale(back(q)*pp + 0.001, back(q)*pp + 0.001); rrect(ctx, -330, -70, 660, 140, 70); ctx.set_source_rgba(*hexc('#e62117')); ctx.fill()
    ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(66); e = ctx.text_extents('SUBSCRIBE'); ctx.move_to(-e.width/2 - e.x_bearing, 24); ctx.set_source_rgba(1, 1, 1, 1); ctx.show_text('SUBSCRIBE'); ctx.restore()
    ftext(ctx, 'കൂടുതൽ രഹസ്യങ്ങൾക്ക്', W/2, 585, 50, '#ffffff', 1000, alpha=q)

# ------------------------------------------------------------------ shots
def sub_index(lt_, dur, n_sub): return min(n_sub - 1, int(lt_/(dur/n_sub)))
def fcam(k, x, z=3.0, floor=F, s=SI, dy=40): g = geo(SPEC[k]); return (x, floor + g['hc']*s + dy*(3.0/z), z)
def wk(p): return 0.6 if 0 < p < 1 else 0

HALL = ('hall_wide', 'paint_cu', 'varma_hall', 'varma_walk', 'gopi_door', 'lights_off', 'dark_hall', 'gopi_torch', 'lights_on', 'empty_frame', 'varma_shock', 'frame_cu', 'window_open',
        'meenu_hall', 'arjun_hall', 'win_group', 'alex_win', 'alex_win_cu', 'meenu_win', 'arjun_win', 'meenu_shock', 'varma_cu', 'switch_box', 'search_hall', 'raj_cu', 'gopi_cu', 'meenu_cu2',
        'varma_cu2', 'point_wide', 'alex_shock', 'alex_angry', 'alex_angry2', 'arjun_point_cu', 'alex_confess', 'police_take', 're_switch', 're_cut', 'varma_thanks', 'end_group', 'meenu_end', 'meenu_end_cu', 'arjun_laugh')
HALL2 = ('three_frames', 'arjun_look', 'frame_lift', 'canvas_found', 'varma_happy', 'blade_floor', 'arjun_blade', 'meenu_proud', 're_hide')
OFF = ('alex_office', 'fb_office', 'drawer_open', 're_office')
STUDIO = ('nisha_easel', 'raj_ladder', 'fb_studio', 'fb_ladder')
EXT = ('ext_wide', 'ext_board', 'arrive_ext', 'arrive_cu', 'tea_walk', 'sasi_cu', 'meenu_tea')
YARD = ('gen_shed', 'gen_fb', 'gen_fb_cu')

def shot(name, b, t, lt_, dur):
    sec = b['sec']; E = E_H
    mp = dict(arm_l='chips', arm_r='eat' if b.get('meenu_eat') else 'down', expr='smile' if b['spk'] == 'M' else 'neutral')
    ap = dict(arm_l='notebook', arm_r='write' if b['spk'] != 'A' else 'chin', expr='think')
    if name in HALL:
        people = []; state = 'after'; opened = True; dark = 0.0; torch = None; st = None; swd = False
        if name in ('hall_wide', 'paint_cu', 'varma_hall', 'varma_walk', 'gopi_door'):
            state = 'before'; opened = False
            if name == 'hall_wide': people = [('V', 640, E, SI, dict(face=1, expr='smile'))]; st = 'രാത്രി 10:00'
            if name == 'varma_hall': people = [('V', 640, E, SI, dict(face=1, expr='smile', arm_r='point'))]
            if name == 'varma_walk': p = prog(lt_, 0, 3.0); people = [('V', lerp(1500, 1100, p), E, SI, dict(face=-1, expr='smile', walk=wk(p)))]
            if name == 'gopi_door': people = [('G', 520, E, SI, dict(face=1, expr='neutral', arm_r='hold', hold_prop='torch'))]
        if name in ('lights_off', 'dark_hall', 'gopi_torch', 're_switch', 're_cut'):
            state = 'before' if name in ('lights_off', 'dark_hall', 'gopi_torch', 're_switch') else 'after'; opened = False
            if name == 'lights_off': dark = 0.86*prog(lt_, 1.6, 0.15); st = 'രാത്രി 10:30'
            if name == 'dark_hall': dark = 0.86; torch = (860 + 200*math.sin(t*0.8), 520)
            if name == 'gopi_torch': dark = 0.82; people = [('G', 700, E, SI, dict(face=-1, expr='shock', arm_r='torch'))]; torch = (520, 620)
            if name == 're_switch': dark = 0.55; swd = lt_ > 1.4; people = [('X', 1180, E, SI, dict(face=1, expr='smug', arm_r='up'))]; st = 'സംഭവിച്ചത്'
            if name == 're_cut':
                dark = 0.7; torch = (860, 470); st = 'സംഭവിച്ചത്'
                state = 'before' if lt_ < dur*0.5 else 'after'
                people = [('X', 1080, E, SI, dict(face=-1, expr='smug', arm_l='torch', arm_r='give', give_prop='cutter'))]
        if name == 'lights_on': state = 'after'; dark = 0.86*(1 - prog(lt_, 0.6, 0.2)); st = 'രാത്രി 10:40'
        if name in ('empty_frame', 'varma_shock', 'frame_cu'): people = [('V', 600, E, SI, dict(face=1, expr='shock', arm_l='up', arm_r='up'))] if name != 'frame_cu' else []
        if name == 'window_open': people = []
        if name in ('meenu_hall', 'arjun_hall'): people = [('V', 420, E, SI, dict(face=1, expr='sad')), ('A', 1120, E, SI, dict(ap, face=-1) if name == 'arjun_hall' else dict(face=-1, expr='neutral', arm_l='hip')), ('M', 1320, E, SI, dict(mp, face=-1, expr='sad' if name == 'meenu_hall' else 'smile'))]
        if name in ('win_group', 'alex_win', 'alex_win_cu', 'meenu_win', 'arjun_win', 'meenu_shock', 'varma_cu'):
            people = [('X', 1300, E, SI, dict(face=1, expr='neutral', arm_r='point' if name.startswith('alex_win') else 'down')), ('M', 1050, E, SI, dict(mp, face=1, expr='shock' if name == 'meenu_shock' else ('smile' if name == 'meenu_win' else 'neutral'), arm_r='up' if name == 'meenu_win' else mp['arm_r'])),
                      ('A', 820, E, SI, dict(ap, face=1, look=(0.6, 0)) if name != 'arjun_win' else dict(face=1, arm_r='chin', arm_l='hip', expr='think')), ('V', 560, E, SI, dict(face=1, expr='scared' if name == 'varma_cu' else 'sad', arm_r='up' if name == 'varma_cu' else 'down'))]
        if name == 'switch_box': people = [('A', 1000, E, SI, dict(ap, face=1, look=(0.3, -0.6))), ('M', 760, E, SI, dict(mp, face=1))]; swd = True
        if name == 'search_hall': p = prog(lt_, 0, 3.2); people = [('A', lerp(1500, 700, p), E, SI, dict(ap, face=-1, walk=wk(p))), ('M', lerp(1700, 900, p), E, SI, dict(mp, face=-1, walk=wk(p)))]
        if name == 'raj_cu': people = [('R', 1100, E, SI, dict(face=-1, expr='neutral', arm_r='up')), ('A', 820, E, SI, dict(ap, face=1))]
        if name in ('gopi_cu', 'meenu_cu2', 'varma_cu2'):
            people = [('G', 1250, E, SI, dict(face=-1, expr='neutral', arm_r='hold', hold_prop='torch')), ('V', 1450, E, SI, dict(face=-1, expr='neutral')), ('A', 980, E, SI, dict(ap, face=1)), ('M', 760, E, SI, dict(mp, face=1, expr='angry' if name == 'meenu_cu2' else 'neutral'))]
        if name in ('point_wide', 'alex_shock', 'alex_angry', 'alex_angry2', 'arjun_point_cu', 'alex_confess'):
            xe = {'point_wide': 'shock', 'alex_shock': 'shock', 'alex_angry': 'angry', 'alex_angry2': 'angry', 'arjun_point_cu': 'scared', 'alex_confess': 'sad'}[name]
            people = [('V', 300, E, SI, dict(face=1, expr='angry')), ('M', 520, E, SI, dict(mp, face=1, expr='shock' if name == 'point_wide' else 'smile')),
                      ('A', 760, E, SI, dict(face=1, arm_l='hip', arm_r='point' if name in ('point_wide', 'alex_shock', 'arjun_point_cu') else 'chin', expr='neutral')),
                      ('X', 1180, E, SI, dict(face=-1, expr=xe, arm_l='up' if xe == 'shock' else ('hip' if xe == 'angry' else 'down'), look=(0, 0.9) if xe == 'sad' else (0, 0))),
                      ('I', 1430, E, SI, dict(face=-1, expr='shock')), ('R', 1640, E, SI, dict(face=-1, expr='shock'))]
        if name == 'police_take': p = prog(lt_, 0.1, 3.2); people = [('P', lerp(1200, 360, p), E, SI, dict(face=-1, walk=wk(p))), ('X', lerp(1400, 560, p), E, SI, dict(face=-1, expr='sad', arm_l='cuffed', arm_r='cuffed', walk=wk(p), look=(0, 0.8))), ('A', 1600, E, SI, dict(face=-1, arm_l='hip'))]
        if name in ('varma_thanks', 'end_group', 'meenu_end', 'meenu_end_cu', 'arjun_laugh'):
            state = 'before'; opened = False
            people = [('V', 560, E, SI, dict(face=1, expr='laugh')), ('A', 1000, E, SI, dict(face=-1 if name != 'arjun_laugh' else 1, expr='laugh' if name == 'arjun_laugh' else 'smile', arm_l='hip')), ('M', 1220, E, SI, dict(mp, face=-1, expr='laugh')),
                      ('I', 1430, E, SI, dict(face=-1, expr='smile')), ('G', 1640, E, SI, dict(face=-1, expr='smile'))]
        def d(ctx):
            hall_world(ctx, t, b, people, state, opened, dark, torch, swd)
            if name == 'frame_cu': marker(ctx, 1000, 330, 1, 'മുറിച്ചെടുത്തു', prog(lt_, 0.4, 0.3))
            if name == 'window_open': marker(ctx, 1440, 360, 2, 'തുറന്ന ജനൽ', prog(lt_, 0.4, 0.3), -1)
            if name == 'switch_box': marker(ctx, 1320, 360, 1, 'മെയിൻ സ്വിച്ച്', prog(lt_, 0.4, 0.3))
            if name in ('re_switch', 're_cut'): sepia(ctx)
            if st: stamp(ctx, st)
        pos = {p_[0]: p_[1] for p_ in people}
        def fc(k, z=2.4): return fcam(k, pos.get(k, 960), z, E)
        cams = {'hall_wide': [(960, 540, 1.0), (860, 520, 1.2)], 'paint_cu': [(860, 470, 2.2), (860, 440, 2.6)], 'varma_hall': [fc('V', 2.2), (760, 520, 1.4)], 'varma_walk': [(1200, 560, 1.3)],
                'gopi_door': [(560, 600, 1.6)], 'lights_off': [(960, 540, 1.1)], 'dark_hall': [(900, 520, 1.3)], 'gopi_torch': [(700, 600, 1.6)], 'lights_on': [(960, 540, 1.05)],
                'empty_frame': [(760, 520, 1.4)], 'varma_shock': [fc('V', 2.4)], 'frame_cu': [(860, 470, 2.3)], 'window_open': [(1615, 520, 2.0)], 'meenu_hall': [fc('M', 2.4), (1100, 600, 1.4)], 'arjun_hall': [fc('A', 2.4)],
                'win_group': [(1200, 560, 1.25)], 'alex_win': [(1350, 580, 1.6)], 'alex_win_cu': [fc('X', 2.4)], 'meenu_win': [fc('M', 2.3)], 'arjun_win': [fc('A', 2.3), (1400, 560, 1.6)],
                'meenu_shock': [fc('M', 2.5)], 'varma_cu': [fc('V', 2.4)], 'switch_box': [(1200, 500, 1.7), (1250, 440, 2.8)], 'search_hall': [(1000, 560, 1.15)], 'raj_cu': [fc('R', 2.4), (960, 600, 1.6)],
                'gopi_cu': [fc('G', 2.4), (1100, 600, 1.5)], 'meenu_cu2': [fc('M', 2.5)], 'varma_cu2': [fc('V', 2.4)], 'point_wide': [(960, 600, 1.08), (980, 620, 1.45)], 'alex_shock': [fc('X', 2.5)],
                'alex_angry': [fc('X', 2.4), (1000, 620, 1.6)], 'alex_angry2': [fc('X', 2.4)], 'arjun_point_cu': [fc('A', 2.4), (980, 640, 1.6)], 'alex_confess': [fc('X', 2.4), (1100, 640, 1.6)],
                'police_take': [(960, 580, 1.1), (760, 640, 1.5)], 're_switch': [(1220, 520, 1.6)], 're_cut': [(960, 520, 1.5)], 'varma_thanks': [fc('V', 2.2), (760, 640, 1.6)], 'end_group': [(1080, 560, 1.15)],
                'meenu_end': [(1200, 640, 1.8)], 'meenu_end_cu': [fc('M', 2.4), fc('M', 2.0)], 'arjun_laugh': [fc('A', 2.4)]}[name]
        return d, cams
    if name in HALL2:
        people = []; lift = 0.0; hidden = True; dark = 0.0; torch = None; st = None; blade = True
        if name in ('three_frames', 'arjun_look'): people = [('A', 1500, E, SI, dict(face=-1, arm_r='chin', arm_l='hip', expr='think')), ('M', 1720, E, SI, dict(mp, face=-1))]
        if name == 'frame_lift': lift = sprog(lt_, 0.4, 1.4); people = [('A', 1080, E, SI, dict(face=-1, arm_r='up', arm_l='hip', expr='think'))]
        if name in ('canvas_found', 'varma_happy', 'blade_floor', 'arjun_blade', 'meenu_proud'):
            lift = 1.0; people = [('A', 1080, E, SI, dict(face=-1 if name != 'arjun_blade' else -1, arm_r='chin' if name == 'arjun_blade' else 'hip', expr='smile' if name != 'arjun_blade' else 'think', look=(0, 0.7) if name == 'blade_floor' else (0, 0)))]
            if name in ('varma_happy', 'meenu_proud', 'arjun_blade'): people += [('V', 1360, E, SI, dict(face=-1, expr='laugh', arm_l='up', arm_r='up')), ('M', 1600, E, SI, dict(mp, face=-1, expr='laugh'))]
        if name == 're_hide':
            dark = 0.6; torch = (860, 470); st = 'സംഭവിച്ചത്'; lift = 0.6*(1 - sprog(lt_, 1.6, 1.0)); blade = False
            people = [('X', 1080, E, SI, dict(face=-1, expr='smug', arm_r='up', arm_l='torch'))]
        def d(ctx):
            hall2_world(ctx, t, b, people, lift, hidden, dark, torch, blade)
            if name == 'blade_floor': marker(ctx, 905, 950, 1, None, prog(lt_, 0.4, 0.3)); glow(ctx, 905, 1010, 80, (1, 1, 1), 0.3)
            if name == 'canvas_found': glow(ctx, 860, 470, 300, (1, 0.9, 0.6), 0.3*prog(lt_, 0.2, 0.6))
            if name == 're_hide': sepia(ctx)
            if st: stamp(ctx, st)
        pos = {p_[0]: p_[1] for p_ in people}
        def fc(k, z=2.4): return fcam(k, pos.get(k, 960), z, E)
        cams = {'three_frames': [(860, 500, 1.4), (1100, 560, 1.15)], 'arjun_look': [fc('A', 2.3), (860, 470, 1.8)], 'frame_lift': [(960, 520, 1.5)], 'canvas_found': [(860, 470, 2.0)],
                'varma_happy': [fc('V', 2.3), (1100, 600, 1.4)], 'blade_floor': [(905, 980, 3.0), (960, 700, 1.4)], 'arjun_blade': [fc('A', 2.4), (1200, 600, 1.4)], 'meenu_proud': [fc('M', 2.4), (1300, 620, 1.5)], 're_hide': [(960, 540, 1.4)]}[name]
        return d, cams
    if name in OFF:
        people = []; fan_on = False; lamp_on = False; dark = 0.0; drawer = 0.0; seat = None; st = None
        if name == 'alex_office': fan_on = True; lamp_on = True; seat = ('X', 960, 1000 + 60, SI*1.05, dict(face=1, expr='neutral'))
        if name == 'fb_office': seat = ('X', 960, 1060, SI*1.05, dict(face=1, expr='smile')); fan_on = True; lamp_on = True; st = 'അലക്സ് പറഞ്ഞത്'
        if name == 're_office': dark = 0.55; seat = ('X', 960, 1060, SI*1.05, dict(face=1, expr='smug')); st = 'സംഭവിച്ചത്'
        if name == 'drawer_open': fan_on = True; lamp_on = True; drawer = sprog(lt_, 0.3, 0.8); people = [('A', 600, 1050, SI, dict(face=1, arm_l='hip', arm_r='point', expr='neutral')), ('X', 1560, 1050, SI, dict(face=-1, expr='scared'))]
        def d(ctx):
            off_world(ctx, t, b, people, fan_on, lamp_on, dark, drawer, seat)
            if name in ('fb_office', 're_office'): sepia(ctx)
            if st: stamp(ctx, st)
        cams = {'alex_office': [(960, 560, 1.15), (960, 520, 1.6)], 'fb_office': [(960, 540, 1.3)], 're_office': [(960, 600, 1.4)], 'drawer_open': [(1000, 620, 1.2), (1250, 900, 2.6)]}[name]
        return d, cams
    if name in STUDIO:
        people = []; dark = 0.0; torch = None; up = name in ('raj_ladder', 'fb_ladder', 'fb_studio'); st = None
        people = [('I', 700, E, SI, dict(face=1, expr='smile', arm_r='give', give_prop='brush'))]
        if name in ('fb_studio', 'fb_ladder'):
            st = 'രാത്രി 10:30 – 10:40'; dark = 0.55; torch = (960, 520)
            people = [('I', 760, E, SI, dict(face=1, expr='scared', arm_r='up', arm_l='hold', hold_prop='phone12')), ('V', 1300, E, SI, dict(face=-1, expr='scared'))]
        def d(ctx):
            studio_world(ctx, t, b, people, dark, torch, up)
            if st: stamp(ctx, st)
        pos = {p_[0]: p_[1] for p_ in people}
        def fc(k, z=2.4): return fcam(k, pos.get(k, 960), z, E)
        cams = {'nisha_easel': [(620, 560, 1.4), fc('I', 2.3)], 'raj_ladder': [(960, 450, 1.5)], 'fb_studio': [(960, 540, 1.1)], 'fb_ladder': [(960, 480, 1.5), fc('I', 2.2)]}[name]
        return d, cams
    if name in EXT:
        people = []; dark = False; sasi = False; st = None
        if name == 'ext_wide': st = 'തിരുവനന്തപുരം'
        if name in ('arrive_ext', 'arrive_cu'): p = prog(lt_, 0, 3.0); people = [('A', lerp(1700, 1050, p), 960, SI*0.95, dict(face=-1, walk=wk(p), expr='neutral')), ('M', lerp(1900, 1250, p), 960, SI*0.95, dict(mp, face=-1, walk=wk(p))), ('V', 820, 960, SI*0.95, dict(face=1, expr='sad'))]; st = 'രാത്രി 10:55'
        if name == 'tea_walk': p = prog(lt_, 0, 3.0); people = [('A', lerp(900, 1240, p), 960, SI*0.95, dict(ap, face=1, walk=wk(p))), ('M', lerp(700, 1060, p), 960, SI*0.95, dict(mp, face=1, walk=wk(p)))]; sasi = True
        if name in ('sasi_cu', 'meenu_tea'): sasi = True; people = [('A', 1240, 960, SI*0.95, dict(ap, face=1)), ('M', 1060, 960, SI*0.95, dict(mp, face=1, arm_r='give' if name == 'meenu_tea' else mp['arm_r'], give_prop='teaglass'))]
        def d(ctx):
            ext_world(ctx, t, b, people, dark, sasi)
            if st: stamp(ctx, st)
        pos = {p_[0]: p_[1] for p_ in people}
        def fc(k, z=2.4): return fcam(k, pos.get(k, 960), z, 960, SI*0.95)
        cams = {'ext_wide': [(960, 540, 1.0), (900, 500, 1.15)], 'ext_board': [(780, 420, 2.2)], 'arrive_ext': [(1100, 600, 1.25)], 'arrive_cu': [fc('A', 2.3), fc('V', 2.3)], 'tea_walk': [(1250, 600, 1.3)],
                'sasi_cu': [(1600, 640, 2.2), (1400, 640, 1.6)], 'meenu_tea': [fc('M', 2.3), (1350, 650, 1.6)]}[name]
        return d, cams
    if name in YARD:
        gen_on = name != 'gen_fb' or lt_ > 1.0
        people = [('G', 600, 1040, SI, dict(face=1, expr='smile' if name != 'gen_shed' else 'neutral', arm_r='torch' if name == 'gen_shed' else 'up', arm_l='down'))]
        def d(ctx):
            yard_world(ctx, t, b, people, gen_on if name != 'gen_shed' else lt_ > dur*0.45, True, name.startswith('gen_fb'))
            stamp(ctx, 'ശശി പറഞ്ഞത്' if name.startswith('gen_fb') else 'രാത്രി 10:40')
        cams = {'gen_shed': [(860, 640, 1.3)], 'gen_fb': [(960, 560, 1.1)], 'gen_fb_cu': [(1300, 560, 1.7)]}[name]
        return d, cams
    if name.startswith('lineup'):
        foc = {'lineup_I': 'I', 'lineup_R': 'R', 'lineup_X': 'X'}.get(name)
        po = {'I': dict(expr='neutral', arm_r='hold', hold_prop='brush'), 'R': dict(expr='neutral'), 'X': dict(expr='smug', arm_l='hip')}
        def d(ctx): lineup_world(ctx, t, b, focus=foc, poses=po)
        return d, ([(960, 560, 1.0)] if not foc else [lineup_head_cam(foc, 2.4), lineup_head_cam(foc, 1.6)])
    C = {
        'title': lambda c: title_card(c, t, lt_), 'paint_card': lambda c: paint_card(c, t, lt_), 'win_card': lambda c: win_card(c, t, lt_, 'show'), 'q_win': lambda c: win_card(c, t, lt_, 'q'),
        'win_explain': lambda c: win_card(c, t, lt_, 'e1'), 'win_explain2': lambda c: win_card(c, t, lt_, 'e2'), 'street_card': lambda c: street_card(c, t, lt_, 'show'), 'q_power': lambda c: street_card(c, t, lt_, 'q'),
        'power_explain': lambda c: street_card(c, t, lt_, 'e'), 'switch_explain': lambda c: switch_card(c, t, lt_), 'search_card': lambda c: search_card(c, t, lt_),
        'q_frames': lambda c: frames_card(c, t, lt_, 'q'), 'frames_explain': lambda c: frames_card(c, t, lt_, 'e'), 'frames_side': lambda c: side_card(c, t, lt_), 'blade_card': lambda c: blade_card(c, t, lt_),
        'video_rec': lambda c: phone_frame(c, t, lt_, 0), 'recap': lambda c: recap_card(c, t, lt_), 'lie1': lambda c: timeline_card(c, t, lt_), 'lie2': lambda c: phone_frame(c, t, lt_, 1),
        'cutter_card': lambda c: cutter_card(c, t, lt_), 'end_card': lambda c: end_card(c, t, lt_),
    }
    return C[name], None
