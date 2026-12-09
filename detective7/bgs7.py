"""Detective Arjun ep 7 backgrounds: Hamsa's tea shop, Kozhikode beach road.
'ext7_eve' / 'ext7_dawn' (road side: tea shop with tiled roof + Malayalam board, Suresh's lottery stall, street lamp, palms, sea + lighthouse far),
'beach7' (night, sea side: back wall of the shop with the barred kitchen window, moon, waves, lighthouse; banner/bars drawn live),
'shop7' / 'shop7_dark' / 'shop7_dawn' (interior: barred back window + ledge, counter with snack jars + drawer, tea boiler, TV, calendar, rolling shutter),
'stn7' (railway platform at night, train, station board), 'hosp7' (casualty reception at night with register).
Registered into bgs.BUILDERS (2x cached). All signs Malayalam (drawn with mltext via mlpatch)."""
import math, random, cairo, sys
sys.path.append('/home/claude/det'); sys.path.append('/home/claude/pz'); sys.path.append('/home/claude/det6')
import mlpatch
from chars import hexc, mix, lt, dk, shade, vshade, ellipse, rrect, outline
import bgs
from bgs import lin, rad, glow, palm, W, H
from bgs6 import tile_roof, sign
from wd import text

FLOOR = 1000
EXT_FLOOR = 930
WIN = (130, 300, 300, 300)        # interior back window (x, y, w, h)
LEDGE_Y = 640
COIL = (300, 1050)                 # coil stand on the floor below the window
COUNTER = (680, 650, 600, 350)
DRAWER = (850, 760, 260, 70)
TV = (1040, 150, 260, 170)
SHUTTER = (1450, 260, 420, 740)
BOILER = (1200, 470)
BWIN = (330, 560, 200, 190)        # back window seen from the beach (x, y, w, h)
BANNER = (560, 470, 470, 150)
LIGHTHOUSE = (1640, 640)

def lighthouse(ctx, x, y, s=1.0, lit=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, 0); ctx.line_to(-38, -420); ctx.line_to(38, -420); ctx.line_to(60, 0); ctx.close_path()
    ctx.set_source(lin(ctx, -60, 0, 60, 0, [(0, '#c8c0b8'), (0.45, '#f4f0ea'), (1, '#9a928a')])); ctx.fill()
    for k in range(4):
        y0 = -40 - k*100
        ctx.move_to(-60 + (40 + k*100)*0.0524, y0); ctx.line_to(60 - (40 + k*100)*0.0524, y0)
        ctx.line_to(60 - (90 + k*100)*0.0524, y0 - 50); ctx.line_to(-60 + (90 + k*100)*0.0524, y0 - 50); ctx.close_path()
        ctx.set_source_rgba(*hexc('#c8302a')); ctx.fill()
    rrect(ctx, -50, -440, 100, 22, 4); ctx.set_source_rgba(*hexc('#2a2a30')); ctx.fill()
    rrect(ctx, -30, -500, 60, 60, 6); ctx.set_source_rgba(*hexc('#fff4c0' if lit else '#6a6a70')); ctx.fill()
    ctx.move_to(-38, -500); ctx.line_to(0, -540); ctx.line_to(38, -500); ctx.close_path(); ctx.set_source_rgba(*hexc('#c8302a')); ctx.fill()
    if lit: glow(ctx, 0, -470, 90, (1, 0.95, 0.7), 0.6)
    ctx.restore()

def sea(ctx, y0, y1, top='#1a2a5a', bot='#0a1430', moon_x=None, seed=4, light=0.0):
    ctx.rectangle(0, y0, W, y1 - y0); ctx.set_source(lin(ctx, 0, y0, 0, y1, [(0, top), (1, bot)])); ctx.fill()
    rnd = random.Random(seed)
    for k in range(90):
        x = rnd.uniform(0, W); y = rnd.uniform(y0 + 5, y1); w = rnd.uniform(30, 120)*(0.5 + (y - y0)/(y1 - y0))
        ctx.move_to(x, y); ctx.line_to(x + w, y); ctx.set_source_rgba(1, 1, 1, rnd.uniform(0.05, 0.16) + light*0.1); ctx.set_line_width(2); ctx.stroke()
    if moon_x is not None:
        for k in range(26):
            y = y0 + 6 + k*(y1 - y0)/26; w = 40 + k*9
            ctx.move_to(moon_x - w/2 + rnd.uniform(-20, 20), y); ctx.line_to(moon_x + w/2 + rnd.uniform(-20, 20), y)
            ctx.set_source_rgba(1, 0.97, 0.8, 0.5 - k*0.012); ctx.set_line_width(3); ctx.stroke()

