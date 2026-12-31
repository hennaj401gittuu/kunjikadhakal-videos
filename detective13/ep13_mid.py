import mltext
# ================================================================== episode 13 cast / props / worlds / cards
def ftext(ctx, s, x, y, size, col='#ffffff', maxw=1700, alpha=1.0, stroke=None, sw=None):
    while size > 14 and text_w(ctx, s, size) > maxw: size *= 0.93
    return text(ctx, s, x, y, size, col, alpha=alpha, stroke=stroke, sw=sw)

XAVIER = dict(name='XAVIER', h=0.93, sex='m', skin='#b98058', hair='#e2e0da', hairstyle='receding', stache='thick_grey', beard=None,
              top='work', top_col='#f2efe6', shirt='#f2efe6', bottom='mundu', bot_col='#faf6ea', border='#d8a83a', shoe='chappal_blue',
              hat=None, glasses='round', build=1.05)
BENNET = dict(name='BENNET', h=0.96, sex='m', skin='#c48c62', hair='#1a1410', hairstyle='short', stache='light', beard=None,
              top='work', top_col='#4a6a9a', shirt='#4a6a9a', bottom='trousers', bot_col='#2a2c36', shoe='leather_black',
              hat=None, glasses='round', build=1.0)
SHERIN = dict(name='SHERIN', h=0.86, sex='f', skin='#c88c5e', hair='#120e0c', hairstyle='bun', stache=None, beard=None,
              top='kurta', top_col='#8a2a7a', shirt='#ffffff', bottom='churidar', bot_col='#f0dcea', shoe='flat_sandal',
              hat=None, glasses=None, build=0.9, dupatta='#ffd23f')
JOSE13 = dict(name='JOSE', h=0.93, sex='m', skin='#9a6440', hair='#15110e', hairstyle='short', stache='light', beard=None,
              top='work', top_col='#2a8a6a', shirt='#2a8a6a', bottom='mundu', bot_col='#f4f1e8', border='#2a8a6a', shoe='chappal_blue',
              hat=None, glasses=None, build=0.98)
NIZAR = dict(name='NIZAR', h=0.97, sex='m', skin='#b07a50', hair='#15110e', hairstyle='curly', stache='light', beard='short',
             top='work', top_col='#6a6e7a', shirt='#6a6e7a', bottom='trousers', bot_col='#3a3a44', shoe='barefoot',
             hat=None, glasses=None, build=1.02)
ANTONY = dict(name='ANTONY', h=0.92, sex='m', skin='#7e4e2e', hair='#8a8580', hairstyle='receding', stache='thick_grey', beard=None,
              top='work', top_col='#c8502e', shirt='#c8502e', bottom='mundu', bot_col='#2a5a8a', border='#1a3a5a', shoe='barefoot',
              hat=None, glasses=None, build=1.05)
KIDA = dict(name='KID', h=0.55, sex='f', skin='#d09a6a', hair='#120e0c', hairstyle='side_ponytail', stache=None, beard=None,
            top='kurta', top_col='#ffd23f', shirt='#ffffff', bottom='churidar', bot_col='#fff2c0', shoe='flat_tan', hat=None, glasses=None, build=0.85, dupatta='#ffffff')
KIDB = dict(name='KID', h=0.55, sex='m', skin='#b07a50', hair='#15110e', hairstyle='short', stache=None, beard=None,
            top='work', top_col='#5ad0ff', shirt='#5ad0ff', bottom='trousers', bot_col='#2a4a8a', shoe='flat_tan', hat=None, glasses=None, build=0.85)
SPEC.update({'A': ARJUN, 'M': MEENU, 'X': XAVIER, 'B': BENNET, 'S': SHERIN, 'J': JOSE13, 'Z': NIZAR, 'F': ANTONY, 'P': POLICE, 'K1': KIDA, 'K2': KIDB, 'K3': KIDA, 'K4': KIDB})
SI = 0.62; F = FLOOR + 14

# ------------------------------------------------------------------ props
def sparkles(ctx, x, y, w, h, t, n=24, seed=1, s=1.0, a=1.0):
    rnd = random.Random(seed)
    for k in range(n):
        px, py = x + rnd.uniform(0, w), y + rnd.uniform(0, h); ph = rnd.uniform(0, 6.28); sp = rnd.uniform(3, 7)
        q = (0.5 + 0.5*math.sin(t*sp + ph))**3*a
        if q < 0.05: continue
        r = rnd.uniform(3, 7)*s*(0.6 + 0.6*q)
        ctx.move_to(px - r*2, py); ctx.line_to(px + r*2, py); ctx.move_to(px, py - r*2); ctx.line_to(px, py + r*2)
        ctx.set_source_rgba(0.95, 0.97, 1, q); ctx.set_line_width(max(1, r*0.4)); ctx.stroke()
        ctx.arc(px, py, r*0.5, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, q); ctx.fill()

