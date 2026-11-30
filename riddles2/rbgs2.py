"""Hard Malayalam Riddles #2 extra backgrounds, registered into rbgs.BUILDERS:
'well' (Wayanad tharavadu yard with a laterite well, misty morning) and 'wellcut' (cross-section of the 30 ft well)."""
import math, random, sys
sys.path.insert(0, '/home/claude/riddles')
import rbgs
from rbgs import hills, cloud, green_palm, W, H
from chars import hexc, mix, lt, dk, shade, vshade, ellipse, rrect, outline
from bgs import lin, rad, glow, palm, tiles_roof

WELL_X, WELL_TOP = 760, 700           # exterior well centre / rim top
CUT_X0, CUT_X1, CUT_TOP, CUT_BOT = 760, 1160, 200, 1000   # cross-section shaft (30 ft)
FT = (CUT_BOT - 30 - CUT_TOP) / 30.0  # px per foot (water ~30 px at the bottom)

def laterite_blocks(ctx, x0, y0, x1, y1, seed, bw=70, bh=34, col='#b4583a'):
    rnd = random.Random(seed)
    r = 0; y = y0
    while y < y1:
        off = (bw/2) if r % 2 else 0; x = x0 - off
        while x < x1:
            c = mix(col, '#7a3a24', rnd.uniform(0, 0.4))
            ctx.rectangle(max(x, x0) + 2, y + 2, min(x + bw, x1) - max(x, x0) - 4, bh - 4); ctx.set_source_rgba(*hexc(c)); ctx.fill()
            for k in range(3):
                ctx.arc(rnd.uniform(x, x + bw), rnd.uniform(y, y + bh), rnd.uniform(1.5, 4), 0, 2*math.pi); ctx.set_source_rgba(0.25, 0.1, 0.05, 0.35)
                ctx.fill()
            x += bw
        y += bh; r += 1

