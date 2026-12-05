"""Detective Arjun ep 5 backgrounds: Munnar tea estate (Silver Hill) - exterior day / night / night with the workers' lines dark,
estate office interior (steel safe, wall mirror, desk, empty clock nail), gate cabin, workers' line house outside + inside (TV),
Munnar town medical shop at night, tea weighing shed (morning). Registered into bgs.BUILDERS (2x cached)."""
import math, random, cairo, sys
sys.path.append('/home/claude/det'); sys.path.append('/home/claude/pz')
from chars import hexc, mix, lt, dk, shade, vshade, ellipse, rrect, outline
import bgs
from bgs import lin, rad, glow, palm, W, H
from wd import text

FLOOR = 1000                 # interior floor line
EXT_FLOOR = 905              # exterior yard line in front of the office (people s ~ 0.42)
DOOR = (640, 560, 150, 300)  # office door (x, y, w, h) on the exterior
KENNEL_X = 880               # dog spot on the exterior (right of the door)
SAFE = (1330, 420, 300, 560) # steel safe in the office (x, y, w, h)
MIRROR = (250, 250, 300, 420)
DESK = (760, 1180, 760)      # desk x0, x1, top y
CLK = (1480, 190)            # empty clock nail
TV = (760, 560, 300, 230)    # TV in the line house (x, y, w, h)
LINES_Y = 430                # workers' lines on the far hill

# ------------------------------------------------------------------ pieces
def tea_hill(ctx, y, amp, col, seed, rows=True, light=0.12, x_off=0):
    rnd = random.Random(seed)
    pts = [(x, y - amp*(0.5 + 0.5*math.sin(x/260 + seed)) - rnd.uniform(0, amp*0.15)) for x in range(-40, W + 80, 40)]
    ctx.move_to(pts[0][0], pts[0][1])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.line_to(W + 40, H); ctx.line_to(-40, H); ctx.close_path()
    ctx.set_source(lin(ctx, 0, y - amp, 0, y + 300, [(0, lt(col, light)), (1, dk(col, 0.35))])); ctx.fill_preserve()
    if rows:
        ctx.save(); ctx.clip()
        for k in range(26):
            yy = y - amp + k*22
            ctx.move_to(-40, yy + 30)
            for x in range(-40, W + 80, 60): ctx.line_to(x, yy + 18*math.sin(x/170 + k*0.7 + seed) + 30)
            ctx.set_source_rgba(*hexc(dk(col, 0.35), 0.55)); ctx.set_line_width(7); ctx.stroke()
            ctx.move_to(-40, yy + 24)
            for x in range(-40, W + 80, 60): ctx.line_to(x, yy + 18*math.sin(x/170 + k*0.7 + seed) + 24)
            ctx.set_source_rgba(*hexc(lt(col, 0.25), 0.35)); ctx.set_line_width(3); ctx.stroke()
        ctx.restore()

def silver_oak(ctx, x, y, s, col):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-6, 0); ctx.line_to(-3, -260); ctx.line_to(3, -260); ctx.line_to(6, 0); ctx.close_path(); ctx.set_source_rgba(*hexc(dk(col, 0.2))); ctx.fill()
    for k in range(7):
        yy = -110 - k*24; w_ = 34 - k*3
        ellipse(ctx, (k % 2)*10 - 5, yy, w_, 16); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ctx.restore()

def mist(ctx, y, a=0.35, seed=1):
    rnd = random.Random(seed)
    for k in range(9):
        x = rnd.uniform(-200, W); w_ = rnd.uniform(400, 800)
        ctx.save(); ctx.translate(x + w_/2, y + rnd.uniform(-30, 30)); ctx.scale(w_/2, 40)
        ctx.arc(0, 0, 1, 0, 2*math.pi); ctx.restore()
        ctx.set_source(rad(x + w_/2, y, 10, w_/2, [(0, (1, 1, 1, a)), (1, (1, 1, 1, 0))])); ctx.fill()

def line_houses(ctx, x0, y, n, s, lit, night=True):
    """row of workers' line houses (long low block, one door + one window each)"""
    ctx.save(); ctx.translate(x0, y); ctx.scale(s, s)
    w_ = n*110
    ctx.rectangle(0, -80, w_, 80); ctx.set_source(lin(ctx, 0, -80, 0, 0, [(0, '#d8cfb8' if not night else '#6a6478'), (1, '#a89e88' if not night else '#3a3648')])); ctx.fill()
    ctx.move_to(-14, -78); ctx.line_to(w_ + 14, -78); ctx.line_to(w_ - 10, -126); ctx.line_to(10, -126); ctx.close_path()
    ctx.set_source_rgba(*hexc('#8a3a2a' if not night else '#4a2a2a')); ctx.fill()
    for k in range(n):
        dx = k*110
        ctx.rectangle(dx + 16, -60, 26, 60); ctx.set_source_rgba(*hexc('#3a5a8a' if not night else '#1a2238')); ctx.fill()
        on = lit and (k*7 % 5 != 3)
        ctx.rectangle(dx + 60, -58, 34, 26); ctx.set_source_rgba(*((1, 0.82, 0.45, 1) if on else ((0.6, 0.75, 0.85, 1) if not night else (0.08, 0.08, 0.12, 1)))); ctx.fill()
        if on and night: glow(ctx, dx + 77, -45, 60, (1, 0.8, 0.4), 0.35)
        ctx.move_to(dx + 80, -126); ctx.line_to(dx + 80, -160); ctx.move_to(dx + 66, -150); ctx.line_to(dx + 94, -150)
        ctx.set_source_rgba(0.2, 0.2, 0.22, 1); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()

