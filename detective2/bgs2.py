"""Detective Arjun ep 2 backgrounds: Thrissur tharavadu exterior in rain (lit / power-off), bride's room (lit / dark),
night view through the window (neighbours lit), dining-hall photo. Registered into bgs.BUILDERS (cached at 2x)."""
import math, random, cairo, sys
sys.path.append('/home/claude/det')
from chars import hexc, mix, lt, dk, shade, vshade, ellipse, rrect, outline
import bgs
from bgs import lin, rad, glow, palm, tiles_roof, gable, window_lit, W, H

def neighbour_house(ctx, x, y, s, lit=True, col='#c8c0b0'):
    """small Kerala house with a tiled roof and lit windows (always lit = KSEB power was on)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-150, -170, 300, 170); ctx.set_source(lin(ctx, -150, 0, 150, 0, [(0, dk(col, 0.45)), (1, dk(col, 0.65))])); ctx.fill()
    tiles_roof(ctx, [(-200, -160), (-110, -260), (110, -260), (200, -160)], '#3a1c16', 6)
    for wx in (-110, 30):
        window_lit(ctx, wx, -130, 70, 80, lit=lit)
        if lit: glow(ctx, wx + 35, -90, 160, (1, 0.8, 0.4), 0.35)
    ctx.rectangle(-30, -100, 40, 100); ctx.set_source_rgba(*hexc('#2a1a10')); ctx.fill()
    ctx.restore()

def sky_rain(ctx, top='#05070f', bot='#1a1e34'):
    ctx.set_source(lin(ctx, 0, 0, 0, 760, [(0, top), (1, bot)])); ctx.paint()
    rnd = random.Random(4)
    for k in range(14):
        cx, cy = rnd.uniform(-100, W + 100), rnd.uniform(40, 380)
        for j in range(6): ellipse(ctx, cx + (j - 3)*70, cy + (j % 2)*20, 130, 46); ctx.set_source_rgba(0.25, 0.28, 0.4, 0.10); ctx.fill()

def pandal(ctx, lit=True):
    """wedding pandal: cloth canopy on poles with strings of serial bulbs"""
    x0, x1, top, ground = 60, 640, 560, 1000
    for x in (x0 + 20, x0 + 210, x0 + 400, x1 - 20):
        ctx.rectangle(x - 8, top, 16, ground - top); ctx.set_source(lin(ctx, x - 8, 0, x + 8, 0, [(0, '#c8a070'), (1, '#6a4a2a')])); ctx.fill()
    ctx.move_to(x0 - 30, top + 40); ctx.line_to(x0 + 60, top - 70); ctx.line_to(x1 - 60, top - 70); ctx.line_to(x1 + 30, top + 40); ctx.close_path()
    ctx.set_source(lin(ctx, 0, top - 70, 0, top + 40, [(0, '#e8e2d8'), (1, '#9a948a')])); ctx.fill_preserve(); outline(ctx, 2, 0.4)
    for k in range(12):  # red scallops
        xx = x0 - 30 + k*((x1 - x0 + 60)/12)
        ctx.arc(xx + 25, top + 40, 25, 0, math.pi); ctx.set_source_rgba(*hexc('#b8202e')); ctx.fill()
    for row in range(3):
        y = top + 90 + row*90
        for k in range(26):
            u = k/25; xx = x0 + u*(x1 - x0); yy = y + 26*math.sin(u*math.pi)
            colr = ('#ffd23f', '#ff5a5a', '#5ad0ff', '#7aff7a')[(k + row) % 4]
            ctx.arc(xx, yy, 6, 0, 2*math.pi); ctx.set_source_rgba(*hexc(colr, 1.0 if lit else 0.18)); ctx.fill()
            if lit: glow(ctx, xx, yy, 22, hexc(colr)[:3], 0.45)
    # chairs stacked
    for k in range(4):
        x = 160 + k*110; rrect(ctx, x, 880, 70, 18, 4); ctx.set_source_rgba(*hexc('#c83a3a', 0.9)); ctx.fill()
        rrect(ctx, x, 800, 70, 70, 6); ctx.fill(); ctx.rectangle(x + 4, 898, 6, 90); ctx.rectangle(x + 60, 898, 6, 90); ctx.fill()

def tharavadu(lit=True):
    def d(ctx):
        sky_rain(ctx)
        for x in (1700, 1860, 380): palm(ctx, x, 700, 0.6, '#070a14', 0.06)
        neighbour_house(ctx, 1790, 720, 0.8, True); neighbour_house(ctx, 1630, 600, 0.45, True, '#b8c0c8')
        # ground
        ctx.rectangle(0, 700, W, H); ctx.set_source(lin(ctx, 0, 700, 0, H, [(0, '#2a2620'), (1, '#0e0c0a')])); ctx.fill()
        # house
        bx0, bx1, by = 620, 1560, 880
        ctx.rectangle(bx0 - 30, by - 20, bx1 - bx0 + 60, 70); ctx.set_source(lin(ctx, 0, by - 20, 0, by + 50, [(0, '#8a3a2a'), (1, '#3a1810')])); ctx.fill()
        for k in range(3): ctx.rectangle(960 - 60 - k*20, by + 50 + k*18, 120 + k*40, 18); ctx.set_source_rgba(*hexc(dk('#8a3a2a', 0.2 + k*0.1))); ctx.fill()
        ctx.rectangle(bx0, 540, bx1 - bx0, by - 540 - 20); ctx.set_source(lin(ctx, bx0, 0, bx1, 0, [(0, '#e8e2d0'), (0.5, '#f4efe2'), (1, '#bcb6a4')])); ctx.fill()
        for k in range(9):
            x = bx0 + 40 + k*((bx1 - bx0 - 80)/8)
            ctx.rectangle(x - 12, 640, 24, by - 660); ctx.set_source(lin(ctx, x - 12, 0, x + 12, 0, [(0, '#8a5432'), (1, '#3a1e10')])); ctx.fill()
        ctx.rectangle(bx0, 640, bx1 - bx0, by - 660); ctx.set_source_rgba(0.05, 0.03, 0.02, 0.35); ctx.fill()
        for k, x in enumerate((690, 820, 1300, 1430)): window_lit(ctx, x, 680, 64, 110, lit=lit)
        # front door
        ctx.rectangle(905, 660, 110, by - 680); ctx.set_source(lin(ctx, 0, 660, 0, by, [(0, '#ffcc78'), (1, '#d88a3a')] if lit else [(0, '#141018'), (1, '#0a080c')])); ctx.fill()
        if lit: glow(ctx, 960, 760, 260, a=0.35)
        rrect(ctx, 895, 650, 130, 16, 3); ctx.set_source_rgba(*hexc('#5a3220')); ctx.fill()
        # upper floor + roofs
        ctx.rectangle(780, 430, 620, 120); ctx.set_source(lin(ctx, 780, 0, 1400, 0, [(0, '#d8d2c0'), (1, '#a8a290')])); ctx.fill()
        for k in range(5): window_lit(ctx, 820 + k*115, 450, 50, 80, lit=lit and k % 2 == 0)
        tiles_roof(ctx, [(bx0 - 110, 650), (bx0 + 50, 540), (bx1 - 50, 540), (bx1 + 110, 650)], '#5a2620')
        tiles_roof(ctx, [(720, 440), (840, 330), (1340, 330), (1460, 440)], '#5e2a22')
        gable(ctx, 1090, 350, 260, 130)
        tiles_roof(ctx, [(950, 350), (1090, 220), (1230, 350)], '#62302a', 9)
        # wet sheen on the roof edges
        for (x0, y0, x1, y1) in ((bx0 - 110, 650, bx1 + 110, 650), (720, 440, 1460, 440)):
            ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.set_source_rgba(0.7, 0.8, 1, 0.35); ctx.set_line_width(3); ctx.stroke()
        pandal(ctx, lit)
        # puddles
        for (x, y, rx) in ((900, 980, 160), (1300, 1030, 220), (520, 1050, 180), (1650, 960, 140)):
            ellipse(ctx, x, y, rx, rx*0.14); ctx.set_source_rgba(0.55, 0.6, 0.8, 0.18); ctx.fill()
            if lit: ellipse(ctx, x, y, rx*0.5, rx*0.05); ctx.set_source_rgba(1, 0.8, 0.4, 0.2); ctx.fill()
        if not lit:
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.0, 0.02, 0.08, 0.25); ctx.fill()
            neighbour_house(ctx, 1790, 720, 0.8, True)
        palm(ctx, 1960, H + 40, 1.1, '#030408', -0.1)
        ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 560, 450, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0, 0, 0.5))])); ctx.fill()
    return d

ROOM_FLOOR = 980
WIN = (980, 250, 300, 380)   # x, y, w, h of the bride's room window

def window_view(ctx, x, y, w, h):
    """night outside the window: rain, dark yard, neighbours' houses with lights on"""
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
    ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#05070f'), (1, '#1a1e34')])); ctx.paint()
    palm(ctx, x + w*0.85, y + h*0.95, 0.35, '#070a14', 0.05)
    neighbour_house(ctx, x + w*0.28, y + h*0.78, 0.38, True); neighbour_house(ctx, x + w*0.78, y + h*0.84, 0.3, True, '#b8c0c8')
    ctx.rectangle(x, y + h*0.84, w, h); ctx.set_source_rgba(*hexc('#0c0a08')); ctx.fill()
    ctx.restore()

