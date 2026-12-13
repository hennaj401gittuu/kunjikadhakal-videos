"""Detective Arjun ep 9 backgrounds: Ibrahim Antiques, Jew Town, Mattancherry (Kochi).
'street9_eve' / 'street9_night' / 'street9_day' (old Dutch-era street: yellow and blue buildings with wooden balconies, the antique shop
  with arched wooden doors, Malayalam board, brass urulis and a carved wooden elephant outside, clock tower, warehouses, street lamp),
'shop9' / 'shop9_eve' (shop interior: carved counter with a drawer, shelves of brass lamps / wooden elephants / clocks / kindis,
  glass display case on a teak pedestal (drawn live: lining + kannadi), brass hanging lamp above the case, bead curtain to the back room),
'back9' (back-room workshop: bench, polish tins, rags, window onto the canal), 'school9' (government school gate with a watchman's desk).
Registered into bgs.BUILDERS (2x cached). All signs Malayalam (mltext via mlpatch)."""
import math, random, cairo, sys
sys.path.append('/home/claude/det'); sys.path.append('/home/claude/pz'); sys.path.append('/home/claude/det6')
import mlpatch
from chars import hexc, mix, lt, dk, shade, vshade, ellipse, rrect, outline
import bgs
from bgs import lin, rad, glow, palm, W, H
from bgs6 import tile_roof, sign
from wd import text

FLOOR = 1000                         # interior floor
STREET = 990                         # street floor line for people
SHOPDOOR = (1060, 470, 330, 470)     # shop doorway on the street (x, y, w, h)
CASE = (1090, 430, 360, 300)         # glass display case (x, y, w, h); pedestal below to FLOOR
MIR = (1270, 590)                    # kannadi centre inside the case
LAMP = (1270, 150)                   # hanging lamp above the case
COUNTER = (110, 640, 560, 360)       # counter front
DRAWER = (300, 700, 200, 70)         # drawer on the counter front
CURTAIN = (1600, 300, 230, 700)      # bead curtain to the back room
BENCH = (700, 760, 900, 240)         # workshop bench (back room)
GATE = (760, 380, 560, 600)          # school gate

BRASS = [(0, '#6a4a10'), (0.35, '#f8d878'), (0.6, '#c8a040'), (1, '#5a3a08')]

def stars(ctx, n=150, seed=3, ymax=420, a=1.0):
    rnd = random.Random(seed)
    for k in range(n):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(0, ymax), rnd.uniform(0.6, 2.0), 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, rnd.uniform(0.3, 0.9)*a); ctx.fill()

def board(ctx, x, y, w, h, lab, bg='#1e3a2a', fg='#f8d878', size=46):
    rrect(ctx, x, y, w, h, 10); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, lt(bg, 0.12)), (1, dk(bg, 0.3))])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
    ctx.set_source_rgba(*hexc('#d8b860', 0.8)); ctx.set_line_width(4); rrect(ctx, x + 8, y + 8, w - 16, h - 16, 6); ctx.stroke()
    s = size
    from wd import text_w
    while s > 16 and text_w(ctx, lab, s) > w - 50: s *= 0.93
    text(ctx, lab, x + w/2, y + h/2 + s*0.36, s, fg)

def shutters(ctx, x, y, w, h, col='#2a6a7a', open_=False):
    if open_:
        for sx in (x - w*0.5, x + w):
            ctx.rectangle(sx, y, w*0.5, h); ctx.set_source(lin(ctx, sx, 0, sx + w*0.5, 0, [(0, lt(col, 0.1)), (1, dk(col, 0.3))])); ctx.fill()
    else:
        ctx.rectangle(x, y, w, h); ctx.set_source(lin(ctx, x, 0, x + w, 0, [(0, lt(col, 0.08)), (1, dk(col, 0.3))])); ctx.fill()
        ctx.move_to(x + w/2, y); ctx.line_to(x + w/2, y + h); ctx.set_source_rgba(0, 0, 0, 0.4); ctx.set_line_width(3); ctx.stroke()
        for k in range(1, 6):
            ctx.move_to(x + 6, y + k*h/6); ctx.line_to(x + w - 6, y + k*h/6); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(2); ctx.stroke()