def office_bldg(ctx, night=True):
    """colonial estate office: white walls, red tiled roof, verandah with posts, door at DOOR"""
    x0, x1, base = 260, 1200, EXT_FLOOR - 20
    wall = '#efe8da' if not night else '#8a8496'
    ctx.rectangle(x0, 470, x1 - x0, base - 470); ctx.set_source(lin(ctx, 0, 470, 0, base, [(0, lt(wall, 0.05)), (1, dk(wall, 0.2))])); ctx.fill()
    # plinth
    ctx.rectangle(x0 - 30, base - 30, x1 - x0 + 60, 40); ctx.set_source_rgba(*hexc('#7a7068' if not night else '#3a3640')); ctx.fill()
    # roof
    rt = '#b8442c' if not night else '#5a2a26'
    ctx.move_to(x0 - 90, 500); ctx.line_to(x1 + 90, 500); ctx.line_to(x1 - 120, 330); ctx.line_to(x0 + 120, 330); ctx.close_path()
    ctx.set_source(lin(ctx, 0, 330, 0, 500, [(0, lt(rt, 0.12)), (1, dk(rt, 0.3))])); ctx.fill()
    for k in range(1, 9):
        yy = 330 + k*19; f = (yy - 330)/170
        ctx.move_to(x0 + 120 - 210*f, yy); ctx.line_to(x1 - 120 + 210*f, yy); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(x0 - 90, 498, x1 - x0 + 180, 14); ctx.set_source_rgba(*hexc(dk(rt, 0.4))); ctx.fill()
    # chimney
    ctx.rectangle(x1 - 260, 270, 50, 90); ctx.set_source_rgba(*hexc('#8a5a4a' if not night else '#3a2a2a')); ctx.fill()
    # verandah posts
    for px in (x0 + 20, x0 + 260, 860, x1 - 20):
        ctx.rectangle(px - 12, 512, 24, base - 512 - 30); ctx.set_source(lin(ctx, px - 12, 0, px + 12, 0, [(0, dk(wall, 0.1)), (0.5, lt(wall, 0.2)), (1, dk(wall, 0.25))])); ctx.fill()
    # windows
    for wx in (330, 960):
        rrect(ctx, wx, 600, 150, 170, 6); ctx.set_source_rgba(*hexc('#2a2a3a')); ctx.fill()
        if night:
            ctx.rectangle(wx + 8, 608, 134, 154); ctx.set_source(lin(ctx, 0, 608, 0, 762, [(0, '#ffe29a'), (1, '#f0a84a')])); ctx.fill()
            glow(ctx, wx + 75, 690, 220, (1, 0.8, 0.4), 0.3)
        else:
            ctx.rectangle(wx + 8, 608, 134, 154); ctx.set_source(lin(ctx, 0, 608, 0, 762, [(0, '#bcd8ea'), (1, '#7a9ab0')])); ctx.fill()
        ctx.rectangle(wx + 72, 600, 6, 170); ctx.rectangle(wx, 682, 150, 6); ctx.set_source_rgba(*hexc('#f4f0e6' if not night else '#6a6478')); ctx.fill()
    # door frame (door itself drawn dynamically)
    dx, dy, dw, dh = DOOR
    ctx.rectangle(dx - 14, dy - 14, dw + 28, dh + 14); ctx.set_source_rgba(*hexc('#5a3a22' if not night else '#2a1a10')); ctx.fill()
    ctx.rectangle(dx, dy, dw, dh); ctx.set_source(lin(ctx, 0, dy, 0, dy + dh, [(0, '#7a4a26' if not night else '#3a2414'), (1, '#4a2a14' if not night else '#1e1208')])); ctx.fill()
    for k in range(2):
        rrect(ctx, dx + 14 + k*66, dy + 20, 54, 110, 4); rrect(ctx, dx + 14 + k*66, dy + 150, 54, 130, 4); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
    # sign board
    rrect(ctx, 560, 520, 400, 56, 8); ctx.set_source_rgba(*hexc('#1e3a2a' if not night else '#12201a')); ctx.fill()
    text(ctx, 'SILVER HILL ESTATE OFFICE', 760, 558, 26, '#f2e6b0' if not night else '#c8bc8a')
    # verandah lamp
    if night:
        ctx.arc(520, 545, 14, 0, 2*math.pi); ctx.set_source_rgba(1, 0.9, 0.6, 1); ctx.fill(); glow(ctx, 520, 550, 360, (1, 0.85, 0.5), 0.45)
    # kennel
    kx = KENNEL_X + 90
    ctx.move_to(kx - 70, base); ctx.line_to(kx - 70, base - 90); ctx.line_to(kx, base - 140); ctx.line_to(kx + 70, base - 90); ctx.line_to(kx + 70, base); ctx.close_path()
    ctx.set_source(lin(ctx, 0, base - 140, 0, base, [(0, '#9a6a3a' if not night else '#4a3422'), (1, '#5a3a1e' if not night else '#2a1a10')])); ctx.fill()
    ctx.move_to(kx - 30, base); ctx.line_to(kx - 30, base - 50); ctx.curve_to(kx - 30, base - 80, kx + 30, base - 80, kx + 30, base - 50); ctx.line_to(kx + 30, base); ctx.close_path()
    ctx.set_source_rgba(0.05, 0.03, 0.02, 1); ctx.fill()
    text(ctx, 'TIGER', kx, base - 98, 20, '#f2e6b0' if not night else '#a89a70')

