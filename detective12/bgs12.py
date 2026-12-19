"""Detective Arjun ep 12 backgrounds: Chithralayam heritage art gallery, Thiruvananthapuram (night before an exhibition).
'ext12' / 'ext12_dark' (street at night: colonial gallery building with tiled roof + arched windows (lit / dark), ചിത്രാലയം board, street lamps,
Sasi's tea stall across the road (always lit)), 'hall12' (exhibition hall: maroon walls, wainscot, teak floor, track spotlights, side window opening WIN12,
office door, switch box SWB; frames are drawn dynamically), 'off12' (manager's office: desk, shelf, window, wall clock; fan / lamp / laptop dynamic),
'studio12' (upstairs studio: skylight, easels, paint table, open ceiling light), 'yard12' (back yard: generator shed + boundary wall, tea stall roof behind).
Registered into bgs.BUILDERS (2x cached). All signs Malayalam."""
import math, random, cairo, sys
sys.path.append('/home/claude/det'); sys.path.append('/home/claude/pz'); sys.path.append('/home/claude/det6')
import mlpatch
from chars import hexc, mix, lt, dk, ellipse, rrect, outline
import bgs
from bgs import lin, rad, glow, palm, W, H
from wd import text, text_w

FLOOR = 1000
WIN12 = (1450, 300, 330, 430)       # hall side window opening (x, y, w, h)
SWB = (1250, 430)                   # switch box centre (hall wall, right of the main frame)
OFFDOOR = (120, 330, 230, 670)
CENTER = (860, 470)                 # centre of the main frame (Nila)
GROUP = ((520, 470), (860, 470), (1200, 470))   # three frames (clue 3) – reuse the same wall slots
TEA = (1560, 760)                   # tea stall counter centre on ext12
LAMP_X = (330, 1300)

def wall(ctx, y0, y1, col):
    ctx.rectangle(0, y0, W, y1 - y0); ctx.set_source(lin(ctx, 0, y0, 0, y1, [(0, dk(col, 0.25)), (0.5, col), (1, dk(col, 0.15))])); ctx.fill()
    rnd = random.Random(4)
    for k in range(260):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(y0, y1), rnd.uniform(1, 3), 0, 2*math.pi); ctx.set_source_rgba(0, 0, 0, 0.05); ctx.fill()

def floor_boards(ctx, y0, col='#7a4a26'):
    ctx.rectangle(0, y0, W, H - y0); ctx.set_source(lin(ctx, 0, y0, 0, H, [(0, dk(col, 0.2)), (1, lt(col, 0.1))])); ctx.fill()
    for k in range(-12, 13):
        ctx.move_to(960 + k*80, y0); ctx.line_to(960 + k*230, H); ctx.set_source_rgba(0, 0, 0, 0.22); ctx.set_line_width(2.5); ctx.stroke()
    for yy in (y0 + 22, y0 + 55, y0 + 100):
        ctx.rectangle(0, yy, W, 2); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
    ctx.rectangle(0, y0, W, 6); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()

def wainscot(ctx, y0, y1, col='#5a3018'):
    ctx.rectangle(0, y0, W, y1 - y0); ctx.set_source(lin(ctx, 0, y0, 0, y1, [(0, lt(col, 0.1)), (1, dk(col, 0.3))])); ctx.fill()
    for k in range(13):
        x = 20 + k*150; rrect(ctx, x, y0 + 22, 120, y1 - y0 - 44, 6); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill(); rrect(ctx, x + 4, y0 + 26, 112, y1 - y0 - 52, 5); ctx.set_source_rgba(1, 0.8, 0.5, 0.06); ctx.fill()
    ctx.rectangle(0, y0, W, 12); ctx.set_source(lin(ctx, 0, y0, 0, y0 + 12, [(0, '#f2cf6a'), (1, '#6a4a12')])); ctx.fill()