def well(ctx):
    ctx.set_source(lin(ctx, 0, 0, 0, 700, [(0, '#9ec8e0'), (1, '#f2efe0')])); ctx.paint()
    glow(ctx, 1500, 260, 300, (1, 0.95, 0.75), 0.6)
    hills(ctx, 430, 170, '#9fb8b8', 31, 260); hills(ctx, 500, 130, '#7fa69a', 32, 220)
    for y_, a in ((420, 0.45), (500, 0.4)):
        ctx.rectangle(0, y_ - 30, W, 70); ctx.set_source(lin(ctx, 0, y_ - 30, 0, y_ + 40, [(0, (1, 1, 1, 0)), (0.5, (1, 1, 1, a)), (1, (1, 1, 1, 0))])); ctx.fill()
    hills(ctx, 600, 110, '#4f8a4a', 33, 180)
    # tea-bush rows on the slope
    for k in range(9):
        y = 540 + k*14
        ctx.move_to(0, y); ctx.curve_to(600, y - 30, 1300, y + 30, W, y - 10); ctx.set_source_rgba(0.2, 0.45, 0.22, 0.5); ctx.set_line_width(6); ctx.stroke()
    for x, s in ((80, 0.8), (1820, 0.9), (1660, 0.6)): green_palm(ctx, x, 700, s, 0.04)
    # tharavadu house (right)
    hx = 1180
    ctx.rectangle(hx, 470, 640, 260); shade(ctx, '#f0e4c6', hx, hx + 640, 0.05, 0.2); ctx.fill()
    tiles_roof(ctx, [(hx - 60, 480), (hx + 320, 330), (hx + 700, 480)], '#9a3a24', 12)
    ctx.rectangle(hx, 690, 640, 40); ctx.set_source_rgba(*hexc('#8a5a3a')); ctx.fill()
    for k in range(6): ctx.rectangle(hx + 30 + k*118, 520, 18, 175); shade(ctx, '#6a3a1a', hx + 30 + k*118, hx + 48 + k*118); ctx.fill()
    ctx.rectangle(hx + 260, 540, 120, 155); ctx.set_source_rgba(*hexc('#4a2a14')); ctx.fill()
    for k in range(2): rrect(ctx, hx + 80 + k*400, 560, 90, 80, 6); ctx.set_source_rgba(*hexc('#3a2210')); ctx.fill()
    # yard
    ctx.rectangle(0, 720, W, H - 720); ctx.set_source(lin(ctx, 0, 720, 0, H, [(0, '#c89a6a'), (1, '#8a5a3a')])); ctx.fill()
    rnd = random.Random(5)
    for k in range(90):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(730, H), rnd.uniform(2, 5), 0, 2*math.pi); ctx.set_source_rgba(0.35, 0.2, 0.1, 0.25); ctx.fill()
    for x in (120, 420, 1500):
        for k in range(7): ctx.move_to(x + k*10, 1000); ctx.curve_to(x + k*10 - 10, 960, x + k*12, 940, x + k*14 - 30, 920); ctx.set_source_rgba(0.25, 0.5, 0.2, 0.9); ctx.set_line_width(4); ctx.stroke()
    # the well: laterite cylinder (front face) with rim
    x0, x1 = WELL_X - 230, WELL_X + 230; top = WELL_TOP; bot = 930
    ellipse(ctx, WELL_X, bot + 10, 260, 40); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    ctx.save(); ctx.rectangle(x0, top, x1 - x0, bot - top); ctx.clip()
    laterite_blocks(ctx, x0, top, x1, bot, 7)
    ctx.rectangle(x0, top, x1 - x0, bot - top); ctx.set_source(lin(ctx, x0, 0, x1, 0, [(0, (0, 0, 0, 0.35)), (0.4, (0, 0, 0, 0)), (1, (0, 0, 0, 0.45))])); ctx.fill()
    ctx.restore()
    ellipse(ctx, WELL_X, top, 236, 52); ctx.set_source_rgba(*hexc('#c8704a')); ctx.fill()
    ellipse(ctx, WELL_X, top + 4, 196, 38); ctx.set_source(lin(ctx, 0, top - 30, 0, top + 40, [(0, '#0a0a10'), (1, '#1a2028')])); ctx.fill()
    ellipse(ctx, WELL_X, bot, 230, 40); ctx.set_source_rgba(0, 0, 0, 0)
    # wooden pulley frame
    for sx in (-200, 200): ctx.rectangle(WELL_X + sx - 12, 330, 24, top - 330 + 10); shade(ctx, '#6a4424', WELL_X + sx - 12, WELL_X + sx + 12); ctx.fill()
    ctx.rectangle(WELL_X - 230, 318, 460, 28); shade(ctx, '#7a5030', WELL_X - 230, WELL_X + 230); ctx.fill()
    ctx.arc(WELL_X, 380, 34, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#5a3a1a')); ctx.fill(); ctx.arc(WELL_X, 380, 12, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#c8a060')); ctx.fill()
    ctx.move_to(WELL_X, 346); ctx.line_to(WELL_X, 380); ctx.set_source_rgba(0.3, 0.2, 0.1, 1); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(WELL_X - 32, 380); ctx.line_to(WELL_X - 32, 640); ctx.set_source_rgba(*hexc('#c8a870')); ctx.set_line_width(5); ctx.stroke()
    # brass bucket resting on the rim
    bx = WELL_X + 150
    ctx.move_to(bx - 45, 640); ctx.line_to(bx + 45, 640); ctx.line_to(bx + 34, 700); ctx.line_to(bx - 34, 700); ctx.close_path(); shade(ctx, '#d8a83a', bx - 45, bx + 45); ctx.fill()
    ctx.arc(bx, 640, 40, math.pi, 0); ctx.set_source_rgba(0.5, 0.35, 0.1, 1); ctx.set_line_width(4); ctx.stroke()
    # coconut tree close left
    green_palm(ctx, 180, 1060, 1.25, -0.05)
    ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, H/2, 500, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0, 0, 0.25))])); ctx.fill()

