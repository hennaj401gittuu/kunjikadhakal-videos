"""Detective Arjun ep 4 backgrounds: Alappuzha backwater at night with a lit houseboat (kettuvallam) at a lonely island jetty,
owner's cabin (lit / dark) with a secret wall panel, front deck lounge (lanterns, frying counter, far jetty with lamp),
houseboat kitchen, close jetty at the stern. Registered into bgs.BUILDERS (2x cached)."""
import math, random, cairo, sys
sys.path.append('/home/claude/det'); sys.path.append('/home/claude/pz')
from chars import hexc, mix, lt, dk, shade, vshade, ellipse, rrect, outline
import bgs
from bgs import lin, rad, glow, palm, W, H
from wd import text

FLOOR = 1000            # interior floor line for people
JETTY_Y = 830           # exterior jetty plank line (people on the jetty, s ~ 0.34)
CJ_FLOOR = 1010         # close jetty floor
PANEL = (700, 380, 230, 300)       # secret wall panel in the cabin (x, y, w, h)
CWIN = (1290, 250, 440, 360)       # cabin window
TABLE = (980, 760, 300)            # cabin table x, top y, width
FAR_JETTY = (1420, 610)            # far jetty lamp position seen from the deck

def stars(ctx, n=120, seed=3, ymax=480):
    rnd = random.Random(seed)
    for k in range(n):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(0, ymax), rnd.uniform(0.6, 2.0), 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, rnd.uniform(0.25, 0.85)); ctx.fill()

def moon(ctx, x, y, r=56):
    glow(ctx, x, y, r*6, (0.75, 0.82, 1.0), 0.35)
    ctx.arc(x, y, r, 0, 2*math.pi); ctx.set_source(rad(x - r*0.3, y - r*0.3, r*0.1, r*1.1, [(0, hexc('#fffbea')), (1, hexc('#e6dcb8'))])); ctx.fill()
    for (dx, dy, rr) in ((-14, 8, 10), (16, -12, 7), (8, 20, 6)):
        ctx.arc(x + dx, y + dy, rr, 0, 2*math.pi); ctx.set_source_rgba(0.75, 0.7, 0.55, 0.35); ctx.fill()

def far_bank(ctx, y, col='#0a1020', seed=5, palms=14, s=0.55):
    ctx.move_to(0, y)
    rnd = random.Random(seed)
    for k in range(13): ctx.line_to(k*160, y - rnd.uniform(10, 40))
    ctx.line_to(W, y + 30); ctx.line_to(0, y + 30); ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    for k in range(palms):
        palm(ctx, 40 + k*(W/palms) + rnd.uniform(-40, 40), y + 6, s*rnd.uniform(0.75, 1.15), col, rnd.uniform(-0.15, 0.15))

def water(ctx, y0, y1, top='#16204a', bot='#060a1a', moon_x=None, seed=8):
    ctx.rectangle(0, y0, W, y1 - y0); ctx.set_source(lin(ctx, 0, y0, 0, y1, [(0, top), (1, bot)])); ctx.fill()
    rnd = random.Random(seed)
    for k in range(70):
        y = rnd.uniform(y0 + 6, y1); w_ = rnd.uniform(40, 200)*(0.5 + (y - y0)/(y1 - y0))
        ctx.rectangle(rnd.uniform(-50, W), y, w_, 2 + 2*(y - y0)/(y1 - y0)); ctx.set_source_rgba(0.6, 0.7, 1, rnd.uniform(0.04, 0.12)); ctx.fill()
    if moon_x is not None:
        for k in range(26):
            y = y0 + 8 + k*(y1 - y0 - 10)/26; w_ = 40 + k*7 + rnd.uniform(-20, 30)
            ctx.rectangle(moon_x - w_/2 + rnd.uniform(-20, 20), y, w_, 3 + k*0.15); ctx.set_source_rgba(1, 0.96, 0.8, 0.35 - k*0.01); ctx.fill()

def lantern(ctx, x, y, s=1.0, on=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -40); ctx.line_to(0, -10); ctx.set_source_rgba(0.15, 0.1, 0.05, 1); ctx.set_line_width(3); ctx.stroke()
    if on: glow(ctx, 0, 14, 120, (1, 0.75, 0.35), 0.45)
    rrect(ctx, -14, -10, 28, 44, 8); ctx.set_source(lin(ctx, -14, 0, 14, 0, [(0, '#ffb43a'), (0.5, '#fff0b0'), (1, '#ff9a2a')]) if on else lin(ctx, 0, 0, 1, 0, [(0, '#5a4a3a'), (1, '#3a2a1a')])); ctx.fill()
    ctx.rectangle(-17, -14, 34, 6); ctx.rectangle(-17, 32, 34, 6); ctx.set_source_rgba(*hexc('#3a2210')); ctx.fill()
    ctx.restore()

