"""Detective Arjun ep 11 backgrounds: the heritage night train 'Malabar Rani'.
'corr11' (first-class corridor: teak panels, 4 numbered cabin doors, brass lamps, red carpet, alarm chain), 'vest11' (coach end: outer door opening,
wash corner, red fire-sand bucket stand), 'cab11' (cabin: big window opening, red leather berths, folding table, luggage racks),
'track11' (rainy night fields + embankment for the live train), 'field11' (paddy field by the line), 'stat11' (Kannur platform, dawn).
The train itself = coach()/loco() (cached surface TRAIN). Registered into bgs.BUILDERS (2x cached). All signs Malayalam."""
import math, random, cairo, sys
sys.path.append('/home/claude/det'); sys.path.append('/home/claude/pz'); sys.path.append('/home/claude/det6')
import mlpatch
from chars import hexc, mix, lt, dk, shade, vshade, ellipse, rrect, outline
import bgs
from bgs import lin, rad, glow, palm, W, H
from wd import text, text_w

FLOOR = 1000
BRASS = [(0, '#6a4a12'), (0.35, '#f2cf6a'), (0.6, '#c8962e'), (1, '#5a3c0c')]
DOORS = (250, 650, 1270, 1670)          # corridor cabin doors 1..4 (centre x)
CHAIN = (960, 330)                      # alarm chain handle
VDOOR = (700, 210, 400, 780)            # vestibule outer door opening (x, y, w, h)
BUCK = ((1330, 660), (1520, 660), (1710, 660))   # bucket rim centres
WIN = (600, 190, 720, 420)              # cabin window opening
TABLE = (960, 742)                      # cabin table top centre
RAIL = 900

def teak(ctx, x, y, w, h, col='#7a4220', seed=1, planks=0):
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip(); ctx.rectangle(x, y, w, h)
    ctx.set_source(lin(ctx, x, y, x + w*0.3, y + h, [(0, lt(col, 0.12)), (0.5, col), (1, dk(col, 0.35))])); ctx.fill()
    rnd = random.Random(seed)
    for k in range(int(w*h/5200) + 6):
        xx = x + rnd.uniform(0, w); yy = y + rnd.uniform(0, h); L = rnd.uniform(60, 220)
        ctx.move_to(xx, yy); ctx.curve_to(xx + rnd.uniform(-5, 5), yy + L*0.3, xx + rnd.uniform(-7, 7), yy + L*0.7, xx, yy + L)
        ctx.set_source_rgba(*((0.15, 0.06, 0.02, 0.16) if k % 3 else (1, 0.8, 0.5, 0.08))); ctx.set_line_width(rnd.uniform(1, 3)); ctx.stroke()
    for k in range(1, planks):
        xx = x + w*k/planks; ctx.rectangle(xx - 2, y, 4, h); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill(); ctx.rectangle(xx + 2, y, 2, h); ctx.set_source_rgba(1, 0.8, 0.5, 0.14); ctx.fill()
    ctx.restore()

def inset(ctx, x, y, w, h, col='#8a4c26', seed=2):
    teak(ctx, x, y, w, h, col, seed)
    ctx.rectangle(x, y, w, 7); ctx.rectangle(x, y, 7, h); ctx.set_source_rgba(0.1, 0.04, 0.01, 0.5); ctx.fill()
    ctx.rectangle(x, y + h - 6, w, 6); ctx.rectangle(x + w - 6, y, 6, h); ctx.set_source_rgba(1, 0.8, 0.5, 0.25); ctx.fill()

def brass_bar(ctx, x, y, w, h=10):
    ctx.rectangle(x, y, w, h); ctx.set_source(lin(ctx, 0, y, 0, y + h, BRASS)); ctx.fill()

def wall_lamp(ctx, x, y, s=1.0, on=True):
    if on: glow(ctx, x, y + 10, 330*s, (1, 0.78, 0.42), 0.5)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-5, -70, 10, 50); ctx.set_source(lin(ctx, -5, 0, 5, 0, BRASS)); ctx.fill(); ellipse(ctx, 0, -70, 34, 9); ctx.set_source(lin(ctx, -34, 0, 34, 0, BRASS)); ctx.fill()
    ctx.move_to(-24, -20); ctx.curve_to(-62, 10, -60, 44, -46, 60); ctx.line_to(46, 60); ctx.curve_to(60, 44, 62, 10, 24, -20); ctx.close_path()
    ctx.set_source(rad(0, 20, 4, 70, [(0, (1, 1, 0.88, 1)), (0.6, (1, 0.88, 0.55, 1)), (1, (0.9, 0.6, 0.25, 1))]) if on else lin(ctx, -50, 0, 50, 0, [(0, '#6a6a78'), (1, '#3a3a48')])); ctx.fill()
    for k in (-1, 0, 1): ctx.move_to(k*12, -18); ctx.curve_to(k*36, 10, k*34, 40, k*26, 58); ctx.set_source_rgba(0.5, 0.3, 0.08, 0.5); ctx.set_line_width(3); ctx.stroke()
    rrect(ctx, -50, 56, 100, 10, 5); ctx.set_source(lin(ctx, -50, 0, 50, 0, BRASS)); ctx.fill(); ctx.restore()