def wellcut(ctx):
    # sky strip + yard at the top, earth cross-section below with the stone shaft
    ctx.set_source(lin(ctx, 0, 0, 0, CUT_TOP, [(0, '#9ec8e0'), (1, '#e8eee0')])); ctx.paint()
    hills(ctx, CUT_TOP - 20, 70, '#7fa69a', 41, 200)
    ctx.rectangle(0, CUT_TOP - 10, W, H); ctx.set_source(lin(ctx, 0, CUT_TOP, 0, H, [(0, '#8a5a36'), (0.5, '#6a4026'), (1, '#3a2214')])); ctx.fill()
    rnd = random.Random(3)
    for k in range(260):
        x = rnd.uniform(0, W); y = rnd.uniform(CUT_TOP + 20, H)
        ctx.arc(x, y, rnd.uniform(2, 9), 0, 2*math.pi); ctx.set_source_rgba(0.2, 0.1, 0.05, rnd.uniform(0.15, 0.4)); ctx.fill()
    for k in range(6):
        y = CUT_TOP + 120 + k*140
        ctx.move_to(0, y); ctx.curve_to(500, y + 20, 1300, y - 20, W, y + 10); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(0, CUT_TOP - 10, W, 26); ctx.set_source_rgba(*hexc('#5a8a3a')); ctx.fill()
    # stone lining
    for (a, b) in ((CUT_X0 - 70, CUT_X0), (CUT_X1, CUT_X1 + 70)):
        ctx.save(); ctx.rectangle(a, CUT_TOP - 60, b - a, CUT_BOT - CUT_TOP + 80); ctx.clip()
        laterite_blocks(ctx, a, CUT_TOP - 60, b, CUT_BOT + 20, int(a), bw=70, bh=30); ctx.restore()
    # shaft interior (dark, lighter at top)
    ctx.rectangle(CUT_X0, CUT_TOP - 10, CUT_X1 - CUT_X0, CUT_BOT - CUT_TOP + 10)
    ctx.set_source(lin(ctx, 0, CUT_TOP, 0, CUT_BOT, [(0, '#5a5a62'), (0.4, '#26262e'), (1, '#0c0c14')])); ctx.fill()
    for k in range(40):
        y = CUT_TOP + k*20
        ctx.move_to(CUT_X0, y); ctx.line_to(CUT_X0 + 18, y + 6); ctx.move_to(CUT_X1, y + 8); ctx.line_to(CUT_X1 - 18, y + 14)
        ctx.set_source_rgba(1, 1, 1, 0.05); ctx.set_line_width(3); ctx.stroke()
    # moss streaks
    for k in range(14):
        x = random.Random(k).choice((CUT_X0 + 4, CUT_X1 - 10)); y = CUT_TOP + 300 + k*45
        ctx.rectangle(x, y, 6, 50); ctx.set_source_rgba(0.25, 0.5, 0.2, 0.5); ctx.fill()
    # water at the bottom
    ctx.rectangle(CUT_X0, CUT_BOT - 30, CUT_X1 - CUT_X0, 30); ctx.set_source(lin(ctx, 0, CUT_BOT - 30, 0, CUT_BOT, [(0, '#3a7a9a'), (1, '#1a3a4a')])); ctx.fill()
    ctx.move_to(CUT_X0, CUT_BOT - 30); ctx.line_to(CUT_X1, CUT_BOT - 30); ctx.set_source_rgba(0.7, 0.9, 1, 0.6); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, H/2, 500, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0, 0, 0.3))])); ctx.fill()

rbgs.BUILDERS['well'] = well
rbgs.BUILDERS['wellcut'] = wellcut

if __name__ == '__main__':
    import cairo
    for n in ('well', 'wellcut'):
        s = rbgs.get(n); small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 960, 540); c = cairo.Context(small); c.scale(0.25, 0.25); c.set_source_surface(s); c.paint()
        small.write_to_png(f'/home/claude/riddles2/bg_{n}.png')