def gate_far(ctx, night=True):
    gx, gy = 1640, 830
    ctx.rectangle(gx - 70, gy - 110, 140, 110); ctx.set_source_rgba(*hexc('#c8c0b0' if not night else '#4a4656')); ctx.fill()
    ctx.move_to(gx - 90, gy - 108); ctx.line_to(gx + 90, gy - 108); ctx.line_to(gx, gy - 160); ctx.close_path(); ctx.set_source_rgba(*hexc('#8a3a2a' if not night else '#3a2222')); ctx.fill()
    ctx.rectangle(gx - 40, gy - 80, 50, 40); ctx.set_source_rgba(*((1, 0.85, 0.5, 1) if night else (0.6, 0.75, 0.85, 1))); ctx.fill()
    if night: glow(ctx, gx - 15, gy - 60, 120, (1, 0.8, 0.4), 0.4)
    for k in range(6):
        ctx.rectangle(gx + 80 + k*36, gy - 52, 36, 12); ctx.set_source_rgba(*hexc('#e8283a' if k % 2 == 0 else '#f4f4f4', 0.95 if not night else 0.6)); ctx.fill()
    text(ctx, 'GATE', gx, gy - 118, 22, '#ffffff' if not night else '#c8c0a0')

def road(ctx, night=True):
    col = '#8a7a66' if not night else '#2a2630'
    ctx.move_to(1150, EXT_FLOOR - 10); ctx.curve_to(1350, 880, 1500, 840, 1640, 830); ctx.line_to(1660, 840); ctx.curve_to(1520, 870, 1400, 930, 1320, H); ctx.line_to(1000, H); ctx.close_path()
    ctx.set_source_rgba(*hexc(col)); ctx.fill()

def est(mode):
    """mode: 'day' | 'night' | 'dark' (workers' lines lost power)"""
    night = mode != 'day'
    def d(ctx):
        if night:
            ctx.set_source(lin(ctx, 0, 0, 0, 600, [(0, '#060a1e'), (0.6, '#1c2048'), (1, '#3a3060')])); ctx.paint()
            rnd = random.Random(4)
            for k in range(90):
                ctx.arc(rnd.uniform(0, W), rnd.uniform(0, 300), rnd.uniform(0.6, 1.8), 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, rnd.uniform(0.2, 0.7)); ctx.fill()
            glow(ctx, 1500, 140, 300, (0.75, 0.8, 1), 0.3)
            ctx.arc(1500, 140, 44, 0, 2*math.pi); ctx.set_source_rgba(0.96, 0.95, 0.88, 0.9); ctx.fill()
            hills = [('#1a2a3a', 380, 90, 11), ('#14302a', 520, 110, 12), ('#103024', 690, 120, 13)]
        else:
            ctx.set_source(lin(ctx, 0, 0, 0, 600, [(0, '#7ab4e0'), (0.7, '#c8e2f0'), (1, '#eef4f0')])); ctx.paint()
            glow(ctx, 380, 140, 360, (1, 0.98, 0.85), 0.6)
            for (cx, cy, s) in ((600, 160, 1.2), (1300, 110, 1.5), (1700, 220, 1.0)):
                for (dx, dy, r) in ((0, 0, 50), (60, -20, 60), (120, 0, 50)):
                    ctx.arc(cx + dx*s, cy + dy*s, r*s, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
            hills = [('#7aa0a8', 380, 90, 11), ('#4a8a5a', 520, 110, 12), ('#3a7a3a', 690, 120, 13)]
        for (col, y, amp, sd) in hills[:1]: tea_hill(ctx, y, amp, col, sd, rows=False)
        mist(ctx, 400, 0.25 if night else 0.45, 2)
        tea_hill(ctx, hills[1][1], hills[1][2], hills[1][0], hills[1][3])
        line_houses(ctx, 1220, LINES_Y + 60, 6, 0.85, lit=(mode == 'night'), night=night)
        line_houses(ctx, 1290, LINES_Y + 150, 5, 0.85, lit=(mode == 'night'), night=night)
        for k in range(9): silver_oak(ctx, 60 + k*230, 560 + (k % 3)*20, 0.9, '#0c1a14' if night else '#2a5a3a')
        mist(ctx, 560, 0.2 if night else 0.35, 5)
        tea_hill(ctx, hills[2][1], hills[2][2], hills[2][0], hills[2][3])
        ctx.rectangle(0, 830, W, H - 830); ctx.set_source(lin(ctx, 0, 830, 0, H, [(0, '#3a3228' if night else '#a08a66'), (1, '#1a160e' if night else '#6a5a40')])); ctx.fill()
        road(ctx, night)
        gate_far(ctx, night)
        office_bldg(ctx, night)
        # potted plants + gravel
        rnd = random.Random(8)
        for k in range(160):
            ctx.arc(rnd.uniform(0, W), rnd.uniform(EXT_FLOOR + 10, H), rnd.uniform(1, 3), 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.06 if night else 0.15); ctx.fill()
        for px in (200, 1240):
            rrect(ctx, px - 40, EXT_FLOOR - 60, 80, 70, 10); ctx.set_source_rgba(*hexc('#8a4a2a' if not night else '#3a2216')); ctx.fill()
            for k in range(7): ellipse(ctx, px - 40 + k*13, EXT_FLOOR - 75 - (k % 3)*12, 20, 30); ctx.set_source_rgba(*hexc('#2a6a3a' if not night else '#0e2418')); ctx.fill()
        if night:
            ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 560, 500, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0, 0.05, 0.5))])); ctx.fill()
    return d