def thatch(ctx, x0, x1, y_eave, y_top, col='#c8963e'):
    """arched woven-bamboo roof (side view)"""
    ctx.move_to(x0, y_eave); ctx.curve_to(x0 + 20, y_top, x1 - 20, y_top, x1, y_eave); ctx.close_path()
    ctx.set_source(lin(ctx, 0, y_top, 0, y_eave, [(0, lt(col, 0.18)), (0.6, col), (1, dk(col, 0.35))])); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    for k in range(int((x1 - x0)/22) + 40):
        x = x0 - 400 + k*22
        ctx.move_to(x, y_top - 20); ctx.line_to(x + 160, y_eave + 10); ctx.set_source_rgba(0.3, 0.18, 0.05, 0.22); ctx.set_line_width(2); ctx.stroke()
        ctx.move_to(x + 160, y_top - 20); ctx.line_to(x, y_eave + 10); ctx.set_source_rgba(1, 0.9, 0.6, 0.12); ctx.stroke()
    for k in range(5):
        yy = y_top + (y_eave - y_top)*(0.25 + k*0.17)
        ctx.move_to(x0, yy + 30); ctx.curve_to(x0 + 200, yy, x1 - 200, yy, x1, yy + 30); ctx.set_source_rgba(0.35, 0.2, 0.06, 0.35); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()
    ctx.move_to(x0 - 10, y_eave); ctx.line_to(x1 + 10, y_eave); ctx.set_source_rgba(*hexc(dk(col, 0.5))); ctx.set_line_width(10); ctx.stroke()

