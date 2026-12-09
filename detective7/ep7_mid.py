
# ================================================================== episode 7 cast / props / worlds / cards
def ftext(ctx, s, x, y, size, col='#ffffff', maxw=1700, alpha=1.0, stroke=None, sw=None):
    while size > 14 and text_w(ctx, s, size) > maxw: size *= 0.93
    return text(ctx, s, x, y, size, col, alpha=alpha, stroke=stroke, sw=sw)

HAMSA = dict(name='HAMSA', h=0.92, sex='m', skin='#b07a50', hair='#f0f0ea', hairstyle='receding', stache=None, beard='short',
             top='work', top_col='#f4f2ea', shirt='#f4f2ea', bottom='mundu', bot_col='#f4f1e8', border='#2a8a4a', shoe='chappal_blue',
             hat=None, glasses=None, build=1.08, kufi=True)
SURESH = dict(name='SURESH', h=0.95, sex='m', skin='#9a6440', hair='#15110e', hairstyle='short', stache='light', beard=None,
              top='work', top_col='#e8b830', shirt='#e8b830', bottom='trousers', bot_col='#3a3a48', shoe='chappal_blue',
              hat=None, glasses=None, build=0.86)
FATHIMA = dict(name='FATHIMA', h=0.84, sex='f', skin='#d4a070', hair='#120e0c', hairstyle='bun', stache=None, beard=None,
               top='kurta', top_col='#7a2a5a', shirt='#ffffff', bottom='churidar', bot_col='#e8d0e0', shoe='flat_sandal',
               hat=None, glasses=None, build=0.86, dupatta='#e86aa0', scarf='#e86aa0')
KUNJUMON = dict(name='KUNJUMON', h=0.9, sex='m', skin='#8e5a36', hair='#15110e', hairstyle='curly', stache='thick_grey', beard=None,
                top='work', top_col='#f0ece0', shirt='#f0ece0', bottom='mundu', bot_col='#3a6ab8', border='#1a3a78', shoe='chappal_blue',
                hat=None, glasses=None, build=1.55, towel=True)
SHAMEER = dict(name='SHAMEER', h=0.97, sex='m', skin='#bf8458', hair='#15110e', hairstyle='curly', stache='light', beard='short',
               top='uniform', top_col='#b8a070', shirt='#b8a070', bottom='trousers', bot_col='#a89060', shoe='chappal_blue',
               hat=None, glasses=None, build=0.88)
SPEC.update({'A': ARJUN, 'M': MEENU, 'H': HAMSA, 'S': SURESH, 'F': FATHIMA, 'K': KUNJUMON, 'B': SHAMEER, 'P': POLICE})
SE = 0.34   # exterior people scale

_orig_prop = chars.draw_prop
def my_prop(ctx, prop, x, y, hh, f, side, t):
    if prop == 'lotto':
        ctx.save(); ctx.translate(x, y - hh*0.2); ctx.rotate(0.15*f)
        rrect(ctx, -hh*0.45, -hh*0.22, hh*0.9, hh*0.44, hh*0.04); ctx.set_source_rgba(*hexc('#f8e8a0')); ctx.fill_preserve(); outline(ctx, 1.5, 0.4)
        ctx.rectangle(-hh*0.45, -hh*0.22, hh*0.9, hh*0.12); ctx.set_source_rgba(*hexc('#2a6ac8')); ctx.fill()
        for k in range(3): ctx.rectangle(-hh*0.35, -hh*0.02 + k*hh*0.07, hh*0.7, hh*0.025); ctx.set_source_rgba(0.3, 0.3, 0.3, 0.6); ctx.fill()
        ctx.restore()
    elif prop == 'lboard':
        ctx.save(); ctx.translate(x, y - hh*0.3)
        rrect(ctx, -hh*0.7, -hh*0.5, hh*1.4, hh*0.9, hh*0.05); ctx.set_source_rgba(*hexc('#2a6ac8')); ctx.fill_preserve(); outline(ctx, 1.5, 0.5)
        cols = ['#f8e8a0', '#f8c8d8', '#c8e8f8', '#d8f8c8']
        for r_ in range(2):
            for c_ in range(4):
                ctx.rectangle(-hh*0.62 + c_*hh*0.31, -hh*0.4 + r_*hh*0.38, hh*0.26, hh*0.32); ctx.set_source_rgba(*hexc(cols[(r_ + c_) % 4])); ctx.fill()
        ctx.restore()
    elif prop == 'phone':
        ctx.save(); ctx.translate(x, y - hh*0.15); ctx.rotate(0.1*f)
        rrect(ctx, -hh*0.16, -hh*0.3, hh*0.32, hh*0.6, hh*0.05); ctx.set_source_rgba(*hexc('#1a1a22')); ctx.fill()
        rrect(ctx, -hh*0.13, -hh*0.26, hh*0.26, hh*0.5, hh*0.03); ctx.set_source_rgba(0.5, 0.7, 1, 0.9); ctx.fill(); ctx.restore()
    elif prop == 'glass':
        ctx.save(); ctx.translate(x, y - hh*0.1)
        ctx.move_to(-hh*0.12, -hh*0.3); ctx.line_to(hh*0.12, -hh*0.3); ctx.line_to(hh*0.09, hh*0.05); ctx.line_to(-hh*0.09, hh*0.05); ctx.close_path()
        ctx.set_source_rgba(0.85, 0.9, 1, 0.5); ctx.fill(); ctx.rectangle(-hh*0.1, -hh*0.2, hh*0.2, hh*0.25); ctx.set_source_rgba(*hexc('#b8742a', 0.9)); ctx.fill()
        ctx.restore()
    elif prop == 'jug':
        jug(ctx, x, y + hh*0.1, hh/260)
    else: _orig_prop(ctx, prop, x, y, hh, f, side, t)
chars.draw_prop = my_prop

_orig_head = chars.head
def my_head(ctx, spec, g, pose, t):
    rx, ry, hc = g['rx'], g['ry'], g['hc']
    if spec.get('scarf'):      # loose headscarf behind the head
        ellipse(ctx, 0, hc + ry*0.1, rx*1.32, ry*1.3); ctx.set_source_rgba(*hexc(dk(spec['scarf'], 0.12))); ctx.fill()
    _orig_head(ctx, spec, g, pose, t)
    if spec.get('kufi'):       # white crochet skull cap
        ctx.save(); ctx.translate(0, hc - ry*0.55)
        ctx.arc(0, 0, rx*0.98, math.pi, 2*math.pi); ctx.close_path(); ctx.set_source_rgba(0.98, 0.98, 0.96, 1); ctx.fill_preserve(); outline(ctx, 1.2, 0.35)
        for k in range(1, 4):
            ctx.arc(0, 0, rx*0.98*k/4, math.pi*1.05, math.pi*1.95); ctx.set_source_rgba(0.75, 0.75, 0.72, 0.6); ctx.set_line_width(rx*0.04); ctx.stroke()
        ctx.restore()
    if spec.get('scarf'):      # scarf front edge over the hair
        ctx.save(); ctx.translate(0, hc)
        ctx.arc(0, -ry*0.05, rx*1.12, math.pi*1.02, math.pi*1.98); ctx.set_source_rgba(*hexc(spec['scarf'])); ctx.set_line_width(rx*0.34); ctx.stroke()
        ctx.restore()
    if spec.get('towel'):      # towel on the shoulder (tea maker)
        ctx.save(); ctx.translate(-rx*1.6, hc + ry*1.75); ctx.rotate(0.2)
        rrect(ctx, -rx*0.35, 0, rx*0.7, ry*2.2, rx*0.1); ctx.set_source_rgba(*hexc('#e8e0c8')); ctx.fill()
        for k in range(3): ctx.rectangle(-rx*0.35, ry*(0.3 + k*0.25), rx*0.7, ry*0.07); ctx.set_source_rgba(*hexc('#c8302a')); ctx.fill()
        ctx.restore()
chars.head = my_head