def building(ctx, x, w, top, col, mode, storeys=2, balcony=True, seed=1):
    base = 960
    dark = mode == 'night'
    c = col if not dark else mix(col, '#0a1030', 0.62)
    ctx.rectangle(x, top, w, base - top); ctx.set_source(lin(ctx, x, 0, x + w, 0, [(0, lt(c, 0.08)), (0.7, c), (1, dk(c, 0.25))])); ctx.fill()
    rnd = random.Random(seed)
    for k in range(12):   # weathering stains
        ctx.rectangle(x + rnd.uniform(0, w - 40), top + rnd.uniform(0, base - top - 60), rnd.uniform(20, 70), rnd.uniform(30, 120))
        ctx.set_source_rgba(0.2, 0.15, 0.1, 0.06); ctx.fill()
    tile_roof(ctx, x - 10, x + w + 10, top - 70, 70, '#8a3a22' if not dark else '#3a1a14')
    ctx.rectangle(x, top, w, 16); ctx.set_source_rgba(*hexc(dk(c, 0.35))); ctx.fill()
    nwin = max(2, int(w/170))
    for i in range(nwin):
        wx = x + (i + 0.5)*w/nwin - 45
        for s in range(storeys):
            wy = top + 60 + s*220
            if s == storeys - 1 and wy + 160 > base - 200: continue
            lit = dark and rnd.random() < 0.6
            ctx.rectangle(wx, wy, 90, 140)
            ctx.set_source_rgba(*(hexc('#f8c860') if lit else hexc(dk(c, 0.55)))); ctx.fill()
            if lit: glow(ctx, wx + 45, wy + 70, 110, (1, 0.8, 0.4), 0.25)
            shutters(ctx, wx, wy, 90, 140, '#2a6a7a' if seed % 2 else '#6a3a1e', open_=True)
            ctx.move_to(wx - 8, wy - 6); ctx.curve_to(wx + 20, wy - 40, wx + 70, wy - 40, wx + 98, wy - 6); ctx.set_source_rgba(*hexc(lt(c, 0.25))); ctx.set_line_width(8); ctx.stroke()
    if balcony:
        by = top + 230
        ctx.rectangle(x + 20, by, w - 40, 16); ctx.set_source_rgba(*hexc('#5a3418' if not dark else '#24140a')); ctx.fill()
        for k in range(int((w - 40)/26)):
            ctx.rectangle(x + 26 + k*26, by - 60, 8, 60); ctx.set_source_rgba(*hexc('#6a4020' if not dark else '#2a160a')); ctx.fill()
        ctx.rectangle(x + 20, by - 66, w - 40, 10); ctx.set_source_rgba(*hexc('#6a4020' if not dark else '#2a160a')); ctx.fill()