def curved_ceiling(ctx, y, c0='#f0e2c0', c1='#b89a6a'):
    ctx.rectangle(0, 0, W, y); ctx.set_source(lin(ctx, 0, 0, 0, y, [(0, dk(c1, 0.35)), (0.5, c1), (1, c0)])); ctx.fill()
    for k in range(13): ctx.rectangle(k*160 - 4, 0, 8, y); ctx.set_source_rgba(0.3, 0.18, 0.08, 0.35); ctx.fill()
    brass_bar(ctx, 0, y - 6, W, 12); ctx.rectangle(0, y + 6, W, 26); ctx.set_source(lin(ctx, 0, y, 0, y + 32, [(0, '#3a1c0a'), (1, '#5e3218')])); ctx.fill()

def cabin_door(ctx, cx, n):
    x, y, w, h = cx - 120, 285, 240, 700
    rrect(ctx, x - 18, y - 18, w + 36, h + 18, 10); ctx.set_source(lin(ctx, x - 18, 0, x + w + 18, 0, [(0, '#4a240e'), (0.5, '#6a3818'), (1, '#341606')])); ctx.fill()
    teak(ctx, x, y, w, h, '#9a5a2c', n + 10); ctx.rectangle(x, y, w, h); outline(ctx, 3, 0.5)
    rrect(ctx, x + 34, y + 40, w - 68, 270, 8); ctx.set_source(lin(ctx, 0, y + 40, 0, y + 310, [(0, '#ffe9b0'), (1, '#e8a858')])); ctx.fill()     # frosted glass
    for sd in (0, 1):
        x0 = x + 34 if sd == 0 else x + w - 34; g = 1 if sd == 0 else -1
        ctx.move_to(x0, y + 40); ctx.line_to(x0 + g*76, y + 40); ctx.curve_to(x0 + g*70, y + 150, x0 + g*30, y + 200, x0 + g*34, y + 310); ctx.line_to(x0, y + 310); ctx.close_path()
        ctx.set_source(lin(ctx, x0, 0, x0 + g*76, 0, [(0, '#7a1424'), (0.5, '#c02a3c'), (1, '#8a1828')])); ctx.fill()
    rrect(ctx, x + 34, y + 40, w - 68, 270, 8); ctx.set_source(lin(ctx, x, 0, x + w, 0, BRASS)); ctx.set_line_width(8); ctx.stroke()
    inset(ctx, x + 34, y + 360, w - 68, 130, '#8a4c26', n); inset(ctx, x + 34, y + 520, w - 68, 140, '#8a4c26', n + 4)
    ctx.rectangle(x + w - 26, y + 330, 12, 54); ctx.set_source(lin(ctx, x + w - 26, 0, x + w - 14, 0, BRASS)); ctx.fill(); ctx.move_to(x + w - 20, y + 356); ctx.line_to(x + w - 60, y + 356); ctx.set_source_rgba(*hexc('#f2cf6a')); ctx.set_line_width(11); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    if not n: return
    ctx.arc(cx, 226, 34, 0, 2*math.pi); ctx.set_source(lin(ctx, cx - 34, 192, cx + 34, 260, BRASS)); ctx.fill(); ctx.arc(cx, 226, 27, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1c2a4a')); ctx.fill(); text(ctx, str(n), cx, 241, 42, '#ffe08a')

def carpet(ctx, y=975):
    ctx.rectangle(0, y, W, H - y); ctx.set_source(lin(ctx, 0, y, 0, H, [(0, '#6a1020'), (1, '#b02236')])); ctx.fill()
    brass_bar(ctx, 0, y - 18, W, 20)
    for yy in (y + 14, H - 18): ctx.rectangle(0, yy, W, 6); ctx.set_source_rgba(*hexc('#e8b84a', 0.8)); ctx.fill()
    for k in range(33):
        ctx.save(); ctx.translate(30 + k*60, (y + H)/2 + 6); ctx.scale(1, 0.55); ctx.rotate(math.pi/4); ctx.rectangle(-15, -15, 30, 30); ctx.set_source_rgba(*hexc('#e8b84a', 0.55)); ctx.fill(); ctx.rectangle(-7, -7, 14, 14); ctx.set_source_rgba(*hexc('#6a1020')); ctx.fill(); ctx.restore()

def picture(ctx, x, y, w, h, kind):
    rrect(ctx, x, y, w, h, 6); ctx.set_source(lin(ctx, x, y, x + w, y + h, BRASS)); ctx.fill()
    ctx.save(); ctx.rectangle(x + 12, y + 12, w - 24, h - 24); ctx.clip(); ctx.rectangle(x, y, w, h); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#f6b878'), (0.5, '#fbe0a8'), (1, '#4a9ab0')])); ctx.fill()
    if kind == 0: ctx.arc(x + w*0.6, y + h*0.45, 22, 0, 2*math.pi); ctx.set_source_rgba(1, 0.5, 0.3, 1); ctx.fill(); palm(ctx, x + w*0.25, y + h*1.0, 0.3, '#1c4a3a')
    else:
        for k, c in enumerate(('#6a9a7a', '#3a7a5a', '#1f5a44')): ctx.move_to(x, y + h); ctx.line_to(x, y + h*(0.45 + k*0.15)); ctx.curve_to(x + w*0.3, y + h*(0.2 + k*0.18), x + w*0.6, y + h*(0.7 + k*0.1), x + w, y + h*(0.35 + k*0.18)); ctx.line_to(x + w, y + h); ctx.close_path(); ctx.set_source_rgba(*hexc(c)); ctx.fill()
    ctx.restore()

def corridor():
    def d(ctx):
        teak(ctx, 0, 0, W, H, '#6e3a1c', 1, 12); curved_ceiling(ctx, 120)
        for k, cx in enumerate(DOORS): cabin_door(ctx, cx, k + 1)
        for x in (410, 1430): picture(ctx, x + 2, 420, 76, 170, 0) if False else None
        inset(ctx, 820, 440, 280, 250, '#8a4c26', 7); picture(ctx, 845, 462, 230, 205, 1); inset(ctx, 820, 720, 280, 230, '#7a4220', 9)
        for x in (400, 1420): inset(ctx, x + 8, 300, 84, 400, '#7a4220', x); inset(ctx, x + 8, 720, 84, 230, '#7a4220', x + 1)
        x, y = CHAIN                                                   # alarm chain box
        rrect(ctx, x - 150, y - 96, 300, 60, 8); ctx.set_source_rgba(*hexc('#f4f0e0')); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#c8202a')); ctx.set_line_width(5); ctx.stroke(); text(ctx, 'അപായച്ചങ്ങല', x, y - 53, 38, '#c8202a')
        rrect(ctx, x - 110, y - 28, 220, 84, 10); ctx.set_source(lin(ctx, 0, y - 28, 0, y + 56, [(0, '#2a1408'), (1, '#4a2612')])); ctx.fill_preserve(); ctx.set_source(lin(ctx, x - 110, 0, x + 110, 0, BRASS)); ctx.set_line_width(6); ctx.stroke()
        for lx in (450, 1470): wall_lamp(ctx, lx, 215, 0.85)
        brass_bar(ctx, 0, 700, 100, 14); brass_bar(ctx, 1820, 700, 100, 14)
        carpet(ctx)
        ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 560, 500, 1250, [(0, (0, 0, 0, 0)), (1, (0.05, 0.01, 0.03, 0.5))])); ctx.fill()
    return d