def room(lit=True):
    def d(ctx):
        # back wall (lime-washed) + wooden ceiling
        ctx.set_source(lin(ctx, 0, 0, 0, ROOM_FLOOR, [(0, '#e9dfc8'), (1, '#cdbf9e')])); ctx.paint()
        ctx.rectangle(0, 0, W, 120); ctx.set_source(lin(ctx, 0, 0, 0, 120, [(0, '#3a2414'), (1, '#6a4428')])); ctx.fill()
        for k in range(16): ctx.rectangle(k*125, 0, 14, 120); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
        ctx.rectangle(0, 112, W, 16); ctx.set_source_rgba(*hexc('#4a2c18')); ctx.fill()
        # dado band + skirting
        ctx.rectangle(0, 820, W, 160); ctx.set_source(lin(ctx, 0, 820, 0, 980, [(0, '#b88a5a'), (1, '#8a5e36')])); ctx.fill()
        ctx.rectangle(0, 814, W, 10); ctx.set_source_rgba(*hexc('#5a3620')); ctx.fill()
        # wooden pillars
        for x in (60, 1880):
            ctx.rectangle(x - 26, 120, 52, ROOM_FLOOR - 120); ctx.set_source(lin(ctx, x - 26, 0, x + 26, 0, [(0, '#8a5432'), (0.5, '#a86a40'), (1, '#4a2812')])); ctx.fill()
        # window
        x, y, w, h = WIN
        window_view(ctx, x, y, w, h)
        rrect(ctx, x - 26, y - 26, w + 52, h + 52, 6); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#7a4a2a'), (1, '#4a2814')])); ctx.set_line_width(26); ctx.stroke()
        for k in range(1, 7): ctx.rectangle(x + w*k/7 - 5, y, 10, h); ctx.set_source(lin(ctx, x, 0, x + 10, 0, [(0, '#8a5a34'), (1, '#4a2814')])); ctx.fill()
        ctx.rectangle(x - 40, y + h + 14, w + 80, 22); ctx.set_source_rgba(*hexc('#5a3420')); ctx.fill()
        # dressing table with oval mirror
        dx = 1380
        ctx.rectangle(dx, 720, 240, 260); ctx.set_source(lin(ctx, dx, 0, dx + 240, 0, [(0, '#8a5432'), (1, '#4a2812')])); ctx.fill()
        rrect(ctx, dx - 14, 704, 268, 26, 5); ctx.set_source(lin(ctx, 0, 704, 0, 730, [(0, '#a86a40'), (1, '#5a3218')])); ctx.fill()
        for k in range(2): rrect(ctx, dx + 20, 760 + k*95, 200, 80, 6); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(4); ctx.stroke(); ctx.arc(dx + 120, 800 + k*95, 7, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e0b850')); ctx.fill()
        ctx.save(); ctx.translate(dx + 120, 520); ctx.scale(1, 1.35); ctx.arc(0, 0, 112, 0, 2*math.pi); ctx.restore()
        ctx.set_source(lin(ctx, dx, 0, dx + 240, 0, [(0, '#7a4a2a'), (1, '#4a2814')])); ctx.fill()
        ctx.save(); ctx.translate(dx + 120, 520); ctx.scale(1, 1.35); ctx.arc(0, 0, 96, 0, 2*math.pi); ctx.restore()
        ctx.set_source(lin(ctx, dx, 400, dx + 240, 650, [(0, '#c8d8e8'), (0.5, '#8aa0b8'), (1, '#5a6a80')])); ctx.fill()
        ctx.move_to(dx + 60, 420); ctx.line_to(dx + 100, 420); ctx.line_to(dx + 50, 600); ctx.line_to(dx + 30, 600); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill()
        ctx.rectangle(dx + 112, 640, 16, 70); ctx.set_source_rgba(*hexc('#5a3218')); ctx.fill()
        for (px, pc) in ((dx + 30, '#d84a7a'), (dx + 70, '#4a8ad8'), (dx + 200, '#e8c040')):
            rrect(ctx, px, 670, 22, 36, 5); ctx.set_source_rgba(*hexc(pc)); ctx.fill()
        # bed with wedding saree + garland (right)
        bx = 1660
        ctx.rectangle(bx, 760, 300, 30); ctx.set_source(lin(ctx, 0, 760, 0, 790, [(0, '#f4f0e8'), (1, '#c8c0b0')])); ctx.fill()
        ctx.rectangle(bx, 790, 300, 60); ctx.set_source(lin(ctx, 0, 790, 0, 850, [(0, '#8a5432'), (1, '#4a2812')])); ctx.fill()
        ctx.rectangle(bx + 10, 850, 22, 130); ctx.fill()
        ctx.rectangle(bx - 20, 560, 36, 420); ctx.set_source(lin(ctx, bx - 20, 0, bx + 16, 0, [(0, '#a86a40'), (1, '#4a2812')])); ctx.fill()
        ctx.arc(bx - 2, 556, 22, 0, 2*math.pi); ctx.fill()
        rrect(ctx, bx + 40, 724, 170, 40, 6); ctx.set_source(lin(ctx, 0, 724, 0, 764, [(0, '#d02838'), (1, '#8a0a1e')])); ctx.fill()
        ctx.rectangle(bx + 40, 750, 170, 10); ctx.set_source_rgba(*hexc('#e8c050')); ctx.fill()
        for k in range(14): ctx.arc(bx + 60 + 9*k, 718 + 8*math.sin(k*0.5), 6, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 0.96, 1); ctx.fill()
        # tube light
        rrect(ctx, 760, 150, 360, 24, 10); ctx.set_source_rgba(*hexc('#f8f8ff' if lit else '#8a8a96')); ctx.fill()
        if lit: glow(ctx, 940, 162, 520, (1, 1, 0.95), 0.22)
        # red-oxide floor
        ctx.rectangle(0, ROOM_FLOOR, W, H - ROOM_FLOOR); ctx.set_source(lin(ctx, 0, ROOM_FLOOR, 0, H, [(0, '#8a2a22'), (1, '#4a120e')])); ctx.fill()
        for k in range(5): ellipse(ctx, 300 + k*360, 1010 + 15*(k % 2), 150, 8); ctx.set_source_rgba(1, 0.85, 0.8, 0.10); ctx.fill()
        if lit:
            ctx.rectangle(0, 0, W, H); ctx.set_source(rad(940, 420, 300, 1250, [(0, (0, 0, 0, 0)), (1, (0, 0, 0, 0.45))])); ctx.fill()
        else:
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.02, 0.03, 0.10, 0.80); ctx.fill()
            # the window still shows the neighbours' lights (the key clue)
            window_view(ctx, x, y, w, h)
            for k in range(1, 7): ctx.rectangle(x + w*k/7 - 5, y, 10, h); ctx.set_source_rgba(*hexc('#1a0e08')); ctx.fill()
            ctx.move_to(x, y + h); ctx.line_to(x + w, y + h); ctx.line_to(x + w + 260, ROOM_FLOOR + 80); ctx.line_to(x - 160, ROOM_FLOOR + 80); ctx.close_path()
            ctx.set_source(lin(ctx, 0, y + h, 0, ROOM_FLOOR + 80, [(0, (0.6, 0.7, 1, 0.10)), (1, (0.6, 0.7, 1, 0.0))])); ctx.fill()
    return d