# ------------------------------------------------------------------ props
def jug(ctx, x, y, s=1.0, fallen=False):
    """clay kooja (water pot); fallen = lying on its side"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if fallen: ctx.rotate(-1.45); ctx.translate(-30, -20)
    ellipse(ctx, 0, -70, 70, 66); ctx.set_source(rad(-20, -95, 10, 80, [(0, (0.86, 0.5, 0.3, 1)), (1, (0.55, 0.26, 0.14, 1))])); ctx.fill()
    rrect(ctx, -22, -175, 44, 50, 6); ctx.set_source(lin(ctx, -22, 0, 22, 0, [(0, '#8a4424'), (0.5, '#c86a3a'), (1, '#7a3a1e')])); ctx.fill()
    ellipse(ctx, 0, -175, 28, 9); ctx.set_source_rgba(*hexc('#5a2a14')); ctx.fill()
    for k in range(3):
        ctx.arc(0, -70, 50 + k*4, math.pi*1.1, math.pi*1.9); ctx.set_source_rgba(1, 0.9, 0.7, 0.15); ctx.set_line_width(2); ctx.stroke()
    ctx.restore()

def puddle(ctx, x, y, s=1.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-160, 0); ctx.curve_to(-150, -30, -40, -34, 20, -26); ctx.curve_to(110, -36, 190, -20, 200, 0)
    ctx.curve_to(180, 26, 60, 30, 0, 22); ctx.curve_to(-80, 34, -170, 22, -160, 0); ctx.close_path()
    ctx.set_source_rgba(0.45, 0.6, 0.85, 0.45*a); ctx.fill()
    ellipse(ctx, 40, -8, 60, 6); ctx.set_source_rgba(1, 1, 1, 0.45*a); ctx.fill()
    ctx.restore()

def coil(ctx, x, y, s=1.0, burnt=0.0, lit=False, wet=False, t=0.0, smoke=True):
    """mosquito coil on a small tin stand; burns from the outside in. burnt = fraction of length burnt."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 10, 125, 30); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    ctx.rectangle(-4, -6, 8, 30); ctx.set_source_rgba(*hexc('#8a9098')); ctx.fill()
    ellipse(ctx, 0, 26, 60, 12); ctx.set_source(lin(ctx, -120, 0, 120, 0, [(0, '#7a8088'), (0.5, '#d0d4da'), (1, '#6a7078')])); ctx.fill()
    ctx.save(); ctx.translate(0, -6); ctx.scale(1, 0.62)
    N = 400; turns = 4.2; R0, R1 = 18, 108
    pts = []
    for i in range(N + 1):
        u = i/N; a = u*turns*2*math.pi; r = R1 - (R1 - R0)*u
        pts.append((r*math.cos(a), r*math.sin(a)))
    cut = int(N*burnt)
    if cut > 1:   # ash
        ctx.move_to(*pts[0])
        for p in pts[1:cut]: ctx.line_to(*p)
        ctx.set_source_rgba(0.82, 0.82, 0.8, 0.9); ctx.set_line_width(13); ctx.set_dash([5, 4]); ctx.stroke(); ctx.set_dash([])
    ctx.move_to(*pts[cut])
    for p in pts[cut + 1:]: ctx.line_to(*p)
    ctx.set_source_rgba(*hexc('#2a5a2a' if not wet else '#1a3a22')); ctx.set_line_width(15); ctx.stroke_preserve()
    ctx.set_source_rgba(*hexc('#4a8a3a' if not wet else '#2a4a30')); ctx.set_line_width(7); ctx.stroke()
    ex, ey = pts[cut]
    ctx.restore()
    ey = ey*0.62 - 6
    if lit:
        glow(ctx, ex, ey, 40, (1, 0.4, 0.1), 0.7)
        ctx.arc(ex, ey, 7, 0, 2*math.pi); ctx.set_source_rgba(1, 0.45 + 0.2*math.sin(t*9), 0.1, 1); ctx.fill()
        if smoke:
            for k in range(6):
                ph = (t*0.35 + k/6) % 1
                ctx.arc(ex + 25*math.sin(ph*6 + k) , ey - ph*260, 6 + ph*22, 0, 2*math.pi); ctx.set_source_rgba(0.85, 0.85, 0.9, 0.3*(1 - ph)); ctx.fill()
    elif burnt > 0:
        ctx.arc(ex, ey, 7, 0, 2*math.pi); ctx.set_source_rgba(0.15, 0.15, 0.15, 1); ctx.fill()
    if wet:
        for k in range(6):
            ellipse(ctx, -70 + k*28, 8 + (k % 2)*6, 6, 3); ctx.set_source_rgba(0.6, 0.8, 1, 0.8); ctx.fill()
    ctx.restore()

def bars(ctx, x, y, w_, h_, missing=False, glass=True, t=0.0, lying=True):
    """5 vertical iron bars in the kitchen window; missing = bar 3 pulled out (lying on the ledge)"""
    n = 5; gap = w_/(n + 1)
    for k in range(n):
        if missing and k == 2: continue
        bx = x + gap*(k + 1)
        ctx.rectangle(bx - 7, y - 6, 14, h_ + 12); ctx.set_source(lin(ctx, bx - 7, 0, bx + 7, 0, [(0, '#3a2e28'), (0.5, '#8a7262'), (1, '#2a1e18')])); ctx.fill()
        for j in range(4): ctx.arc(bx + (j % 2)*3 - 1, y + 30 + j*70, 3, 0, 2*math.pi); ctx.set_source_rgba(0.6, 0.3, 0.1, 0.6); ctx.fill()
    if missing:
        bx = x + gap*3
        for yy in (y - 6, y + h_ - 2): ctx.arc(bx, yy + 4, 6, 0, 2*math.pi); ctx.set_source_rgba(0.5, 0.25, 0.1, 0.9); ctx.fill()
        if lying:
            ctx.save(); ctx.translate(x + w_ + 10, LEDGE_Y - 18); ctx.rotate(-0.08)
            ctx.rectangle(-h_ + 40, -7, h_ - 40, 14); ctx.set_source(lin(ctx, 0, -7, 0, 7, [(0, '#8a7262'), (1, '#2a1e18')])); ctx.fill(); ctx.restore()

def banner(ctx, x, y, w_, h_, t=0.0, a=1.0):
    ctx.save(); ctx.translate(x, y)
    sw = 4*math.sin(t*1.5)
    for (px, py) in ((0, 0), (w_, 0)):
        ctx.move_to(px, py); ctx.line_to(px + (-30 if px == 0 else 30), py - 60); ctx.set_source_rgba(0.85, 0.8, 0.7, a); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(0, 0); ctx.line_to(w_, 0); ctx.curve_to(w_ + sw, h_*0.5, w_ - sw, h_*0.5, w_, h_); ctx.curve_to(w_*0.66, h_ + 8 + sw, w_*0.33, h_ - 6, 0, h_); ctx.close_path()
    ctx.set_source(lin(ctx, 0, 0, 0, h_, [(0, '#fff6d8'), (1, '#f0d890')])); ctx.fill_preserve(); ctx.set_source_rgba(0.6, 0.1, 0.1, a); ctx.set_line_width(5); ctx.stroke()
    ftext(ctx, 'ഒരു കോടി!', w_/2, h_*0.48, h_*0.38, '#c81e1e', w_ - 40, alpha=a)
    ftext(ctx, 'എല്ലാവർക്കും ഫ്രീ ചായ!', w_/2, h_*0.86, h_*0.22, '#1a5a2a', w_ - 40, alpha=a)
    ctx.restore()