def palm_lit(ctx, x, y, s, col='#1a3a24', sway=0.0):
    palm(ctx, x, y, s, col, sway)

def jar(ctx, x, y, s=1.0, fill='#e0a040', kind='round'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -34, -90, 68, 90, 14); ctx.set_source_rgba(0.85, 0.92, 0.95, 0.35); ctx.fill()
    rnd = random.Random(int(x))
    for k in range(7):
        ellipse(ctx, rnd.uniform(-18, 18), -14 - k*9 + rnd.uniform(-3, 3), 16 if kind == 'round' else 22, 9); ctx.set_source_rgba(*hexc(dk(fill, rnd.uniform(0, 0.25)))); ctx.fill()
    rrect(ctx, -34, -90, 68, 90, 14); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(2.5); ctx.stroke()
    rrect(ctx, -30, -104, 60, 18, 6); ctx.set_source_rgba(*hexc('#c8302a')); ctx.fill()
    ctx.move_to(-22, -80); ctx.line_to(-22, -20); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()

def tea_shop_front(ctx, mode):
    """road-side facade, x 480..1340"""
    x0, x1, top, base = 480, 1340, 460, EXT_FLOOR
    tile_roof(ctx, x0 - 30, x1 + 30, top - 150, 150, '#a8442a')
    ctx.rectangle(x0, top, x1 - x0, base - top); ctx.set_source(lin(ctx, 0, top, 0, base, [(0, '#e8d8a8'), (1, '#c8b480')])); ctx.fill()
    ctx.rectangle(x0, top, x1 - x0, 16); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
    # board
    lit = mode != 'dawn'
    sign(ctx, x0 + 110, top - 120, 640, 96, 'ഹംസക്കാന്റെ ചായക്കട', '#1a6a3a', '#ffffff', 52, lit=lit)
    ox, oy, ow, oh = x0 + 60, top + 60, x1 - x0 - 120, base - top - 60
    if mode == 'dawn':   # closed rolling shutter
        ctx.rectangle(ox, oy, ow, oh); ctx.set_source(lin(ctx, 0, oy, 0, oy + oh, [(0, '#9aa2aa'), (1, '#6a727a')])); ctx.fill()
        for k in range(int(oh/18)): ctx.rectangle(ox, oy + k*18, ow, 3); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
    else:                # open: warm interior, counter, jars, boiler
        ctx.rectangle(ox, oy, ow, oh); ctx.set_source(lin(ctx, 0, oy, 0, oy + oh, [(0, '#ffe8b0'), (1, '#e8b870')])); ctx.fill()
        glow(ctx, ox + ow/2, oy + 80, 380, (1, 0.9, 0.6), 0.35)
        ctx.rectangle(ox + 40, oy + 40, 200, 10); ctx.set_source_rgba(*hexc('#6a4028')); ctx.fill()
        for k in range(5): ctx.rectangle(ox + 50 + k*38, oy + 50, 6, 40 + (k % 2)*12); ctx.set_source_rgba(*hexc('#e8c040')); ctx.fill()   # banana bunch strings
        for k in range(3):
            ellipse(ctx, ox + 70 + k*60, oy + 110, 22, 50); ctx.set_source_rgba(*hexc('#e8c040')); ctx.fill()
        rrect(ctx, ox + 20, oy + oh - 200, ow - 40, 200, 6); ctx.set_source(lin(ctx, 0, oy + oh - 200, 0, oy + oh, [(0, '#8a5a32'), (1, '#5a3a20')])); ctx.fill()
        for k in range(6): jar(ctx, ox + 90 + k*95, oy + oh - 200, 0.9, ['#e0a040', '#c86a2a', '#f0d070', '#e0a040', '#a8502a', '#f0d070'][k], 'flat' if k % 2 else 'round')
        # tea boiler
        bx, by = ox + ow - 110, oy + oh - 200
        rrect(ctx, bx - 50, by - 160, 100, 160, 20); ctx.set_source(lin(ctx, bx - 50, 0, bx + 50, 0, [(0, '#8a8e98'), (0.4, '#f0f2f6'), (1, '#6a6e78')])); ctx.fill()
        ellipse(ctx, bx, by - 165, 40, 12); ctx.set_source_rgba(*hexc('#6a6e78')); ctx.fill()
    for px in (x0, x1 - 30): ctx.rectangle(px, top, 30, base - top); ctx.set_source(lin(ctx, px, 0, px + 30, 0, [(0, '#7a4a2a'), (1, '#4a2a18')])); ctx.fill()
    ctx.rectangle(x0 - 20, base - 20, x1 - x0 + 40, 30); ctx.set_source_rgba(*hexc('#8a8478')); ctx.fill()