def plank_wall(ctx, x0, y0, x1, y1, col, n=None):
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source(lin(ctx, 0, y0, 0, y1, [(0, lt(col, 0.05)), (1, dk(col, 0.25))])); ctx.fill()
    n = n or int((x1 - x0)/90)
    for k in range(n + 1):
        x = x0 + k*(x1 - x0)/n
        ctx.rectangle(x - 2, y0, 4, y1 - y0); ctx.set_source_rgba(0.12, 0.06, 0.02, 0.4); ctx.fill()
        ctx.rectangle(x + 3, y0, 3, y1 - y0); ctx.set_source_rgba(1, 0.85, 0.6, 0.07); ctx.fill()

def tea_tin(ctx, x, y, s, col, lab):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -30, -80, 60, 80, 6); ctx.set_source(lin(ctx, -30, 0, 30, 0, [(0, dk(col, 0.3)), (0.4, lt(col, 0.2)), (1, dk(col, 0.4))])); ctx.fill()
    ellipse(ctx, 0, -80, 30, 7); ctx.set_source_rgba(*hexc(lt(col, 0.3))); ctx.fill()
    rrect(ctx, -24, -56, 48, 26, 3); ctx.set_source_rgba(0.95, 0.92, 0.82, 1); ctx.fill()
    text(ctx, lab, 0, -37, 14, '#3a2a1a'); ctx.restore()