def tile_roof(ctx, x0, x1, y_eave, y_ridge, col='#a8402a'):
    ctx.move_to(x0 - 50, y_eave); ctx.line_to(x0 + 120, y_ridge); ctx.line_to(x1 - 120, y_ridge); ctx.line_to(x1 + 50, y_eave); ctx.close_path()
    ctx.set_source(lin(ctx, 0, y_ridge, 0, y_eave, [(0, lt(col, 0.1)), (1, dk(col, 0.35))])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
    for k in range(1, 7):
        y = y_ridge + (y_eave - y_ridge)*k/7; u = k/7
        ctx.move_to(x0 + 120 - 170*u, y); ctx.line_to(x1 - 120 + 170*u, y); ctx.set_source_rgba(0.2, 0.06, 0.02, 0.45); ctx.set_line_width(3); ctx.stroke()

def street_lamp(ctx, x, base, on=True):
    if on: glow(ctx, x + 60, base - 520, 380, (1, 0.85, 0.55), 0.55)
    ctx.rectangle(x - 8, base - 540, 16, 540); ctx.set_source(lin(ctx, x - 8, 0, x + 8, 0, [(0, '#5a5e68'), (1, '#22242c')])); ctx.fill()
    ctx.move_to(x, base - 530); ctx.curve_to(x + 20, base - 570, x + 60, base - 570, x + 70, base - 540); ctx.set_source_rgba(*hexc('#3a3e48')); ctx.set_line_width(8); ctx.stroke()
    ellipse(ctx, x + 70, base - 530, 34, 12); ctx.set_source_rgba(*hexc('#fff4c8' if on else '#6a6a70')); ctx.fill()

def arch_window(ctx, x, y, w, h, lit):
    ctx.move_to(x, y + h); ctx.line_to(x, y + w/2); ctx.arc(x + w/2, y + w/2, w/2, math.pi, 2*math.pi); ctx.line_to(x + w, y + h); ctx.close_path()
    if lit: ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#ffe6a0'), (1, '#f0a84a')]))
    else: ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#141a30'), (1, '#0a0e1c')]))
    ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#f4efe4')); ctx.set_line_width(9); ctx.stroke()
    ctx.move_to(x + w/2, y); ctx.line_to(x + w/2, y + h); ctx.move_to(x, y + h*0.55); ctx.line_to(x + w, y + h*0.55); ctx.set_source_rgba(*hexc('#f4efe4')); ctx.set_line_width(5); ctx.stroke()

def ext(lit):
    def d(ctx):
        ctx.rectangle(0, 0, W, H); ctx.set_source(lin(ctx, 0, 0, 0, 700, [(0, '#050a22'), (0.7, '#16204a'), (1, '#2a2a5a')])); ctx.fill()
        rnd = random.Random(8)
        for k in range(120): ctx.arc(rnd.uniform(0, W), rnd.uniform(0, 520), rnd.uniform(1, 2.6), 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, rnd.uniform(0.3, 0.8)); ctx.fill()
        glow(ctx, 1500, 150, 200, (0.9, 0.92, 1), 0.35); ctx.arc(1500, 150, 52, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f4f0dc')); ctx.fill()
        for x, s in ((40, 1.0), (1880, 0.9)): palm(ctx, x, 720, s, '#0a0e22')
        # far city
        for k in range(14):
            x = k*150 - 20; h = 120 + (k*53) % 140; ctx.rectangle(x, 640 - h, 120, h); ctx.set_source_rgba(*hexc('#121a3a')); ctx.fill()
            for j in range(4):
                if (k + j) % 3: ctx.rectangle(x + 15 + j*25, 650 - h + 20, 12, 16); ctx.set_source_rgba(1, 0.85, 0.5, 0.5); ctx.fill()
        # gallery building
        x0, x1, base = 260, 1300, 860
        ctx.rectangle(x0, 420, x1 - x0, base - 420); ctx.set_source(lin(ctx, x0, 0, x1, 0, [(0, '#e8e0cc'), (0.5, '#f6f0e0'), (1, '#c8bea8')])); ctx.fill_preserve(); outline(ctx, 4, 0.6)
        tile_roof(ctx, x0, x1, 430, 270)
        ctx.rectangle(x0, 600, x1 - x0, 14); ctx.set_source_rgba(*hexc('#b8ae98')); ctx.fill()
        for k in range(6):
            wx = x0 + 60 + k*165
            if k in (2, 3): continue
            arch_window(ctx, wx, 460, 100, 120, lit); arch_window(ctx, wx, 660, 100, 150, lit)
        # portico
        cx = (x0 + x1)/2
        ctx.move_to(cx - 210, 560); ctx.line_to(cx, 470); ctx.line_to(cx + 210, 560); ctx.close_path(); ctx.set_source(lin(ctx, 0, 470, 0, 560, [('#f8f4ea'), ('#d8d0bc')][0:1] and [(0, '#f8f4ea'), (1, '#d8d0bc')])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
        for px in (cx - 180, cx - 70, cx + 70, cx + 180):
            ctx.rectangle(px - 16, 560, 32, base - 560); ctx.set_source(lin(ctx, px - 16, 0, px + 16, 0, [(0, '#fffaf0'), (1, '#b8b0a0')])); ctx.fill_preserve(); outline(ctx, 2, 0.4)
        ctx.rectangle(cx - 60, 640, 120, base - 640); ctx.set_source(lin(ctx, 0, 640, 0, base, [(0, '#ffd890' if lit else '#1a1428'), (1, '#e0943a' if lit else '#0a0814')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
        rrect(ctx, cx - 250, 372, 500, 80, 12); ctx.set_source_rgba(*hexc('#5a1420')); ctx.fill_preserve(); ctx.set_source(lin(ctx, 0, 0, 1, 0, [(0, '#f2cf6a'), (1, '#c8962e')])); ctx.set_line_width(6); ctx.stroke()
        text(ctx, 'ചിത്രാലയം ആർട്ട് ഗാലറി', cx, 426, 40, '#ffd86a')
        for k in range(5): ctx.rectangle(cx - 100 - k*0 - 30*k + 60, base + k*10, 0, 0)
        for k in range(3): rrect(ctx, cx - 170 + k*0, base + k*12, 340, 14, 3); ctx.set_source_rgba(*hexc('#c8c0ac')); ctx.fill()
        # compound wall + gate
        ctx.rectangle(0, 860, W, 50); ctx.set_source(lin(ctx, 0, 860, 0, 910, [(0, '#d8d2c4'), (1, '#9a9284')])); ctx.fill()
        for k in range(20): ctx.rectangle(k*100, 850, 60, 12); ctx.set_source_rgba(*hexc('#b0a894')); ctx.fill()
        # tea stall across the road (right), always lit
        tx = 1380
        ctx.rectangle(tx, 600, 480, 300); ctx.set_source(lin(ctx, tx, 0, tx + 480, 0, [(0, '#6a4a2a'), (1, '#3a2614')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
        ctx.move_to(tx - 40, 610); ctx.line_to(tx + 520, 610); ctx.line_to(tx + 470, 540); ctx.line_to(tx + 10, 540); ctx.close_path(); ctx.set_source(lin(ctx, 0, 540, 0, 610, [(0, '#c84a2a'), (1, '#7a2414')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
        ctx.rectangle(tx + 30, 650, 420, 140); ctx.set_source(lin(ctx, 0, 650, 0, 790, [(0, '#ffe2a0'), (1, '#e09a4a')])); ctx.fill()
        glow(ctx, tx + 240, 700, 330, (1, 0.8, 0.45), 0.55)
        ctx.arc(tx + 240, 670, 16, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 0.85, 1); ctx.fill()
        for k in range(5):
            jx = tx + 70 + k*80; rrect(ctx, jx - 26, 720, 52, 64, 10); ctx.set_source_rgba(0.9, 0.95, 1, 0.55); ctx.fill(); rrect(ctx, jx - 22, 745, 44, 36, 6); ctx.set_source_rgba(*hexc(('#e0902a', '#c86a2a', '#f0c04a', '#a86a3a', '#e0b060')[k])); ctx.fill()
        ctx.rectangle(tx, 790, 480, 110); ctx.set_source(lin(ctx, 0, 790, 0, 900, [(0, '#8a5a30'), (1, '#4a2a14')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
        for px in (tx + 90, tx + 390): ctx.rectangle(px - 4, 470, 8, 80); ctx.set_source_rgba(*hexc('#3a2a1a')); ctx.fill()
        rrect(ctx, tx + 60, 440, 360, 56, 8); ctx.set_source_rgba(*hexc('#1a4a2a')); ctx.fill_preserve(); outline(ctx, 2, 0.6); text(ctx, 'ശശി ടീ സ്റ്റാൾ', tx + 240, 480, 34, '#ffffff')
        # road
        ctx.rectangle(0, 900, W, H - 900); ctx.set_source(lin(ctx, 0, 900, 0, H, [(0, '#2a2a34'), (1, '#121218')])); ctx.fill()
        for k in range(8): rrect(ctx, k*280 + 40, 990, 150, 12, 4); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()
        for x in LAMP_X: street_lamp(ctx, x, 905, True)
        ctx.save(); ctx.translate(1440, 960); ctx.scale(1, 0.2); ctx.arc(0, 0, 300, 0, 2*math.pi); ctx.set_source(rad(0, 0, 10, 300, [(0, (1, 0.8, 0.45, 0.35)), (1, (1, 0.8, 0.45, 0))])); ctx.fill(); ctx.restore()
        if not lit:
            ctx.rectangle(x0, 270, x1 - x0, base - 270); ctx.set_source_rgba(0.02, 0.03, 0.1, 0.25); ctx.fill()
    return d

def frame_slot_shadow(ctx, cx, cy, w, h):
    rrect(ctx, cx - w/2 + 10, cy - h/2 + 14, w, h, 4); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()

def spot(ctx, x, y_top, y_floor, w=230, a=0.16):
    ctx.move_to(x - 26, y_top); ctx.line_to(x + 26, y_top); ctx.line_to(x + w, y_floor); ctx.line_to(x - w, y_floor); ctx.close_path()
    ctx.set_source(lin(ctx, 0, y_top, 0, y_floor, [(0, (1, 0.95, 0.8, a)), (1, (1, 0.95, 0.8, 0.02))])); ctx.fill()

def hall(room2=False):
    def d(ctx):
        wall(ctx, 0, 760, '#1e4a3e' if room2 else '#7a2a34')
        ctx.rectangle(0, 0, W, 90); ctx.set_source(lin(ctx, 0, 0, 0, 90, [(0, '#2a1410'), (1, '#4a2418')])); ctx.fill()
        ctx.rectangle(0, 84, W, 12); ctx.set_source(lin(ctx, 0, 84, 0, 96, [(0, '#f2cf6a'), (1, '#6a4a12')])); ctx.fill()
        ctx.rectangle(0, 112, W, 10); ctx.set_source_rgba(*hexc('#1a1a1e')); ctx.fill()
        for x in (520, 860, 1200):
            rrect(ctx, x - 22, 118, 44, 30, 6); ctx.set_source_rgba(*hexc('#2a2a30')); ctx.fill(); ctx.arc(x, 152, 13, 0, 2*math.pi); ctx.set_source_rgba(1, 0.97, 0.85, 1); ctx.fill()
        wainscot(ctx, 760, 990)
        floor_boards(ctx, 990)
        # small side paintings (static)
        for (cx, cy, w, h, col) in ((1010, 680, 0, 0, None),):
            pass
        if room2:
            for x in (520, 860, 1200): spot(ctx, x, 152, 990, 300, 0.10)
            rrect(ctx, 1500, 200, 300, 70, 10); ctx.set_source_rgba(*hexc('#10241e')); ctx.fill(); text(ctx, 'ഹാൾ 2', 1650, 248, 38, '#ffd23f')
            for px in (1550, 1750):
                ctx.rectangle(px - 6, 860, 12, 130); ctx.set_source(lin(ctx, px - 6, 0, px + 6, 0, [(0, '#f2cf6a'), (1, '#6a4a12')])); ctx.fill()
            return
        # office door (left)
        x, y, w, h = OFFDOOR
        rrect(ctx, x - 16, y - 16, w + 32, h + 16, 8); ctx.set_source_rgba(*hexc('#3a1c0c')); ctx.fill()
        ctx.rectangle(x, y, w, h); ctx.set_source(lin(ctx, x, 0, x + w, 0, [(0, '#8a5228'), (1, '#4a2410')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
        for (yy, hh) in ((y + 30, 260), (y + 330, 300)): rrect(ctx, x + 30, yy, w - 60, hh, 6); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.fill()
        ctx.arc(x + w - 30, y + 360, 10, 0, 2*math.pi); ctx.set_source(lin(ctx, 0, 0, 1, 0, [(0, '#f2cf6a'), (1, '#8a6a20')])); ctx.fill()
        rrect(ctx, x + 30, y - 70, w - 60, 46, 8); ctx.set_source_rgba(*hexc('#1a1a22')); ctx.fill(); text(ctx, 'മാനേജർ', x + w/2, y - 36, 28, '#ffd23f')
        # switch box
        sx, sy = SWB
        rrect(ctx, sx - 50, sy - 70, 100, 140, 8); ctx.set_source(lin(ctx, sx - 50, 0, sx + 50, 0, [(0, '#c8ccd4'), (1, '#6a6e78')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
        ctx.move_to(sx - 30, sy - 50); ctx.line_to(sx, sy - 62); ctx.line_to(sx + 30, sy - 50); ctx.close_path(); ctx.set_source_rgba(*hexc('#f0c020')); ctx.fill()
        ctx.move_to(sx, sy - 400); ctx.line_to(sx, sy - 72); ctx.set_source_rgba(0.1, 0.1, 0.1, 0.6); ctx.set_line_width(4); ctx.stroke()
        # window opening (dark night behind, frame/bars drawn dynamically)
        x, y, w, h = WIN12
        rrect(ctx, x - 26, y - 26, w + 52, h + 64, 6); ctx.set_source_rgba(*hexc('#e8dcc0')); ctx.fill_preserve(); outline(ctx, 3, 0.5)
        ctx.rectangle(x, y, w, h); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#0a1030'), (1, '#1e2a50')])); ctx.fill()
        rnd = random.Random(3)
        for k in range(20): ctx.arc(x + rnd.uniform(0, w), y + rnd.uniform(0, h*0.6), 1.6, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill()
        palm(ctx, x + w*0.7, y + h + 40, 0.55, '#060a1a')
        ctx.rectangle(x - 36, y + h + 20, w + 72, 22); ctx.set_source(lin(ctx, 0, y + h + 20, 0, y + h + 42, [(0, '#f4ead4'), (1, '#b8ac94')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
        # bench + rope stand
        for px in (700, 1020):
            ctx.rectangle(px - 6, 860, 12, 130); ctx.set_source(lin(ctx, px - 6, 0, px + 6, 0, [(0, '#f2cf6a'), (1, '#6a4a12')])); ctx.fill(); ctx.arc(px, 856, 14, 0, 2*math.pi); ctx.fill()
        ctx.move_to(706, 880); ctx.curve_to(800, 930, 920, 930, 1014, 880); ctx.set_source_rgba(*hexc('#a8142a')); ctx.set_line_width(12); ctx.stroke()
        rrect(ctx, 560, 1000, 0, 0, 0)
        for x in (520, 860, 1200): spot(ctx, x, 152, 990, 300, 0.10)
    return d

def office():
    def d(ctx):
        wall(ctx, 0, 1000, '#c8b48a')
        ctx.rectangle(0, 0, W, 70); ctx.set_source_rgba(*hexc('#3a2a1a')); ctx.fill()
        floor_boards(ctx, 1000, '#6a3a1e')
        # window (night)
        x, y, w, h = 1340, 220, 420, 380
        rrect(ctx, x - 22, y - 22, w + 44, h + 44, 6); ctx.set_source_rgba(*hexc('#5a3a1e')); ctx.fill()
        ctx.rectangle(x, y, w, h); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#0a1030'), (1, '#24305a')])); ctx.fill()
        ctx.arc(x + 320, y + 90, 30, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f4f0dc')); ctx.fill()
        palm(ctx, x + 120, y + h + 30, 0.5, '#060a1a')
        ctx.move_to(x + w/2, y); ctx.line_to(x + w/2, y + h); ctx.set_source_rgba(*hexc('#5a3a1e')); ctx.set_line_width(12); ctx.stroke()
        # book shelf (left)
        ctx.rectangle(80, 240, 380, 640); ctx.set_source(lin(ctx, 80, 0, 460, 0, [(0, '#6a3a1a'), (1, '#3a1c08')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
        rnd = random.Random(2)
        for r in range(4):
            yy = 260 + r*155; ctx.rectangle(92, yy + 130, 356, 12); ctx.set_source_rgba(*hexc('#2a1406')); ctx.fill()
            xx = 100
            while xx < 430:
                bw = rnd.uniform(18, 34); bh = rnd.uniform(90, 125); ctx.rectangle(xx, yy + 130 - bh, bw, bh); ctx.set_source_rgba(*hexc(rnd.choice(('#a8322a', '#2a5a8a', '#d8a83a', '#3a7a4a', '#6a3a8a', '#e0d8c0')))); ctx.fill_preserve(); outline(ctx, 1.5, 0.4); xx += bw + 3
        # framed certificate + small painting
        rrect(ctx, 560, 250, 220, 160, 4); ctx.set_source(lin(ctx, 0, 0, 1, 0, [(0, '#f2cf6a'), (1, '#8a6a20')])); ctx.fill(); ctx.rectangle(576, 266, 188, 128); ctx.set_source_rgba(*hexc('#f8f2e0')); ctx.fill()
        for k in range(4): ctx.rectangle(600, 290 + k*24, 140, 6); ctx.set_source_rgba(0.3, 0.3, 0.3, 0.4); ctx.fill()
        # desk
        ctx.rectangle(500, 760, 900, 40); ctx.set_source(lin(ctx, 0, 760, 0, 800, [(0, '#9a5a2a'), (1, '#5a2e10')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
        ctx.rectangle(520, 800, 860, 200); ctx.set_source(lin(ctx, 520, 0, 1380, 0, [(0, '#7a4220'), (1, '#4a2410')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
        for k in range(3): rrect(ctx, 1150, 820 + k*58, 200, 48, 6); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.fill(); rrect(ctx, 1225, 838 + k*58, 50, 10, 4); ctx.set_source(lin(ctx, 0, 0, 1, 0, [(0, '#f2cf6a'), (1, '#8a6a20')])); ctx.fill()
        rrect(ctx, 1080, 0, 0, 0, 0)
    return d

def studio():
    def d(ctx):
        wall(ctx, 0, 980, '#d8cfb8')
        ctx.move_to(0, 0); ctx.line_to(W, 0); ctx.line_to(W, 160); ctx.line_to(0, 160); ctx.close_path(); ctx.set_source(lin(ctx, 0, 0, 0, 160, [(0, '#5a4a3a'), (1, '#8a7a6a')])); ctx.fill()
        for k in range(3):
            x = 380 + k*560; ctx.rectangle(x, 20, 300, 120); ctx.set_source(lin(ctx, 0, 20, 0, 140, [(0, '#0a1030'), (1, '#1e2a50')])); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#3a2a1a')); ctx.set_line_width(8); ctx.stroke()
        floor_boards(ctx, 980, '#8a6a4a')
        rnd = random.Random(5)
        for k in range(40): ellipse(ctx, rnd.uniform(0, W), rnd.uniform(1000, H), rnd.uniform(6, 18), rnd.uniform(3, 7)); ctx.set_source_rgba(*hexc(rnd.choice(('#e0402a', '#2a6ae0', '#f0c020', '#2aa060', '#ffffff')), 0.5)); ctx.fill()
        # canvases leaning on the wall
        for (x, w, h, col) in ((90, 260, 330, '#3a6a8a'), (300, 220, 280, '#c86a3a'), (1620, 260, 340, '#6a8a3a')):
            ctx.save(); ctx.translate(x, 980); ctx.rotate(-0.05); ctx.rectangle(0, -h, w, h); ctx.set_source(lin(ctx, 0, -h, w, 0, [(0, lt(col, 0.2)), (1, dk(col, 0.3))])); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#e8dcc0')); ctx.set_line_width(10); ctx.stroke(); ctx.restore()
        # paint table
        ctx.rectangle(1200, 820, 340, 24); ctx.set_source(lin(ctx, 0, 820, 0, 844, [(0, '#9a7a5a'), (1, '#5a3a1a')])); ctx.fill()
        for px in (1220, 1520): ctx.rectangle(px, 844, 16, 140); ctx.set_source_rgba(*hexc('#4a2a10')); ctx.fill()
        for k in range(6):
            cx = 1240 + k*50; rrect(ctx, cx - 12, 780, 24, 40, 5); ctx.set_source_rgba(*hexc(('#e0402a', '#2a6ae0', '#f0c020', '#2aa060', '#ffffff', '#8a3ac0')[k])); ctx.fill_preserve(); outline(ctx, 1.5, 0.5)
        ellipse(ctx, 1470, 808, 46, 12); ctx.set_source_rgba(*hexc('#f0e6d0')); ctx.fill()
        # hanging bare light holder (being fixed)
        ctx.move_to(960, 160); ctx.line_to(960, 300); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.set_line_width(4); ctx.stroke(); rrect(ctx, 945, 296, 30, 36, 6); ctx.set_source_rgba(*hexc('#3a3a40')); ctx.fill()
        rrect(ctx, 1380, 190, 420, 66, 10); ctx.set_source_rgba(*hexc('#3a2a1a')); ctx.fill(); text(ctx, 'സ്റ്റുഡിയോ', 1590, 236, 36, '#ffd23f')
    return d

def yard():
    def d(ctx):
        ctx.rectangle(0, 0, W, H); ctx.set_source(lin(ctx, 0, 0, 0, 700, [(0, '#050a22'), (1, '#20285a')])); ctx.fill()
        rnd = random.Random(12)
        for k in range(90): ctx.arc(rnd.uniform(0, W), rnd.uniform(0, 500), rnd.uniform(1, 2.5), 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, rnd.uniform(0.3, 0.8)); ctx.fill()
        ctx.arc(300, 140, 46, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f4f0dc')); ctx.fill()
        palm(ctx, 1800, 700, 1.0, '#0a0e22'); palm(ctx, 120, 650, 0.8, '#0a0e22')
        # tea stall roof + bulb glow behind the wall (right)
        ctx.move_to(1250, 560); ctx.line_to(1900, 560); ctx.line_to(1850, 480); ctx.line_to(1300, 480); ctx.close_path(); ctx.set_source(lin(ctx, 0, 480, 0, 560, [(0, '#c84a2a'), (1, '#7a2414')])); ctx.fill()
        glow(ctx, 1560, 600, 360, (1, 0.8, 0.45), 0.6)
        # boundary wall
        ctx.rectangle(1150, 600, 770, 250); ctx.set_source(lin(ctx, 0, 600, 0, 850, [(0, '#d8d2c4'), (1, '#8a8274')])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
        for k in range(8): ctx.rectangle(1150 + k*100, 590, 60, 14); ctx.set_source_rgba(*hexc('#b0a894')); ctx.fill()
        # gallery back wall (left)
        ctx.rectangle(0, 300, 560, 700); ctx.set_source(lin(ctx, 0, 0, 560, 0, [(0, '#c8bea8'), (1, '#e8e0cc')])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
        tile_roof(ctx, -100, 620, 310, 180)
        arch_window(ctx, 150, 420, 100, 150, False); arch_window(ctx, 340, 420, 100, 150, False)
        # generator shed
        ctx.rectangle(640, 620, 440, 380); ctx.set_source(lin(ctx, 640, 0, 1080, 0, [(0, '#7a7e88'), (1, '#4a4e58')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
        ctx.move_to(610, 630); ctx.line_to(1110, 600); ctx.line_to(1110, 570); ctx.line_to(610, 600); ctx.close_path(); ctx.set_source_rgba(*hexc('#5a5e68')); ctx.fill()
        for k in range(12): ctx.move_to(610 + k*42, 600 - k*2.5); ctx.line_to(610 + k*42, 630 - k*2.5); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.set_line_width(2); ctx.stroke()
        rrect(ctx, 700, 700, 320, 60, 8); ctx.set_source_rgba(*hexc('#1a1a22')); ctx.fill(); text(ctx, 'ജനറേറ്റർ', 860, 742, 34, '#ffd23f')
        ctx.rectangle(0, 1000, W, H - 1000); ctx.set_source(lin(ctx, 0, 1000, 0, H, [(0, '#3a3a2a'), (1, '#141410')])); ctx.fill()
        rnd = random.Random(1)
        for k in range(80): ctx.move_to(rnd.uniform(0, W), rnd.uniform(1000, H)); ctx.rel_line_to(rnd.uniform(-4, 4), -rnd.uniform(8, 18)); ctx.set_source_rgba(0.3, 0.4, 0.2, 0.6); ctx.set_line_width(2); ctx.stroke()
    return d

bgs.BUILDERS.update({'ext12': lambda: ext(True), 'ext12_dark': lambda: ext(False), 'hall12': hall, 'hall12b': lambda: hall(True), 'off12': office, 'studio12': studio, 'yard12': yard})
if __name__ == '__main__':
    for n in ('hall12b', 'ext12', 'ext12_dark', 'hall12', 'off12', 'studio12', 'yard12'):
        s = bgs.get(n); small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 960, 540); c = cairo.Context(small); c.scale(0.25, 0.25); c.set_source_surface(s); c.paint(); small.write_to_png(f'/home/claude/det12/bg_{n}.png')
