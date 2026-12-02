"""Hard Malayalam Riddles #3 extra backgrounds, registered into rbgs.BUILDERS:
'room' (Babu's bedroom at night: deep purple-blue, moonlit window, wooden almirah with an open drawer, cot, wall clock),
'kitchen' (wedding-sadya cooking shed at night: tin roof, hanging bulbs, brick hearths, stacked banana leaves, firewood)."""
import math, random, sys
sys.path.insert(0, '/home/claude/riddles'); sys.path.insert(0, '/home/claude/riddles2')
import rbgs, rbgs2
from rbgs import hills, cloud, green_palm, W, H
from chars import hexc, mix, lt, dk, shade, vshade, ellipse, rrect, outline
from bgs import lin, rad, glow

DRAWER = (1240, 640, 360, 130)       # x, y, w, h of the open drawer front (room)
FLOOR_R = 900
def room(ctx):
    ctx.rectangle(0, 0, W, H); ctx.set_source(lin(ctx, 0, 0, 0, FLOOR_R, [(0, '#2a2656'), (1, '#3c3470')])); ctx.fill()
    # wall paint texture
    rnd = random.Random(3)
    for k in range(140):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(0, FLOOR_R), rnd.uniform(2, 6), 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.025); ctx.fill()
    # skirting + floor (red oxide)
    ctx.rectangle(0, FLOOR_R, W, H - FLOOR_R); ctx.set_source(lin(ctx, 0, FLOOR_R, 0, H, [(0, '#5a2a2a'), (1, '#2a1010')])); ctx.fill()
    ctx.rectangle(0, FLOOR_R - 18, W, 18); ctx.set_source_rgba(*hexc('#1e1a3a')); ctx.fill()
    for k in range(8):
        ctx.move_to(0, FLOOR_R + 20 + k*k*3); ctx.line_to(W, FLOOR_R + 20 + k*k*3); ctx.set_source_rgba(1, 1, 1, 0.03); ctx.set_line_width(2); ctx.stroke()
    # window with moon + coconut palms silhouette
    wx, wy, ww, wh = 260, 170, 420, 420
    rrect(ctx, wx - 24, wy - 24, ww + 48, wh + 48, 10); ctx.set_source_rgba(*hexc('#4a2e1a')); ctx.fill()
    ctx.rectangle(wx, wy, ww, wh); ctx.set_source(lin(ctx, 0, wy, 0, wy + wh, [(0, '#0e1838'), (1, '#2a3a6a')])); ctx.fill()
    ctx.save(); ctx.rectangle(wx, wy, ww, wh); ctx.clip()
    glow(ctx, wx + 290, wy + 120, 140, (0.9, 0.95, 1), 0.35)
    ctx.arc(wx + 290, wy + 120, 52, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f4f0d8')); ctx.fill()
    for k in range(25):
        ctx.arc(rnd.uniform(wx, wx + ww), rnd.uniform(wy, wy + 200), 2, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
    hills(ctx, wy + wh - 90, 25, '#0a1228', 5, 80)
    for (x, s) in ((wx + 80, 0.55), (wx + 330, 0.45)):
        ctx.save(); green_palm(ctx, x, wy + wh, s); ctx.restore()
    ctx.set_source_rgba(0.02, 0.04, 0.1, 0.55); ctx.rectangle(wx, wy, ww, wh); ctx.fill()
    ctx.restore()
    for k in range(1, 4):
        ctx.rectangle(wx + k*ww/4 - 4, wy, 8, wh); ctx.set_source_rgba(*hexc('#3a2414')); ctx.fill()
    ctx.rectangle(wx, wy + wh/2 - 5, ww, 10); ctx.fill()
    # moonlight shaft on the floor
    ctx.move_to(wx, wy + wh); ctx.line_to(wx + ww, wy + wh); ctx.line_to(wx + ww + 420, H); ctx.line_to(wx + 140, H); ctx.close_path()
    ctx.set_source(lin(ctx, 0, wy + wh, 0, H, [(0, (0.7, 0.8, 1, 0.12)), (1, (0.7, 0.8, 1, 0.02))])); ctx.fill()
    # wall clock
    ctx.arc(860, 220, 70, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#6a4a2a')); ctx.fill()
    ctx.arc(860, 220, 58, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e8e0c8')); ctx.fill()
    ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.set_line_width(6); ctx.move_to(860, 220); ctx.line_to(860, 178); ctx.stroke()
    ctx.set_line_width(4); ctx.move_to(860, 220); ctx.line_to(892, 236); ctx.stroke()
    # wooden almirah (wardrobe) with an open drawer
    ax, ay, aw, ah = 1180, 170, 480, 730
    ctx.rectangle(ax + 18, ay + 18, aw, ah); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    ctx.rectangle(ax, ay, aw, ah); ctx.set_source(lin(ctx, ax, 0, ax + aw, 0, [(0, '#7a4a26'), (0.5, '#9a6234'), (1, '#5a3418')])); ctx.fill()
    for dx in (0, aw/2):
        rrect(ctx, ax + dx + 24, ay + 24, aw/2 - 48, 400, 8); ctx.set_source_rgba(*hexc('#6a3e1e')); ctx.fill()
        rrect(ctx, ax + dx + 44, ay + 44, aw/2 - 88, 360, 6); ctx.set_source_rgba(1, 1, 1, 0.05); ctx.fill()
    for hx in (ax + aw/2 - 40, ax + aw/2 + 30):
        rrect(ctx, hx, ay + 200, 10, 60, 4); ctx.set_source_rgba(*hexc('#d8b060')); ctx.fill()
    # drawer box pulled out (dark inside)
    dx, dy, dw, dh = DRAWER
    ctx.move_to(dx - 30, dy); ctx.line_to(dx + dw + 30, dy); ctx.line_to(dx + dw, dy - 70); ctx.line_to(dx, dy - 70); ctx.close_path()
    ctx.set_source_rgba(*hexc('#2a1608')); ctx.fill()
    ctx.rectangle(dx - 30, dy, dw + 60, dh); ctx.set_source(lin(ctx, 0, dy, 0, dy + dh, [(0, '#a86a38'), (1, '#6a3e1e')])); ctx.fill()
    rrect(ctx, dx + dw/2 - 50, dy + dh/2 - 10, 100, 20, 8); ctx.set_source_rgba(*hexc('#d8b060')); ctx.fill()
    rrect(ctx, ax + 30, ay + ah - 150, aw - 60, 110, 8); ctx.set_source_rgba(*hexc('#6a3e1e')); ctx.fill()
    # cot on the left
    ctx.rectangle(80, 760, 560, 60); ctx.set_source_rgba(*hexc('#e8e4f0')); ctx.fill()
    ctx.rectangle(80, 820, 560, 40); ctx.set_source_rgba(*hexc('#5a3418')); ctx.fill()
    for x in (90, 610): ctx.rectangle(x, 820, 24, 120); ctx.set_source_rgba(*hexc('#4a2a12')); ctx.fill()
    rrect(ctx, 100, 720, 160, 60, 24); ctx.set_source_rgba(*hexc('#f4f0fa')); ctx.fill()
    # night tint + vignette
    ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, H/2, 500, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0, 0, 0.4))])); ctx.fill()

