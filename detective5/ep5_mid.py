
# ================================================================== episode 5 cast / props / worlds / cards
GEORGE = dict(name='GEORGE', h=0.97, sex='m', skin='#c08a60', hair='#8a8580', hairstyle='combed_grey', stache='thick_grey', beard=None,
              top='blazer', top_col='#4a5a3a', shirt='#efe8d8', tie='#7a2a1a', bottom='trousers', bot_col='#5a4a3a', shoe='leather_brown',
              hat=None, glasses=None, build=1.12)
MURUGAN = dict(name='MURUGAN', h=0.92, sex='m', skin='#8e5a36', hair='#15110e', hairstyle='short', stache='neat', beard=None,
               top='uniform', top_col='#3a4a6a', shirt='#3a4a6a', bottom='trousers', bot_col='#2a3448', shoe='leather_black',
               hat=None, glasses=None, build=1.05, wool='#8a2a2a')
LAKSHMI = dict(name='LAKSHMI', h=0.84, sex='f', skin='#a86e46', hair='#120e0c', hairstyle='bun', stache=None, beard=None,
               top='saree', top_col='#d0782a', shirt='#5a2a6a', bottom='saree', bot_col='#d0782a', border='#5a2a6a', shoe='flat_sandal',
               hat=None, glasses=None, build=0.95, jasmine=True)
BIJU = dict(name='BIJU', h=0.98, sex='m', skin='#b07a50', hair='#15110e', hairstyle='curly', stache='light', beard=None,
            top='work', top_col='#2a6a8a', shirt='#2a6a8a', bottom='trousers', bot_col='#3a3a42', shoe='leather_black',
            hat=None, glasses=None, build=1.0)
ROHAN = dict(name='ROHAN', h=1.01, sex='m', skin='#d0a078', hair='#2a2622', hairstyle='short', stache=None, beard='short',
             top='blazer', top_col='#2a3a5a', shirt='#f0f0f0', tie='#2a3a5a', bottom='trousers', bot_col='#c8b48a', shoe='leather_brown',
             hat=None, glasses=None, build=1.0)
SPEC.update({'A': ARJUN, 'M': MEENU, 'G': GEORGE, 'W': MURUGAN, 'L': LAKSHMI, 'B': BIJU, 'R': ROHAN, 'P': POLICE})

# ---- head extras (patched): woollen monkey cap, jasmine string behind the bun
_orig_head = chars.head
def my_head(ctx, spec, g, pose, t):
    _orig_head(ctx, spec, g, pose, t)
    rx, ry, hc, f = g['rx'], g['ry'], g['hc'], pose.get('face', 1)
    if spec.get('wool'):
        col = spec['wool']
        ctx.move_to(-rx*1.1, hc - ry*0.25); ctx.curve_to(-rx*1.2, hc - ry*1.45, rx*1.2, hc - ry*1.45, rx*1.1, hc - ry*0.25)
        ctx.curve_to(rx*0.6, hc - ry*0.4, -rx*0.6, hc - ry*0.4, -rx*1.1, hc - ry*0.25); ctx.close_path()
        shade(ctx, col, -rx, rx, 0.2, 0.3); ctx.fill()
        for k in range(7):
            x = -rx*0.9 + k*rx*0.3; ctx.move_to(x, hc - ry*0.4); ctx.line_to(x*0.7, hc - ry*1.1); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(rx*0.05); ctx.stroke()
        ctx.rectangle(-rx*1.12, hc - ry*0.42, rx*2.24, ry*0.2); ctx.set_source_rgba(*hexc(dk(col, 0.2))); ctx.fill()
        ctx.arc(0, hc - ry*1.32, rx*0.18, 0, 2*math.pi); ctx.set_source_rgba(*hexc(lt(col, 0.2))); ctx.fill()
    if spec.get('jasmine') and not pose.get('no_jasmine'):
        bx = -f*rx*0.85
        for k in range(9):
            a = -1.3 + k*0.28
            x = bx + math.cos(a)*rx*0.35*(-f); y = hc - ry*0.1 + math.sin(a)*ry*0.65 + ry*0.25
            ctx.arc(x, y, rx*0.11, 0, 2*math.pi); ctx.set_source_rgba(0.99, 0.99, 0.95, 1); ctx.fill()
            ctx.arc(x - rx*0.02, y - rx*0.02, rx*0.04, 0, 2*math.pi); ctx.set_source_rgba(0.85, 0.9, 0.7, 1); ctx.fill()
chars.head = my_head

_orig_prop = chars.draw_prop
def money(ctx, x, y, s=1.0, n=3):
    for k in range(n):
        ctx.save(); ctx.translate(x + k*6*s, y - k*14*s)
        rrect(ctx, -60*s, -14*s, 120*s, 28*s, 3*s); ctx.set_source(lin(ctx, 0, -14*s, 0, 14*s, [(0, '#a888d8'), (1, '#6a4aa8')])); ctx.fill_preserve(); outline(ctx, max(1, 1.5*s), 0.5)
        ctx.rectangle(-12*s, -15*s, 24*s, 30*s); ctx.set_source_rgba(0.95, 0.9, 0.7, 1); ctx.fill()
        ctx.restore()

def bill_paper(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-110, -170); ctx.line_to(110, -170); ctx.line_to(110, 160)
    for k in range(11): ctx.line_to(110 - k*20 - 10, 172 if k % 2 == 0 else 160)
    ctx.line_to(-110, 160); ctx.close_path(); ctx.set_source_rgba(0.98, 0.97, 0.92, 1); ctx.fill_preserve(); outline(ctx, 2, 0.4)
    text(ctx, 'MUNNAR', 0, -128, 30, '#1a6a3a'); text(ctx, 'MEDICALS', 0, -96, 30, '#1a6a3a')
    for k in range(3):
        ctx.rectangle(-90, -60 + k*34, 120, 8); ctx.set_source_rgba(0.4, 0.4, 0.45, 0.6); ctx.fill()
        ctx.rectangle(50, -60 + k*34, 40, 8); ctx.fill()
    ctx.rectangle(-90, 52, 180, 3); ctx.set_source_rgba(0.3, 0.3, 0.3, 0.8); ctx.fill()
    text(ctx, '05-12-2026', 0, 92, 24, '#3a3a40'); text(ctx, '8:40 PM', 0, 132, 38, '#c81e1e')
    ctx.restore()

def my_prop(ctx, prop, x, y, hh, f, side, t):
    if prop == 'cashwad': money(ctx, x, y, hh/100, 3)
    elif prop == 'bill': bill_paper(ctx, x, y - hh*0.2, hh/420, 0.1*f)
    elif prop == 'bag':
        rrect(ctx, x - hh*0.3, y, hh*0.6, hh*0.5, hh*0.06); ctx.set_source_rgba(*hexc('#f0f0f0')); ctx.fill_preserve(); outline(ctx, 1.5, 0.4)
        ctx.rectangle(x - hh*0.06, y + hh*0.15, hh*0.12, hh*0.2); ctx.set_source_rgba(0.1, 0.7, 0.3, 1); ctx.fill()
    elif prop == 'phone':
        ctx.save(); ctx.translate(x, y - hh*0.15); ctx.rotate(0.1*f)
        rrect(ctx, -hh*0.16, -hh*0.3, hh*0.32, hh*0.6, hh*0.05); ctx.set_source_rgba(*hexc('#1a1a22')); ctx.fill()
        rrect(ctx, -hh*0.13, -hh*0.26, hh*0.26, hh*0.5, hh*0.03); ctx.set_source_rgba(0.5, 0.7, 1, 0.9); ctx.fill(); ctx.restore()
    elif prop == 'flower':
        jasmine(ctx, x, y - hh*0.1, hh*0.12)
    else: _orig_prop(ctx, prop, x, y, hh, f, side, t)
chars.draw_prop = my_prop

def jasmine(ctx, x, y, r, a=1.0):
    for k in range(5):
        ang = k*2*math.pi/5 - math.pi/2
        ellipse(ctx, x + math.cos(ang)*r*0.55, y + math.sin(ang)*r*0.55, r*0.5, r*0.5); ctx.set_source_rgba(1, 1, 0.97, a); ctx.fill_preserve(); ctx.set_source_rgba(0.6, 0.6, 0.5, 0.5*a); ctx.set_line_width(max(1, r*0.05)); ctx.stroke()
    ctx.arc(x, y, r*0.22, 0, 2*math.pi); ctx.set_source_rgba(0.95, 0.85, 0.4, a); ctx.fill()

