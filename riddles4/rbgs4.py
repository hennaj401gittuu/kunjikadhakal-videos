"""Hard Malayalam Riddles #4 extra backgrounds, registered into rbgs.BUILDERS:
'bridge' (Ashtamudi lake at golden hour: long steel truss railway bridge on piers, lake, far coconut shore, canoe),
'munnar' (Munnar tea hills: misty layered hills, tea bush rows, winding path up to a hilltop TEA FACTORY),
'quiz' (TV quiz show stage at night: purple backdrop, spotlights, LED strips, big BHAGYAPETTI-free sign 'LUCKY BOX')."""
import math, random, sys
sys.path.insert(0, '/home/claude/riddles'); sys.path.insert(0, '/home/claude/riddles2'); sys.path.insert(0, '/home/claude/riddles3'); sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/detective')
import rbgs, rbgs2, rbgs3
from rbgs import hills, cloud, green_palm, W, H
from chars import hexc, mix, lt, dk, shade, vshade, ellipse, rrect, outline
from bgs import lin, rad, glow, palm
from wd import text

BR_Y = 520          # rail top on the bridge
BR_X0, BR_X1 = 260, 1660   # bridge ends (400 m)
LAKE = 600
def bridge(ctx):
    ctx.set_source(lin(ctx, 0, 0, 0, LAKE, [(0, '#5a7ac8'), (0.6, '#f0b080'), (1, '#ffd8a0')])); ctx.paint()
    glow(ctx, 1500, 470, 380, (1, 0.85, 0.5), 0.6)
    ctx.arc(1500, 470, 60, 0, 2*math.pi); ctx.set_source_rgba(1, 0.92, 0.7, 1); ctx.fill()
    cloud(ctx, 300, 130, 1.0, 0.5, (1, 0.9, 0.9)); cloud(ctx, 1100, 90, 0.8, 0.45, (1, 0.9, 0.9))
    hills(ctx, 590, 40, '#7a6a8a', 4, 140)
    # far shore palms
    ctx.rectangle(0, 575, W, 30); ctx.set_source_rgba(*hexc('#3a4a3a')); ctx.fill()
    for k in range(26): palm(ctx, 20 + k*75 + (k % 3)*12, 590, 0.32 + 0.08*(k % 3), '#2a3a30', 0.05*(k % 2))
    # lake
    ctx.rectangle(0, LAKE, W, H - LAKE); ctx.set_source(lin(ctx, 0, LAKE, 0, H, [(0, '#e8a878'), (0.25, '#5a7ab0'), (1, '#1e3a6a')])); ctx.fill()
    rnd = random.Random(7)
    for k in range(70):
        y = LAKE + 10 + rnd.uniform(0, 470); w = rnd.uniform(30, 160)*(0.5 + (y - LAKE)/470)
        x = rnd.uniform(0, W); ctx.rectangle(x, y, w, 3); ctx.set_source_rgba(1, 0.9, 0.75, 0.25); ctx.fill()
    ctx.rectangle(1460, LAKE, 80, 480); ctx.set_source(lin(ctx, 0, LAKE, 0, H, [(0, (1, 0.9, 0.6, 0.55)), (1, (1, 0.9, 0.6, 0))])); ctx.fill()
    # banks with approach embankment
    for (x0, d) in ((0, 1), (W, -1)):
        ctx.move_to(x0, 470); ctx.line_to(x0 + d*290, 530); ctx.line_to(x0 + d*360, 700); ctx.line_to(x0, 760); ctx.close_path()
        ctx.set_source(lin(ctx, 0, 470, 0, 760, [(0, '#6a8a4a'), (1, '#3a4a2a')])); ctx.fill()
        for k in range(3): green_palm(ctx, x0 + d*(60 + k*80), 560 + k*30, 0.42 - k*0.05, 0.05)
    # piers
    for k in range(8):
        x = BR_X0 + 40 + k*(BR_X1 - BR_X0 - 80)/7
        ctx.rectangle(x - 22, BR_Y + 40, 44, 330); shade(ctx, '#b8b0a0', x - 22, x + 22, 0.1, 0.3); ctx.fill()
        ellipse(ctx, x, BR_Y + 370, 46, 10); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill()
    # deck + rails
    ctx.rectangle(0, BR_Y, W, 44); ctx.set_source(lin(ctx, 0, BR_Y, 0, BR_Y + 44, [(0, '#5a5a62'), (1, '#2a2a30')])); ctx.fill()
    ctx.rectangle(0, BR_Y - 6, W, 6); ctx.set_source_rgba(*hexc('#9a9aa4')); ctx.fill()
    # steel truss spans
    nsp = 4; spw = (BR_X1 - BR_X0)/nsp
    for s in range(nsp):
        x0 = BR_X0 + s*spw; x1 = x0 + spw; top = BR_Y - 170
        ctx.set_source_rgba(*hexc('#3a4a6a')); ctx.set_line_width(12)
        ctx.move_to(x0, BR_Y); ctx.line_to(x0 + 40, top); ctx.line_to(x1 - 40, top); ctx.line_to(x1, BR_Y); ctx.stroke()
        ctx.set_line_width(6)
        n = 6
        for j in range(n):
            xa = x0 + 40 + j*(spw - 80)/n; xb = xa + (spw - 80)/n
            ctx.move_to(xa, top); ctx.line_to(xb, BR_Y); ctx.move_to(xb, top); ctx.line_to(xa, BR_Y); ctx.stroke()
        ctx.set_source_rgba(1, 1, 1, 0.15); ctx.set_line_width(3); ctx.move_to(x0 + 40, top - 4); ctx.line_to(x1 - 40, top - 4); ctx.stroke()
    ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, H/2, 500, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0, 0, 0.3))])); ctx.fill()

