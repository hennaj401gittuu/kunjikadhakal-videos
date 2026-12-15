"""Detective Arjun ep 10 backgrounds: Mariamma's hill bungalow, Vagamon.
'bung_eve' / 'bung_night' (rain night) / 'bung_wet' (after the rain: wet sheen + puddles): century-old bungalow with two-tier tiled roof, pillared
  veranda, lit windows, misty hills, tea rows, pine trees, gravel yard (car is drawn live).
'hall10' (birthday hall: banner, balloons, fireplace, staircase, cake table, front door right), 'bed10' (bedroom: window frame (shutters live),
dresser for the jewel box, cage hook, four-poster bed, lamp), 'kit10' (kitchen: wood stove, copper pots, shelves), 'up10' (Chacko's upstairs room).
Registered into bgs.BUILDERS (2x cached). All signs Malayalam."""
import math, random, cairo, sys
sys.path.append('/home/claude/det'); sys.path.append('/home/claude/pz'); sys.path.append('/home/claude/det6')
import mlpatch
from chars import hexc, mix, lt, dk, shade, vshade, ellipse, rrect, outline
import bgs
from bgs import lin, rad, glow, W, H
from bgs6 import tile_roof
from wd import text

FLOOR = 1000
YARD = 990
DOOR = (560, 520, 170, 390)        # bungalow front door (x, y, w, h)
CARX, CARY = 1480, 1010            # car centre / ground line
WIN = (1130, 230, 330, 380)        # bedroom window opening
BOXP = (560, 618)                  # jewel box bottom centre (on dresser top)
CAGE = (900, 330)                  # parrot cage centre
STOVE = (960, 700)                 # uruli centre on the stove (rim level)
BRASS = [(0, '#6a4a12'), (0.35, '#f2cf6a'), (0.6, '#c8962e'), (1, '#5a3c0c')]

def pine(ctx, x, y, s, col):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-8, -60, 16, 60); ctx.set_source_rgba(*hexc(dk(col, 0.4))); ctx.fill()
    for k in range(5):
        w = 110 - k*19; yy = -40 - k*62
        ctx.move_to(-w, yy); ctx.curve_to(-w*0.4, yy - 20, -20, yy - 70, 0, yy - 110); ctx.curve_to(20, yy - 70, w*0.4, yy - 20, w, yy); ctx.curve_to(w*0.3, yy + 14, -w*0.3, yy + 14, -w, yy); ctx.close_path()
        ctx.set_source(lin(ctx, -w, 0, w, 0, [(0, lt(col, 0.07)), (1, dk(col, 0.3))])); ctx.fill()
    ctx.restore()

def lit_window(ctx, x, y, w, h, on=True):
    if on: glow(ctx, x + w/2, y + h/2, w*1.5, (1, 0.8, 0.45), 0.35)
    rrect(ctx, x, y, w, h, 6); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#ffe6a0'), (1, '#f0a850')] if on else [(0, '#2a3a5a'), (1, '#18223a')])); ctx.fill()
    # curtains
    for sd in (0, 1):
        x0 = x if sd == 0 else x + w
        sg = 1 if sd == 0 else -1
        ctx.move_to(x0, y); ctx.line_to(x0 + sg*w*0.42, y); ctx.curve_to(x0 + sg*w*0.34, y + h*0.4, x0 + sg*w*0.12, y + h*0.6, x0 + sg*w*0.16, y + h); ctx.line_to(x0, y + h); ctx.close_path()
        ctx.set_source_rgba(*hexc('#b84a3a', 0.75 if on else 0.4)); ctx.fill()
    ctx.set_source_rgba(*hexc('#4a2a16')); ctx.set_line_width(10); rrect(ctx, x, y, w, h, 6); ctx.stroke()
    ctx.set_line_width(6); ctx.move_to(x + w/2, y); ctx.line_to(x + w/2, y + h); ctx.move_to(x, y + h*0.45); ctx.line_to(x + w, y + h*0.45); ctx.stroke()
    ctx.rectangle(x - 12, y + h, w + 24, 12); ctx.set_source_rgba(*hexc('#e8dcc4')); ctx.fill()