def houseboat(ctx, x, y, s=1.0, lit=True, back_door=False):
    """side view, origin = waterline centre; ~1360 px long at s=1"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # posts + walls
    wall_top, deck = -250, -40
    ctx.rectangle(-560, wall_top, 1000, deck - wall_top); ctx.set_source(lin(ctx, 0, wall_top, 0, deck, [(0, '#6a4426'), (1, '#3a2210')])); ctx.fill()
    for k in range(8):
        wx = -540 + k*118
        if k < 7:
            rrect(ctx, wx + 18, wall_top + 50, 80, 90, 10)
            if lit and k not in (0, 3):
                ctx.set_source(lin(ctx, 0, wall_top + 50, 0, wall_top + 140, [(0, '#ffe7a0'), (1, '#ffae3a')])); ctx.fill()
                glow(ctx, wx + 58, wall_top + 95, 110, (1, 0.75, 0.35), 0.28)
                ctx.rectangle(wx + 18, wall_top + 50, 22, 90); ctx.rectangle(wx + 76, wall_top + 50, 22, 90); ctx.set_source_rgba(*hexc('#c83a2a', 0.85)); ctx.fill()
            else:
                ctx.set_source_rgba(*hexc('#1a1410')); ctx.fill()
        ctx.rectangle(wx - 6, wall_top, 12, deck - wall_top); ctx.set_source_rgba(*hexc('#2a180a')); ctx.fill()
    if back_door:
        rrect(ctx, -545, wall_top + 40, 70, 170, 6); ctx.set_source(lin(ctx, 0, wall_top, 0, deck, [(0, '#ffcf70'), (1, '#e08a2a')]) if lit else lin(ctx, 0, 0, 0, 1, [(0, '#1a1410'), (1, '#1a1410')])); ctx.fill()
    # open front lounge (right end) with railing
    ctx.rectangle(440, wall_top + 20, 170, deck - wall_top - 20); ctx.set_source_rgba(1, 0.75, 0.35, 0.22 if lit else 0.05); ctx.fill()
    for k in range(6): ctx.rectangle(450 + k*30, deck - 70, 6, 70); ctx.set_source_rgba(*hexc('#2a180a')); ctx.fill()
    ctx.rectangle(440, deck - 74, 180, 8); ctx.fill()
    # roof
    thatch(ctx, -600, 640, wall_top + 10, wall_top - 150)
    if lit:
        for k in range(7): lantern(ctx, -480 + k*175, wall_top + 40, 0.9)
    # hull
    ctx.move_to(-700, -120); ctx.curve_to(-640, -50, -600, -40, -540, -40); ctx.line_to(560, -40); ctx.curve_to(640, -40, 690, -70, 730, -150)
    ctx.curve_to(700, -60, 660, 20, 560, 30); ctx.line_to(-540, 30); ctx.curve_to(-620, 20, -680, -40, -700, -120); ctx.close_path()
    ctx.set_source(lin(ctx, 0, -60, 0, 30, [(0, '#5a3418'), (1, '#24130a')])); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    for k in range(5):
        ctx.move_to(-720, -40 + k*16); ctx.curve_to(-400, -30 + k*15, 400, -30 + k*15, 740, -60 + k*16); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.set_line_width(2); ctx.stroke()
    ctx.restore()
    ctx.move_to(-700, -120); ctx.curve_to(-640, -50, -600, -42, -540, -42); ctx.line_to(560, -42); ctx.curve_to(640, -42, 690, -70, 730, -150)
    ctx.set_source_rgba(*hexc('#a8743a')); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()

def jetty_far(ctx, x0, x1, y, s=1.0, lamp=True):
    """wooden jetty (side view) with posts in the water and a lamp post"""
    ctx.rectangle(x0, y - 14*s, x1 - x0, 16*s); ctx.set_source(lin(ctx, 0, y - 14*s, 0, y + 2, [(0, '#8a6a46'), (1, '#4a3420')])); ctx.fill()
    n = int((x1 - x0)/(90*s)) + 1
    for k in range(n):
        px = x0 + 20*s + k*90*s
        ctx.rectangle(px, y, 10*s, 60*s); ctx.set_source_rgba(*hexc('#2a1a0e')); ctx.fill()
    if lamp:
        lx = x0 + (x1 - x0)*0.7
        ctx.rectangle(lx - 4*s, y - 200*s, 8*s, 190*s); ctx.set_source_rgba(*hexc('#1a1a20')); ctx.fill()
        ctx.arc(lx, y - 205*s, 12*s, 0, 2*math.pi); ctx.set_source_rgba(1, 0.85, 0.5, 1); ctx.fill()
        glow(ctx, lx, y - 205*s, 260*s, (1, 0.75, 0.35), 0.45)
        ctx.move_to(lx - 8*s, y - 200*s); ctx.line_to(lx + 8*s, y - 200*s); ctx.line_to(lx + 120*s, y); ctx.line_to(lx - 120*s, y); ctx.close_path()
        ctx.set_source(lin(ctx, 0, y - 200*s, 0, y, [(0, (1, 0.8, 0.4, 0.16)), (1, (1, 0.8, 0.4, 0.03))])); ctx.fill()

# ------------------------------------------------------------------ worlds
def ext():
    def d(ctx):
        ctx.set_source(lin(ctx, 0, 0, 0, 600, [(0, '#050818'), (0.7, '#1a1c4a'), (1, '#3a2a5a')])); ctx.paint()
        stars(ctx); moon(ctx, 1520, 150)
        far_bank(ctx, 560)
        water(ctx, 580, H, moon_x=1520)
        # reflection of the houseboat
        ctx.save(); ctx.push_group(); ctx.translate(0, 2*820); ctx.scale(1, -1); houseboat(ctx, 1160, 820, 0.95); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.22); ctx.restore()
        houseboat(ctx, 1160, 820, 0.95)
        # island bank + jetty on the left
        ctx.move_to(0, 760); ctx.curve_to(120, 700, 260, 700, 330, 760); ctx.line_to(330, 800); ctx.line_to(0, 800); ctx.close_path(); ctx.set_source_rgba(*hexc('#0c1408')); ctx.fill()
        palm(ctx, 70, 770, 1.0, '#0a1008', 0.08); palm(ctx, 220, 760, 0.8, '#0a1008', -0.06)
        jetty_far(ctx, 230, 560, JETTY_Y, 1.0)
        ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 540, 500, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0, 0.05, 0.45))])); ctx.fill()
    return d

def plank_wall(ctx, x0, y0, x1, y1, col='#8a5a30', n=None):
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source(lin(ctx, 0, y0, 0, y1, [(0, lt(col, 0.05)), (1, dk(col, 0.25))])); ctx.fill()
    n = n or int((x1 - x0)/70)
    for k in range(n + 1):
        x = x0 + k*(x1 - x0)/n
        ctx.rectangle(x - 2, y0, 4, y1 - y0); ctx.set_source_rgba(0.12, 0.06, 0.02, 0.45); ctx.fill()
        ctx.rectangle(x + 3, y0, 3, y1 - y0); ctx.set_source_rgba(1, 0.85, 0.6, 0.08); ctx.fill()
    rnd = random.Random(int(x0 + y0))
    for k in range(int((x1 - x0)*(y1 - y0)/9000)):
        gx, gy = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        ellipse(ctx, gx, gy, rnd.uniform(6, 16), 2); ctx.set_source_rgba(0.2, 0.1, 0.03, 0.18); ctx.fill()

def wood_floor(ctx, y, col='#6a4020'):
    ctx.rectangle(0, y, W, H - y); ctx.set_source(lin(ctx, 0, y, 0, H, [(0, col), (1, dk(col, 0.45))])); ctx.fill()
    for k in range(-6, 22):
        ctx.move_to(W/2 + (k - 8)*60, y); ctx.line_to(W/2 + (k - 8)*190, H); ctx.set_source_rgba(0, 0, 0, 0.22); ctx.set_line_width(2); ctx.stroke()
    ctx.rectangle(0, y, W, 6); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()

def mat_ceiling(ctx, h=150, col='#b8863a'):
    ctx.move_to(0, h); ctx.curve_to(500, 40, 1420, 40, W, h); ctx.line_to(W, 0); ctx.line_to(0, 0); ctx.close_path()
    ctx.set_source(lin(ctx, 0, 0, 0, h, [(0, dk(col, 0.45)), (1, col)])); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    for k in range(60):
        ctx.move_to(k*40 - 300, 0); ctx.line_to(k*40, h + 40); ctx.set_source_rgba(0.25, 0.14, 0.04, 0.25); ctx.set_line_width(2); ctx.stroke()
    ctx.restore()
    ctx.move_to(0, h); ctx.curve_to(500, 40, 1420, 40, W, h); ctx.set_source_rgba(*hexc('#3a220e')); ctx.set_line_width(12); ctx.stroke()

def window_view(ctx, x, y, w_, h_, lamp=True):
    ctx.save(); rrect(ctx, x, y, w_, h_, 16); ctx.clip()
    ctx.set_source(lin(ctx, 0, y, 0, y + h_, [(0, '#0a1030'), (1, '#2a2a5a')])); ctx.paint()
    stars(ctx, 30, 9, y + h_*0.5)
    moon(ctx, x + w_*0.75, y + h_*0.22, 26)
    ctx.translate(0, 0)
    far_bank_y = y + h_*0.58
    ctx.move_to(x, far_bank_y)
    for k in range(10): ctx.line_to(x + k*w_/9, far_bank_y - (k % 3)*8)
    ctx.line_to(x + w_, far_bank_y + 20); ctx.line_to(x, far_bank_y + 20); ctx.close_path(); ctx.set_source_rgba(*hexc('#0a1020')); ctx.fill()
    for k in range(4): palm(ctx, x + 40 + k*w_/4, far_bank_y + 4, 0.28, '#0a1020', 0.05*(k - 2))
    ctx.rectangle(x, far_bank_y + 18, w_, h_); ctx.set_source(lin(ctx, 0, far_bank_y, 0, y + h_, [(0, '#1a2a5a'), (1, '#0a1030')])); ctx.fill()
    for k in range(10): ctx.rectangle(x + w_*0.75 - 30 + (k % 3)*10, far_bank_y + 24 + k*12, 60 - k*2, 3); ctx.set_source_rgba(1, 0.95, 0.8, 0.35); ctx.fill()
    ctx.restore()
    # frame + open shutters
    ctx.set_source_rgba(*hexc('#3a220e')); ctx.set_line_width(18); rrect(ctx, x, y, w_, h_, 16); ctx.stroke()
    for sgn, sx in ((-1, x - 10), (1, x + w_ + 10)):
        ctx.move_to(sx, y); ctx.line_to(sx + sgn*110, y + 30); ctx.line_to(sx + sgn*110, y + h_ - 30); ctx.line_to(sx, y + h_); ctx.close_path()
        ctx.set_source(lin(ctx, sx, 0, sx + sgn*110, 0, [(0, '#5a3418'), (1, '#3a200c')])); ctx.fill()
        for k in range(8): ctx.move_to(sx + sgn*10, y + 40 + k*(h_ - 80)/7); ctx.line_to(sx + sgn*100, y + 60 + k*(h_ - 120)/7); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.set_line_width(4); ctx.stroke()

def cabin(lit=True):
    def d(ctx):
        plank_wall(ctx, 0, 0, W, FLOOR, '#9a6234')
        mat_ceiling(ctx)
        window_view(ctx, *CWIN)
        # secret panel (closed, flush with the wall: slightly lighter plank square, tiny hinge)
        px, py, pw, ph = PANEL
        ctx.rectangle(px, py, pw, ph); ctx.set_source(lin(ctx, 0, py, 0, py + ph, [(0, '#efe8d8'), (1, '#d8ceb8')])); ctx.fill()
        ctx.set_source_rgba(0.3, 0.2, 0.1, 0.6); ctx.set_line_width(4); ctx.rectangle(px, py, pw, ph); ctx.stroke()
        for k in range(1, 4): ctx.rectangle(px + 10, py + k*ph/4, pw - 20, 3); ctx.set_source_rgba(0.6, 0.5, 0.35, 0.35); ctx.fill()
        # framed picture of a snake boat next to the panel
        rrect(ctx, 1000, 330, 200, 140, 6); ctx.set_source_rgba(*hexc('#3a220e')); ctx.fill()
        ctx.rectangle(1014, 344, 172, 112); ctx.set_source(lin(ctx, 0, 344, 0, 456, [(0, '#f6c27a'), (1, '#4a8ab8')])); ctx.fill()
        ctx.move_to(1020, 420); ctx.curve_to(1080, 430, 1140, 430, 1180, 395); ctx.line_to(1170, 425); ctx.curve_to(1120, 440, 1060, 440, 1020, 425); ctx.close_path(); ctx.set_source_rgba(0.15, 0.08, 0.03, 1); ctx.fill()
        # wall lamp
        ctx.rectangle(580, 250, 12, 40); ctx.set_source_rgba(*hexc('#2a180a')); ctx.fill()
        if lit: glow(ctx, 586, 300, 380, (1, 0.8, 0.45), 0.5)
        rrect(ctx, 566, 286, 40, 50, 14); ctx.set_source(lin(ctx, 0, 286, 0, 336, [(0, '#fff2c0'), (1, '#ffb040')]) if lit else lin(ctx, 0, 0, 0, 1, [(0, '#4a3a2a'), (1, '#3a2a1a')])); ctx.fill()
        # bed (left)
        ctx.rectangle(40, 760, 560, 60); ctx.set_source(lin(ctx, 0, 760, 0, 820, [(0, '#5a3418'), (1, '#2a180a')])); ctx.fill()
        rrect(ctx, 50, 690, 540, 90, 20); ctx.set_source(lin(ctx, 0, 690, 0, 780, [(0, '#ffffff'), (1, '#cfd4e0')])); ctx.fill()
        rrect(ctx, 70, 660, 170, 60, 26); ctx.set_source(lin(ctx, 0, 660, 0, 720, [(0, '#ffffff'), (1, '#d8dce8')])); ctx.fill_preserve(); outline(ctx, 2, 0.25)
        ctx.rectangle(300, 700, 280, 70); ctx.set_source_rgba(*hexc('#c83a2a', 0.85)); ctx.fill()
        for k in range(6): ctx.rectangle(300 + k*48, 700, 18, 70); ctx.set_source_rgba(*hexc('#e8b83a', 0.5)); ctx.fill()
        for lx in (50, 590): ctx.rectangle(lx - 8, 600, 16, 400); ctx.set_source_rgba(*hexc('#3a220e')); ctx.fill()
        ctx.rectangle(30, 820, 20, 180); ctx.rectangle(590, 820, 20, 180); ctx.set_source_rgba(*hexc('#2a180a')); ctx.fill()
        # mosquito net knot
        ctx.move_to(320, 160); ctx.curve_to(250, 400, 200, 520, 120, 600); ctx.curve_to(260, 560, 380, 560, 520, 600); ctx.curve_to(440, 520, 390, 400, 320, 160)
        ctx.set_source_rgba(1, 1, 1, 0.18); ctx.fill()
        # table (centre-right)
        tx, ty, tw = TABLE
        ctx.rectangle(tx, ty, tw, 26); ctx.set_source(lin(ctx, 0, ty, 0, ty + 26, [(0, '#8a5a30'), (1, '#4a2a10')])); ctx.fill()
        for lx in (tx + 20, tx + tw - 40): ctx.rectangle(lx, ty + 26, 20, FLOOR - ty - 26); ctx.set_source_rgba(*hexc('#3a200c')); ctx.fill()
        # almirah far right
        rrect(ctx, 1560, 640, 300, 360, 8); ctx.set_source(lin(ctx, 1560, 0, 1860, 0, [(0, '#6a4020'), (1, '#3a220e')])); ctx.fill()
        ctx.rectangle(1708, 660, 4, 320); ctx.set_source_rgba(0, 0, 0, 0.4); ctx.fill()
        for hx in (1690, 1730): ctx.arc(hx, 820, 7, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d8a83a')); ctx.fill()
        wood_floor(ctx, FLOOR)
        if lit:
            ctx.rectangle(0, 0, W, H); ctx.set_source(rad(700, 450, 300, 1300, [(0, (1, 0.85, 0.6, 0.06)), (1, (0, 0, 0, 0.45))])); ctx.fill()
    return d

def cabin_dark():
    def d(ctx):
        cabin(False)(ctx)
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.02, 0.03, 0.12, 0.72); ctx.fill()
        # moonlight beam from the window
        x, y, w_, h_ = CWIN
        ctx.move_to(x, y + 20); ctx.line_to(x + w_, y + 20); ctx.line_to(x + w_ - 300, FLOOR + 80); ctx.line_to(x - 600, FLOOR + 80); ctx.close_path()
        ctx.set_source(lin(ctx, 0, y, 0, FLOOR, [(0, (0.6, 0.7, 1, 0.16)), (1, (0.6, 0.7, 1, 0.03))])); ctx.fill()
        ctx.save(); rrect(ctx, x, y, w_, h_, 16); ctx.clip(); window_view(ctx, *CWIN); ctx.restore()
    return d

def deck():
    def d(ctx):
        # view through the open sides
        ctx.set_source(lin(ctx, 0, 0, 0, 640, [(0, '#060a20'), (1, '#2a2456')])); ctx.paint()
        stars(ctx, 80, 4, 420); moon(ctx, 420, 210, 40)
        far_bank(ctx, 600, seed=7, palms=12, s=0.5)
        water(ctx, 620, FLOOR, moon_x=420, seed=3)
        # far jetty with lamp (where the fishing spot is)
        jetty_far(ctx, 1260, 1700, FAR_JETTY[1] + 40, 0.75)
        ctx.move_to(1640, 640); ctx.curve_to(1700, 600, 1800, 600, 1920, 630); ctx.line_to(1920, 660); ctx.line_to(1640, 660); ctx.close_path(); ctx.set_source_rgba(*hexc('#0c1408')); ctx.fill()
        palm(ctx, 1800, 640, 0.6, '#0a1008', 0.05)
        # railing
        ctx.rectangle(0, 860, W, 10); ctx.set_source_rgba(*hexc('#4a2a10')); ctx.fill()
        for k in range(40): ctx.rectangle(k*50 + 10, 870, 8, 130); ctx.set_source_rgba(*hexc('#3a200c')); ctx.fill()
        ctx.rectangle(0, 930, W, 8); ctx.set_source_rgba(*hexc('#4a2a10')); ctx.fill()
        # posts
        for px in (60, 640, 1240, 1860):
            ctx.rectangle(px - 16, 150, 32, FLOOR - 150); ctx.set_source(lin(ctx, px - 16, 0, px + 16, 0, [(0, '#7a4a22'), (1, '#3a200c')])); ctx.fill()
        # roof underside
        ctx.move_to(0, 200); ctx.curve_to(600, 90, 1320, 90, W, 200); ctx.line_to(W, 0); ctx.line_to(0, 0); ctx.close_path()
        ctx.set_source(lin(ctx, 0, 0, 0, 200, [(0, '#3a240c'), (1, '#9a6a2a')])); ctx.fill_preserve()
        ctx.save(); ctx.clip()
        for k in range(60): ctx.move_to(k*40 - 300, 0); ctx.line_to(k*40, 240); ctx.set_source_rgba(0.2, 0.1, 0.02, 0.3); ctx.set_line_width(2); ctx.stroke()
        ctx.restore()
        for k in range(6): lantern(ctx, 200 + k*310, 210, 1.3)
        # dining table (left) with plates
        ctx.rectangle(120, 830, 560, 24); ctx.set_source(lin(ctx, 0, 830, 0, 854, [(0, '#9a6a3a'), (1, '#5a3418')])); ctx.fill()
        for lx in (140, 640): ctx.rectangle(lx, 854, 22, 146); ctx.set_source_rgba(*hexc('#3a200c')); ctx.fill()
        for k in range(4):
            ellipse(ctx, 200 + k*130, 826, 50, 12); ctx.set_source_rgba(*hexc('#2a8a3a')); ctx.fill()
            ellipse(ctx, 200 + k*130, 822, 22, 7); ctx.set_source_rgba(0.95, 0.95, 0.9, 1); ctx.fill()
        # frying counter (right of centre)
        rrect(ctx, 1080, 800, 300, 200, 10); ctx.set_source(lin(ctx, 0, 800, 0, 1000, [(0, '#c8c4bc'), (1, '#7a7670')])); ctx.fill()
        ctx.rectangle(1110, 770, 240, 30); ctx.set_source_rgba(*hexc('#2a2a30')); ctx.fill()
        glow(ctx, 1230, 760, 160, (1, 0.5, 0.15), 0.35)
        ellipse(ctx, 1230, 766, 110, 22); ctx.set_source(lin(ctx, 0, 744, 0, 790, [(0, '#3a3a40'), (1, '#101014')])); ctx.fill()
        ellipse(ctx, 1230, 762, 92, 14); ctx.set_source_rgba(*hexc('#c88a2a')); ctx.fill()
        for k in range(3): ellipse(ctx, 1190 + k*40, 760, 22, 8); ctx.set_source_rgba(*hexc('#e8a83a')); ctx.fill()
        # plate of fritters
        ellipse(ctx, 1420, 796, 60, 14); ctx.set_source_rgba(0.9, 0.9, 0.92, 1); ctx.fill()
        for k in range(4): ellipse(ctx, 1392 + k*18, 786 - (k % 2)*6, 26, 9); ctx.set_source_rgba(*hexc('#d8902a')); ctx.fill()
        wood_floor(ctx, FLOOR, '#7a4a22')
        ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 560, 400, 1250, [(0, (1, 0.8, 0.5, 0.05)), (1, (0, 0, 0, 0.4))])); ctx.fill()
    return d

def kitchen():
    def d(ctx):
        plank_wall(ctx, 0, 0, W, FLOOR, '#8a5a32')
        mat_ceiling(ctx, 120)
        # steel shelves with vessels
        for sy in (300, 470):
            ctx.rectangle(160, sy, 700, 14); ctx.set_source_rgba(*hexc('#4a2a10')); ctx.fill()
            for k in range(6):
                vx = 200 + k*110; r = 34 + (k % 3)*8
                ellipse(ctx, vx, sy - r*0.6, r, r*0.6); ctx.set_source(lin(ctx, vx - r, 0, vx + r, 0, [(0, '#7a7e88'), (0.4, '#f2f4f8'), (1, '#8a8e98')])); ctx.fill()
        # porthole window
        ctx.arc(1460, 330, 120, 0, 2*math.pi); ctx.set_source(lin(ctx, 0, 210, 0, 450, [(0, '#0a1030'), (1, '#2a2a5a')])); ctx.fill()
        moon(ctx, 1500, 290, 22)
        ctx.arc(1460, 330, 120, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#c8a050')); ctx.set_line_width(16); ctx.stroke()
        # counter
        ctx.rectangle(0, 720, W, 40); ctx.set_source(lin(ctx, 0, 720, 0, 760, [(0, '#d8d0c0'), (1, '#9a9488')])); ctx.fill()
        ctx.rectangle(0, 760, W, FLOOR - 760); ctx.set_source(lin(ctx, 0, 760, 0, FLOOR, [(0, '#6a4020'), (1, '#3a200c')])); ctx.fill()
        for k in range(7): ctx.rectangle(k*280 + 20, 780, 240, 200); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
        # stove with curry pot (left)
        ctx.rectangle(260, 690, 300, 30); ctx.set_source_rgba(*hexc('#1a1a20')); ctx.fill()
        glow(ctx, 410, 690, 140, (0.4, 0.6, 1), 0.3)
        ctx.move_to(300, 690); ctx.curve_to(300, 560, 520, 560, 520, 690); ctx.close_path(); ctx.set_source(lin(ctx, 300, 0, 520, 0, [(0, '#3a2a20'), (1, '#120c08')])); ctx.fill()
        ellipse(ctx, 410, 596, 100, 20); ctx.set_source_rgba(*hexc('#c8401a')); ctx.fill()
        for k in range(3): ctx.move_to(370 + k*40, 570); ctx.curve_to(360 + k*40, 520, 390 + k*40, 500, 375 + k*40, 450); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.set_line_width(6); ctx.stroke()
        # cutting board + turmeric bowl
        rrect(ctx, 820, 690, 440, 36, 8); ctx.set_source_rgba(*hexc('#b8844a')); ctx.fill()
        ellipse(ctx, 1360, 700, 70, 22); ctx.set_source(lin(ctx, 0, 680, 0, 720, [(0, '#e8e8ec'), (1, '#9a9aa2')])); ctx.fill()
        ellipse(ctx, 1360, 694, 56, 13); ctx.set_source_rgba(*hexc('#f2b80a')); ctx.fill()
        wood_floor(ctx, FLOOR, '#5a3418')
        ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 500, 400, 1250, [(0, (1, 0.85, 0.6, 0.05)), (1, (0, 0, 0, 0.42))])); ctx.fill()
    return d

def jetty_close():
    def d(ctx):
        ctx.set_source(lin(ctx, 0, 0, 0, 600, [(0, '#050818'), (1, '#2a2456')])); ctx.paint()
        stars(ctx, 90, 12, 420); moon(ctx, 300, 170, 46)
        far_bank(ctx, 520, seed=9, palms=10, s=0.5)
        water(ctx, 540, H, moon_x=300, seed=5)
        # stern of the houseboat on the right (big)
        ctx.save(); ctx.push_group(); houseboat(ctx, 2150, 900, 1.25, True, back_door=True); ctx.pop_group_to_source(); ctx.paint(); ctx.restore()
        # jetty deck in perspective
        ctx.move_to(-100, H); ctx.line_to(260, 860); ctx.line_to(1300, 860); ctx.line_to(1500, H); ctx.close_path()
        ctx.set_source(lin(ctx, 0, 860, 0, H, [(0, '#7a5a38'), (1, '#3a2612')])); ctx.fill()
        for k in range(12):
            y = 860 + (H - 860)*(k/12)**1.3
            ctx.move_to(0, y); ctx.line_to(W, y); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.set_line_width(2); ctx.stroke()
        ctx.rectangle(1300, 860, W, 4); ctx.set_source_rgba(0, 0, 0, 0)
        ctx.save(); ctx.move_to(1300, 860); ctx.line_to(1500, H); ctx.line_to(W, H); ctx.line_to(W, 860); ctx.close_path(); ctx.clip()
        water(ctx, 860, H, top='#10183a', bot='#050816', seed=2); ctx.restore()
        # posts + lamp
        for px in (280, 1280):
            ctx.rectangle(px - 14, 760, 28, 110); ctx.set_source_rgba(*hexc('#2a1a0e')); ctx.fill()
        ctx.rectangle(470, 330, 14, 540); ctx.set_source_rgba(*hexc('#1a1a20')); ctx.fill()
        ctx.arc(477, 322, 20, 0, 2*math.pi); ctx.set_source_rgba(1, 0.85, 0.5, 1); ctx.fill(); glow(ctx, 477, 322, 480, (1, 0.75, 0.35), 0.45)
        ctx.move_to(460, 330); ctx.line_to(494, 330); ctx.line_to(820, H); ctx.line_to(140, H); ctx.close_path()
        ctx.set_source(lin(ctx, 0, 330, 0, H, [(0, (1, 0.8, 0.4, 0.14)), (1, (1, 0.8, 0.4, 0.03))])); ctx.fill()
        ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 540, 450, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0, 0.05, 0.45))])); ctx.fill()
    return d

bgs.BUILDERS.update({'hb_ext': ext, 'hb_cabin': lambda: cabin(True), 'hb_cabin_dark': cabin_dark, 'hb_deck': deck,
                     'hb_kitchen': kitchen, 'hb_jetty': jetty_close})

if __name__ == '__main__':
    for n in ('hb_ext', 'hb_cabin', 'hb_cabin_dark', 'hb_deck', 'hb_kitchen', 'hb_jetty'):
        s = bgs.get(n); small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 960, 540); c = cairo.Context(small); c.scale(0.25, 0.25); c.set_source_surface(s); c.paint()
        small.write_to_png(f'/home/claude/det4/bg_{n}.png')