def view_card():
    """screen-space: what Saraswathi saw through the window at 10 PM"""
    def d(ctx):
        sky_rain(ctx)
        for x in (1500, 260): palm(ctx, x, 760, 0.8, '#070a14', 0.05)
        neighbour_house(ctx, 520, 720, 1.25, True); neighbour_house(ctx, 1480, 760, 1.0, True, '#b8c0c8')
        ctx.rectangle(0, 740, W, H); ctx.set_source(lin(ctx, 0, 740, 0, H, [(0, '#16120e'), (1, '#060504')])); ctx.fill()
        # our own unlit pandal in the foreground (dark)
        ctx.move_to(-40, 640); ctx.line_to(120, 520); ctx.line_to(820, 520); ctx.line_to(980, 640); ctx.close_path(); ctx.set_source_rgba(*hexc('#2a2a30')); ctx.fill()
        for x in (40, 450, 880): ctx.rectangle(x, 640, 18, 440); ctx.set_source_rgba(*hexc('#1a1612')); ctx.fill()
        for k in range(26):
            u = k/25; xx = 40 + u*840; yy = 700 + 30*math.sin(u*math.pi)
            ctx.arc(xx, yy, 8, 0, 2*math.pi); ctx.set_source_rgba(0.5, 0.5, 0.5, 0.35); ctx.fill()
        ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 540, 400, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0, 0, 0.5))])); ctx.fill()
    return d