def vestibule():
    def d(ctx):
        teak(ctx, 0, 0, W, H, '#6e3a1c', 3, 11); curved_ceiling(ctx, 110)
        # wash corner (left)
        rrect(ctx, 60, 220, 250, 765, 8); ctx.set_source_rgba(*hexc('#3a1c0a')); ctx.fill(); teak(ctx, 76, 236, 218, 749, '#8a5230', 8); inset(ctx, 104, 400, 162, 240, '#7a4220', 3); inset(ctx, 104, 680, 162, 240, '#7a4220', 4)
        rrect(ctx, 96, 270, 178, 74, 8); ctx.set_source_rgba(*hexc('#14604a')); ctx.fill(); text(ctx, 'ശുചിമുറി', 185, 320, 38, '#ffffff')
        rrect(ctx, 400, 270, 210, 260, 14); ctx.set_source(lin(ctx, 400, 0, 610, 0, BRASS)); ctx.fill(); rrect(ctx, 414, 284, 182, 232, 8); ctx.set_source(lin(ctx, 414, 284, 596, 516, [(0, '#cfe4ee'), (0.45, '#8ab0c4'), (0.5, '#e8f4fa'), (1, '#7a9cb0')])); ctx.fill()
        ctx.move_to(392, 610); ctx.line_to(618, 610); ctx.curve_to(610, 690, 560, 712, 505, 712); ctx.curve_to(450, 712, 400, 690, 392, 610); ctx.close_path(); ctx.set_source(lin(ctx, 392, 0, 618, 0, [(0, '#ffffff'), (0.6, '#e4e8ee'), (1, '#a8b0bc')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.35)
        ellipse(ctx, 505, 612, 112, 14); ctx.set_source_rgba(*hexc('#c0c8d4')); ctx.fill(); ctx.rectangle(492, 712, 26, 270); ctx.set_source(lin(ctx, 492, 0, 518, 0, BRASS)); ctx.fill(); ctx.move_to(505, 596); ctx.line_to(505, 566); ctx.curve_to(505, 548, 535, 548, 535, 572); ctx.set_source_rgba(*hexc('#f2cf6a')); ctx.set_line_width(10); ctx.stroke()
        # outer door frame
        x, y, w, h = VDOOR
        rrect(ctx, x - 34, y - 34, w + 68, h + 40, 12); ctx.set_source(lin(ctx, x - 34, 0, x + w + 34, 0, [(0, '#8a4c24'), (0.5, '#5a2c10'), (1, '#341606')])); ctx.fill()
        ctx.rectangle(x, y, w, h); ctx.set_source_rgba(0.02, 0.03, 0.09, 1); ctx.fill()
        for sx in (x - 17, x + w + 17): ctx.move_to(sx, 420); ctx.line_to(sx, 860); ctx.set_source(lin(ctx, sx - 8, 0, sx + 8, 0, BRASS)); ctx.set_line_width(15); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        # fire bucket stand
        rrect(ctx, 1235, 300, 570, 110, 12); ctx.set_source_rgba(*hexc('#c8202a')); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(5); ctx.stroke(); text(ctx, 'തീ കെടുത്താൻ – മണൽ', 1520, 371, 48, '#ffffff')
        inset(ctx, 1215, 440, 610, 500, '#7a4220', 12); brass_bar(ctx, 1225, 560, 590, 16)
        for (bx, by) in BUCK: ctx.move_to(bx, 568); ctx.line_to(bx, 590); ctx.set_source_rgba(*hexc('#f2cf6a')); ctx.set_line_width(12); ctx.stroke()
        wall_lamp(ctx, 1155, 235, 0.7); wall_lamp(ctx, 355, 200, 0.65)
        ctx.rectangle(0, 985, W, H - 985); ctx.set_source(lin(ctx, 0, 985, 0, H, [(0, '#4a3a34'), (1, '#7a645a')])); ctx.fill(); brass_bar(ctx, 0, 972, W, 16)
        for k in range(48):
            for r in range(3): ctx.save(); ctx.translate(20 + k*42 + (r % 2)*21, 1008 + r*28); ctx.rotate(0.7); ctx.rectangle(-9, -2.5, 18, 5); ctx.set_source_rgba(1, 0.95, 0.9, 0.18); ctx.fill(); ctx.restore()
        ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 560, 500, 1250, [(0, (0, 0, 0, 0)), (1, (0.05, 0.01, 0.03, 0.5))])); ctx.fill()
    return d