def lottery_stall(ctx, mode):
    x, y = 260, EXT_FLOOR
    # beach umbrella
    ctx.rectangle(x - 4, y - 520, 8, 520); ctx.set_source_rgba(*hexc('#6a6a70')); ctx.fill()
    for k in range(6):
        a0 = math.pi + k*math.pi/6; a1 = a0 + math.pi/6
        ctx.move_to(x, y - 520); ctx.arc(x, y - 470, 190, a0, a1); ctx.close_path()
        ctx.set_source_rgba(*hexc('#e8402a' if k % 2 else '#f4e8d0')); ctx.fill()
    # table with ticket board
    rrect(ctx, x - 150, y - 260, 300, 40, 6); ctx.set_source(lin(ctx, 0, y - 260, 0, y - 220, [(0, '#a8784a'), (1, '#7a5030')])); ctx.fill()
    for px in (x - 130, x + 120): ctx.rectangle(px, y - 220, 12, 220); ctx.set_source_rgba(*hexc('#5a3a20')); ctx.fill()
    rrect(ctx, x - 140, y - 420, 280, 160, 10); ctx.set_source(lin(ctx, 0, y - 420, 0, y - 260, [(0, '#2a6ac8'), (1, '#1a4a98')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    text(ctx, 'ഭാഗ്യക്കുറി', x, y - 380, 34, '#ffd23f')
    rnd = random.Random(2)
    for r_ in range(2):
        for c_ in range(5):
            rrect(ctx, x - 125 + c_*52, y - 360 + r_*48, 44, 40, 3)
            ctx.set_source_rgba(*hexc(rnd.choice(['#f8e8a0', '#f8c8d8', '#c8e8f8', '#d8f8c8']))); ctx.fill()

def street_lamp(ctx, x, y, lit=True):
    ctx.rectangle(x - 6, y - 520, 12, 520); ctx.set_source_rgba(*hexc('#4a4e58')); ctx.fill()
    ctx.move_to(x, y - 515); ctx.curve_to(x + 40, y - 560, x + 90, y - 560, x + 110, y - 540); ctx.set_line_width(8); ctx.stroke()
    rrect(ctx, x + 85, y - 545, 60, 22, 6); ctx.set_source_rgba(*hexc('#fff2c0' if lit else '#8a8a90')); ctx.fill()
    if lit: glow(ctx, x + 115, y - 520, 260, (1, 0.9, 0.6), 0.35)

def ext(mode):
    def d(ctx):
        if mode == 'eve':
            ctx.set_source(lin(ctx, 0, 0, 0, 640, [(0, '#3a2a6a'), (0.5, '#c8506a'), (1, '#f8a060')])); ctx.paint()
            glow(ctx, 1500, 600, 420, (1, 0.6, 0.3), 0.45)
            sea(ctx, 600, 700, '#5a5a8a', '#3a4a7a', None, 2, 0.6)
        else:
            ctx.set_source(lin(ctx, 0, 0, 0, 640, [(0, '#7aa8d8'), (0.6, '#e8c8d0'), (1, '#f8e0c0')])); ctx.paint()
            glow(ctx, 300, 640, 380, (1, 0.85, 0.6), 0.4)
            sea(ctx, 600, 700, '#8aa8c8', '#6a88a8', None, 2, 0.8)
        lighthouse(ctx, 1720, 640, 0.42, lit=(mode == 'eve'))
        # far town roofs
        rnd = random.Random(5)
        for k in range(12):
            x = rnd.uniform(-50, 1900); w = rnd.uniform(90, 200); h = rnd.uniform(40, 110)
            if 420 < x < 1400: continue
            ctx.rectangle(x, 700 - h, w, h + 10); ctx.set_source_rgba(*hexc('#3a3050' if mode == 'eve' else '#7a8098', 0.9)); ctx.fill()
        # road
        ctx.rectangle(0, 700, W, H - 700); ctx.set_source(lin(ctx, 0, 700, 0, H, [(0, '#5a5048'), (1, '#3a342e')])); ctx.fill()
        ctx.rectangle(0, EXT_FLOOR + 10, W, H - EXT_FLOOR - 10); ctx.set_source(lin(ctx, 0, EXT_FLOOR, 0, H, [(0, '#4a4a50'), (1, '#2a2a30')])); ctx.fill()
        for k in range(8): ctx.rectangle(60 + k*260, 1030, 140, 12); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()
        for (px, s_, sw) in ((90, 1.1, 0.04), (1420, 0.95, -0.03), (1880, 1.2, 0.02)):
            palm(ctx, px, EXT_FLOOR, s_, '#1a2a24' if mode == 'eve' else '#2a4a34', sw)
        street_lamp(ctx, 1380, EXT_FLOOR, lit=(mode == 'eve'))
        tea_shop_front(ctx, mode)
        lottery_stall(ctx, mode)
        if mode == 'eve':
            ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 500, 500, 1200, [(0, (1, 0.9, 0.7, 0.05)), (1, (0.1, 0, 0.2, 0.3))])); ctx.fill()
        else:
            ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 500, 500, 1200, [(0, (1, 1, 1, 0.04)), (1, (0.2, 0.2, 0.3, 0.25))])); ctx.fill()
    return d