def dining():
    """the sadya hall, LIGHTS ON (Shibu's 'proof' photo)"""
    def d(ctx):
        ctx.set_source(lin(ctx, 0, 0, 0, H, [(0, '#f2ead8'), (1, '#d8c8a0')])); ctx.paint()
        # perspective room: back wall, side walls
        ctx.move_to(0, 0); ctx.line_to(620, 300); ctx.line_to(620, 640); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgba(*hexc('#e0d2b0')); ctx.fill()
        ctx.move_to(W, 0); ctx.line_to(1300, 300); ctx.line_to(1300, 640); ctx.line_to(W, H); ctx.close_path(); ctx.set_source_rgba(*hexc('#d4c4a0')); ctx.fill()
        ctx.move_to(0, H); ctx.line_to(620, 640); ctx.line_to(1300, 640); ctx.line_to(W, H); ctx.close_path(); ctx.set_source(lin(ctx, 0, 640, 0, H, [(0, '#8a3a2a'), (1, '#5a1a12')])); ctx.fill()
        ctx.move_to(0, 0); ctx.line_to(620, 300); ctx.line_to(1300, 300); ctx.line_to(W, 0); ctx.close_path(); ctx.set_source_rgba(*hexc('#6a4428')); ctx.fill()
        # tube lights on side walls (ON)
        for (x0, y0, x1, y1) in ((120, 150, 300, 240), (380, 270, 480, 320), (1800, 150, 1620, 240), (1540, 270, 1440, 320)):
            ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(14); ctx.stroke()
            glow(ctx, (x0 + x1)/2, (y0 + y1)/2, 200, (1, 1, 0.95), 0.4)
        # ceiling fans
        for (cx, cy, s) in ((760, 160, 1.0), (1160, 160, 1.0)):
            ctx.rectangle(cx - 4, 60, 8, cy - 60); ctx.set_source_rgba(*hexc('#4a4a52')); ctx.fill()
            ellipse(ctx, cx, cy, 34, 14); ctx.fill()
        # long tables with banana leaves (two rows in perspective)
        for side in (-1, 1):
            for k in range(6):
                f = k/6; y = 1000 - f*330; xc = 960 + side*(380 - f*230); wd = 260*(1 - f*0.6)
                rrect(ctx, xc - wd/2, y, wd, 22*(1 - f*0.5), 4); ctx.set_source_rgba(*hexc('#f4f0e8')); ctx.fill()
                ellipse(ctx, xc, y + 2, wd*0.32, 10*(1 - f*0.5)); ctx.set_source_rgba(*hexc('#3a9a3a')); ctx.fill()
        # flower garlands on the back wall
        for k in range(8):
            xx = 640 + k*85; ctx.move_to(xx, 320); ctx.curve_to(xx + 20, 380, xx + 60, 380, xx + 85, 320)
            ctx.set_source_rgba(*hexc('#ff9a1a' if k % 2 else '#ffd23f')); ctx.set_line_width(10); ctx.stroke()
        rrect(ctx, 820, 420, 280, 90, 10); ctx.set_source_rgba(*hexc('#b8202e')); ctx.fill()
        ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(40)
        e = ctx.text_extents('WELCOME'); ctx.move_to(960 - e[2]/2 - e[0], 480); ctx.set_source_rgba(1, 0.9, 0.5, 1); ctx.show_text('WELCOME'); ctx.new_path()
    return d