POT_Y = 820
POT_X = [250 + k*205 for k in range(8)]
def kitchen(ctx):
    # night sky beyond the open shed
    ctx.rectangle(0, 0, W, H); ctx.set_source(lin(ctx, 0, 0, 0, 600, [(0, '#0e1030'), (1, '#2a2050')])); ctx.fill()
    rnd = random.Random(8)
    for k in range(60):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(140, 420), 2, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill()
    hills(ctx, 520, 30, '#121a34', 2, 140)
    for (x, s) in ((140, 0.7), (520, 0.55), (1500, 0.65), (1800, 0.6)): green_palm(ctx, x, 600, s)
    ctx.rectangle(0, 170, W, 470); ctx.set_source_rgba(0.02, 0.02, 0.08, 0.6); ctx.fill()
    # tin roof
    ctx.move_to(-20, 150); ctx.line_to(W + 20, 150); ctx.line_to(W + 20, 0); ctx.line_to(-20, 0); ctx.close_path()
    ctx.set_source(lin(ctx, 0, 0, 0, 150, [(0, '#4a5058'), (1, '#7a8088')])); ctx.fill()
    for k in range(40): ctx.rectangle(k*50, 0, 6, 150); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
    ctx.rectangle(-20, 150, W + 40, 26); ctx.set_source_rgba(*hexc('#5a3a1e')); ctx.fill()
    for x in (60, 980, 1860):
        ctx.rectangle(x - 16, 170, 32, 600); ctx.set_source(lin(ctx, x - 16, 0, x + 16, 0, [(0, '#7a4a24'), (1, '#4a2a12')])); ctx.fill()
    # hanging bulbs + warm glow
    for x in (420, 960, 1500):
        ctx.move_to(x, 176); ctx.line_to(x, 260); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.set_line_width(3); ctx.stroke()
        glow(ctx, x, 280, 420, (1, 0.8, 0.45), 0.35)
        ctx.arc(x, 280, 18, 0, 2*math.pi); ctx.set_source_rgba(1, 0.95, 0.7, 1); ctx.fill()
    # back wall (half brick) + stacked banana leaves + firewood
    ctx.rectangle(0, 600, W, 170); ctx.set_source(lin(ctx, 0, 600, 0, 770, [(0, '#8a4a30'), (1, '#6a3420')])); ctx.fill()
    for r in range(5):
        for c in range(40):
            ctx.rectangle(c*52 + (r % 2)*26, 604 + r*34, 48, 30); ctx.set_source_rgba(1, 0.8, 0.6, 0.06 + 0.04*((r + c) % 2)); ctx.fill()
    for k in range(9):
        ctx.save(); ctx.translate(120 + (k % 3)*30, 760 - (k // 3)*26); rrect(ctx, -80, -12, 160, 24, 10)
        ctx.set_source_rgba(*hexc('#6a4224' if k % 2 else '#7a5230')); ctx.fill(); ctx.restore()
    # floor
    ctx.rectangle(0, 770, W, H - 770); ctx.set_source(lin(ctx, 0, 770, 0, H, [(0, '#5a4a3a'), (1, '#2a221a')])); ctx.fill()
    # brick hearth platform for the 8 pots
    rrect(ctx, 120, POT_Y - 10, 1680, 120, 12); ctx.set_source(lin(ctx, 0, POT_Y, 0, POT_Y + 110, [(0, '#9a5236'), (1, '#6a3020')])); ctx.fill()
    for k in range(8):
        x = POT_X[k]
        rrect(ctx, x - 70, POT_Y + 30, 140, 60, 10); ctx.set_source_rgba(0.1, 0.03, 0.02, 1); ctx.fill()
        glow(ctx, x, POT_Y + 70, 70, (1, 0.5, 0.1), 0.5)
        for j in range(3):
            ctx.move_to(x - 40 + j*40, POT_Y + 85); ctx.curve_to(x - 50 + j*40, POT_Y + 55, x - 30 + j*40, POT_Y + 50, x - 40 + j*40, POT_Y + 35)
            ctx.curve_to(x - 20 + j*40, POT_Y + 55, x - 25 + j*40, POT_Y + 70, x - 40 + j*40, POT_Y + 85)
            ctx.set_source_rgba(1, 0.6 + 0.1*j, 0.15, 0.9); ctx.fill()
    ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, H/2, 600, 1250, [(0, (0, 0, 0, 0)), (1, (0, 0, 0, 0.35))])); ctx.fill()

rbgs.BUILDERS['room'] = room
rbgs.BUILDERS['kitchen'] = kitchen

if __name__ == '__main__':
    import cairo
    for n in ('room', 'kitchen'):
        s = rbgs.get(n); small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 960, 540); c = cairo.Context(small); c.scale(0.25, 0.25); c.set_source_surface(s); c.paint()
        small.write_to_png(f'/home/claude/riddles3/bg_{n}.png')