# ------------------------------------------------------------------ props
def dog(ctx, x, y, s, face=1, mode='stand', t=0.0):
    """German-shepherd 'Tiger', side view, origin = ground centre; ~330 px long at s=1. mode stand | bark | lie"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s*face, s)
    tan, blk = '#c8883a', '#2a1e16'
    ctx.save(); ctx.scale(1, 0.15); ctx.arc(0, 0, 190, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    lie = mode == 'lie'
    by = -60 if lie else -150
    if not lie:
        for (lx, ph) in ((-110, 0), (-80, 1), (80, 0.5), (110, 1.5)):
            ctx.move_to(lx, by + 20); ctx.line_to(lx + 4, -8); ctx.set_source_rgba(*hexc(dk(tan, 0.15 if lx in (-80, 110) else 0))); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    else:
        for lx in (60, 110): ctx.move_to(lx, -16); ctx.line_to(lx + 90, -10); ctx.set_source_rgba(*hexc(tan)); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    # tail
    wag = math.sin(t*(10 if mode != 'lie' else 2))*0.25
    ctx.move_to(-140, by); ctx.curve_to(-200, by + 20 - 30*wag, -230, by + 70, -215, by + 110 - 20*wag); ctx.set_source_rgba(*hexc(dk(tan, 0.2))); ctx.set_line_width(24); ctx.stroke()
    # body
    ellipse(ctx, 0, by, 160, 62 if not lie else 54); ctx.set_source(lin(ctx, 0, by - 62, 0, by + 62, [(0, lt(tan, 0.15)), (1, dk(tan, 0.3))])); ctx.fill()
    ctx.save(); ellipse(ctx, 0, by, 160, 62); ctx.clip(); ellipse(ctx, -20, by - 46, 130, 40); ctx.set_source_rgba(*hexc(blk, 0.92)); ctx.fill(); ctx.restore()
    # neck + head
    hx, hy = (170, by - 70) if not lie else (175, by - 50)
    ctx.move_to(110, by - 30); ctx.line_to(hx - 10, hy + 30); ctx.set_source_rgba(*hexc(tan)); ctx.set_line_width(70); ctx.stroke()
    ellipse(ctx, hx, hy, 52, 44); ctx.set_source(lin(ctx, 0, hy - 44, 0, hy + 44, [(0, lt(tan, 0.1)), (1, dk(tan, 0.2))])); ctx.fill()
    ctx.save(); ellipse(ctx, hx, hy, 52, 44); ctx.clip(); ellipse(ctx, hx + 10, hy - 40, 40, 22); ctx.set_source_rgba(*hexc(blk, 0.85)); ctx.fill(); ctx.restore()
    bark = mode == 'bark' and (int(t*5) % 2 == 0)
    # snout
    ctx.move_to(hx + 30, hy - 14); ctx.line_to(hx + 100, hy - 2); ctx.line_to(hx + 98, hy + 14); ctx.line_to(hx + 30, hy + 18); ctx.close_path(); ctx.set_source_rgba(*hexc(dk(tan, 0.1))); ctx.fill()
    ctx.move_to(hx + 70, hy - 8); ctx.line_to(hx + 100, hy - 2); ctx.line_to(hx + 98, hy + 12); ctx.line_to(hx + 70, hy + 14); ctx.close_path(); ctx.set_source_rgba(*hexc(blk)); ctx.fill()
    ctx.arc(hx + 100, hy, 9, 0, 2*math.pi); ctx.set_source_rgba(0.05, 0.05, 0.05, 1); ctx.fill()
    if bark:
        ctx.move_to(hx + 34, hy + 18); ctx.line_to(hx + 94, hy + 18); ctx.line_to(hx + 70, hy + 56); ctx.close_path(); ctx.set_source_rgba(*hexc('#5a1414')); ctx.fill()
        ctx.move_to(hx + 40, hy + 22); ctx.line_to(hx + 70, hy + 50); ctx.line_to(hx + 92, hy + 20); ctx.set_source_rgba(*hexc(blk)); ctx.set_line_width(6); ctx.stroke()
        for k in range(3):
            r_ = 40 + k*28
            ctx.arc(hx + 110, hy + 10, r_, -0.6, 0.6); ctx.set_source_rgba(1, 1, 1, 0.8 - k*0.2); ctx.set_line_width(6); ctx.stroke()
    # ears
    for (ex, eh) in ((-16, 60), (10, 66)):
        ctx.move_to(hx + ex - 16, hy - 30); ctx.line_to(hx + ex, hy - 30 - eh); ctx.line_to(hx + ex + 18, hy - 26); ctx.close_path(); ctx.set_source_rgba(*hexc(blk)); ctx.fill()
    # eye
    if mode == 'lie' and t >= 0 and math.sin(t*0.7) > -2:
        ctx.move_to(hx + 14, hy - 8); ctx.curve_to(hx + 20, hy - 2, hx + 30, hy - 2, hx + 36, hy - 8); ctx.set_source_rgba(0.05, 0.03, 0.02, 1); ctx.set_line_width(4); ctx.stroke()
    else:
        ctx.arc(hx + 24, hy - 8, 8, 0, 2*math.pi); ctx.set_source_rgba(0.12, 0.08, 0.04, 1); ctx.fill(); ctx.arc(hx + 26, hy - 10, 3, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        if mode == 'bark':
            ctx.move_to(hx + 10, hy - 22); ctx.line_to(hx + 36, hy - 16); ctx.set_source_rgba(0.05, 0.03, 0.02, 1); ctx.set_line_width(5); ctx.stroke()
    # red collar
    ctx.move_to(hx - 56, hy + 8); ctx.line_to(hx - 20, hy + 44); ctx.set_source_rgba(*hexc('#c8202a')); ctx.set_line_width(14); ctx.stroke()
    ctx.restore()

def chain(ctx, x0, y0, x1, y1, sag=40):
    ctx.move_to(x0, y0); ctx.curve_to(lerp(x0, x1, 0.3), max(y0, y1) + sag, lerp(x0, x1, 0.7), max(y0, y1) + sag, x1, y1)
    ctx.set_source_rgba(0.55, 0.55, 0.58, 1); ctx.set_line_width(4); ctx.set_dash([8, 5]); ctx.stroke(); ctx.set_dash([])

def jeep(ctx, x, y, s=1.0, face=1, lights=True, police=False, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*face, s)
    body = '#4a5a2a' if not police else '#f0f0f0'
    ctx.save(); ctx.scale(1, 0.12); ctx.arc(0, 0, 330, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    ctx.move_to(-300, -60); ctx.line_to(-300, -190); ctx.line_to(150, -190); ctx.line_to(200, -150); ctx.line_to(310, -140); ctx.line_to(310, -60); ctx.close_path()
    ctx.set_source(lin(ctx, 0, -190, 0, -60, [(0, lt(body, 0.15)), (1, dk(body, 0.3))])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
    # canvas top
    ctx.move_to(-300, -190); ctx.line_to(-290, -330); ctx.line_to(120, -330); ctx.line_to(170, -190); ctx.close_path()
    ctx.set_source(lin(ctx, 0, -330, 0, -190, [(0, '#5a5236' if not police else '#2a3a8a'), (1, '#3a3420' if not police else '#1a2a6a')])); ctx.fill()
    ctx.rectangle(-40, -310, 140, 100); ctx.set_source_rgba(0.5, 0.7, 0.9, 0.45); ctx.fill()
    if police:
        rrect(ctx, -160, -150, 260, 50, 8); ctx.set_source_rgba(*hexc('#1a3a8a')); ctx.fill(); ctx.save(); ctx.translate(-30, -112); ctx.scale(face, 1); text(ctx, 'POLICE', 0, 0, 36, '#ffffff'); ctx.restore()
        on = int(t*4) % 2
        ctx.rectangle(-120, -352, 70, 22); ctx.set_source_rgba(1, 0.1, 0.1, 1 if on else 0.3); ctx.fill()
        ctx.rectangle(-50, -352, 70, 22); ctx.set_source_rgba(0.2, 0.4, 1, 0.3 if on else 1); ctx.fill()
        glow(ctx, -85 if on else -15, -340, 380, (1, 0.1, 0.1) if on else (0.2, 0.4, 1), 0.3)
    # spare wheel
    ellipse(ctx, -318, -120, 24, 60); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.fill()
    for wx in (-180, 200):
        ctx.arc(wx, -60, 62, 0, 2*math.pi); ctx.set_source_rgba(0.08, 0.08, 0.08, 1); ctx.fill()
        ctx.arc(wx, -60, 30, 0, 2*math.pi); ctx.set_source_rgba(0.55, 0.55, 0.58, 1); ctx.fill()
    if lights:
        ctx.arc(300, -120, 14, 0, 2*math.pi); ctx.set_source_rgba(1, 0.95, 0.7, 1); ctx.fill()
        ctx.move_to(300, -130); ctx.line_to(900, -260); ctx.line_to(900, 60); ctx.close_path(); ctx.set_source(lin(ctx, 300, 0, 900, 0, [(0, (1, 0.95, 0.7, 0.4)), (1, (1, 0.95, 0.7, 0))])); ctx.fill()
    ctx.restore()

def safe(ctx, mode='closed', x=None, y=None, s=1.0):
    """steel almirah safe; mode closed | open | money"""
    sx, sy, sw, sh = SAFE
    if x is not None: sx, sy = x, y
    ctx.save(); ctx.translate(sx, sy); ctx.scale(s, s)
    ctx.rectangle(-10, sh - 6, sw + 20, 16); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    if mode == 'closed':
        ctx.rectangle(0, 0, sw, sh); ctx.set_source(lin(ctx, 0, 0, sw, 0, [(0, '#4a5a64'), (0.45, '#8a9aa4'), (1, '#3a4850')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
        ctx.rectangle(sw/2 - 2, 10, 4, sh - 20); ctx.set_source_rgba(0, 0, 0, 0.5); ctx.fill()
        ctx.arc(sw/2 + 40, sh*0.42, 32, 0, 2*math.pi); ctx.set_source(lin(ctx, 0, sh*0.42 - 32, 0, sh*0.42 + 32, [(0, '#e8e8ec'), (1, '#6a6a72')])); ctx.fill()
        for k in range(12):
            a = k*math.pi/6; ctx.move_to(sw/2 + 40 + math.cos(a)*22, sh*0.42 + math.sin(a)*22); ctx.line_to(sw/2 + 40 + math.cos(a)*30, sh*0.42 + math.sin(a)*30)
            ctx.set_source_rgba(0.1, 0.1, 0.1, 0.8); ctx.set_line_width(2); ctx.stroke()
        rrect(ctx, sw/2 - 30, sh*0.55, 12, 60, 4); ctx.set_source_rgba(0.85, 0.85, 0.88, 1); ctx.fill()
    else:
        ctx.rectangle(0, 0, sw, sh); ctx.set_source(lin(ctx, 0, 0, 0, sh, [(0, '#1a2228'), (1, '#2a343a')])); ctx.fill()
        for k in range(1, 4): ctx.rectangle(8, k*sh/4, sw - 16, 10); ctx.set_source_rgba(*hexc('#6a7a84')); ctx.fill()
        if mode == 'money':
            glow(ctx, sw/2, sh*0.4, 200, (0.8, 0.7, 1), 0.2)
            for r in range(2):
                for c in range(2): money(ctx, sw*0.3 + c*sw*0.4, sh/4 + r*sh/4 - 6, 0.9, 4)
        # doors swung open
        for sd in (-1, 1):
            ex = 0 if sd < 0 else sw
            ctx.move_to(ex, 0); ctx.line_to(ex + sd*110, -30); ctx.line_to(ex + sd*110, sh + 30); ctx.line_to(ex, sh); ctx.close_path()
            ctx.set_source(lin(ctx, ex, 0, ex + sd*110, 0, [(0, '#5a6a74'), (1, '#9aaab4')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.5)
    ctx.restore()

def wall_clock(ctx, x, y, r, hh, mm, mirror=False, cracked=False, numerals=True, a=1.0, arcs=False):
    ctx.save(); ctx.translate(x, y)
    if mirror: ctx.scale(-1, 1)
    if a <= 0.01: ctx.restore(); return
    ctx.arc(0, 0, r*1.08, 0, 2*math.pi); ctx.set_source(lin(ctx, 0, -r, 0, r, [(0, (0.54, 0.35, 0.16, a)), (1, (0.29, 0.16, 0.06, a))])); ctx.fill()
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source_rgba(0.98, 0.96, 0.9, a); ctx.fill()
    for k in range(60):
        ang = k*math.pi/30 - math.pi/2; L = r*(0.12 if k % 5 == 0 else 0.05)
        ctx.move_to(math.cos(ang)*(r*0.95 - L), math.sin(ang)*(r*0.95 - L)); ctx.line_to(math.cos(ang)*r*0.95, math.sin(ang)*r*0.95)
        ctx.set_source_rgba(0.1, 0.1, 0.12, a); ctx.set_line_width(r*(0.025 if k % 5 == 0 else 0.01)); ctx.stroke()
    if numerals:
        for k in range(1, 13):
            ang = k*math.pi/6 - math.pi/2
            text(ctx, str(k), math.cos(ang)*r*0.72, math.sin(ang)*r*0.72 + r*0.07, r*0.2, '#1a1a1e', alpha=a)
    ha = (hh % 12 + mm/60)*math.pi/6 - math.pi/2; ma = mm*math.pi/30 - math.pi/2
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, 0); ctx.line_to(math.cos(ha)*r*0.5, math.sin(ha)*r*0.5); ctx.set_source_rgba(0.08, 0.08, 0.1, a); ctx.set_line_width(r*0.07); ctx.stroke()
    ctx.move_to(0, 0); ctx.line_to(math.cos(ma)*r*0.78, math.sin(ma)*r*0.78); ctx.set_line_width(r*0.045); ctx.stroke()
    ctx.arc(0, 0, r*0.06, 0, 2*math.pi); ctx.set_source_rgba(0.75, 0.1, 0.1, a); ctx.fill()
    if cracked:
        ctx.set_source_rgba(0.3, 0.3, 0.35, 0.7*a); ctx.set_line_width(max(1, r*0.012))
        for (ang, L) in ((0.4, 0.9), (1.9, 0.7), (3.3, 0.85), (4.8, 0.6)):
            ctx.move_to(r*0.15*math.cos(ang), r*0.15*math.sin(ang)); ctx.line_to(r*L*math.cos(ang + 0.1), r*L*math.sin(ang + 0.1)); ctx.line_to(r*0.98*math.cos(ang - 0.05), r*0.98*math.sin(ang - 0.05)); ctx.stroke()
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source(rad(-r*0.3, -r*0.4, r*0.05, r*1.0, [(0, (1, 1, 1, 0.25*a)), (1, (1, 1, 1, 0))])); ctx.fill()
    ctx.restore()

def tv(ctx, on=True, t=0.0, x=None, y=None, s=1.0):
    tx, ty, tw, th = TV
    if x is not None: tx, ty = x, y
    ctx.save(); ctx.translate(tx, ty); ctx.scale(s, s)
    rrect(ctx, 0, 0, tw, th, 16); ctx.set_source(lin(ctx, 0, 0, 0, th, [(0, '#3a3a40'), (1, '#16161a')])); ctx.fill()
    rrect(ctx, 18, 18, tw - 80, th - 36, 10)
    if on:
        ctx.set_source(lin(ctx, 0, 18, 0, th - 18, [(0, '#e8a0b0'), (1, '#7a3a6a')])); ctx.fill()
        # serial heroine crying (simple)
        ctx.arc(18 + (tw - 80)/2, th*0.5, th*0.2, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#c8906a')); ctx.fill()
        ctx.arc(18 + (tw - 80)/2, th*0.38, th*0.2, math.pi, 2*math.pi); ctx.set_source_rgba(0.08, 0.05, 0.05, 1); ctx.fill()
        for sd in (-1, 1):
            ctx.arc(18 + (tw - 80)/2 + sd*th*0.07, th*0.5, th*0.02, 0, 2*math.pi); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
            ctx.move_to(18 + (tw - 80)/2 + sd*th*0.07, th*0.54); ctx.line_to(18 + (tw - 80)/2 + sd*th*0.07, th*0.54 + th*0.1*((t*2) % 1)); ctx.set_source_rgba(0.6, 0.8, 1, 1); ctx.set_line_width(3); ctx.stroke()
        glow(ctx, tw/2, th/2, tw*0.9, (1, 0.7, 0.85), 0.25)
    else:
        ctx.set_source(lin(ctx, 0, 18, tw, th, [(0, '#1a1e24'), (1, '#060608')])); ctx.fill()
        ctx.move_to(40, 40); ctx.line_to(90, 30); ctx.set_source_rgba(1, 1, 1, 0.12); ctx.set_line_width(6); ctx.stroke()
    for k in range(2): ctx.arc(tw - 34, 60 + k*50, 12, 0, 2*math.pi); ctx.set_source_rgba(0.5, 0.5, 0.55, 1); ctx.fill()
    ctx.move_to(tw*0.35, 0); ctx.line_to(tw*0.2, -80); ctx.move_to(tw*0.45, 0); ctx.line_to(tw*0.6, -90); ctx.set_source_rgba(0.6, 0.6, 0.65, 1); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def basket(ctx, x, y, s=1.0, money_up=0.0, tag=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if money_up > 0:
        glow(ctx, 0, -140 - 80*money_up, 220, (1, 0.9, 0.5), 0.35*money_up)
        for k in range(3): money(ctx, -40 + k*40, -120 - 90*money_up - k*8, 1.0, 3)
    ctx.move_to(-110, -150); ctx.line_to(110, -150); ctx.line_to(75, 0); ctx.line_to(-75, 0); ctx.close_path()
    ctx.set_source(lin(ctx, -110, 0, 110, 0, [(0, '#7a5a2a'), (0.5, '#c8a060'), (1, '#6a4a1e')])); ctx.fill()
    for k in range(7):
        yy = -140 + k*20; ctx.move_to(-108 + k*4.5, yy); ctx.line_to(108 - k*4.5, yy); ctx.set_source_rgba(0.3, 0.2, 0.05, 0.4); ctx.set_line_width(3); ctx.stroke()
    for k in range(12):
        ctx.move_to(-100 + k*18, -150); ctx.line_to(-68 + k*12, 0); ctx.set_source_rgba(0.3, 0.2, 0.05, 0.25); ctx.set_line_width(2); ctx.stroke()
    rnd = random.Random(int(x))
    for k in range(26):
        ellipse(ctx, rnd.uniform(-95, 95), -150 - rnd.uniform(0, 26), 16, 9); ctx.set_source_rgba(*hexc(['#2a7a2a', '#3a9a3a', '#4aa83a'][k % 3])); ctx.fill()
    if tag:
        rrect(ctx, -60, -90, 120, 40, 6); ctx.set_source_rgba(1, 1, 0.9, 1); ctx.fill(); text(ctx, tag, 0, -62, 22, '#3a2a1a')
    ctx.restore()

def rain(ctx, t, a=0.35, n=170, seed=3, x0=-200, x1=W + 100):
    rnd = random.Random(seed); ctx.set_line_width(2)
    for k in range(n):
        xx = rnd.uniform(x0, x1); sp = rnd.uniform(900, 1400); ph = rnd.uniform(0, H)
        y = (ph + t*sp) % (H + 200) - 100; x = xx + y*0.15
        ctx.move_to(x, y); ctx.line_to(x + 6, y + 38); ctx.set_source_rgba(0.75, 0.82, 1, a*rnd.uniform(0.5, 1)); ctx.stroke()

def stamp(ctx, lab, x=1740, y=90):
    w_ = text_w(ctx, lab, 44) + 40
    rrect(ctx, x - w_/2, y - 46, w_, 64, 12); ctx.set_source_rgba(0, 0, 0, 0.55); ctx.fill()
    text(ctx, lab, x, y, 44, '#ffffff')

def flash(ctx, lt_, at=0.6):
    q = max(0.0, 1 - abs(lt_ - at)/0.12)
    if q > 0: ctx.set_source_rgba(0.85, 0.9, 1, 0.7*q); ctx.paint()

# ------------------------------------------------------------------ worlds
SE = 0.31   # exterior people scale
def ext_world(ctx, t, b, mode='night', people=(), dog_mode='lie', dog_x=None, rain_a=0.0, jeep_x=None, jeep_face=1, police=False):
    bgs.paint(ctx, {'day': 'est_day', 'night': 'est_night', 'dark': 'est_dark'}[mode])
    dx = dog_x if dog_x is not None else KENNEL_X
    chain(ctx, KENNEL_X + 60, EXT_FLOOR - 40, dx + 30, EXT_FLOOR - 30, 20)
    if jeep_x is not None: jeep(ctx, jeep_x, EXT_FLOOR + 40, 0.45, jeep_face, lights=mode != 'day', police=police, t=t)
    for (k, x, y, s, po) in sorted(people, key=lambda p: p[2]):
        pp = dict(face=1, expr='neutral'); pp.update(po); pp['talk'] = talk_of(b, k, t)
        human(ctx, x, y, s, SPEC[k], pp, t)
    dog(ctx, dx, EXT_FLOOR + 6, 0.34, -1 if dog_mode == 'bark' else 1, dog_mode, t)
    if rain_a: rain(ctx, t, rain_a)

def office_world(ctx, t, b, lit=True, who=(), poses=None, pos=None, safe_mode='open', clock='floor', flower=True):
    bgs.paint(ctx, 'off' if lit else 'off_dark')
    sfn = lambda: safe(ctx, safe_mode)
    if lit: sfn()
    else:
        ctx.push_group(); sfn(); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.4)
    if clock == 'wall': wall_clock(ctx, CLK[0], CLK[1] + 70, 64, 6, 5)
    elif clock == 'floor':
        ctx.save(); ctx.translate(1255, FLOOR + 18); ctx.rotate(-0.25); ctx.scale(1, 0.55); wall_clock(ctx, 0, 0, 58, 8, 40, cracked=True); ctx.restore()
    # mirror reflection: a soft view of the room + the fallen clock mirrored
    mx, my, mw, mh = MIRROR
    ctx.save(); ctx.rectangle(mx, my, mw, mh); ctx.clip()
    ctx.set_source(lin(ctx, mx, my, mx + mw, my + mh, [(0, (1, 1, 1, 0.08)), (1, (1, 1, 1, 0.0))])); ctx.paint()
    if clock == 'floor': wall_clock(ctx, mx + mw*0.55, my + mh*0.72, 46, 8, 40, mirror=True, cracked=True, a=0.75)
    for k in range(3):
        ctx.move_to(mx + 40 + k*70, my); ctx.line_to(mx + k*70 - 20, my + mh); ctx.set_source_rgba(1, 1, 1, 0.07); ctx.set_line_width(18); ctx.stroke()
    ctx.restore()
    if flower: jasmine(ctx, SAFE[0] + 40, FLOOR + 12, 13)
    poses = poses or {}; pos = pos or {}
    base = {'G': 1180, 'A': 860, 'M': 640, 'L': 1100, 'W': 420}
    for k in sorted(who, key=lambda k: pos.get(k, base.get(k, 960))):
        x = pos.get(k, base.get(k, 960)); po = dict(face=1 if x < 960 else -1, expr='neutral'); po.update(poses.get(k, {}))
        po['talk'] = talk_of(b, k, t)
        human(ctx, x, FLOOR + (8 if k in 'MA' else 0), SW, SPEC[k], po, t)

def face_cam(k, x, z=3.0, dy=40, floor=FLOOR, s=SW):
    g = geo(SPEC[k]); return (x, floor + g['hc']*s + dy*(3.0/z), z)

def gate_world(ctx, t, b, who=('G', 'W'), poses=None, pos=None, rain_a=0.4):
    bgs.paint(ctx, 'gate')
    poses = poses or {}; pos = pos or {}
    base = {'G': 760, 'W': 1120}
    for k in who:
        x = pos.get(k, base[k]); po = dict(face=1 if x < 960 else -1, expr='smile', arm_r='hold', hold_prop='tea'); po.update(poses.get(k, {})); po['talk'] = talk_of(b, k, t)
        human(ctx, x, FLOOR, SW, SPEC[k], po, t)
    if rain_a:
        rain(ctx, t, rain_a, 90, 5, 1420, W + 100); rain(ctx, t, rain_a*0.6, 60, 6, -200, 300)

def lines_world(ctx, t, b, lit=True, people=(), rain_a=0.0):
    bgs.paint(ctx, 'lines_out' if lit else 'lines_out_dark')
    for (k, x, po) in people:
        pp = dict(face=1, expr='neutral'); pp.update(po); pp['talk'] = talk_of(b, k, t)
        human(ctx, x, FLOOR + 30, 0.6, SPEC[k], pp, t)
    if rain_a: rain(ctx, t, rain_a)

def house_world(ctx, t, b, tv_on=False, who=('L', 'A', 'M'), poses=None, pos=None):
    bgs.paint(ctx, 'lines_in')
    tv(ctx, tv_on, t)
    poses = poses or {}; pos = pos or {}
    base = {'L': 1240, 'A': 480, 'M': 280}
    for k in sorted(who, key=lambda k: pos.get(k, base.get(k, 960))):
        x = pos.get(k, base[k]); po = dict(face=1 if x < 960 else -1, expr='neutral'); po.update(poses.get(k, {})); po['talk'] = talk_of(b, k, t)
        human(ctx, x, FLOOR + 8, SW, SPEC[k], po, t)

def town_world(ctx, t, b, biju=True, rain_a=0.3):
    bgs.paint(ctx, 'town')
    jeep(ctx, 1640, FLOOR + 40, 0.62, -1, lights=False, t=t)
    if biju: human(ctx, 980, FLOOR - 20, SW, BIJU, dict(face=1, expr='neutral', arm_r='hold', hold_prop='bag', talk=talk_of(b, 'B', t)), t)
    if rain_a: rain(ctx, t, rain_a)

def weigh_world(ctx, t, b, people=(), up=0.0, police=False):
    bgs.paint(ctx, 'weigh')
    if police: jeep(ctx, lerp(2300, 1500, sprog(t - b['t0'], 0.0, 2.5)), FLOOR + 40, 0.62, -1, lights=False, police=True, t=t)
    for k in range(5):
        basket(ctx, 540 + k*190, FLOOR + 10, 0.85, money_up=up if k == 3 else 0.0)
    for (k, x, po) in sorted(people, key=lambda p: p[1]):
        pp = dict(face=1, expr='neutral'); pp.update(po); pp['talk'] = talk_of(b, k, t)
        human(ctx, x, FLOOR + 20, SW, SPEC[k], pp, t)

LX = {'W': 330, 'L': 750, 'B': 1170, 'R': 1590}
LLAB = {'W': 'WATCHMAN', 'L': 'CLERK', 'B': 'DRIVER', 'R': 'TEA BUYER'}
LNAME = {'W': 'MURUGAN', 'L': 'LAKSHMI', 'B': 'BIJU', 'R': 'ROHAN'}
def lineup_world(ctx, t, b, focus=None, poses=None, dim=()):
    bgs.paint(ctx, 'lineup')
    poses = poses or {}
    for k in ('W', 'L', 'B', 'R'):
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
    safe(ctx, 'open', W/2 - 150, 560, 0.7)
    basket(ctx, W/2 - 420, 980, 1.2); basket(ctx, W/2 + 420, 980, 1.2)
    text(ctx, '?', W/2 + 260, 660 + 12*math.sin(t*3), 170, '#ffd23f')
    text(ctx, 'DETECTIVE ARJUN', W/2, 150, 46, '#f0c860', alpha=prog(lt_, 0.1, 0.4))
    s = 1 + 0.03*sprog(lt_, 0, 3)
    ctx.save(); ctx.translate(W/2, 290); ctx.scale(s, s)
    text(ctx, 'WHO STOLE THE', 0, 0, 92, '#ffffff', alpha=prog(lt_, 0.2, 0.3))
    text(ctx, 'TEA ESTATE PAYROLL?', 0, 110, 104, '#ffd23f', alpha=prog(lt_, 0.5, 0.3)); ctx.restore()
    text(ctx, 'A Malayalam detective riddle', W/2, 1040, 34, '#e0c8d0', alpha=prog(lt_, 1.0, 0.5))

def pay_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    for k in range(4):
        q = prog(lt_, 0.2 + k*0.25, 0.3)
        if q > 0: money(ctx, 560 + k*120, 640, 2.2*back(q), 4)
    text(ctx, 'PAY DAY TOMORROW', W/2, 200, 76, '#ffd23f', alpha=prog(lt_, 0.1, 0.3))
    text(ctx, 'Rs 3,00,000', W/2, 860, 110, '#ffffff', alpha=prog(lt_, 1.0, 0.3))
    text(ctx, 'WAGES FOR 200 WORKERS', W/2, 960, 46, '#a8d8ff', alpha=prog(lt_, 1.4, 0.3))

SUS4 = [('W', 'MURUGAN', 'WATCHMAN', 0.0), ('L', 'LAKSHMI', 'CLERK', 0.22), ('B', 'BIJU', 'DRIVER', 0.45), ('R', 'ROHAN', 'TEA BUYER', 0.7)]
def four_card(ctx, t, lt_, b, reveal=True):
    bgs.paint(ctx, 'card')
    dur = b['t1'] - b['t0']
    for i, (k, nm, role, at) in enumerate(SUS4):
        x = 330 + i*420; spec = SPEC[k]
        on = reveal and lt_ > at*dur
        q = prog(lt_, at*dur, 0.5) if reveal else 0
        glow(ctx, x, 560, 260, (1, 0.9, 0.6), 0.18*q)
        sp = spec if on else dict(spec, skin='#0c0a14', hair='#0c0a14', top_col='#0c0a14', shirt='#0c0a14', bot_col='#0c0a14', border='#0c0a14', stache=None, beard=None, wool='#0c0a14', jasmine=False, tie='#0c0a14')
        human(ctx, x, 930, 0.8, sp, dict(face=1 if i < 2 else -1, expr='neutral'), t, shadow=True)
        if not on: text(ctx, '?', x, 330, 120, '#ffd23f', alpha=0.9)
        else:
            rrect(ctx, x - 190, 950, 380, 96, 14); ctx.set_source_rgba(0.05, 0.05, 0.12, 0.9*q); ctx.fill()
            text(ctx, nm, x, 992, 34, '#ffffff', alpha=q); text(ctx, role, x, 1030, 26, '#ffd23f', alpha=q)
    text(ctx, '4 PEOPLE ON THE ESTATE. 1 THIEF.', W/2, 120, 60, '#ffffff')

def dog_card(ctx, t, lt_, mode):
    """mode q | explain | known | out"""
    bgs.paint(ctx, 'card_blue')
    if mode == 'q':
        glow(ctx, W/2, 640, 500, (1, 0.9, 0.6), 0.2)
        dog(ctx, W/2 - 80, 900, 1.6, 1, 'lie', t)
        text(ctx, 'NOT ONE BARK ALL NIGHT', W/2, 330, 64, '#ffffff')
        return
    if mode == 'explain':
        # path from the dark yard past the dog into the door
        dog(ctx, 760, 880, 1.2, 1, 'lie', t)
        ctx.rectangle(1300, 260, 260, 640); ctx.set_source(lin(ctx, 0, 260, 0, 900, [(0, '#5a3418'), (1, '#2a1608')])); ctx.fill()
        text(ctx, 'OFFICE', 1430, 240, 40, '#ffd23f')
        p = sprog(lt_, 0.3, 2.4)
        ctx.move_to(100, 960); ctx.line_to(lerp(100, 1430, p), lerp(960, 900, p)); ctx.set_source_rgba(*hexc('#ff5a5a')); ctx.set_line_width(10); ctx.set_dash([24, 14]); ctx.stroke(); ctx.set_dash([])
        marker(ctx, 900, 620, 1, 'THIEF WALKED PAST TIGER', prog(lt_, 1.0, 0.3))
        marker(ctx, 900, 720, 2, 'TIGER STAYED SILENT', prog(lt_, 2.0, 0.3))
        return
    text(ctx, 'TIGER BARKS AT STRANGERS ONLY', W/2, 120, 58, '#ffd23f')
    cols = [('R', 'ROHAN', False), ('W', 'MURUGAN', True), ('L', 'LAKSHMI', True), ('B', 'BIJU', True)]
    for i, (k, nm, known) in enumerate(cols):
        x = 300 + i*440; q = prog(lt_, 0.2 + i*0.35, 0.35)
        rrect(ctx, x - 190, 200, 380, 700, 26); ctx.set_source(lin(ctx, 0, 200, 0, 900, [(0, '#24305a'), (1, '#121a36')])); ctx.fill()
        ctx.save(); rrect(ctx, x - 190, 200, 380, 700, 26); ctx.clip()
        human(ctx, x, 1100, 1.0, SPEC[k], dict(face=1 if i < 2 else -1, expr='neutral' if known else 'scared'), t); ctx.restore()
        text(ctx, nm, x, 960, 40, '#ffffff', alpha=q)
        rrect(ctx, x - 150, 990, 300, 60, 12); ctx.set_source_rgba(*hexc('#2a8a4a' if known else '#c8302c', 0.9*q)); ctx.fill()
        text(ctx, 'KNOWN: SILENT' if known else 'STRANGER: BARK!', x, 1030, 26, '#ffffff', alpha=q)
        if mode == 'out' and not known:
            xmark(ctx, x, 520, 130, prog(lt_, 0.6, 0.3))

def clock_q_card(ctx, t, lt_):
    """what Meenu sees: the fallen clock inside the mirror frame"""
    ctx.set_source(lin(ctx, 0, 0, 0, H, [(0, '#3a2414'), (1, '#1a0e06')])); ctx.paint()
    rrect(ctx, 520, 60, 880, 960, 30); ctx.set_source(lin(ctx, 0, 60, 0, 1020, [(0, '#c8963a'), (1, '#7a5418')])); ctx.fill()
    ctx.rectangle(560, 100, 800, 880); ctx.set_source(lin(ctx, 560, 100, 1360, 980, [(0, '#9ab0bc'), (1, '#4a5a68')])); ctx.fill()
    wall_clock(ctx, W/2, 560, 330, 8, 40, mirror=True, cracked=True)
    rrect(ctx, 1460, 420, 380, 200, 20); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.85); ctx.fill()
    text(ctx, 'IN THE MIRROR', 1650, 500, 36, '#a8d8ff'); text(ctx, 'MEENU: 3:20?', 1650, 570, 40, '#ffd23f')

def clock_flip_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    text(ctx, 'A MIRROR FLIPS LEFT AND RIGHT', W/2, 120, 58, '#ffd23f')
    p = sprog(lt_, 0.8, 1.6)
    for i, (lab, mir) in enumerate((('IN THE MIRROR', True), ('REAL CLOCK', False))):
        cx = 560 + i*800; q = prog(lt_, 0.2 + i*1.4, 0.4)
        if q <= 0: continue
        wall_clock(ctx, cx, 560, 290, 8, 40, mirror=mir, cracked=True, a=q)
        text(ctx, lab, cx, 950, 44, '#ffffff', alpha=q)
    q = prog(lt_, 0.6, 0.4)
    ctx.move_to(860, 560); ctx.line_to(1060, 560); ctx.set_source_rgba(1, 0.82, 0.25, q); ctx.set_line_width(12); ctx.stroke()
    ctx.move_to(1060, 530); ctx.line_to(1100, 560); ctx.line_to(1060, 590); ctx.close_path(); ctx.fill()
    green_box(ctx, 1360 - 320, 250, 640, 640, prog(lt_, 2.4, 0.3))

def clock_math_card(ctx, t, lt_):
    ctx.set_source(lin(ctx, 0, 0, 0, H, [(0, '#10182a'), (1, '#05080f')])); ctx.paint()
    text(ctx, 'MIRROR TIME TRICK', W/2, 140, 60, '#a8d8ff')
    steps = [('12 : 00', '#ffffff', 0.2), ('-   3 : 20', '#ffffff', 0.8), ('=   8 : 40', '#2ad06a', 1.6)]
    for i, (s_, col, at) in enumerate(steps):
        text(ctx, s_, W/2, 380 + i*170, 130, col, alpha=prog(lt_, at, 0.3))
    ctx.rectangle(W/2 - 380, 560, 760, 8); ctx.set_source_rgba(1, 1, 1, prog(lt_, 1.2, 0.3)); ctx.fill()
    green_box(ctx, W/2 - 330, 600, 660, 180, prog(lt_, 2.0, 0.3))
    wall_clock(ctx, 1600, 560, 170, 8, 40, cracked=True, a=prog(lt_, 2.2, 0.3))
    wall_clock(ctx, 320, 560, 170, 8, 40, mirror=True, cracked=True, a=prog(lt_, 0.5, 0.3))

def flower_card(ctx, t, lt_):
    ctx.set_source(lin(ctx, 0, 0, 0, H, [(0, '#5a1a14'), (1, '#2a0a06')])); ctx.paint()
    for k in range(-8, 24): ctx.move_to(W/2 + (k - 8)*120, 0); ctx.line_to(W/2 + (k - 8)*300, H); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(1260, 0, 660, 760); ctx.set_source(lin(ctx, 1260, 0, W, 0, [(0, '#4a5a64'), (0.5, '#8a9aa4'), (1, '#3a4850')])); ctx.fill()
    ctx.rectangle(1260, 760, 660, 30); ctx.set_source_rgba(0, 0, 0, 0.4); ctx.fill()
    glow(ctx, 900, 820, 400, (1, 1, 0.9), 0.25)
    jasmine(ctx, 900, 820, 130)
    for k in range(3): ellipse(ctx, 760 + k*60, 900 + (k % 2)*16, 22, 8); ctx.set_source_rgba(0.6, 0.75, 0.9, 0.5); ctx.fill()
    marker(ctx, 1080, 640, 1, 'FRESH JASMINE', prog(lt_, 0.4, 0.3))
    marker(ctx, 1080, 730, 2, 'STILL WET WITH RAIN', prog(lt_, 1.1, 0.3))

def bill_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card_blue')
    bill_paper(ctx, W/2 if mode == 'cu' else 520, 620 if mode == 'cu' else 560, 2.1 if mode == 'cu' else 1.9, -0.04)
    if mode == 'cu':
        marker(ctx, W/2 + 270, 880, 1, 'TIME: 8:40 PM', prog(lt_, 0.5, 0.3)); return
    q = prog(lt_, 0.3, 0.4)
    rrect(ctx, 1000, 260, 760, 560, 30); ctx.set_source_rgba(0.04, 0.08, 0.2, 0.9*q); ctx.fill()
    text(ctx, '8:40 PM', 1380, 400, 90, '#ffd23f', alpha=q)
    text(ctx, 'BIJU: IN MUNNAR TOWN', 1380, 520, 44, '#ffffff', alpha=prog(lt_, 0.8, 0.3))
    text(ctx, 'THEFT: AT THE ESTATE', 1380, 610, 44, '#ffffff', alpha=prog(lt_, 1.4, 0.3))
    text(ctx, '40 MINUTES APART', 1380, 720, 50, '#ff7a6a', alpha=prog(lt_, 2.0, 0.3))
    green_box(ctx, 990, 250, 780, 580, prog(lt_, 2.6, 0.3))

def map_card(ctx, t, lt_, mode):
    ctx.set_source(lin(ctx, 0, 0, 0, H, [(0, '#2a4a3a'), (1, '#122a1e')])); ctx.paint()
    # hills contour lines
    for k in range(12):
        ctx.move_to(0, 180 + k*80)
        for x in range(0, W + 40, 40): ctx.line_to(x, 180 + k*80 + 30*math.sin(x/200 + k))
        ctx.set_source_rgba(1, 1, 1, 0.06); ctx.set_line_width(3); ctx.stroke()
    pts = [(300, 820), (520, 640), (800, 700), (1050, 480), (1350, 560), (1620, 300)]
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.set_source_rgba(0.95, 0.85, 0.55, 1); ctx.set_line_width(16); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.set_source_rgba(0.3, 0.25, 0.15, 1); ctx.set_line_width(3); ctx.set_dash([20, 14]); ctx.stroke(); ctx.set_dash([])
    for (x, y, lab, col) in ((300, 820, 'SILVER HILL ESTATE', '#2ad06a'), (1620, 300, 'MUNNAR TOWN', '#4ab0ff')):
        ctx.arc(x, y, 34, 0, 2*math.pi); ctx.set_source_rgba(*hexc(col)); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(5); ctx.stroke()
        w_ = text_w(ctx, lab, 34) + 40; rrect(ctx, x - w_/2, y + 50, w_, 60, 12); ctx.set_source_rgba(0, 0, 0, 0.7); ctx.fill(); text(ctx, lab, x, y + 92, 34, '#ffffff')
    q = prog(lt_, 0.5, 0.3)
    rrect(ctx, 820, 330, 330, 90, 18); ctx.set_source_rgba(*hexc('#e8283a', 0.92*q)); ctx.fill(); text(ctx, '40 MIN BY JEEP', 985, 390, 38, '#ffffff', alpha=q)
    jp = sprog(lt_, 0.3, 3.0) if mode == 'show' else 1.0
    seg = jp*(len(pts) - 1); i = min(len(pts) - 2, int(seg)); f = seg - i
    jx, jy = lerp(pts[i][0], pts[i+1][0], f), lerp(pts[i][1], pts[i+1][1], f)
    jeep(ctx, jx, jy + 10, 0.18, 1, lights=False)
    if mode == 'explain':
        for (x, y, lab, col) in ((1620, 170, 'BIJU 8:40 PM', '#4ab0ff'), (300, 690, 'THEFT 8:40 PM', '#e8283a')):
            qq = prog(lt_, 0.4 if x > 1000 else 1.2, 0.3)
            w_ = text_w(ctx, lab, 40) + 40; rrect(ctx, x - w_/2, y - 50, w_, 70, 14); ctx.set_source_rgba(*hexc(col, 0.92*qq)); ctx.fill(); text(ctx, lab, x, y - 2, 40, '#ffffff', alpha=qq)

def out_card(ctx, t, lt_):
    bgs.paint(ctx, 'card')
    text(ctx, 'WHO IS LEFT?', W/2, 120, 70, '#ffd23f')
    rows = [('R', 'ROHAN', 'TIGER BARKS AT HIM', True), ('W', 'MURUGAN', 'WITH GEORGE AT THE GATE', True), ('B', 'BIJU', 'IN TOWN AT 8:40', True), ('L', 'LAKSHMI', '?', False)]
    for i, (k, nm, why, out) in enumerate(rows):
        x = 300 + i*440; q = prog(lt_, 0.2 + i*0.45, 0.35)
        rrect(ctx, x - 190, 200, 380, 640, 26); ctx.set_source(lin(ctx, 0, 200, 0, 840, [(0, '#24305a'), (1, '#121a36')])); ctx.fill()
        ctx.save(); rrect(ctx, x - 190, 200, 380, 640, 26); ctx.clip()
        human(ctx, x, 1080, 1.0, SPEC[k], dict(face=1 if i < 2 else -1, expr='neutral' if out else 'scared'), t); ctx.restore()
        text(ctx, nm, x, 900, 42, '#ffffff')
        if out:
            xmark(ctx, x, 520, 120, q)
            rrect(ctx, x - 200, 930, 400, 64, 12); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.85*q); ctx.fill(); text(ctx, why, x, 972, 22, '#ffffff', alpha=q)
        else:
            text(ctx, '?', x, 400 + 10*math.sin(t*3), 150, '#ffd23f', alpha=q)
            green_box(ctx, x - 200, 190, 400, 660, prog(lt_, 2.2, 0.3))

def tv_card(ctx, t, lt_, mode):
    if mode == 'timeline':
        bgs.paint(ctx, 'card_blue')
        text(ctx, 'POWER IN THE WORKERS\' LINES', W/2, 130, 58, '#ffd23f')
        x0, x1, y = 260, 1660, 560
        def X(hm): return x0 + (hm - 20*60)/(90)*(x1 - x0)
        ctx.rectangle(x0, y - 30, X(20*60 + 30) - x0, 60); ctx.set_source_rgba(*hexc('#2ad06a')); ctx.fill()
        q = prog(lt_, 0.4, 0.6)
        ctx.rectangle(X(20*60 + 30), y - 30, (X(21*60 + 30) - X(20*60 + 30))*q, 60); ctx.set_source_rgba(*hexc('#e8283a')); ctx.fill()
        for (hm, lab) in ((20*60, '8:00'), (20*60 + 30, '8:30'), (21*60, '9:00'), (21*60 + 30, '9:30')):
            ctx.rectangle(X(hm) - 3, y - 50, 6, 100); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill(); text(ctx, lab, X(hm), y + 110, 44, '#ffffff')
        text(ctx, 'POWER ON', (x0 + X(20*60 + 30))/2, y - 60, 36, '#7ef0a0')
        text(ctx, 'POWER CUT (STORM)', (X(20*60 + 30) + X(21*60 + 30))/2, y - 60, 36, '#ff8a7a', alpha=q)
        q2 = prog(lt_, 1.6, 0.4)
        ctx.rectangle(X(20*60), y + 170, X(21*60) - X(20*60), 50); ctx.set_source_rgba(1, 0.82, 0.25, 0.9*q2); ctx.fill()
        text(ctx, "LAKSHMI: 'I WATCHED TV 8 TO 9'", (X(20*60) + X(21*60))/2, y + 290, 40, '#ffd23f', alpha=q2)
        xmark(ctx, (X(20*60 + 30) + X(21*60))/2, y + 195, 50, prog(lt_, 2.4, 0.3))
        return
    # close-up of the TV
    ctx.set_source(lin(ctx, 0, 0, 0, H, [(0, '#3a5260'), (1, '#1a2a30')])); ctx.paint()
    on = mode in ('on', 'q')
    tv(ctx, on, t, 560, 370, 2.5)
    if mode == 'off':
        marker(ctx, 1500, 300, 1, 'NO POWER AFTER 8:30', prog(lt_, 0.3, 0.3), side=-1)
    if mode == 'q':
        rrect(ctx, 1420, 860, 460, 90, 18); ctx.set_source_rgba(0, 0, 0, 0.7); ctx.fill(); text(ctx, "'8 TO 9 PM'", 1650, 920, 50, '#ffd23f')

REC = ('THE DOG KNEW THE THIEF', 'CLOCK STOPPED AT 8:40', 'JASMINE BY THE SAFE', 'A FALSE TV STORY')
def recap_card(ctx, t, lt_, b, hl=None):
    bgs.paint(ctx, 'card')
    text(ctx, 'THE CLUES', W/2, 130, 70, '#ffd23f')
    for i, lab in enumerate(REC):
        x = 270 + i*460
        q = prog(lt_, 0.2 + i*0.45, 0.35) if hl is None else 1.0
        ctx.save(); ctx.translate(x, 570); sc = back(q)*(1.08 if hl == i else 1.0); ctx.scale(sc, sc)
        if hl is not None and hl != i: ctx.push_group()
        rrect(ctx, -210, -300, 420, 600, 30); ctx.set_source(lin(ctx, 0, -300, 0, 300, [(0, '#24305a'), (1, '#121a36')])); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc('#2ad06a' if hl == i else '#1e6ae8')); ctx.set_line_width(7 if hl == i else 5); ctx.stroke()
        ctx.arc(-160, -240, 30, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1e6ae8')); ctx.fill(); text(ctx, str(i + 1), -160, -228, 34, '#ffffff')
        if i == 0: dog(ctx, -30, 60, 0.75, 1, 'lie', t)
        elif i == 1: wall_clock(ctx, 0, -40, 130, 8, 40, cracked=True)
        elif i == 2: jasmine(ctx, 0, -40, 90)
        else: tv(ctx, False, t, -150, -140, 1.0)
        text(ctx, lab, 0, 250, 27 if len(lab) < 20 else 23, '#ffffff')
        if hl is not None and hl != i: ctx.pop_group_to_source(); ctx.paint_with_alpha(0.35)
        ctx.restore()

def basket_card(ctx, t, lt_):
    bgs.paint(ctx, 'weigh')
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0.05, 0.4); ctx.fill()
    glow(ctx, 960, 560, 600, (1, 0.85, 0.4), 0.35*prog(lt_, 0.6, 0.6))
    basket(ctx, 960, 1060, 3.2, money_up=sprog(lt_, 0.4, 1.2))
    text(ctx, 'HIDDEN UNDER THE TEA LEAVES!', W/2, 150, 70, '#ffd23f', alpha=prog(lt_, 1.2, 0.4))

def end_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    human(ctx, 230, 1040, 0.95, ARJUN, dict(face=1, expr='smile', arm_r='wave'), t)
    human(ctx, 1640, 1040, 0.95, MEENU, dict(face=-1, expr='laugh', arm_l='chips', arm_r='eat'), t)
    dog(ctx, W/2 - 60, 1020, 0.9, 1, 'stand', t)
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
    EF = EXT_FLOOR
    # ----- estate exterior (day flashback / night)
    ext_names = ('day_wide', 'day_hills', 'day_office', 'day_rohan', 'day_rohan_cu', 'day_bark', 'day_murugan', 'night_jeep', 'jeep_cu', 'storm_wide',
                 'storm_office', 'ext_arrive', 'door_dog', 'arjun_door', 'murugan_door', 'dog_sleep', 'dog_bark_cu', 'dog_cu')
    if name in ext_names or (name in ('arjun_cu', 'meenu_cu') and sec == 'c1'):
        mode = 'day' if name.startswith('day') or name == 'dog_bark_cu' else ('dark' if name in ('storm_office',) else 'night')
        people = []; dmode = 'lie'; dx = None; ra = 0.0; jx = None; jf = 1
        if name in ('day_rohan', 'day_rohan_cu', 'day_bark', 'dog_bark_cu', 'day_murugan'):
            p = prog(bt, 0, 3.0) if name == 'day_rohan' else 1.0
            wk = 0.6 if p < 1 else 0
            people = [('R', lerp(1500, 1180, p), EF, SE, dict(face=-1, walk=wk, expr='smile' if name == 'day_rohan' else 'scared', arm_l='down' if wk else 'up'))]
            if name in ('day_bark', 'day_murugan', 'dog_bark_cu'): people.append(('W', 1350, EF + 4, SE, dict(face=-1, arm_r='point' if name == 'day_murugan' else 'down', expr='smile')))
            dmode = 'bark' if name in ('day_bark', 'dog_bark_cu') else 'stand'; dx = 1010
        if name in ('day_wide', 'day_hills', 'day_office'): dmode = 'stand'
        if name == 'night_jeep':
            jx = lerp(1100, 1700, prog(bt, 0.2, 4.0)); jf = 1
        if name == 'jeep_cu':
            jx = 1180; people = [('B', 1000, EF, SE, dict(face=1, expr='neutral', arm_r='hold', hold_prop='key'))]
        if name in ('storm_wide', 'storm_office'): ra = 0.45
        if name == 'ext_arrive':
            p = prog(bt, 0, 3.5); wk = 0.6 if p < 1 else 0
            people = [('A', lerp(1600, 1150, p), EF, SE, dict(face=-1, walk=wk)), ('M', lerp(1720, 1300, p), EF + 4, SE, dict(face=-1, walk=wk, arm_l='chips', arm_r='eat')),
                      ('G', 560, EF, SE, dict(face=1, expr='sad'))]
            ra = 0.15
        if name in ('door_dog', 'arjun_door', 'murugan_door', 'dog_sleep', 'dog_cu', 'arjun_cu', 'meenu_cu'):
            people = [('A', 1180, EF, SE, dict(face=-1, **(arjun_pose if name != 'arjun_door' else dict(arm_l='hip', arm_r='chin', expr='think')))),
                      ('M', 1340, EF + 4, SE, dict(face=-1, **meenu_pose)), ('W', 560, EF, SE, dict(face=1, expr='neutral'))]
        g = SE
        def d(ctx):
            ext_world(ctx, t, b, mode, people, dmode, dx, ra, jx, jf)
            if name in ('storm_wide', 'storm_office'): flash(ctx, lt_, 0.5)
            if name == 'night_jeep': stamp(ctx, '8:15 PM')
            if name in ('storm_wide', 'storm_office'): stamp(ctx, '8:30 PM')
            if name == 'storm_office': marker(ctx, 760, 460, 1, 'GENERATOR LIGHTS', prog(lt_, 0.5, 0.3))
            if name in ('day_bark', 'dog_bark_cu') and sec == 'intro': stamp(ctx, '2:00 PM')
            if name == 'dog_cu': marker(ctx, KENNEL_X + 140, EF - 140, 1, 'TIGER', prog(lt_, 0.3, 0.3))
        cams = {'day_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'day_hills': [(1450, 420, 1.8)], 'day_office': [(730, 600, 1.4)],
                'day_rohan': [(1150, 760, 1.8)], 'day_rohan_cu': [face_cam('R', 1180, 6.0, floor=EF, s=g)], 'day_bark': [(1100, 780, 2.2)],
                'dog_bark_cu': [(1080, 830, 4.0)], 'day_murugan': [face_cam('W', 1350, 6.0, floor=EF + 4, s=g), (1150, 780, 2.2)],
                'night_jeep': [(1300, 700, 1.4)], 'jeep_cu': [(1100, 780, 2.4)], 'storm_wide': [(960, 540, 1.0)], 'storm_office': [(1100, 560, 1.4)],
                'ext_arrive': [(1000, 700, 1.4)], 'door_dog': [(900, 760, 2.0)], 'dog_cu': [(KENNEL_X + 40, EF - 40, 4.2)],
                'arjun_door': [face_cam('A', 1180, 6.0, floor=EF, s=g)], 'murugan_door': [face_cam('W', 560, 6.0, floor=EF, s=g), (700, 760, 2.4)],
                'dog_sleep': [(KENNEL_X + 30, EF - 30, 3.4)], 'arjun_cu': [face_cam('A', 1180, 6.2, floor=EF, s=g), face_cam('A', 1180, 4.6, floor=EF, s=g)],
                'meenu_cu': [face_cam('M', 1340, 6.2, floor=EF + 4, s=g)]}[name]
        return d, cams
    # ----- gate cabin (8:30-9:00)
    if name in ('gate_tea', 'gate_cu', 'george_gate'):
        def d(ctx):
            gate_world(ctx, t, b, ('G', 'W'), {'G': dict(expr='smile' if name != 'george_gate' else 'neutral', face=1), 'W': dict(face=-1, expr='smile')})
            stamp(ctx, '8:30 - 9:00 PM')
        cams = {'gate_tea': [(940, 560, 1.15), (940, 600, 1.4)], 'gate_cu': [face_cam('W', 1120, 3.0), face_cam('G', 760, 3.0)], 'george_gate': [face_cam('G', 760, 3.0), face_cam('G', 760, 2.3)]}[name]
        return d, cams
    # ----- workers' lines exterior
    if name in ('lines_off', 'lines_visit', 'lines_door', 'fb_lakshmi'):
        def d(ctx):
            if name == 'lines_off':
                lines_world(ctx, t, b, lt_ < 1.0, (), 0.45); flash(ctx, lt_, 1.0); stamp(ctx, '8:30 PM')
                if lt_ > 1.1: marker(ctx, 960, 300, 1, 'POWER CUT', prog(lt_, 1.2, 0.3))
            elif name == 'fb_lakshmi':
                p = prog(bt, 0, 4.0)
                lines_world(ctx, t, b, True, [('L', lerp(300, 820, p), dict(face=1, walk=0.6 if p < 1 else 0, expr='smile'))])
                ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.55, 0.4, 0.2, 0.15); ctx.fill(); stamp(ctx, '6:10 PM')
            else:
                p = prog(bt, 0, 3.0) if name == 'lines_visit' else 1.0; wk = 0.6 if p < 1 else 0
                lines_world(ctx, t, b, True, [('M', lerp(-100, 500, p), dict(face=1, walk=wk, arm_l='chips', arm_r='eat')), ('A', lerp(80, 700, p), dict(face=1, walk=wk)),
                                              ('L', 1280, dict(face=-1, expr='neutral'))])
        cams = {'lines_off': [(960, 540, 1.0)], 'lines_visit': [(800, 640, 1.3)], 'lines_door': [(1000, 600, 1.6)], 'fb_lakshmi': [(700, 640, 1.4)]}[name]
        return d, cams
    if name == 'fb_jasmine':
        def d(ctx):
            lines_world(ctx, t, b, True, [('L', 820, dict(face=-1, expr='smile'))])
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.55, 0.4, 0.2, 0.15); ctx.fill()
            marker(ctx, 960, 330, 1, 'JASMINE IN HER HAIR', prog(lt_, 0.4, 0.3))
        g = geo(LAKSHMI)
        return d, [(820, FLOOR + 30 + g['hc']*0.6 + 30, 3.2)]
    # ----- line house interior
    if name in ('lakshmi_cu', 'lines_tv') or (sec == 'c4' and name in ('meenu_cu', 'arjun_cu')):
        tv_on = name == 'lines_tv'
        def d(ctx):
            house_world(ctx, t, b, tv_on, ('L',) if name == 'lines_tv' else ('L', 'A', 'M'),
                        {'L': dict(expr='smile' if b['spk'] == 'L' else 'scared', face=-1, arm_l='hip' if b['spk'] == 'L' else 'down'), 'A': dict(arjun_pose, face=1), 'M': dict(meenu_pose, face=1)},
                        {'L': 1300} if name == 'lines_tv' else None)
            if name == 'lines_tv': ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.55, 0.4, 0.2, 0.15); ctx.fill(); stamp(ctx, "LAKSHMI'S STORY")
        cams = {'lakshmi_cu': [face_cam('L', 1240, 3.0, floor=FLOOR + 8), (1000, 600, 1.4)], 'lines_tv': [(1000, 600, 1.3)],
                'meenu_cu': [face_cam('M', 280, 3.0, floor=FLOOR + 8)], 'arjun_cu': [face_cam('A', 480, 3.0, floor=FLOOR + 8)]}[name]
        return d, cams
    # ----- town medical shop
    if name == 'town_shop':
        def d(ctx): town_world(ctx, t, b, True); stamp(ctx, "BIJU'S STORY")
        return d, [(960, 560, 1.15), face_cam('B', 980, 2.6, floor=FLOOR - 20)]
    # ----- weighing shed (reveal)
    if name in ('weigh_basket', 'lakshmi_down', 'weigh_group', 'police_away', 'end_three', 'george_happy', 'meenu_end', 'arjun_smile', 'point_wide', 'lakshmi_shock'):
        people = [('A', 380, dict(face=1, arm_l='hip', arm_r='point' if name in ('point_wide', 'weigh_basket') else 'chin', expr='smug' if name == 'point_wide' else 'think')),
                  ('M', 200, dict(face=1, **meenu_pose)), ('G', 1500, dict(face=-1, expr='angry' if name in ('point_wide', 'lakshmi_shock') else 'neutral')),
                  ('L', 1720, dict(face=-1, expr='shock' if name in ('point_wide', 'lakshmi_shock', 'weigh_basket') else 'sad', **({'tilt': 0.15, 'look': (0, 0.9)} if name in ('lakshmi_down', 'weigh_group') else {})))]
        police = False
        if name == 'police_away':
            p = prog(bt, 0.4, 4.0); police = True
            people = [('P', lerp(1300, 1560, p), dict(face=1, walk=0.6 if p < 1 else 0)), ('L', lerp(1100, 1380, p), dict(face=1, expr='sad', arm_l='cuffed', arm_r='cuffed', walk=0.6 if p < 1 else 0, tilt=0.12, look=(0, 0.8))),
                      ('A', 420, dict(face=1, arm_l='hip')), ('M', 230, dict(face=1, arm_l='chips', arm_r='eat', expr='smile')), ('G', 720, dict(face=1, expr='neutral'))]
        if name in ('end_three', 'george_happy', 'meenu_end', 'arjun_smile'):
            people = [('A', 700, dict(face=1, expr='laugh' if name == 'arjun_smile' else 'smile', arm_l='hip')), ('M', 480, dict(face=1, arm_l='chips', arm_r='eat', expr='laugh')),
                      ('G', 1040, dict(face=-1, expr='smile', arm_r='hold', hold_prop='cashwad'))]
        up = 0.0
        if name in ('lakshmi_down', 'weigh_group'): up = 1.0
        def d(ctx):
            weigh_world(ctx, t, b, people, up, police)
            if name == 'end_three' or name == 'meenu_end': dog(ctx, 1350, FLOOR + 30, 0.42, -1, 'stand', t)
        F = FLOOR + 20
        cams = {'weigh_basket': [(960, 640, 1.15), (1100, 800, 1.9)], 'lakshmi_down': [face_cam('L', 1720, 2.6, floor=F), (1300, 640, 1.3)], 'weigh_group': [(960, 600, 1.1)],
                'police_away': [(1200, 640, 1.25)], 'end_three': [(760, 640, 1.35)], 'george_happy': [face_cam('G', 1040, 2.8, floor=F)],
                'meenu_end': [face_cam('M', 480, 3.0, floor=F)], 'arjun_smile': [face_cam('A', 700, 3.0, floor=F)],
                'point_wide': [(960, 600, 1.1), (1300, 620, 1.5)], 'lakshmi_shock': [face_cam('L', 1720, 3.0, floor=F)]}[name]
        return d, cams
    # ----- office: flashback 6 PM, dark 9:15, investigation
    if name in ('fb_count', 'fb_safe'):
        def d(ctx):
            office_world(ctx, t, b, True, ('G', 'L'), {'G': dict(face=1, expr='smile', arm_r='hold', hold_prop='cashwad'), 'L': dict(face=-1, expr='smile', arm_l='notebook', arm_r='write')},
                         {'G': 900, 'L': 640} if name == 'fb_count' else {'G': 1180, 'L': 800}, safe_mode='money' if name == 'fb_safe' else 'closed', clock='wall', flower=False)
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.55, 0.4, 0.2, 0.2); ctx.fill(); stamp(ctx, '6:00 PM')
        cams = {'fb_count': [(800, 620, 1.5), face_cam('G', 900, 2.6)], 'fb_safe': [(1400, 620, 1.6), (1300, 600, 1.2)]}[name]
        return d, cams
    if name in ('dark_enter', 'dark_safe', 'george_shock'):
        def d(ctx):
            gp = lerp(200, 980, prog(bt, 0, 2.5)) if name == 'dark_enter' else 1100
            office_world(ctx, t, b, name != 'dark_enter', ('G',), {'G': dict(face=1, expr='shock', arm_l='up' if name == 'george_shock' else 'down', arm_r='up' if name == 'george_shock' else 'torch', walk=0.6 if name == 'dark_enter' and bt < 2.5 else 0)},
                         {'G': gp}, safe_mode='open', clock='floor', flower=True)
            if name == 'dark_enter': glow(ctx, 1400, 640, 260, (1, 0.95, 0.75), 0.45)
            stamp(ctx, '9:15 PM')
        cams = {'dark_enter': [(900, 600, 1.2)], 'dark_safe': [(SAFE[0] + SAFE[2]/2, SAFE[1] + SAFE[3]/2, 2.0)], 'george_shock': [face_cam('G', 1100, 3.0), face_cam('G', 1100, 2.3)]}[name]
        return d, cams
    off_names = ('office_arrive', 'meenu_cu', 'office_two', 'george_cu', 'safe_cu', 'arjun_cu', 'arjun_note', 'arjun_stroke', 'office_wide',
                 'office_clock', 'clock_floor', 'meenu_mirror', 'mirror_cu', 'safe_flower', 'biju_give', 'bill_hand')
    if name in off_names:
        who = ('G', 'A', 'M'); pos = {}; po = {'A': dict(arjun_pose), 'M': dict(meenu_pose), 'G': dict(expr='sad' if b['spk'] == 'G' and sec == 'intro' else 'neutral', arm_l='down')}
        if name == 'arjun_stroke': po['A'] = dict(arm_l='hip', arm_r='chin', expr='think')
        if name == 'office_arrive':
            p = prog(bt, 0.2, 2.5); pos = {'A': lerp(200, 860, p), 'M': lerp(40, 640, p)}
            po['A'] = dict(walk=0.6 if p < 1 else 0, face=1); po['M'] = dict(walk=0.6 if p < 1 else 0, face=1, arm_l='chips', arm_r='eat')
        if sec == 'c2' or name in ('office_clock', 'clock_floor', 'meenu_mirror', 'mirror_cu', 'safe_flower'):
            pos = {'A': 1000, 'M': 640, 'G': 1700}; po['A'] = dict(arm_l='hip', arm_r='point', expr='think', face=1)
            po['M'] = dict(meenu_pose, face=-1)
        if sec == 'c3' or name in ('biju_give', 'bill_hand'):
            who = ('A', 'M', 'B'); pos = {'A': 860, 'M': 640, 'B': 1120}
            po['B'] = dict(face=-1, arm_r='give', give_prop='bill', expr='neutral'); po['A'] = dict(face=1, arm_l='hip', arm_r='chin', expr='think')
        def d(ctx):
            office_world(ctx, t, b, True, who, po, pos, safe_mode='open', clock='floor', flower=True)
            if name == 'safe_cu': marker(ctx, SAFE[0] + SAFE[2] + 10, SAFE[1] + 40, 1, 'NOT BROKEN', prog(lt_, 0.4, 0.3), side=-1)
            if name == 'clock_floor': marker(ctx, 1255, FLOOR - 70, 1, 'FALLEN CLOCK', prog(lt_, 0.4, 0.3))
            if name == 'safe_flower': marker(ctx, SAFE[0] + 40, FLOOR - 60, 1, 'A WHITE FLOWER', prog(lt_, 0.5, 0.3))
        a_x = pos.get('A', 860); m_x = pos.get('M', 640); g_x = pos.get('G', 1180); b_x = pos.get('B', 1120)
        cams = {'office_arrive': [(700, 620, 1.3)], 'meenu_cu': [face_cam('M', m_x, 3.0), face_cam('M', m_x, 2.3)], 'office_two': [(760, 620, 1.5)],
                'george_cu': [face_cam('G', g_x, 3.0), face_cam('G', g_x, 2.3)], 'safe_cu': [(SAFE[0] + SAFE[2]/2, SAFE[1] + SAFE[3]/2, 1.9)],
                'arjun_cu': [face_cam('A', a_x, 3.0), face_cam('A', a_x, 2.3)], 'arjun_note': [face_cam('A', a_x, 2.2)], 'arjun_stroke': [face_cam('A', a_x, 3.1)],
                'office_wide': [(960, 560, 1.0), (1000, 600, 1.25)], 'office_clock': [(1100, 700, 1.5)], 'clock_floor': [(1255, FLOOR - 10, 4.5)],
                'meenu_mirror': [(560, 600, 1.6)], 'mirror_cu': [(MIRROR[0] + MIRROR[2]/2, MIRROR[1] + MIRROR[3]*0.6, 3.0)],
                'safe_flower': [(SAFE[0] + 60, FLOOR - 40, 3.6), (SAFE[0] + 150, 760, 1.8)], 'biju_give': [(900, 620, 1.5)], 'bill_hand': [(1000, 700, 2.6)]}[name]
        return d, cams
    # ----- line-up
    if name.startswith('lineup') or name.startswith('sus_') or name in ('replay_three', 'who_card'):
        po = {}; foc = b.get('focus'); dim = ()
        if foc == 'W': po['W'] = dict(expr='neutral', arm_r='hold', hold_prop='torch')
        if foc == 'L': po['L'] = dict(expr='smile', arm_l='hip')
        if foc == 'B': po['B'] = dict(expr='neutral', arm_r='hold', hold_prop='bag')
        if foc == 'R': po['R'] = dict(expr='smile', arm_r='hold', hold_prop='phone')
        def d(ctx):
            lineup_world(ctx, t, b, focus=foc if name.startswith('sus_') else None, poses=po, dim=dim)
            if name == 'replay_three':
                for i, k in enumerate(('W', 'L', 'B', 'R')): text(ctx, '?', LX[k], 200 + 10*math.sin(t*3 + i), 100, '#ffd23f', alpha=prog(bt, 0.3 + i*0.3, 0.3))
            if name == 'who_card':
                for k in LX: text(ctx, '?', LX[k], 220 + 10*math.sin(t*3 + LX[k]), 110, '#ffd23f')
        cams = {'lineup_wide': [(960, 560, 1.0)], 'lineup_pan': [(500, 600, 1.6), (1400, 600, 1.6)],
                'sus_w': [lineup_head_cam('W', 2.4), lineup_head_cam('W', 1.6)], 'sus_l': [lineup_head_cam('L', 2.4), lineup_head_cam('L', 1.6)],
                'sus_b': [lineup_head_cam('B', 2.4), lineup_head_cam('B', 1.6)], 'sus_r': [lineup_head_cam('R', 2.4), lineup_head_cam('R', 1.6)],
                'replay_three': [(960, 560, 1.0)], 'who_card': [(960, 560, 1.0)]}[name]
        return d, cams
    cards = {
        'title': lambda ctx: title_card(ctx, t, lt_), 'pay_card': lambda ctx: pay_card(ctx, t, lt_),
        'four_reveal': lambda ctx: four_card(ctx, t, lt_, b, True),
        'q_dog': lambda ctx: dog_card(ctx, t, lt_, 'q'), 'dog_explain': lambda ctx: dog_card(ctx, t, lt_, 'explain'),
        'dog_known': lambda ctx: dog_card(ctx, t, lt_, 'known'), 'out_rohan': lambda ctx: dog_card(ctx, t, lt_, 'out'),
        'q_clock': lambda ctx: clock_q_card(ctx, t, lt_), 'clock_flip': lambda ctx: clock_flip_card(ctx, t, lt_), 'clock_math': lambda ctx: clock_math_card(ctx, t, lt_),
        'flower_cu': lambda ctx: flower_card(ctx, t, lt_),
        'bill_cu': lambda ctx: bill_card(ctx, t, lt_, 'cu'), 'q_bill': lambda ctx: bill_card(ctx, t, lt_, 'cu'), 'bill_explain': lambda ctx: bill_card(ctx, t, lt_, 'explain'),
        'map_card': lambda ctx: map_card(ctx, t, lt_, 'show'), 'map_explain': lambda ctx: map_card(ctx, t, lt_, 'explain'), 'out_card': lambda ctx: out_card(ctx, t, lt_),
        'tv_cu': lambda ctx: tv_card(ctx, t, lt_, 'on'), 'q_tv': lambda ctx: tv_card(ctx, t, lt_, 'q'), 'tv_explain': lambda ctx: tv_card(ctx, t, lt_, 'timeline'),
        'tv_off_cu': lambda ctx: tv_card(ctx, t, lt_, 'off'),
        'recap': lambda ctx: recap_card(ctx, t, lt_, b), 'recap_1': lambda ctx: recap_card(ctx, t, lt_, b, 0), 'recap_2': lambda ctx: recap_card(ctx, t, lt_, b, 1),
        'recap_3': lambda ctx: recap_card(ctx, t, lt_, b, 2), 'basket_reveal': lambda ctx: basket_card(ctx, t, lt_), 'end_card': lambda ctx: end_card(ctx, t, lt_),
    }
    return cards[name], None