def office(lit=True):
    def d(ctx):
        plank_wall(ctx, 0, 0, W, FLOOR, '#8a6038')
        ctx.rectangle(0, 0, W, 90); ctx.set_source(lin(ctx, 0, 0, 0, 90, [(0, '#3a2414'), (1, '#5a3a20')])); ctx.fill()
        ctx.rectangle(0, 640, W, 14); ctx.set_source_rgba(*hexc('#4a2c16')); ctx.fill()   # dado rail
        # floor (red oxide)
        ctx.rectangle(0, FLOOR, W, H - FLOOR); ctx.set_source(lin(ctx, 0, FLOOR, 0, H, [(0, '#8a2e22'), (1, '#4a140e')])); ctx.fill()
        for k in range(-8, 24):
            ctx.move_to(W/2 + (k - 8)*70, FLOOR); ctx.line_to(W/2 + (k - 8)*200, H); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(2); ctx.stroke()
        ctx.rectangle(0, FLOOR, W, 8); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
        # mirror (frame + glass; reflection drawn dynamically)
        mx, my, mw, mh = MIRROR
        rrect(ctx, mx - 22, my - 22, mw + 44, mh + 44, 14); ctx.set_source(lin(ctx, 0, my, 0, my + mh, [(0, '#c8963a'), (1, '#7a5418')])); ctx.fill()
        ctx.rectangle(mx, my, mw, mh); ctx.set_source(lin(ctx, mx, my, mx + mw, my + mh, [(0, '#9ab0bc'), (0.5, '#6a8090'), (1, '#4a5a68')])); ctx.fill()
        # shelf with tea tins
        ctx.rectangle(620, 330, 520, 16); ctx.set_source_rgba(*hexc('#4a2c16')); ctx.fill()
        for i, (col, lab) in enumerate((('#2a6a4a', 'GREEN'), ('#a8342a', 'DUST'), ('#c8962a', 'GOLD'), ('#2a4a8a', 'BOP'), ('#6a3a8a', 'FOP'))):
            tea_tin(ctx, 680 + i*100, 330, 1.0, col, lab)
        # empty clock nail with a clean round patch
        cx, cy = CLK
        ctx.arc(cx, cy + 70, 72, 0, 2*math.pi); ctx.set_source_rgba(1, 0.92, 0.75, 0.13); ctx.fill()
        ctx.arc(cx, cy, 6, 0, 2*math.pi); ctx.set_source_rgba(0.2, 0.2, 0.22, 1); ctx.fill()
        # calendar
        rrect(ctx, 1180, 170, 110, 140, 4); ctx.set_source_rgba(0.95, 0.93, 0.86, 1); ctx.fill()
        ctx.rectangle(1180, 170, 110, 34); ctx.set_source_rgba(*hexc('#c8302c')); ctx.fill()
        text(ctx, 'DEC', 1235, 196, 22, '#ffffff')
        for r in range(4):
            for c in range(5): ctx.rectangle(1190 + c*20, 214 + r*22, 14, 14); ctx.set_source_rgba(0.5, 0.5, 0.5, 0.4); ctx.fill()
        # window with rain-dark night
        wx, wy, ww, wh = 1700, 200, 200, 380
        ctx.rectangle(wx - 14, wy - 14, ww + 28, wh + 28); ctx.set_source_rgba(*hexc('#4a2c16')); ctx.fill()
        ctx.rectangle(wx, wy, ww, wh); ctx.set_source(lin(ctx, 0, wy, 0, wy + wh, [(0, '#0a1024'), (1, '#1a2a3a')])); ctx.fill()
        tea_hill_mini = random.Random(3)
        for k in range(30):
            x = wx + tea_hill_mini.uniform(0, ww); y = wy + tea_hill_mini.uniform(0, wh)
            ctx.move_to(x, y); ctx.line_to(x + 4, y + 22); ctx.set_source_rgba(0.7, 0.8, 1, 0.35); ctx.set_line_width(2); ctx.stroke()
        ctx.rectangle(wx + ww/2 - 3, wy, 6, wh); ctx.rectangle(wx, wy + wh/2 - 3, ww, 6); ctx.set_source_rgba(*hexc('#4a2c16')); ctx.fill()
        # filing cabinet left
        rrect(ctx, 40, 700, 160, 300, 6); ctx.set_source(lin(ctx, 40, 0, 200, 0, [(0, '#5a6a5a'), (0.5, '#8a9a8a'), (1, '#4a5a4a')])); ctx.fill()
        for k in range(3): rrect(ctx, 60, 720 + k*92, 120, 80, 4); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill(); rrect(ctx, 100, 752 + k*92, 40, 10, 3); ctx.set_source_rgba(0.85, 0.85, 0.8, 1); ctx.fill()
        # desk
        x0, x1, ty = DESK
        ctx.rectangle(x0, ty, x1 - x0, 26); ctx.set_source(lin(ctx, 0, ty, 0, ty + 26, [(0, '#8a5a2a'), (1, '#4a2a12')])); ctx.fill()
        ctx.rectangle(x0 + 20, ty + 26, x1 - x0 - 40, FLOOR - ty - 26); ctx.set_source(lin(ctx, 0, ty, 0, FLOOR, [(0, '#6a4020'), (1, '#3a200c')])); ctx.fill()
        for k in range(3): rrect(ctx, x0 + 50 + k*130, ty + 50, 110, 60, 4); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
        # ledger + pen + phone on desk
        rrect(ctx, x0 + 40, ty - 18, 150, 20, 3); ctx.set_source_rgba(*hexc('#2a3a6a')); ctx.fill()
        rrect(ctx, x0 + 230, ty - 10, 90, 12, 3); ctx.set_source_rgba(*hexc('#1a1a1a')); ctx.fill()
        # generator bulb
        ctx.move_to(960, 0); ctx.line_to(960, 120); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.set_line_width(3); ctx.stroke()
        ctx.arc(960, 138, 20, 0, 2*math.pi); ctx.set_source_rgba(1, 0.92, 0.7, 1 if lit else 0.3); ctx.fill()
        if lit:
            glow(ctx, 960, 140, 900, (1, 0.85, 0.55), 0.35)
        ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 500, 400, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0, 0.03, 0.55 if lit else 0.8))])); ctx.fill()
        if not lit:
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.02, 0.03, 0.1, 0.55); ctx.fill()
    return d