def berth(ctx, x0, x1, left):
    """leather bench from x0 to x1 (screen), seat top y 770"""
    ctx.rectangle(x0, 430, x1 - x0, 350); ctx.set_source(lin(ctx, x0, 0, x1, 0, [(0, '#8a1a28'), (0.5, '#b82e3e'), (1, '#6a1020')])); ctx.fill()
    n = 4
    for r in range(3):
        for k in range(n + 1):
            bx = x0 + (x1 - x0)*(k + (r % 2)*0.5)/n
            if x0 + 10 < bx < x1 - 10:
                ctx.arc(bx, 490 + r*90, 8, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e8b84a')); ctx.fill()
                for dx in (-1, 1): ctx.move_to(bx, 490 + r*90); ctx.curve_to(bx + dx*20, 510 + r*90, bx + dx*50, 540 + r*90, bx + dx*(x1 - x0)/n/2, 580 + r*90); ctx.set_source_rgba(0.2, 0, 0.03, 0.35); ctx.set_line_width(4); ctx.stroke()
    brass_bar(ctx, x0, 418, x1 - x0, 14)
    rrect(ctx, x0 - (40 if left else 24), 762, x1 - x0 + 64, 76, 24); ctx.set_source(lin(ctx, 0, 762, 0, 838, [(0, '#d84a58'), (0.4, '#b02a3a'), (1, '#6a1020')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.4)
    ctx.rectangle(x0, 838, x1 - x0, 150); ctx.set_source(lin(ctx, 0, 838, 0, 988, [(0, '#2e1406'), (1, '#5a2e14')])); ctx.fill()

def cabin(door=False):
    """door=True: the opposite wall (cabin door instead of the window) = what the night window reflects"""
    def d(ctx):
        teak(ctx, 0, 0, W, H, '#7a4422', 6, 10); curved_ceiling(ctx, 90)
        for (a, z) in ((0, 560), (1360, W)):       # luggage racks
            brass_bar(ctx, a, 300, z - a, 12)
            for k in range(8): ctx.move_to(a + k*(z - a)/7, 306); ctx.line_to(a + k*(z - a)/7 + 10, 250); ctx.set_source_rgba(*hexc('#c8962e')); ctx.set_line_width(5); ctx.stroke()
        for (x, y, w, h, c) in ((90, 190, 230, 110, '#8a5a2a'), (1560, 200, 250, 100, '#3a5a7a'), (350, 226, 130, 74, '#a83a4a')):
            rrect(ctx, x, y, w, h, 14); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, lt(c, 0.2)), (1, dk(c, 0.3))])); ctx.fill_preserve(); outline(ctx, 2.5, 0.5); rrect(ctx, x + w/2 - 26, y - 14, 52, 18, 8); ctx.set_source_rgba(*hexc(dk(c, 0.4))); ctx.set_line_width(7); ctx.stroke(); ctx.rectangle(x + w*0.2, y, 12, h); ctx.rectangle(x + w*0.74, y, 12, h); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
        berth(ctx, 0, 540, True); berth(ctx, 1380, W, False)
        x, y, w, h = WIN
        if door: cabin_door(ctx, 960, 0)
        else:
          rrect(ctx, x - 40, y - 40, w + 80, h + 80, 18); ctx.set_source(lin(ctx, x - 40, y - 40, x + w + 40, y + h + 40, [(0, '#a86030'), (0.5, '#6a3416'), (1, '#3a1a08')])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
          rrect(ctx, x - 12, y - 12, w + 24, h + 24, 14); ctx.set_source(lin(ctx, x, y, x + w, y + h, BRASS)); ctx.fill(); ctx.rectangle(x, y, w, h); ctx.set_source_rgba(0.02, 0.03, 0.08, 1); ctx.fill()
          inset(ctx, 620, 690, 680, 280, '#7a4220', 5)
        ctx.rectangle(0, 985, W, H - 985); ctx.set_source(lin(ctx, 0, 985, 0, H, [(0, '#6a1020'), (1, '#a82034')])); ctx.fill(); brass_bar(ctx, 0, 976, W, 12)
        for k in range(33): ctx.save(); ctx.translate(30 + k*60, 1036); ctx.scale(1, 0.5); ctx.rotate(math.pi/4); ctx.rectangle(-14, -14, 28, 28); ctx.set_source_rgba(*hexc('#e8b84a', 0.5)); ctx.fill(); ctx.restore()
        wall_lamp(ctx, 960, 100, 0.75); wall_lamp(ctx, 570 - 22, 330, 0.0001); wall_lamp(ctx, 130, 400 - 10, 0.5); wall_lamp(ctx, 1790, 390, 0.5)
        ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 560, 560, 1250, [(0, (0, 0, 0, 0)), (1, (0.05, 0.01, 0.03, 0.45))])); ctx.fill()
    return d