FACTORY = (1560, 250)
PATH = [(160, 1000), (520, 900), (300, 780), (760, 680), (560, 560), (1020, 470), (900, 380), (1380, 300), (1560, 280)]
def tea_rows(ctx, y0, y1, col, seed, amp=40):
    rnd = random.Random(seed)
    for k in range(int((y1 - y0)/26)):
        y = y0 + k*26
        ctx.move_to(0, y)
        for x in range(0, W + 60, 60): ctx.line_to(x, y + amp*math.sin(x/300 + seed + k*0.12))
        ctx.set_source_rgba(*hexc(dk(col, 0.25), 0.6)); ctx.set_line_width(10); ctx.stroke()
        for x in range(0, W, 38):
            ellipse(ctx, x + rnd.uniform(-6, 6), y + amp*math.sin(x/300 + seed + k*0.12) - 6, 22, 11)
            ctx.set_source_rgba(*hexc(lt(col, rnd.uniform(0, 0.15)))); ctx.fill()

def munnar(ctx):
    ctx.set_source(lin(ctx, 0, 0, 0, 500, [(0, '#7ab0e0'), (1, '#e8f0f0')])); ctx.paint()
    cloud(ctx, 200, 120, 1.2, 0.8); cloud(ctx, 1200, 90, 1.0, 0.75)
    hills(ctx, 330, 160, '#8aa8a8', 11, 260); hills(ctx, 420, 120, '#6a9a80', 12, 220)
    # mist band
    ctx.rectangle(0, 330, W, 120); ctx.set_source(lin(ctx, 0, 330, 0, 450, [(0, (1, 1, 1, 0)), (0.5, (1, 1, 1, 0.55)), (1, (1, 1, 1, 0))])); ctx.fill()
    # main tea hill
    ctx.move_to(0, H); ctx.line_to(0, 560); ctx.curve_to(500, 420, 1100, 260, 1700, 230); ctx.line_to(W, 240); ctx.line_to(W, H); ctx.close_path()
    ctx.set_source(lin(ctx, 0, 230, 0, H, [(0, '#5aa84a'), (1, '#2a6a2a')])); ctx.fill()
    ctx.save(); ctx.move_to(0, H); ctx.line_to(0, 560); ctx.curve_to(500, 420, 1100, 260, 1700, 230); ctx.line_to(W, 240); ctx.line_to(W, H); ctx.close_path(); ctx.clip()
    tea_rows(ctx, 260, H, '#4a9a3a', 3)
    ctx.restore()
    # path
    ctx.move_to(*PATH[0])
    for p in PATH[1:]: ctx.line_to(*p)
    ctx.set_source_rgba(*hexc('#c89a6a')); ctx.set_line_width(34); ctx.set_line_join(1); ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(*PATH[0])
    for p in PATH[1:]: ctx.line_to(*p)
    ctx.set_source_rgba(*hexc('#e0b888')); ctx.set_line_width(18); ctx.stroke()
    # silver oak trees
    for (x, y, s) in ((380, 640, 0.9), (1180, 430, 0.7), (1720, 520, 0.8), (90, 820, 1.1)):
        ctx.rectangle(x - 5*s, y - 260*s, 10*s, 260*s); ctx.set_source_rgba(*hexc('#5a4a3a')); ctx.fill()
        for k in range(4): ellipse(ctx, x, y - 230*s + k*50*s, 60*s - k*6*s, 26*s); ctx.set_source_rgba(*hexc('#3a6a4a', 0.95)); ctx.fill()
    # factory on top
    fx, fy = FACTORY
    ctx.rectangle(fx - 160, fy - 120, 320, 130); shade(ctx, '#f0ece0', fx - 160, fx + 160, 0.05, 0.25); ctx.fill()
    ctx.move_to(fx - 180, fy - 110); ctx.line_to(fx, fy - 200); ctx.line_to(fx + 180, fy - 110); ctx.close_path(); shade(ctx, '#b83a2a', fx - 180, fx + 180); ctx.fill()
    for k in range(5): ctx.rectangle(fx - 140 + k*60, fy - 80, 34, 44); ctx.set_source_rgba(*hexc('#3a4a6a')); ctx.fill()
    ctx.rectangle(fx + 100, fy - 260, 30, 130); ctx.set_source_rgba(*hexc('#8a8a8a')); ctx.fill()
    rrect(ctx, fx - 120, fy - 165, 240, 40, 8); ctx.set_source_rgba(*hexc('#1a3a2a')); ctx.fill()
    text(ctx, 'TEA FACTORY', fx, fy - 135, 26, '#ffe8a0')
    ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, H/2, 500, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0, 0, 0.28))])); ctx.fill()