def gate():
    def d(ctx):
        ctx.set_source(lin(ctx, 0, 0, 0, 700, [(0, '#060a1e'), (1, '#22264a')])); ctx.paint()
        tea_hill(ctx, 560, 120, '#12281e', 13)
        ctx.rectangle(0, FLOOR - 120, W, H); ctx.set_source(lin(ctx, 0, FLOOR - 120, 0, H, [(0, '#2a2630'), (1, '#121016')])); ctx.fill()
        # cabin (open-front view): back wall, roof, window
        ctx.rectangle(300, 220, 1100, FLOOR - 220); ctx.set_source(lin(ctx, 0, 220, 0, FLOOR, [(0, '#c8b89a'), (1, '#8a7a5e')])); ctx.fill()
        ctx.move_to(220, 240); ctx.line_to(1480, 240); ctx.line_to(1400, 150); ctx.line_to(300, 150); ctx.close_path(); ctx.set_source(lin(ctx, 0, 150, 0, 240, [(0, '#8a3a2a'), (1, '#4a1a12')])); ctx.fill()
        ctx.rectangle(300, FLOOR - 10, 1100, 20); ctx.set_source_rgba(0.25, 0.2, 0.15, 1); ctx.fill()
        rrect(ctx, 820, 330, 340, 240, 6); ctx.set_source_rgba(*hexc('#3a2a1a')); ctx.fill()
        ctx.rectangle(834, 344, 312, 212); ctx.set_source(lin(ctx, 0, 344, 0, 556, [(0, '#0a1430'), (1, '#16243a')])); ctx.fill()
        ctx.rectangle(988, 344, 6, 212); ctx.set_source_rgba(*hexc('#3a2a1a')); ctx.fill()
        # bulb
        ctx.arc(600, 280, 16, 0, 2*math.pi); ctx.set_source_rgba(1, 0.9, 0.6, 1); ctx.fill(); glow(ctx, 600, 290, 700, (1, 0.8, 0.45), 0.45)
        # register book, kettle, tea glasses on a small table
        ctx.rectangle(420, 760, 300, 18); ctx.set_source_rgba(*hexc('#5a3a1e')); ctx.fill()
        for lx in (440, 700): ctx.rectangle(lx, 778, 12, FLOOR - 778); ctx.set_source_rgba(*hexc('#3a220e')); ctx.fill()
        rrect(ctx, 450, 735, 120, 26, 3); ctx.set_source_rgba(*hexc('#8a1a1a')); ctx.fill(); text(ctx, 'REGISTER', 510, 754, 14, '#ffffff')
        ellipse(ctx, 640, 735, 34, 28); ctx.set_source(lin(ctx, 606, 0, 674, 0, [(0, '#7a7e88'), (0.5, '#d8dce4'), (1, '#6a6e78')])); ctx.fill()
        # bench
        ctx.rectangle(1050, 820, 300, 20); ctx.set_source_rgba(*hexc('#6a4a2a')); ctx.fill()
        # umbrella hanging + torch
        ctx.move_to(1340, 300); ctx.line_to(1340, 520); ctx.set_source_rgba(0.1, 0.1, 0.12, 1); ctx.set_line_width(6); ctx.stroke()
        ctx.move_to(1310, 330); ctx.curve_to(1300, 440, 1380, 440, 1370, 330); ctx.close_path(); ctx.set_source_rgba(0.1, 0.1, 0.14, 1); ctx.fill()
        # side post + gate barrier outside to the right
        ctx.rectangle(1400, 150, 30, FLOOR - 150); ctx.set_source_rgba(*hexc('#4a3a2a')); ctx.fill()
        for k in range(8):
            ctx.rectangle(1440 + k*60, 700, 60, 26); ctx.set_source_rgba(*hexc('#e8283a' if k % 2 == 0 else '#f0f0f0', 0.85)); ctx.fill()
        ctx.rectangle(0, 0, 300, H); ctx.set_source_rgba(0, 0, 0.04, 0.35); ctx.fill()
        rrect(ctx, 360, 260, 180, 60, 8); ctx.set_source_rgba(*hexc('#1e3a2a')); ctx.fill(); text(ctx, 'GATE', 450, 302, 34, '#f2e6b0')
        ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 540, 450, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0, 0.05, 0.5))])); ctx.fill()
    return d

def lines_out(lit=True):
    def d(ctx):
        ctx.set_source(lin(ctx, 0, 0, 0, 600, [(0, '#060a1e'), (1, '#262a50')])); ctx.paint()
        tea_hill(ctx, 520, 120, '#12281e', 17)
        mist(ctx, 520, 0.18, 9)
        ctx.rectangle(0, FLOOR - 60, W, H); ctx.set_source(lin(ctx, 0, FLOOR - 60, 0, H, [(0, '#3a3024'), (1, '#16120c')])); ctx.fill()
        line_houses(ctx, -180, FLOOR - 40, 3, 7.0, lit=lit, night=True)
        ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 540, 450, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0, 0.05, 0.5))])); ctx.fill()
    return d