def beach():
    def d(ctx):
        ctx.set_source(lin(ctx, 0, 0, 0, 620, [(0, '#050a24'), (0.7, '#14245a'), (1, '#2a3a7a')])); ctx.paint()
        rnd = random.Random(8)
        for k in range(140):
            ctx.arc(rnd.uniform(0, W), rnd.uniform(0, 560), rnd.uniform(0.8, 2.4), 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, rnd.uniform(0.3, 0.9)); ctx.fill()
        # full moon
        glow(ctx, 1180, 230, 360, (1, 0.95, 0.75), 0.35)
        ctx.arc(1180, 230, 80, 0, 2*math.pi); ctx.set_source(rad(1160, 210, 10, 85, [(0, (1, 1, 0.95, 1)), (1, (0.95, 0.9, 0.72, 1))])); ctx.fill()
        for (dx, dy, r) in ((-25, -10, 14), (20, 25, 10), (10, -30, 8)):
            ctx.arc(1180 + dx, 230 + dy, r, 0, 2*math.pi); ctx.set_source_rgba(0.8, 0.75, 0.6, 0.25); ctx.fill()
        sea(ctx, 620, 860, '#1a2a6a', '#0e1840', 1180, 6)
        # surf line + sand
        ctx.move_to(0, 860)
        for x in range(0, W + 41, 40): ctx.line_to(x, 860 + 10*math.sin(x/90))
        ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source(lin(ctx, 0, 860, 0, H, [(0, '#8a8aa8'), (1, '#4a4a68')])); ctx.fill()
        ctx.move_to(0, 864)
        for x in range(0, W + 41, 40): ctx.line_to(x, 864 + 10*math.sin(x/90))
        ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(5); ctx.stroke()
        lighthouse(ctx, LIGHTHOUSE[0], LIGHTHOUSE[1] + 140, 0.75, True)
        # back wall of the tea shop (left), tiled roof edge, kitchen window frame (bars drawn live), back door
        ctx.rectangle(0, 360, 1080, 640); ctx.set_source(lin(ctx, 0, 0, 1080, 0, [(0, '#6a5a48'), (1, '#8a7860')])); ctx.fill()
        for j in range(1, 14): ctx.rectangle(0, 360 + j*48, 1080, 2); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()
        tile_roof(ctx, -80, 1110, 250, 120, '#7a3420')
        x, y, w_, h_ = BWIN
        ctx.rectangle(x - 18, y - 18, w_ + 36, h_ + 36); ctx.set_source_rgba(*hexc('#3a2614')); ctx.fill()
        ctx.rectangle(x, y, w_, h_); ctx.set_source_rgba(*hexc('#0a0a14')); ctx.fill()
        rrect(ctx, 780, 640, 150, 360, 4); ctx.set_source(lin(ctx, 780, 0, 930, 0, [(0, '#4a3020'), (1, '#2a1a10')])); ctx.fill()
        ctx.arc(905, 830, 7, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#c8a040')); ctx.fill()
        # moonlight wash on the wall
        ctx.rectangle(0, 360, 1080, 640); ctx.set_source(lin(ctx, 1080, 0, 0, 0, [(0, (0.6, 0.65, 1, 0.18)), (1, (0, 0, 0.1, 0.35))])); ctx.fill()
        # fishing boat on the sand + coconut palm
        ctx.save(); ctx.translate(1350, 960)
        ctx.move_to(-220, -60); ctx.curve_to(-120, 10, 120, 10, 220, -70); ctx.line_to(200, -90); ctx.line_to(-200, -80); ctx.close_path()
        ctx.set_source(lin(ctx, 0, -90, 0, 10, [(0, '#3a6ab8'), (1, '#1a3a78')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
        ctx.rectangle(-200, -86, 400, 10); ctx.set_source_rgba(*hexc('#e8c040')); ctx.fill(); ctx.restore()
        palm(ctx, 1880, 1000, 1.2, '#0a1424', 0.03)
        ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W*0.6, 400, 400, 1300, [(0, (0, 0, 0, 0)), (1, (0, 0, 0.05, 0.4))])); ctx.fill()
    return d

def shop(mode):
    def d(ctx):
        lit = mode == 'lit'
        # back wall: mint green with darker dado
        ctx.set_source(lin(ctx, 0, 0, 0, FLOOR, [(0, '#b8e0c8'), (1, '#88c0a0')])); ctx.paint()
        ctx.rectangle(0, 660, W, FLOOR - 660); ctx.set_source(lin(ctx, 0, 660, 0, FLOOR, [(0, '#3a7a5a'), (1, '#2a5a42')])); ctx.fill()
        ctx.rectangle(0, 652, W, 10); ctx.set_source_rgba(*hexc('#1a4a32')); ctx.fill()
        for k in range(0, W, 7):
            ctx.rectangle(k, 0, 1, 650); ctx.set_source_rgba(0, 0, 0, 0.015 + 0.015*((k*37) % 5)/5); ctx.fill()
        # wooden ceiling rafters + tube light
        ctx.rectangle(0, 0, W, 60); ctx.set_source(lin(ctx, 0, 0, 0, 60, [(0, '#5a3a22'), (1, '#3a2414')])); ctx.fill()
        for k in range(10): ctx.rectangle(k*210, 0, 24, 70); ctx.set_source_rgba(*hexc('#2a1a0e')); ctx.fill()
        rrect(ctx, 560, 72, 280, 18, 8); ctx.set_source_rgba(*hexc('#ffffff' if lit else '#9a9a9a')); ctx.fill()
        if lit: glow(ctx, 700, 100, 460, (1, 1, 0.92), 0.3)
        # back window frame (bars + glass drawn live); outside = night/dawn sky
        x, y, w_, h_ = WIN
        ctx.rectangle(x - 22, y - 22, w_ + 44, h_ + 44); ctx.set_source(lin(ctx, 0, y, 0, y + h_, [(0, '#6a4428'), (1, '#4a2c18')])); ctx.fill()
        sky = [(0, '#0a1430'), (1, '#1a2a5a')] if mode != 'dawn' else [(0, '#a8c8e8'), (1, '#f0d8c8')]
        ctx.rectangle(x, y, w_, h_); ctx.set_source(lin(ctx, 0, y, 0, y + h_, sky)); ctx.fill()
        ctx.rectangle(x, y + h_*0.62, w_, h_*0.38); ctx.set_source_rgba(*hexc('#1a2a6a' if mode != 'dawn' else '#7a98b8')); ctx.fill()
        for k in range(6): ctx.move_to(x + 10 + k*50, y + h_*0.7 + (k % 3)*20); ctx.line_to(x + 40 + k*50, y + h_*0.7 + (k % 3)*20); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.set_line_width(2); ctx.stroke()
        # ledge under the window
        ctx.rectangle(x - 40, LEDGE_Y - 14, w_ + 80, 22); ctx.set_source(lin(ctx, 0, LEDGE_Y - 14, 0, LEDGE_Y + 8, [(0, '#9a7a5a'), (1, '#6a4a30')])); ctx.fill()
        text(ctx, 'അടുക്കള', x + w_/2, y - 40, 28, '#1a4a32')
        # hanging steel cups + kettle near the window
        for k in range(4):
            cx_ = 520 + k*36; ctx.move_to(cx_, 330); ctx.line_to(cx_, 380); ctx.set_source_rgba(0.3, 0.3, 0.3, 1); ctx.set_line_width(2); ctx.stroke()
            rrect(ctx, cx_ - 14, 380, 28, 34, 5); ctx.set_source(lin(ctx, cx_ - 14, 0, cx_ + 14, 0, [(0, '#9aa0a8'), (0.5, '#f0f2f4'), (1, '#7a8088')])); ctx.fill()
        ctx.rectangle(500, 322, 170, 10); ctx.set_source_rgba(*hexc('#5a3a20')); ctx.fill()
        # calendar + framed photo of the beach
        rrect(ctx, 760, 210, 150, 200, 6); ctx.set_source_rgba(*hexc('#fbfaf2')); ctx.fill_preserve(); outline(ctx, 2, 0.4)
        rrect(ctx, 760, 210, 150, 70, 6); ctx.set_source_rgba(*hexc('#c8302a')); ctx.fill(); text(ctx, 'ഡിസംബർ', 835, 256, 26, '#ffffff')
        for r_ in range(4):
            for c_ in range(5): ctx.rectangle(775 + c_*26, 295 + r_*26, 18, 16); ctx.set_source_rgba(0.3, 0.3, 0.3, 0.35); ctx.fill()
        # TV on a wall shelf (screen drawn live)
        x, y, w_, h_ = TV
        ctx.rectangle(x - 30, y + h_ + 10, w_ + 60, 14); ctx.set_source_rgba(*hexc('#5a3a20')); ctx.fill()
        rrect(ctx, x - 12, y - 12, w_ + 24, h_ + 24, 10); ctx.set_source_rgba(*hexc('#14141a')); ctx.fill()
        ctx.rectangle(x, y, w_, h_); ctx.set_source_rgba(*hexc('#1a1e28')); ctx.fill()
        # glass-front snack shelf on the wall
        ctx.rectangle(1340, 330, 80, 300); ctx.set_source_rgba(*hexc('#2a5a42')); ctx.fill()
        # counter
        x, y, w_, h_ = COUNTER
        ctx.rectangle(x, y, w_, h_); ctx.set_source(lin(ctx, 0, y, 0, y + h_, [(0, '#9a6a3a'), (1, '#6a4422')])); ctx.fill()
        for k in range(1, 4): ctx.rectangle(x, y + k*85, w_, 3); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
        rrect(ctx, x - 20, y - 22, w_ + 40, 26, 6); ctx.set_source(lin(ctx, 0, y - 22, 0, y + 4, [(0, '#c8a070'), (1, '#8a6038')])); ctx.fill()
        for k in range(5): jar(ctx, x + 70 + k*95, y - 22, 0.95, ['#e0a040', '#c86a2a', '#f0d070', '#a8502a', '#e0a040'][k], 'flat' if k % 2 else 'round')
        # tea boiler (samovar) on the counter end
        bx, by = BOILER
        rrect(ctx, bx - 60, by, 120, 180, 24); ctx.set_source(lin(ctx, bx - 60, 0, bx + 60, 0, [(0, '#8a8e98'), (0.35, '#f4f6fa'), (0.7, '#c0c4cc'), (1, '#6a6e78')])); ctx.fill_preserve(); outline(ctx, 2, 0.4)
        ellipse(ctx, bx, by, 50, 14); ctx.set_source_rgba(*hexc('#5a5e68')); ctx.fill()
        ctx.rectangle(bx + 55, by + 120, 30, 10); ctx.set_source_rgba(*hexc('#c8a040')); ctx.fill()
        # small steel cash tin on the counter (untouched)
        rrect(ctx, 760, y - 70, 90, 50, 6); ctx.set_source(lin(ctx, 760, 0, 850, 0, [(0, '#7a8288'), (0.5, '#d0d6dc'), (1, '#6a7278')])); ctx.fill()
        # rolling shutter (inside view) with bolt + padlock
        x, y, w_, h_ = SHUTTER
        ctx.rectangle(x - 16, y - 16, w_ + 32, h_ + 16); ctx.set_source_rgba(*hexc('#3a3a40')); ctx.fill()
        ctx.rectangle(x, y, w_, h_); ctx.set_source(lin(ctx, 0, y, 0, y + h_, [(0, '#a8b0b8'), (1, '#7a828a')])); ctx.fill()
        for k in range(int(h_/20)): ctx.rectangle(x, y + k*20, w_, 4); ctx.set_source_rgba(0, 0, 0, 0.16); ctx.fill()
        rrect(ctx, x + w_/2 - 90, y + h_ - 70, 180, 26, 6); ctx.set_source_rgba(*hexc('#5a5e68')); ctx.fill()
        rrect(ctx, x + w_/2 - 22, y + h_ - 60, 44, 54, 8); ctx.set_source_rgba(*hexc('#c8a040')); ctx.fill()
        ctx.arc(x + w_/2, y + h_ - 60, 16, math.pi, 2*math.pi); ctx.set_source_rgba(*hexc('#8a8e98')); ctx.set_line_width(7); ctx.stroke()
        # floor: red oxide
        ctx.rectangle(0, FLOOR, W, H - FLOOR); ctx.set_source(lin(ctx, 0, FLOOR, 0, H, [(0, '#a8483a'), (1, '#7a2e24')])); ctx.fill()
        for k in range(-10, 30):
            ctx.move_to(k*120, FLOOR); ctx.line_to(k*120 - 320, H); ctx.set_source_rgba(0, 0, 0, 0.07); ctx.set_line_width(2); ctx.stroke()
        ctx.rectangle(0, FLOOR, W, 26); ctx.set_source_rgba(1, 1, 1, 0.06); ctx.fill()
        if mode == 'dark':
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.02, 0.03, 0.1, 0.74); ctx.fill()
        elif mode == 'dawn':
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.1, 0.12, 0.25, 0.3); ctx.fill()
            glow(ctx, WIN[0] + WIN[2]/2, WIN[1] + WIN[3]/2, 380, (1, 0.85, 0.7), 0.3)
        else:
            ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 450, 500, 1200, [(0, (1, 0.95, 0.8, 0.06)), (1, (0, 0, 0, 0.3))])); ctx.fill()
    return d