def verandah():
    """front verandah floor at the door: shoes and chappals left outside"""
    def d(ctx):
        ctx.set_source(lin(ctx, 0, 0, 0, H, [(0, '#3a2a20'), (1, '#1a120c')])); ctx.paint()
        ctx.rectangle(700, 0, 520, 640); ctx.set_source(lin(ctx, 0, 0, 0, 640, [(0, '#ffcc78'), (1, '#c87a3a')])); ctx.fill()
        for x in (680, 1220): ctx.rectangle(x - 30, 0, 60, 660); ctx.set_source(lin(ctx, x - 30, 0, x + 30, 0, [(0, '#8a5432'), (1, '#3a1e10')])); ctx.fill()
        ctx.rectangle(640, 640, 640, 40); ctx.set_source_rgba(*hexc('#5a3220')); ctx.fill()
        ctx.rectangle(0, 680, W, 400); ctx.set_source(lin(ctx, 0, 680, 0, H, [(0, '#9a3a2a'), (1, '#5a1a12')])); ctx.fill()
        for k in range(4): ellipse(ctx, 300 + k*450, 760 + 20*(k % 2), 180, 10); ctx.set_source_rgba(1, 0.85, 0.7, 0.12); ctx.fill()
        glow(ctx, 960, 400, 600, (1, 0.8, 0.45), 0.25)
    return d

bgs.BUILDERS.update({'thar': lambda: tharavadu(True), 'thar_dark': lambda: tharavadu(False), 'room': lambda: room(True),
                     'room_dark': lambda: room(False), 'view': view_card, 'dining': dining, 'verandah': verandah})

if __name__ == '__main__':
    for n in ('thar', 'thar_dark', 'room', 'room_dark', 'view', 'dining', 'verandah'):
        s = bgs.get(n); small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 960, 540); c = cairo.Context(small); c.scale(0.25, 0.25); c.set_source_surface(s); c.paint()
        small.write_to_png(f'/home/claude/det2/out/bg_{n}.png')