NOTE500 = '#9aa48e'
def bundle(ctx, x, y, s=1.0, paper=False, ang=0.0, glit=0.0, t=0.0):
    """bundle of Rs 500 notes (or folded notice paper) centred at (x, y), size ~ 170x80 at s=1"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    for k in range(4):
        rrect(ctx, -85 + k*1.5, -40 - k*5, 170, 80, 5)
        ctx.set_source(lin(ctx, 0, -40, 0, 40, [(0, '#fbfbf6' if paper else lt(NOTE500, 0.15)), (1, '#d8d6cc' if paper else dk(NOTE500, 0.15))])); ctx.fill_preserve(); outline(ctx, 1.5, 0.45)
    if paper:
        for j in range(5): ctx.rectangle(-70, -48 + j*12, 120 - (j % 2)*40, 4); ctx.set_source_rgba(0.2, 0.2, 0.3, 0.35); ctx.fill()
    else:
        ctx.arc(-46, -15, 18, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
        text(ctx, '500', 34, -2, 30, '#3a4434')
    ctx.rectangle(-12, -62, 24, 82); ctx.set_source_rgba(*hexc('#e8d8a8' if paper else '#f4ead0')); ctx.fill_preserve(); outline(ctx, 1, 0.4)
    if glit > 0: sparkles(ctx, -85, -60, 170, 100, t, 10, int(x + y), 0.8, glit)
    ctx.restore()

def cashbox(ctx, x, y, s=1.0, lid=0.0, content='money', glit=0.0, t=0.0, dial_glit=0.0):
    """steel cash box; (x, y) = bottom centre; 4 number dials on the front (3 1 1 2)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    w, h = 300, 150
    ellipse(ctx, 0, 6, 180, 18); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    if lid > 0:      # open: lid upright behind, interior visible
        ctx.move_to(-w/2, -h); ctx.line_to(w/2, -h); ctx.line_to(w/2 - 20, -h - 120*lid); ctx.line_to(-w/2 + 20, -h - 120*lid); ctx.close_path()
        ctx.set_source(lin(ctx, 0, -h - 120, 0, -h, [(0, '#5a6a7a'), (1, '#2a3440')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.6)
        ctx.move_to(-w/2, -h); ctx.line_to(w/2, -h); ctx.line_to(w/2 - 16, -h + 34); ctx.line_to(-w/2 + 16, -h + 34); ctx.close_path(); ctx.set_source_rgba(*hexc('#141a22')); ctx.fill()
        if content in ('money', 'paper'):
            for k, (bx, by) in enumerate(((-80, -h + 6), (10, -h + 2), (95, -h + 8), (-40, -h - 18), (55, -h - 20))):
                bundle(ctx, bx, by, 0.5, content == 'paper', (k - 2)*0.04, glit, t)
    rrect(ctx, -w/2, -h, w, h, 10); ctx.set_source(lin(ctx, -w/2, 0, w/2, 0, [(0, '#7a8a9a'), (0.35, '#c8d4de'), (0.6, '#8a9aaa'), (1, '#4a5662')])); ctx.fill_preserve(); outline(ctx, 3, 0.7)
    if lid <= 0:
        rrect(ctx, -w/2 - 4, -h - 8, w + 8, 22, 8); ctx.set_source(lin(ctx, 0, -h - 8, 0, -h + 14, [(0, '#d8e2ea'), (1, '#6a7a8a')])); ctx.fill_preserve(); outline(ctx, 2, 0.6)
        ctx.arc(0, -h - 14, 30, math.pi, 2*math.pi); ctx.set_source_rgba(*hexc('#3a4450')); ctx.set_line_width(9); ctx.stroke()
    # dial plate with 4 wheels
    rrect(ctx, -86, -h + 40, 172, 64, 8); ctx.set_source_rgba(*hexc('#1e242c')); ctx.fill()
    for k, dgt in enumerate('3112'):
        dx = -64 + k*42; rrect(ctx, dx - 16, -h + 46, 32, 52, 5); ctx.set_source(lin(ctx, 0, -h + 46, 0, -h + 98, [(0, '#6a6e74'), (0.5, '#f4f4f0'), (1, '#6a6e74')])); ctx.fill()
        text(ctx, dgt, dx, -h + 83, 30, '#1a1a1a')
    if dial_glit > 0: sparkles(ctx, -86, -h + 40, 172, 64, t, 14, 7, 0.6, dial_glit)
    ctx.restore()

def desk(ctx, x=960, top=DESK[1]):
    ctx.rectangle(x - 380, top, 760, 26); ctx.set_source(lin(ctx, 0, top, 0, top + 26, [(0, '#a8784a'), (1, '#6a4422')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.6)
    ctx.rectangle(x - 360, top + 26, 720, F - top - 20); ctx.set_source(lin(ctx, 0, top + 26, 0, F, [(0, '#7a4a26'), (1, '#4a2a12')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.6)
    for k in (-1, 1): rrect(ctx, x + k*200 - 120, top + 60, 240, 90, 6); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill(); ctx.arc(x + k*200, top + 105, 8, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d8a83a')); ctx.fill()

def notice(ctx, x, y, s=1.0, ang=0.0, hi=0.0):
    """the programme-change notice printed at 10 PM"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    rrect(ctx, -300, -400, 600, 800, 6); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    rrect(ctx, -310, -410, 600, 800, 6); ctx.set_source(lin(ctx, 0, -410, 0, 390, [(0, '#ffffff'), (1, '#e8e6de')])); ctx.fill_preserve(); outline(ctx, 2, 0.4)
    ctx.rectangle(-310, -410, 600, 110); ctx.set_source_rgba(*hexc('#c8302a')); ctx.fill()
    mltext.draw(ctx, 'അറിയിപ്പ്', -10, -355, 64, color=(1, 1, 1), stroke=None, max_w=540, max_lines=1)
    for k, (s_, c) in enumerate((('ഉയർന്ന വേലിയേറ്റം കാരണം', '#1a1a2a'), ('ബീച്ചിലെ ഫാൻസി ഡ്രസ്', '#1a1a2a'), ('രാത്രി 11:30-ന്', '#c8302a'), ('സ്റ്റേജിൽ നടക്കും', '#1a1a2a'))):
        mltext.draw(ctx, s_, -10, -210 + k*95, 46, color=hexc(c)[:3], stroke=None, max_w=540, max_lines=1)
    ctx.rectangle(-270, 230, 520, 3); ctx.set_source_rgba(0.3, 0.3, 0.35, 0.5); ctx.fill()
    if hi > 0:
        rrect(ctx, -290, 255, 560, 100, 14); ctx.set_source_rgba(*hexc('#ffd23f', 0.55*hi)); ctx.fill()
    mltext.draw(ctx, 'അച്ചടിച്ചത്: 31-12, രാത്രി 10:00', -10, 305, 36, color=hexc('#3a3a4a')[:3], stroke=None, max_w=540, max_lines=1)
    ctx.restore()

def palm_hand(ctx, x, y, s, skin, mark=None, t=0.0):
    """open palm facing the viewer; mark: 'paint' silver smear, 'glitter', 'ink' blue stamp ink"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-60, 110, 120, 140); ctx.set_source_rgba(*hexc(dk(skin, 0.1))); ctx.fill()
    rrect(ctx, -90, -70, 180, 200, 70); ctx.set_source(lin(ctx, -90, 0, 90, 0, [(0, dk(skin, 0.15)), (0.5, lt(skin, 0.1)), (1, dk(skin, 0.2))])); ctx.fill_preserve(); outline(ctx, 2.5, 0.5)
    for k, (fx, L) in enumerate(((-66, 120), (-22, 150), (22, 160), (64, 130))):
        rrect(ctx, fx - 19, -70 - L, 38, L + 30, 19); ctx.set_source(lin(ctx, fx - 19, 0, fx + 19, 0, [(0, dk(skin, 0.12)), (0.5, lt(skin, 0.12)), (1, dk(skin, 0.18))])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    ctx.save(); ctx.translate(-92, 30); ctx.rotate(-0.7); rrect(ctx, -20, -110, 40, 130, 20); ctx.set_source_rgba(*hexc(skin)); ctx.fill_preserve(); outline(ctx, 2, 0.5); ctx.restore()
    if mark == 'paint':
        for (px, py, r) in ((-30, -10, 40), (20, 30, 50), (-20, -160, 20), (22, -170, 22), (60, -40, 26)):
            ctx.arc(px, py, r, 0, 2*math.pi); ctx.set_source(lin(ctx, px - r, py - r, px + r, py + r, [(0, '#f4f6fa'), (0.5, '#a8b0bc'), (1, '#e8ecf2')])); ctx.fill()
        sparkles(ctx, -80, -220, 160, 320, t, 12, 3, 1.0)
    if mark == 'glitter': sparkles(ctx, -90, -230, 180, 330, t, 34, 4, 1.0)
    if mark == 'ink':
        for (px, py, r) in ((-40, -150, 14), (0, -180, 16), (40, -170, 13), (10, 40, 30)):
            ellipse(ctx, px, py, r, r*0.7); ctx.set_source_rgba(0.15, 0.25, 0.75, 0.7); ctx.fill()
    ctx.restore()

def pappanji(ctx, x, base, s, t, burn=0.0, silver=1.0):
    """the giant Pappanji effigy (old man in a red coat, top hat, round glasses, white moustache); burn 0..1"""
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    rrect(ctx, -200, -40, 400, 40, 6); ctx.set_source(lin(ctx, 0, -40, 0, 0, [(0, '#7a5a3a'), (1, '#4a3420')])); ctx.fill_preserve(); outline(ctx, 2, 0.6)
    for sd in (-1, 1):
        ctx.move_to(sd*30, -40); ctx.line_to(sd*110, -40); ctx.line_to(sd*100, -330); ctx.line_to(sd*20, -330); ctx.close_path()
        ctx.set_source(lin(ctx, sd*20, 0, sd*110, 0, [(0, '#2a2a3a'), (1, '#14141e')])); ctx.fill_preserve(); outline(ctx, 2, 0.6)
        ellipse(ctx, sd*80, -44, 70, 26); ctx.set_source_rgba(*hexc('#1a1010')); ctx.fill()
    # coat
    ctx.move_to(-200, -300); ctx.curve_to(-190, -480, -170, -600, -150, -640); ctx.line_to(150, -640); ctx.curve_to(170, -600, 190, -480, 200, -300); ctx.close_path()
    ctx.set_source(lin(ctx, -200, 0, 200, 0, [(0, '#8a1a14'), (0.45, '#e8402a'), (1, '#7a1410')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
    for k in range(4):
        ctx.arc(0, -580 + k*70, 12, 0, 2*math.pi); ctx.set_source(lin(ctx, -12, 0, 12, 0, [(0, '#f4f6fa'), (1, '#8a90a0')])); ctx.fill()
    ctx.move_to(-200, -300); ctx.line_to(200, -300); ctx.set_source_rgba(*hexc('#f2cf6a')); ctx.set_line_width(14); ctx.stroke()
    ctx.move_to(0, -640); ctx.line_to(0, -300); ctx.set_source_rgba(*hexc('#f2cf6a')); ctx.set_line_width(8); ctx.stroke()
    for sd in (-1, 1):
        ctx.move_to(sd*150, -630); ctx.curve_to(sd*230, -560, sd*250, -460, sd*240, -380); ctx.set_source_rgba(*hexc('#4a0a08')); ctx.set_line_width(80); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        ctx.move_to(sd*150, -630); ctx.curve_to(sd*230, -560, sd*250, -460, sd*240, -380); ctx.set_source_rgba(*hexc('#d8382a')); ctx.set_line_width(66); ctx.stroke()
        ctx.move_to(sd*215, -420); ctx.line_to(sd*265, -405); ctx.set_source_rgba(*hexc('#f2cf6a')); ctx.set_line_width(14); ctx.stroke()
        ctx.arc(sd*240, -360, 40, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f4f2ea')); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    # head
    skin = mix('#f0c8a0', '#c8d0dc', 0.55*silver)
    ctx.rectangle(-40, -690, 80, 60); ctx.set_source_rgba(*hexc(skin)); ctx.fill()
    ellipse(ctx, 0, -790, 135, 150); ctx.set_source(rad(-40, -830, 10, 170, [(0, hexc(lt(skin, 0.2))), (1, hexc(dk(skin, 0.2)))])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
    for sd in (-1, 1): ellipse(ctx, sd*132, -790, 22, 36); ctx.set_source_rgba(*hexc(dk(skin, 0.1))); ctx.fill()
    ctx.move_to(-130, -700); ctx.curve_to(-100, -620, 100, -620, 130, -700); ctx.curve_to(80, -660, -80, -660, -130, -700); ctx.set_source_rgba(*hexc('#f4f4f0')); ctx.fill()   # beard line
    for sd in (-1, 1):
        ctx.move_to(0, -742); ctx.curve_to(sd*40, -760, sd*100, -750, sd*130, -715); ctx.curve_to(sd*90, -725, sd*40, -720, 0, -728); ctx.close_path(); ctx.set_source_rgba(*hexc('#fbfbf6')); ctx.fill_preserve(); outline(ctx, 1.5, 0.4)
        ctx.arc(sd*48, -810, 34, 0, 2*math.pi); ctx.set_source_rgba(0.1, 0.1, 0.12, 1); ctx.set_line_width(8); ctx.stroke()
        ellipse(ctx, sd*48, -810, 12, 15); ctx.set_source_rgba(*hexc('#1a1a1a')); ctx.fill()
        ctx.arc(sd*44, -816, 4, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        ctx.move_to(sd*20, -860); ctx.curve_to(sd*40, -872, sd*70, -872, sd*84, -858); ctx.set_source_rgba(*hexc('#f4f4f0')); ctx.set_line_width(10); ctx.stroke()
    ctx.move_to(-14, -810); ctx.line_to(14, -810); ctx.set_source_rgba(0.1, 0.1, 0.12, 1); ctx.set_line_width(6); ctx.stroke()
    ctx.arc(0, -770, 22, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e0504a')); ctx.fill()
    ctx.arc(0, -705, 30, 0.2, math.pi - 0.2); ctx.set_source_rgba(*hexc('#6a1a1a')); ctx.set_line_width(6); ctx.stroke()
    # top hat
    ellipse(ctx, 0, -925, 190, 34); ctx.set_source(lin(ctx, -190, 0, 190, 0, [(0, '#0a0a10'), (0.5, '#3a3a4a'), (1, '#0a0a10')])); ctx.fill()
    ctx.rectangle(-110, -1100, 220, 175); ctx.set_source(lin(ctx, -110, 0, 110, 0, [(0, '#0a0a10'), (0.45, '#3a3a4a'), (1, '#0a0a10')])); ctx.fill()
    ctx.rectangle(-110, -965, 220, 34); ctx.set_source_rgba(*hexc('#c8302a')); ctx.fill()
    ellipse(ctx, 0, -1100, 110, 22); ctx.set_source_rgba(*hexc('#2a2a36')); ctx.fill()
    if silver > 0: sparkles(ctx, -120, -930, 240, 300, t, 16, 9, 1.6, 0.8*silver)
    if burn > 0:
        ctx.rectangle(-260, -1150, 520, 1150); ctx.set_source_rgba(0.05, 0.02, 0.0, 0.55*burn); ctx.fill()
        top = -1200*burn
        rnd = random.Random(int(t*12))
        for k in range(26):
            fx = rnd.uniform(-240, 240); fh = rnd.uniform(140, 380)*(0.6 + burn)
            fy = max(top, rnd.uniform(top, -20))
            ctx.move_to(fx - 40, fy + 60); ctx.curve_to(fx - 50, fy - fh*0.4, fx - 10, fy - fh*0.7, fx + rnd.uniform(-20, 20), fy - fh); ctx.curve_to(fx + 10, fy - fh*0.7, fx + 50, fy - fh*0.4, fx + 40, fy + 60); ctx.close_path()
            ctx.set_source(lin(ctx, 0, fy + 60, 0, fy - fh, [(0, (1, 0.55, 0.1, 0.9)), (0.6, (1, 0.8, 0.25, 0.8)), (1, (1, 0.95, 0.6, 0))])); ctx.fill()
        glow(ctx, 0, top*0.5, 700, (1, 0.6, 0.2), 0.6*burn)
        for k in range(40):
            px = rnd.uniform(-400, 400); py = top - rnd.uniform(0, 500); ctx.arc(px, py, rnd.uniform(2, 5), 0, 2*math.pi); ctx.set_source_rgba(1, 0.8, 0.3, rnd.uniform(0.4, 1)); ctx.fill()
    ctx.restore()

def scaffold(ctx, x, base, s, h=1120):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for px in (0, 120):
        ctx.move_to(px, 0); ctx.line_to(px, -h); ctx.set_source_rgba(*hexc('#c8a050')); ctx.set_line_width(14); ctx.stroke()
    for k in range(1, int(h/110) + 1):
        ctx.move_to(-10, -k*110); ctx.line_to(130, -k*110); ctx.set_source_rgba(*hexc('#a8803a')); ctx.set_line_width(10); ctx.stroke()
        ctx.move_to(0, -k*110 + 110); ctx.line_to(120, -k*110); ctx.set_source_rgba(0.6, 0.45, 0.2, 0.6); ctx.set_line_width(5); ctx.stroke()
    rrect(ctx, -30, -h - 10, 180, 22, 4); ctx.set_source_rgba(*hexc('#8a6030')); ctx.fill_preserve(); outline(ctx, 2, 0.6)
    ctx.restore()

def fireworks(ctx, t, t0, n=7, seed=3, region=(100, 60, 1720, 520)):
    rnd = random.Random(seed)
    x0, y0, w, h = region
    for k in range(n):
        st = t0 + k*0.55 + rnd.uniform(0, 0.2); age = t - st
        if age < 0 or age > 2.2: continue
        cx, cy = x0 + rnd.uniform(0, w), y0 + rnd.uniform(0, h); col = hexc(rnd.choice(('#ff5a5a', '#ffd23f', '#5ad0ff', '#7aff8a', '#ff8af0', '#ffffff')))
        R = 60 + 220*(1 - math.exp(-age*3)); a = max(0, 1 - age/2.2)
        if age < 0.15: glow(ctx, cx, cy, 160, col[:3], 0.8)
        for j in range(28):
            an = j*2*math.pi/28; px, py = cx + math.cos(an)*R, cy + math.sin(an)*R + age*age*30
            ctx.move_to(cx + math.cos(an)*R*0.7, cy + math.sin(an)*R*0.7 + age*age*20); ctx.line_to(px, py)
            ctx.set_source_rgba(col[0], col[1], col[2], a); ctx.set_line_width(3.5); ctx.stroke()
            ctx.arc(px, py, 3.5, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()

def trunk(ctx, x, y, s=1.0, open_=0.0, money=0.0, t=0.0):
    """children's costume trunk; (x, y) = bottom centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    w, h = 420, 220
    ellipse(ctx, 0, 6, 240, 22); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    if open_ > 0:
        ctx.move_to(-w/2, -h); ctx.line_to(w/2, -h); ctx.line_to(w/2 - 10, -h - 170*open_); ctx.line_to(-w/2 + 10, -h - 170*open_); ctx.close_path()
        ctx.set_source(lin(ctx, 0, -h - 170, 0, -h, [(0, '#5a2a6a'), (1, '#3a1a4a')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.6)
        ctx.rectangle(-w/2 + 12, -h, w - 24, 40); ctx.set_source_rgba(*hexc('#1a0c20')); ctx.fill()
        if money > 0:
            for k in range(6): bundle(ctx, -150 + k*60, -h + 8 - (k % 2)*16, 0.45, False, (k - 2.5)*0.08, 1.0, t)
        for k in range(3):        # silver star costumes pushed aside
            sx = -170 + k*170 + (k - 1)*money*60
            ctx.save(); ctx.translate(sx, -h - 6 - money*20*(k != 1)); star(ctx, 0, 0, 46, '#d8dce6'); ctx.restore()
        if money > 0: sparkles(ctx, -w/2, -h - 60, w, 80, t, 20, 2, 1.0, money)
    rrect(ctx, -w/2, -h, w, h, 14); ctx.set_source(lin(ctx, 0, -h, 0, 0, [(0, '#8a3a9a'), (1, '#4a1a5a')])); ctx.fill_preserve(); outline(ctx, 3, 0.7)
    for k in (-1, 1): ctx.rectangle(k*130 - 12, -h, 24, h); ctx.set_source(lin(ctx, 0, -h, 0, 0, [(0, '#f2cf6a'), (1, '#8a6a1a')])); ctx.fill()
    for k in range(5): star(ctx, -170 + k*85, -h*0.5, 18, '#ffd23f')
    if open_ <= 0: rrect(ctx, -30, -h - 8, 60, 30, 8); ctx.set_source_rgba(*hexc('#f2cf6a')); ctx.fill_preserve(); outline(ctx, 2, 0.6)
    ctx.restore()

def star(ctx, x, y, r, col):
    ctx.move_to(x, y - r)
    for k in range(1, 10):
        a = -math.pi/2 + k*math.pi/5; rr = r if k % 2 == 0 else r*0.45
        ctx.line_to(x + math.cos(a)*rr, y + math.sin(a)*rr)
    ctx.close_path(); ctx.set_source(lin(ctx, x - r, y - r, x + r, y + r, [(0, lt(col, 0.3)), (0.5, col), (1, dk(col, 0.25))])); ctx.fill_preserve(); outline(ctx, 1.5, 0.5)

def tide(ctx, t, high=True):
    """beach13 overlay: high tide = waves slamming the sea wall; low = wide wet sand strip"""
    if not high:
        ctx.rectangle(0, 600, W, WALL_Y - 600); ctx.set_source(lin(ctx, 0, 600, 0, WALL_Y, [(0, '#b89a6a'), (1, '#d8bc8a')])); ctx.fill()
        for k in range(3):
            yy = 600 + 8*math.sin(t*1.2 + k); ctx.move_to(0, yy + k*6)
            for xx in range(0, W + 40, 40): ctx.line_to(xx, yy + k*6 + 5*math.sin(xx/90 + t*2 + k))
            ctx.set_source_rgba(1, 1, 1, 0.5 - k*0.12); ctx.set_line_width(4); ctx.stroke()
        rnd = random.Random(2)
        for k in range(50): ctx.arc(rnd.uniform(0, W), rnd.uniform(620, WALL_Y), rnd.uniform(1, 3), 0, 2*math.pi); ctx.set_source_rgba(0.4, 0.3, 0.2, 0.3); ctx.fill()
        return
    ph = (t % 3.2)/3.2; surge = math.sin(ph*math.pi)**2
    ctx.move_to(0, WALL_Y - 40 - 30*surge)
    for xx in range(0, W + 30, 30): ctx.line_to(xx, WALL_Y - 40 - 30*surge + 10*math.sin(xx/70 + t*3))
    ctx.line_to(W, WALL_Y + 4); ctx.line_to(0, WALL_Y + 4); ctx.close_path(); ctx.set_source(lin(ctx, 0, WALL_Y - 80, 0, WALL_Y, [(0, '#2a4a8a'), (1, '#4a7ab0')])); ctx.fill()
    rnd = random.Random(int(t*10) % 7)
    for k in range(70):
        px = rnd.uniform(0, W); r = rnd.uniform(3, 9)*(0.4 + surge)
        ctx.arc(px, WALL_Y - 30 - rnd.uniform(0, 140)*surge, r, 0, 2*math.pi); ctx.set_source_rgba(0.9, 0.95, 1, rnd.uniform(0.15, 0.45)*(0.3 + surge)); ctx.fill()
    for k in range(3):
        ctx.move_to(0, WALL_Y - 12 - k*16 - 20*surge)
        for xx in range(0, W + 30, 30): ctx.line_to(xx, WALL_Y - 12 - k*16 - 20*surge + 6*math.sin(xx/55 + t*4 + k))
        ctx.set_source_rgba(1, 1, 1, 0.55 - k*0.15); ctx.set_line_width(5 - k); ctx.stroke()
    ctx.rectangle(0, WALL_Y - 6, W, 14); ctx.set_source_rgba(1, 1, 1, 0.5 + 0.4*surge); ctx.fill()

_orig_prop = chars.draw_prop
def my_prop(ctx, prop, x, y, hh, f, side, t):
    if prop == 'teaglass':
        ctx.move_to(x - hh*0.1, y - hh*0.3); ctx.line_to(x + hh*0.1, y - hh*0.3); ctx.line_to(x + hh*0.08, y); ctx.line_to(x - hh*0.08, y); ctx.close_path(); ctx.set_source_rgba(0.85, 0.9, 1, 0.55); ctx.fill()
        ctx.rectangle(x - hh*0.085, y - hh*0.22, hh*0.17, hh*0.22); ctx.set_source_rgba(*hexc('#b8742a', 0.9)); ctx.fill()
    elif prop == 'brush':
        ctx.move_to(x, y); ctx.line_to(x + f*hh*0.5, y - hh*0.45); ctx.set_source_rgba(*hexc('#8a5a2a')); ctx.set_line_width(hh*0.06); ctx.stroke(); ctx.arc(x + f*hh*0.5, y - hh*0.45, hh*0.06, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#c8d0dc')); ctx.fill()
    elif prop == 'bundle': bundle(ctx, x + f*hh*0.2, y - hh*0.1, hh/260, False)
    elif prop == 'notice': ctx.save(); ctx.translate(x + f*hh*0.25, y - hh*0.3); ctx.rectangle(-hh*0.25, -hh*0.33, hh*0.5, hh*0.66); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); outline(ctx, 1.5, 0.4); ctx.rectangle(-hh*0.25, -hh*0.33, hh*0.5, hh*0.1); ctx.set_source_rgba(*hexc('#c8302a')); ctx.fill(); ctx.restore()
    elif prop == 'tin':
        rrect(ctx, x - hh*0.2, y - hh*0.1, hh*0.4, hh*0.45, hh*0.05); ctx.set_source(lin(ctx, x - hh*0.2, 0, x + hh*0.2, 0, [(0, '#8a90a0'), (0.5, '#f4f6fa'), (1, '#6a7080')])); ctx.fill_preserve(); outline(ctx, 1.5, 0.5)
    elif prop == 'net':
        ctx.move_to(x, y); ctx.curve_to(x + f*hh*0.3, y + hh*0.4, x + f*hh*0.8, y + hh*0.5, x + f*hh*1.0, y + hh*1.4); ctx.set_source_rgba(0.85, 0.85, 0.75, 0.8); ctx.set_line_width(3); ctx.stroke()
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
def off_world(ctx, t, b, people=(), behind=(), lid=0.0, content='money', glit=0.0, dial_glit=0.0, box=True, torch=None, dark=0.0, notices=False):
    bgs.paint(ctx, 'off13')
    people_draw(ctx, t, b, behind, F - 10)
    desk(ctx)
    if notices:
        for k in range(4): ctx.save(); ctx.translate(PRINTER[0] - 60 + k*8, PRINTER[1] - 46 - k*3); ctx.rotate(0.05*k); ctx.rectangle(-60, -6, 120, 8); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); outline(ctx, 1, 0.3); ctx.restore()
    if box: cashbox(ctx, 960, DESK[1] + 4, 0.95, lid, content, glit, t, dial_glit)
    people_draw(ctx, t, b, people, E_OFF)
    if dark > 0: darkness(ctx, dark, torch, 280)

E_GND = 990
def ground_world(ctx, t, b, people=(), burn=0.0, silver=1.0, nizar_top=True, fw=None, crowd_front=True):
    bgs.paint(ctx, 'ground13')
    glow(ctx, PAPP[0], PAPP[1] - 700, 520, (1, 0.95, 0.8), 0.25)
    scaffold(ctx, PAPP[0] + 150, PAPP[1], 0.84, 512)
    pappanji(ctx, PAPP[0], PAPP[1], 0.84, t, burn, silver)
    if nizar_top and burn <= 0:
        glow(ctx, PAPP[0] + 200, PAPP[1] - 0.84*512 - 200, 220, (1, 1, 0.9), 0.45)
        human(ctx, PAPP[0] + 205, PAPP[1] - 0.84*512 - 8, SI*0.75, NIZAR, dict(face=-1, expr='neutral', arm_r='up', arm_l='hold', hold_prop='tin', talk=talk_of(b, 'Z', t)), t, shadow=False)
    if fw is not None: fireworks(ctx, t, fw)
    people_draw(ctx, t, b, people, E_GND + 30)
    if crowd_front: bgs13.crowd(ctx, H + 40, 14, 21, (0.01, 0.01, 0.03, 1), 0, W, 1.6)

def ext_world(ctx, t, b, people=()):
    bgs.paint(ctx, 'ext13'); people_draw(ctx, t, b, people, 975)

def stage_world(ctx, t, b, people=()):
    bgs.paint(ctx, 'stage13'); people_draw(ctx, t, b, people, 1010)

E_TENT = F + 40
def tent_world(ctx, t, b, people=(), kids=True, trunk_open=0.0, money=0.0, sit=True):
    bgs.paint(ctx, 'tent13')
    trunk(ctx, 1120, E_TENT - 20, 0.9, trunk_open, money, t)
    if kids:
        for k, (kk, x) in enumerate((('K1', 260), ('K2', 360), ('K3', 470), ('K4', 580))):
            human(ctx, x, E_TENT - 10, SI, SPEC[kk], dict(face=1 if x < 420 else -1, expr='smile' if k % 2 else 'laugh'), t)
            ctx.save(); ctx.translate(x, E_TENT - 10 - geo(SPEC[kk])['hc']*SI - 8); star(ctx, 0, 0, 9, '#e8ecf4'); ctx.restore()
    people_draw(ctx, t, b, people, E_TENT)

def beach_world(ctx, t, b, people=(), high=True, kids=False, sep=False):
    bgs.paint(ctx, 'beach13'); tide(ctx, t, high)
    if kids:
        for k, (kk, x) in enumerate((('K1', 700), ('K2', 820), ('K3', 940), ('K4', 1060))):
            human(ctx, x, 700, SI*0.55, SPEC[kk], dict(face=1, expr='laugh', arm_r='up' if (k + int(t*2)) % 2 else 'wave'), t, shadow=False)
        human(ctx, 560, 712, SI*0.55, SHERIN, dict(face=1, expr='smile', arm_r='point'), t, shadow=False)
    people_draw(ctx, t, b, people, 1010)
    if sep: sepia(ctx)

LX = {'J': 520, 'Z': 960, 'S': 1400}
LLAB = {'J': 'ഓഫീസ് സഹായി', 'Z': 'കലാകാരൻ', 'S': 'ഫാൻസി ഡ്രസ്'}
LNAME = {'J': 'ജോസ്', 'Z': 'നിസാർ', 'S': 'ഷെറിൻ'}
def lineup_world(ctx, t, b, focus=None, poses=None):
    bgs.paint(ctx, 'lineup'); poses = poses or {}
    for k in ('J', 'Z', 'S'):
        x = LX[k]; po = dict(face=1 if x < 960 else (-1 if x > 960 else 1), expr='neutral'); po.update(poses.get(k, {})); po['talk'] = talk_of(b, k, t)
        if focus and k != focus: ctx.push_group(); human(ctx, x, bgs.LINE_FLOOR, bgs.LINE_S, SPEC[k], po, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.45)
        else:
            if focus: glow(ctx, x, 600, 300, (1, 0.95, 0.75), 0.2)
            human(ctx, x, bgs.LINE_FLOOR, bgs.LINE_S, SPEC[k], po, t)
        rrect(ctx, x - 198, bgs.LINE_FLOOR + 8, 396, 70, 12); ctx.set_source_rgba(0.03, 0.03, 0.08, 0.9); ctx.fill(); ftext(ctx, LNAME[k] + ' – ' + LLAB[k], x, bgs.LINE_FLOOR + 54, 30, '#ffd23f', 376)
        sparkles(ctx, x - 120, bgs.LINE_FLOOR - 500, 240, 60, t, 6, ord(k), 0.6, 0.6)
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
    ctx.save(); ctx.translate(540, 760); ctx.scale(q*1.6, q*1.6); cashbox(ctx, 0, 0, 1.0, 1.0, 'paper', 0, t, 1.0); ctx.restore()
    text(ctx, '?', 540, 380 + 12*math.sin(t*3), 200, '#ffd23f'); ftext(ctx, 'ഡിറ്റക്ടീവ് അർജുൻ', 1340, 190, 56, '#f0c860', alpha=prog(lt_, 0.1, 0.4))
    for k, (tx, yy, sz, c) in enumerate((('ആരാണ്', 400, 100, '#ffffff'), ('സമ്മാനത്തുക', 560, 130, '#ffd23f'), ('മോഷ്ടിച്ചത്?', 710, 100, '#ffffff'))): ftext(ctx, tx, 1340, yy, sz, c, 900, alpha=prog(lt_, 0.2 + k*0.2, 0.3))

def code_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    q = back(prog(lt_, 0.0, 0.4)) + 0.001
    ctx.save(); ctx.translate(560, 560); ctx.scale(q, q)
    rrect(ctx, -230, -280, 460, 560, 20); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); outline(ctx, 3, 0.5)
    rrect(ctx, -230, -280, 460, 150, 20); ctx.set_source_rgba(*hexc('#c8302a')); ctx.fill(); ctx.rectangle(-230, -170, 460, 40); ctx.fill()
    ftext(ctx, 'ഡിസംബർ', 0, -185, 64, '#ffffff', 420); text(ctx, '31', 0, 170, 300, '#1a1a2a')
    for k in range(2): ctx.arc(-120 + k*240, -290, 16, 0, 2*math.pi); ctx.set_source_rgba(0.3, 0.3, 0.35, 1); ctx.fill()
    ctx.restore()
    p = prog(lt_, 1.0, 0.4)
    ctx.save(); ctx.translate(1340, 560); ctx.scale(back(p)*2.6 + 0.001, back(p)*2.6 + 0.001); cashbox(ctx, 0, 100, 1.0, 0, 'money', 0, t); ctx.restore()
    lab(ctx, 'പൂട്ടിന്റെ നമ്പർ: 3112', 1340, 900, prog(lt_, 1.8, 0.3), '#ffd23f', 56)
    lab(ctx, '31 – 12', 560, 940, prog(lt_, 2.6, 0.3), '#9ad0ff', 56)

def dial_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card')
    ctx.save(); ctx.translate(960, 560); ctx.scale(5.2, 5.2)
    rrect(ctx, -110, -60, 220, 120, 12); ctx.set_source(lin(ctx, -110, 0, 110, 0, [(0, '#7a8a9a'), (0.4, '#c8d4de'), (1, '#4a5662')])); ctx.fill()
    rrect(ctx, -86, -34, 172, 68, 8); ctx.set_source_rgba(*hexc('#1e242c')); ctx.fill()
    for k, dgt in enumerate('3112'):
        dx = -64 + k*42; rrect(ctx, dx - 16, -28, 32, 56, 5); ctx.set_source(lin(ctx, 0, -28, 0, 28, [(0, '#6a6e74'), (0.5, '#f4f4f0'), (1, '#6a6e74')])); ctx.fill()
        text(ctx, dgt, dx, 10, 30, '#1a1a1a')
    sparkles(ctx, -86, -34, 172, 68, t, 18, 7, 0.45, 1.0 if mode != 'show' else 0.7)
    ctx.restore()
    glow(ctx, 960, 560, 500, (1, 1, 0.95), 0.12)
    if mode == 'show': bigmark(ctx, 380, 300, 1, 'നമ്പർ ചക്രങ്ങൾ', prog(lt_, 0.5, 0.3), 1)
    if mode == 'e':
        for k in range(4):
            q = prog(lt_, 0.3 + k*0.25, 0.3)
            if q > 0: ctx.arc(960 + (-64 + k*42)*5.2, 560, 130, 0, 2*math.pi*q); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.set_line_width(8); ctx.stroke()
        lab(ctx, 'വെള്ളി ഗ്ലിറ്റർ!', 960, 190, prog(lt_, 1.4, 0.3), '#ffd23f', 64)
        lab(ctx, 'തുറന്നയാളുടെ വിരലിൽ നിന്ന്', 960, 950, prog(lt_, 3.0, 0.3), '#ffffff', 50)

HANDS = [('നിസാർ', 'paint', '#b07a50', 'വെള്ളി പെയിന്റ്'), ('ജോസ്', 'glitter', '#9a6440', 'ഗ്ലിറ്റർ പാട്ട'), ('ഷെറിൻ', 'glitter', '#c88c5e', 'മുഖത്തെ ഗ്ലിറ്റർ'), ('ബെന്നറ്റ്', 'ink', '#c48c62', 'നീല മഷി')]
def hands_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card')
    for i, (nm, mk, skin, sub) in enumerate(HANDS):
        x = 60 + i*460; q = prog(lt_, 0.1 + i*0.35, 0.3)
        if mode == 'bennet' and i != 3: q *= 0.35
        if q <= 0: continue
        ctx.push_group(); panel(ctx, x, 140, 420, 820, '#24305a', '#2ad06a' if (mode == 'bennet' and i == 3) else '#1e6ae8')
        palm_hand(ctx, x + 210, 560, 1.0, skin, mk, t)
        ftext(ctx, nm, x + 210, 240, 60, '#ffffff', 380); lab(ctx, sub, x + 210, 880, 1.0, '#ffd23f' if mk != 'ink' else '#9ad0ff', 40, maxw=360)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(q)
    if mode == 'bennet': tick(ctx, 60 + 3*460 + 210, 380, 60, prog(lt_, 0.8, 0.3)); lab(ctx, 'ഗ്ലിറ്റർ ഇല്ല', 60 + 3*460 + 210, 1030, prog(lt_, 1.2, 0.3), '#2ad06a', 44, maxw=380)

def notice_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card_blue')
    if mode == 'paper':
        for k in range(3): bundle(ctx, 420 + k*90, 760 - k*40, 1.6, True, -0.1 + k*0.08)
        q = sprog(lt_, 0.6, 1.0)
        ctx.save(); ctx.translate(lerp(560, 1280, q), 560); ctx.scale(lerp(0.3, 1.0, q), lerp(0.3, 1.0, q)); notice(ctx, 0, 0, 1.15, lerp(-0.3, 0.02, q)); ctx.restore()
        lab(ctx, 'ഒരേ അറിയിപ്പിന്റെ കോപ്പികൾ', 560, 300, prog(lt_, 2.0, 0.3), '#ffd23f', 48)
        return
    notice(ctx, 960, 640, 0.98, 0.01, hi=prog(lt_, 0.4, 0.4) if mode == 'e' else 0.0)
    if mode == 'e':
        lab(ctx, 'രാത്രി 10:00', 1560, 900, prog(lt_, 0.8, 0.3), '#ffd23f', 64)
        lab(ctx, '10 മണിക്ക് മുമ്പ് ഈ കടലാസ് ഇല്ല', 960, 120, prog(lt_, 2.6, 0.3), '#ffffff', 50)

def time_card(ctx, t, lt_):
    bgs.paint(ctx, 'card'); ftext(ctx, 'സമയരേഖ', 960, 150, 64, '#ffffff', 800)
    x0, x1, y = 200, 1720, 560
    def X(m): return x0 + (x1 - x0)*(m - 570)/(660 - 570)       # minutes after midnight: 9:30 .. 11:00
    ctx.rectangle(x0, y - 4, x1 - x0, 8); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    for m, s in ((570, '9:30'), (600, '10:00'), (605, '10:05'), (630, '10:30'), (645, '10:45'), (660, '11:00')):
        ctx.rectangle(X(m) - 2, y - 18, 4, 36); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill(); ftext(ctx, s, X(m), y + (70 if m != 605 else 110), 30, '#ffffff', 140)
    ev = [(570, 'പണം പൂട്ടി', '#2ad06a', 0.2), (600, 'അറിയിപ്പ് പ്രിന്റ്', '#9ad0ff', 0.7), (645, 'പെട്ടി തുറന്നു', '#ff8a7a', 1.2)]
    for m, s, c, d in ev:
        q = prog(lt_, d, 0.3); ctx.arc(X(m), y, 16, 0, 2*math.pi); ctx.set_source_rgba(*hexc(c, q)); ctx.fill(); lab(ctx, s, X(m), y - 110, q, c, 34, maxw=300)
    p = prog(lt_, 2.0, 0.6); rrect(ctx, X(605), y + 160, (X(645) - X(605))*p, 80, 14); ctx.set_source_rgba(*hexc('#e8283a')); ctx.fill()
    lab(ctx, 'മോഷണം ഇവിടെ!', (X(605) + X(645))/2, y + 290, p, '#ffd23f', 46)

def tide_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue')
    ctx.save(); rrect(ctx, 100, 140, 900, 560, 24); ctx.clip(); ctx.translate(100, 140); ctx.scale(900/W, 560/H*1.0); ctx.scale(1, H/H); bgs.paint(ctx, 'beach13'); tide(ctx, t, True); ctx.restore()
    rrect(ctx, 100, 140, 900, 560, 24); ctx.set_source_rgba(*hexc('#1e6ae8')); ctx.set_line_width(5); ctx.stroke()
    x0, x1, y = 1080, 1820, 420
    def X(m): return x0 + (x1 - x0)*(m - 570)/(690 - 570)
    ctx.rectangle(x0, y - 4, x1 - x0, 8); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    for m, s in ((585, '9:45'), (600, '10'), (630, '10:30'), (660, '11')):
        ctx.rectangle(X(m) - 2, y - 16, 4, 32); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill(); ftext(ctx, s, X(m), y + 60, 30, '#ffffff', 120)
    p = prog(lt_, 0.5, 0.6)
    ctx.save(); ctx.rectangle(X(585), y - 120, (X(660) - X(585))*p, 90); ctx.clip()
    ctx.move_to(X(585), y - 30)
    for k in range(0, 61): xx = X(585) + (X(660) - X(585))*k/60; ctx.line_to(xx, y - 80 + 14*math.sin(k*0.7 + t*3))
    ctx.line_to(X(660), y - 30); ctx.close_path(); ctx.set_source_rgba(*hexc('#4a8ad0')); ctx.fill(); ctx.restore()
    lab(ctx, 'വേലിയേറ്റം', (X(585) + X(660))/2, y - 170, p, '#9ad0ff', 40)
    lab(ctx, '10 മുതൽ 11 വരെ', 1450, 640, prog(lt_, 1.6, 0.3), '#ffd23f', 52)
    lab(ctx, 'ബീച്ചിൽ മണൽ ഇല്ല', 1450, 760, prog(lt_, 2.4, 0.3), '#ffffff', 52)
    lab(ctx, 'ആർക്കും മണലിൽ നിൽക്കാൻ പറ്റില്ല', 960, 900, prog(lt_, 3.6, 0.3), '#ff8a7a', 50)

def lie_card(ctx, t, lt_):
    bgs.paint(ctx, 'card')
    for i, (high, head, col) in enumerate(((False, 'ഷെറിൻ പറഞ്ഞത്: 10 – 10:45 മണലിൽ', '#ffd23f'), (True, 'സത്യം: തിര മതിലിൽ', '#2ad06a'))):
        x = 80 + i*900; q = prog(lt_, 0.2 + i*1.4, 0.4)
        if q <= 0: continue
        ctx.push_group()
        ctx.save(); rrect(ctx, x, 220, 860, 520, 24); ctx.clip(); ctx.translate(x, 220); ctx.scale(860/W, 520/H)
        beach_world(ctx, t, B[0], (), high, kids=not high, sep=not high); ctx.restore()
        rrect(ctx, x, 220, 860, 520, 24); ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(6); ctx.stroke()
        lab(ctx, head, x + 430, 160, 1.0, col, 40, maxw=820)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(q)
    xmark(ctx, 510, 480, 160, prog(lt_, 2.6, 0.3))
    lab(ctx, 'അസാധ്യം! ഷെറിൻ കള്ളം പറഞ്ഞു', 960, 880, prog(lt_, 3.2, 0.3), '#ff8a7a', 56)

def money_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue'); glow(ctx, 960, 640, 520, (1, 0.9, 0.6), 0.35)
    ctx.save(); ctx.translate(960, 900); ctx.scale(1.9, 1.9); trunk(ctx, 0, 0, 1.0, 1.0, sprog(lt_, 0.4, 1.2), t); ctx.restore()
    lab(ctx, '₹5 ലക്ഷം കിട്ടി!', 960, 150, prog(lt_, 1.6, 0.3), '#2ad06a', 70)
    lab(ctx, 'ഓരോ കെട്ടിലും വെള്ളി ഗ്ലിറ്റർ', 960, 280, prog(lt_, 3.0, 0.3), '#ffd23f', 48)

def recap_card(ctx, t, lt_):
    bgs.paint(ctx, 'card')
    tiles = [('വെള്ളി ഗ്ലിറ്റർ', 'ജോസ്, നിസാർ, ഷെറിൻ'), ('അറിയിപ്പ്: രാത്രി 10:00', 'മോഷണം 10:05 – 10:45'), ('വേലിയേറ്റം', '10 – 11: മണൽ ഇല്ല'), ('മൂന്നു മൊഴികൾ', 'ചായ / ഏണി / ബീച്ച്')]
    for i, (a, b2) in enumerate(tiles):
        x = 140 + (i % 2)*840; y = 250 + (i//2)*325; q = prog(lt_, 0.1 + i*0.2, 0.3); panel(ctx, x, y, 800, 300)
        ctx.save(); rrect(ctx, x + 40, y + 40, 330, 220, 14); ctx.clip()
        ctx.rectangle(x + 40, y + 40, 330, 220); ctx.set_source_rgba(*hexc('#101830')); ctx.fill()
        if i == 0: ctx.translate(x + 205, y + 150); ctx.scale(1.2, 1.2); cashbox(ctx, 0, 70, 1.0, 0, 'money', 0, t, 1.0)
        elif i == 1: ctx.translate(x + 205, y + 150); notice(ctx, 0, 0, 0.26)
        elif i == 2: ctx.translate(x + 40, y + 40); ctx.scale(330/W, 220/H); bgs.paint(ctx, 'beach13'); tide(ctx, t, True)
        else: ctx.translate(x + 40, y + 40); ctx.scale(330/W, 220/H); lineup_world(ctx, t, B[0])
        ctx.restore()
        ftext(ctx, a, x + 590, y + 120, 40, '#ffffff', 380, alpha=q); ftext(ctx, b2, x + 590, y + 200, 34, '#ffd23f', 380, alpha=q)

def end_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue'); fireworks(ctx, t, t - (lt_ % 4.0), 6, int(lt_//4), (300, 520, 1320, 300))
    ctx.save(); ctx.translate(960, 1060); ctx.scale(0.36, 0.36); pappanji(ctx, 0, 0, 1.0, t, 0.0, 1.0); ctx.restore()
    human(ctx, 230, 1040, 0.95, ARJUN, dict(face=1, expr='smile', arm_r='wave'), t); human(ctx, 1640, 1040, 0.95, MEENU, dict(face=-1, expr='laugh', arm_l='chips', arm_r='eat'), t)
    ftext(ctx, 'നിങ്ങൾ കള്ളനെ കണ്ടുപിടിച്ചോ?', W/2, 200, 70, '#ffffff', 1100, alpha=prog(lt_, 0.1, 0.4)); ftext(ctx, 'ഉത്തരം കമന്റ് ചെയ്യൂ!', W/2, 300, 58, '#ffd23f', 1100, alpha=prog(lt_, 0.6, 0.4))
    q = prog(lt_, 2.5, 0.4); pp = 1 + 0.05*math.sin(t*6); ctx.save(); ctx.translate(W/2, 440); ctx.scale(back(q)*pp + 0.001, back(q)*pp + 0.001); rrect(ctx, -330, -70, 660, 140, 70); ctx.set_source_rgba(*hexc('#e62117')); ctx.fill()
    ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(66); e = ctx.text_extents('SUBSCRIBE'); ctx.move_to(-e.width/2 - e.x_bearing, 24); ctx.set_source_rgba(1, 1, 1, 1); ctx.show_text('SUBSCRIBE'); ctx.restore()
    ftext(ctx, 'കൂടുതൽ രഹസ്യങ്ങൾക്ക്', W/2, 585, 50, '#ffffff', 1000, alpha=q)

# ------------------------------------------------------------------ shots
def sub_index(lt_, dur, n_sub): return min(n_sub - 1, int(lt_/(dur/n_sub)))
def fcam(k, x, z=3.0, floor=F, s=SI, dy=40): g = geo(SPEC[k]); return (x, floor + g['hc']*s + dy*(3.0/z), z)
def wk(p): return 0.6 if 0 < p < 1 else 0

OFF = ('off_count', 'cash_cu', 'off_lock', 'lock_cu', 'xavier_cu', 'jose_intro', 'off_open', 'box_open', 'xavier_shock', 'paper_cu', 'off_group', 'box_side', 'bennet_cu', 'arjun_torch',
       'jose_cu', 'sherin_cu', 'meenu_cu', 'paper_open', 'jose_printer', 'printer_cu', 'fb_print', 'meenu_cu2', 're_dial', 're_swap', 'point_wide', 'sherin_shock', 'sherin_angry',
       'sherin_angry2', 'arjun_point_cu', 'sherin_confess', 'police_take', 'xavier_thanks', 'end_group', 'xavier_cu2', 'bennet_hands_w')
GND = ('papp_wide', 'papp_cu', 'nizar_intro', 'papp_paint', 'fb_scaffold', 'papp_burn', 'fireworks', 'meenu_end', 'meenu_end_cu', 'arjun_laugh')
EXT = ('ext_wide', 'nets', 'arrive_ext', 'arrive_cu', 'meenu_ext', 'arjun_ext', 're_leave')
STG = ('fb_tea', 'bennet_cu2')
TNT = ('sherin_intro', 'lie_tent', 're_trunk', 'trunk_open')
BCH = ('beach_walk', 'antony_wide', 'antony_cu', 'tide_wall', 'tide_wide', 'q_tide', 'meenu_wet', 'arjun_smile', 'fb_sherin')

def shot(name, b, t, lt_, dur):
    mp = dict(arm_l='chips', arm_r='eat' if b.get('meenu_eat') else 'down', expr='smile' if b['spk'] == 'M' else 'neutral')
    ap = dict(arm_l='notebook', arm_r='write' if b['spk'] != 'A' else 'chin', expr='think')
    if name in OFF:
        E = E_OFF; people = []; behind = []; lid = 1.0; content = 'paper'; glit = 0.0; dg = 0.4; st = None; torch = None; dark = 0.0; notices = False; sep = False
        if name in ('off_count', 'cash_cu', 'off_lock', 'lock_cu', 'xavier_cu'):
            content = 'money'; dg = 0.0; st = 'രാത്രി 9:30'
            lid = 0.0 if name in ('lock_cu',) or (name == 'off_lock' and lt_ > dur*0.5) or name == 'xavier_cu' else 1.0
            behind = [('X', 860, None, SI, dict(face=1, expr='smile', arm_r='give', give_prop='bundle' if lid else None)), ('B', 1080, None, SI, dict(face=-1, expr='neutral', arm_l='notebook', arm_r='write'))]
        if name == 'jose_intro': lid = 0.0; dg = 0.0; people = [('J', 1500, E, SI, dict(face=-1, expr='smile', arm_r='hold', hold_prop='notice'))]; notices = True
        if name in ('off_open', 'box_open', 'xavier_shock', 'paper_cu'):
            st = 'രാത്രി 10:45'
            lid = sprog(lt_, 0.6, 0.8) if name == 'off_open' else 1.0
            behind = [('X', 880, None, SI, dict(face=1, expr='shock' if name != 'off_open' else 'neutral', arm_l='up' if name == 'xavier_shock' else 'down', arm_r='up' if name == 'xavier_shock' else 'give'))]
        if name in ('off_group', 'box_side', 'bennet_cu', 'arjun_torch', 'jose_cu', 'sherin_cu', 'meenu_cu', 'xavier_cu2', 'bennet_hands_w'):
            dg = 1.0
            people = [('X', 300, E, SI, dict(face=1, expr='sad')), ('B', 520, E, SI, dict(face=1, expr='neutral', arm_r='point' if name == 'bennet_cu' else 'down')),
                      ('A', 760, E, SI, dict(ap, face=1) if name != 'arjun_torch' else dict(face=1, arm_r='torch', arm_l='hip', expr='think')),
                      ('M', 1190, E, SI, dict(mp, face=-1)), ('J', 1400, E, SI, dict(face=-1, expr='neutral', arm_r='up' if name == 'jose_cu' else 'down')),
                      ('S', 1610, E, SI, dict(face=-1, expr='smile' if name == 'sherin_cu' else 'neutral', arm_r='up' if name == 'sherin_cu' else 'down')), ('Z', 1810, E, SI, dict(face=-1, expr='neutral'))]
            if name == 'arjun_torch': torch = (960, DESK[1] - 90); dark = 0.0
        if name in ('paper_open', 'jose_printer', 'printer_cu', 'meenu_cu2'):
            dg = 0.6; notices = name in ('jose_printer', 'printer_cu')
            people = [('A', 700, E, SI, dict(ap, face=1, arm_r='give', give_prop='notice') if name == 'paper_open' else dict(ap, face=1)), ('M', 520, E, SI, dict(mp, face=1)),
                      ('J', 1440, E, SI, dict(face=-1, expr='neutral', arm_r='point' if name == 'jose_printer' else 'down')), ('X', 1700, E, SI, dict(face=-1, expr='sad'))]
        if name == 'fb_print':
            lid = 0.0; dg = 0.0; content = 'money'; notices = True; st = 'രാത്രി 10:00'; sep = True
            p = sprog(lt_, dur*0.55, 1.6)
            people = [('J', lerp(1450, 300, p), E, SI, dict(face=1 if p <= 0 else -1, expr='smile', arm_r='hold', hold_prop='notice', walk=wk(p))), ('X', lerp(1680, 480, p), E, SI, dict(face=-1, expr='smile', walk=wk(p)))]
        if name in ('re_dial', 're_swap'):
            st = 'സംഭവിച്ചത്'; sep = True; dark = 0.35
            if name == 're_dial': lid = 0.0; content = 'money'; dg = clamp(lt_/2.0)
            else: lid = 1.0; content = 'money' if lt_ < dur*0.5 else 'paper'; notices = True
            people = [('S', 1180, E, SI, dict(face=-1, expr='smug', arm_r='give', give_prop='notice' if name == 're_swap' else None, arm_l='hip'))]
        if name in ('point_wide', 'sherin_shock', 'sherin_angry', 'sherin_angry2', 'arjun_point_cu', 'sherin_confess'):
            se = {'point_wide': 'shock', 'sherin_shock': 'shock', 'sherin_angry': 'angry', 'sherin_angry2': 'angry', 'arjun_point_cu': 'scared', 'sherin_confess': 'sad'}[name]
            people = [('X', 300, E, SI, dict(face=1, expr='angry')), ('M', 520, E, SI, dict(mp, face=1, expr='shock' if name == 'point_wide' else 'smile')),
                      ('A', 760, E, SI, dict(face=1, arm_l='hip', arm_r='point' if name in ('point_wide', 'sherin_shock', 'arjun_point_cu') else 'chin', expr='neutral')),
                      ('S', 1180, E, SI, dict(face=-1, expr=se, arm_l='up' if se == 'shock' else ('hip' if se == 'angry' else 'down'), look=(0, 0.9) if se == 'sad' else (0, 0))),
                      ('J', 1430, E, SI, dict(face=-1, expr='shock')), ('Z', 1640, E, SI, dict(face=-1, expr='shock'))]
        if name == 'police_take': p = prog(lt_, 0.1, 3.2); people = [('P', lerp(1200, 360, p), E, SI, dict(face=-1, walk=wk(p))), ('S', lerp(1400, 560, p), E, SI, dict(face=-1, expr='sad', arm_l='cuffed', arm_r='cuffed', walk=wk(p), look=(0, 0.8))), ('A', 1600, E, SI, dict(face=-1, arm_l='hip'))]
        if name in ('xavier_thanks', 'end_group'):
            content = 'money'; glit = 0.8
            people = [('X', 520, E, SI, dict(face=1, expr='laugh', arm_l='up', arm_r='up')), ('B', 300, E, SI, dict(face=1, expr='smile')), ('A', 1300, E, SI, dict(face=-1, expr='smile', arm_l='hip')), ('M', 1520, E, SI, dict(mp, face=-1, expr='laugh')),
                      ('J', 1720, E, SI, dict(face=-1, expr='smile'))]
        def d(ctx):
            off_world(ctx, t, b, people, behind, lid, content, glit, dg, True, torch, dark, notices)
            if name == 'box_side': marker(ctx, 900, DESK[1] - 175, 1, 'പൊളിച്ചിട്ടില്ല', prog(lt_, 0.4, 0.3), -1)
            if name == 'paper_cu': marker(ctx, 900, DESK[1] - 210, 1, 'കടലാസ് കെട്ടുകൾ', prog(lt_, 0.3, 0.3), -1)
            if name == 'printer_cu': marker(ctx, PRINTER[0] - 100, PRINTER[1] - 150, 1, 'പ്രിന്റർ', prog(lt_, 0.3, 0.3), -1)
            if sep: sepia(ctx)
            if st: stamp(ctx, st)
        pos = {p_[0]: p_[1] for p_ in list(people) + list(behind)}
        def fc(k, z=2.4, fl=E): return fcam(k, pos.get(k, 960), z, fl)
        BOXC = (960, DESK[1] - 70, 3.4)
        cams = {'off_count': [(960, 600, 1.2), (960, 620, 1.6)], 'cash_cu': [BOXC, (960, DESK[1] - 80, 2.6)], 'off_lock': [(960, 640, 1.6), BOXC], 'lock_cu': [(960, DESK[1] - 70, 4.2)],
                'xavier_cu': [fc('X', 2.4, F - 10), BOXC], 'jose_intro': [(1450, 650, 1.6), fc('J', 2.4)], 'off_open': [(960, 640, 1.5)], 'box_open': [BOXC], 'xavier_shock': [fc('X', 2.5, F - 10)],
                'paper_cu': [(960, DESK[1] - 110, 3.6)], 'off_group': [(960, 600, 1.05), (1000, 620, 1.35)], 'box_side': [BOXC], 'bennet_cu': [fc('B', 2.4)], 'arjun_torch': [(860, 640, 1.6), (960, DESK[1] - 70, 3.0)],
                'jose_cu': [fc('J', 2.4)], 'sherin_cu': [fc('S', 2.4)], 'meenu_cu': [fc('M', 2.4)], 'xavier_cu2': [fc('X', 2.4)], 'bennet_hands_w': [fc('B', 2.2)],
                'paper_open': [(860, 640, 1.5), BOXC], 'jose_printer': [(1450, 640, 1.6), fc('J', 2.4)], 'printer_cu': [(PRINTER[0], PRINTER[1] - 30, 3.0)], 'fb_print': [(1300, 600, 1.4), (960, 600, 1.1)],
                'meenu_cu2': [fc('M', 2.4)], 're_dial': [(1040, 700, 1.7), (960, DESK[1] - 70, 3.4)], 're_swap': [(1040, 680, 1.6), BOXC], 'point_wide': [(960, 600, 1.08), (980, 620, 1.45)],
                'sherin_shock': [fc('S', 2.5)], 'sherin_angry': [fc('S', 2.4), (1000, 620, 1.6)], 'sherin_angry2': [fc('S', 2.4)], 'arjun_point_cu': [fc('A', 2.4), (980, 640, 1.6)],
                'sherin_confess': [fc('S', 2.4), (1100, 640, 1.6)], 'police_take': [(960, 580, 1.1), (760, 640, 1.5)], 'xavier_thanks': [fc('X', 2.2), (760, 640, 1.5)], 'end_group': [(1000, 600, 1.1)]}[name]
        return d, cams
    if name in GND:
        people = []; burn = 0.0; fw = None; st = None; sep = False; nz = True
        if name == 'papp_wide': st = 'പരേഡ് ഗ്രൗണ്ട്'
        if name in ('nizar_intro', 'papp_paint'): st = 'രാത്രി 9:45'
        if name == 'fb_scaffold': st = 'രാത്രി 10:00 – 10:45'; sep = True
        if name in ('papp_burn', 'fireworks', 'meenu_end', 'meenu_end_cu', 'arjun_laugh'):
            nz = False; burn = clamp(0.25 + lt_/6.0) if name == 'papp_burn' else 0.9; fw = (t - lt_) + 0.3; st = 'രാത്രി 12:00'
            if name in ('meenu_end', 'meenu_end_cu', 'arjun_laugh'):
                people = [('A', 380, E_GND + 30, SI*1.1, dict(face=1, expr='laugh' if name == 'arjun_laugh' else 'smile', arm_l='hip')), ('M', 620, E_GND + 30, SI*1.1, dict(mp, face=-1 if name != 'arjun_laugh' else 1, expr='laugh'))]
        def d(ctx):
            ground_world(ctx, t, b, people, burn, 1.0, nz, fw)
            if sep: sepia(ctx)
            if st: stamp(ctx, st)
        pos = {p_[0]: p_[1] for p_ in people}
        def fc(k, z=2.4): return fcam(k, pos.get(k, 960), z, E_GND + 30, SI*1.1)
        top = (PAPP[0] + 150, PAPP[1] - 0.84*560 - 120, 2.3)
        cams = {'papp_wide': [(960, 540, 1.0), (1150, 520, 1.25)], 'papp_cu': [(PAPP[0], PAPP[1] - 0.84*800, 2.2), (PAPP[0], PAPP[1] - 0.84*700, 1.7)], 'nizar_intro': [top, (PAPP[0] + 100, 420, 1.6)],
                'papp_paint': [(PAPP[0] + 60, PAPP[1] - 0.84*820, 2.4)], 'fb_scaffold': [(1150, 540, 1.15), top], 'papp_burn': [(1100, 540, 1.05), (PAPP[0], 520, 1.4)], 'fireworks': [(960, 400, 1.2), (960, 540, 1.0)],
                'meenu_end': [(560, 700, 1.6)], 'meenu_end_cu': [fc('M', 2.4), fc('M', 2.0)], 'arjun_laugh': [fc('A', 2.4)]}[name]
        return d, cams
    if name in EXT:
        people = []; st = None; sep = False; E = 975
        if name == 'ext_wide': st = 'ഫോർട്ട് കൊച്ചി'
        if name in ('arrive_ext', 'arrive_cu', 'meenu_ext', 'arjun_ext'):
            p = prog(lt_, 0, 3.0) if name == 'arrive_ext' else 1.0
            people = [('A', lerp(300, 1000, p), E, SI*0.95, dict(ap, face=1, walk=wk(p)) if name != 'arjun_ext' else dict(face=-1, expr='smile', arm_r='chin', arm_l='hip')), ('M', lerp(120, 800, p), E, SI*0.95, dict(mp, face=1, walk=wk(p))), ('X', 1420, E, SI*0.95, dict(face=-1, expr='sad', arm_r='point'))]
            st = 'രാത്രി 10:55'
        if name == 're_leave':
            p = prog(lt_, 0.3, 3.0); sep = True; st = 'രാത്രി 10:05'
            people = [('X', lerp(1420, 300, p), E, SI*0.95, dict(face=-1, expr='smile', walk=wk(p))), ('J', lerp(1560, 440, p), E, SI*0.95, dict(face=-1, expr='smile', walk=wk(p), arm_r='hold', hold_prop='notice'))]
        def d(ctx):
            ext_world(ctx, t, b, people)
            if sep: sepia(ctx)
            if st: stamp(ctx, st)
        pos = {p_[0]: p_[1] for p_ in people}
        def fc(k, z=2.4): return fcam(k, pos.get(k, 960), z, E, SI*0.95)
        cams = {'ext_wide': [(960, 540, 1.0), (1000, 520, 1.15)], 'nets': [(420, 520, 1.9), (300, 500, 1.5)], 'arrive_ext': [(900, 600, 1.25)], 'arrive_cu': [fc('A', 2.3), fc('X', 2.3)],
                'meenu_ext': [fc('M', 2.4), (900, 640, 1.5)], 'arjun_ext': [fc('A', 2.4)], 're_leave': [(900, 600, 1.2)]}[name]
        return d, cams
    if name in STG:
        E = 1010; sep = name == 'fb_tea'
        people = [('J', 1650, E, SI, dict(face=-1, expr='smile', arm_r='give', give_prop='teaglass')), ('B', 270, E, SI, dict(face=1, expr='neutral', arm_r='write', arm_l='notebook')), ('X', 470, E, SI, dict(face=1, expr='smile'))]
        def d(ctx):
            stage_world(ctx, t, b, people)
            if sep: sepia(ctx); stamp(ctx, 'രാത്രി 10:05 – 10:45')
        pos = {p_[0]: p_[1] for p_ in people}
        def fc(k, z=2.4): return fcam(k, pos.get(k, 960), z, E)
        cams = {'fb_tea': [(960, 560, 1.05), (1600, 660, 1.6)], 'bennet_cu2': [fc('B', 2.3), (420, 640, 1.6)]}[name]
        return d, cams
    if name in TNT:
        people = []; tro = 0.0; money = 0.0; st = None; sep = False; kids = True
        if name == 'sherin_intro': people = [('S', 760, E_TENT, SI, dict(face=-1, expr='smile', arm_r='give', give_prop='brush'))]
        if name == 'lie_tent': st = 'രാത്രി 10:15'
        if name == 're_trunk': sep = True; st = 'സംഭവിച്ചത്'; tro = 1.0 - sprog(lt_, dur*0.6, 0.6); money = 1.0; kids = False; people = [('S', 1400, E_TENT, SI, dict(face=-1, expr='smug', arm_r='give', give_prop='bundle'))]
        if name == 'trunk_open':
            tro = sprog(lt_, 0.8, 0.8); money = prog(lt_, 1.4, 0.4)
            people = [('A', 1500, E_TENT, SI, dict(face=-1, arm_r='point', arm_l='hip', expr='neutral')), ('M', 1700, E_TENT, SI, dict(mp, face=-1, expr='shock')), ('P', 800, E_TENT, SI, dict(face=1, expr='neutral'))]
        def d(ctx):
            tent_world(ctx, t, b, people, kids, tro, money)
            if sep: sepia(ctx)
            if st: stamp(ctx, st)
        pos = {p_[0]: p_[1] for p_ in people}
        def fc(k, z=2.4): return fcam(k, pos.get(k, 960), z, E_TENT)
        cams = {'sherin_intro': [(600, 600, 1.4), fc('S', 2.4)], 'lie_tent': [(420, 640, 1.5), (960, 560, 1.05)], 're_trunk': [(1240, 700, 1.6)], 'trunk_open': [(1250, 660, 1.4), (1120, 860, 2.4)]}[name]
        return d, cams
    if name in BCH:
        E = 1010; people = []; high = True; kids = False; sep = False; st = None
        if name == 'beach_walk': p = prog(lt_, 0, 3.4); people = [('A', lerp(1800, 1000, p), E, SI, dict(ap, face=-1, walk=wk(p))), ('M', lerp(1950, 1180, p), E, SI, dict(mp, face=-1, walk=wk(p)))]; st = 'രാത്രി 11:05'
        if name in ('antony_wide', 'antony_cu', 'tide_wall', 'tide_wide', 'q_tide', 'meenu_wet', 'arjun_smile'):
            people = [('F', 560, E, SI, dict(face=1, expr='neutral', arm_r='point' if name in ('tide_wall', 'tide_wide') else 'hold', hold_prop='net')),
                      ('A', 1000, E, SI, dict(ap, face=-1) if name != 'arjun_smile' else dict(face=-1, expr='smile', arm_r='chin', arm_l='hip')), ('M', 1200, E, SI, dict(mp, face=-1, expr='sad' if name == 'meenu_wet' else mp['expr']))]
        if name == 'fb_sherin': high = False; kids = True; sep = True; st = 'ഷെറിൻ പറഞ്ഞത്'
        def d(ctx):
            beach_world(ctx, t, b, people, high, kids, sep)
            if name == 'tide_wall': marker(ctx, 960, WALL_Y - 120, 1, 'തിര മതിലിൽ', prog(lt_, 0.4, 0.3))
            if st: stamp(ctx, st)
        pos = {p_[0]: p_[1] for p_ in people}
        def fc(k, z=2.4): return fcam(k, pos.get(k, 960), z, E)
        cams = {'beach_walk': [(1100, 600, 1.15)], 'antony_wide': [(800, 560, 1.1), fc('F', 2.0)], 'antony_cu': [fc('F', 2.4)], 'tide_wall': [(960, WALL_Y - 60, 1.9), (600, WALL_Y - 40, 2.4)],
                'tide_wide': [(960, 540, 1.0), (1200, 600, 1.3)], 'q_tide': [(960, 560, 1.05)], 'meenu_wet': [fc('M', 2.4)], 'arjun_smile': [fc('A', 2.4)], 'fb_sherin': [(860, 640, 1.5), (900, 600, 1.1)]}[name]
        return d, cams
    if name.startswith('lineup'):
        foc = {'lineup_J': 'J', 'lineup_Z': 'Z', 'lineup_S': 'S'}.get(name)
        po = {'J': dict(expr='neutral', arm_r='hold', hold_prop='teaglass'), 'Z': dict(expr='neutral', arm_r='hold', hold_prop='brush'), 'S': dict(expr='smug', arm_l='hip')}
        def d(ctx): lineup_world(ctx, t, b, focus=foc, poses=po)
        return d, ([(960, 560, 1.0)] if not foc else [lineup_head_cam(foc, 2.4), lineup_head_cam(foc, 1.6)])
    if name == 'sherin_cu2':
        def d(ctx): lineup_world(ctx, t, b, focus='S', poses={'S': dict(expr='smug', arm_l='hip', arm_r='point')})
        return d, [lineup_head_cam('S', 2.5)]
    C = {
        'title': lambda c: title_card(c, t, lt_), 'code_card': lambda c: code_card(c, t, lt_), 'dial_card': lambda c: dial_card(c, t, lt_, 'show'), 'q_dial': lambda c: dial_card(c, t, lt_, 'q'),
        'dial_explain': lambda c: dial_card(c, t, lt_, 'e'), 'hands_card': lambda c: hands_card(c, t, lt_, 'all'), 'bennet_hands': lambda c: hands_card(c, t, lt_, 'bennet'),
        'notice_card': lambda c: notice_card(c, t, lt_, 'paper'), 'q_notice': lambda c: notice_card(c, t, lt_, 'q'), 'notice_explain': lambda c: notice_card(c, t, lt_, 'e'),
        'time_card': lambda c: time_card(c, t, lt_), 'tide_explain': lambda c: tide_card(c, t, lt_), 'recap': lambda c: recap_card(c, t, lt_), 'lie_tide': lambda c: lie_card(c, t, lt_),
        'money_card': lambda c: money_card(c, t, lt_), 'end_card': lambda c: end_card(c, t, lt_),
    }
    return C[name], None