def table(ctx):
    """folding table under the cabin window (drawn live, in front of the wall)"""
    x, y = TABLE
    ctx.move_to(x - 30, y + 20); ctx.line_to(x - 12, 985); ctx.line_to(x + 12, 985); ctx.line_to(x + 30, y + 20); ctx.close_path(); ctx.set_source(lin(ctx, x - 30, 0, x + 30, 0, BRASS)); ctx.fill()
    ctx.move_to(x - 230, y - 22); ctx.line_to(x + 230, y - 22); ctx.line_to(x + 262, y + 14); ctx.line_to(x - 262, y + 14); ctx.close_path(); ctx.set_source(lin(ctx, 0, y - 22, 0, y + 14, [(0, '#b87440'), (1, '#d8985a')])); ctx.fill()
    ctx.rectangle(x - 262, y + 14, 524, 18); ctx.set_source_rgba(*hexc('#6a3414')); ctx.fill(); brass_bar(ctx, x - 262, y + 14, 524, 5)

def night_land(ctx, hills=True, seed=2, horizon=560):
    ctx.rectangle(0, 0, W, H); ctx.set_source(lin(ctx, 0, 0, 0, horizon + 60, [(0, '#060a20'), (0.6, '#14204a'), (1, '#33406e')])); ctx.fill()
    rnd = random.Random(seed)
    glow(ctx, 1500, 170, 300, (0.7, 0.8, 1), 0.4); ctx.arc(1500, 170, 44, 0, 2*math.pi); ctx.set_source_rgba(0.9, 0.93, 1, 0.85); ctx.fill()
    for k in range(16): ellipse(ctx, rnd.uniform(0, W), rnd.uniform(40, 300), rnd.uniform(160, 340), rnd.uniform(36, 76)); ctx.set_source_rgba(0.12, 0.15, 0.28, 0.5); ctx.fill()
    for k, (b_, a, c) in enumerate(((horizon, 120, '#1a2650'), (horizon + 40, 80, '#14203c'))):
        ctx.move_to(0, H); ctx.line_to(0, b_)
        for x in range(0, W + 41, 40): ctx.line_to(x, b_ - a*(0.5 + 0.5*math.sin(x*0.004*(1 + k*0.6) + k*2)))
        ctx.line_to(W, H); ctx.close_path(); ctx.set_source(lin(ctx, 0, b_ - a, 0, b_ + 120, [(0, lt(c, 0.06)), (1, dk(c, 0.3))])); ctx.fill()

