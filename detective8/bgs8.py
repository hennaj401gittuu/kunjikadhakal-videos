"""Detective Arjun ep 8 backgrounds: village temple near Thrissur on the eve of the festival.
'yard8_eve' / 'yard8_night' / 'yard8_dawn' / 'yard8_fest' (temple yard: two-tier copper-roof sreekovil with lamp rows, brass lamp tower,
  elephant shed (aanapanthal) on the left with chain post, committee office on the right with a Malayalam board, banyan, festoon bulbs),
'room8' / 'room8_dark' / 'room8_dawn' (committee office interior: barred window, steel almirah, stacked dusty boxes, closed parasols,
  hidden-box corner, door on the right; door leaf, padlock and the old wooden box are drawn live),
'ground8_eve' / 'ground8_night' (field behind the temple: drum practice / fireworks crowd), 'terrace8' (Prakash's terrace 2 km away, night).
Registered into bgs.BUILDERS (2x cached). All signs Malayalam (mltext via mlpatch)."""
import math, random, cairo, sys
sys.path.append('/home/claude/det'); sys.path.append('/home/claude/pz'); sys.path.append('/home/claude/det6')
import mlpatch
from chars import hexc, mix, lt, dk, shade, vshade, ellipse, rrect, outline
import bgs
from bgs import lin, rad, glow, palm, W, H
from bgs6 import tile_roof, sign
from wd import text

FLOOR = 1000                       # office interior floor
YARD = 980                         # yard floor line for people
SHED_EL = (380, 900)               # elephant feet in the shed
DOOR = (1530, 640, 160, 270)       # office door in the yard (x, y, w, h)
RDOOR = (1580, 300, 250, 700)      # office door seen from inside
BOX = (1335, 985)                  # hidden old wooden box (bottom centre) inside the office
WINR = (120, 220, 260, 250)        # office window inside
ALM = (430, 330, 230, 670)         # steel almirah
STACK = (700, 600, 460, 400)       # stacked boxes (x, y, w, h)

def stars(ctx, n=160, seed=3, ymax=560, a=1.0):
    rnd = random.Random(seed)
    for k in range(n):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(0, ymax), rnd.uniform(0.6, 2.0), 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, rnd.uniform(0.3, 0.9)*a); ctx.fill()