def station():
    def d(ctx):
        ctx.set_source(lin(ctx, 0, 0, 0, 500, [(0, '#060a1e'), (1, '#16204a')])); ctx.paint()
        # platform roof
        ctx.rectangle(0, 0, W, 120); ctx.set_source(lin(ctx, 0, 0, 0, 120, [(0, '#3a3e48'), (1, '#24262e')])); ctx.fill()
        for k in range(6):
            ctx.rectangle(140 + k*330, 120, 22, 800); ctx.set_source(lin(ctx, 140 + k*330, 0, 162 + k*330, 0, [(0, '#5a6a8a'), (1, '#2a3450')])); ctx.fill()
            rrect(ctx, 100 + k*330, 130, 120, 16, 6); ctx.set_source_rgba(1, 1, 0.9, 1); ctx.fill(); glow(ctx, 160 + k*330, 160, 220, (1, 1, 0.85), 0.25)
        # train (blue coaches)
        ty = 330
        ctx.rectangle(0, ty, W, 420); ctx.set_source(lin(ctx, 0, ty, 0, ty + 420, [(0, '#3a5ab8'), (0.6, '#24408a'), (1, '#14245a')])); ctx.fill()
        ctx.rectangle(0, ty + 70, W, 18); ctx.set_source_rgba(*hexc('#e8c040')); ctx.fill()
        for k in range(9):
            wx = 40 + k*220
            rrect(ctx, wx, ty + 120, 150, 110, 10); ctx.set_source_rgba(*hexc('#fff0c0', 0.9)); ctx.fill()
            for j in range(4): ctx.rectangle(wx + 6 + j*36, ty + 120, 4, 110); ctx.set_source_rgba(0.2, 0.2, 0.3, 0.6); ctx.fill()
        for k in range(4): ctx.rectangle(470*k + 400, ty + 100, 6, 320); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
        # station board + clock
        rrect(ctx, 700, 160, 520, 110, 10); ctx.set_source_rgba(*hexc('#f8d020')); ctx.fill_preserve(); outline(ctx, 3, 0.6)
        text(ctx, 'കോഴിക്കോട്', 960, 236, 64, '#1a1a1a')
        ctx.arc(1500, 220, 58, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 0.97, 1); ctx.fill_preserve(); outline(ctx, 4, 0.7)
        ctx.move_to(1500, 220); ctx.line_to(1500 + 28*math.cos(-math.pi/2 + 2*math.pi*2/12), 220 + 28*math.sin(-math.pi/2 + 2*math.pi*2/12))
        ctx.move_to(1500, 220); ctx.line_to(1500, 172); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.set_line_width(6); ctx.stroke()
        # platform
        ctx.rectangle(0, 750, W, H - 750); ctx.set_source(lin(ctx, 0, 750, 0, H, [(0, '#8a8478'), (1, '#5a564e')])); ctx.fill()
        ctx.rectangle(0, 750, W, 26); ctx.set_source_rgba(*hexc('#f0d040')); ctx.fill()
        for k in range(30): ctx.rectangle(k*70, 812, 30, 4); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
        ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 500, 500, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0, 0.08, 0.4))])); ctx.fill()
    return d