def bungalow(mode):
    night = mode != 'eve'
    def d(ctx):
        sky = {'eve': [(0, '#4a4a8a'), (0.5, '#e08a7a'), (1, '#fcd0a0')], 'night': [(0, '#050818'), (0.6, '#101a3a'), (1, '#26305a')], 'wet': [(0, '#060c24'), (0.6, '#142450'), (1, '#34487a')]}[mode]
        ctx.rectangle(0, 0, W, 820); ctx.set_source(lin(ctx, 0, 0, 0, 760, sky)); ctx.fill()
        rnd = random.Random(2)
        if mode == 'wet':
            for k in range(120):
                ctx.arc(rnd.uniform(0, W), rnd.uniform(0, 420), rnd.uniform(0.7, 2.1), 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, rnd.uniform(0.3, 0.9)); ctx.fill()
            glow(ctx, 1560, 170, 260, (0.8, 0.88, 1), 0.4); ctx.arc(1560, 170, 52, 0, 2*math.pi); ctx.set_source_rgba(0.96, 0.97, 0.92, 1); ctx.fill()
            for dx, dy, r in ((-16, -8, 10), (14, 12, 8), (6, -22, 6)): ctx.arc(1560 + dx, 170 + dy, r, 0, 2*math.pi); ctx.set_source_rgba(0.78, 0.8, 0.78, 0.6); ctx.fill()
        if mode == 'night':
            for k in range(14):
                ellipse(ctx, rnd.uniform(0, W), rnd.uniform(40, 260), rnd.uniform(160, 320), rnd.uniform(40, 80)); ctx.set_source_rgba(0.1, 0.12, 0.22, 0.55); ctx.fill()
        if mode == 'eve': glow(ctx, 1450, 520, 520, (1, 0.8, 0.5), 0.6)
        # layered hills with mist
        cols = {'eve': ['#b07a90', '#7a6a88', '#4a6a5a'], 'night': ['#18223f', '#111a30', '#0c1a1c'], 'wet': ['#24365f', '#182848', '#122a2a']}[mode]
        for k, (base, amp, c) in enumerate(zip((520, 610, 700), (110, 80, 60), cols)):
            ctx.move_to(0, H); ctx.line_to(0, base)
            for x in range(0, W + 41, 40): ctx.line_to(x, base - amp*(0.5 + 0.5*math.sin(x*0.0042*(1 + k*0.5) + k*2.1)) - 14*math.sin(x*0.02 + k))
            ctx.line_to(W, H); ctx.close_path(); ctx.set_source(lin(ctx, 0, base - amp, 0, base + 190, [(0, c), (1, dk(c, 0.3))])); ctx.fill()
            for j in range(6):
                ellipse(ctx, rnd.uniform(0, W), base + rnd.uniform(0, 70), rnd.uniform(240, 420), 26); ctx.set_source_rgba(1, 0.95, 0.95, 0.10 if mode == 'eve' else 0.05); ctx.fill()
        # tea rows on the near hill, right side
        tc = {'eve': '#3a7a4a', 'night': '#102a1e', 'wet': '#1a4030'}[mode]
        for r in range(6):
            yy = 730 + r*26
            for x in range(1060, W + 60, 46):
                ellipse(ctx, x + (r % 2)*23, yy + 10*math.sin(x*0.004), 30, 17); ctx.set_source_rgba(*hexc(lt(tc, 0.10) if (x//46 + r) % 2 else tc)); ctx.fill()
        for x, s in ((60, 1.15), (150, 0.9), (1190, 0.95), (1800, 1.2), (1890, 1.0)): pine(ctx, x, 900, s, {'eve': '#2a5a40', 'night': '#0c1c18', 'wet': '#143026'}[mode])
        # yard
        gc = {'eve': ('#b08a60', '#6a4c30'), 'night': ('#3a3230', '#1a1618'), 'wet': ('#4a3e3a', '#241e20')}[mode]
        ctx.rectangle(0, 890, W, H - 890); ctx.set_source(lin(ctx, 0, 890, 0, H, [(0, gc[0]), (1, gc[1])])); ctx.fill()
        for k in range(420):
            xx, yy = rnd.uniform(0, W), rnd.uniform(896, H); r = 1.5 + 4*(yy - 890)/190
            ellipse(ctx, xx, yy, r*1.5, r*0.7); ctx.set_source_rgba(*((1, 1, 1, 0.07) if k % 2 else (0, 0, 0, 0.14))); ctx.fill()
        if mode in ('wet', 'night'):
            ctx.rectangle(0, 890, W, H - 890); ctx.set_source(lin(ctx, 0, 890, 0, H, [(0, (0.6, 0.72, 1, 0.22)), (1, (0.4, 0.5, 0.9, 0.06))])); ctx.fill()
            for (px, py, rx, ry) in ((330, 1030, 190, 22), (880, 1000, 150, 16), (980, 1056, 170, 18), (120, 950, 90, 9), (1860, 1050, 120, 16)):
                ellipse(ctx, px, py, rx, ry); ctx.set_source(lin(ctx, 0, py - ry, 0, py + ry, [(0, '#8aa0d0'), (0.5, '#4a5c90'), (1, '#222e54')])); ctx.fill()
                ellipse(ctx, px - rx*0.2, py - ry*0.3, rx*0.45, ry*0.22); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
        # ---- house: back block, main block, veranda
        wall = {'eve': '#f2e2c4', 'night': '#6a6478', 'wet': '#847c8c'}[mode]; roof = {'eve': '#a8482c', 'night': '#4a2424', 'wet': '#5e2e2a'}[mode]
        ctx.rectangle(250, 300, 780, 260); ctx.set_source(lin(ctx, 250, 0, 1030, 0, [(0, lt(wall, 0.05)), (1, dk(wall, 0.25))])); ctx.fill()
        for wx in (320, 560, 800): lit_window(ctx, wx, 345, 120, 120, True if night else wx != 560)
        tile_roof(ctx, 240, 1040, 170, 130, roof)
        ctx.rectangle(820, 110, 60, 100); ctx.set_source_rgba(*hexc(dk(wall, 0.2))); ctx.fill(); ctx.rectangle(810, 100, 80, 16); ctx.set_source_rgba(*hexc(dk(roof, 0.2))); ctx.fill()
        for k in range(4):
            ellipse(ctx, 850 + k*18, 80 - k*30, 22 + k*9, 16 + k*6); ctx.set_source_rgba(1, 1, 1, 0.14 - k*0.025); ctx.fill()
        ctx.rectangle(190, 540, 900, 370); ctx.set_source(lin(ctx, 0, 540, 0, 910, [(0, dk(wall, 0.28)), (1, dk(wall, 0.05))])); ctx.fill()
        for wx in (280, 400 - 400 + 860): lit_window(ctx, wx, 590, 150, 200, True)
        x, y, w, h = DOOR
        rrect(ctx, x - 14, y + 14, w + 28, h - 14, 8); ctx.set_source_rgba(*hexc('#3a1e0e')); ctx.fill()
        ctx.rectangle(x, y + 30, w, h - 30); ctx.set_source(lin(ctx, x, 0, x + w, 0, [(0, '#8a4a22'), (0.5, '#6a3414'), (1, '#4a220c')])); ctx.fill()
        for sx in (x + 14, x + w/2 + 6):
            for sy in (y + 60, y + 210): rrect(ctx, sx, sy, w/2 - 20, 120, 6); ctx.set_source_rgba(0, 0, 0, 0.22); ctx.fill_preserve(); ctx.set_source_rgba(1, 0.8, 0.5, 0.18); ctx.set_line_width(3); ctx.stroke()
        ctx.arc(x + w/2 + 14, y + 200, 8, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f2cf6a')); ctx.fill()
        tile_roof(ctx, 170, 1110, 455, 100, lt(roof, 0.05))
        ctx.rectangle(130, 550, 1020, 14); ctx.set_source_rgba(*hexc(dk(roof, 0.4))); ctx.fill()
        for px in (200, 470, 800, 1075):
            ctx.rectangle(px - 14, 562, 28, 340); ctx.set_source(lin(ctx, px - 14, 0, px + 14, 0, [(0, lt(wall, 0.25)), (1, dk(wall, 0.3))])); ctx.fill()
            ctx.rectangle(px - 22, 562, 44, 16); ctx.rectangle(px - 22, 886, 44, 18); ctx.set_source_rgba(*hexc(lt(wall, 0.15))); ctx.fill()
        for (a, b) in ((214, 456), (814, 1061)):   # railing
            ctx.rectangle(a, 800, b - a, 9); ctx.rectangle(a, 880, b - a, 9); ctx.set_source_rgba(*hexc('#f0e6d0' if not night else '#9a94a0')); ctx.fill()
            for k in range(int((b - a)/22)): ctx.rectangle(a + 8 + k*22, 808, 7, 74); ctx.fill()
        ctx.rectangle(170, 900, 940, 22); ctx.set_source_rgba(*hexc('#8a3a2a' if not night else '#4a2a2c')); ctx.fill()
        for k in range(2): ctx.rectangle(530 - k*24, 920 + k*18, 230 + k*48, 18); ctx.set_source_rgba(*hexc(['#9a9088', '#7a7068'][k] if not night else ['#5a5460', '#444050'][k])); ctx.fill()
        # veranda lamp + name board + flower pots + fairy lights
        glow(ctx, 645, 600, 340, (1, 0.8, 0.45), 0.4 if night else 0.15)
        rrect(ctx, 350 + 470, 575 - 8, 0.01, 0.01, 0); ctx.new_path()
        rrect(ctx, 540, 470, 210, 60, 8); ctx.set_source_rgba(*hexc('#3a1e0e')); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#f2cf6a')); ctx.set_line_width(4); ctx.stroke()
        text(ctx, 'മഞ്ഞുവീട്', 645, 513, 36, '#ffe08a')
        for px in (240, 440, 850, 1030):
            ctx.move_to(px - 24, 862); ctx.line_to(px + 24, 862); ctx.line_to(px + 17, 902); ctx.line_to(px - 17, 902); ctx.close_path(); ctx.set_source_rgba(*hexc('#a8502e')); ctx.fill()
            for k in range(7): ctx.arc(px - 22 + k*7, 850 - (k % 3)*12, 9, 0, 2*math.pi); ctx.set_source_rgba(*hexc(['#e84a6a', '#3a8a4a', '#f2b83a'][k % 3])); ctx.fill()
        cols2 = ['#ff5a5a', '#ffd23f', '#5ad8ff', '#8aff7a']
        for k in range(36):
            xx = 150 + k*27.5; yy = 572 + 16*abs(math.sin(k*0.52)); c = cols2[k % 4]
            glow(ctx, xx, yy, 20, hexc(c)[:3], 0.5); ctx.arc(xx, yy, 5, 0, 2*math.pi); ctx.set_source_rgba(*hexc(c)); ctx.fill()
    return d

def wood_floor(ctx, c0='#8a5430', c1='#4a2814'):
    ctx.rectangle(0, FLOOR - 60, W, H - FLOOR + 60); ctx.set_source(lin(ctx, 0, FLOOR - 60, 0, H, [(0, c0), (1, c1)])); ctx.fill()
    for k in range(17): ctx.move_to(960 + (k - 8)*140, FLOOR - 60); ctx.line_to(960 + (k - 8)*215, H); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(2.5); ctx.stroke()
    for k, yy in enumerate((960, 995, 1040)): ctx.move_to(0, yy); ctx.line_to(W, yy); ctx.set_source_rgba(1, 0.85, 0.6, 0.05); ctx.set_line_width(5); ctx.stroke()

def panelled(ctx, top, bot, dado='#6a3c20', dy=700):
    ctx.rectangle(0, 0, W, FLOOR - 60); ctx.set_source(lin(ctx, 0, 0, 0, FLOOR, [(0, dk(top, 0.25)), (0.45, top), (1, bot)])); ctx.fill()
    ctx.rectangle(0, dy, W, FLOOR - 60 - dy); ctx.set_source(lin(ctx, 0, dy, 0, FLOOR - 60, [(0, lt(dado, 0.08)), (1, dk(dado, 0.3))])); ctx.fill()
    for k in range(16):
        rrect(ctx, 20 + k*122, dy + 34, 96, FLOOR - 60 - dy - 64, 5); ctx.set_source_rgba(0, 0, 0, 0.14); ctx.fill_preserve(); ctx.set_source_rgba(1, 0.85, 0.6, 0.13); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(0, dy - 10, W, 16); ctx.set_source(lin(ctx, 0, dy - 10, 0, dy + 6, [(0, lt(dado, 0.25)), (1, dk(dado, 0.2))])); ctx.fill()
    ctx.rectangle(0, 0, W, 46); ctx.set_source(lin(ctx, 0, 0, 0, 46, [(0, dk(dado, 0.3)), (1, dado)])); ctx.fill()

def frame_pic(ctx, x, y, w, h, kind):
    ctx.rectangle(x, y, w, h); ctx.set_source(lin(ctx, x, y, x + w, y + h, BRASS)); ctx.fill()
    ctx.rectangle(x + 12, y + 12, w - 24, h - 24); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#c8b48a'), (1, '#8a7048')] if kind == 'pair' else [(0, '#a8d0e8'), (1, '#4a8a5a')])); ctx.fill()
    if kind == 'pair':
        for (cx, c, hh) in ((x + w*0.36, '#3a2a20', 0), (x + w*0.64, '#f0e6d0', 8)):
            ctx.arc(cx, y + h*0.42 + hh, w*0.095, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#9a6a44')); ctx.fill()
            ctx.arc(cx, y + h*0.385 + hh, w*0.1, math.pi, 2*math.pi); ctx.set_source_rgba(*hexc('#2a1a12')); ctx.fill()
            ctx.save(); ctx.rectangle(x + 12, y + 12, w - 24, h - 24); ctx.clip(); ellipse(ctx, cx, y + h*0.92 + hh, w*0.17, h*0.34); ctx.set_source_rgba(*hexc(c)); ctx.fill(); ctx.restore()
    else:
        ctx.save(); ctx.rectangle(x + 12, y + 12, w - 24, h - 24); ctx.clip()
        ctx.move_to(x, y + h); ctx.line_to(x + w*0.3, y + h*0.4); ctx.line_to(x + w*0.55, y + h*0.7); ctx.line_to(x + w*0.78, y + h*0.35); ctx.line_to(x + w, y + h); ctx.close_path(); ctx.set_source_rgba(*hexc('#2a5a44')); ctx.fill(); ctx.restore()

def balloon(ctx, x, y, r, col):
    ctx.move_to(x, y + r*1.2); ctx.curve_to(x - 12, y + r*2, x + 14, y + r*2.6, x - 4, y + r*3.6); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(2); ctx.stroke()
    ellipse(ctx, x, y, r, r*1.2); ctx.set_source(rad(x - r*0.3, y - r*0.4, r*0.05, r*1.5, [(0, hexc(lt(col, 0.55))), (0.5, hexc(col)), (1, hexc(dk(col, 0.35)))])); ctx.fill()
    ellipse(ctx, x - r*0.35, y - r*0.5, r*0.16, r*0.26); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill()

def hall():
    def d(ctx):
        panelled(ctx, '#e0a868', '#c88a50')
        for k in range(60):
            xx, yy = 40 + (k % 15)*130, 110 + (k//15)*150
            ctx.arc(xx + (k//15 % 2)*65, yy, 7, 0, 2*math.pi); ctx.set_source_rgba(1, 0.95, 0.75, 0.10); ctx.fill()
        # staircase at the left back
        for k in range(9):
            x = -20 + k*52; y = 920 - k*62
            ctx.rectangle(x, y, 420 - k*0, 62); ctx.save(); ctx.clip(); ctx.rectangle(x, y, 62, 62); ctx.set_source(lin(ctx, x, 0, x + 62, 0, [(0, '#8a5228'), (1, '#5a3014')])); ctx.fill(); ctx.restore()
            ctx.rectangle(x - 8, y - 8, 72, 12); ctx.set_source_rgba(*hexc('#b87a44')); ctx.fill()
            ctx.rectangle(x + 24, y - 120, 9, 114); ctx.set_source_rgba(*hexc('#5a3014')); ctx.fill()
            ctx.rectangle(x, y + 60, 62, 940 - y - 60 if y + 60 < 940 else 0); ctx.set_source_rgba(*hexc('#4a2812')); ctx.fill()
        ctx.move_to(-20, 800); ctx.line_to(9*52, 800 - 9*62 + 20); ctx.set_source_rgba(*hexc('#3a1c0a')); ctx.set_line_width(20); ctx.stroke()
        # fireplace centre
        rrect(ctx, 780, 520, 360, 430, 8); ctx.set_source(lin(ctx, 780, 0, 1140, 0, [(0, '#9a8a80'), (0.5, '#b8a89a'), (1, '#7a6a60')])); ctx.fill()
        rnd = random.Random(5)
        for j in range(9):
            for i in range(6):
                rrect(ctx, 784 + i*60 + (j % 2)*18 - 10, 560 + j*43, 54, 37, 8); ctx.save(); ctx.clip(); ctx.rectangle(780, 520, 360, 430); ctx.set_source_rgba(0.3 + rnd.random()*0.15, 0.25, 0.22, 0.28); ctx.fill(); ctx.restore()
        ctx.move_to(850, 945); ctx.line_to(850, 740); ctx.curve_to(850, 650, 1070, 650, 1070, 740); ctx.line_to(1070, 945); ctx.close_path(); ctx.set_source_rgba(*hexc('#1a0e0a')); ctx.fill()
        glow(ctx, 960, 880, 240, (1, 0.5, 0.15), 0.75)
        for k, (dx, hh) in enumerate(((-60, 80), (-25, 130), (15, 150), (55, 95))):
            ctx.move_to(960 + dx - 30, 925); ctx.curve_to(960 + dx - 34, 925 - hh*0.5, 960 + dx - 4, 925 - hh*0.6, 960 + dx, 925 - hh); ctx.curve_to(960 + dx + 12, 925 - hh*0.55, 960 + dx + 34, 925 - hh*0.5, 960 + dx + 28, 925); ctx.close_path()
            ctx.set_source(lin(ctx, 0, 925 - hh, 0, 925, [(0, '#ffd23f'), (1, '#f0561a')])); ctx.fill()
        for k in (-1, 1): ctx.save(); ctx.translate(960, 925); ctx.rotate(0.12*k); rrect(ctx, -80, -12, 160, 24, 12); ctx.set_source_rgba(*hexc('#4a2814')); ctx.fill(); ctx.restore()
        ctx.rectangle(756, 500, 408, 30); ctx.set_source(lin(ctx, 0, 500, 0, 530, [(0, '#8a5228'), (1, '#4a2812')])); ctx.fill()
        frame_pic(ctx, 850, 250, 220, 220, 'pair')
        for (cx) in (800, 1120):
            ctx.rectangle(cx - 6, 460, 12, 40); ctx.set_source_rgba(*hexc('#f8f2e0')); ctx.fill(); glow(ctx, cx, 450, 60, (1, 0.8, 0.4), 0.6); ellipse(ctx, cx, 450, 5, 12); ctx.set_source_rgba(1, 0.85, 0.4, 1); ctx.fill()
        # banner
        ctx.move_to(420, 90); ctx.curve_to(760, 190, 1160, 190, 1500, 90); ctx.line_to(1500, 160); ctx.curve_to(1160, 262, 760, 262, 420, 160); ctx.close_path(); ctx.set_source(lin(ctx, 0, 90, 0, 250, [(0, '#e8405a'), (1, '#a81e3a')])); ctx.fill()
        text(ctx, 'പിറന്നാൾ ആശംസകൾ – 75', 960, 222, 54, '#ffffff')
        # front door right
        ctx.rectangle(1560, 300, 250, 642); ctx.set_source_rgba(*hexc('#3a1c0a')); ctx.fill()
        ctx.rectangle(1580, 320, 210, 622); ctx.set_source(lin(ctx, 1580, 0, 1790, 0, [(0, '#9a5a2c'), (0.5, '#7a4018'), (1, '#54280c')])); ctx.fill()
        for sy in (360, 640): rrect(ctx, 1606, sy, 158, 240, 8); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.fill_preserve(); ctx.set_source_rgba(1, 0.8, 0.5, 0.2); ctx.set_line_width(4); ctx.stroke()
        ctx.arc(1602, 620, 12, 0, 2*math.pi); ctx.set_source(rad(1598, 616, 1, 13, [(0, hexc('#fff0b0')), (1, hexc('#a8781e'))])); ctx.fill()
        lit_window(ctx, 1270, 340, 190, 260, False)
        frame_pic(ctx, 560, 320, 160, 130, 'hill')
        # carpet + cake table (cake drawn live)
        wood_floor(ctx)
        ellipse(ctx, 960, 1030, 720, 60); ctx.set_source(rad(960, 1030, 60, 720, [(0, hexc('#c83a4a')), (0.8, hexc('#8a1e30')), (1, hexc('#e0b050'))])); ctx.fill()
        cols = ['#e8405a', '#ffd23f', '#3aa8e8', '#5ac86a', '#c05ae0', '#ff8a3a']
        for k, (x, y, r) in enumerate(((470, 150, 46), (540, 200, 40), (430, 235, 38), (1450, 150, 46), (1385, 205, 40), (1500, 225, 40), (1850, 180, 46), (1890, 260, 38), (90, 150, 44), (160, 205, 38))): balloon(ctx, x, y, r, cols[k % 6])
        glow(ctx, 960, 300, 900, (1, 0.85, 0.55), 0.18)
    return d

def bed():
    def d(ctx):
        panelled(ctx, '#7a8ab0', '#5a6a94', '#5a3420')
        for k in range(70):
            xx, yy = 30 + (k % 14)*142 + (k//14 % 2)*70, 100 + (k//14)*128
            for j in range(5): a = j*1.256; ellipse(ctx, xx + 8*math.cos(a), yy + 8*math.sin(a), 5, 5); ctx.set_source_rgba(1, 1, 1, 0.09); ctx.fill()
        # window opening with the dark garden (shutters live)
        x, y, w, h = WIN
        ctx.rectangle(x, y, w, h); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#0a1430'), (0.6, '#24386a'), (1, '#141e2c')])); ctx.fill()
        ctx.arc(x + 240, y + 80, 28, 0, 2*math.pi); ctx.set_source_rgba(0.95, 0.96, 0.9, 1); ctx.fill(); glow(ctx, x + 240, y + 80, 120, (0.8, 0.88, 1), 0.4)
        ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
        for px, s in ((x + 50, 0.62), (x + 130, 0.5), (x + 300, 0.7)): pine(ctx, px, y + h - 20, s, '#10261e')
        ctx.rectangle(x, y + h - 46, w, 46); ctx.set_source_rgba(*hexc('#3a2a24')); ctx.fill()
        for k in range(3): ellipse(ctx, x + 60 + k*110, y + h - 20, 46, 8); ctx.set_source_rgba(0.5, 0.62, 0.9, 0.75); ctx.fill()
        ctx.restore()
        ctx.set_source_rgba(*hexc('#f0e6d4')); ctx.set_line_width(20); ctx.rectangle(x - 8, y - 8, w + 16, h + 16); ctx.stroke()
        ctx.rectangle(x - 34, y + h + 10, w + 68, 22); ctx.set_source(lin(ctx, 0, y + h + 10, 0, y + h + 32, [(0, '#ffffff'), (1, '#b8ac98')])); ctx.fill()
        # bed on the right (four-poster)
        for px in (1560, 1900): ctx.rectangle(px - 13, 330, 26, 620); ctx.set_source(lin(ctx, px - 13, 0, px + 13, 0, [(0, '#8a5228'), (1, '#3a1c0a')])); ctx.fill(); ctx.arc(px, 322, 20, 0, 2*math.pi); ctx.fill()
        ctx.rectangle(1560, 560, 360, 160); ctx.set_source(lin(ctx, 0, 560, 0, 720, [(0, '#7a4420'), (1, '#4a2410')])); ctx.fill()
        rrect(ctx, 1540, 730, 420, 190, 20); ctx.set_source(lin(ctx, 0, 730, 0, 920, [(0, '#f4ecf0'), (1, '#b8a8c0')])); ctx.fill()
        rrect(ctx, 1600, 690, 240, 80, 34); ctx.set_source(lin(ctx, 0, 690, 0, 770, [(0, '#ffffff'), (1, '#d0c8d8')])); ctx.fill()
        rrect(ctx, 1540, 800, 420, 130, 16); ctx.set_source(lin(ctx, 0, 800, 0, 930, [(0, '#b84a6a'), (1, '#6a1e3a')])); ctx.fill()
        for k in range(6): ctx.arc(1580 + k*66, 862, 13, 0, 2*math.pi); ctx.set_source_rgba(1, 0.85, 0.5, 0.45); ctx.fill()
        # dresser with mirror
        rrect(ctx, 400, 260, 320, 320, 150); ctx.set_source(lin(ctx, 400, 0, 720, 0, BRASS)); ctx.fill()
        rrect(ctx, 418, 278, 284, 296, 136); ctx.set_source(lin(ctx, 418, 278, 702, 574, [(0, '#c8dcf0'), (0.5, '#8aa4c8'), (1, '#5a7098')])); ctx.fill()
        ctx.move_to(450, 520); ctx.line_to(600, 290); ctx.line_to(640, 290); ctx.line_to(490, 540); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.22); ctx.fill()
        ctx.rectangle(330, 618, 460, 26); ctx.set_source(lin(ctx, 0, 618, 0, 644, [(0, '#b87a44'), (1, '#6a3a18')])); ctx.fill()
        ctx.rectangle(350, 644, 420, 290); ctx.set_source(lin(ctx, 350, 0, 770, 0, [(0, '#8a5228'), (0.5, '#7a4420'), (1, '#4a2410')])); ctx.fill()
        for j in range(3):
            for i in range(2):
                rrect(ctx, 368 + i*200, 660 + j*88, 184, 74, 6); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill_preserve(); ctx.set_source_rgba(1, 0.8, 0.5, 0.22); ctx.set_line_width(3); ctx.stroke()
                ctx.arc(460 + i*200, 697 + j*88, 9, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f2cf6a')); ctx.fill()
        for k, (xx, c, hh) in enumerate(((372, '#e88aa8', 52), (402, '#8ac8e8', 40), (738, '#f2cf6a', 60))):
            rrect(ctx, xx - 12, 618 - hh, 24, hh, 6); ctx.set_source(lin(ctx, xx - 12, 0, xx + 12, 0, [(0, lt(c, 0.35)), (1, dk(c, 0.25))])); ctx.fill(); ctx.rectangle(xx - 5, 606 - hh, 10, 14); ctx.set_source_rgba(*hexc('#f2cf6a')); ctx.fill()
        # cage hook from the ceiling
        ctx.move_to(CAGE[0], 46); ctx.line_to(CAGE[0], CAGE[1] - 118); ctx.set_source_rgba(*hexc('#c8962e')); ctx.set_line_width(4); ctx.stroke()
        frame_pic(ctx, 130, 250, 190, 190, 'pair')
        # wardrobe edge left + lamp
        ctx.rectangle(0, 180, 90, 760); ctx.set_source(lin(ctx, 0, 0, 90, 0, [(0, '#4a2410'), (1, '#7a4420')])); ctx.fill()
        wood_floor(ctx, '#7a4a30', '#3a2014')
        ellipse(ctx, 1050, 1025, 420, 42); ctx.set_source(rad(1050, 1025, 40, 420, [(0, hexc('#e0c8a0')), (0.75, hexc('#a87848')), (1, hexc('#6a3a2a'))])); ctx.fill()
        glow(ctx, 600, 300, 820, (1, 0.85, 0.6), 0.28)
    return d

def kitchen():
    def d(ctx):
        ctx.rectangle(0, 0, W, FLOOR - 60); ctx.set_source(lin(ctx, 0, 0, 0, FLOOR, [(0, '#8a6a48'), (0.5, '#d0a878'), (1, '#b08458')])); ctx.fill()
        for j in range(8):
            for i in range(26):
                rrect(ctx, 620 + i*52, 400 + j*38, 48, 34, 4); ctx.save(); ctx.clip(); ctx.rectangle(620, 400, 1300, 300); ctx.set_source_rgba(*hexc('#f0e8d8' if (i + j) % 4 else '#4a8a9a', 0.9)); ctx.fill(); ctx.restore()
        ctx.rectangle(0, 0, W, 60); ctx.set_source_rgba(*hexc('#3a200c')); ctx.fill()
        for k in range(9): ctx.rectangle(k*240 + 40, 0, 40, 92); ctx.set_source(lin(ctx, 0, 0, 0, 92, [(0, '#5a3214'), (1, '#2a1406')])); ctx.fill()
        # hanging pots
        ctx.rectangle(620, 170, 720, 10); ctx.set_source_rgba(*hexc('#4a4a52')); ctx.fill()
        for k in range(7):
            x = 670 + k*100; r = 34 + (k % 3)*7
            ctx.move_to(x, 178); ctx.line_to(x, 224); ctx.set_source_rgba(*hexc('#4a4a52')); ctx.set_line_width(6); ctx.stroke()
            ctx.arc(x, 224 + r, r, 0, 2*math.pi); ctx.set_source(rad(x - 10, 214 + r, 3, r*1.2, [(0, hexc('#ffd0a0')), (0.5, hexc('#c8703a')), (1, hexc('#6a3010'))])); ctx.fill()
            ctx.arc(x, 224 + r, r*0.68, 0, 2*math.pi); ctx.set_source_rgba(0.25, 0.1, 0.04, 0.35); ctx.fill()
        # shelves with jars (left)
        for yy in (330, 480, 630):
            ctx.rectangle(60, yy, 500, 16); ctx.set_source(lin(ctx, 0, yy, 0, yy + 16, [(0, '#9a6a3a'), (1, '#4a2a10')])); ctx.fill()
            for k in range(7):
                c = ['#c83a2a', '#e0a82a', '#6a8a3a', '#8a4a22', '#f0e6d0'][(k + yy//50) % 5]; x = 78 + k*68
                rrect(ctx, x, yy - 84, 52, 84, 8); ctx.set_source(lin(ctx, x, 0, x + 52, 0, [(0, lt(c, 0.35)), (0.5, c), (1, dk(c, 0.35))])); ctx.fill()
                rrect(ctx, x - 2, yy - 96, 56, 16, 5); ctx.set_source_rgba(*hexc('#b8b8c0')); ctx.fill()
        # window (night)
        lit_window(ctx, 1500, 210, 240, 170, False)
        # stove block
        ctx.rectangle(620, 720, 1300, 222); ctx.set_source(lin(ctx, 0, 720, 0, 942, [(0, '#a8502e'), (1, '#5a2412')])); ctx.fill()
        for j in range(5):
            for i in range(15): rrect(ctx, 624 + i*88 + (j % 2)*40 - 20, 740 + j*41, 82, 35, 4); ctx.save(); ctx.clip(); ctx.rectangle(620, 720, 1300, 222); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill(); ctx.restore()
        ctx.rectangle(600, 704, 1320, 26); ctx.set_source(lin(ctx, 0, 704, 0, 730, [(0, '#7a7478'), (1, '#3a3638')])); ctx.fill()
        # fire hole under the uruli
        ctx.move_to(860, 940); ctx.line_to(860, 830); ctx.curve_to(860, 770, 1060, 770, 1060, 830); ctx.line_to(1060, 940); ctx.close_path(); ctx.set_source_rgba(*hexc('#140806')); ctx.fill()
        glow(ctx, 960, 890, 220, (1, 0.5, 0.15), 0.8)
        for k, (dx, hh) in enumerate(((-50, 60), (-15, 100), (20, 110), (52, 66))):
            ctx.move_to(960 + dx - 26, 938); ctx.curve_to(960 + dx - 28, 938 - hh*0.5, 960 + dx, 938 - hh*0.6, 960 + dx, 938 - hh); ctx.curve_to(960 + dx + 10, 938 - hh*0.5, 960 + dx + 28, 938 - hh*0.5, 960 + dx + 24, 938); ctx.close_path()
            ctx.set_source(lin(ctx, 0, 938 - hh, 0, 938, [(0, '#ffd23f'), (1, '#f0561a')])); ctx.fill()
        # counter items: coconut halves, banana leaf, steel tumblers
        for k in range(3):
            ellipse(ctx, 1300 + k*90, 690, 40, 22); ctx.set_source_rgba(*hexc('#5a3418')); ctx.fill(); ellipse(ctx, 1300 + k*90, 684, 34, 16); ctx.set_source_rgba(*hexc('#fbf8f0')); ctx.fill()
        for k in range(5):
            x = 1600 + k*54; ctx.move_to(x - 20, 630); ctx.line_to(x + 20, 630); ctx.line_to(x + 15, 704); ctx.line_to(x - 15, 704); ctx.close_path(); ctx.set_source(lin(ctx, x - 20, 0, x + 20, 0, [(0, '#8a8e98'), (0.4, '#f4f6fa'), (1, '#5a5e68')])); ctx.fill()
        ctx.rectangle(0, FLOOR - 60, W, H); ctx.set_source(lin(ctx, 0, FLOOR - 60, 0, H, [(0, '#8a3222'), (1, '#4a140c')])); ctx.fill()
        for k in range(12): ctx.move_to(960 + (k - 6)*190, FLOOR - 60); ctx.line_to(960 + (k - 6)*280, H); ctx.set_source_rgba(0, 0, 0, 0.14); ctx.set_line_width(2.5); ctx.stroke()
        # firewood stack
        for j in range(3):
            for i in range(5 - j):
                x = 120 + i*66 + j*33; yy = 950 - j*50
                ctx.arc(x, yy, 30, 0, 2*math.pi); ctx.set_source(rad(x, yy, 3, 30, [(0, hexc('#e8c090')), (0.75, hexc('#b88450')), (1, hexc('#5a3418'))])); ctx.fill()
        glow(ctx, 960, 500, 800, (1, 0.8, 0.5), 0.2)
    return d

def upstairs():
    def d(ctx):
        panelled(ctx, '#8ab0a0', '#6a9484', '#5a3420')
        for k in range(48): ctx.rectangle(k*42, 46, 14, 644); ctx.set_source_rgba(1, 1, 1, 0.05); ctx.fill()
        lit_window(ctx, 300, 260, 230, 290, False)
        frame_pic(ctx, 640, 270, 200, 160, 'hill'); frame_pic(ctx, 1000, 240, 200, 220, 'pair')
        # bed
        ctx.rectangle(1330, 470, 500, 260); ctx.set_source(lin(ctx, 0, 470, 0, 730, [(0, '#8a5228'), (1, '#4a2410')])); ctx.fill()
        rrect(ctx, 1310, 740, 560, 190, 20); ctx.set_source(lin(ctx, 0, 740, 0, 930, [(0, '#ffffff'), (1, '#b8c8d0')])); ctx.fill()
        rrect(ctx, 1400, 690, 300, 86, 36); ctx.set_source_rgba(0.97, 0.98, 1, 1); ctx.fill()
        rrect(ctx, 1310, 810, 560, 125, 16); ctx.set_source(lin(ctx, 0, 810, 0, 935, [(0, '#3a7a9a'), (1, '#1a3a54')])); ctx.fill()
        wood_floor(ctx, '#7a4a30', '#3a2014')
        # side table with medicines
        ctx.rectangle(560, 700, 260, 20); ctx.set_source(lin(ctx, 0, 700, 0, 720, [(0, '#b87a44'), (1, '#6a3a18')])); ctx.fill()
        for x in (576, 786): ctx.rectangle(x, 720, 20, 240); ctx.set_source_rgba(*hexc('#5a3014')); ctx.fill()
        for k, c in enumerate(('#e8783a', '#4aa8d8', '#e8e8ec')): rrect(ctx, 580 + k*34, 650, 26, 50, 5); ctx.set_source(lin(ctx, 580 + k*34, 0, 606 + k*34, 0, [(0, lt(c, 0.3)), (1, dk(c, 0.3))])); ctx.fill(); ctx.rectangle(582 + k*34, 642, 22, 10); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        glow(ctx, 900, 260, 900, (1, 0.9, 0.7), 0.22)
    return d

bgs.BUILDERS.update({'bung_eve': lambda: bungalow('eve'), 'bung_night': lambda: bungalow('night'), 'bung_wet': lambda: bungalow('wet'),
                     'hall10': hall, 'bed10': bed, 'kit10': kitchen, 'up10': upstairs})

if __name__ == '__main__':
    for n in ('bung_eve', 'bung_night', 'bung_wet', 'hall10', 'bed10', 'kit10', 'up10'):
        s = bgs.get(n); small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 960, 540); c = cairo.Context(small); c.scale(0.25, 0.25); c.set_source_surface(s); c.paint()
        small.write_to_png(f'/home/claude/det10/out/bg_{n}.png')