def lotto_ticket(ctx, x, y, s=1.0, rot=0.0, hl=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.save(); ctx.translate(10, 14); rrect(ctx, -300, -160, 600, 320, 18); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill(); ctx.restore()
    rrect(ctx, -300, -160, 600, 320, 18); ctx.set_source(lin(ctx, 0, -160, 0, 160, [(0, '#fff6c0'), (1, '#f8d870')])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
    rrect(ctx, -300, -160, 600, 80, 18); ctx.set_source_rgba(*hexc('#1a5ab8')); ctx.fill()
    ctx.rectangle(-300, -110, 600, 30); ctx.fill()
    ftext(ctx, 'കേരള ഭാഗ്യക്കുറി', 0, -106, 44, '#ffffff', 540)
    for k in range(7):
        ctx.arc(-250 + k*80, 40, 26, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill()
    if hl: glow(ctx, 0, 20, 260, (1, 0.5, 0.2), 0.3)
    text(ctx, '482913', 0, 52, 110, '#c81e1e')
    ftext(ctx, 'ഒന്നാം സമ്മാനം ₹1 കോടി', 0, 128, 34, '#3a2a10', 540)
    for k in range(12): ctx.arc(-300 + k*55, 160, 6, 0, math.pi); ctx.set_source_rgba(0.6, 0.5, 0.2, 0.6); ctx.fill()
    ctx.restore()

def envelope(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -90, -55, 180, 110, 6); ctx.set_source_rgba(*hexc('#f4e8c8')); ctx.fill_preserve(); outline(ctx, 2, 0.4)
    ctx.move_to(-90, -55); ctx.line_to(0, 10); ctx.line_to(90, -55); ctx.set_source_rgba(0.5, 0.4, 0.2, 0.6); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()

def drawer(ctx, state='closed', t=0.0):
    """counter drawer: closed | ticket (open, envelope inside) | broken (pried open, empty)"""
    x, y, w_, h_ = DRAWER
    if state == 'closed':
        rrect(ctx, x, y, w_, h_, 6); ctx.set_source(lin(ctx, 0, y, 0, y + h_, [(0, '#b88450'), (1, '#8a5a30')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
        rrect(ctx, x + w_/2 - 40, y + 26, 80, 16, 6); ctx.set_source_rgba(*hexc('#c8a040')); ctx.fill()
        rrect(ctx, x + w_/2 - 12, y + 46, 24, 24, 4); ctx.set_source_rgba(*hexc('#d8b040')); ctx.fill()
        return
    ox = 40   # pulled out
    ctx.rectangle(x - 10, y - 4, w_ + 20, h_ + 8); ctx.set_source_rgba(0.08, 0.05, 0.03, 1); ctx.fill()
    ctx.move_to(x - ox, y + 30); ctx.line_to(x + w_ + ox, y + 30); ctx.line_to(x + w_ + ox*1.6, y + h_ + 30); ctx.line_to(x - ox*1.6, y + h_ + 30); ctx.close_path()
    ctx.set_source(lin(ctx, 0, y + 30, 0, y + h_ + 30, [(0, '#5a3a20'), (1, '#7a5030')])); ctx.fill()
    if state == 'ticket': envelope(ctx, x + w_/2, y + 62, 0.5)
    rrect(ctx, x - ox*1.6, y + h_ + 30, w_ + ox*3.2, 40, 6); ctx.set_source(lin(ctx, 0, y + h_ + 30, 0, y + h_ + 70, [(0, '#b88450'), (1, '#8a5a30')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    rrect(ctx, x + w_/2 - 40, y + h_ + 40, 80, 14, 6); ctx.set_source_rgba(*hexc('#c8a040')); ctx.fill()
    if state == 'broken':
        ctx.save(); ctx.translate(x + w_/2 + 70, y + h_ + 60); ctx.rotate(0.6)
        rrect(ctx, -12, -12, 24, 24, 4); ctx.set_source_rgba(*hexc('#d8b040')); ctx.fill(); ctx.restore()
        for k in range(5):
            ctx.move_to(x + w_/2 - 30 + k*14, y + h_ + 30); ctx.line_to(x + w_/2 - 26 + k*14, y + h_ + 44); ctx.set_source_rgba(0.95, 0.85, 0.6, 1); ctx.set_line_width(2); ctx.stroke()

def tv_screen(ctx, mode='off', t=0.0):
    x, y, w_, h_ = TV
    if mode == 'off': return
    ctx.rectangle(x, y, w_, h_); ctx.set_source(lin(ctx, 0, y, 0, y + h_, [(0, '#1a3a8a'), (1, '#0a1a4a')])); ctx.fill()
    ctx.rectangle(x, y, w_, 40); ctx.set_source_rgba(*hexc('#c81e1e')); ctx.fill()
    ftext(ctx, 'ഭാഗ്യക്കുറി ഫലം', x + w_/2, y + 30, 26, '#ffffff', w_ - 20)
    ftext(ctx, '₹1 കോടി', x + w_/2, y + 88, 40, '#ffd23f', w_ - 20)
    if (t*2) % 2 < 1.4: text(ctx, '482913', x + w_/2, y + 145, 46, '#ffffff')
    glow(ctx, x + w_/2, y + h_/2, 200, (0.4, 0.6, 1), 0.2)

def steam(ctx, x, y, t, a=1.0):
    for k in range(6):
        ph = (t*0.45 + k/6) % 1
        ctx.arc(x + 14*math.sin(ph*5 + k), y - ph*160, 10 + ph*26, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.28*(1 - ph)*a); ctx.fill()

def auto(ctx, x, y, s=1.0, face=1, t=0.0, seat_open=False, ticket_glow=0.0):
    """Kerala auto-rickshaw, side view (yellow top, black body)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s*face, s)
    ellipse(ctx, 0, 0, 280, 30); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    for wx in (-170, 190):
        ctx.arc(wx, -55, 55, 0, 2*math.pi); ctx.set_source_rgba(0.06, 0.06, 0.08, 1); ctx.fill()
        ctx.arc(wx, -55, 24, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#a8a8b0')); ctx.fill()
    # body
    ctx.move_to(-260, -70); ctx.line_to(-250, -250); ctx.line_to(160, -250); ctx.curve_to(230, -250, 270, -200, 280, -120); ctx.line_to(270, -70); ctx.close_path()
    ctx.set_source(lin(ctx, 0, -250, 0, -70, [(0, '#2a2a2e'), (1, '#0e0e12')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.6)
    ctx.rectangle(-255, -150, 520, 18); ctx.set_source_rgba(*hexc('#e8c020')); ctx.fill()
    # canopy
    ctx.move_to(-270, -250); ctx.curve_to(-280, -420, -200, -470, 0, -470); ctx.curve_to(150, -470, 230, -430, 240, -250); ctx.close_path()
    ctx.set_source(lin(ctx, 0, -470, 0, -250, [(0, '#f8d838'), (1, '#c8a018')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.6)
    # passenger opening + seat
    rrect(ctx, -230, -420, 250, 170, 30); ctx.set_source_rgba(0.05, 0.05, 0.07, 1); ctx.fill()
    if seat_open:
        ctx.save(); ctx.translate(-200, -250); ctx.rotate(-0.55)
        rrect(ctx, 0, -40, 230, 40, 10); ctx.set_source(lin(ctx, 0, -40, 0, 0, [(0, '#c83a3a'), (1, '#8a1a1a')])); ctx.fill(); ctx.restore()
        rrect(ctx, -215, -265, 220, 30, 6); ctx.set_source_rgba(0.12, 0.1, 0.1, 1); ctx.fill()
        if ticket_glow:
            glow(ctx, -105, -262, 130, (1, 0.9, 0.4), 0.6*ticket_glow)
            ctx.save(); ctx.translate(-105, -262); ctx.rotate(-0.08); ctx.scale(1/(s*face), 1/s); ctx.scale(s*face*0.2, s*0.2)
            lotto_ticket(ctx, 0, 0, 1.0); ctx.restore()
    else:
        rrect(ctx, -215, -290, 220, 46, 10); ctx.set_source(lin(ctx, 0, -290, 0, -244, [(0, '#c83a3a'), (1, '#8a1a1a')])); ctx.fill()
    # driver window + handle
    ctx.move_to(60, -430); ctx.line_to(200, -420); ctx.line_to(240, -260); ctx.line_to(60, -260); ctx.close_path(); ctx.set_source_rgba(0.6, 0.75, 0.9, 0.55); ctx.fill()
    ellipse(ctx, 268, -170, 14, 20); ctx.set_source_rgba(1, 0.95, 0.7, 1); ctx.fill()
    ctx.restore()

def phone_frame(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -230, -440, 460, 880, 50); ctx.set_source_rgba(*hexc('#14141a')); ctx.fill()
    rrect(ctx, -210, -410, 420, 820, 34); ctx.set_source_rgba(*hexc('#0b141a')); ctx.fill()
    ctx.restore()

PX0, PY0, PSC = 520, 40, 420/1180.0
def status_photo(ctx, x0, y0, w_, h_, t=0.0):
    """the photo in Shameer's status: moonlit sea + lighthouse + corner of the shop with the banner"""
    ctx.save(); ctx.rectangle(x0, y0, w_, h_); ctx.clip()
    sc = PSC
    ctx.translate(x0 - PX0*sc, y0 - PY0*sc); ctx.scale(sc, sc)
    bgs.paint(ctx, 'beach7'); bars(ctx, *BWIN, missing=False, lying=False); banner(ctx, *BANNER, t=0.0)
    ctx.restore()

def status_screen(ctx, x, y, s=1.0, t=0.0, hl=0.0):
    phone_frame(ctx, x, y, s)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # progress bars + header
    for k in range(3):
        rrect(ctx, -190 + k*130, -390, 120, 6, 3); ctx.set_source_rgba(1, 1, 1, 0.9 if k < 2 else 0.4); ctx.fill()
    ctx.arc(-160, -330, 30, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#b8a070')); ctx.fill()
    text(ctx, 'ഷ', -160, -318, 32, '#ffffff')
    ftext(ctx, 'ഷമീർ', -40, -332, 36, '#ffffff', 200)
    ftext(ctx, 'ഇന്ന്, പുലർച്ചെ 2:14', -20, -292, 26, '#c8d0d8', 260)
    status_photo(ctx, -210, -250, 420, 400, t)
    ftext(ctx, 'എന്തൊരു നിലാവ്!', 0, 230, 40, '#ffffff', 380)
    if hl > 0:
        ctx.set_source_rgba(*hexc('#ff3a2a', hl)); ctx.set_line_width(8)
        sc = PSC; bx = -210 + (BANNER[0] - PX0)*sc; by = -250 + (BANNER[1] - PY0)*sc
        ellipse(ctx, bx + BANNER[2]*sc/2, by + BANNER[3]*sc/2, BANNER[2]*sc*0.8, BANNER[3]*sc*1.1); ctx.stroke()
        ctx.set_source_rgba(*hexc('#ff3a2a', hl)); ctx.set_line_width(6); ellipse(ctx, 20, -292, 150, 26); ctx.stroke()
    ctx.restore()

def tape_measure(ctx, x0, x1, y, p=1.0, lab='25 cm'):
    xe = x0 + (x1 - x0)*clamp(p)
    rrect(ctx, x0 - 50, y - 30, 50, 60, 10); ctx.set_source_rgba(*hexc('#e8c020')); ctx.fill_preserve(); outline(ctx, 2, 0.6)
    ctx.rectangle(x0, y - 10, xe - x0, 20); ctx.set_source_rgba(*hexc('#f8e040')); ctx.fill()
    for k in range(int((xe - x0)/8)): ctx.rectangle(x0 + k*8, y - 10, 2, 8 if k % 5 else 14); ctx.set_source_rgba(0.1, 0.1, 0.1, 0.8); ctx.fill()
    if p >= 1 and lab:
        rrect(ctx, (x0 + x1)/2 - 80, y - 90, 160, 60, 12); ctx.set_source_rgba(0.04, 0.04, 0.1, 0.9); ctx.fill()
        text(ctx, lab, (x0 + x1)/2, y - 48, 40, '#ffd23f')

def stamp(ctx, lab, x=1740, y=90):
    w = text_w(ctx, lab, 34) + 40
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

# ------------------------------------------------------------------ worlds
F = FLOOR + 10
def ext_world(ctx, t, b, mode='eve', people=(), auto_x=None):
    bgs.paint(ctx, 'ext7_eve' if mode == 'eve' else 'ext7_dawn')
    if mode == 'eve':
        steam(ctx, 1170, 590, t)
        lighthouse(ctx, 1720, 640, 0.42, True)
        ang = t*1.2; ctx.move_to(1720, 432); ctx.line_to(1720 + 900*math.cos(ang), 432 + 90*math.sin(ang)); ctx.line_to(1720 + 900*math.cos(ang + 0.08), 432 + 90*math.sin(ang + 0.08)); ctx.close_path()
        ctx.set_source_rgba(1, 0.95, 0.7, 0.12); ctx.fill()
    if auto_x is not None: auto(ctx, auto_x, EXT_FLOOR + 60, 0.5, -1, t)
    people_draw(ctx, t, b, people, EXT_FLOOR + 30)

def beach_world(ctx, t, b, people=(), banner_on=True, missing=False, beam=True, scale=0.5):
    bgs.paint(ctx, 'beach7')
    bars(ctx, *BWIN, missing=missing, lying=False)
    if banner_on: banner(ctx, *BANNER, t=t)
    if beam:
        lx, ly = LIGHTHOUSE[0], LIGHTHOUSE[1] + 140 - 0.75*470
        ang = math.pi + 0.6*math.sin(t*0.9)
        ctx.move_to(lx, ly); ctx.line_to(lx + 1200*math.cos(ang - 0.05), ly + 1200*math.sin(ang - 0.05)*0.12); ctx.line_to(lx + 1200*math.cos(ang + 0.05), ly + 1200*math.sin(ang + 0.05)*0.12); ctx.close_path()
        ctx.set_source_rgba(1, 0.95, 0.75, 0.1); ctx.fill()
    for k in range(3):   # waves rolling in
        ph = (t*0.18 + k/3) % 1; yy = 860 + ph*40
        ctx.move_to(1100, yy)
        for x in range(1100, W + 41, 40): ctx.line_to(x, yy + 6*math.sin(x/70 + t))
        ctx.set_source_rgba(1, 1, 1, 0.35*(1 - ph)); ctx.set_line_width(3); ctx.stroke()
    people_draw(ctx, t, b, people, 1000)

def shop_world(ctx, t, b, mode='lit', people=(), missing=False, jug_state='up', coil_state=None, drawer_state='closed', tv='off', ticket_hand=None):
    bgs.paint(ctx, {'lit': 'shop7', 'dark': 'shop7_dark', 'dawn': 'shop7_dawn'}[mode])
    a = 1.0 if mode != 'dark' else 0.45
    bars(ctx, *WIN, missing=missing)
    tv_screen(ctx, tv, t)
    if mode == 'lit': steam(ctx, BOILER[0], BOILER[1] - 10, t)
    # jug on the ledge or fallen on the floor
    if jug_state == 'up': jug(ctx, 210, LEDGE_Y - 14, 0.5)
    elif jug_state == 'fallen':
        puddle(ctx, 300, F + 40, 1.2); jug(ctx, 190, F + 30, 0.5, fallen=True)
    if coil_state:
        burnt, lit_, wet = coil_state
        coil(ctx, COIL[0], COIL[1], 0.55, burnt, lit_, wet, t)
    drawer(ctx, drawer_state, t)
    people_draw(ctx, t, b, people, F)
    if mode == 'dark': nightwash(ctx, 0.2)

def stn_world(ctx, t, b, people=()):
    bgs.paint(ctx, 'stn7')
    people_draw(ctx, t, b, people, 1000)

def hosp_world(ctx, t, b, people=()):
    bgs.paint(ctx, 'hosp7')
    people_draw(ctx, t, b, people, F)

LX = {'S': 330, 'F': 750, 'K': 1170, 'B': 1590}
LLAB = {'S': 'ലോട്ടറി', 'F': 'കൗണ്ടർ', 'K': 'ചായക്കാരൻ', 'B': 'ഓട്ടോ ഡ്രൈവർ'}
LNAME = {'S': 'സുരേഷ്', 'F': 'ഫാത്തിമ', 'K': 'കുഞ്ഞുമോൻ', 'B': 'ഷമീർ'}
def lineup_world(ctx, t, b, focus=None, poses=None, dim=()):
    bgs.paint(ctx, 'lineup')
    poses = poses or {}
    for k in ('S', 'F', 'K', 'B'):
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
    lotto_ticket(ctx, W/2 - 40, 790, 1.05, -0.06)
    text(ctx, '?', W/2 + 380, 760 + 12*math.sin(t*3), 200, '#ffd23f')
    ftext(ctx, 'ഡിറ്റക്ടീവ് അർജുൻ', W/2, 150, 50, '#f0c860', alpha=prog(lt_, 0.1, 0.4))
    s = 1 + 0.03*sprog(lt_, 0, 3)
    ctx.save(); ctx.translate(W/2, 300); ctx.scale(s, s)
    ftext(ctx, 'ആരാണ് ഒരു കോടിയുടെ', 0, 0, 96, '#ffffff', 1700, alpha=prog(lt_, 0.2, 0.3))
    ftext(ctx, 'ലോട്ടറി ടിക്കറ്റ് മോഷ്ടിച്ചത്?', 0, 130, 104, '#ffd23f', 1750, alpha=prog(lt_, 0.5, 0.3)); ctx.restore()

def lotto_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    q = prog(lt_, 0.1, 0.4)
    ftext(ctx, 'ഒന്നാം സമ്മാനം', W/2, 170, 70, '#ffffff', alpha=q)
    ctx.save(); ctx.translate(W/2, 320); sc = back(prog(lt_, 0.6, 0.4)); ctx.scale(sc, sc)
    ftext(ctx, '₹ 1 കോടി', 0, 40, 150, '#ffd23f'); ctx.restore()
    lotto_ticket(ctx, W/2, 760, 1.15*back(prog(lt_, 1.6, 0.4)) + 0.001, 0.03, hl=lt_ > 3.0)
    for k in range(30):   # confetti
        rnd = random.Random(k); x = rnd.uniform(0, W); ph = (t*0.25 + rnd.random()) % 1
        ctx.save(); ctx.translate(x + 30*math.sin(t + k), ph*H); ctx.rotate(t*3 + k)
        ctx.rectangle(-8, -4, 16, 8); ctx.set_source_rgba(*hexc(rnd.choice(['#ffd23f', '#ff4a6a', '#4ad8ff', '#7aff6a']), 0.8)); ctx.fill(); ctx.restore()

KEYS4 = [('S', 'സുരേഷ്', 'ലോട്ടറി'), ('F', 'ഫാത്തിമ', 'കൗണ്ടർ'), ('K', 'കുഞ്ഞുമോൻ', 'ചായക്കാരൻ'), ('B', 'ഷമീർ', 'ഓട്ടോ ഡ്രൈവർ')]
def eye_icon(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, 0); ctx.curve_to(-30, -40, 30, -40, 60, 0); ctx.curve_to(30, 40, -30, 40, -60, 0); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ctx.arc(0, 0, 22, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2a6ac8')); ctx.fill(); ctx.arc(0, 0, 10, 0, 2*math.pi); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
    ctx.restore()

def four_card(ctx, t, lt_, b, crossed=(), qmark=()):
    bgs.paint(ctx, 'card')
    dur = b['t1'] - b['t0']
    for i, (k, nm, role) in enumerate(KEYS4):
        x = 330 + i*420; at = 0.05 + i*0.2
        q = prog(lt_, at*dur, 0.5) if not crossed and not qmark else 1.0
        glow(ctx, x, 560, 260, (1, 0.9, 0.6), 0.18*q)
        if k in crossed: ctx.push_group()
        human(ctx, x, 930, 0.8, SPEC[k], dict(face=1 if i < 2 else -1, expr='neutral' if k not in qmark else 'scared'), t)
        if k in crossed: ctx.pop_group_to_source(); ctx.paint_with_alpha(0.35)
        if not crossed and not qmark: eye_icon(ctx, x, 260, 1.1*back(q))
        rrect(ctx, x - 190, 950, 380, 96, 14); ctx.set_source_rgba(0.05, 0.05, 0.12, 0.9*q); ctx.fill()
        text(ctx, nm, x, 992, 36, '#ffffff', alpha=q); ftext(ctx, role, x, 1032, 28, '#ffd23f', 360, alpha=q)
        if k in crossed: xmark(ctx, x, 560, 120, crossed[k] if isinstance(crossed, dict) else 1.0)
        if k in qmark: text(ctx, '?', x, 230 + 10*math.sin(t*3), 140, '#ffd23f')
    if not crossed and not qmark: ftext(ctx, 'ടിക്കറ്റ് പൂട്ടിവെച്ചത് കണ്ടവർ: 4 പേർ', W/2, 130, 60, '#ffffff')

def coil_card(ctx, t, lt_, mode):
    """q | math | math2"""
    bgs.paint(ctx, 'card_blue')
    if mode == 'q':
        glow(ctx, 640, 600, 380, (0.6, 0.8, 1), 0.15)
        coil(ctx, 600, 700, 3.4, 0.5, False, True, t)
        rrect(ctx, 1080, 330, 680, 110, 18); ctx.set_source_rgba(0.04, 0.08, 0.2, 0.9); ctx.fill(); ftext(ctx, 'കത്തിച്ചത്: രാത്രി 10:00', 1420, 402, 48, '#ffffff', 640)
        rrect(ctx, 1080, 480, 680, 110, 18); ctx.set_source_rgba(0.04, 0.08, 0.2, 0.9); ctx.fill(); ftext(ctx, 'മുഴുവൻ കത്താൻ: 8 മണിക്കൂർ', 1420, 552, 48, '#ffffff', 640)
        rrect(ctx, 1080, 630, 680, 110, 18); ctx.set_source_rgba(0.3, 0.06, 0.06, 0.9); ctx.fill(); ftext(ctx, 'കത്തിയത്: പകുതി മാത്രം', 1420, 702, 48, '#ff8a7a', 640)
        marker(ctx, 470, 560, 1, 'ചാരം', prog(lt_, 0.6, 0.3), -1); marker(ctx, 760, 820, 2, 'നനഞ്ഞത്', prog(lt_, 1.0, 0.3), 1)
    else:
        rows = [('8 മണിക്കൂറിന്റെ പകുതി', '= 4 മണിക്കൂർ', 0.2), ('രാത്രി 10:00 + 4', '= പുലർച്ചെ 2:00', 1.6)] if mode == 'math2' else [('കൂജ മറിഞ്ഞു', 'വെള്ളം', 0.2), ('വെള്ളം', 'തിരി കെട്ടു', 1.4), ('കെട്ട സമയം', '= കള്ളൻ വന്ന സമയം', 2.6)]
        for i, (a, b_, at) in enumerate(rows):
            q = prog(lt_, at, 0.35); y = 330 + i*190
            rrect(ctx, 260, y - 90, 1400, 150, 20); ctx.set_source_rgba(0.06, 0.1, 0.22, 0.92*q); ctx.fill()
            ftext(ctx, a, 620, y + 18, 70, '#ffffff', 640, alpha=q); ftext(ctx, b_, 1260, y + 18, 70, '#ffd23f', 700, alpha=q)
        if mode == 'math2': green_box(ctx, 900, 520, 740, 170, prog(lt_, 2.2, 0.3))
        else:
            jug(ctx, 1760, 880, 0.9, fallen=True); puddle(ctx, 1700, 900, 0.9)
        coil(ctx, 140, 940, 0.9, 0.5, False, True, t)

def window_card(ctx, t, lt_, mode):
    """q | explain : the 25 cm gap vs body widths"""
    bgs.paint(ctx, 'card_blue')
    # big window with missing bar
    x, y, w_, h_ = 120, 200, 600, 620
    ctx.rectangle(x - 30, y - 30, w_ + 60, h_ + 60); ctx.set_source_rgba(*hexc('#6a4428')); ctx.fill()
    ctx.rectangle(x, y, w_, h_); ctx.set_source(lin(ctx, 0, y, 0, y + h_, [(0, '#0a1430'), (1, '#1a2a5a')])); ctx.fill()
    bars(ctx, x, y, w_, h_, missing=True, lying=False)
    gap = w_/6; gx0, gx1 = x + gap*2 + 7, x + gap*4 - 7
    tape_measure(ctx, gx0, gx1, y + h_/2, prog(lt_, 0.3, 0.8), '25 cm')
    if mode == 'q':
        ftext(ctx, 'ഒരു കമ്പി ഊരി മാറ്റി', 1300, 360, 64, '#ffffff', 900)
        ftext(ctx, 'വിടവ്: 25 cm മാത്രം', 1300, 480, 72, '#ffd23f', 900)
        human(ctx, 1300, 1020, 0.48, dict(SHAMEER, top_col='#3a3a48', shirt='#3a3a48', bot_col='#2a2a30', skin='#2a2a30', hair='#000000'), dict(face=-1, expr='neutral'), t)
        text(ctx, '?', 1300, 600, 120, '#ffd23f')
    else:
        # two silhouettes measured against the gap
        for i, (spec, wcm, ok) in enumerate(((SHAMEER, 18, True), (KUNJUMON, 38, False))):
            cx_ = 1050 + i*520; q = prog(lt_, 0.5 + i*0.9, 0.4)
            sil = dict(spec, top_col='#3a4a6a', shirt='#3a4a6a', bot_col='#2a3a5a', border='#2a3a5a', skin='#3a4a6a', hair='#1a2030', towel=False, beard=None, stache=None)
            ctx.push_group(); human(ctx, cx_, 1000, 0.62, sil, dict(face=1, expr='neutral'), t); ctx.pop_group_to_source(); ctx.paint_with_alpha(q)
            g = geo(spec); half = g['ww']*0.62*1.25
            ctx.move_to(cx_ - half, 640); ctx.line_to(cx_ + half, 640); ctx.set_source_rgba(1, 1, 1, q); ctx.set_line_width(4); ctx.stroke()
            text(ctx, f'{wcm} cm', cx_, 620, 44, '#ffffff', alpha=q)
            (tick if ok else xmark)(ctx, cx_, 300, 70, prog(lt_, 1.6 + i*0.9, 0.35))
        ftext(ctx, 'മെലിഞ്ഞവർക്ക് മാത്രം', 1310, 130, 64, '#ffd23f', 900, alpha=prog(lt_, 0.2, 0.4))

def alibi_card(ctx, t, lt_, mode):
    """q | explain: two alibi tiles (hospital register, station)"""
    bgs.paint(ctx, 'card')
    for i, (k, lab, sub) in enumerate((('F', 'ആശുപത്രി രജിസ്റ്റർ', '1:30 – 4:10'), ('S', 'സ്റ്റേഷൻ മാസ്റ്റർ', '2:00 – മംഗള എക്സ്പ്രസ്'))):
        x = 560 + i*800; q = prog(lt_, 0.2 + i*0.5, 0.35)
        ctx.save(); ctx.translate(x, 600); sc = back(q)*0.85; ctx.scale(sc, sc)
        rrect(ctx, -330, -380, 660, 760, 30); ctx.set_source(lin(ctx, 0, -380, 0, 380, [(0, '#24305a'), (1, '#121a36')])); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc('#1e6ae8')); ctx.set_line_width(5); ctx.stroke()
        human(ctx, -120, 230, 0.5, SPEC[k], dict(face=1, expr='neutral'), t)
        if i == 0: register(ctx, 140, -40, 0.42, hl=mode == 'explain')
        else:
            ctx.save(); ctx.translate(150, -40)
            ctx.arc(0, 0, 110, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 0.97, 1); ctx.fill_preserve(); outline(ctx, 5, 0.7)
            ctx.move_to(0, 0); ctx.line_to(55*math.cos(-math.pi/2 + 2*math.pi*2/12), 55*math.sin(-math.pi/2 + 2*math.pi*2/12))
            ctx.move_to(0, 0); ctx.line_to(0, -90); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.set_line_width(9); ctx.stroke(); ctx.restore()
        ftext(ctx, lab, 0, -300, 44, '#ffffff', 600); ftext(ctx, sub, 0, 330, 40, '#ffd23f', 600)
        if mode == 'explain': tick(ctx, 230, 200, 70, prog(lt_, 0.8 + i*0.8, 0.35))
        ctx.restore()
    if mode != 'q': ftext(ctx, 'പുലർച്ചെ 2:00 ന് എവിടെ?', W/2, 110, 60, '#ffffff', 1400)

def register(ctx, x, y, s=1.0, hl=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -420, -300, 840, 600, 12); ctx.set_source(lin(ctx, 0, -300, 0, 300, [(0, '#fbfaf0'), (1, '#ece8d4')])); ctx.fill_preserve(); outline(ctx, 3, 0.4)
    ctx.rectangle(-4, -300, 8, 600); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.fill()
    for k in range(9): ctx.rectangle(-400, -200 + k*55, 800, 2); ctx.set_source_rgba(0.3, 0.4, 0.8, 0.4); ctx.fill()
    ftext(ctx, 'പേര്', -260, -230, 40, '#1a2a6a', 300); ftext(ctx, 'വന്നത്', 120, -230, 40, '#1a2a6a', 200); ftext(ctx, 'പോയത്', 300, -230, 40, '#1a2a6a', 200)
    rows = [('രമേശൻ', '23:50', '01:05'), ('ഫാത്തിമ + ഉമ്മ', '01:30', '04:10'), ('ജോസഫ്', '02:40', '03:15'), ('ലീല', '03:20', '05:00')]
    for i, (nm, a, z) in enumerate(rows):
        yy = -150 + i*110
        on = hl and i == 1
        if on: rrect(ctx, -400, yy - 50, 800, 80, 10); ctx.set_source_rgba(1, 0.9, 0.3, 0.5); ctx.fill()
        ftext(ctx, nm, -220, yy + 10, 40, '#2a2a40', 360); text(ctx, a, 120, yy + 10, 42, '#c81e1e' if on else '#2a2a40'); text(ctx, z, 300, yy + 10, 42, '#c81e1e' if on else '#2a2a40')
    ctx.restore()

def register_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    register(ctx, W/2, 600, 1.4*back(prog(lt_, 0.1, 0.4)) + 0.001, hl=lt_ > 2.0)
    ftext(ctx, 'അത്യാഹിത വിഭാഗം – രജിസ്റ്റർ', W/2, 110, 56, '#ffd23f', 1400)

def status_card(ctx, t, lt_, mode):
    """cu | full | q | explain | explain2"""
    bgs.paint(ctx, 'card_blue' if mode != 'q' else 'card')
    if mode in ('cu', 'full', 'q', 'explain'):
        s = 1.05 if mode != 'full' else 1.18
        x = W/2 if mode != 'explain' else 620
        status_screen(ctx, x, 560, s, t, hl=prog(lt_, 0.6, 0.4) if mode == 'explain' else 0.0)
        if mode == 'explain':
            bx = x + (-210 + (BANNER[0] - PX0 + BANNER[2]/2)*PSC)*s; by = 560 + (-250 + (BANNER[1] - PY0 + BANNER[3]/2)*PSC)*s
            # zoom inset of the banner
            q = prog(lt_, 1.2, 0.4)
            ctx.save(); ctx.translate(1380, 520); ctx.scale(back(q), back(q))
            rrect(ctx, -420, -230, 840, 460, 24); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.92); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#ff3a2a')); ctx.set_line_width(6); ctx.stroke()
            banner(ctx, -330, -160, 660, 230, t)
            ftext(ctx, 'ഈ ബാനർ തൂക്കിയത്: ഇന്നലെ രാത്രി 8:00', 0, 170, 40, '#ffd23f', 760)
            ctx.restore()
            if q > 0:
                ctx.move_to(bx + 40, by); ctx.line_to(960, 520); ctx.set_source_rgba(1, 0.25, 0.2, q); ctx.set_line_width(5); ctx.set_dash([14, 10]); ctx.stroke(); ctx.set_dash([])
        if mode == 'cu': marker(ctx, W/2 + 300, 270, 1, 'പുലർച്ചെ 2:14', prog(lt_, 0.8, 0.3))
        if mode == 'full': marker(ctx, W/2 + 330, 560, 1, 'നിലാവുള്ള കടൽ', prog(lt_, 0.6, 0.3))
        if mode == 'q':
            ftext(ctx, 'ഷമീർ: "ഇത് പഴയ ഫോട്ടോ!"', 380, 520, 46, '#ffffff', 600)
            text(ctx, '?', 1560, 560 + 10*math.sin(t*3), 200, '#ffd23f')
    else:   # explain2: timeline + map
        rows = [('രാത്രി 8:00', 'ബാനർ തൂക്കി', 0.2, '#ffffff'), ('പുലർച്ചെ 2:00', 'മോഷണം', 1.0, '#ff8a7a'), ('പുലർച്ചെ 2:14', 'ബാനറുള്ള ഫോട്ടോ', 1.8, '#ffd23f')]
        ctx.move_to(260, 300); ctx.line_to(260, 300 + 2*170); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(6); ctx.stroke()
        for i, (tm, lab, at, col) in enumerate(rows):
            q = prog(lt_, at, 0.35); y = 300 + i*170
            ctx.arc(260, y, 22, 0, 2*math.pi); ctx.set_source_rgba(*hexc(col, q)); ctx.fill()
            rrect(ctx, 320, y - 60, 900, 120, 18); ctx.set_source_rgba(0.06, 0.1, 0.22, 0.92*q); ctx.fill()
            ftext(ctx, tm, 520, y + 16, 50, col, 380, alpha=q); ftext(ctx, lab, 930, y + 16, 50, '#ffffff', 480, alpha=q)
        # mini map: home 10 km vs shop
        q = prog(lt_, 2.6, 0.4)
        ctx.save(); ctx.translate(1560, 520); ctx.scale(back(q), back(q))
        rrect(ctx, -300, -260, 600, 520, 24); ctx.set_source_rgba(0.08, 0.16, 0.12, 0.95); ctx.fill()
        ctx.rectangle(160, -260, 140, 520); ctx.set_source_rgba(*hexc('#1a4a8a')); ctx.fill()
        ctx.move_to(-200, 150); ctx.curve_to(-80, 60, 0, -40, 120, -120); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(5); ctx.set_dash([12, 10]); ctx.stroke(); ctx.set_dash([])
        ctx.arc(-200, 150, 18, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#4ad8ff')); ctx.fill(); ftext(ctx, 'മാവൂർ (വീട്)', -150, 220, 34, '#4ad8ff', 280)
        ctx.arc(120, -120, 18, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ff4a4a')); ctx.fill(); ftext(ctx, 'ചായക്കട', 40, -170, 36, '#ff8a7a', 260)
        text(ctx, '10 km', -20, 40, 44, '#ffffff')
        ctx.restore()

def recap_card(ctx, t, lt_, b, hl=None):
    bgs.paint(ctx, 'card')
    text(ctx, 'തെളിവുകൾ', W/2, 130, 70, '#ffd23f')
    labs = ['പുലർച്ചെ 2:00', '25 cm – മെലിഞ്ഞ ആൾ', 'ഫാത്തിമ, സുരേഷ് – സാക്ഷികൾ', '2:14 – കടയുടെ പിന്നിൽ']
    for i, lab in enumerate(labs):
        x = 270 + i*460
        q = prog(lt_, 0.2 + i*0.45, 0.35) if hl is None else 1.0
        ctx.save(); ctx.translate(x, 570); sc = back(q)*(1.08 if hl == i else 1.0); ctx.scale(sc, sc)
        if hl is not None and hl != i: ctx.push_group()
        rrect(ctx, -210, -300, 420, 600, 30); ctx.set_source(lin(ctx, 0, -300, 0, 300, [(0, '#24305a'), (1, '#121a36')])); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc('#2ad06a' if hl == i else '#1e6ae8')); ctx.set_line_width(7 if hl == i else 5); ctx.stroke()
        ctx.arc(-160, -240, 30, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1e6ae8')); ctx.fill(); text(ctx, str(i + 1), -160, -228, 34, '#ffffff')
        if i == 0: coil(ctx, 0, 40, 1.45, 0.5, False, True, t)
        elif i == 1:
            ctx.save(); ctx.rectangle(-150, -170, 300, 330); ctx.clip()
            ctx.rectangle(-150, -170, 300, 330); ctx.set_source_rgba(*hexc('#0a1430')); ctx.fill()
            bars(ctx, -150, -170, 300, 330, missing=True, lying=False); ctx.restore()
            tape_measure(ctx, -150 + 50*2 + 7, -150 + 50*4 - 7, 0, 1.0, '25 cm')
        elif i == 2:
            register(ctx, -10, -40, 0.42, hl=True)
            human(ctx, 0, 200, 0.22, SURESH, dict(face=1), t)
        else: status_screen(ctx, 0, -10, 0.5, t, hl=1.0)
        ftext(ctx, lab, 0, 250, 30, '#ffffff', 390)
        if hl is not None and hl != i: ctx.pop_group_to_source(); ctx.paint_with_alpha(0.35)
        ctx.restore()

def auto_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_red')
    q = sprog(lt_, 0.4, 1.0)
    glow(ctx, 860, 640, 600, (1, 0.85, 0.4), 0.3*q)
    auto(ctx, 960, 1020, 1.45, 1, t, seat_open=lt_ > 0.4, ticket_glow=q)
    ftext(ctx, 'ഓട്ടോയുടെ സീറ്റിനടിയിൽ!', W/2, 150, 80, '#ffd23f', 1500, alpha=prog(lt_, 1.0, 0.4))

def end_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    lotto_ticket(ctx, 960, 920, 0.45, -0.05)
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

def fcam(k, x, z=3.0, floor=FLOOR + 10, s=SW, dy=40):
    g = geo(SPEC[k]); return (x, floor + g['hc']*s + dy*(3.0/z), z)

EXT_SHOTS = ('ext_eve', 'ext_sign', 'ext_lottery', 'suresh_cu', 'ext_auto', 'shameer_ext', 'dawn_ext', 'ext_arrive')
BEACH_SHOTS = ('beach_banner', 'banner_cu', 'fb_beach_walk', 'fb_photo')
SHOP_SHOTS = ('shop_busy', 'tea_pour', 'shop_staff', 'shop_staff2', 'shop_tv', 'tv_cu', 'hamsa_joy', 'shop_cheer', 'fb_drawer', 'drawer_cu', 'fb_coil', 'coil_lit',
              'dawn_enter', 'drawer_open', 'hamsa_shock', 'shop_arrive', 'meenu_cu', 'shop_two', 'hamsa_cu', 'shutter_cu', 'arjun_cu', 'arjun_note', 'window_wide', 'window_cu',
              'shop_coil', 'coil_cu', 'meenu_yawn', 'window_measure', 'gap_cu', 'drawer_cu2', 'cashbox_cu', 'kunju_try', 'arjun_phone', 'arjun_phone2', 'meenu_phone', 'phone_hand',
              'shameer_cu', 'shameer_cu2', 'point_wide', 'shameer_shock', 'fb_window', 'fb_jug', 'fb_drawer_break', 'shameer_down', 'shop_group', 'police_away',
              'end_three', 'hamsa_happy', 'meenu_end', 'arjun_smile')

def shot(name, b, t, lt_, dur):
    sec = b['sec']; bt = t - b['t0']
    meenu_pose = dict(arm_l='chips', arm_r='eat' if b.get('meenu_eat') else 'down', expr='smile' if b['spk'] == 'M' else 'neutral')
    arjun_pose = dict(arm_l='notebook', arm_r='write' if b['spk'] != 'A' else 'chin', expr='think')
    EF = EXT_FLOOR + 30
    # ----- exterior (road side)
    if name in EXT_SHOTS:
        mode = 'dawn' if name in ('dawn_ext', 'ext_arrive') else 'eve'
        people = []; ax = 1600
        if name in ('ext_eve', 'ext_sign', 'ext_lottery', 'suresh_cu'):
            people = [('S', 420, EF, SE, dict(face=1, expr='smile', arm_r='hold', hold_prop='lotto', arm_l='wave' if name == 'suresh_cu' else 'down')),
                      ('H', 900, EF - 40, SE, dict(face=-1, expr='smile', arm_r='hold', hold_prop='glass'))]
        if name in ('ext_auto', 'shameer_ext'):
            p = prog(bt, 0.2, 3.0)
            people = [('B', lerp(1500, 1180, p), EF, SE, dict(face=-1, walk=0.6 if p < 1 else 0, expr='smile', arm_r='wave' if p >= 1 else 'down')),
                      ('S', 420, EF, SE, dict(face=1, expr='neutral', arm_r='hold', hold_prop='lotto'))]
        if name == 'dawn_ext': people = []; ax = None
        if name == 'ext_arrive':
            p = prog(bt, 0, 3.5); wk = 0.6 if p < 1 else 0; ax = None
            people = [('A', lerp(1800, 1050, p), EF, SE, dict(face=-1, walk=wk)), ('M', lerp(1950, 1200, p), EF + 4, SE, dict(face=-1, walk=wk, arm_l='chips', arm_r='eat')),
                      ('H', 760, EF, SE, dict(face=1, expr='sad', arm_r='wave'))]
        def d(ctx):
            ext_world(ctx, t, b, mode, people, ax)
            if name == 'ext_eve': stamp(ctx, 'വൈകുന്നേരം')
            if name == 'dawn_ext': stamp(ctx, 'രാവിലെ 6:00')
            if name == 'ext_lottery': marker(ctx, 260, 480, 1, 'ലോട്ടറി സ്റ്റാൾ', prog(lt_, 0.4, 0.3))
        cams = {'ext_eve': [(960, 540, 1.0), (900, 560, 1.12)], 'ext_sign': [(900, 400, 2.0)], 'ext_lottery': [(380, 640, 1.9)],
                'suresh_cu': [fcam('S', 420, 5.2, EF, SE)], 'ext_auto': [(1300, 700, 1.5)], 'shameer_ext': [fcam('B', 1180, 4.6, EF, SE)],
                'dawn_ext': [(960, 540, 1.0), (900, 560, 1.2)], 'ext_arrive': [(1050, 640, 1.3)]}[name]
        return d, cams
    # ----- beach (sea side, night)
    if name in BEACH_SHOTS:
        people = []; missing = False; bon = True; fl = False
        if name in ('beach_banner', 'banner_cu'):
            p = prog(bt, 0.0, 1.2)
            people = [('K', 790, 1000, 0.5, dict(face=-1, expr='smile', arm_r='up', arm_l='up')), ('H', 1180, 1010, 0.5, dict(face=-1, expr='laugh', arm_r='wave'))]
        if name == 'fb_beach_walk':
            p = prog(bt, 0.2, 4.5); fl = True; missing = p > 0.9
            people = [('B', lerp(1900, 640, p), 1010, 0.5, dict(face=-1, walk=0.6 if p < 1 else 0, expr='neutral', arm_r='up' if p >= 1 else 'down'))]
        if name == 'fb_photo':
            fl = True; missing = True
            people = [('B', 1260, 1010, 0.5, dict(face=-1, expr='laugh', arm_r='hold', hold_prop='phone', arm_l='hold', hold_prop2='lotto'))]
        def d(ctx):
            beach_world(ctx, t, b, people, bon, missing)
            if name == 'beach_banner': stamp(ctx, 'രാത്രി 8:00')
            if fl:
                sepia(ctx); stamp(ctx, 'പുലർച്ചെ 2:00' if name == 'fb_beach_walk' else 'പുലർച്ചെ 2:14')
                if name == 'fb_photo' and abs(lt_ - 1.6) < 0.15: ctx.set_source_rgba(1, 1, 1, 0.7*(1 - abs(lt_ - 1.6)/0.15)); ctx.paint()
        cams = {'beach_banner': [(960, 540, 1.0), (900, 560, 1.15)], 'banner_cu': [(BANNER[0] + BANNER[2]/2, BANNER[1] + 90, 2.6)],
                'fb_beach_walk': [(960, 560, 1.05)], 'fb_photo': [(1100, 600, 1.4)]}[name]
        return d, cams
    # ----- station / hospital stories
    if name in ('stn_story', 'stn_wide', 'stn_cu'):
        people = [('S', 800, 1000, 0.55, dict(face=1, expr='smile', arm_r='hold', hold_prop='lboard', talk=0))]
        def d(ctx):
            stn_world(ctx, t, b, people)
            if name == 'stn_story': sepia(ctx); stamp(ctx, 'സുരേഷ് പറഞ്ഞത്')
            else: stamp(ctx, 'പുലർച്ചെ 2:00')
        cams = {'stn_story': [(900, 560, 1.15)], 'stn_wide': [(960, 540, 1.0)], 'stn_cu': [fcam('S', 800, 3.2, 1000, 0.55)]}[name]
        return d, cams
    if name in ('hosp_story', 'hosp_wide'):
        people = [('F', 1460, F, 0.62, dict(face=-1, expr='sad'))]
        def d(ctx):
            hosp_world(ctx, t, b, people)
            if name == 'hosp_story': sepia(ctx); stamp(ctx, 'ഫാത്തിമ പറഞ്ഞത്')
            else: stamp(ctx, 'പുലർച്ചെ 1:30')
        cams = {'hosp_story': [(1100, 560, 1.15)], 'hosp_wide': [(960, 540, 1.0), (1000, 600, 1.3)]}[name]
        return d, cams
    # ----- shop interior
    if name in SHOP_SHOTS:
        mode = 'lit'; missing = True; jst = 'fallen'; cst = (0.5, False, True); dst = 'broken'; tv = 'off'
        A_, M_, H_ = ('A', 860, F, SW, dict(arjun_pose, face=1)), ('M', 620, F + 6, SW, dict(meenu_pose, face=1)), ('H', 1340, F, SW, dict(face=-1, expr='sad'))
        people = [A_, M_, H_]
        if name in ('shop_busy', 'tea_pour', 'shop_staff', 'shop_staff2', 'shop_tv', 'tv_cu', 'hamsa_joy', 'shop_cheer', 'fb_drawer', 'drawer_cu'):
            missing = False; jst = 'up'; cst = None; dst = 'closed'
            tv = 'result' if name in ('shop_tv', 'tv_cu', 'hamsa_joy', 'shop_cheer', 'fb_drawer', 'drawer_cu') and (name != 'shop_tv' or bt > 1.5) else 'off'
            ex = 'laugh' if name in ('hamsa_joy', 'shop_cheer') else 'smile'
            people = [('H', 980, F, SW, dict(face=1, expr=ex, arm_r='up' if name in ('hamsa_joy', 'shop_cheer') else ('hold' if name.startswith('fb') or name == 'drawer_cu' else 'down'),
                                                 hold_prop='lotto', arm_l='up' if name == 'hamsa_joy' else 'down')),
                      ('K', 1450, F, SW, dict(face=-1, expr=ex, arm_l='hold', hold_prop='glass', arm_r='up' if name == 'shop_cheer' else 'down')),
                      ('F', 640, F, SW, dict(face=1, expr=ex, arm_r='hold', hold_prop='glass' if not name.startswith('fb') else None)),
                      ('S', 1700, F, SW, dict(face=-1, expr=ex, arm_r='hold', hold_prop='lotto')),
                      ('B', 380, F, SW, dict(face=1, expr=ex if name not in ('fb_drawer', 'drawer_cu') else 'smug', arm_r='hold', hold_prop='glass'))]
            if name in ('fb_drawer', 'drawer_cu'):
                people = [p_ for p_ in people if p_[0] != 'H'] + [('H', 1210, F, SW, dict(face=-1, expr='smile', arm_r='down', arm_l='hold', hold_prop='lotto' if bt < 1.0 else None))]
                people = [p_ for p_ in people if p_[0] != 'K']
            if name in ('fb_drawer', 'drawer_cu'): dst = 'ticket' if bt < (b['t1'] - b['t0'])*0.75 else 'closed'
        if name in ('fb_coil', 'coil_lit'):
            missing = False; jst = 'up'; cst = (0.02, True, False); dst = 'closed'; mode = 'dark'
            people = [('H', lerp(800, 1150, prog(bt, 2.0, 3.0)), F, SW, dict(face=1, expr='smile', walk=0.6 if 2.0 < bt < 5.0 else 0))] if name == 'fb_coil' else []
        if name in ('dawn_enter', 'drawer_open', 'hamsa_shock'):
            mode = 'dawn'
            p = prog(bt, 0, 2.5)
            people = [('H', lerp(1700, 1150, p) if name == 'dawn_enter' else 1320, F, SW, dict(face=-1, walk=0.6 if (name == 'dawn_enter' and p < 1) else 0,
                       expr='shock' if name != 'dawn_enter' else 'neutral', arm_r='up' if name == 'hamsa_shock' else 'down', arm_l='up' if name == 'hamsa_shock' else 'down'))]
        if name == 'shop_arrive':
            p = prog(bt, 0.2, 2.5)
            people = [('A', lerp(1800, 860, p), F, SW, dict(face=-1, walk=0.6 if p < 1 else 0)), ('M', lerp(1950, 620, p), F + 6, SW, dict(face=-1, walk=0.6 if p < 1 else 0, arm_l='chips', arm_r='eat')), H_]
        if name in ('window_wide', 'window_cu', 'shop_coil', 'coil_cu', 'window_measure', 'gap_cu'):
            people = [('A', 620, F, SW, dict(face=-1, arm_r='point' if name in ('window_wide', 'shop_coil') else ('hold' if name == 'window_measure' else 'chin'), arm_l='hip', expr='think', hold_prop=None)),
                      ('M', 860, F + 6, SW, dict(meenu_pose, face=-1)), ('H', 1100, F, SW, dict(face=-1, expr='sad'))]
        if sec == 'c3' or name in ('arjun_phone', 'arjun_phone2'):
            people = [('A', 860, F, SW, dict(face=1, arm_r='hold', hold_prop='phone', arm_l='hip', expr='think')), M_, H_]
        if name in ('meenu_phone', 'phone_hand'):
            people = [('A', 860, F, SW, dict(face=-1, arm_l='hip', arm_r='chin', expr='think')), ('M', 620, F + 6, SW, dict(face=1, arm_r='hold', hold_prop='phone', arm_l='chips', expr='shock')), H_]
        if name in ('drawer_cu2', 'cashbox_cu'):
            people = [('A', 560, F, SW, dict(face=1, arm_r='point', arm_l='hip', expr='think')), ('M', 380, F + 6, SW, dict(meenu_pose, face=1)), ('H', 1340, F, SW, dict(face=-1, expr='sad'))]
        if name in ('kunju_try',):
            people = [('K', 560, F, SW, dict(face=-1, expr='shock', arm_l='up')), ('M', 860, F + 6, SW, dict(face=-1, arm_l='chips', arm_r='eat', expr='laugh')), ('A', 1100, F, SW, dict(face=-1, arm_l='hip', expr='smile'))]
        if name in ('shameer_cu', 'shameer_cu2'):
            people = [('A', 620, F, SW, dict(face=1, arm_l='hip', arm_r='chin', expr='think')), ('B', 1100, F, SW, dict(face=-1, expr='scared', arm_r='up' if name == 'shameer_cu2' else 'down')), H_]
        if sec == 'rev' and name not in ('fb_window', 'fb_jug', 'fb_drawer_break'):
            people = [('A', 860, F, SW, dict(face=1, arm_l='hip', arm_r='point' if name == 'point_wide' else 'chin', expr='smug' if name == 'point_wide' else 'think')),
                      ('M', 620, F + 6, SW, dict(meenu_pose, face=1)), ('H', 1500, F, SW, dict(face=-1, expr='angry' if name in ('point_wide', 'shameer_shock') else 'neutral')),
                      ('B', 1180, F, SW, dict(face=-1, expr='shock' if name in ('point_wide', 'shameer_shock') else 'sad', **({'tilt': 0.15, 'look': (0, 0.9)} if name in ('shameer_down', 'shop_group') else {})))]
            if name == 'police_away':
                p = prog(bt, 0.4, 4.0)
                people = [('P', lerp(1500, 1800, p), F, SW, dict(face=1, walk=0.6 if p < 1 else 0)), ('B', lerp(1250, 1600, p), F, SW, dict(face=1, expr='sad', arm_l='cuffed', arm_r='cuffed', walk=0.6 if p < 1 else 0, tilt=0.12, look=(0, 0.8))),
                          ('A', 860, F, SW, dict(face=1, arm_l='hip')), ('M', 620, F + 6, SW, dict(face=1, arm_l='chips', arm_r='eat', expr='smile')), ('H', 1100, F, SW, dict(face=1, expr='neutral'))]
            if name in ('end_three', 'hamsa_happy', 'meenu_end', 'arjun_smile'):
                missing = False; jst = 'up'; cst = None; dst = 'closed'
                people = [('A', 860, F, SW, dict(face=1, expr='laugh' if name == 'arjun_smile' else 'smile', arm_l='hip', arm_r='hold', hold_prop='glass')),
                          ('M', 620, F + 6, SW, dict(face=1, arm_l='chips', arm_r='eat', expr='laugh')),
                          ('H', 1180, F, SW, dict(face=-1, expr='laugh', arm_r='hold', hold_prop='lotto')), ('K', 1500, F, SW, dict(face=-1, expr='smile', arm_l='hold', hold_prop='glass'))]
        if name in ('fb_window', 'fb_jug', 'fb_drawer_break'):
            mode = 'dark'; missing = True
            p = prog(bt, 0.3, 3.0)
            jst = 'up' if (name == 'fb_window' or (name == 'fb_jug' and bt < 1.2)) else 'fallen'
            cst = (0.5, name == 'fb_window' or (name == 'fb_jug' and bt < 1.2), name != 'fb_window' and not (name == 'fb_jug' and bt < 1.2))
            dst = 'broken' if name == 'fb_drawer_break' and bt > 1.5 else 'closed'
            if name == 'fb_window': people = [('B', lerp(250, 520, p), F, SW, dict(face=1, walk=0.6 if p < 1 else 0, expr='neutral', arm_r='torch'))]
            if name == 'fb_jug': people = [('B', 480, F, SW, dict(face=-1, expr='shock', arm_r='torch', arm_l='up'))]
            if name == 'fb_drawer_break': people = [('B', 1000, F, SW, dict(face=-1, expr='smug' if bt > 1.5 else 'neutral', arm_r='torch', arm_l='hold', hold_prop='lotto' if bt > 1.5 else None))]
        def d(ctx):
            shop_world(ctx, t, b, mode, people, missing, jst, cst, dst, tv)
            if name in ('fb_drawer', 'drawer_cu', 'shop_tv'): stamp(ctx, 'വൈകുന്നേരം 7:00') if name == 'shop_tv' else (sepia(ctx), stamp(ctx, 'രാത്രി 9:00'))
            if name in ('fb_coil', 'coil_lit'): stamp(ctx, 'രാത്രി 10:00')
            if name in ('fb_window', 'fb_jug', 'fb_drawer_break'):
                glow(ctx, 600, 700, 300, (1, 0.95, 0.75), 0.25); sepia(ctx); stamp(ctx, 'പുലർച്ചെ 2:00')
            if name == 'dawn_enter': stamp(ctx, 'രാവിലെ 6:00')
            if name == 'drawer_open': marker(ctx, DRAWER[0] - 60, DRAWER[1] + 110, 1, 'ടിക്കറ്റ് ഇല്ല!', prog(lt_, 0.4, 0.3), -1)
            if name == 'shutter_cu': marker(ctx, SHUTTER[0] + SHUTTER[2]/2 + 90, SHUTTER[1] + SHUTTER[3] - 40, 1, 'അകത്തു നിന്ന് പൂട്ട്', prog(lt_, 0.4, 0.3))
            if name == 'window_cu': marker(ctx, WIN[0] + WIN[2] + 70, WIN[1] + 120, 1, 'ഒരു കമ്പി ഇല്ല!', prog(lt_, 0.4, 0.3))
            if name == 'coil_cu': marker(ctx, COIL[0] + 90, COIL[1] - 60, 1, 'പകുതി കത്തിയ തിരി', prog(lt_, 0.4, 0.3))
            if name == 'cashbox_cu': marker(ctx, 805, COUNTER[1] - 110, 1, 'പണപ്പെട്ടി ഭദ്രം', prog(lt_, 0.4, 0.3))
            if name in ('window_measure', 'gap_cu'):
                gap = WIN[2]/6; tape_measure(ctx, WIN[0] + gap*2 + 7, WIN[0] + gap*4 - 7, WIN[1] + WIN[3]/2, prog(lt_, 0.3, 1.0) if name == 'window_measure' else 1.0)
            if name == 'shop_staff2':
                for k, x in (('F', 640), ('K', 1450), ('B', 380), ('H', 980), ('S', 1700)):
                    nm = {'F': 'ഫാത്തിമ', 'K': 'കുഞ്ഞുമോൻ', 'B': 'ഷമീർ', 'H': 'ഹംസക്ക', 'S': 'സുരേഷ്'}[k]
                    rrect(ctx, x - 95, 330, 190, 56, 12); ctx.set_source_rgba(0.03, 0.03, 0.08, 0.85); ctx.fill(); ftext(ctx, nm, x, 370, 34, '#ffd23f', 180)
            if name == 'kunju_try':
                gap = WIN[2]/6; tape_measure(ctx, WIN[0] + gap*2 + 7, WIN[0] + gap*4 - 7, WIN[1] + WIN[3]/2, 1.0)
        pos = {p[0]: p[1] for p in people}
        def fc(k, z=3.0): return fcam(k, pos.get(k, 960), z, F + (6 if k == 'M' else 0))
        cams = {'shop_busy': [(960, 540, 1.0), (1000, 560, 1.15)], 'tea_pour': [fc('K', 2.4), (BOILER[0], BOILER[1] + 40, 3.2)], 'shop_staff': [(1000, 600, 1.2)],
                'shop_staff2': [(1000, 560, 1.05)], 'shop_tv': [(1000, 500, 1.3)], 'tv_cu': [(TV[0] + TV[2]/2, TV[1] + TV[3]/2, 4.2)], 'hamsa_joy': [fc('H'), fc('H', 2.2)],
                'shop_cheer': [(960, 560, 1.1)], 'fb_drawer': [(950, 620, 1.5)], 'drawer_cu': [(DRAWER[0] + DRAWER[2]/2, DRAWER[1] + 40, 3.8)],
                'fb_coil': [(700, 600, 1.3)], 'coil_lit': [(COIL[0], COIL[1] - 40, 4.5)], 'dawn_enter': [(1100, 600, 1.2)],
                'drawer_open': [(DRAWER[0] + DRAWER[2]/2, DRAWER[1] + 60, 3.0)], 'hamsa_shock': [fc('H'), fc('H', 2.2)], 'shop_arrive': [(960, 600, 1.2)],
                'meenu_cu': [fc('M'), fc('M', 2.3)], 'shop_two': [(760, 620, 1.5)], 'hamsa_cu': [fc('H'), fc('H', 2.3)],
                'shutter_cu': [(SHUTTER[0] + SHUTTER[2]/2, SHUTTER[1] + SHUTTER[3] - 120, 3.0)], 'arjun_cu': [fc('A'), fc('A', 2.3)], 'arjun_note': [fc('A', 2.2)],
                'window_wide': [(600, 560, 1.4)], 'window_cu': [(WIN[0] + WIN[2]/2 + 40, WIN[1] + WIN[3]/2 + 40, 3.0)], 'shop_coil': [(500, 720, 1.6)],
                'coil_cu': [(COIL[0], COIL[1] - 40, 4.5)], 'meenu_yawn': [fc('M', 2.6)], 'window_measure': [(450, 560, 1.8)],
                'gap_cu': [(WIN[0] + WIN[2]/2, WIN[1] + WIN[3]/2, 4.0)], 'drawer_cu2': [(DRAWER[0] + DRAWER[2]/2, DRAWER[1] + 60, 3.0)], 'cashbox_cu': [(805, COUNTER[1] - 50, 4.0)],
                'kunju_try': [(600, 580, 1.4), fc('K', 2.6)], 'arjun_phone': [(860, 600, 1.4)], 'arjun_phone2': [fc('A', 2.6)],
                'meenu_phone': [(760, 620, 1.5)], 'phone_hand': [fc('M', 2.8)], 'shameer_cu': [fc('B'), fc('B', 2.3)], 'shameer_cu2': [fc('B', 2.6)],
                'point_wide': [(960, 600, 1.1), (1100, 620, 1.5)], 'shameer_shock': [fc('B')], 'fb_window': [(450, 600, 1.4)], 'fb_jug': [(400, 760, 1.7)],
                'fb_drawer_break': [(950, 640, 1.5)], 'shameer_down': [fc('B', 2.6), (1000, 620, 1.3)], 'shop_group': [(960, 600, 1.1)],
                'police_away': [(1100, 600, 1.2)], 'end_three': [(1000, 620, 1.3)], 'hamsa_happy': [fc('H', 2.8)], 'meenu_end': [fc('M')], 'arjun_smile': [fc('A')]}[name]
        return d, cams
    # ----- line-up
    if name.startswith('lineup') or name.startswith('sus_') or name in ('replay_four', 'who_card'):
        po = {}; foc = b.get('focus')
        if foc == 'S': po['S'] = dict(expr='smile', arm_r='hold', hold_prop='lotto')
        if foc == 'F': po['F'] = dict(expr='sad', arm_l='hip')
        if foc == 'K': po['K'] = dict(expr='neutral', arm_l='hold', hold_prop='glass')
        if foc == 'B': po['B'] = dict(expr='smile', arm_l='hip')
        def d(ctx):
            lineup_world(ctx, t, b, focus=foc if name.startswith('sus_') else None, poses=po)
            if name in ('replay_four', 'who_card'):
                for i, k in enumerate(('S', 'F', 'K', 'B')): text(ctx, '?', LX[k], 200 + 10*math.sin(t*3 + i), 110, '#ffd23f', alpha=prog(bt, 0.3 + i*0.3, 0.3) if name == 'replay_four' else 1.0)
        cams = {'lineup_wide': [(960, 560, 1.0)], 'lineup_pan': [(500, 600, 1.6), (1400, 600, 1.6)],
                'sus_s': [lineup_head_cam('S', 2.4), lineup_head_cam('S', 1.6)], 'sus_f': [lineup_head_cam('F', 2.4), lineup_head_cam('F', 1.6)],
                'sus_k': [lineup_head_cam('K', 2.4), lineup_head_cam('K', 1.6)], 'sus_k2': [lineup_head_cam('K', 1.5)],
                'sus_b': [lineup_head_cam('B', 2.4), lineup_head_cam('B', 1.6)], 'sus_b2': [lineup_head_cam('B', 1.5)],
                'replay_four': [(960, 560, 1.0)], 'who_card': [(960, 560, 1.0)]}[name]
        return d, cams
    cards = {
        'title': lambda ctx: title_card(ctx, t, lt_), 'lotto_card': lambda ctx: lotto_card(ctx, t, lt_), 'four_reveal': lambda ctx: four_card(ctx, t, lt_, b),
        'q_coil': lambda ctx: coil_card(ctx, t, lt_, 'q'), 'coil_math': lambda ctx: coil_card(ctx, t, lt_, 'math'), 'coil_math2': lambda ctx: coil_card(ctx, t, lt_, 'math2'),
        'q_window': lambda ctx: window_card(ctx, t, lt_, 'q'), 'window_explain': lambda ctx: window_card(ctx, t, lt_, 'explain'),
        'out_one': lambda ctx: four_card(ctx, t, lt_, b, crossed={'K': prog(lt_, 0.4, 0.35)}),
        'q_alibi': lambda ctx: alibi_card(ctx, t, lt_, 'q'), 'alibi_explain': lambda ctx: alibi_card(ctx, t, lt_, 'explain'), 'register_cu': lambda ctx: register_card(ctx, t, lt_),
        'out_three': lambda ctx: four_card(ctx, t, lt_, b, crossed={'K': 1.0, 'F': prog(lt_, 0.3, 0.35), 'S': prog(lt_, 0.7, 0.35)}, qmark=('B',)),
        'status_cu': lambda ctx: status_card(ctx, t, lt_, 'cu'), 'status_full': lambda ctx: status_card(ctx, t, lt_, 'full'), 'q_status': lambda ctx: status_card(ctx, t, lt_, 'q'),
        'status_explain': lambda ctx: status_card(ctx, t, lt_, 'explain'), 'status_explain2': lambda ctx: status_card(ctx, t, lt_, 'explain2'),
        'recap': lambda ctx: recap_card(ctx, t, lt_, b), 'recap_1': lambda ctx: recap_card(ctx, t, lt_, b, 0), 'recap_2': lambda ctx: recap_card(ctx, t, lt_, b, 1),
        'recap_3': lambda ctx: recap_card(ctx, t, lt_, b, 2), 'recap_4': lambda ctx: recap_card(ctx, t, lt_, b, 3),
        'auto_reveal': lambda ctx: auto_card(ctx, t, lt_), 'end_card': lambda ctx: end_card(ctx, t, lt_),
    }
    return cards[name], None