def hospital():
    def d(ctx):
        ctx.set_source(lin(ctx, 0, 0, 0, FLOOR, [(0, '#dceef0'), (1, '#b8d4d8')])); ctx.paint()
        ctx.rectangle(0, 620, W, FLOOR - 620); ctx.set_source(lin(ctx, 0, 620, 0, FLOOR, [(0, '#5aa0a8'), (1, '#3a7a84')])); ctx.fill()
        ctx.rectangle(0, 0, W, 70); ctx.set_source_rgba(*hexc('#f4f8f8')); ctx.fill()
        for lx in (300, 900, 1500):
            rrect(ctx, lx, 76, 260, 16, 8); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill(); glow(ctx, lx + 130, 100, 360, (0.9, 1, 1), 0.25)
        sign(ctx, 640, 150, 640, 100, 'അത്യാഹിത വിഭാഗം', '#c8202a', '#ffffff', 50, lit=True)
        # red cross + clock 1:30
        ctx.rectangle(380, 170, 60, 20); ctx.rectangle(400, 150, 20, 60); ctx.set_source_rgba(*hexc('#c8202a')); ctx.fill()
        cx_, cy_ = 1520, 210
        ctx.arc(cx_, cy_, 60, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); outline(ctx, 4, 0.7)
        ctx.move_to(cx_, cy_); ctx.line_to(cx_ + 30*math.cos(-math.pi/2 + 2*math.pi*1.5/12), cy_ + 30*math.sin(-math.pi/2 + 2*math.pi*1.5/12))
        ctx.move_to(cx_, cy_); ctx.line_to(cx_, cy_ + 48); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.set_line_width(6); ctx.stroke()
        # reception desk with register
        rrect(ctx, 600, 640, 720, 360, 10); ctx.set_source(lin(ctx, 0, 640, 0, 1000, [(0, '#f4f4f0'), (1, '#c8ccc8')])); ctx.fill_preserve(); outline(ctx, 2, 0.4)
        ctx.rectangle(600, 640, 720, 30); ctx.set_source_rgba(*hexc('#3a7a84')); ctx.fill()
        ctx.save(); ctx.translate(960, 632); ctx.scale(1, 0.35)
        rrect(ctx, -170, -120, 340, 240, 6); ctx.set_source_rgba(*hexc('#fbfaf0')); ctx.fill_preserve(); outline(ctx, 2, 0.4)
        ctx.rectangle(-2, -120, 4, 240); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill(); ctx.restore()
        # waiting chairs
        for k in range(4):
            x = 1440 + k*110
            rrect(ctx, x, 820, 90, 30, 6); ctx.set_source_rgba(*hexc('#2a6ac8')); ctx.fill()
            rrect(ctx, x + 4, 720, 82, 100, 8); ctx.set_source_rgba(*hexc('#3a7ad8')); ctx.fill()
            ctx.rectangle(x + 10, 850, 8, 150); ctx.rectangle(x + 72, 850, 8, 150); ctx.set_source_rgba(0.3, 0.3, 0.35, 1); ctx.fill()
        # corridor door
        ctx.rectangle(130, 360, 260, 640); ctx.set_source(lin(ctx, 130, 0, 390, 0, [(0, '#e8f0f0'), (1, '#c0d0d4')])); ctx.fill_preserve(); outline(ctx, 2, 0.4)
        rrect(ctx, 200, 440, 120, 150, 6); ctx.set_source_rgba(0.6, 0.8, 0.9, 0.7); ctx.fill()
        ctx.rectangle(0, FLOOR, W, H - FLOOR); ctx.set_source(lin(ctx, 0, FLOOR, 0, H, [(0, '#d8dcd8'), (1, '#a8aca8')])); ctx.fill()
        for k in range(-10, 30):
            ctx.move_to(k*120, FLOOR); ctx.line_to(k*120 - 320, H); ctx.set_source_rgba(0, 0, 0, 0.06); ctx.set_line_width(2); ctx.stroke()
        ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 450, 500, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0.02, 0.08, 0.35))])); ctx.fill()
    return d

bgs.BUILDERS.update({'ext7_eve': lambda: ext('eve'), 'ext7_dawn': lambda: ext('dawn'), 'beach7': beach,
                     'shop7': lambda: shop('lit'), 'shop7_dark': lambda: shop('dark'), 'shop7_dawn': lambda: shop('dawn'),
                     'stn7': station, 'hosp7': hospital})

if __name__ == '__main__':
    for n in ('ext7_eve', 'ext7_dawn', 'beach7', 'shop7', 'shop7_dark', 'shop7_dawn', 'stn7', 'hosp7'):
        s = bgs.get(n); small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 960, 540); c = cairo.Context(small); c.scale(0.25, 0.25); c.set_source_surface(s); c.paint()
        small.write_to_png(f'/home/claude/det7/bg_{n}.png')