def track():
    def d(ctx):
        night_land(ctx, horizon=540); rnd = random.Random(4)
        ctx.rectangle(0, 600, W, 220); ctx.set_source(lin(ctx, 0, 600, 0, 820, [(0, '#1c3a3a'), (1, '#12281f')])); ctx.fill()
        for r in range(7):
            yy = 615 + r*r*4.2
            ctx.rectangle(0, yy, W, 3 + r*0.8); ctx.set_source_rgba(0.5, 0.65, 0.95, 0.22); ctx.fill()
        for k in range(20): palm(ctx, rnd.uniform(0, W), 620 + rnd.uniform(0, 30), rnd.uniform(0.22, 0.4), '#0a1818')
        for (x, s) in ((330, 1), (1180, 0.8)):
            ctx.rectangle(x, 620 - 44*s, 80*s, 46*s); ctx.set_source_rgba(*hexc('#2a2a3a')); ctx.fill(); ctx.move_to(x - 14*s, 620 - 42*s); ctx.line_to(x + 40*s, 620 - 84*s); ctx.line_to(x + 94*s, 620 - 42*s); ctx.close_path(); ctx.set_source_rgba(*hexc('#1a1420')); ctx.fill()
            ctx.rectangle(x + 24*s, 620 - 30*s, 18*s, 18*s); ctx.set_source_rgba(1, 0.8, 0.4, 1); ctx.fill(); glow(ctx, x + 33*s, 620 - 20*s, 60, (1, 0.8, 0.4), 0.5)
        ctx.move_to(0, 830); ctx.line_to(W, 830); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source(lin(ctx, 0, 830, 0, H, [(0, '#3a3638'), (0.35, '#2a2628'), (0.4, '#16261c'), (1, '#0c1812')])); ctx.fill()
        for k in range(700):
            xx, yy = rnd.uniform(0, W), rnd.uniform(836, 925); r = rnd.uniform(3, 8); ellipse(ctx, xx, yy, r, r*0.6); ctx.set_source_rgba(*hexc(rnd.choice(('#6a6468', '#4a4448', '#8a8488')), 0.8)); ctx.fill()
        for k in range(49): ctx.rectangle(k*40 + 6, RAIL - 2, 22, 16); ctx.set_source_rgba(*hexc('#2e1c12')); ctx.fill()
        for yy in (RAIL - 12, RAIL + 12): ctx.rectangle(0, yy, W, 7); ctx.set_source(lin(ctx, 0, yy, 0, yy + 7, [(0, '#e0e4f0'), (1, '#5a5e6a')])); ctx.fill()
        for k in range(260):
            xx, yy = rnd.uniform(0, W), rnd.uniform(945, H + 20); h_ = rnd.uniform(20, 60); ctx.move_to(xx, yy); ctx.curve_to(xx + 4, yy - h_*0.5, xx + 12, yy - h_*0.8, xx + rnd.uniform(6, 26), yy - h_); ctx.set_source_rgba(*hexc(rnd.choice(('#1e4a30', '#2a5a3a', '#16382a')))); ctx.set_line_width(4); ctx.stroke()
        for (px, py, rx) in ((400, 1030, 190), (1300, 1010, 230), (1760, 1050, 140)): ellipse(ctx, px, py, rx, rx*0.1); ctx.set_source(lin(ctx, 0, py - 20, 0, py + 20, [(0, '#8aa0d0'), (1, '#24305a')])); ctx.fill()
    return d

def field():
    def d(ctx):
        night_land(ctx, seed=5, horizon=500); rnd = random.Random(6)
        ctx.rectangle(0, 560, W, H); ctx.set_source(lin(ctx, 0, 560, 0, H, [(0, '#1e3e40'), (1, '#0e2018')])); ctx.fill()
        for k in range(14): palm(ctx, rnd.uniform(0, W), 580, rnd.uniform(0.3, 0.55), '#0a1818')
        for r in range(10): yy = 590 + r*r*5; ctx.rectangle(0, yy, W, 4 + r); ctx.set_source_rgba(0.5, 0.65, 0.95, 0.16); ctx.fill()
        for r in range(9):
            for k in range(60): xx = rnd.uniform(0, W); yy = 600 + r*52 + rnd.uniform(0, 20); s = 0.4 + r*0.14; [(ctx.move_to(xx, yy), ctx.line_to(xx + dx*s, yy - 34*s)) for dx in (-9, 0, 9)]; ctx.set_source_rgba(*hexc('#3a7a50', 0.6)); ctx.set_line_width(2.6*s + 1); ctx.stroke()
    return d