def sky(ctx, mode, h=720):
    st = {'eve': [(0, '#2a2a6a'), (0.45, '#a8507a'), (0.8, '#f0905a'), (1, '#f8c070')],
          'night': [(0, '#03061a'), (0.6, '#0c1840'), (1, '#1c2c60')],
          'dawn': [(0, '#6a9ad0'), (0.6, '#d8c0c8'), (1, '#f8d8b0')],
          'fest': [(0, '#14082a'), (0.6, '#3a1a5a'), (1, '#8a3a5a')]}[mode]
    ctx.rectangle(0, 0, W, h); ctx.set_source(lin(ctx, 0, 0, 0, h, st)); ctx.fill()
    if mode in ('night', 'fest'): stars(ctx, 170 if mode == 'night' else 90)
    if mode == 'night':
        glow(ctx, 1480, 150, 140, (0.9, 0.95, 1), 0.35); ctx.arc(1480, 150, 42, 0, 2*math.pi); ctx.set_source_rgba(0.98, 0.97, 0.9, 1); ctx.fill()
        ctx.arc(1495, 140, 40, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#0a1436', 0.92)); ctx.fill()
    if mode == 'eve': glow(ctx, 1000, 640, 520, (1, 0.7, 0.4), 0.45)
    if mode == 'dawn': glow(ctx, 260, 680, 460, (1, 0.85, 0.6), 0.5)

def far_line(ctx, mode, y=690):
    col = {'eve': '#3a2440', 'night': '#060a1c', 'dawn': '#6a7a8a', 'fest': '#1a0a26'}[mode]
    rnd = random.Random(12)
    ctx.move_to(0, y)
    for x in range(0, W + 60, 60): ctx.line_to(x, y - 30 - 25*math.sin(x/230.0) - rnd.uniform(0, 10))
    ctx.line_to(W, y + 60); ctx.line_to(0, y + 60); ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    for k in range(14):
        x = rnd.uniform(0, W); palm(ctx, x, y + 10, rnd.uniform(0.45, 0.75), col, rnd.uniform(-0.05, 0.05))

def lamp_tower(ctx, x, y, s=1.0, lit=True, t=0.0):
    """brass deepasthambham: stacked rings of lamp cups on a pole"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    brass = [(0, '#7a5a18'), (0.4, '#f8d878'), (0.7, '#c8a040'), (1, '#6a4a10')]
    ellipse(ctx, 0, 0, 90, 18); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    ctx.move_to(-70, 0); ctx.line_to(-40, -60); ctx.line_to(40, -60); ctx.line_to(70, 0); ctx.close_path(); ctx.set_source(lin(ctx, -70, 0, 70, 0, brass)); ctx.fill()
    ctx.rectangle(-12, -380, 24, 330); ctx.set_source(lin(ctx, -12, 0, 12, 0, brass)); ctx.fill()
    for k in range(6):
        yy = -80 - k*55; r = 74 - k*9
        ellipse(ctx, 0, yy, r, r*0.22); ctx.set_source(lin(ctx, -r, 0, r, 0, brass)); ctx.fill()
        if lit:
            for j in range(9):
                a = j/9*math.pi; px = r*math.cos(a); py = yy - r*0.22*math.sin(a)*0.3 - 6
                glow(ctx, px, py, 14, (1, 0.7, 0.2), 0.5); ellipse(ctx, px, py, 3, 6); ctx.set_source_rgba(1, 0.85, 0.4, 1); ctx.fill()
    ctx.move_to(0, -440); ctx.line_to(-14, -390); ctx.line_to(14, -390); ctx.close_path(); ctx.set_source(lin(ctx, -14, 0, 14, 0, brass)); ctx.fill()
    ctx.restore()

def temple(ctx, mode):
    """two-tier copper-roof sreekovil with a lamp-row wall (vilakkumaadam), centre back"""
    lit = mode in ('night', 'fest', 'eve')
    cx, base = 960, 760
    # outer wall with lamp rows
    ctx.rectangle(560, base - 120, 800, 120); ctx.set_source(lin(ctx, 0, base - 120, 0, base, [(0, '#5a3a22'), (1, '#3a2414')])); ctx.fill()
    for r_ in range(4):
        y = base - 110 + r_*28
        ctx.rectangle(560, y, 800, 4); ctx.set_source_rgba(*hexc('#8a6a3a')); ctx.fill()
        for k in range(40):
            x = 572 + k*20
            if lit:
                glow(ctx, x, y - 6, 10, (1, 0.7, 0.2), 0.55 if mode != 'eve' else 0.3)
                ctx.arc(x, y - 4, 2.6, 0, 2*math.pi); ctx.set_source_rgba(1, 0.85, 0.45, 1); ctx.fill()
            else:
                ctx.arc(x, y - 3, 2.2, 0, 2*math.pi); ctx.set_source_rgba(0.3, 0.2, 0.1, 0.8); ctx.fill()
    # sreekovil body
    ctx.rectangle(760, base - 300, 400, 180); ctx.set_source(lin(ctx, 760, 0, 1160, 0, [(0, '#c8b8a0'), (0.5, '#f0e4cc'), (1, '#a89880')])); ctx.fill()
    for k in range(9): ctx.rectangle(780 + k*44, base - 290, 6, 160); ctx.set_source_rgba(0.45, 0.3, 0.15, 0.6); ctx.fill()
    rrect(ctx, cx - 50, base - 270, 100, 150, 8); ctx.set_source(lin(ctx, 0, base - 270, 0, base - 120, [(0, '#3a2410'), (1, '#1a0e06')])); ctx.fill()
    if lit: glow(ctx, cx, base - 180, 60, (1, 0.7, 0.3), 0.6)
    copper = [(0, '#2a5a50'), (0.5, '#4a9a86'), (1, '#1a3a34')]
    # lower roof
    ctx.move_to(700, base - 290); ctx.line_to(820, base - 400); ctx.line_to(1100, base - 400); ctx.line_to(1220, base - 290); ctx.close_path()
    ctx.set_source(lin(ctx, 0, base - 400, 0, base - 290, copper)); ctx.fill()
    for k in range(24): ctx.move_to(712 + k*21, base - 292); ctx.line_to(826 + k*11.6, base - 398); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(2); ctx.stroke()
    ctx.rectangle(780, base - 420, 360, 22); ctx.set_source(lin(ctx, 0, 0, 0, 22, [(0, '#c8b8a0'), (1, '#8a7a60')])); ctx.fill()
    # upper roof
    ctx.move_to(800, base - 418); ctx.line_to(900, base - 520); ctx.line_to(1020, base - 520); ctx.line_to(1120, base - 418); ctx.close_path()
    ctx.set_source(lin(ctx, 0, base - 520, 0, base - 418, copper)); ctx.fill()
    for k in range(16): ctx.move_to(812 + k*19.5, base - 420); ctx.line_to(904 + k*7.5, base - 518); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(2); ctx.stroke()
    # gold finial
    ctx.rectangle(950, base - 560, 20, 40); ctx.set_source(lin(ctx, 950, 0, 970, 0, [(0, '#a87818'), (0.5, '#ffe890'), (1, '#a87818')])); ctx.fill()
    ellipse(ctx, 960, base - 568, 16, 14); ctx.set_source(rad(955, base - 573, 2, 18, [(0, (1, 0.95, 0.7, 1)), (1, (0.75, 0.55, 0.1, 1))])); ctx.fill()
    ctx.move_to(960, base - 600); ctx.line_to(952, base - 580); ctx.line_to(968, base - 580); ctx.close_path(); ctx.set_source_rgba(*hexc('#e8c040')); ctx.fill()

def banyan(ctx, x, y, mode):
    col = {'eve': '#2a3a24', 'night': '#0a1410', 'dawn': '#4a6a40', 'fest': '#120a14'}[mode]
    ctx.rectangle(x - 40, y - 380, 80, 380); ctx.set_source(lin(ctx, x - 40, 0, x + 40, 0, [(0, dk('#5a4030', 0.3)), (0.5, '#6a5040'), (1, dk('#5a4030', 0.4))])); ctx.fill()
    rnd = random.Random(int(x))
    for k in range(30):
        ctx.arc(x + rnd.uniform(-300, 300), y - 420 + rnd.uniform(-150, 90), rnd.uniform(70, 140), 0, 2*math.pi)
        ctx.set_source_rgba(*hexc(mix(col, '#ffffff', rnd.uniform(0, 0.08)))); ctx.fill()
    for k in range(10):
        xx = x + rnd.uniform(-260, 260); ctx.move_to(xx, y - 360); ctx.line_to(xx + rnd.uniform(-10, 10), y - 120 + rnd.uniform(-60, 40))
        ctx.set_source_rgba(*hexc(dk(col, 0.1), 0.8)); ctx.set_line_width(3); ctx.stroke()

def festoon(ctx, pts, lit=True, seed=1, cols=('#ffd040', '#ff6a4a', '#6ad0ff', '#7aff6a')):
    rnd = random.Random(seed)
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        n = int(abs(x1 - x0)/34)
        ctx.move_to(x0, y0); ctx.curve_to(x0 + (x1 - x0)/3, max(y0, y1) + 50, x0 + 2*(x1 - x0)/3, max(y0, y1) + 50, x1, y1)
        ctx.set_source_rgba(0.1, 0.1, 0.1, 0.8); ctx.set_line_width(2); ctx.stroke()
        for k in range(1, n):
            u = k/n; x = (1-u)**3*x0 + 3*(1-u)**2*u*(x0 + (x1 - x0)/3) + 3*(1-u)*u*u*(x0 + 2*(x1 - x0)/3) + u**3*x1
            y = (1-u)**3*y0 + 3*(1-u)**2*u*(max(y0, y1) + 50) + 3*(1-u)*u*u*(max(y0, y1) + 50) + u**3*y1
            c = hexc(rnd.choice(cols))
            if lit: glow(ctx, x, y + 6, 14, c[:3], 0.5)
            ctx.arc(x, y + 6, 4.5, 0, 2*math.pi); ctx.set_source_rgba(*(c[:3] if lit else (0.4, 0.4, 0.4)), 1); ctx.fill()

def shed(ctx, mode):
    """aanapanthal: tiled roof on four laterite-and-wood posts, sand floor, chain post"""
    x0, x1, top = 20, 800, 220
    tile_roof(ctx, x0, x1, top, 120, '#8a3a24')
    ctx.rectangle(x0 + 20, top + 120, x1 - x0 - 40, 26); ctx.set_source(lin(ctx, 0, top + 120, 0, top + 146, [(0, '#6a4428'), (1, '#3a2414')])); ctx.fill()
    for px in (60, 290, 540, 750):
        ctx.rectangle(px - 18, top + 140, 36, 905 - top - 140); ctx.set_source(lin(ctx, px - 18, 0, px + 18, 0, [(0, '#4a2c18'), (0.5, '#8a5a32'), (1, '#3a2010')])); ctx.fill()
        ctx.rectangle(px - 26, 860, 52, 50); ctx.set_source(lin(ctx, px - 26, 0, px + 26, 0, [(0, '#8a4a30'), (0.5, '#b8684a'), (1, '#6a3420')])); ctx.fill()
    # back wall of the shed (half height)
    ctx.rectangle(x0 + 40, top + 146, x1 - x0 - 80, 905 - top - 146); ctx.set_source_rgba(0, 0, 0, 0.28); ctx.fill()
    # hay pile + palm-leaf bundle
    for k in range(18):
        rnd = random.Random(k)
        ctx.move_to(90 + rnd.uniform(0, 150), 905); ctx.curve_to(110 + k*8, 820, 140 + k*6, 800 + rnd.uniform(-10, 10), 200 + rnd.uniform(-40, 60), 905)
        ctx.set_source_rgba(*hexc('#c8a850' if mode != 'night' else '#4a4020', 0.9)); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(560, 905); ctx.line_to(720, 880); ctx.line_to(740, 905); ctx.close_path(); ctx.set_source_rgba(*hexc('#3a6a2a' if mode != 'night' else '#13240e')); ctx.fill()
    # chain post
    ctx.rectangle(640, 800, 22, 110); ctx.set_source(lin(ctx, 640, 0, 662, 0, [(0, '#3a2a1a'), (0.5, '#6a5038'), (1, '#2a1a0e')])); ctx.fill()
    # sand floor of the shed
    ellipse(ctx, 410, 915, 420, 30); ctx.set_source_rgba(*hexc('#a88a5a' if mode != 'night' else '#2a2420', 0.6)); ctx.fill()

def office(ctx, mode):
    lit = mode in ('night', 'fest', 'eve')
    x0, x1, top, base = 1290, 1900, 560, 910
    banyan(ctx, 1790, 560, mode)
    tile_roof(ctx, x0 - 10, x1 + 30, top - 130, 130, '#a8442a')
    ctx.rectangle(x0, top, x1 - x0, base - top); ctx.set_source(lin(ctx, 0, top, 0, base, [(0, '#f0e6d0'), (1, '#d0c0a0')])); ctx.fill()
    ctx.rectangle(x0, base - 120, x1 - x0, 120); ctx.set_source(lin(ctx, 0, base - 120, 0, base, [(0, '#a85a3a'), (1, '#7a3a24')])); ctx.fill()
    ctx.rectangle(x0, top, x1 - x0, 14); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.fill()
    # window with wooden bars (lit inside at night)
    wx, wy, ww, wh = 1350, 660, 130, 150
    ctx.rectangle(wx - 12, wy - 12, ww + 24, wh + 24); ctx.set_source_rgba(*hexc('#5a3a20')); ctx.fill()
    ctx.rectangle(wx, wy, ww, wh); ctx.set_source_rgba(*hexc('#2a1a10' if mode != 'eve' else '#ffd890')); ctx.fill()
    for k in range(5): ctx.rectangle(wx + 10 + k*26, wy, 7, wh); ctx.set_source_rgba(*hexc('#6a4428')); ctx.fill()
    # door frame (leaf + padlock drawn live)
    x, y, w_, h_ = DOOR
    ctx.rectangle(x - 16, y - 16, w_ + 32, h_ + 16); ctx.set_source(lin(ctx, 0, y, 0, y + h_, [(0, '#5a3a20'), (1, '#3a2414')])); ctx.fill()
    ctx.rectangle(x - 30, y + h_, w_ + 60, 20); ctx.set_source_rgba(*hexc('#8a8478')); ctx.fill()
    sign(ctx, 1420, 580, 440, 62, 'ഉത്സവ കമ്മിറ്റി ഓഫീസ്', '#7a1a1a', '#ffe08a', 32, lit=lit)

def yard(mode):
    def d(ctx):
        sky(ctx, mode)
        far_line(ctx, mode)
        temple(ctx, mode)
        # sand yard
        ctx.rectangle(0, 760, W, H - 760); ctx.set_source(lin(ctx, 0, 760, 0, H, {'eve': [(0, '#c89a68'), (1, '#8a6040')], 'night': [(0, '#2a2a3a'), (1, '#16161e')],
                                                                              'dawn': [(0, '#d8c0a0'), (1, '#a88a68')], 'fest': [(0, '#5a3a3a'), (1, '#2a1a1e')]}[mode])); ctx.fill()
        rnd = random.Random(4)
        for k in range(500):
            ctx.arc(rnd.uniform(0, W), rnd.uniform(770, H), rnd.uniform(0.8, 2.4), 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, rnd.uniform(0.03, 0.09)); ctx.fill()
        # stone path to the temple
        for k in range(9):
            y = 780 + k*34; w_ = 140 + k*30
            rrect(ctx, 960 - w_/2, y, w_, 24, 6); ctx.set_source_rgba(*hexc('#8a8478' if mode in ('eve', 'dawn') else '#3a3a44', 0.55)); ctx.fill()
        shed(ctx, mode)
        office(ctx, mode)
        lamp_tower(ctx, 1200, 900, 0.95, lit=mode in ('night', 'fest', 'eve'))
        festoon(ctx, [(30, 300), (560, 330), (960, 300), (1350, 330), (1900, 300)], lit=mode in ('night', 'fest', 'eve'), seed=2)
        if mode == 'night':
            ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 600, 400, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0.02, 0.08, 0.45))])); ctx.fill()
        elif mode == 'eve':
            ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 500, 500, 1200, [(0, (1, 0.9, 0.7, 0.05)), (1, (0.15, 0, 0.2, 0.3))])); ctx.fill()
        elif mode == 'fest':
            festoon(ctx, [(0, 200), (480, 240), (960, 200), (1440, 240), (1920, 200)], True, seed=7)
            ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 600, 400, 1200, [(0, (1, 0.6, 0.3, 0.06)), (1, (0.05, 0, 0.1, 0.35))])); ctx.fill()
        else:
            ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 500, 500, 1200, [(0, (1, 1, 1, 0.04)), (1, (0.2, 0.2, 0.3, 0.22))])); ctx.fill()
    return d

def parasol_closed(ctx, x, y, h, col, s=1.0):
    """closed muthukuda leaning upright: pole + folded colourful cloth with gold sequins"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-5, -h, 10, h); ctx.set_source(lin(ctx, -5, 0, 5, 0, [(0, '#5a3a1a'), (0.5, '#a87a4a'), (1, '#4a2a10')])); ctx.fill()
    ctx.move_to(0, -h - 10); ctx.curve_to(-40, -h + 40, -46, -h + 180, -30, -h + 260); ctx.line_to(30, -h + 260); ctx.curve_to(46, -h + 180, 40, -h + 40, 0, -h - 10); ctx.close_path()
    ctx.set_source(lin(ctx, -46, 0, 46, 0, [(0, dk(col, 0.35)), (0.45, lt(col, 0.15)), (1, dk(col, 0.4))])); ctx.fill()
    for k in range(7):
        ctx.arc(-14 + (k % 3)*14, -h + 30 + k*32, 4, 0, 2*math.pi); ctx.set_source_rgba(1, 0.86, 0.4, 0.95); ctx.fill()
    for k in range(5):
        ctx.move_to(-28 + k*14, -h + 258); ctx.line_to(-28 + k*14, -h + 290); ctx.set_source_rgba(*hexc('#e8c040')); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def wood_box(ctx, x, y, w_, h_, col='#7a5030', dust=0.0):
    ctx.rectangle(x, y, w_, h_); ctx.set_source(lin(ctx, x, y, x + w_, y + h_, [(0, lt(col, 0.1)), (1, dk(col, 0.3))])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    for k in range(1, 3): ctx.rectangle(x, y + k*h_/3, w_, 2); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.fill()
    for (cx, cy) in ((x, y), (x + w_ - 14, y), (x, y + h_ - 14), (x + w_ - 14, y + h_ - 14)):
        ctx.rectangle(cx, cy, 14, 14); ctx.set_source_rgba(*hexc('#b8902a')); ctx.fill()
    if dust > 0:
        ctx.rectangle(x, y, w_, 8); ctx.set_source_rgba(0.85, 0.82, 0.75, dust); ctx.fill()

def room(mode):
    def d(ctx):
        # walls: laterite red dado + whitewash
        ctx.set_source(lin(ctx, 0, 0, 0, FLOOR, [(0, '#efe6d2'), (1, '#d8ccb0')])); ctx.paint()
        for k in range(0, W, 9): ctx.rectangle(k, 0, 1, 700); ctx.set_source_rgba(0, 0, 0, 0.012 + 0.012*((k*31) % 5)/5); ctx.fill()
        ctx.rectangle(0, 700, W, FLOOR - 700); ctx.set_source(lin(ctx, 0, 700, 0, FLOOR, [(0, '#a85a3a'), (1, '#7a3a24')])); ctx.fill()
        rnd = random.Random(9)
        for k in range(160): ctx.rectangle(rnd.uniform(0, W), rnd.uniform(705, FLOOR), rnd.uniform(14, 40), 3); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()
        ctx.rectangle(0, 694, W, 10); ctx.set_source_rgba(*hexc('#5a2a18')); ctx.fill()
        # wooden ceiling
        ctx.rectangle(0, 0, W, 70); ctx.set_source(lin(ctx, 0, 0, 0, 70, [(0, '#5a3a22'), (1, '#3a2414')])); ctx.fill()
        for k in range(12): ctx.rectangle(k*170, 0, 22, 82); ctx.set_source_rgba(*hexc('#2a1a0e')); ctx.fill()
        # hanging bulb
        ctx.move_to(960, 70); ctx.line_to(960, 170); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.set_line_width(3); ctx.stroke()
        ellipse(ctx, 960, 190, 20, 24); ctx.set_source_rgba(*hexc('#fff4c8' if mode == 'lit' else '#a8a8a0')); ctx.fill()
        if mode == 'lit': glow(ctx, 960, 190, 520, (1, 0.92, 0.7), 0.35)
        # window with wooden bars
        x, y, w_, h_ = WINR
        ctx.rectangle(x - 20, y - 20, w_ + 40, h_ + 40); ctx.set_source(lin(ctx, 0, y, 0, y + h_, [(0, '#6a4428'), (1, '#4a2c18')])); ctx.fill()
        skyc = {'lit': [(0, '#050a24'), (1, '#1a2a5a')], 'dark': [(0, '#050a24'), (1, '#1a2a5a')], 'dawn': [(0, '#a8c8e8'), (1, '#f0d8c8')]}[mode]
        ctx.rectangle(x, y, w_, h_); ctx.set_source(lin(ctx, 0, y, 0, y + h_, skyc)); ctx.fill()
        palm(ctx, x + 70, y + h_ + 40, 0.5, '#0a1a10' if mode != 'dawn' else '#3a5a3a', 0.03)
        for k in range(6): ctx.rectangle(x + 16 + k*42, y, 10, h_); ctx.set_source(lin(ctx, x + 16 + k*42, 0, x + 26 + k*42, 0, [(0, '#4a2c18'), (0.5, '#8a5a32'), (1, '#3a2010')])); ctx.fill()
        ctx.rectangle(x - 30, y + h_ + 16, w_ + 60, 18); ctx.set_source_rgba(*hexc('#6a4428')); ctx.fill()
        # framed elephant picture + calendar
        rrect(ctx, 760, 170, 230, 170, 6); ctx.set_source(lin(ctx, 760, 0, 990, 0, [(0, '#a87818'), (0.5, '#f8d878'), (1, '#a87818')])); ctx.fill()
        ctx.rectangle(774, 184, 202, 142); ctx.set_source(lin(ctx, 0, 184, 0, 326, [(0, '#f8c070'), (1, '#c86a3a')])); ctx.fill()
        ellipse(ctx, 870, 270, 60, 40); ctx.set_source_rgba(0.3, 0.28, 0.3, 1); ctx.fill(); ellipse(ctx, 920, 250, 28, 28); ctx.fill()
        ctx.move_to(940, 262); ctx.curve_to(955, 290, 950, 310, 945, 320); ctx.set_line_width(10); ctx.stroke()
        for lx in (835, 860, 885, 905): ctx.rectangle(lx, 290, 12, 30); ctx.fill()
        rrect(ctx, 1060, 180, 150, 200, 6); ctx.set_source_rgba(*hexc('#fbfaf2')); ctx.fill_preserve(); outline(ctx, 2, 0.4)
        rrect(ctx, 1060, 180, 150, 70, 6); ctx.set_source_rgba(*hexc('#c8302a')); ctx.fill(); text(ctx, 'ഡിസംബർ', 1135, 226, 26, '#ffffff')
        for r_ in range(4):
            for c_ in range(5): ctx.rectangle(1075 + c_*26, 265 + r_*26, 18, 16); ctx.set_source_rgba(0.3, 0.3, 0.3, 0.35); ctx.fill()
        # steel almirah
        x, y, w_, h_ = ALM
        ctx.rectangle(x, y, w_, h_); ctx.set_source(lin(ctx, x, 0, x + w_, 0, [(0, '#6a727a'), (0.4, '#c8d0d6'), (0.7, '#9aa2aa'), (1, '#5a626a')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
        ctx.move_to(x + w_/2, y + 10); ctx.line_to(x + w_/2, y + h_ - 10); ctx.set_source_rgba(0, 0, 0, 0.4); ctx.set_line_width(3); ctx.stroke()
        rrect(ctx, x + w_/2 + 10, y + 300, 14, 60, 4); ctx.set_source_rgba(*hexc('#3a3e44')); ctx.fill()
        ctx.rectangle(x, y, w_, 8); ctx.set_source_rgba(0.85, 0.82, 0.75, 0.8); ctx.fill()
        # stacked dusty boxes + shelf with brass lamps
        x, y, w_, h_ = STACK
        cols = ['#7a5030', '#8a6038', '#6a4428', '#9a6a3a']
        for r_ in range(3):
            for c_ in range(3 - (r_ == 2)):
                bw = 140; bx = x + c_*150 + (r_ == 2)*75; by = FLOOR - (r_ + 1)*130
                wood_box(ctx, bx, by, bw, 125, cols[(r_ + c_) % 4], dust=0.85)
        ctx.rectangle(x - 10, 410, w_ + 20, 16); ctx.set_source_rgba(*hexc('#6a4428')); ctx.fill()
        for k in range(5):
            bx = x + 30 + k*95
            ctx.move_to(bx - 22, 410); ctx.line_to(bx - 12, 350); ctx.line_to(bx + 12, 350); ctx.line_to(bx + 22, 410); ctx.close_path()
            ctx.set_source(lin(ctx, bx - 22, 0, bx + 22, 0, [(0, '#7a5a18'), (0.5, '#f8d878'), (1, '#6a4a10')])); ctx.fill()
            ctx.rectangle(bx - 3, 300, 6, 50); ctx.fill(); ellipse(ctx, bx, 300, 18, 5); ctx.fill()
        # closed parasols leaning by the hidden corner
        pc = ['#c8202a', '#2a6ad8', '#e8a020', '#18a060', '#c8208a', '#7a2ad8']
        for k, px in enumerate((1180, 1215, 1250, 1430, 1465, 1500)):
            parasol_closed(ctx, px, FLOOR - 4, 640 - (k % 3)*25, pc[k])
        # dark corner where the old box sits
        ctx.rectangle(1270, 700, 150, 300); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
        # door frame
        x, y, w_, h_ = RDOOR
        ctx.rectangle(x - 22, y - 22, w_ + 44, h_ + 22); ctx.set_source(lin(ctx, 0, y, 0, y + h_, [(0, '#5a3a20'), (1, '#3a2414')])); ctx.fill()
        # floor
        ctx.rectangle(0, FLOOR, W, H - FLOOR); ctx.set_source(lin(ctx, 0, FLOOR, 0, H, [(0, '#a8483a'), (1, '#6a2a20')])); ctx.fill()
        for k in range(-10, 30):
            ctx.move_to(k*120, FLOOR); ctx.line_to(k*120 - 320, H); ctx.set_source_rgba(0, 0, 0, 0.07); ctx.set_line_width(2); ctx.stroke()
        if mode == 'dark':
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.02, 0.03, 0.1, 0.72); ctx.fill()
            glow(ctx, WINR[0] + WINR[2]/2, WINR[1] + WINR[3], 420, (0.6, 0.7, 1), 0.18)
        elif mode == 'dawn':
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.1, 0.12, 0.25, 0.22); ctx.fill()
            glow(ctx, WINR[0] + WINR[2]/2, WINR[1] + WINR[3]/2, 420, (1, 0.85, 0.7), 0.3)
        else:
            ctx.rectangle(0, 0, W, H); ctx.set_source(rad(960, 300, 400, 1250, [(0, (1, 0.95, 0.8, 0.05)), (1, (0, 0, 0, 0.35))])); ctx.fill()
    return d

def ground(mode):
    def d(ctx):
        sky(ctx, 'eve' if mode == 'eve' else 'night', 760)
        far_line(ctx, 'eve' if mode == 'eve' else 'night', 700)
        # temple back silhouette at the left
        ctx.save(); ctx.translate(-520, 60); ctx.scale(0.9, 0.9)
        ctx.move_to(700, 700); ctx.line_to(820, 590); ctx.line_to(1100, 590); ctx.line_to(1220, 700); ctx.close_path()
        ctx.set_source_rgba(*hexc('#1a1a2a' if mode != 'eve' else '#3a2a3a')); ctx.fill()
        ctx.move_to(800, 590); ctx.line_to(900, 490); ctx.line_to(1020, 490); ctx.line_to(1120, 590); ctx.close_path(); ctx.fill()
        ctx.restore()
        ctx.rectangle(0, 700, W, H - 700); ctx.set_source(lin(ctx, 0, 700, 0, H, [(0, '#5a6a3a' if mode == 'eve' else '#1a2218'), (1, '#2a3a1e' if mode == 'eve' else '#0a100a')])); ctx.fill()
        rnd = random.Random(6)
        for k in range(300):
            x = rnd.uniform(0, W); y = rnd.uniform(710, H)
            ctx.move_to(x, y); ctx.line_to(x + rnd.uniform(-4, 4), y - rnd.uniform(6, 16)); ctx.set_source_rgba(0.6, 0.8, 0.4, 0.15 if mode == 'eve' else 0.05); ctx.set_line_width(2); ctx.stroke()
        for (px, s_) in ((1500, 1.1), (1760, 0.95), (1300, 0.8)): palm(ctx, px, 720, s_, '#1a2418' if mode == 'eve' else '#050a08', 0.02)
        festoon(ctx, [(0, 460), (640, 500), (1280, 470), (1920, 500)], lit=True, seed=5)
        if mode == 'night':
            # fireworks launch area far right: bamboo frames
            for k in range(5):
                x = 1150 + k*120
                ctx.move_to(x, 760); ctx.line_to(x + 10, 640); ctx.set_source_rgba(*hexc('#3a2a18')); ctx.set_line_width(6); ctx.stroke()
            ctx.rectangle(1120, 700, 620, 10); ctx.set_source_rgba(*hexc('#3a2a18')); ctx.fill()
    return d

def terrace():
    def d(ctx):
        sky(ctx, 'night', 820)
        # far village lights 2 km away + temple lamp glow on the horizon
        rnd = random.Random(14)
        ctx.rectangle(0, 700, W, 120); ctx.set_source_rgba(*hexc('#060a18')); ctx.fill()
        for k in range(40): palm(ctx, rnd.uniform(0, W), 720, rnd.uniform(0.25, 0.45), '#04070f', 0.02)
        for k in range(60):
            ctx.arc(rnd.uniform(0, W), rnd.uniform(700, 760), 1.6, 0, 2*math.pi); ctx.set_source_rgba(1, 0.85, 0.5, rnd.uniform(0.4, 0.9)); ctx.fill()
        glow(ctx, 1300, 700, 120, (1, 0.7, 0.3), 0.35)
        text(ctx, '2 km', 1300, 660, 34, '#ffd23f')
        # terrace floor, parapet, water tank, clothesline
        ctx.rectangle(0, 820, W, H - 820); ctx.set_source(lin(ctx, 0, 820, 0, H, [(0, '#5a5a62'), (1, '#2a2a30')])); ctx.fill()
        ctx.rectangle(0, 760, W, 70); ctx.set_source(lin(ctx, 0, 760, 0, 830, [(0, '#8a8a92'), (1, '#5a5a62')])); ctx.fill()
        ctx.rectangle(0, 756, W, 8); ctx.set_source_rgba(1, 1, 1, 0.15); ctx.fill()
        rrect(ctx, 1600, 520, 230, 300, 20); ctx.set_source(lin(ctx, 1600, 0, 1830, 0, [(0, '#1a1a1e'), (0.4, '#4a4a50'), (1, '#141418')])); ctx.fill()
        for k in range(4): ctx.rectangle(1600, 560 + k*60, 230, 4); ctx.set_source_rgba(1, 1, 1, 0.08); ctx.fill()
        ctx.move_to(60, 600); ctx.line_to(700, 620); ctx.set_source_rgba(0.6, 0.6, 0.6, 0.6); ctx.set_line_width(2); ctx.stroke()
        for k, c in enumerate(('#c84a4a', '#4a6ac8', '#e8e0d0')):
            rrect(ctx, 160 + k*170, 604 + k*5, 110, 140, 6); ctx.set_source_rgba(*hexc(c, 0.8)); ctx.fill()
        ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 500, 400, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0, 0.05, 0.4))])); ctx.fill()
    return d

bgs.BUILDERS.update({'yard8_eve': lambda: yard('eve'), 'yard8_night': lambda: yard('night'), 'yard8_dawn': lambda: yard('dawn'), 'yard8_fest': lambda: yard('fest'),
                     'room8': lambda: room('lit'), 'room8_dark': lambda: room('dark'), 'room8_dawn': lambda: room('dawn'),
                     'ground8_eve': lambda: ground('eve'), 'ground8_night': lambda: ground('night'), 'terrace8': terrace})

if __name__ == '__main__':
    for n in ('yard8_eve', 'yard8_night', 'yard8_dawn', 'yard8_fest', 'room8', 'room8_dark', 'room8_dawn', 'ground8_eve', 'ground8_night', 'terrace8'):
        s = bgs.get(n); small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 960, 540); c = cairo.Context(small); c.scale(0.25, 0.25); c.set_source_surface(s); c.paint()
        small.write_to_png(f'/home/claude/det8/bg_{n}.png')