def lines_in(lit=True):
    def d(ctx):
        ctx.rectangle(0, 0, W, FLOOR); ctx.set_source(lin(ctx, 0, 0, 0, FLOOR, [(0, '#5a7a8a'), (1, '#3a5260')])); ctx.fill()
        ctx.rectangle(0, FLOOR, W, H); ctx.set_source(lin(ctx, 0, FLOOR, 0, H, [(0, '#5a4a3a'), (1, '#2a2018')])); ctx.fill()
        # framed photos, calendar, shelf with steel vessels
        for i, x in enumerate((300, 460)):
            rrect(ctx, x, 180, 120, 150, 4); ctx.set_source_rgba(*hexc('#6a4020')); ctx.fill(); ctx.rectangle(x + 10, 190, 100, 130); ctx.set_source_rgba(*hexc('#c8b090' if i else '#a8c0b0')); ctx.fill()
        ctx.rectangle(1300, 300, 420, 14); ctx.set_source_rgba(*hexc('#5a3a1e')); ctx.fill()
        for k in range(5): ellipse(ctx, 1340 + k*85, 270, 34, 30); ctx.set_source(lin(ctx, 1300 + k*85, 0, 1380 + k*85, 0, [(0, '#8a8e98'), (0.5, '#e8eaf0'), (1, '#7a7e88')])); ctx.fill()
        # small TV table
        tx, ty, tw, th = TV
        ctx.rectangle(tx - 40, ty + th + 20, tw + 80, 20); ctx.set_source_rgba(*hexc('#6a4020')); ctx.fill()
        for lx in (tx - 20, tx + tw + 8): ctx.rectangle(lx, ty + th + 40, 14, FLOOR - ty - th - 40); ctx.set_source_rgba(*hexc('#4a2a12')); ctx.fill()
        # window (dark)
        ctx.rectangle(1400, 420, 260, 260); ctx.set_source_rgba(*hexc('#3a2a1a')); ctx.fill(); ctx.rectangle(1414, 434, 232, 232); ctx.set_source_rgba(*hexc('#0a1024')); ctx.fill()
        ctx.rectangle(1527, 434, 6, 232); ctx.set_source_rgba(*hexc('#3a2a1a')); ctx.fill()
        # tube light
        rrect(ctx, 820, 120, 280, 20, 8); ctx.set_source_rgba(0.95, 0.98, 1, 1 if lit else 0.25); ctx.fill()
        if lit: glow(ctx, 960, 140, 900, (0.85, 0.95, 1), 0.3)
        ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 500, 400, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0, 0.03, 0.55))])); ctx.fill()
    return d

def town():
    def d(ctx):
        ctx.set_source(lin(ctx, 0, 0, 0, 500, [(0, '#060a1e'), (1, '#1a1e40')])); ctx.paint()
        tea_hill(ctx, 360, 100, '#101e1a', 21, rows=False)
        ctx.rectangle(0, FLOOR - 40, W, H); ctx.set_source(lin(ctx, 0, FLOOR - 40, 0, H, [(0, '#1e1e26'), (1, '#0a0a10')])); ctx.fill()
        # buildings
        for (x0, x1, top, col) in ((0, 520, 260, '#4a4a5a'), (1420, W, 240, '#4a3a4a')):
            ctx.rectangle(x0, top, x1 - x0, FLOOR - 40 - top); ctx.set_source(lin(ctx, 0, top, 0, FLOOR, [(0, col), (1, dk(col, 0.4))])); ctx.fill()
            for k in range(int((x1 - x0)/120)):
                ctx.rectangle(x0 + 30 + k*120, top + 60, 60, 80); ctx.set_source_rgba(1, 0.8, 0.45, 0.8 if k % 2 else 0.2); ctx.fill()
        # medical shop
        x0, x1 = 560, 1380
        ctx.rectangle(x0, 280, x1 - x0, FLOOR - 320); ctx.set_source(lin(ctx, 0, 280, 0, FLOOR, [(0, '#e8e8e0'), (1, '#9a9a90')])); ctx.fill()
        rrect(ctx, x0 + 40, 300, x1 - x0 - 80, 120, 12); ctx.set_source_rgba(*hexc('#1a7a4a')); ctx.fill()
        text(ctx, 'MUNNAR MEDICALS', (x0 + x1)/2 + 50, 380, 64, '#ffffff')
        cx_, cy_ = x0 + 110, 360
        ctx.rectangle(cx_ - 14, cy_ - 42, 28, 84); ctx.rectangle(cx_ - 42, cy_ - 14, 84, 28); ctx.set_source_rgba(0.6, 1, 0.6, 1); ctx.fill()
        glow(ctx, cx_, cy_, 200, (0.4, 1, 0.5), 0.4)
        ctx.rectangle(x0 + 60, 460, x1 - x0 - 120, FLOOR - 500); ctx.set_source(lin(ctx, 0, 460, 0, FLOOR, [(0, '#fff2c8'), (1, '#e8c88a')])); ctx.fill()
        for k in range(4):
            ctx.rectangle(x0 + 90, 500 + k*90, x1 - x0 - 180, 10); ctx.set_source_rgba(*hexc('#8a6a4a')); ctx.fill()
            rnd = random.Random(k)
            for j in range(22): ctx.rectangle(x0 + 100 + j*34, 470 + k*90, 24, 30); ctx.set_source_rgba(*hexc(['#e84a4a', '#4a8ae8', '#f0f0f0', '#4ac87a', '#f0c84a'][rnd.randrange(5)])); ctx.fill()
        ctx.rectangle(x0 + 60, 820, x1 - x0 - 120, 140); ctx.set_source(lin(ctx, 0, 820, 0, 960, [(0, '#c8d8e0'), (1, '#8aa0ac')])); ctx.fill()
        glow(ctx, (x0 + x1)/2, 600, 700, (1, 0.9, 0.6), 0.3)
        # wet road reflection
        ctx.rectangle(x0, FLOOR - 30, x1 - x0, 120); ctx.set_source(lin(ctx, 0, FLOOR - 30, 0, FLOOR + 90, [(0, (1, 0.9, 0.6, 0.25)), (1, (1, 0.9, 0.6, 0))])); ctx.fill()
        ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 540, 450, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0, 0.05, 0.5))])); ctx.fill()
    return d