# ------------------------------------------------------------------ the train (cached)
COACH_W = 900
def coach(ctx, x, y, door=False, name=True, lit=True):
    """side view of a maroon/cream heritage coach; (x, y) = left end on the rail, 900 x 330; door (left third) open or shut"""
    ctx.save(); ctx.translate(x, y)
    ctx.rectangle(20, -70, COACH_W - 40, 34); ctx.set_source_rgba(*hexc('#14121a')); ctx.fill()
    for bx in (150, COACH_W - 150):
        rrect(ctx, bx - 100, -56, 200, 26, 8); ctx.set_source_rgba(*hexc('#24222c')); ctx.fill()
        for dx in (-58, 58): ctx.arc(bx + dx, -32, 32, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1a1820')); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#8a8a98')); ctx.set_line_width(5); ctx.stroke(); ctx.arc(bx + dx, -32, 9, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#b0b0bc')); ctx.fill()
    rrect(ctx, 6, -290, COACH_W - 12, 226, 14); ctx.set_source(lin(ctx, 0, -290, 0, -64, [(0, '#e8d4a0'), (0.44, '#d0b680'), (0.45, '#9a2434'), (1, '#541020')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
    for yy in (-192, -186, -84): ctx.rectangle(6, yy, COACH_W - 12, 3 if yy != -84 else 5); ctx.set_source_rgba(*hexc('#f2cf6a')); ctx.fill()
    ctx.move_to(0, -286); ctx.curve_to(10, -336, 40, -338, 70, -338); ctx.line_to(COACH_W - 70, -338); ctx.curve_to(COACH_W - 40, -338, COACH_W - 10, -336, COACH_W, -286); ctx.close_path(); ctx.set_source(lin(ctx, 0, -338, 0, -286, [(0, '#8a8ca0'), (1, '#34343e')])); ctx.fill()
    for k in range(6): rrect(ctx, 110 + k*130, -350, 50, 16, 6); ctx.set_source_rgba(*hexc('#4a4a58')); ctx.fill()
    # door
    dx, dw = 70, 92
    ctx.rectangle(dx - 8, -274, dw + 16, 210); ctx.set_source_rgba(*hexc('#3a0c16')); ctx.fill()
    if door:
        ctx.rectangle(dx, -266, dw, 202); ctx.set_source(lin(ctx, 0, -266, 0, -64, [(0, '#fff0b8'), (1, '#e8a050')])); ctx.fill(); glow(ctx, dx + dw/2, -160, 230, (1, 0.82, 0.45), 0.55)
        ctx.move_to(dx, -266); ctx.line_to(dx - 46, -250); ctx.line_to(dx - 46, -50); ctx.line_to(dx, -64); ctx.close_path(); ctx.set_source_rgba(*hexc('#6a1626')); ctx.fill_preserve(); outline(ctx, 3, 0.6)
    else:
        ctx.rectangle(dx, -266, dw, 202); ctx.set_source(lin(ctx, dx, 0, dx + dw, 0, [(0, '#a83044'), (1, '#6a1626')])); ctx.fill(); rrect(ctx, dx + 22, -250, dw - 44, 74, 6); ctx.set_source_rgba(1, 0.86, 0.5, 1 if lit else 0.2); ctx.fill(); ctx.rectangle(dx + dw - 18, -150, 7, 28); ctx.set_source_rgba(*hexc('#f2cf6a')); ctx.fill()
    for k in range(2): ctx.rectangle(dx + 4, -60 + k*18, dw - 8, 7); ctx.set_source_rgba(*hexc('#70707e')); ctx.fill()
    for k in range(5):
        wx = 206 + k*134
        if lit: glow(ctx, wx + 48, -234, 120, (1, 0.8, 0.42), 0.35)
        rrect(ctx, wx - 6, -276, 108, 82, 10); ctx.set_source_rgba(*hexc('#5a2a14')); ctx.fill(); rrect(ctx, wx, -270, 96, 70, 7); ctx.set_source(lin(ctx, 0, -270, 0, -200, [(0, '#fff2c0'), (1, '#f0ae58')] if lit else [(0, '#2a3250'), (1, '#141a30')])); ctx.fill()
        for sx in (wx, wx + 78): ctx.rectangle(sx, -270, 18, 70); ctx.set_source_rgba(*hexc('#c02a3c', 0.75)); ctx.fill()
    if name: rrect(ctx, 300, -172, 320, 60, 8); ctx.set_source_rgba(*hexc('#3a0c16')); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#f2cf6a')); ctx.set_line_width(3); ctx.stroke(); text(ctx, 'മലബാർ റാണി', 460, -130, 40, '#ffe08a')
    ctx.restore()

def loco(ctx, x, y):
    """diesel-style heritage engine facing right, 760 long; (x, y) = left end on rail"""
    ctx.save(); ctx.translate(x, y)
    ctx.rectangle(10, -70, 740, 36); ctx.set_source_rgba(*hexc('#14121a')); ctx.fill()
    for bx in (130, 215, 300, 480, 565, 650): ctx.arc(bx, -34, 34, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1a1820')); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#8a8a98')); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(0, -66); ctx.line_to(0, -300); ctx.curve_to(0, -322, 20, -326, 40, -326); ctx.line_to(590, -326); ctx.curve_to(660, -322, 700, -250, 742, -190); ctx.line_to(752, -66); ctx.close_path(); ctx.set_source(lin(ctx, 0, -326, 0, -66, [(0, '#2a6a52'), (0.5, '#14483a'), (1, '#082018')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
    ctx.move_to(0, -180); ctx.line_to(700, -180); ctx.line_to(746, -150); ctx.line_to(748, -128); ctx.line_to(0, -128); ctx.close_path(); ctx.set_source_rgba(*hexc('#f0c24a')); ctx.fill()
    ctx.move_to(540, -296); ctx.line_to(604, -296); ctx.line_to(664, -212); ctx.line_to(540, -212); ctx.close_path(); ctx.set_source(lin(ctx, 540, -296, 660, -212, [(0, '#ffe9a8'), (1, '#d89a4a')])); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#0a2a20')); ctx.set_line_width(7); ctx.stroke()
    for k in range(9):
        for j in range(5): ctx.rectangle(60 + k*48, -290 + j*17, 36, 8); ctx.set_source_rgba(0, 0, 0, 0.4); ctx.fill()
    ctx.arc(728, -205, 17, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 0.9, 1); ctx.fill()
    for k in range(5): ctx.move_to(742, -62 + 0); ctx.line_to(762, -20 + k*2); ctx.set_source_rgba(*hexc('#c8402a')); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()

_train = {}
def train(door=False):
    """whole train as a cached 1.5x surface: 3 coaches + engine at the right end. returns (surface, width)"""
    if door not in _train:
        Wt = 3*(COACH_W + 14) + 780; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int((Wt + 80)*1.5), int(460*1.5)); c = cairo.Context(s); c.scale(1.5, 1.5); c.translate(60, 420)
        for k in range(3): coach(c, k*(COACH_W + 14), 0, door and k == 1, True)
        for k in range(3): c.rectangle((k + 1)*(COACH_W + 14) - 18, -78, 24, 14); c.set_source_rgba(*hexc('#3a3a44')); c.fill()
        loco(c, 3*(COACH_W + 14), 0); _train[door] = (s, Wt)
    return _train[door]
def draw_train(ctx, x, y, door=False, s=1.0):
    """x = left end of the last coach on the rail line y"""
    surf, Wt = train(door); ctx.save(); ctx.translate(x, y); ctx.scale(s/1.5, s/1.5); ctx.set_source_surface(surf, -90, -630); ctx.get_source().set_filter(cairo.FILTER_BILINEAR); ctx.paint(); ctx.restore()
    hx = x + (Wt - 30)*s; hy = y - 205*s
    glow(ctx, hx, hy, 260*s, (1, 0.95, 0.75), 0.8)
    ctx.move_to(hx, hy - 8*s); ctx.line_to(hx + 900*s, hy - 120*s); ctx.line_to(hx + 900*s, hy + 260*s); ctx.line_to(hx, hy + 8*s); ctx.close_path(); ctx.set_source(lin(ctx, hx, 0, hx + 900*s, 0, [(0, (1, 0.96, 0.78, 0.5)), (1, (1, 0.96, 0.78, 0))])); ctx.fill()

def station():
    def d(ctx):
        ctx.rectangle(0, 0, W, H); ctx.set_source(lin(ctx, 0, 0, 0, 600, [(0, '#2a3a78'), (0.5, '#b86a80'), (1, '#f8c08a')])); ctx.fill()
        glow(ctx, 300, 420, 420, (1, 0.8, 0.5), 0.6)
        for x, s in ((90, 0.9), (1860, 1.0), (1700, 0.7)): palm(ctx, x, 620, s, '#2a2440')
        ctx.save(); ctx.translate(-120, 905); ctx.scale(1.9, 1.9); coach(ctx, 0, 0, False, True); coach(ctx, 914, 0, False, True); ctx.restore()
        ctx.rectangle(0, 800, W, H - 800); ctx.set_source(lin(ctx, 0, 800, 0, H, [(0, '#a89a90'), (1, '#6a5c58')])); ctx.fill(); ctx.rectangle(0, 800, W, 14); ctx.set_source_rgba(*hexc('#f2d04a')); ctx.fill(); ctx.rectangle(0, 786, W, 14); ctx.set_source_rgba(*hexc('#4a4248')); ctx.fill()
        for k in range(14): ctx.move_to(960 + (k - 7)*110, 814); ctx.line_to(960 + (k - 7)*210, H); ctx.set_source_rgba(0, 0, 0, 0.14); ctx.set_line_width(3); ctx.stroke()
        for yy in (868, 950, 1040): ctx.rectangle(0, yy, W, 3); ctx.set_source_rgba(0, 0, 0, 0.13); ctx.fill()
        ctx.move_to(0, 0); ctx.line_to(W, 0); ctx.line_to(W, 130); ctx.line_to(0, 130); ctx.close_path(); ctx.set_source(lin(ctx, 0, 0, 0, 130, [(0, '#2a2030'), (1, '#5a3a3a')])); ctx.fill()
        for k in range(40): ctx.rectangle(k*50, 130, 25, 26); ctx.set_source_rgba(*hexc('#c84a3a' if k % 2 else '#f0e0c0')); ctx.fill()
        for px in (180, 1740):
            ctx.rectangle(px - 16, 130, 32, 770); ctx.set_source(lin(ctx, px - 16, 0, px + 16, 0, [(0, '#4a7a6a'), (0.5, '#8ac0a8'), (1, '#24483c')])); ctx.fill(); rrect(ctx, px - 30, 880, 60, 34, 6); ctx.set_source_rgba(*hexc('#3a5a4e')); ctx.fill(); glow(ctx, px, 220, 240, (1, 0.85, 0.5), 0.4)
        rrect(ctx, 700, 190, 520, 130, 12); ctx.set_source_rgba(*hexc('#f6cf2a')); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#1a1a1a')); ctx.set_line_width(8); ctx.stroke(); text(ctx, 'കണ്ണൂർ', 960, 270, 70, '#1a1a1a')
        for sx in (780, 1140): ctx.rectangle(sx, 130, 8, 60); ctx.set_source_rgba(*hexc('#1a1a1a')); ctx.fill()
    return d

bgs.BUILDERS.update({'corr11': corridor, 'vest11': vestibule, 'cab11': cabin, 'cabdoor11': lambda: cabin(True), 'track11': track, 'field11': field, 'stat11': station})
if __name__ == '__main__':
    for n in ('corr11', 'vest11', 'cab11', 'track11', 'field11', 'stat11'):
        s = bgs.get(n)
        if n == 'track11': c = cairo.Context(s); c.scale(2, 2); draw_train(c, -1900, RAIL, True)
        small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 960, 540); c = cairo.Context(small); c.scale(0.25, 0.25); c.set_source_surface(s); c.paint(); small.write_to_png(f'/home/claude/det11/bg_{n}.png')
