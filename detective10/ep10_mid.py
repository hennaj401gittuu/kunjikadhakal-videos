# ================================================================== episode 10 cast / props / worlds / cards
def ftext(ctx, s, x, y, size, col='#ffffff', maxw=1700, alpha=1.0, stroke=None, sw=None):
    while size > 14 and text_w(ctx, s, size) > maxw: size *= 0.93
    return text(ctx, s, x, y, size, col, alpha=alpha, stroke=stroke, sw=sw)

MARIAMMA = dict(name='MARIAMMA', h=0.84, sex='f', skin='#c99a70', hair='#d8d6d0', hairstyle='bun', stache=None, beard=None,
                top='saree', top_col='#f4ead0', shirt='#8a2a4a', bottom='saree', bot_col='#f4ead0', border='#c8962e', shoe='flat_sandal',
                hat=None, glasses='round', build=1.12)
CHACKO = dict(name='CHACKO', h=0.95, sex='m', skin='#bf8c64', hair='#e4e2dc', hairstyle='combed_grey', stache='thick_grey', beard='short',
              top='work', top_col='#dfe8ee', shirt='#dfe8ee', bottom='mundu', bot_col='#f4f1e8', border='#2a5a8a', shoe='chappal_blue',
              hat=None, glasses='round', build=1.0)
KURIACHAN = dict(name='KURIACHAN', h=0.92, sex='m', skin='#9a6440', hair='#4a4440', hairstyle='receding', stache='thick_grey', beard=None,
                 top='work', top_col='#d8782a', shirt='#d8782a', bottom='mundu', bot_col='#f4f1e8', border='#d8782a', shoe='chappal_blue',
                 hat=None, glasses=None, build=1.18, apron=True)
LEELA = dict(name='LEELA', h=0.86, sex='f', skin='#b87e54', hair='#120e0c', hairstyle='bun', stache=None, beard=None,
             top='kurta', top_col='#e8f0f8', shirt='#ffffff', bottom='churidar', bot_col='#4a9ad8', shoe='flat_sandal',
             hat=None, glasses=None, build=0.92, dupatta='#4a9ad8')
PAULSON = dict(name='PAULSON', h=1.0, sex='m', skin='#c8946a', hair='#15110e', hairstyle='short', stache='light', beard='short',
               top='blazer', top_col='#5a2a6a', shirt='#f0e8f4', tie='#d8a83a', bottom='trousers', bot_col='#2a2438', shoe='leather_black',
               hat=None, glasses=None, build=1.0)
SPEC.update({'A': ARJUN, 'M': MEENU, 'O': MARIAMMA, 'C': CHACKO, 'K': KURIACHAN, 'L': LEELA, 'S': PAULSON, 'P': POLICE,
             'g1': chars.RAJU, 'g2': chars.AMMINI, 'g3': chars.THOMAS, 'g4': chars.MAMMU, 'g5': chars.LATHA})
SE = 0.42; SI = 0.62; F = FLOOR + 10

_orig_torso = chars.torso
def my_torso(ctx, spec, g, pose, t):
    _orig_torso(ctx, spec, g, pose, t)
    hh = g['hh']
    if spec.get('apron'):
        ctx.move_to(-hh*0.38, g['sh'] + hh*0.4); ctx.line_to(hh*0.38, g['sh'] + hh*0.4); ctx.line_to(hh*0.66, g['wy'] - hh*0.1); ctx.line_to(hh*0.72, g['ky'] - hh*0.5)
        ctx.line_to(-hh*0.72, g['ky'] - hh*0.5); ctx.line_to(-hh*0.66, g['wy'] - hh*0.1); ctx.close_path(); ctx.set_source(lin(ctx, -hh*0.7, 0, hh*0.7, 0, [(0, '#ffffff'), (1, '#c8ccd8')])); ctx.fill_preserve(); outline(ctx, 2.2, 0.4)
        for sd in (-1, 1): ctx.move_to(sd*hh*0.36, g['sh'] + hh*0.42); ctx.line_to(sd*hh*0.42, g['sh']); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(hh*0.07); ctx.stroke()
        rrect(ctx, -hh*0.32, g['wy'] + hh*0.25, hh*0.64, hh*0.45, hh*0.06); ctx.set_source_rgba(0.6, 0.65, 0.75, 0.35); ctx.fill()
    if pose.get('neck'): necklace(ctx, 0, g['sh'] + hh*0.08, hh/250, t)
chars.torso = my_torso

# ------------------------------------------------------------------ props
def spark(ctx, x, y, r, a=1.0):
    if a <= 0.02 or r <= 0.1: return
    ctx.save(); ctx.translate(x, y); ctx.set_source_rgba(1, 1, 1, a)
    for k in range(2):
        ctx.move_to(0, -r); ctx.line_to(r*0.14, 0); ctx.line_to(0, r); ctx.line_to(-r*0.14, 0); ctx.close_path(); ctx.fill(); ctx.rotate(math.pi/2)
    ctx.restore()