BOX_X = [640, 960, 1280]; BOX_Y = 900
def quiz(ctx):
    ctx.set_source(lin(ctx, 0, 0, 0, H, [(0, '#1a0e3a'), (1, '#070418')])); ctx.paint()
    # curved backdrop with LED arcs
    for k in range(6):
        r = 420 + k*90
        ctx.arc(W/2, 820, r, math.pi*1.08, math.pi*1.92); ctx.set_source_rgba(*hexc(['#7a3ad8', '#3a6ae8', '#e83a9a'][k % 3], 0.35 - k*0.04)); ctx.set_line_width(10); ctx.stroke()
    for k in range(40):
        a = math.pi*1.05 + k*(0.9*math.pi)/39; ctx.arc(W/2 + 980*math.cos(a), 820 + 980*math.sin(a), 7, 0, 2*math.pi); ctx.set_source_rgba(1, 0.9, 0.5, 0.9); ctx.fill()
    # sign
    rrect(ctx, W/2 - 330, 120, 660, 130, 30); ctx.set_source(lin(ctx, 0, 120, 0, 250, [(0, '#ffd23f'), (1, '#e89a1a')])); ctx.fill()
    rrect(ctx, W/2 - 330, 120, 660, 130, 30); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(6); ctx.stroke()
    text(ctx, 'LUCKY BOX', W/2, 210, 86, '#5a1a0a')
    # spotlights
    for (x, a) in ((200, 0.4), (1720, -0.4)):
        ctx.move_to(x, 0); ctx.line_to(x + 300*math.sin(a) + 260, H); ctx.line_to(x + 300*math.sin(a) - 260, H); ctx.close_path()
        ctx.set_source(lin(ctx, 0, 0, 0, H, [(0, (1, 1, 0.9, 0.25)), (1, (1, 1, 0.9, 0))])); ctx.fill()
    # stage floor
    ctx.rectangle(0, 860, W, 220); ctx.set_source(lin(ctx, 0, 860, 0, H, [(0, '#3a2a5a'), (1, '#120a24')])); ctx.fill()
    ellipse(ctx, W/2, 960, 760, 90); ctx.set_source_rgba(1, 0.85, 0.4, 0.12); ctx.fill()
    for k in range(9): ctx.rectangle(k*240, 860, 6, 220); ctx.set_source_rgba(1, 1, 1, 0.05); ctx.fill()
    # podiums for host and player
    for x, col in ((260, '#2a6ae8'), (1660, '#e83a9a')):
        ctx.move_to(x - 110, 1080); ctx.line_to(x - 90, 860); ctx.line_to(x + 90, 860); ctx.line_to(x + 110, 1080); ctx.close_path()
        ctx.set_source(lin(ctx, x - 110, 0, x + 110, 0, [(0, dk(col, 0.3)), (0.5, col), (1, dk(col, 0.4))])); ctx.fill()
    ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, H/2, 500, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0, 0, 0.35))])); ctx.fill()

rbgs.BUILDERS['bridge'] = bridge
rbgs.BUILDERS['munnar'] = munnar
rbgs.BUILDERS['quiz'] = quiz

if __name__ == '__main__':
    import cairo
    for n in ('bridge', 'munnar', 'quiz'):
        s = rbgs.get(n); small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 960, 540); c = cairo.Context(small); c.scale(0.25, 0.25); c.set_source_surface(s); c.paint()
        small.write_to_png(f'/home/claude/riddles4/bg_{n}.png')