def weigh():
    def d(ctx):
        ctx.set_source(lin(ctx, 0, 0, 0, 600, [(0, '#9ac8e8'), (1, '#e8f2f0')])); ctx.paint()
        glow(ctx, 1500, 160, 400, (1, 0.97, 0.85), 0.55)
        tea_hill(ctx, 440, 100, '#6a9aa0', 31, rows=False)
        mist(ctx, 430, 0.5, 4)
        tea_hill(ctx, 620, 120, '#3a8a4a', 32)
        ctx.rectangle(0, FLOOR - 40, W, H); ctx.set_source(lin(ctx, 0, FLOOR - 40, 0, H, [(0, '#8a7a5a'), (1, '#5a4a30')])); ctx.fill()
        # shed: tin roof + posts
        ctx.move_to(80, 210); ctx.line_to(1840, 210); ctx.line_to(1760, 120); ctx.line_to(160, 120); ctx.close_path()
        ctx.set_source(lin(ctx, 0, 120, 0, 210, [(0, '#b8c0c8'), (1, '#6a7480')])); ctx.fill()
        for k in range(40): ctx.move_to(160 + k*41, 120); ctx.line_to(80 + k*44, 210); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(3); ctx.stroke()
        for px in (140, 700, 1220, 1780):
            ctx.rectangle(px - 14, 210, 28, FLOOR - 250); ctx.set_source(lin(ctx, px - 14, 0, px + 14, 0, [(0, '#4a3420'), (0.5, '#7a5a38'), (1, '#3a2414')])); ctx.fill()
        rrect(ctx, 760, 230, 400, 64, 8); ctx.set_source_rgba(*hexc('#1e3a2a')); ctx.fill(); text(ctx, 'TEA WEIGHING SHED', 960, 274, 32, '#f2e6b0')
        # hanging spring scale
        ctx.move_to(420, 210); ctx.line_to(420, 330); ctx.set_source_rgba(0.2, 0.2, 0.2, 1); ctx.set_line_width(4); ctx.stroke()
        rrect(ctx, 390, 330, 60, 130, 10); ctx.set_source(lin(ctx, 390, 0, 450, 0, [(0, '#8a8e98'), (0.5, '#e8eaf0'), (1, '#7a7e88')])); ctx.fill()
        ctx.arc(420, 380, 22, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        # tea sacks
        for k in range(5): rrect(ctx, 1500 + (k % 3)*90, FLOOR - 120 - (k // 3)*90, 100, 120, 24); ctx.set_source(lin(ctx, 0, 700, 0, FLOOR, [(0, '#e8dcb8'), (1, '#b8a880')])); ctx.fill()
    return d

bgs.BUILDERS.update({'est_day': lambda: est('day'), 'est_night': lambda: est('night'), 'est_dark': lambda: est('dark'),
                     'off': lambda: office(True), 'off_dark': lambda: office(False), 'gate': gate,
                     'lines_out': lambda: lines_out(True), 'lines_out_dark': lambda: lines_out(False),
                     'lines_in': lambda: lines_in(True), 'lines_in_dark': lambda: lines_in(False), 'town': town, 'weigh': weigh})

if __name__ == '__main__':
    names = ('est_day', 'est_night', 'est_dark', 'off', 'off_dark', 'gate', 'lines_out', 'lines_out_dark', 'lines_in', 'town', 'weigh')
    for n in names:
        s = bgs.get(n); small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 480, 270); c = cairo.Context(small); c.scale(0.125, 0.125); c.set_source_surface(s); c.paint()
        small.write_to_png(f'/home/claude/det5/bg_{n}.png')