def gem(ctx, x, y, r):
    ctx.save(); ctx.translate(x, y)
    pts = [(math.cos(k*math.pi/4 + math.pi/8)*r, math.sin(k*math.pi/4 + math.pi/8)*r) for k in range(8)]
    ctx.arc(0, 0, r*1.22, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d8d8e4')); ctx.fill()
    cols = ['#ffffff', '#bfe4ff', '#7ab8ea', '#d8f0ff', '#9ad0f4', '#ffffff', '#86c0ee', '#c8e8ff']
    for k in range(8):
        a, b_ = pts[k], pts[(k + 1) % 8]; ctx.move_to(0, 0); ctx.line_to(*a); ctx.line_to(*b_); ctx.close_path(); ctx.set_source_rgba(*hexc(cols[k])); ctx.fill()
    ctx.arc(0, 0, r*0.42, 0, 2*math.pi); ctx.set_source_rgba(0.94, 0.98, 1, 0.95); ctx.fill(); ctx.restore()

def necklace(ctx, x, y, s=1.0, t=0.0, sag=170, w=120):
    """diamond necklace hanging from (x +- w, y) with a tear-drop pendant"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    P = lambda u: (-w*math.cos(u*math.pi), sag*math.sin(u*math.pi))
    ctx.move_to(*P(0))
    for k in range(1, 31): ctx.line_to(*P(k/30))
    ctx.set_source_rgba(*hexc('#e8c860')); ctx.set_line_width(7); ctx.stroke()
    for k in range(1, 14):
        px, py = P(k/14); gem(ctx, px, py, 8 + 8*math.sin(k/14*math.pi))
    ctx.move_to(0, sag + 14); ctx.curve_to(40, sag + 60, 34, sag + 104, 0, sag + 106); ctx.curve_to(-34, sag + 104, -40, sag + 60, 0, sag + 14); ctx.set_source_rgba(*hexc('#e8c860')); ctx.fill()
    gem(ctx, 0, sag + 70, 24)
    for k in range(5):
        px, py = P((k + 1.5)/7); a = max(0, math.sin(t*3 + k*1.9)); spark(ctx, px, py, 34*a, a)
    spark(ctx, 8, sag + 62, 60*max(0, math.sin(t*2.2)), 0.95)
    ctx.restore()

def jewel_box(ctx, x, y, s=1.0, open_=1.0, full=True, t=0.0):
    """carved wooden jewel box, (x, y) = bottom centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 3, 130, 12); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    if open_ > 0.05:
        hh = 120*open_
        rrect(ctx, -112, -96 - hh, 224, hh + 12, 10); ctx.set_source(lin(ctx, 0, -96 - hh, 0, -90, [(0, '#7a3e1c'), (1, '#4a220c')])); ctx.fill()
        rrect(ctx, -98, -86 - hh, 196, max(4, hh - 4), 8); ctx.set_source(lin(ctx, 0, -86 - hh, 0, -90, [(0, '#b81e3a'), (1, '#6a0e20')])); ctx.fill()
    ctx.rectangle(-112, -92, 224, 92); ctx.set_source(lin(ctx, -112, 0, 112, 0, [(0, '#9a5a2c'), (0.5, '#7a3e1c'), (1, '#4a220c')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
    for k in range(5):
        ctx.save(); ctx.translate(-80 + k*40, -44); ctx.rotate(math.pi/4); ctx.rectangle(-11, -11, 22, 22); ctx.set_source_rgba(*hexc('#e0b050', 0.9)); ctx.fill(); ctx.restore()
    for yy in (-88, -10): ctx.rectangle(-112, yy, 224, 7); ctx.set_source(lin(ctx, -112, 0, 112, 0, BRASS)); ctx.fill()
    if open_ <= 0.05:
        rrect(ctx, -118, -116, 236, 30, 10); ctx.set_source(lin(ctx, 0, -116, 0, -86, [(0, '#a8662e'), (1, '#6a3414')])); ctx.fill(); rrect(ctx, -14, -100, 28, 30, 5); ctx.set_source(lin(ctx, -14, 0, 14, 0, BRASS)); ctx.fill()
    else:
        ellipse(ctx, 0, -92, 104, 13); ctx.set_source_rgba(*hexc('#8a1428' if full else '#5a0c1c')); ctx.fill()
        if full: necklace(ctx, 0, -158*open_ - 26, 0.62, t, sag=80, w=110)
    ctx.restore()

def note(ctx, x, y, s=1.0, col='#ffd23f', two=False, a=1.0):
    if a <= 0.02: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); c = hexc(col, a); ctx.set_source_rgba(*c); ctx.set_line_width(6)
    def head_(hx):
        ctx.save(); ctx.translate(hx, 0); ctx.rotate(-0.35); ellipse(ctx, 0, 0, 15, 11); ctx.restore(); ctx.fill(); ctx.move_to(hx + 12, -4); ctx.line_to(hx + 12, -62); ctx.stroke()
    head_(0)
    if two: head_(46); ctx.move_to(9, -62); ctx.line_to(61, -62); ctx.line_to(61, -48); ctx.line_to(9, -48); ctx.close_path(); ctx.fill()
    else: ctx.move_to(12, -62); ctx.curve_to(18, -44, 38, -44, 32, -20); ctx.stroke()
    ctx.restore()

def notes(ctx, x, y, t, s=1.0, n=5, col='#ffd23f', dirx=1):
    for k in range(n):
        u = (t*0.55 + k/n) % 1
        note(ctx, x + dirx*(30 + 200*u)*s, y - (40 + 130*u + 26*math.sin(u*7 + k))*s, (0.6 + 0.5*u)*s, col if k % 2 else '#7affd0', k % 2 == 0, min(1, u*5)*(1 - u)**0.6)

def parrot(ctx, x, y, s=1.0, t=0.0, sing=0.0, face=1):
    """rose-ringed parakeet on a perch; (x, y) = feet"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s*face, s); bob = math.sin(t*(9 if sing else 2))*(0.07 if sing else 0.025); ctx.rotate(bob)
    for dx, L, c in ((-8, 175, '#2a8a3a'), (4, 150, '#3aa8b8'), (12, 120, '#4ac85a')):     # tail
        ctx.move_to(-26 + dx, -30); ctx.curve_to(-44 + dx, 40, -50 + dx, L*0.8, -46 + dx, L); ctx.curve_to(-30 + dx, L*0.7, -8 + dx, 30, 0 + dx, -24); ctx.close_path(); ctx.set_source_rgba(*hexc(c)); ctx.fill()
    ctx.move_to(-6, -196); ctx.curve_to(50, -190, 66, -110, 46, -50); ctx.curve_to(34, -6, -16, 6, -36, -24); ctx.curve_to(-66, -76, -50, -160, -6, -196); ctx.close_path()
    ctx.set_source(rad(10, -130, 10, 130, [(0, hexc('#9af06a')), (0.55, hexc('#4ac84a')), (1, hexc('#1e7a30'))])); ctx.fill_preserve(); outline(ctx, 2.5, 0.4)
    ctx.move_to(-20, -150); ctx.curve_to(16, -130, 10, -60, -34, -6); ctx.curve_to(-62, -50, -58, -120, -20, -150); ctx.close_path(); ctx.set_source(lin(ctx, -60, 0, 14, 0, [(0, '#146a28'), (1, '#3ab04a')])); ctx.fill()
    for k in range(4): ctx.move_to(-46 + k*9, -110 + k*22); ctx.curve_to(-30 + k*8, -96 + k*22, -14 + k*4, -98 + k*22, -2 - k*3, -106 + k*22); ctx.set_source_rgba(0.04, 0.3, 0.1, 0.5); ctx.set_line_width(3); ctx.stroke()
    ctx.save(); ctx.translate(16, -206); ctx.rotate(-0.12*sing)                              # head
    ctx.arc(0, 0, 46, 0, 2*math.pi); ctx.set_source(rad(-8, -14, 4, 56, [(0, hexc('#b4ff80')), (0.6, hexc('#5ad04a')), (1, hexc('#2a9038'))])); ctx.fill_preserve(); outline(ctx, 2.5, 0.4)
    ctx.arc(0, 4, 45, 0.5, math.pi - 0.2); ctx.set_source_rgba(*hexc('#e84a7a')); ctx.set_line_width(8); ctx.stroke()
    op = 0.32*abs(math.sin(t*11))*sing + 0.02
    ctx.save(); ctx.translate(36, 6); ctx.rotate(op); ctx.move_to(0, 2); ctx.curve_to(14, 6, 18, 18, 6, 26); ctx.curve_to(-4, 22, -6, 10, 0, 2); ctx.set_source_rgba(*hexc('#a81e1e')); ctx.fill(); ctx.restore()
    ctx.save(); ctx.translate(34, 0); ctx.rotate(-op); ctx.move_to(-4, -18); ctx.curve_to(30, -20, 40, 6, 22, 30); ctx.curve_to(22, 12, 8, 6, -4, 10); ctx.close_path(); ctx.set_source(lin(ctx, 0, -18, 10, 28, [(0, '#ff6a5a'), (1, '#c8201e')])); ctx.fill_preserve(); outline(ctx, 2, 0.4); ctx.restore()
    ctx.arc(12, -10, 12, 0, 2*math.pi); ctx.set_source_rgba(1, 0.92, 0.75, 1); ctx.fill(); ctx.arc(14, -10, 7.5, 0, 2*math.pi); ctx.set_source_rgba(0.06, 0.04, 0.04, 1); ctx.fill(); ctx.arc(16, -13, 2.6, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ctx.restore()
    for dx in (-6, 18): ctx.move_to(dx, -8); ctx.line_to(dx, 6); ctx.set_source_rgba(*hexc('#b89a7a')); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()

def cage(ctx, x, y, s=1.0, t=0.0, sing=0.0, bars=1.0):
    """brass dome cage centred at (x, y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.save(); ctx.translate(0, -120); ctx.rotate(0.02*math.sin(t*1.7)); ctx.translate(0, 120)
    ctx.arc(0, 0, 112, math.pi, 2*math.pi); ctx.line_to(112, 100); ctx.line_to(-112, 100); ctx.close_path(); ctx.set_source_rgba(0.1, 0.1, 0.25, 0.18); ctx.fill()
    ctx.move_to(-100, 46); ctx.line_to(100, 46); ctx.set_source_rgba(*hexc('#8a5a2a')); ctx.set_line_width(9); ctx.stroke()
    parrot(ctx, -4, 44, 0.52, t, sing)
    ctx.set_line_width(3.2); ctx.set_source_rgba(*hexc('#e8c060', bars))
    for k in range(-4, 5):
        bx = k*27; top = -math.sqrt(max(0, 112**2 - bx**2)); ctx.move_to(bx, 100); ctx.curve_to(bx, 40, bx, top*0.4, bx*0.75, top); ctx.stroke()
    ctx.arc(0, 0, 112, math.pi, 2*math.pi); ctx.stroke(); ctx.move_to(-112, 0); ctx.line_to(-112, 100); ctx.move_to(112, 0); ctx.line_to(112, 100); ctx.stroke()
    for yy, h_ in ((-4, 9), (96, 20)): rrect(ctx, -118, yy, 236, h_, 5); ctx.set_source(lin(ctx, -118, 0, 118, 0, BRASS)); ctx.fill()
    ctx.arc(0, -122, 12, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f2cf6a')); ctx.set_line_width(5); ctx.stroke()
    ctx.restore(); ctx.restore()

def car(ctx, x, y, s=1.0, night=True):
    """maroon sedan, side view facing left; (x, y) = ground centre, 700 px long at s=1"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    col = '#a8243a' if not night else '#8a2036'
    ctx.move_to(-345, -70); ctx.curve_to(-350, -130, -300, -150, -200, -158); ctx.curve_to(-140, -235, -90, -252, 20, -252); ctx.curve_to(130, -252, 180, -210, 225, -164); ctx.curve_to(310, -158, 348, -140, 346, -70)
    ctx.curve_to(346, -48, 330, -42, 300, -42); ctx.line_to(-310, -42); ctx.curve_to(-336, -42, -345, -50, -345, -70); ctx.close_path()
    ctx.set_source(lin(ctx, 0, -252, 0, -42, [(0, lt(col, 0.3)), (0.4, col), (1, dk(col, 0.5))])); ctx.fill_preserve(); outline(ctx, 4, 0.6)
    for pts in (((-180, -162), (-125, -232), (-18, -238), (-18, -162)), ((4, -162), (4, -238), (110, -232), (196, -162))):
        ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path(); ctx.set_source(lin(ctx, 0, -238, 0, -162, [(0, '#6a88b8'), (1, '#1c2848')])); ctx.fill_preserve(); ctx.set_source_rgba(0.8, 0.82, 0.88, 0.8); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(-110, -166); ctx.line_to(-70, -234); ctx.line_to(-50, -234); ctx.line_to(-90, -166); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.22); ctx.fill()
    ctx.move_to(-7, -160); ctx.line_to(-7, -56); ctx.move_to(-190, -160); ctx.curve_to(-186, -100, -176, -70, -170, -56); ctx.move_to(200, -160); ctx.line_to(190, -90); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.set_line_width(3); ctx.stroke()
    for dx in (-40, 150): rrect(ctx, dx, -138, 40, 9, 4); ctx.set_source_rgba(0.85, 0.86, 0.9, 1); ctx.fill()
    ctx.move_to(-335, -112); ctx.curve_to(-100, -124, 120, -124, 338, -112); ctx.set_source_rgba(1, 1, 1, 0.3); ctx.set_line_width(4); ctx.stroke()
    ellipse(ctx, -322, -112, 20, 15); ctx.set_source_rgba(1, 0.96, 0.8, 1); ctx.fill(); rrect(ctx, 322, -128, 20, 34, 6); ctx.set_source_rgba(*hexc('#ff3a3a')); ctx.fill()
    for wx in (-215, 215):
        ctx.arc(wx, -50, 62, math.pi, 2*math.pi); ctx.set_source_rgba(0.05, 0.03, 0.05, 1); ctx.fill()
        ctx.arc(wx, -50, 50, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#16161c')); ctx.fill(); ctx.arc(wx, -50, 30, 0, 2*math.pi); ctx.set_source(rad(wx - 8, -60, 3, 34, [(0, hexc('#f0f2f8')), (1, hexc('#70747e'))])); ctx.fill()
        for k in range(5): a = k*1.256; ctx.move_to(wx, -50); ctx.line_to(wx + 27*math.cos(a), -50 + 27*math.sin(a)); ctx.set_source_rgba(0.2, 0.2, 0.25, 1); ctx.set_line_width(5); ctx.stroke()
    rnd = random.Random(4)
    for k in range(60): ctx.arc(rnd.uniform(-300, 300), rnd.uniform(-150, -60), rnd.uniform(1.5, 3.5), 0, 2*math.pi); ctx.set_source_rgba(0.85, 0.92, 1, 0.6); ctx.fill()
    ctx.restore()

def dry_patch(ctx, x, y, s=1.0, a=1.0):
    """dry ground below the car (light dusty brown), (x, y) = ground centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rn2 = random.Random(21); pts = []
    for k in range(40):
        an = k/40*2*math.pi; ex = 290*math.copysign(abs(math.cos(an))**0.35, math.cos(an)); ey = -12 + 23*math.copysign(abs(math.sin(an))**0.5, math.sin(an)); pts.append((ex + rn2.uniform(-9, 9), ey + rn2.uniform(-1.6, 1.6)))
    ctx.move_to(*pts[0]); [ctx.line_to(*p_) for p_ in pts[1:]]; ctx.close_path()
    ctx.set_source(lin(ctx, 0, -34, 0, 12, [(0, hexc('#8a6c48', a)), (1, hexc('#bc9868', a))])); ctx.fill()
    rnd = random.Random(8)
    for k in range(90): ellipse(ctx, rnd.uniform(-265, 265), rnd.uniform(-26, 5), rnd.uniform(2, 5), rnd.uniform(1, 2)); ctx.set_source_rgba(0.35, 0.22, 0.1, 0.4*a); ctx.fill()
    ctx.restore()

def uruli10(ctx, x, y, s=1.0, t=0.0, level=True, steam=True):
    """big bronze uruli with milk payasam; (x, y) = rim centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-170, 0); ctx.curve_to(-165, 110, 165, 110, 170, 0); ctx.close_path(); ctx.set_source(lin(ctx, -170, 0, 170, 0, [(0, '#5a3010'), (0.3, '#e0a050'), (0.6, '#b8702a'), (1, '#4a260c')])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
    ellipse(ctx, 0, 0, 178, 36); ctx.set_source(lin(ctx, -178, 0, 178, 0, BRASS)); ctx.fill()
    ellipse(ctx, 0, 1, 160, 28); ctx.set_source(lin(ctx, 0, -28, 0, 28, [(0, '#f8dcc0'), (1, '#fff4e4')] if level else [(0, '#4a260c'), (1, '#9a6028')])); ctx.fill()
    if level:
        for k in range(16): a = k*0.9 + t*0.6; r = 0.25 + 0.7*((k*37 % 17)/17); ellipse(ctx, 150*r*math.cos(a), 24*r*math.sin(a), 6, 3); ctx.set_source_rgba(*hexc(['#c8884a', '#8a3a1a', '#ffffff'][k % 3])); ctx.fill()
    for sx in (-1, 1): ctx.arc(sx*184, 6, 22, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#b8782a')); ctx.set_line_width(9); ctx.stroke()
    if steam:
        for k in range(5):
            u = (t*0.25 + k/5) % 1; ellipse(ctx, -90 + k*45 + 14*math.sin(u*6 + k), -30 - 170*u, 18 + 24*u, 14 + 20*u); ctx.set_source_rgba(1, 1, 1, 0.20*(1 - u)); ctx.fill()
    ctx.restore()

def phone10(ctx, x, y, s=1.0, t=0.0, ring=0.0, lab=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(0.06*math.sin(t*45)*ring)
    rrect(ctx, -110, -210, 220, 420, 30); ctx.set_source_rgba(0.06, 0.06, 0.09, 1); ctx.fill()
    rrect(ctx, -98, -190, 196, 380, 16); ctx.set_source(lin(ctx, 0, -190, 0, 190, [(0, '#3a2a8a'), (1, '#1a6a8a')])); ctx.fill()
    ctx.arc(0, -70, 46, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill(); note(ctx, -12, -46, 0.75, '#3a2a8a', True)
    if lab: ftext(ctx, lab, 0, 30, 30, '#ffffff', 180)
    for dx, c in ((-50, '#e8283a'), (50, '#2ad06a')): ctx.arc(dx, 128, 30, 0, 2*math.pi); ctx.set_source_rgba(*hexc(c)); ctx.fill()
    ctx.restore()

def umb_closed(ctx, x, y, L, f=1):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.06*f)
    ctx.move_to(0, -L*0.15); ctx.line_to(0, L*0.95); ctx.set_source_rgba(*hexc('#c8c8d0')); ctx.set_line_width(L*0.02); ctx.stroke()
    ctx.move_to(-L*0.03, 0); ctx.curve_to(-L*0.09, L*0.25, -L*0.05, L*0.7, 0, L*0.86); ctx.curve_to(L*0.05, L*0.7, L*0.09, L*0.25, L*0.03, 0); ctx.close_path(); ctx.set_source(lin(ctx, -L*0.08, 0, L*0.08, 0, [(0, '#2a3a6a'), (0.5, '#4a62a8'), (1, '#1a2444')])); ctx.fill()
    ctx.arc(L*0.06, -L*0.15, L*0.06, math.pi, 0.4); ctx.set_source_rgba(*hexc('#7a4420')); ctx.set_line_width(L*0.035); ctx.stroke(); ctx.restore()

def umb_open(ctx, x, y, R, p=1.0):
    """upturned open umbrella (inside visible), (x, y) = centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(max(0.15, p), 1)
    n = 8
    for k in range(n):
        a0, a1 = math.pi*k/n + math.pi, math.pi*(k + 1)/n + math.pi
        ctx.move_to(0, -R*0.1); ctx.line_to(R*math.cos(a0), R*0.82*math.sin(a0)); ctx.curve_to(R*1.02*math.cos(a0*0.7 + a1*0.3), R*0.86*math.sin(a0*0.7 + a1*0.3), R*1.02*math.cos(a0*0.3 + a1*0.7), R*0.86*math.sin(a0*0.3 + a1*0.7), R*math.cos(a1), R*0.82*math.sin(a1)); ctx.close_path()
        ctx.set_source_rgba(*hexc('#4a62a8' if k % 2 else '#34488a')); ctx.fill_preserve(); outline(ctx, 2.5, 0.35)
    ctx.move_to(0, -R*0.86); ctx.line_to(0, R*0.8); ctx.set_source_rgba(*hexc('#d0d0d8')); ctx.set_line_width(R*0.025); ctx.stroke()
    ctx.arc(-R*0.07, R*0.8, R*0.07, 0, math.pi); ctx.set_source_rgba(*hexc('#7a4420')); ctx.set_line_width(R*0.045); ctx.stroke(); ctx.restore()

BPT = ['8:15']
def bp_machine(ctx, x, y, s=1.0, rd='132/82', tm=None):
    tm = tm or BPT[0]
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -110, -120, 220, 120, 18); ctx.set_source(lin(ctx, 0, -120, 0, 0, [(0, '#ffffff'), (1, '#b8c4d0')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.4)
    rrect(ctx, -92, -106, 130, 82, 8); ctx.set_source_rgba(*hexc('#b8d8b0')); ctx.fill(); text(ctx, rd, -27, -66, 32, '#1a3a1a'); text(ctx, tm, -27, -34, 24, '#1a3a1a')
    ctx.arc(74, -66, 20, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2a7ad8')); ctx.fill(); ctx.move_to(-110, -40); ctx.curve_to(-190, -20, -180, 30, -240, 10); ctx.set_source_rgba(*hexc('#3a4048')); ctx.set_line_width(9); ctx.stroke(); ctx.restore()

_orig_prop = chars.draw_prop
def my_prop(ctx, prop, x, y, hh, f, side, t):
    if prop == 'umb': umb_closed(ctx, x, y, hh*2.6, f)
    elif prop == 'phone': phone10(ctx, x, y - hh*0.2, hh/480, t, 0)
    elif prop == 'phone_ring': phone10(ctx, x, y - hh*0.2, hh/420, t, 1); notes(ctx, x, y - hh*0.5, t, hh/190, 5, '#ffd23f', f)
    elif prop == 'ladle':
        a = t*2.6; ex, ey = x + f*hh*0.35 + hh*0.3*math.cos(a), y + hh*1.35 + hh*0.05*math.sin(a)
        ctx.move_to(x, y - hh*0.35); ctx.line_to(ex, ey); ctx.set_source_rgba(*hexc('#8a5a2a')); ctx.set_line_width(hh*0.10); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    elif prop == 'necklace': necklace(ctx, x + f*hh*0.35, y, hh/330, t)
    elif prop == 'boxhold': jewel_box(ctx, x, y + hh*0.2, hh/210, 1.0, False, t)
    elif prop == 'cup':
        ctx.move_to(x - hh*0.14, y - hh*0.3); ctx.line_to(x + hh*0.14, y - hh*0.3); ctx.line_to(x + hh*0.1, y + hh*0.08); ctx.line_to(x - hh*0.1, y + hh*0.08); ctx.close_path(); ctx.set_source(lin(ctx, x - hh*0.14, 0, x + hh*0.14, 0, [(0, '#8a8e98'), (0.4, '#f4f6fa'), (1, '#5a5e68')])); ctx.fill()
        ellipse(ctx, x, y - hh*0.3, hh*0.13, hh*0.035); ctx.set_source_rgba(*hexc('#fff0dc')); ctx.fill()
    elif prop == 'bp': bp_machine(ctx, x + f*hh*0.1, y + hh*0.3, hh/240)
    else: _orig_prop(ctx, prop, x, y, hh, f, side, t)
chars.draw_prop = my_prop

def stamp(ctx, lab, x=1740, y=90):
    w = text_w(ctx, lab, 34) + 40; x = min(x, W - w/2 - 30)
    rrect(ctx, x - w/2, y - 34, w, 62, 10); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.78); ctx.fill(); text(ctx, lab, x, y + 10, 34, '#ffd23f')

def sepia(ctx): ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.55, 0.38, 0.15, 0.32); ctx.fill()
def nightwash(ctx, a=0.45): ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.02, 0.04, 0.16, a); ctx.fill()

def people_draw(ctx, t, b, people, floor_default):
    for (k, x, y, s, po) in sorted(people, key=lambda p: (p[2] if p[2] is not None else floor_default, p[1])):
        pp = dict(face=1, expr='neutral'); pp.update(po); pp['talk'] = talk_of(b, k, t)
        human(ctx, x, y if y is not None else floor_default, s, SPEC[k], pp, t)

def panel(ctx, x, y, w_, h_, col='#24305a', edge='#1e6ae8'):
    rrect(ctx, x, y, w_, h_, 26); ctx.set_source(lin(ctx, 0, y, 0, y + h_, [(0, col), (1, dk(col, 0.45))])); ctx.fill_preserve(); ctx.set_source_rgba(*hexc(edge)); ctx.set_line_width(5); ctx.stroke()

def eye_icon(ctx, x, y, s=1.0):
    pass

# ------------------------------------------------------------------ worlds
def cake_table(ctx, t):
    ctx.move_to(800, 800); ctx.line_to(1130, 800); ctx.line_to(1160, 990); ctx.line_to(770, 990); ctx.close_path(); ctx.set_source(lin(ctx, 0, 800, 0, 990, [(0, '#ffffff'), (1, '#c0b8d0')])); ctx.fill()
    for k in range(7): ctx.move_to(815 + k*50, 806); ctx.line_to(800 + k*57, 988); ctx.set_source_rgba(0.4, 0.35, 0.55, 0.18); ctx.set_line_width(5); ctx.stroke()
    ellipse(ctx, 965, 800, 172, 20); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    for (w_, y0, h_, c) in ((190, 794, 66, '#f48aa8'), (130, 730, 54, '#fff0d8')):
        rrect(ctx, 965 - w_/2, y0 - h_, w_, h_, 10); ctx.set_source(lin(ctx, 965 - w_/2, 0, 965 + w_/2, 0, [(0, lt(c, 0.25)), (1, dk(c, 0.2))])); ctx.fill()
        ellipse(ctx, 965, y0 - h_, w_/2, 11); ctx.set_source_rgba(*hexc(lt(c, 0.45))); ctx.fill()
        for k in range(int(w_/22)): ctx.arc(965 - w_/2 + 12 + k*22, y0 - h_ + 10, 10, 0, math.pi); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
    for k in range(5):
        cx = 925 + k*20; ctx.rectangle(cx - 3, 644, 6, 30); ctx.set_source_rgba(*hexc(['#e8405a', '#3aa8e8', '#ffd23f', '#5ac86a', '#c05ae0'][k])); ctx.fill(); glow(ctx, cx, 636, 26, (1, 0.8, 0.4), 0.7); ellipse(ctx, cx, 636, 3.5, 8 + math.sin(t*9 + k)); ctx.set_source_rgba(1, 0.9, 0.5, 1); ctx.fill()

def hall_world(ctx, t, b, people=(), chair=None):
    bgs.paint(ctx, 'hall10'); fl = 0.5 + 0.5*math.sin(t*7) + 0.3*math.sin(t*13)
    glow(ctx, 960, 870, 330, (1, 0.55, 0.2), 0.12 + 0.07*fl); cake_table(ctx, t)
    if chair: wheelchair(ctx, chair[0], F, t, b, chair[1])
    people_draw(ctx, t, b, people, F)

def window_live(ctx, t, open_=True, rainy=False):
    x, y, w, h = WIN
    if rainy: ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip(); rain(ctx, t, 0.6, 300); ctx.restore()
    if open_:
        for sx in (-1, 1):
            x0 = x if sx < 0 else x + w
            ctx.move_to(x0, y); ctx.line_to(x0 + sx*110, y - 26); ctx.line_to(x0 + sx*110, y + h + 26); ctx.line_to(x0, y + h); ctx.close_path(); ctx.set_source(lin(ctx, x0, 0, x0 + sx*110, 0, [(0, '#b8ccd8'), (1, '#8aa4b8')])); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#f0e6d4')); ctx.set_line_width(12); ctx.stroke()
            ctx.move_to(x0, y + h/2); ctx.line_to(x0 + sx*110, y + h/2); ctx.set_line_width(8); ctx.stroke()
        for sx in (-1, 1):
            x0 = x - 20 if sx < 0 else x + w + 20; sw_ = 26*math.sin(t*2 + sx)
            ctx.move_to(x0, y - 34); ctx.line_to(x0 - sx*90, y - 34); ctx.curve_to(x0 - sx*(70) + sw_, y + h*0.4, x0 - sx*50 + sw_*1.6, y + h*0.7, x0 - sx*64 + sw_*2, y + h + 60); ctx.line_to(x0 + sx*16 + sw_, y + h + 60); ctx.close_path(); ctx.set_source(lin(ctx, x0 - 80, 0, x0 + 80, 0, [(0, hexc('#f8f0f8', 0.85)), (0.5, hexc('#d8c8e0', 0.85)), (1, hexc('#f8f0f8', 0.85))])); ctx.fill()
    else:
        ctx.rectangle(x, y, w, h); ctx.set_source_rgba(0.75, 0.88, 1, 0.14); ctx.fill()
        ctx.set_source_rgba(*hexc('#f0e6d4')); ctx.set_line_width(12); ctx.move_to(x + w/2, y); ctx.line_to(x + w/2, y + h); ctx.move_to(x, y + h/2); ctx.line_to(x + w, y + h/2); ctx.stroke()
        for sx in (-1, 1):
            x0 = x - 20 if sx < 0 else x + w + 20
            ctx.move_to(x0, y - 34); ctx.line_to(x0 - sx*110, y - 34); ctx.curve_to(x0 - sx*80, y + h*0.4, x0 - sx*30, y + h*0.6, x0 - sx*50, y + h + 60); ctx.line_to(x0 + sx*10, y + h + 60); ctx.close_path(); ctx.set_source_rgba(*hexc('#e8dcec', 0.92)); ctx.fill()
    ctx.rectangle(x - 70, y - 48, w + 140, 16); ctx.set_source(lin(ctx, 0, y - 48, 0, y - 32, BRASS)); ctx.fill()

def bed_world(ctx, t, b, people=(), box=None, win=True, sing=0.0, rainy=False):
    bgs.paint(ctx, 'bed10'); window_live(ctx, t, win, rainy)
    if box: jewel_box(ctx, BOXP[0], BOXP[1], 0.85, box[0], box[1], t)
    cage(ctx, CAGE[0], CAGE[1], 1.0, t, sing)
    if sing: notes(ctx, CAGE[0] + 60, CAGE[1] - 40, t, 0.9)
    people_draw(ctx, t, b, people, F)

def kit_world(ctx, t, b, people=()):
    bgs.paint(ctx, 'kit10'); fl = 0.5 + 0.5*math.sin(t*8); glow(ctx, 960, 890, 230, (1, 0.5, 0.15), 0.12 + 0.1*fl); uruli10(ctx, STOVE[0], STOVE[1] - 12, 0.95, t)
    people_draw(ctx, t, b, people, F)

def wheelchair(ctx, x, y, t, b, pose):
    """Chacko sitting in a wheelchair: upper body from chars, blanket + chair drawn over"""
    s = SI
    ctx.save(); ctx.rectangle(x - 260, 0, 520, y - 150); ctx.clip(); rrect(ctx, x - 92, y - 360, 184, 260, 22); ctx.set_source(lin(ctx, x - 92, 0, x + 92, 0, [(0, '#2a3a5a'), (1, '#141c30')])); ctx.fill()
    pp = dict(face=-1, expr='smile'); pp.update(pose); pp['talk'] = talk_of(b, 'C', t); human(ctx, x, y + 100, s, CHACKO, pp, t, shadow=False); ctx.restore()
    ellipse(ctx, x, y + 4, 150, 16); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    f = pp['face']
    ctx.move_to(x - f*86, y - 178); ctx.line_to(x + f*96, y - 182); ctx.curve_to(x + f*128, y - 170, x + f*120, y - 80, x + f*124, y - 34); ctx.line_to(x + f*44, y - 34); ctx.line_to(x + f*30, y - 110); ctx.line_to(x - f*86, y - 110); ctx.close_path()
    ctx.set_source(lin(ctx, x - 90, y - 180, x + 90, y - 40, [(0, '#b84a3a'), (0.5, '#d87a4a'), (1, '#7a2a22')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.45)
    for k in range(4): ctx.move_to(x - f*80 + f*k*52, y - 178); ctx.line_to(x - f*76 + f*k*52, y - 112); ctx.set_source_rgba(1, 0.9, 0.6, 0.4); ctx.set_line_width(5); ctx.stroke()
    rrect(ctx, x + f*84 - 44, y - 34, 88, 16, 6); ctx.set_source_rgba(*hexc('#4a3020')); ctx.fill()
    ctx.set_source_rgba(*hexc('#aab0bc')); ctx.set_line_width(9); ctx.move_to(x - f*96, y - 330); ctx.line_to(x - f*90, y - 100); ctx.line_to(x + f*70, y - 96); ctx.line_to(x + f*104, y - 20); ctx.move_to(x - f*94, y - 212); ctx.line_to(x + f*46, y - 212); ctx.stroke()
    for (wx, r) in ((x - f*40, 88), (x + f*104, 28)):
        ctx.arc(wx, y - r, r, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1a1a22')); ctx.set_line_width(11); ctx.stroke(); ctx.arc(wx, y - r, r - 8, 0, 2*math.pi); ctx.set_source_rgba(0.75, 0.78, 0.84, 0.9); ctx.set_line_width(3); ctx.stroke()
        for k in range(10): a = k*0.628; ctx.move_to(wx, y - r); ctx.line_to(wx + (r - 8)*math.cos(a), y - r + (r - 8)*math.sin(a)); ctx.set_line_width(1.6); ctx.stroke()

def up_world(ctx, t, b, people=(), chair=(1060, {}), rainy=True):
    bgs.paint(ctx, 'up10')
    if rainy: ctx.save(); ctx.rectangle(312, 270, 206, 270); ctx.clip(); rain(ctx, t, 0.5, 200); ctx.restore()
    wheelchair(ctx, chair[0], F, t, b, chair[1]); people_draw(ctx, t, b, people, F)

def yard_world(ctx, t, b, mode='wet', people=(), carp=True, dry=True, dim=False, torch=None, carx=None):
    bgs.paint(ctx, 'bung_' + mode)
    if carp:
        cx = carx or CARX
        if dry and not dim: dry_patch(ctx, cx, CARY, 1.0, 1.0 if b['sec'] in ('c4', 'rev') else 0.6)
        ellipse(ctx, cx, CARY - 8, 330, 20); ctx.set_source_rgba(0, 0, 0, 0.35 if dry else 0.5); ctx.fill()
        car(ctx, cx, CARY, 1.0)
        if dim: ctx.save(); ctx.rectangle(cx - 380, CARY - 280, 760, 310); ctx.clip(); ctx.rectangle(0, 0, W, H); ctx.set_source(rad(cx, CARY - 130, 150, 420, [(0, (0.03, 0.05, 0.13, 0.62)), (1, (0.03, 0.05, 0.13, 0.0))])); ctx.fill(); ctx.restore()
    people_draw(ctx, t, b, people, YARD)
    if torch:
        (x0, y0), (x1, y1) = torch; ctx.move_to(x0, y0); ctx.line_to(x1 + 60, y1 - 60); ctx.line_to(x1 + 320, y1 + 30); ctx.close_path(); ctx.set_source(lin(ctx, x0, y0, x1 + 250, y1, [(0, (1, 0.95, 0.7, 0.55)), (1, (1, 0.95, 0.7, 0.08))])); ctx.fill(); glow(ctx, x1 + 120, y1, 260, (1, 0.92, 0.65), 0.35)

LX = {'K': 480, 'L': 960, 'S': 1440}
LLAB = {'K': 'പാചകക്കാരൻ', 'L': 'നഴ്സ്', 'S': 'മരുമകൻ'}
LNAME = {'K': 'കുര്യച്ചൻ', 'L': 'ലീല', 'S': 'പോൾസൺ'}
ORDER = ('K', 'L', 'S')
def lineup_world(ctx, t, b, focus=None, poses=None):
    bgs.paint(ctx, 'lineup'); poses = poses or {}
    for k in ORDER:
        x = LX[k]; po = dict(face=1 if x <= 960 else -1, expr='neutral'); po.update(poses.get(k, {})); po['talk'] = talk_of(b, k, t)
        if focus and k != focus: ctx.push_group(); human(ctx, x, bgs.LINE_FLOOR, bgs.LINE_S, SPEC[k], po, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.45)
        else:
            if focus: glow(ctx, x, 600, 300, (1, 0.95, 0.75), 0.2)
            human(ctx, x, bgs.LINE_FLOOR, bgs.LINE_S, SPEC[k], po, t)
        rrect(ctx, x - 200, bgs.LINE_FLOOR + 8, 400, 70, 12); ctx.set_source_rgba(0.03, 0.03, 0.08, 0.9); ctx.fill(); ftext(ctx, LNAME[k] + ' – ' + LLAB[k], x, bgs.LINE_FLOOR + 54, 30, '#ffd23f', 380)
def lineup_head_cam(k, z=2.6): g = geo(SPEC[k]); return (LX[k], bgs.LINE_FLOOR + g['hc']*bgs.LINE_S + 80, z)

# ------------------------------------------------------------------ cards
def title_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_red'); glow(ctx, 480, 520, 460, (0.7, 0.85, 1), 0.35)
    q = back(prog(lt_, 0.1, 0.5)); necklace(ctx, 480, 330, 1.9*q + 0.001, t)
    text(ctx, '?', W/2 + 720, 880 + 12*math.sin(t*3), 190, '#ffd23f')
    ftext(ctx, 'ഡിറ്റക്ടീവ് അർജുൻ', W/2, 150, 50, '#f0c860', alpha=prog(lt_, 0.1, 0.4)); s = 1 + 0.03*sprog(lt_, 0, 3)
    ctx.save(); ctx.translate(W/2 + 330, 560); ctx.scale(s, s)
    for k, (tx, yy, sz, c) in enumerate((('ആരാണ്', 0, 100, '#ffffff'), ('വജ്രമാല', 160, 150, '#ffd23f'), ('മോഷ്ടിച്ചത്?', 300, 100, '#ffffff'))): ftext(ctx, tx, 0, yy, sz, c, 1000, alpha=prog(lt_, 0.2 + k*0.2, 0.3))
    ctx.restore()

def necklace_card(ctx, t, lt_, price):
    bgs.paint(ctx, 'card_blue'); glow(ctx, 620, 480, 520, (0.75, 0.88, 1), 0.4); necklace(ctx, 620, 250, 2.3*(back(prog(lt_, 0.05, 0.5)) if not price else 1) + 0.001, t)
    ftext(ctx, 'വജ്രമാല', 1340, 340, 100, '#ffd23f', 800, alpha=1 if price else prog(lt_, 0.3, 0.4)); ftext(ctx, '50 വർഷം മുൻപത്തെ സമ്മാനം', 1340, 450, 50, '#9ad0ff', 800, alpha=1 if price else prog(lt_, 0.7, 0.4))
    if price:
        sc = back(prog(lt_, 0.6, 0.4)) + 0.001; ctx.save(); ctx.translate(1340, 680); ctx.scale(sc, sc); rrect(ctx, -330, -110, 660, 190, 30); ctx.set_source_rgba(0.04, 0.24, 0.12, 0.95); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#2ad06a')); ctx.set_line_width(8); ctx.stroke(); ftext(ctx, '₹20 ലക്ഷം', 0, 35, 120, '#ffffff', 600); ctx.restore()

def bigmark(ctx, x, y, n, label, p, side=1, k=1.5):
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); marker(ctx, 0, 0, n, label, p, side); ctx.restore()

def foot(ctx, x, y, s, rot, col, a=0.9):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); ellipse(ctx, 0, 0, 22, 40); ctx.set_source_rgba(*hexc(col, a)); ctx.fill(); ellipse(ctx, 2, 62, 17, 20); ctx.fill(); ctx.restore()

def floor_panel(ctx, x, y, w_, h_, kind, t, p=1.0):
    """kind: out (mud + puddles) | dry (clean boards) | mud (boards with muddy prints) | wet (boards with rain water)"""
    if p <= 0.02: return
    ctx.save(); ctx.translate(x + w_/2, y + h_/2); s = back(clamp(p)); ctx.scale(s, s); ctx.translate(-w_/2, -h_/2); rrect(ctx, 0, 0, w_, h_, 22); ctx.save(); ctx.clip()
    rnd = random.Random(6)
    if kind == 'out':
        ctx.rectangle(0, 0, w_, h_); ctx.set_source(lin(ctx, 0, 0, 0, h_, [(0, '#3e2c20'), (1, '#6a4a30')])); ctx.fill()
        for k in range(160): ellipse(ctx, rnd.uniform(0, w_), rnd.uniform(0, h_), rnd.uniform(4, 16), rnd.uniform(2, 7)); ctx.set_source_rgba(0.1, 0.06, 0.03, 0.4); ctx.fill()
        for (px, py, rx, ry) in ((0.28, 0.3, 170, 44), (0.7, 0.55, 190, 52), (0.35, 0.82, 200, 46)):
            ellipse(ctx, w_*px, h_*py, rx, ry); ctx.set_source(lin(ctx, 0, h_*py - ry, 0, h_*py + ry, [(0, '#8aa4d8'), (1, '#2a3a6a')])); ctx.fill()
            for k in range(2): u = (t*0.7 + k*0.5 + px) % 1; ellipse(ctx, w_*px, h_*py, rx*0.7*u, ry*0.7*u); ctx.set_source_rgba(1, 1, 1, 0.6*(1 - u)); ctx.set_line_width(3); ctx.stroke()
    else:
        ctx.rectangle(0, 0, w_, h_); ctx.set_source(lin(ctx, 0, 0, w_, h_, [(0, '#b8804e'), (1, '#8a5630')])); ctx.fill()
        for k in range(7):
            ctx.move_to(0, k*h_/7); ctx.line_to(w_, k*h_/7); ctx.set_source_rgba(0.2, 0.1, 0.04, 0.6); ctx.set_line_width(4); ctx.stroke()
            for j in range(3): yy = (k + 0.3 + j*0.22)*h_/7; ctx.move_to(rnd.uniform(0, w_*0.4), yy); ctx.rel_curve_to(80, -5, 160, 6, rnd.uniform(220, 400), 0); ctx.set_source_rgba(0.25, 0.12, 0.05, 0.25); ctx.set_line_width(2); ctx.stroke()
        if kind == 'mud':
            for k in range(5): foot(ctx, w_*(0.16 + k*0.17), h_*(0.28 + 0.4*(k % 2)), 1.1, math.pi/2 + 0.1, '#3a2412')
        if kind == 'wet':
            for (px, py, rx, ry) in ((0.3, 0.3, 190, 60), (0.66, 0.62, 220, 74), (0.2, 0.8, 120, 36)): ellipse(ctx, w_*px, h_*py, rx, ry); ctx.set_source_rgba(0.55, 0.72, 0.95, 0.6); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(3); ctx.stroke()
        if kind == 'dry': spark(ctx, w_*0.72, h_*0.3, 46*max(0, math.sin(t*2)), 0.8); spark(ctx, w_*0.3, h_*0.66, 36*max(0, math.sin(t*2 + 2)), 0.8)
    ctx.restore(); rrect(ctx, 0, 0, w_, h_, 22); ctx.set_source_rgba(*hexc('#f0e6d4')); ctx.set_line_width(9); ctx.stroke(); ctx.restore()

def window_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card_blue')
    L, R = {'q': (('out', 'ജനലിനു പുറത്ത്: ചെളിയും വെള്ളവും', '#ffffff'), ('dry', 'അകത്തെ തറ: ഉണങ്ങിയത്, വൃത്തി', '#ffd23f')), 'e1': (('mud', 'ജനലിലൂടെ കയറിയാൽ', '#ff8a7a'), ('dry', 'ഇവിടെ: കാൽപ്പാട് ഇല്ല', '#2ad06a')), 'e2': (('wet', 'മഴയത്ത് തുറന്നിരുന്നെങ്കിൽ', '#ff8a7a'), ('dry', 'ഇവിടെ: തറ ഉണങ്ങിയത്', '#2ad06a'))}[mode]
    for (x, (k, lab, c), d) in ((120, L, 0.05), (1000, R, 0.3)): floor_panel(ctx, x, 250 if mode == 'q' else 215, 800, 530, k, t, prog(lt_, d, 0.4)); ftext(ctx, lab, x + 400, 860 if mode == 'q' else 835, 48, c, 800, alpha=prog(lt_, d + 0.2, 0.3))
    if mode != 'q': xmark(ctx, 820, 300, 48, prog(lt_, 1.2, 0.3)); tick(ctx, 1700, 300, 50, prog(lt_, 1.6, 0.3))
    if mode == 'e2': bigmark(ctx, 340, 135, 1, 'മഴ: 8:00 – 9:00', prog(lt_, 0.5, 0.3)); bigmark(ctx, 1080, 135, 2, 'ജനൽ തുറന്നത്: 9:00-ന് ശേഷം', prog(lt_, 2.8, 0.3))

def parrot_card(ctx, t, lt_, mode, b):
    bgs.paint(ctx, 'card_blue'); on = 1.0
    if mode == 'q' and not (b['tt0'] + 0.5 < t < b['tt0'] + 2.4 or b['tt0'] + 3.4 < t < b['tt0'] + 5.3): on = 0.0
    glow(ctx, 560, 560, 440, (1, 0.9, 0.5), 0.25)
    ctx.move_to(340, 800); ctx.line_to(790, 800); ctx.set_source_rgba(*hexc('#8a5a2a')); ctx.set_line_width(22); ctx.stroke()
    parrot(ctx, 560, 792, 2.1, t, on); 
    if on: notes(ctx, 700, 420, t, 1.5, 6)
    if mode == 'q':
        ftext(ctx, '?', 1450, 700 + 14*math.sin(t*3), 420, '#ffd23f')
    else:
        q = back(prog(lt_, 1.0, 0.4)); ctx.save(); ctx.translate(1420, 520); ctx.scale(q + 0.001, q + 0.001); phone10(ctx, 0, 0, 1.45, t, 1); notes(ctx, -120, -120, t, 1.3, 5, '#ffd23f', -1); ctx.restore()
        ftext(ctx, '=', 1060, 560, 160, '#2ad06a', alpha=prog(lt_, 1.6, 0.3))

def tlx(m): return 220 + (m - 450)/(590 - 450)*1480     # minutes: 7:30 PM = 450 .. 9:50 = 590
def timeline_card(ctx, t, lt_, mode='one'):
    bgs.paint(ctx, 'card'); y = 600
    ctx.rectangle(tlx(450), y - 14, tlx(590) - tlx(450), 28); ctx.set_source_rgba(0.3, 0.32, 0.45, 1); ctx.fill()
    for m in (450, 480, 510, 540, 570): ctx.rectangle(tlx(m) - 2, y - 28, 4, 56); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill(); text(ctx, f'{m//60}:{m % 60:02d}', tlx(m), y + 80, 36, '#ffffff')
    q = prog(lt_, 0.3, 0.4); rrect(ctx, tlx(480), y - 40, (tlx(570) - tlx(480))*q, 80, 12); ctx.set_source_rgba(*hexc('#ffd23f', 0.85)); ctx.fill()
    necklace(ctx, tlx(480), 300, 0.62, t); ftext(ctx, 'മാല പെട്ടിയിൽ', tlx(480), 250, 40, '#2ad06a', 380)
    jewel_box(ctx, tlx(570), 480, 0.85, 1.0, False); ftext(ctx, 'പെട്ടി കാലി!', tlx(570), 250, 40, '#ff6a6a', 380)
    ftext(ctx, 'മോഷണം: രാത്രി 8:00 – 9:30', (tlx(480) + tlx(570))/2, 790, 60, '#ffd23f', 1200, alpha=prog(lt_, 0.8, 0.3)); ftext(ctx, 'അയൽക്കാരും അമ്മച്ചിയും: ഹാളിൽ', 960, 900, 46, '#ffffff', 1300, alpha=prog(lt_, 1.4, 0.3))

def who_card(ctx, t, lt_, b, keys, crossed=None, qmark=(), title=None):
    bgs.paint(ctx, 'card'); n = len(keys); crossed = crossed or {}
    for i, k in enumerate(keys):
        x = W/2 + (i - (n - 1)/2)*460; q = prog(lt_, 0.1 + i*0.25, 0.4); glow(ctx, x, 560, 260, (1, 0.9, 0.6), 0.18*q)
        if k in crossed: ctx.push_group()
        human(ctx, x, 930, 0.76, SPEC[k], dict(face=1 if x < W/2 else -1, expr='scared' if k in qmark else 'neutral'), t)
        if k in crossed: ctx.pop_group_to_source(); ctx.paint_with_alpha(0.35)
        rrect(ctx, x - 190, 950, 380, 96, 14); ctx.set_source_rgba(0.05, 0.05, 0.12, 0.9); ctx.fill(); text(ctx, LNAME[k], x, 992, 36, '#ffffff'); ftext(ctx, LLAB[k], x, 1032, 28, '#ffd23f', 360)
        if k in crossed: xmark(ctx, x, 560, 120, crossed[k])
    if title: ftext(ctx, title, W/2, 130, 60, '#ffffff', 1600)

def pot_bottom(ctx, x, y, r, burnt, t, p=1.0):
    if p <= 0.02: return
    ctx.save(); ctx.translate(x, y); s = back(clamp(p)); ctx.scale(s, s)
    ctx.arc(0, 0, r*1.1, 0, 2*math.pi); ctx.set_source(lin(ctx, -r, -r, r, r, BRASS)); ctx.fill(); ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source(rad(0, -r*0.2, r*0.1, r*1.1, [(0, hexc('#fff6e8')), (0.7, hexc('#fbe2c4')), (1, hexc('#d8a878'))])); ctx.fill()
    ctx.save(); ctx.arc(0, 0, r, 0, 2*math.pi); ctx.clip()
    ctx.arc(0, 0, r*0.62, 0, 2*math.pi); ctx.set_source(rad(-r*0.2, -r*0.2, 4, r*0.7, [(0, hexc('#f6cf86')), (1, hexc('#b8782e'))])); ctx.fill()
    if burnt:
        rnd = random.Random(3)
        for k in range(70): a, rr = rnd.uniform(0, 6.28), r*0.6*math.sqrt(rnd.random()); ellipse(ctx, rr*math.cos(a), rr*math.sin(a), rnd.uniform(10, 34), rnd.uniform(8, 24)); ctx.set_source_rgba(0.10, 0.05, 0.03, 0.55); ctx.fill()
        for k in range(5): u = (t*0.3 + k/5) % 1; ellipse(ctx, -60 + k*30, -r*0.9*u, 26 + 30*u, 20 + 24*u); ctx.set_source_rgba(0.2, 0.2, 0.22, 0.35*(1 - u)); ctx.fill()
    else: spark(ctx, -r*0.2, -r*0.22, 60*max(0, math.sin(t*2)), 0.95); spark(ctx, r*0.25, r*0.2, 40*max(0, math.sin(t*2 + 1.8)), 0.9)
    for k in range(12): a = k*2.4; ellipse(ctx, r*0.8*math.cos(a), r*0.8*math.sin(a), 9, 6); ctx.set_source_rgba(*hexc(['#c8884a', '#8a3a1a'][k % 2])); ctx.fill()
    ctx.restore()
    ctx.move_to(r*0.15, r*0.1); ctx.line_to(r*1.35, -r*0.95); ctx.set_source_rgba(*hexc('#8a5a2a')); ctx.set_line_width(r*0.1); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke(); ctx.save(); ctx.translate(r*0.1, r*0.14); ctx.rotate(-0.7); ellipse(ctx, 0, 0, r*0.2, r*0.12); ctx.restore(); ctx.set_source_rgba(*hexc('#a8703a')); ctx.fill(); ctx.restore()

def uruli_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card')
    if mode in ('show', 'q'):
        pot_bottom(ctx, 960, 560, 300, False, t, prog(lt_, 0.05, 0.4)); bigmark(ctx, 590, 420, 1, 'കരിഞ്ഞിട്ടില്ല', prog(lt_, 0.7, 0.3), -1, 1.8)
        if mode == 'show': ftext(ctx, 'ഉരുളിയുടെ അടി', 960, 130, 60, '#ffffff', 1200, alpha=prog(lt_, 0.2, 0.3))
    else:
        pot_bottom(ctx, 520, 470, 240, True, t, prog(lt_, 0.1, 0.4)); pot_bottom(ctx, 1400, 470, 240, False, t, prog(lt_, 0.4, 0.4) if mode == 'e1' else 1)
        ftext(ctx, 'ഇളക്കാതിരുന്നാൽ: കരിയും', 520, 820, 50, '#ff8a7a', 800, alpha=prog(lt_, 0.4, 0.3)); ftext(ctx, 'ഇവിടെ: ഒട്ടും കരിഞ്ഞിട്ടില്ല', 1400, 820, 50, '#2ad06a', 800, alpha=prog(lt_, 0.7, 0.3)); xmark(ctx, 760, 230, 46, prog(lt_, 1.0, 0.3)); tick(ctx, 1640, 230, 48, prog(lt_, 1.3, 0.3))
        if mode == 'e1': ftext(ctx, '8:00 – 9:30: നിർത്താതെ ഇളക്കി', 960, 1000, 50, '#ffd23f', 1400, alpha=prog(lt_, 2.6, 0.3))

def bp_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card_blue'); bp_machine(ctx, 480, 660, 2.7, '130/80', '9:30')
    x, y, w_ = 960, 170, 800; rrect(ctx, x, y, w_, 720, 20); ctx.set_source_rgba(0.97, 0.98, 0.95, 1); ctx.fill(); ftext(ctx, 'ചാക്കോച്ചന്റെ അളവുകൾ', x + w_/2, y + 70, 46, '#1a3a6a', w_ - 60)
    for i, (tm, rd) in enumerate((('8:00', '134/82'), ('8:15', '132/82'), ('8:30', '131/80'), ('8:45', '130/81'), ('9:00', '132/80'), ('9:15', '131/81'), ('9:30', '130/80'))):
        yy = y + 140 + i*80; q = prog(lt_, 0.2 + i*0.18, 0.2)
        if mode == 'two': rrect(ctx, x + 30, yy - 48, w_ - 60, 70, 10); ctx.set_source_rgba(0.16, 0.8, 0.4, 0.25*q); ctx.fill(); tick(ctx, x + w_ - 90, yy - 14, 22, q)
        text(ctx, tm, x + 170, yy, 44, '#1a1a3a', alpha=1 if mode == 'two' else q); text(ctx, rd, x + 440, yy, 44, '#c8302a', alpha=1 if mode == 'two' else q)

def car_card(ctx, t, lt_, mode):
    """close-up: the car on a wet yard, dry light patch below"""
    if mode in ('under', 'q', 'e1'):
        ctx.rectangle(0, 0, W, H); ctx.set_source(lin(ctx, 0, 0, 0, 640, [(0, '#0a1230'), (1, '#1c2c54')])); ctx.fill()
        ctx.rectangle(0, 620, W, H); ctx.set_source(lin(ctx, 0, 620, 0, H, [(0, '#2a2632'), (1, '#3c3034')])); ctx.fill()
        rnd = random.Random(12)
        for k in range(26):
            px, py = rnd.uniform(0, W), rnd.uniform(650, 1060); rx = rnd.uniform(60, 190)
            ellipse(ctx, px, py, rx, rx*0.14); ctx.set_source(lin(ctx, 0, py - rx*0.14, 0, py + rx*0.14, [(0, '#7a92c8'), (1, '#2a3660')])); ctx.fill()
        dry_patch(ctx, 960, 800, 2.1)
        ctx.save(); ctx.translate(960, 800); ctx.scale(2.1, 1.0); ellipse(ctx, 0, -30, 300, 26); ctx.restore(); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill(); car(ctx, 960, 790, 2.1)
        glow(ctx, 760, 830, 560, (1, 0.93, 0.65), 0.28); ctx.move_to(-20, 560); ctx.line_to(700, 740); ctx.line_to(1500, 870); ctx.line_to(-20, 660); ctx.close_path(); ctx.set_source_rgba(1, 0.95, 0.7, 0.16); ctx.fill()
        if mode in ('under',): pass
        if mode == 'e1':
            bigmark(ctx, 180, 985, 1, 'ചുറ്റും: നനവ്', prog(lt_, 0.2, 0.3), 1, 1.7); bigmark(ctx, 800, 895, 2, 'കാറിന്റെ അടിയിൽ: ഉണങ്ങിയ മണ്ണ്', prog(lt_, 1.4, 0.3), 1, 1.7)
    else:
        bgs.paint(ctx, 'card_blue')
        for i, (x, dry, lab, c) in enumerate(((120, False, 'മഴയ്ക്ക് ശേഷം വന്നാൽ', '#ff8a7a'), (1000, True, 'മഴയ്ക്ക് മുൻപ് വന്നാൽ', '#2ad06a'))):
            q = prog(lt_, 0.1 + i*0.5, 0.4)
            if q <= 0.02: continue
            ctx.save(); ctx.translate(x + 400, 410); ctx.scale(back(q), back(q)); rrect(ctx, -400, -290, 800, 580, 24); ctx.save(); ctx.clip()
            ctx.rectangle(-400, -290, 800, 580); ctx.set_source(lin(ctx, 0, -290, 0, 290, [(0, '#2c2834'), (1, '#443640')])); ctx.fill(); rnd = random.Random(5)
            for k in range(22): px, py, rx = rnd.uniform(-400, 400), rnd.uniform(-280, 280), rnd.uniform(40, 120); ellipse(ctx, px, py, rx, rx*0.4); ctx.set_source_rgba(0.45, 0.57, 0.85, 0.5); ctx.fill()
            if dry:
                rrect(ctx, -270, -80, 540, 240, 40); ctx.set_source(lin(ctx, 0, -80, 0, 160, [(0, '#c8a070'), (1, '#e0bc88')])); ctx.fill(); [(ellipse(ctx, rnd.uniform(-250, 250), rnd.uniform(-66, 146), 5, 3), ctx.set_source_rgba(0.4, 0.25, 0.1, 0.45), ctx.fill()) for k in range(70)]
            # car from above, slid up to show the ground below
            up = -40*prog(lt_, 1.2, 0.8) - 60; ctx.save(); ctx.translate(0, up - 30)
            rrect(ctx, -260, -100, 520, 200, 70); ctx.set_source(lin(ctx, 0, -100, 0, 100, [(0, '#c83a52'), (1, '#6a1426')])); ctx.fill_preserve(); outline(ctx, 4, 0.5); rrect(ctx, -120, -84, 250, 168, 40); ctx.set_source(lin(ctx, 0, -84, 0, 84, [(0, '#d84a62'), (1, '#8a2036')])); ctx.fill()
            for (a, w2) in ((-152, 40), (130, 34)): rrect(ctx, a, -74, w2, 148, 14); ctx.set_source_rgba(*hexc('#23304e')); ctx.fill()
            ctx.restore(); ctx.restore(); rrect(ctx, -400, -290, 800, 580, 24); ctx.set_source_rgba(*hexc(c)); ctx.set_line_width(9); ctx.stroke(); ctx.restore()
            ftext(ctx, lab, x + 400, 770, 50, '#ffffff', 780, alpha=q); ftext(ctx, 'അടിയിൽ: ഉണങ്ങിയത്' if dry else 'അടിയിലും: നനവ്', x + 400, 840, 46, c, 780, alpha=q)

def recap_card(ctx, t, lt_, hl=None):
    bgs.paint(ctx, 'card')
    tiles = [('തുറന്ന ജനൽ, ഉണങ്ങിയ തറ', 'ജനലിലൂടെ വന്നിട്ടില്ല'), ('തത്തയുടെ പാട്ട്', 'കള്ളന്റെ ഫോൺ ഈണം'), ('കരിയാത്ത പായസം', 'നിർത്താതെ ഇളക്കി'), ('കാറിന്റെ അടിയിൽ', 'ഉണങ്ങിയ മണ്ണ്')]
    for i, (a, b2) in enumerate(tiles):
        x = 140 + (i % 2)*840; y = 250 + (i//2)*325; q = prog(lt_, 0.1 + i*0.2, 0.3); on = hl is None or hl == i
        panel(ctx, x, y, 800, 300, '#24305a' if on else '#1a1a2a', '#ffd23f' if hl == i else '#1e6ae8'); cx, cy = x + 200, y + 165
        if i == 0: floor_panel(ctx, x + 80, y + 80, 240, 180, 'dry', t, 1)
        elif i == 1: parrot(ctx, cx, cy + 50, 0.66, t, 1.0); notes(ctx, cx + 40, cy - 40, t, 0.5, 4)
        elif i == 2: pot_bottom(ctx, cx, cy, 100, False, t, 1)
        else: dry_patch(ctx, cx + 10, cy + 60, 0.45); car(ctx, cx + 10, cy + 58, 0.45)
        marker(ctx, x + 50, y + 50, i + 1, None, q); ftext(ctx, a, x + 575, y + 135, 40, '#ffffff' if on else '#888899', 410, alpha=q); ftext(ctx, b2, x + 575, y + 210, 44, '#ffd23f' if on else '#777788', 410, alpha=q)

def plan_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_red'); ftext(ctx, 'പോൾസന്റെ പദ്ധതി', 960, 120, 64, '#ffd23f', 1400)
    for i, (tm, lab) in enumerate((('7:50', 'കാർ നിർത്തി, ഒളിച്ചു കയറി'), ('8 – 9', 'മാല എടുത്തു'), ('9:05', 'ജനൽ തുറന്നിട്ടു'), ('9:20', 'മുൻവാതിലിൽ മുട്ടി'))):
        q = prog(lt_, 0.1 + i*0.5, 0.35); x = 90 + i*440
        if q <= 0.02: continue
        ctx.save(); ctx.translate(x + 205, 540); ctx.scale(back(q), back(q)); panel(ctx, -205, -280, 410, 560, '#3a1a34', '#ffd23f')
        if i == 0: car(ctx, 0, 60, 0.5)
        elif i == 1: necklace(ctx, 0, -130, 0.85, t)
        elif i == 2:
            ctx.rectangle(-70, -130, 140, 180); ctx.set_source(lin(ctx, 0, -130, 0, 50, [(0, '#0a1430'), (1, '#2a4070')])); ctx.fill(); ctx.set_source_rgba(*hexc('#f0e6d4')); ctx.set_line_width(10); ctx.rectangle(-70, -130, 140, 180); ctx.stroke()
            for sx in (-1, 1): ctx.move_to(sx*70, -130); ctx.line_to(sx*128, -146); ctx.line_to(sx*128, 66); ctx.line_to(sx*70, 50); ctx.close_path(); ctx.set_source_rgba(*hexc('#8aa4b8')); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#f0e6d4')); ctx.set_line_width(7); ctx.stroke()
        else: ctx.save(); ctx.rectangle(-190, -190, 380, 260); ctx.clip(); human(ctx, 0, 330, 0.6, PAULSON, dict(face=1, expr='smug', arm_r='wave'), t); ctx.restore()
        text(ctx, tm, 0, -210, 60, '#ffffff'); ftext(ctx, lab, 0, 180, 40, '#ffd23f', 370); ctx.restore()

def ring_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue'); phone10(ctx, 480, 540, 1.5, t, 1, 'മീനു'); notes(ctx, 620, 380, t, 1.4, 6)
    ctx.move_to(1180, 820); ctx.line_to(1640, 820); ctx.set_source_rgba(*hexc('#8a5a2a')); ctx.set_line_width(22); ctx.stroke(); parrot(ctx, 1420, 812, 2.0, t, 1.0, -1); notes(ctx, 1290, 440, t + 0.4, 1.4, 6, '#7affd0', -1)
    s = 1 + 0.05*math.sin(t*6); ctx.save(); ctx.translate(960, 600); ctx.scale(s, s); ftext(ctx, 'ഒരേ ഈണം!', 0, 0, 90, '#ffd23f', 520); ctx.restore()

def umbrella_card(ctx, t, lt_):
    bgs.paint(ctx, 'card'); glow(ctx, 960, 560, 620, (0.75, 0.88, 1), 0.3); umb_open(ctx, 960, 470, 520, sprog(lt_, 0.0, 0.6)); p = sprog(lt_, 0.5, 0.7)
    necklace(ctx, 960, lerp(140, 520, p), 1.5, t); ftext(ctx, 'കുടയ്ക്കുള്ളിൽ വജ്രമാല!', 960, 1030, 62, '#ffd23f', 1500, alpha=prog(lt_, 1.1, 0.3))

def end_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue'); necklace(ctx, 960, 770, 0.8, t)
    human(ctx, 230, 1040, 0.95, ARJUN, dict(face=1, expr='smile', arm_r='wave'), t); human(ctx, 1640, 1040, 0.95, MEENU, dict(face=-1, expr='laugh', arm_l='chips', arm_r='eat'), t)
    ftext(ctx, 'നിങ്ങൾ കള്ളനെ കണ്ടുപിടിച്ചോ?', W/2, 220, 70, '#ffffff', 1100, alpha=prog(lt_, 0.1, 0.4)); ftext(ctx, 'ഉത്തരം കമന്റ് ചെയ്യൂ!', W/2, 330, 58, '#ffd23f', 1100, alpha=prog(lt_, 0.6, 0.4))
    q = prog(lt_, 2.5, 0.4); pp = 1 + 0.05*math.sin(t*6); ctx.save(); ctx.translate(W/2, 490); ctx.scale(back(q)*pp + 0.001, back(q)*pp + 0.001); rrect(ctx, -330, -70, 660, 140, 70); ctx.set_source_rgba(*hexc('#e62117')); ctx.fill()
    ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(66); e = ctx.text_extents('SUBSCRIBE'); ctx.move_to(-e.width/2 - e.x_bearing, 24); ctx.set_source_rgba(1, 1, 1, 1); ctx.show_text('SUBSCRIBE'); ctx.restore()
    ftext(ctx, 'കൂടുതൽ രഹസ്യങ്ങൾക്ക്', W/2, 650, 50, '#ffffff', 1000, alpha=q)

# ------------------------------------------------------------------ shots
def sub_index(lt_, dur, n_sub): return min(n_sub - 1, int(lt_/(dur/n_sub)))
def fcam(k, x, z=3.0, floor=F, s=SI, dy=40): g = geo(SPEC[k]); return (x, floor + g['hc']*s + dy*(3.0/z), z)
def wk(p): return 0.6 if 0 < p < 1 else 0

YARD_SHOTS = ('bung_eve', 'bung_eve2', 'bung_rain', 'rain_replay', 'bung_wet', 'paul_door', 'arrive_out', 'meenu_yard', 'meenu_yard_cu', 'yard_wide', 'yard_ground', 'torch_car', 'police_away', 'fb_paul')
HALL_SHOTS = ('party_wide', 'owner_party', 'owner_party_cu', 'necklace_cu', 'paul_hall', 'paul_cu', 'paul_greet', 'paul_phone', 'arrive_hall', 'meenu_hall', 'meenu_hall_cu', 'arjun_cu', 'point_wide', 'paul_shock', 'paul_angry',
              'meenu_call', 'ring_paul', 'arjun_point_cu', 'umbrella_shot', 'paul_confess', 'chacko_gift', 'owner_neck_cu', 'owner_happy', 'end_group')
BED_SHOTS = ('owner_box', 'box_cu', 'parrot_wide', 'parrot_cu', 'owner_room', 'box_empty', 'owner_shock', 'bed_arrive', 'window_cu', 'owner_cu', 'mud_cu', 'floor_cu', 'meenu_bed', 'meenu_bed_cu', 'arjun_bed', 'parrot_sing', 'owner_parrot',
             'meenu_parrot', 'steal', 'parrot_chips', 'meenu_end', 'meenu_end_cu', 'arjun_laugh')
KIT_SHOTS = ('kitchen_wide', 'cook_cu', 'fb_cook', 'kitchen_arjun', 'uruli_cu', 'meenu_kitchen', 'meenu_kit_cu', 'sneak')
UP_SHOTS = ('up_wide', 'leela_cu', 'fb_leela', 'leela_machine')

def shot(name, b, t, lt_, dur):
    sec = b['sec']; bt = t - b['t0']
    mp = dict(arm_l='chips', arm_r='eat' if b.get('meenu_eat') else 'down', expr='smile' if b['spk'] == 'M' else 'neutral'); ap = dict(arm_l='notebook', arm_r='write' if b['spk'] != 'A' else 'chin', expr='think')
    # ----- outside
    if name in YARD_SHOTS:
        mode = 'wet'; people = []; carp = True; dim = False; fl = False; st = None; tor = None; rn = False; carx = None; dry = True; Y = YARD
        if name in ('bung_eve', 'bung_eve2'): mode = 'eve'; carp = False; st = 'വാഗമൺ' if name == 'bung_eve' else None
        if name in ('bung_rain', 'rain_replay'): mode = 'night'; rn = True; dim = name == 'bung_rain'; st = 'രാത്രി 8:00'
        if name == 'bung_wet': st = 'രാത്രി 9:00'
        if name in ('paul_door', 'fb_paul'):
            p = prog(lt_, 0.1, 2.2); people = [('S', lerp(930, 700, p), Y - 40, SE, dict(face=-1, walk=wk(p), arm_l='up' if p >= 1 else 'down', arm_r='hold', hold_prop='umb'))]; st = 'രാത്രി 9:20'
            if name == 'fb_paul': fl = True; st = None
        if name == 'arrive_out': p = prog(lt_, 0, 3.0); people = [('A', lerp(60, 520, p), Y, SE, dict(face=1, walk=wk(p))), ('M', lerp(-70, 390, p), Y + 6, SE, dict(face=1, walk=wk(p), arm_l='chips', arm_r='eat'))]
        if name in ('meenu_yard', 'meenu_yard_cu'): people = [('M', 900, Y + 6, SE, dict(mp, face=1, expr='shock' if name.endswith('cu') else 'think')), ('A', 1060, Y, SE, dict(face=-1 if name == 'meenu_yard' else 1, arm_l='hip', expr='neutral' if name == 'meenu_yard' else 'smug'))]
        if name in ('yard_wide', 'yard_ground'): p = prog(lt_, 0, 2.5); people = [('A', lerp(720, 960, p), Y, SE, dict(face=1, walk=wk(p))), ('M', lerp(600, 830, p), Y + 6, SE, dict(mp, face=1, walk=wk(p)))]
        if name == 'torch_car': people = [('A', 900, Y, SE, dict(face=1, arm_r='torch', arm_l='hip', look=(0.4, 0.8), expr='think')), ('M', 740, Y + 6, SE, dict(mp, face=1))]; tor = ((1092, 716), (1230, 1000))
        if name == 'police_away':
            p = prog(lt_, 0.2, 3.4); people = [('P', lerp(1010, 420, p), Y + 10, SE, dict(face=-1, walk=wk(p))), ('S', lerp(900, 310, p), Y + 10, SE, dict(face=-1, expr='sad', arm_l='cuffed', arm_r='cuffed', walk=wk(p), look=(0, 0.8))), ('A', 1180, Y, SE, dict(face=-1, arm_l='hip')), ('M', 1310, Y + 6, SE, dict(mp, face=-1, expr='smile'))]
        def d(ctx):
            yard_world(ctx, t, b, mode, people, carp, dry, dim, tor, carx)
            if rn: rain(ctx, t, 0.5, 320); 
            if name == 'bung_rain' and 0.25 < (lt_ % 2.6) < 0.36: ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.8, 0.88, 1, 0.35); ctx.fill()
            if name == 'rain_replay': q = prog(lt_, 0.9, 0.4); ellipse(ctx, CARX, CARY - 125, 410, 190); ctx.set_source_rgba(*hexc('#ff3a3a', q)); ctx.set_line_width(12); ctx.stroke(); marker(ctx, CARX - 60, CARY - 360, 1, 'പോൾസന്റെ കാർ!', q)
            if fl: sepia(ctx); stamp(ctx, 'പോൾസൺ പറഞ്ഞത്')
            if st: stamp(ctx, st)
        pos = {p_[0]: (p_[1], p_[2]) for p_ in people}
        def fc(k, z=3.0): x_, y_ = pos.get(k, (960, YARD)); return fcam(k, x_, z, y_, SE)
        cams = {'bung_eve': [(960, 540, 1.0), (700, 520, 1.25)], 'bung_eve2': [(640, 560, 1.5)], 'bung_rain': [(960, 560, 1.0), (760, 560, 1.15)], 'rain_replay': [(1200, 640, 1.2), (1400, 780, 1.7)], 'bung_wet': [(960, 560, 1.0), (700, 700, 1.4)],
                'paul_door': [(800, 700, 1.5), (760, 700, 1.9)], 'fb_paul': [(900, 700, 1.4)], 'arrive_out': [(640, 680, 1.3)], 'meenu_yard': [(980, 760, 1.8), fc('M', 3.4)], 'meenu_yard_cu': [fc('M', 3.4)],
                'yard_wide': [(960, 600, 1.05), (900, 720, 1.4)], 'yard_ground': [(560, 900, 2.4), (960, 900, 2.2)], 'torch_car': [(1120, 800, 1.6), (1300, 880, 2.2)], 'police_away': [(800, 720, 1.35)]}[name]
        return d, cams
    # ----- hall
    if name in HALL_SHOTS:
        chair = None; st = None; guests = [('g1', 330, F - 30, SI*0.97, dict(face=1, expr='smile')), ('g2', 480, F - 24, SI*0.97, dict(face=1, expr='smile')), ('g3', 1300, F - 30, SI*0.97, dict(face=-1, expr='smile')), ('g5', 1450, F - 24, SI*0.97, dict(face=-1, expr='smile'))]
        O = lambda **k: ('O', 700, F, SI, dict(dict(face=1, expr='smile'), **k)); people = guests + [O()]
        if name in ('party_wide', 'owner_party', 'owner_party_cu', 'necklace_cu'):
            for g_ in guests: g_[4].update(expr='laugh', arm_r='wave' if g_[0] in ('g1', 'g5') else 'down')
            people = guests + [O(neck=True, arm_r='wave' if name == 'owner_party' else 'down', expr='laugh' if name != 'owner_party_cu' else 'smile')]
        if name in ('paul_hall', 'paul_cu', 'paul_greet', 'paul_phone'):
            p = prog(lt_, 0, 1.6) if name == 'paul_hall' else 1; st = 'രാത്രി 9:20' if name == 'paul_hall' else None
            guests[2] = ('g3', 1440, F - 30, SI*0.97, dict(face=-1, expr='smile')); guests[3] = ('g5', 1600, F - 24, SI*0.97, dict(face=-1, expr='smile'))
            people = guests + [('O', 1010 - 130, F + 4, SI, dict(face=1, expr='laugh', arm_r='wave' if name == 'paul_greet' else 'down')), ('S', lerp(1680, 1160, p), F + 6, SI, dict(face=-1, walk=wk(p), expr='smile' if name != 'paul_phone' else 'scared', arm_r='hold' , hold_prop='umb', arm_l='wave' if name in ('paul_cu', 'paul_greet') else 'down'))]
            if name == 'paul_phone': people = guests + [('O', 740, F + 4, SI, dict(face=1, expr='smile')), ('S', 1160, F + 6, SI, dict(face=-1, expr='scared', arm_l='give', give_prop='phone_ring', arm_r='hold', hold_prop='umb'))]
        if name == 'arrive_hall': p = prog(lt_, 0, 2.2); people = guests[:2] + [('O', 640, F, SI, dict(face=1, expr='sad')), ('A', lerp(1700, 1130, p), F + 4, SI, dict(face=-1, walk=wk(p))), ('M', lerp(1860, 1300, p), F + 8, SI, dict(face=-1, walk=wk(p), arm_l='chips', arm_r='eat'))]
        if name in ('meenu_hall', 'meenu_hall_cu', 'arjun_cu'): people = guests[:2] + [('O', 640, F, SI, dict(face=1, expr='sad')), ('A', 1110, F + 4, SI, dict(ap, face=1 if name != 'arjun_cu' else 1)), ('M', 1330, F + 8, SI, dict(mp, face=-1, expr='laugh' if sec == 'intro' else 'think'))]
        rv = name in ('point_wide', 'paul_shock', 'paul_angry', 'meenu_call', 'ring_paul', 'arjun_point_cu', 'umbrella_shot', 'paul_confess')
        if rv:
            sp = {'paul_shock': dict(expr='shock', arm_l='up'), 'point_wide': dict(expr='shock'), 'paul_angry': dict(expr='angry', arm_l='hip'), 'meenu_call': dict(expr='scared'), 'ring_paul': dict(expr='shock', arm_l='give', give_prop='phone_ring'), 'arjun_point_cu': dict(expr='scared'), 'umbrella_shot': dict(expr='shock'), 'paul_confess': dict(expr='sad', look=(0, 0.9))}[name]
            S_ = dict(dict(face=-1, arm_r='hold', hold_prop='umb'), **sp)
            if name in ('umbrella_shot', 'paul_confess'): S_['arm_r'] = 'down'
            A_ = dict(face=1, arm_l='hip', arm_r='point', expr='smug')
            if name in ('paul_angry', 'meenu_call', 'ring_paul'): A_ = dict(face=1, arm_l='hip', arm_r='chin', expr='smug')
            if name == 'umbrella_shot': A_ = dict(face=1, arm_l='hip', arm_r='hold', hold_prop='umb', expr='smug')
            M_ = dict(mp, face=1, expr='shock' if name in ('point_wide', 'umbrella_shot') else 'smile')
            if name in ('meenu_call', 'ring_paul'): M_ = dict(face=1, arm_r='hold', hold_prop='phone', arm_l='chips', expr='smug')
            people = [('K', 1470, F - 20, SI, dict(face=-1, expr='angry')), ('L', 1620, F - 14, SI, dict(face=-1, expr='shock')), ('O', 420, F - 10, SI, dict(face=1, expr='sad')), ('M', 590, F + 10, SI, M_), ('A', 780, F + 6, SI, A_), ('S', 1220, F + 6, SI, S_)]
        if name in ('chacko_gift', 'owner_neck_cu', 'owner_happy', 'end_group'):
            chair = (1010, dict(face=-1, expr='smile', arm_r='give' if name == 'chacko_gift' else 'down', give_prop='necklace'))
            people = [('O', 760, F + 6, SI, dict(face=1, expr='laugh', neck=name != 'chacko_gift', arm_r='wave' if name == 'owner_happy' else 'down')), ('L', 1210, F, SI, dict(face=-1, expr='smile')), ('K', 1390, F, SI, dict(face=-1, expr='laugh', arm_l='hold', hold_prop='cup')), ('A', 560, F + 4, SI, dict(face=1, expr='smile', arm_l='hip')), ('M', 380, F + 10, SI, dict(face=1, expr='laugh', arm_l='chips', arm_r='eat'))] + ([('g3', 1580, F - 20, SI, dict(face=-1, expr='smile')), ('g2', 230, F - 20, SI, dict(face=1, expr='smile'))] if name != 'chacko_gift' else [])
        def d(ctx):
            hall_world(ctx, t, b, people, chair)
            if st: stamp(ctx, st)
        pos = {p_[0]: (p_[1], p_[2] or F) for p_ in people}
        def fc(k, z=3.0): x_, y_ = pos.get(k, (960, F)); return fcam(k, x_, z, y_, SI)
        cams = {'party_wide': [(960, 540, 1.0), (960, 600, 1.3)], 'owner_party': [(720, 640, 1.6), fc('O', 2.3)], 'owner_party_cu': [fc('O', 2.4), fc('O', 2.9)], 'necklace_cu': [(700, 640, 2.9)], 'paul_hall': [(1260, 620, 1.3), fc('S', 2.2)],
                'paul_cu': [fc('S', 2.4), fc('S', 2.8)], 'paul_greet': [(1020, 620, 1.6)], 'paul_phone': [(1090, 620, 2.0), (1060, 600, 2.5)], 'arrive_hall': [(1100, 600, 1.2)], 'meenu_hall': [(1150, 600, 1.5), fc('M', 2.4)], 'meenu_hall_cu': [fc('M', 2.6), fc('M', 2.2)],
                'arjun_cu': [fc('A', 2.6), fc('A', 2.2)], 'point_wide': [(1000, 600, 1.15), (1000, 620, 1.5)], 'paul_shock': [fc('S', 2.6), fc('S', 2.2)], 'paul_angry': [fc('S', 2.5), fc('S', 2.9)], 'meenu_call': [fc('A', 2.3), fc('M', 2.3)], 'ring_paul': [(1160, 620, 2.1)],
                'arjun_point_cu': [fc('A', 2.4)], 'umbrella_shot': [(960, 640, 1.6)], 'paul_confess': [fc('S', 2.4), (1100, 620, 1.5)], 'chacko_gift': [(880, 660, 1.6), (880, 640, 2.1)], 'owner_neck_cu': [fc('O', 2.4)], 'owner_happy': [fc('O', 2.3), (960, 620, 1.3)], 'end_group': [(960, 560, 1.0)]}[name]
        return d, cams
    # ----- bedroom
    if name in BED_SHOTS:
        box = (1.0, False); win = True; sing = 0.0; rainy = False; st = None; dark = False
        A_ = ('A', 1040, F, SI, dict(ap, face=1)); M_ = ('M', 240, F + 6, SI, dict(mp, face=1)); O_ = ('O', 760, F, SI, dict(face=1, expr='sad')); people = [A_, M_, O_]
        if name in ('owner_box', 'box_cu', 'parrot_wide', 'parrot_cu'):
            win = False; box = (1.0, True); st = 'രാത്രി 8:00'; people = [('O', 760, F, SI, dict(face=-1, expr='smile', arm_r='give', give_prop='necklace' if name == 'owner_box' else None))]
            if name == 'owner_box': box = (1.0, False)
            if name.startswith('parrot'): people = [('O', 1120, F, SI, dict(face=-1, expr='smile', arm_r='wave'))]; st = None; box = (0.0, True); sing = 0.0
        if name in ('owner_room', 'box_empty'): st = 'രാത്രി 9:30'; p = prog(lt_, 0, 1.6) if name == 'owner_room' else 1; box = (0.0, True) if name == 'owner_room' else (1.0, False); people = [('O', lerp(1150, 770, p), F, SI, dict(face=-1, walk=wk(p), expr='neutral' if name == 'owner_room' else 'shock'))]
        if name == 'owner_shock': people = [('O', 790, F, SI, dict(face=-1, expr='shock', arm_l='up', arm_r='up'))]
        if name == 'bed_arrive': p = prog(lt_, 0, 1.8); people = [('A', lerp(700, 980, p), F, SI, dict(face=1, walk=wk(p))), ('M', lerp(200, 480, p), F + 6, SI, dict(mp, face=1, walk=wk(p))), ('O', 1600, F, SI, dict(face=-1, expr='sad', arm_r='point'))]
        if name in ('window_cu', 'mud_cu', 'floor_cu'): people = [('A', 980, F, SI, dict(ap, face=1))] if name != 'mud_cu' else []
        if name in ('owner_parrot', 'parrot_sing', 'meenu_parrot'): sing = 1.0 if name == 'parrot_sing' and t > b['t1'] - 0.1 else 0.0; people = [('O', 720, F, SI, dict(face=1, expr='shock')), ('M', 1080, F + 6, SI, dict(mp, face=-1, expr='laugh' if name == 'meenu_parrot' else 'shock', look=(-0.4, -0.6))), ('A', 1280, F, SI, dict(ap, face=-1))]
        if name == 'steal': win = False; dark = True; box = (1.0, False); people = [('S', 780, F, SI, dict(face=-1, expr='smug', arm_l='give', give_prop='necklace'))]; rainy = True; st = None
        if name in ('parrot_chips', 'meenu_end', 'meenu_end_cu', 'arjun_laugh'):
            sing = 0.0; win = False; box = (1.0, True); sing = 1.0 if name == 'parrot_chips' else 0.0
            people = [('M', 1080, F + 6, SI, dict(face=-1, expr='shock' if name.startswith('meenu') else 'smile', arm_l='chips', arm_r='up' if name == 'meenu_end' else 'down')), ('A', 1290 if name != 'parrot_chips' else 1560, F, SI, dict(face=-1, expr='laugh' if name == 'arjun_laugh' else 'smile', arm_l='hip')), ('O', 700, F, SI, dict(face=1, expr='laugh', neck=True))]
        def d(ctx):
            bed_world(ctx, t, b, people, box, win, sing, rainy)
            if dark: nightwash(ctx, 0.42); stamp(ctx, 'സംഭവിച്ചത്')
            if st: stamp(ctx, st)
            if name == 'window_cu': marker(ctx, WIN[0] + 40, WIN[1] - 90, 1, 'തുറന്ന ജനൽ', prog(lt_, 0.4, 0.3))
            if name == 'box_empty': marker(ctx, BOXP[0] + 130, BOXP[1] - 190, 1, 'കാലി!', prog(lt_, 0.4, 0.3))
            if name == 'mud_cu': marker(ctx, WIN[0] + 120, WIN[1] + 300, 1, 'ചെളിയും വെള്ളവും', prog(lt_, 0.3, 0.3))
            if name == 'floor_cu': marker(ctx, 1180, 1010, 2, 'ഉണങ്ങിയ തറ', prog(lt_, 0.3, 0.3))
            if name == 'parrot_chips':
                q = back(prog(lt_, 0.1, 0.3)); ctx.save(); ctx.translate(1180, 250); ctx.scale(q + 0.001, q + 0.001); rrect(ctx, -150, -56, 300, 112, 34); ctx.set_source_rgba(1, 1, 1, 0.96); ctx.fill(); ctx.move_to(-140, 10); ctx.line_to(-200, 50); ctx.line_to(-110, 44); ctx.close_path(); ctx.fill(); ftext(ctx, 'ചിപ്സ് താ!', 0, 18, 54, '#c8201e', 270); ctx.restore()
        pos = {p_[0]: (p_[1], p_[2] or F) for p_ in people}
        def fc(k, z=3.0): x_, y_ = pos.get(k, (960, F)); return fcam(k, x_, z, y_, SI)
        cams = {'owner_box': [(700, 620, 1.5), (660, 600, 1.9)], 'box_cu': [(560, 520, 3.2)], 'parrot_wide': [(960, 480, 1.4)], 'parrot_cu': [(900, 330, 3.2), (900, 310, 4.0)], 'owner_room': [(860, 600, 1.3)], 'box_empty': [(570, 530, 3.0)],
                'owner_shock': [fc('O', 2.4), (720, 600, 1.6)], 'bed_arrive': [(1000, 560, 1.05), (1150, 540, 1.3)], 'window_cu': [(1290, 440, 2.0)], 'owner_cu': [fc('O', 2.4), fc('O', 2.8)], 'mud_cu': [(1300, 540, 3.0)], 'floor_cu': [(1250, 960, 2.4)],
                'meenu_bed': [fc('M', 2.3)], 'meenu_bed_cu': [fc('M', 2.5), fc('M', 2.1)], 'arjun_bed': [fc('A', 2.5), fc('A', 2.1)], 'parrot_sing': [(920, 420, 1.9), (940, 330, 3.0)], 'owner_parrot': [fc('O', 2.3), (900, 480, 1.7)], 'meenu_parrot': [(1000, 480, 1.9)],
                'steal': [(720, 600, 1.8)], 'parrot_chips': [(980, 330, 2.6)], 'meenu_end': [(1080, 560, 1.8)], 'meenu_end_cu': [fc('M', 2.5)], 'arjun_laugh': [fc('A', 2.3)]}[name]
        return d, cams
    # ----- kitchen
    if name in KIT_SHOTS:
        fl = name == 'fb_cook'; dark = False
        people = [('K', 740, F, SI, dict(face=1, expr='smile', arm_r='give', give_prop='ladle'))]
        if name == 'kitchen_arjun': people = [('K', 1240, F, SI, dict(face=-1, expr='neutral')), ('A', 740, F, SI, dict(ap, face=1)), ('M', 520, F + 6, SI, dict(mp, face=1, expr='laugh'))]
        if name in ('meenu_kitchen', 'meenu_kit_cu'): people = [('K', 1240, F, SI, dict(face=-1, expr='laugh', arm_l='hip')), ('M', 660, F + 6, SI, dict(face=1, expr='laugh', arm_r='hold', hold_prop='cup', arm_l='chips')), ('A', 440, F, SI, dict(face=1, expr='smile', arm_l='hip'))]
        if name == 'uruli_cu': people = []
        if name == 'sneak': p = prog(lt_, 0, 4.0); dark = True; people = [('K', 1180, F, SI, dict(face=-1, expr='neutral', arm_l='give', give_prop='ladle')), ('S', lerp(40, 480, p), F + 14, SI, dict(face=1, walk=0.5, expr='smug'))]
        def d(ctx):
            kit_world(ctx, t, b, people)
            if fl: sepia(ctx); stamp(ctx, 'കുര്യച്ചൻ പറഞ്ഞത്')
            if dark: nightwash(ctx, 0.42); stamp(ctx, 'സംഭവിച്ചത്')
        pos = {p_[0]: (p_[1], p_[2] or F) for p_ in people}
        def fc(k, z=3.0): x_, y_ = pos.get(k, (960, F)); return fcam(k, x_, z, y_, SI)
        cams = {'kitchen_wide': [(960, 540, 1.0), (860, 620, 1.4)], 'cook_cu': [fc('K', 2.3), (900, 660, 2.0)], 'fb_cook': [(860, 620, 1.5), (900, 680, 2.0)], 'kitchen_arjun': [(860, 600, 1.2)], 'uruli_cu': [(960, 660, 2.6)], 'meenu_kitchen': [(800, 620, 1.5)], 'meenu_kit_cu': [fc('M', 2.4)], 'sneak': [(700, 620, 1.2), (420, 640, 1.7)]}[name]
        return d, cams
    if name in UP_SHOTS:
        fl = name == 'fb_leela'; people = [('L', 880, F, SI, dict(face=1, expr='smile', arm_r='give' if name != 'up_wide' else 'down', give_prop='bp'))]
        if name == 'leela_machine': people = [('L', 880, F, SI, dict(face=-1, expr='neutral', arm_r='give', give_prop='bp')), ('A', 560, F + 4, SI, dict(ap, face=1)), ('M', 380, F + 8, SI, dict(mp, face=1))]
        if name == 'up_wide': people[0][4].update(arm_r='give')
        def d(ctx):
            BPT[0] = '9:30' if name == 'leela_machine' else '8:15'
            up_world(ctx, t, b, people, rainy=name != 'leela_machine')
            if fl: sepia(ctx); stamp(ctx, 'ലീല പറഞ്ഞത്')
        cams = {'up_wide': [(960, 560, 1.0), (960, 640, 1.5)], 'leela_cu': [fcam('L', 880, 2.3)], 'fb_leela': [(960, 640, 1.5), (960, 620, 1.9)], 'leela_machine': [(760, 620, 1.4)]}[name]
        return d, cams
    # ----- line-up
    if name.startswith('lineup'):
        foc = {'lineup_K': 'K', 'lineup_L': 'L', 'lineup_S': 'S'}.get(name); po = {'K': dict(expr='scared'), 'L': dict(expr='neutral'), 'S': dict(expr='smug', arm_l='hip', arm_r='hold', hold_prop='umb')}
        def d(ctx): lineup_world(ctx, t, b, focus=foc, poses=po)
        cams = [(960, 560, 1.0)] if not foc else [lineup_head_cam(foc, 2.4), lineup_head_cam(foc, 1.6)]
        return d, cams
    C = {
        'title': lambda c: title_card(c, t, lt_), 'necklace_card': lambda c: necklace_card(c, t, lt_, False), 'necklace_card2': lambda c: necklace_card(c, t, lt_, True),
        'q_window': lambda c: window_card(c, t, lt_, 'q'), 'window_explain': lambda c: window_card(c, t, lt_, 'e1'), 'window_explain2': lambda c: window_card(c, t, lt_, 'e2'),
        'q_parrot': lambda c: parrot_card(c, t, lt_, 'q', b), 'parrot_explain': lambda c: parrot_card(c, t, lt_, 'e', b), 'timeline_card': lambda c: timeline_card(c, t, lt_),
        'three_card': lambda c: who_card(c, t, lt_, b, ORDER, title='ഹാളിൽ ഇല്ലാതിരുന്നത്: 3 പേർ'),
        'uruli_card': lambda c: uruli_card(c, t, lt_, 'show'), 'q_uruli': lambda c: uruli_card(c, t, lt_, 'q'), 'uruli_explain': lambda c: uruli_card(c, t, lt_, 'e1'), 'uruli_explain2': lambda c: uruli_card(c, t, lt_, 'e2'),
        'bp_card': lambda c: bp_card(c, t, lt_, 'one'), 'bp_card2': lambda c: bp_card(c, t, lt_, 'two'),
        'under_car': lambda c: car_card(c, t, lt_, 'under'), 'q_car': lambda c: car_card(c, t, lt_, 'q'), 'car_explain': lambda c: car_card(c, t, lt_, 'e1'), 'car_explain2': lambda c: car_card(c, t, lt_, 'e2'),
        'recap': lambda c: recap_card(c, t, lt_), 'recap_4': lambda c: recap_card(c, t, lt_, 3), 'plan_card': lambda c: plan_card(c, t, lt_), 'ring_card': lambda c: ring_card(c, t, lt_),
        'umbrella_reveal': lambda c: umbrella_card(c, t, lt_), 'end_card': lambda c: end_card(c, t, lt_),
    }
    return C[name], None