def uruli(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 6, 130, 22); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    ctx.move_to(-130, -70); ctx.curve_to(-125, 10, 125, 10, 130, -70); ctx.close_path(); ctx.set_source(lin(ctx, -130, 0, 130, 0, BRASS)); ctx.fill()
    ellipse(ctx, 0, -70, 130, 22); ctx.set_source(lin(ctx, -130, 0, 130, 0, [(0, '#4a3008'), (0.5, '#8a6a20'), (1, '#4a3008')])); ctx.fill()
    for sx in (-1, 1):
        ctx.arc(sx*140, -62, 18, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#a8802a')); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()

def wood_elephant(ctx, x, y, s=1.0, col='#5a3418'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 4, 120, 16); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    for lx in (-70, -30, 30, 70): rrect(ctx, lx - 16, -110, 32, 112, 8); ctx.set_source(lin(ctx, lx - 16, 0, lx + 16, 0, [(0, lt(col, 0.15)), (1, dk(col, 0.3))])); ctx.fill()
    ellipse(ctx, 0, -150, 110, 70); ctx.set_source(rad(-20, -180, 10, 120, [(0, hexc(lt(col, 0.25))), (1, hexc(dk(col, 0.2)))])); ctx.fill()
    ellipse(ctx, 105, -175, 50, 50); ctx.set_source(rad(95, -190, 5, 60, [(0, hexc(lt(col, 0.25))), (1, hexc(dk(col, 0.2)))])); ctx.fill()
    ctx.move_to(140, -170); ctx.curve_to(185, -120, 170, -60, 150, -40); ctx.set_source_rgba(*hexc(dk(col, 0.1))); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.move_to(130, -150); ctx.curve_to(165, -140, 175, -120, 170, -110); ctx.set_source_rgba(0.95, 0.92, 0.85, 1); ctx.set_line_width(8); ctx.stroke()
    ellipse(ctx, 80, -170, 26, 40); ctx.set_source_rgba(*hexc(dk(col, 0.25))); ctx.fill()
    ctx.arc(118, -190, 5, 0, 2*math.pi); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
    ctx.restore()

def brass_lamp(ctx, x, y, s=1.0, shine=1.0, col_dull='#5a4a2a'):
    """nilavilakku (standing brass lamp); shine 0 = dull/blackened, 1 = polished"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    st = [(k, mix(mix(c, col_dull, 1 - shine), c, 0)) for k, c in BRASS]
    ellipse(ctx, 0, 4, 110, 18); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    ctx.move_to(-100, 0); ctx.curve_to(-90, -40, -30, -50, -20, -80); ctx.line_to(20, -80); ctx.curve_to(30, -50, 90, -40, 100, 0); ctx.close_path(); ctx.set_source(lin(ctx, -100, 0, 100, 0, st)); ctx.fill()
    rrect(ctx, -12, -420, 24, 350, 8); ctx.set_source(lin(ctx, -12, 0, 12, 0, st)); ctx.fill()
    for yy in (-150, -260, -360): ellipse(ctx, 0, yy, 24, 12); ctx.set_source(lin(ctx, -24, 0, 24, 0, st)); ctx.fill()
    ctx.move_to(-95, -430); ctx.curve_to(-80, -470, 80, -470, 95, -430); ctx.curve_to(60, -405, -60, -405, -95, -430); ctx.set_source(lin(ctx, -95, 0, 95, 0, st)); ctx.fill()
    ctx.move_to(0, -560); ctx.curve_to(30, -520, 18, -480, 0, -460); ctx.curve_to(-18, -480, -30, -520, 0, -560); ctx.set_source(lin(ctx, -30, 0, 30, 0, st)); ctx.fill()
    if shine > 0.5:
        for k in range(5):
            a = shine - 0.5
            ctx.move_to(-6 + k*40 - 80, -440 + (k % 2)*300); ctx.line_to(-6 + k*40 - 80, -420 + (k % 2)*300)
            ctx.set_source_rgba(1, 1, 0.9, 0.7*a*2); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def street(mode):
    def d(ctx):
        sky_st = {'eve': [(0, '#3a3a7a'), (0.5, '#c8708a'), (1, '#f8b878')], 'night': [(0, '#03061a'), (0.6, '#0c1840'), (1, '#1c2c60')],
                  'day': [(0, '#5aa0e8'), (0.7, '#a8d0f0'), (1, '#e8f0f0')]}[mode]
        ctx.rectangle(0, 0, W, 960); ctx.set_source(lin(ctx, 0, 0, 0, 700, sky_st)); ctx.fill()
        ctx.rectangle(0, 700, W, 260); ctx.set_source_rgba(*hexc({'eve': '#4a3040', 'night': '#060a1a', 'day': '#8a9aa8'}[mode])); ctx.fill()
        if mode == 'night': stars(ctx)
        if mode == 'eve': glow(ctx, 1500, 560, 500, (1, 0.7, 0.4), 0.5)
        if mode == 'day':
            for cx, cy, r in ((300, 140, 60), (380, 130, 70), (460, 150, 55), (1400, 100, 50), (1470, 90, 60)):
                ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
        # far: clock tower + palms
        far = {'eve': '#5a3a5a', 'night': '#0a1028', 'day': '#9ab0c0'}[mode]
        ctx.rectangle(860, 160, 120, 500); ctx.set_source_rgba(*hexc(far)); ctx.fill()
        ctx.move_to(840, 170); ctx.line_to(920, 90); ctx.line_to(1000, 170); ctx.close_path(); ctx.fill()
        ctx.arc(920, 240, 36, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f8f0d8' if mode != 'night' else '#f8e0a0')); ctx.fill()
        ctx.move_to(920, 240); ctx.line_to(920, 214); ctx.move_to(920, 240); ctx.line_to(938, 248); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.set_line_width(4); ctx.stroke()
        for k, x in enumerate((60, 760, 1760, 1880)): palm(ctx, x, 700, 0.8 + 0.1*(k % 2), far)
        # buildings
        building(ctx, -20, 520, 330, '#e8c860', mode, 2, True, 1)
        building(ctx, 520, 470, 380, '#f0e8d8', mode, 2, False, 2)
        building(ctx, 990, 480, 300, '#d8a868', mode, 2, True, 3)   # antique shop building
        building(ctx, 1470, 470, 360, '#6aa0c8', mode, 2, True, 4)
        # shop front
        x, y, w, h = SHOPDOOR
        ctx.move_to(x, y + h); ctx.line_to(x, y + 80); ctx.curve_to(x, y - 20, x + w, y - 20, x + w, y + 80); ctx.line_to(x + w, y + h); ctx.close_path()
        if mode == 'night':
            ctx.set_source(lin(ctx, x, 0, x + w, 0, [(0, '#3a2210'), (0.5, '#5a3418'), (1, '#2a180a')])); ctx.fill()
            ctx.move_to(x + w/2, y + 20); ctx.line_to(x + w/2, y + h); ctx.set_source_rgba(0, 0, 0, 0.5); ctx.set_line_width(4); ctx.stroke()
            for k in range(6):
                for sx in (x + 20, x + w/2 + 20):
                    rrect(ctx, sx, y + 90 + k*60, w/2 - 40, 44, 6); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
        else:
            ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#f8c870'), (1, '#8a5a2a')])); ctx.fill()
            for k in range(3):   # shelves glimpsed inside
                ctx.rectangle(x + 30, y + 150 + k*90, w - 60, 10); ctx.set_source_rgba(0.35, 0.2, 0.1, 0.8); ctx.fill()
                for j in range(5):
                    ctx.arc(x + 60 + j*55, y + 135 + k*90, 14, 0, 2*math.pi); ctx.set_source_rgba(0.85, 0.65, 0.25, 0.9); ctx.fill()
            for sx in (x - 70, x + w):
                ctx.rectangle(sx, y + 40, 70, h - 40); ctx.set_source(lin(ctx, sx, 0, sx + 70, 0, [(0, '#6a3a1a'), (1, '#3a200c')])); ctx.fill()
        board(ctx, x - 60, y - 120, w + 120, 90, 'ഇബ്രാഹിം ആന്റിക്സ്', '#1e3a2a', '#f8d878', 50)
        # street
        ctx.rectangle(0, 940, W, H - 940); ctx.set_source(lin(ctx, 0, 940, 0, H, [(0, '#8a8478' if mode != 'night' else '#2a2a38'), (1, '#4a463e' if mode != 'night' else '#101018')])); ctx.fill()
        rnd = random.Random(4)
        for k in range(260):
            xx = rnd.uniform(0, W); yy = rnd.uniform(950, H)
            ellipse(ctx, xx, yy, 22*(yy - 900)/180, 7*(yy - 900)/180); ctx.set_source_rgba(0, 0, 0, 0.08); ctx.fill()
        if mode != 'night':
            uruli(ctx, 860, 950, 0.8); wood_elephant(ctx, 1560, 955, 0.9)
        # street lamp
        ctx.rectangle(220, 420, 14, 540); ctx.set_source_rgba(*hexc('#1a1a22')); ctx.fill()
        ctx.move_to(227, 430); ctx.curve_to(240, 380, 300, 380, 320, 400); ctx.set_line_width(10); ctx.stroke()
        rrect(ctx, 296, 398, 50, 40, 8); ctx.set_source_rgba(*hexc('#f8e8a0' if mode != 'day' else '#d8d8c8')); ctx.fill()
        if mode != 'day':
            glow(ctx, 320, 430, 260, (1, 0.85, 0.5), 0.35 if mode == 'night' else 0.18)
            ctx.move_to(296, 438); ctx.line_to(180, 980); ctx.line_to(470, 980); ctx.line_to(346, 438); ctx.close_path(); ctx.set_source_rgba(1, 0.85, 0.5, 0.07); ctx.fill()
        if mode == 'night':
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.02, 0.04, 0.15, 0.25); ctx.fill()
    return d

def shelf_items(ctx, x0, x1, y, rnd, kinds):
    x = x0 + 20
    while x < x1 - 60:
        k = rnd.choice(kinds); hgt = 0
        if k == 'kindi':
            ellipse(ctx, x + 30, y - 32, 30, 30); ctx.set_source(lin(ctx, x, 0, x + 60, 0, BRASS)); ctx.fill()
            ctx.rectangle(x + 22, y - 75, 16, 20); ctx.fill(); ctx.move_to(x + 55, y - 40); ctx.line_to(x + 85, y - 70); ctx.set_line_width(7); ctx.stroke(); x += 100
        elif k == 'clock':
            rrect(ctx, x, y - 120, 70, 120, 10); ctx.set_source_rgba(*hexc('#4a2a14')); ctx.fill()
            ctx.arc(x + 35, y - 80, 24, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f8f0d8')); ctx.fill()
            ctx.move_to(x + 35, y - 80); ctx.line_to(x + 35, y - 98); ctx.move_to(x + 35, y - 80); ctx.line_to(x + 48, y - 76); ctx.set_source_rgba(0, 0, 0, 1); ctx.set_line_width(3); ctx.stroke(); x += 95
        elif k == 'ele':
            wood_elephant(ctx, x + 45, y, 0.38, rnd.choice(['#5a3418', '#3a2010', '#7a4a20'])); x += 110
        elif k == 'lamp':
            brass_lamp(ctx, x + 30, y, 0.25, 1.0); x += 80
        elif k == 'box':
            rrect(ctx, x, y - 60, 100, 60, 6); ctx.set_source(lin(ctx, 0, y - 60, 0, y, [(0, '#8a4a22'), (1, '#4a220c')])); ctx.fill()
            for j in range(4): ctx.arc(x + 15 + j*24, y - 30, 6, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e8c050')); ctx.fill()
            x += 120
        elif k == 'plate':
            ctx.arc(x + 45, y - 48, 45, 0, 2*math.pi); ctx.set_source(rad(x + 35, y - 60, 5, 50, [(0, hexc('#f8e090')), (1, hexc('#9a7020'))])); ctx.fill()
            ctx.arc(x + 45, y - 48, 30, 0, 2*math.pi); ctx.set_source_rgba(0.5, 0.35, 0.1, 0.5); ctx.set_line_width(3); ctx.stroke(); x += 105
        elif k == 'mask':
            ellipse(ctx, x + 40, y - 60, 38, 55); ctx.set_source_rgba(*hexc('#3a8a3a')); ctx.fill()
            ctx.arc(x + 40, y - 85, 40, math.pi, 2*math.pi); ctx.set_source_rgba(*hexc('#e8c040')); ctx.fill()
            ctx.arc(x + 28, y - 62, 6, 0, 2*math.pi); ctx.arc(x + 52, y - 62, 6, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill(); x += 100

def shop(mode):
    def d(ctx):
        rnd = random.Random(7)
        wall = '#c8884a' if mode == 'day' else '#a86a3a'
        ctx.rectangle(0, 0, W, FLOOR); ctx.set_source(lin(ctx, 0, 0, 0, FLOOR, [(0, dk(wall, 0.35)), (0.5, wall), (1, dk(wall, 0.2))])); ctx.fill()
        for k in range(30):   # plaster texture
            ctx.rectangle(rnd.uniform(0, W), rnd.uniform(0, FLOOR), rnd.uniform(30, 120), rnd.uniform(20, 80)); ctx.set_source_rgba(0.3, 0.15, 0.05, 0.05); ctx.fill()
        # ceiling beams
        ctx.rectangle(0, 0, W, 60); ctx.set_source_rgba(*hexc('#3a200c')); ctx.fill()
        for k in range(9): ctx.rectangle(k*240, 0, 40, 90); ctx.set_source(lin(ctx, 0, 0, 0, 90, [(0, '#4a2a10'), (1, '#2a1406')])); ctx.fill()
        # big wooden shelves back wall (left half + right of case)
        for (sx, sw) in ((60, 860),):
            ctx.rectangle(sx, 150, sw, 470); ctx.set_source(lin(ctx, sx, 0, sx + sw, 0, [(0, '#4a2a12'), (1, '#2a1608')])); ctx.fill()
        for k, y in enumerate((300, 460, 615)):
            ctx.rectangle(60, y, 860, 18); ctx.set_source(lin(ctx, 0, y, 0, y + 18, [(0, '#8a5a2a'), (1, '#4a2a10')])); ctx.fill()
            shelf_items(ctx, 60, 920, y, rnd, ['kindi', 'clock', 'ele', 'lamp', 'box', 'plate', 'mask'])
        # carved wall panel + window between shelves and case
        rrect(ctx, 960, 180, 240, 220, 110); ctx.set_source(lin(ctx, 0, 180, 0, 400, [(0, '#a8d0f0' if mode == 'day' else '#f0a060'), (1, '#e8e8d0' if mode == 'day' else '#c86a3a')])); ctx.fill()
        for k in range(1, 4): ctx.rectangle(960 + k*60 - 4, 180, 8, 220); ctx.set_source_rgba(*hexc('#3a200c')); ctx.fill()
        rrect(ctx, 960, 180, 240, 220, 110); ctx.set_source_rgba(*hexc('#3a200c')); ctx.set_line_width(14); ctx.stroke()
        # bead curtain doorway
        x, y, w, h = CURTAIN
        ctx.rectangle(x, y, w, h); ctx.set_source_rgba(*hexc('#2a1a10')); ctx.fill()
        ctx.rectangle(x - 20, y - 20, w + 40, 26); ctx.set_source_rgba(*hexc('#5a3418')); ctx.fill()
        for k in range(14):
            for j in range(26):
                cols = ['#c8302a', '#e8c040', '#2a8a6a']
                ctx.arc(x + 8 + k*16, y + 14 + j*26, 6, 0, 2*math.pi); ctx.set_source_rgba(*hexc(cols[(k + j) % 3], 0.85)); ctx.fill()
        # floor: red oxide
        ctx.rectangle(0, FLOOR, W, H - FLOOR); ctx.set_source(lin(ctx, 0, FLOOR, 0, H, [(0, '#8a2a1a'), (1, '#4a120a')])); ctx.fill()
        for k in range(12): ctx.move_to(k*180 - 200, H); ctx.line_to(960 + (k*180 - 1100)*0.4, FLOOR); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.set_line_width(2); ctx.stroke()
        ellipse(ctx, 960, FLOOR + 40, 700, 30); ctx.set_source_rgba(1, 0.8, 0.6, 0.08); ctx.fill()
        # counter with drawer
        x, y, w, h = COUNTER
        ctx.rectangle(x - 20, y - 24, w + 40, 30); ctx.set_source(lin(ctx, 0, y - 24, 0, y + 6, [(0, '#9a6a3a'), (1, '#5a3418')])); ctx.fill()
        ctx.rectangle(x, y, w, h); ctx.set_source(lin(ctx, x, 0, x + w, 0, [(0, '#6a3a18'), (0.5, '#7a4a22'), (1, '#4a2810')])); ctx.fill()
        for k in range(3):
            rrect(ctx, x + 30 + k*180, y + 150, 150, 170, 10); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
            ctx.arc(x + 105 + k*180, y + 235, 34, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#c89040', 0.6)); ctx.set_line_width(5); ctx.stroke()
        dx, dy, dw, dh = DRAWER
        rrect(ctx, dx, dy, dw, dh, 6); ctx.set_source(lin(ctx, 0, dy, 0, dy + dh, [(0, '#8a5a2a'), (1, '#5a3418')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
        ellipse(ctx, dx + dw/2, dy + dh/2, 22, 9); ctx.set_source(lin(ctx, dx + dw/2 - 22, 0, dx + dw/2 + 22, 0, BRASS)); ctx.fill()
        # cash box + ledger on counter
        rrect(ctx, 160, 570, 150, 70, 6); ctx.set_source_rgba(*hexc('#2a4a6a')); ctx.fill()
        rrect(ctx, 430, 600, 130, 40, 4); ctx.set_source_rgba(*hexc('#8a2a2a')); ctx.fill()
        # pedestal for the case
        cx, cy, cw, ch = CASE
        ctx.rectangle(cx + 20, cy + ch, cw - 40, FLOOR - cy - ch); ctx.set_source(lin(ctx, cx, 0, cx + cw, 0, [(0, '#5a3418'), (0.5, '#8a5a2a'), (1, '#3a200c')])); ctx.fill()
        ctx.rectangle(cx, cy + ch, cw, 26); ctx.set_source(lin(ctx, 0, cy + ch, 0, cy + ch + 26, [(0, '#9a6a3a'), (1, '#4a2810')])); ctx.fill()
        ctx.rectangle(cx, FLOOR - 30, cw, 30); ctx.fill()
        rrect(ctx, cx + 70, cy + ch + 80, cw - 140, 120, 10); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.fill()
        # big uruli + elephant on floor
        uruli(ctx, 760, FLOOR + 20, 0.9); wood_elephant(ctx, 1700, FLOOR + 30, 0.0001)
        # hanging lamp chain + lamp (above case)
        lx, ly = LAMP
        ctx.move_to(lx, 60); ctx.line_to(lx, ly - 20); ctx.set_source_rgba(*hexc('#6a4a18')); ctx.set_line_width(4); ctx.stroke()
        ctx.move_to(lx - 60, ly); ctx.curve_to(lx - 50, ly + 40, lx + 50, ly + 40, lx + 60, ly); ctx.close_path(); ctx.set_source(lin(ctx, lx - 60, 0, lx + 60, 0, BRASS)); ctx.fill()
        for k in range(5):
            px = lx - 48 + k*24; glow(ctx, px, ly - 10, 30, (1, 0.75, 0.3), 0.5)
            ellipse(ctx, px, ly - 10, 4, 8); ctx.set_source_rgba(1, 0.85, 0.45, 1); ctx.fill()
        glow(ctx, lx, ly + 60, 420, (1, 0.8, 0.5), 0.22)
        # ceiling fan
        ctx.rectangle(560, 60, 8, 50); ctx.set_source_rgba(0.2, 0.2, 0.2, 1); ctx.fill()
        ellipse(ctx, 564, 115, 160, 14); ctx.set_source_rgba(*hexc('#3a3a40')); ctx.fill()
        if mode == 'eve':
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.25, 0.1, 0.0, 0.18); ctx.fill()
    return d

def back():
    def d(ctx):
        wall = '#8a8a78'
        ctx.rectangle(0, 0, W, FLOOR); ctx.set_source(lin(ctx, 0, 0, 0, FLOOR, [(0, dk(wall, 0.4)), (0.6, wall), (1, dk(wall, 0.25))])); ctx.fill()
        rnd = random.Random(9)
        for k in range(40):
            ctx.rectangle(rnd.uniform(0, W), rnd.uniform(0, FLOOR), rnd.uniform(20, 140), rnd.uniform(20, 90)); ctx.set_source_rgba(0.15, 0.12, 0.08, 0.07); ctx.fill()
        # window onto the canal
        wx, wy, ww, wh = 1180, 170, 520, 380
        ctx.rectangle(wx, wy, ww, wh); ctx.set_source(lin(ctx, 0, wy, 0, wy + wh, [(0, '#8ac0e8'), (0.55, '#d8e8f0'), (0.56, '#3a7a8a'), (1, '#1a4a5a')])); ctx.fill()
        for k in range(8):
            ctx.move_to(wx + rnd.uniform(0, ww - 80), wy + 240 + k*16); ctx.rel_line_to(rnd.uniform(40, 90), 0); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(2); ctx.stroke()
        palm(ctx, wx + 420, wy + 215, 0.6, '#2a5a3a'); palm(ctx, wx + 80, wy + 215, 0.5, '#2a5a3a')
        ctx.move_to(wx + 160, wy + 260); ctx.line_to(wx + 360, wy + 260); ctx.line_to(wx + 330, wy + 290); ctx.line_to(wx + 190, wy + 290); ctx.close_path(); ctx.set_source_rgba(*hexc('#4a2a14')); ctx.fill()
        for k in range(1, 4): ctx.rectangle(wx + k*ww/4 - 6, wy, 12, wh); ctx.set_source_rgba(*hexc('#2a2a30')); ctx.fill()
        ctx.rectangle(wx - 20, wy - 20, ww + 40, wh + 40); ctx.set_source_rgba(*hexc('#4a2a14')); ctx.set_line_width(26); ctx.stroke()
        # tool rack
        ctx.rectangle(120, 200, 700, 16); ctx.set_source_rgba(*hexc('#5a3418')); ctx.fill()
        for k in range(9):
            x = 150 + k*75
            ctx.move_to(x, 216); ctx.line_to(x, 330 + (k % 3)*30); ctx.set_source_rgba(*hexc('#4a4a52')); ctx.set_line_width(10); ctx.stroke()
        for k in range(4): rrect(ctx, 160 + k*170, 400, 130, 130, 8); ctx.set_source(lin(ctx, 0, 400, 0, 530, [(0, '#5a5a62'), (1, '#2a2a30')])); ctx.fill()
        board(ctx, 150, 560, 560, 70, 'പോളിഷ് – തൊടരുത്!', '#6a1a1a', '#ffffff', 34)
        # floor
        ctx.rectangle(0, FLOOR, W, H - FLOOR); ctx.set_source(lin(ctx, 0, FLOOR, 0, H, [(0, '#5a5048'), (1, '#2a2420')])); ctx.fill()
        # workbench
        x, y, w, h = BENCH
        ctx.rectangle(x - 30, y - 30, w + 60, 40); ctx.set_source(lin(ctx, 0, y - 30, 0, y + 10, [(0, '#9a6a3a'), (1, '#5a3418')])); ctx.fill()
        for lx in (x, x + w - 40): ctx.rectangle(lx, y + 10, 40, h - 10); ctx.set_source_rgba(*hexc('#4a2810')); ctx.fill()
        for k in range(5):   # polish tins and rags on the bench
            tx = x + 30 + k*90
            rrect(ctx, tx, y - 90, 60, 60, 6); ctx.set_source(lin(ctx, tx, 0, tx + 60, 0, [(0, '#c8302a'), (1, '#6a1010')])); ctx.fill()
            ellipse(ctx, tx + 30, y - 90, 30, 8); ctx.set_source_rgba(0.75, 0.75, 0.75, 1); ctx.fill()
        for k in range(3):
            ellipse(ctx, x + 560 + k*80, y - 22, 46, 16); ctx.set_source_rgba(0.12, 0.1, 0.08, 0.9); ctx.fill()
        glow(ctx, 1440, 360, 600, (0.9, 0.95, 1), 0.22)
    return d

def school():
    def d(ctx):
        ctx.rectangle(0, 0, W, 960); ctx.set_source(lin(ctx, 0, 0, 0, 960, [(0, '#5aa0e8'), (1, '#e0f0f0')])); ctx.fill()
        building(ctx, 200, 1500, 260, '#e8d890', 'day', 2, True, 6)
        ctx.rectangle(0, 860, W, 100); ctx.set_source(lin(ctx, 0, 860, 0, 960, [(0, '#c8b898'), (1, '#8a7a5a')])); ctx.fill()   # compound wall
        for k in range(20): ctx.rectangle(k*100, 860, 4, 100); ctx.set_source_rgba(0, 0, 0, 0.1); ctx.fill()
        x, y, w, h = GATE
        for sx in (x - 60, x + w):
            ctx.rectangle(sx, y, 60, h); ctx.set_source(lin(ctx, sx, 0, sx + 60, 0, [(0, '#d8c8a8'), (1, '#8a7a5a')])); ctx.fill()
        board(ctx, x - 80, y - 40, w + 160, 100, 'ഗവ. യു.പി. സ്കൂൾ, കൂവപ്പാടം', '#1a3a7a', '#ffffff', 46)
        for k in range(12):
            ctx.rectangle(x + 20 + k*44, y + 260, 8, h - 260); ctx.set_source_rgba(*hexc('#2a5a3a')); ctx.fill()
        ctx.rectangle(x, y + 300, w, 10); ctx.rectangle(x, y + 500, w, 10); ctx.set_source_rgba(*hexc('#2a5a3a')); ctx.fill()
        ctx.rectangle(0, 960, W, H - 960); ctx.set_source(lin(ctx, 0, 960, 0, H, [(0, '#9a8a6a'), (1, '#5a4a32')])); ctx.fill()
        # watchman's desk with register
        rrect(ctx, 1450, 800, 300, 30, 4); ctx.set_source_rgba(*hexc('#6a3a18')); ctx.fill()
        ctx.rectangle(1470, 830, 20, 160); ctx.rectangle(1710, 830, 20, 160); ctx.fill()
        rrect(ctx, 1520, 770, 160, 36, 4); ctx.set_source_rgba(*hexc('#2a4a8a')); ctx.fill()
        ctx.rectangle(1600, 770, 70, 30); ctx.set_source_rgba(0.96, 0.95, 0.9, 1); ctx.fill()
        palm(ctx, 120, 900, 1.0, '#2a6a3a'); palm(ctx, 1840, 900, 1.1, '#2a6a3a')
    return d

bgs.BUILDERS.update({'street9_eve': lambda: street('eve'), 'street9_night': lambda: street('night'), 'street9_day': lambda: street('day'),
                     'shop9': lambda: shop('day'), 'shop9_eve': lambda: shop('eve'), 'back9': back, 'school9': school})

if __name__ == '__main__':
    for n in ('street9_eve', 'street9_night', 'street9_day', 'shop9', 'shop9_eve', 'back9', 'school9'):
        s = bgs.get(n); small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 960, 540); c = cairo.Context(small); c.scale(0.25, 0.25); c.set_source_surface(s); c.paint()
        small.write_to_png(f'/home/claude/det9/out/bg_{n}.png')
