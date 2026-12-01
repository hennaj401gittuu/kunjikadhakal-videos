"""Detective Arjun ep 3 backgrounds: Kottayam govt school at night in rain (football ground, sports shed, lit music room),
headmaster's office (lit / dark), sports shed interior, school gate with tea cart, music room. Registered into bgs.BUILDERS (2x cached)."""
import math, random, cairo, sys
sys.path.append('/home/claude/det')
from chars import hexc, mix, lt, dk, shade, vshade, ellipse, rrect, outline, human, ANU, MEENU
import bgs
from bgs import lin, rad, glow, palm, tiles_roof, window_lit, W, H
from wd import text

OFF_FLOOR = 1000     # office / shed / music floor line
EXT_FLOOR = 1040     # football ground line for people
WIN = (1250, 250, 470, 430)   # office window x, y, w, h
CAB = (330, 300, 420, 620)    # trophy cabinet x, y, w, h (bottom = 920)

def night_sky(ctx, h=700, top='#04060e', bot='#1c2140'):
    ctx.set_source(lin(ctx, 0, 0, 0, h, [(0, top), (1, bot)])); ctx.paint()
    rnd = random.Random(11)
    for k in range(16):
        cx, cy = rnd.uniform(-100, W + 100), rnd.uniform(30, 330)
        for j in range(6): ellipse(ctx, cx + (j - 3)*70, cy + (j % 2)*22, 140, 44); ctx.set_source_rgba(0.25, 0.28, 0.42, 0.10); ctx.fill()

def arch_row(ctx, x0, x1, y, h, n, col, lit_idx=()):
    """verandah with round arches on pillars"""
    w = (x1 - x0)/n
    ctx.rectangle(x0, y, x1 - x0, h); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, dk(col, 0.55)), (1, dk(col, 0.72))])); ctx.fill()
    for k in range(n):
        ax = x0 + k*w
        if k in lit_idx:
            ctx.rectangle(ax + 14, y + 30, w - 28, h - 30); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#ffd890'), (1, '#e8a040')])); ctx.fill()
        # pillar
        ctx.rectangle(ax - 9, y, 18, h); ctx.set_source(lin(ctx, ax - 9, 0, ax + 9, 0, [(0, lt(col, 0.05)), (1, dk(col, 0.25))])); ctx.fill()
        # arch spandrel
        ctx.move_to(ax, y); ctx.line_to(ax + w, y); ctx.line_to(ax + w, y + 34); ctx.curve_to(ax + w, y + 4, ax, y + 4, ax, y + 34); ctx.close_path()
        ctx.set_source(lin(ctx, 0, y, 0, y + 34, [(0, col), (1, dk(col, 0.1))])); ctx.fill()
    ctx.rectangle(x1 - 9, y, 18, h); ctx.set_source_rgba(*hexc(dk(col, 0.2))); ctx.fill()
    # parapet rail
    ctx.rectangle(x0, y + h - 46, x1 - x0, 46); ctx.set_source(lin(ctx, 0, y + h - 46, 0, y + h, [(0, col), (1, dk(col, 0.25))])); ctx.fill()
    for k in range(int((x1 - x0)/26)):
        ctx.rectangle(x0 + k*26 + 8, y + h - 38, 10, 30); ctx.set_source_rgba(*hexc(dk(col, 0.4))); ctx.fill()

def goalpost(ctx, x, y, s=1.0, col=(0.92, 0.92, 0.95)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_source_rgba(*col, 0.25); ctx.set_line_width(1.5)
    for k in range(12): ctx.move_to(-150 + k*25, -230); ctx.line_to(-120 + k*25, -20)
    for k in range(9): ctx.move_to(-150, -230 + k*25); ctx.line_to(150, -230 + k*25)
    ctx.stroke()
    ctx.set_source_rgba(*col, 1); ctx.set_line_width(12)
    ctx.move_to(-170, 0); ctx.line_to(-170, -250); ctx.line_to(170, -250); ctx.line_to(170, 0); ctx.stroke()
    ctx.restore()

def school(lit=True):
    def d(ctx):
        night_sky(ctx, 760)
        for (x, s) in ((70, 1.05), (1850, 1.0), (1650, 0.8)): palm(ctx, x, 700, s, '#080c18', 0.1)
        # main building (two storeys)
        bx0, bx1, by = 260, 1520, 330
        col = '#d8c8a0'
        ctx.rectangle(bx0, by, bx1 - bx0, 420); ctx.set_source(lin(ctx, 0, by, 0, by + 420, [(0, dk(col, 0.5)), (1, dk(col, 0.62))])); ctx.fill()
        tiles_roof(ctx, [(bx0 - 50, by + 10), (bx0 + 60, by - 110), (bx1 - 60, by - 110), (bx1 + 50, by + 10)], '#5a2216', 10)
        arch_row(ctx, bx0 + 20, bx1 - 20, by + 30, 170, 12, '#c8b48a', lit_idx=(8, 9) if lit else ())
        arch_row(ctx, bx0 + 20, bx1 - 20, by + 230, 190, 12, '#c8b48a', lit_idx=())
        ctx.rectangle(bx0, by + 205, bx1 - bx0, 22); ctx.set_source_rgba(*hexc('#7a2a1e')); ctx.fill()
        if lit:
            for k in (8, 9): glow(ctx, bx0 + 20 + (k + 0.5)*(bx1 - bx0 - 40)/12, by + 110, 220, (1, 0.8, 0.4), 0.35)
        # office window (ground floor, left) dim + name board
        rrect(ctx, 640, by - 34, 640, 70, 10); ctx.set_source(lin(ctx, 0, by - 34, 0, by + 36, [(0, '#1e3a7a'), (1, '#122450')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
        text(ctx, 'GOVT. HIGHER SECONDARY SCHOOL', 960, by + 14, 34, '#ffe9a8')
        # champions banner
        ctx.move_to(700, by + 236); ctx.line_to(1220, by + 236); ctx.line_to(1210, by + 300); ctx.line_to(710, by + 300); ctx.close_path()
        ctx.set_source(lin(ctx, 0, by + 236, 0, by + 300, [(0, '#e83a3a'), (1, '#a8141e')])); ctx.fill()
        text(ctx, 'KALOLSAVAM CHAMPIONS!', 960, by + 282, 38, '#ffe066')
        # flag pole
        ctx.rectangle(1600, 330, 8, 700); ctx.set_source_rgba(0.75, 0.75, 0.8, 1); ctx.fill()
        # football ground (foreground)
        ctx.rectangle(0, 750, W, H - 750); ctx.set_source(lin(ctx, 0, 750, 0, H, [(0, '#1a3a22'), (1, '#0e2414')])); ctx.fill()
        rnd = random.Random(5)
        for k in range(900):
            x, y = rnd.uniform(0, W), rnd.uniform(760, H)
            ctx.move_to(x, y); ctx.line_to(x + rnd.uniform(-3, 3), y - rnd.uniform(5, 14)); ctx.set_source_rgba(0.3, 0.55, 0.3, 0.35); ctx.set_line_width(2); ctx.stroke()
        for k in range(14):   # puddles / mud
            x, y = rnd.uniform(100, W - 100), rnd.uniform(880, H - 20)
            ellipse(ctx, x, y, rnd.uniform(50, 130), rnd.uniform(10, 22)); ctx.set_source_rgba(0.28, 0.2, 0.12, 0.85); ctx.fill()
            ellipse(ctx, x - 10, y - 3, rnd.uniform(30, 70), 6); ctx.set_source_rgba(0.6, 0.7, 0.9, 0.25); ctx.fill()
        ctx.move_to(0, 905); ctx.curve_to(600, 880, 1300, 880, W, 905); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(5); ctx.stroke()
        # sports shed (right) with a bulb
        sx0, sy = 1640, 700
        ctx.rectangle(sx0, sy, 280, 250); ctx.set_source(lin(ctx, 0, sy, 0, sy + 250, [(0, '#3a3e48'), (1, '#24262e')])); ctx.fill()
        ctx.move_to(sx0 - 30, sy + 10); ctx.line_to(sx0 + 140, sy - 50); ctx.line_to(sx0 + 310, sy + 10); ctx.close_path(); ctx.set_source_rgba(*hexc('#5a6470')); ctx.fill()
        ctx.rectangle(sx0 + 40, sy + 60, 200, 190); ctx.set_source(lin(ctx, 0, sy + 60, 0, sy + 250, [(0, '#ffe2a0' if lit else '#2a2a36'), (1, '#c88a3a' if lit else '#16161e')])); ctx.fill()
        if lit: glow(ctx, sx0 + 140, sy + 90, 260, (1, 0.85, 0.5), 0.45)
        text(ctx, 'SPORTS', sx0 + 140, sy + 44, 28, '#ffffff')
        goalpost(ctx, 160, 920, 0.95)
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.05, 0.07, 0.2, 0.18); ctx.fill()
    return d

def trophy(ctx, x, y, s=1.0, t=0.0, glint=True):
    """gold rolling trophy (cup with two handles on a wooden base). (x, y) = bottom centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -80, -60, 160, 60, 6); ctx.set_source(lin(ctx, -80, 0, 80, 0, [(0, '#3a1e0e'), (0.5, '#6a3a1e'), (1, '#2a1408')])); ctx.fill()
    rrect(ctx, -50, -50, 100, 30, 4); ctx.set_source(lin(ctx, 0, -50, 0, -20, [(0, '#f8e08a'), (1, '#b88a2a')])); ctx.fill()
    gold = lambda a, b_, c, d_: lin(ctx, a, b_, c, d_, [(0, '#8a5a10'), (0.3, '#ffe890'), (0.55, '#e8b830'), (1, '#7a4a0a')])
    ctx.move_to(-46, -60); ctx.line_to(46, -60); ctx.line_to(26, -90); ctx.line_to(-26, -90); ctx.close_path(); ctx.set_source(gold(-46, 0, 46, 0)); ctx.fill()
    ctx.rectangle(-12, -150, 24, 62); ctx.set_source(gold(-12, 0, 12, 0)); ctx.fill()
    ellipse(ctx, 0, -150, 30, 10); ctx.set_source(gold(-30, 0, 30, 0)); ctx.fill()
    ctx.move_to(-95, -300); ctx.curve_to(-95, -190, -50, -150, 0, -150); ctx.curve_to(50, -150, 95, -190, 95, -300); ctx.close_path(); ctx.set_source(gold(-95, 0, 95, 0)); ctx.fill_preserve(); outline(ctx, 2, 0.35)
    ellipse(ctx, 0, -300, 95, 18); ctx.set_source(lin(ctx, 0, -318, 0, -282, [(0, '#5a3a08'), (1, '#c8962a')])); ctx.fill()
    for sd in (-1, 1):
        ctx.move_to(sd*90, -280); ctx.curve_to(sd*160, -290, sd*160, -200, sd*60, -185); ctx.set_source(gold(-160, 0, 160, 0)); ctx.set_line_width(13); ctx.stroke()
    ctx.arc(0, -225, 22, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d0203a')); ctx.fill(); ctx.arc(-6, -231, 7, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    ctx.move_to(-60, -285); ctx.curve_to(-60, -210, -35, -175, -20, -168); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(7); ctx.stroke()
    if glint:
        g = (t*0.6) % 1.0
        ctx.save(); ctx.translate(-70 + g*140, -250)
        for a in (0, math.pi/2):
            ctx.save(); ctx.rotate(a + 0.6); ctx.move_to(-22, 0); ctx.line_to(0, -3); ctx.line_to(22, 0); ctx.line_to(0, 3); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill(); ctx.restore()
        ctx.restore()
    ctx.restore()

def small_cup(ctx, x, y, s, col):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-30, -20, 60, 20); ctx.set_source_rgba(*hexc('#3a2010')); ctx.fill()
    ctx.move_to(-35, -110); ctx.curve_to(-35, -50, -10, -40, 0, -40); ctx.curve_to(10, -40, 35, -50, 35, -110); ctx.close_path()
    ctx.set_source(lin(ctx, -35, 0, 35, 0, [(0, dk(col, 0.4)), (0.4, lt(col, 0.35)), (1, dk(col, 0.4))])); ctx.fill()
    ctx.rectangle(-5, -42, 10, 22); ctx.fill(); ctx.restore()

def office(lit=True):
    def d(ctx):
        wall = '#a8c4b0'
        ctx.set_source(lin(ctx, 0, 0, 0, OFF_FLOOR, [(0, lt(wall, 0.05)), (1, dk(wall, 0.15))])); ctx.rectangle(0, 0, W, OFF_FLOOR); ctx.fill()
        ctx.rectangle(0, 560, W, OFF_FLOOR - 560); ctx.set_source(lin(ctx, 0, 560, 0, OFF_FLOOR, [(0, '#6a8a76'), (1, '#4a6a56')])); ctx.fill()  # dado
        ctx.rectangle(0, 552, W, 12); ctx.set_source_rgba(*hexc('#3a2a1a')); ctx.fill()
        # floor (red oxide)
        ctx.rectangle(0, OFF_FLOOR, W, H - OFF_FLOOR); ctx.set_source(lin(ctx, 0, OFF_FLOOR, 0, H, [(0, '#9a3a2a'), (1, '#5a1a12')])); ctx.fill()
        for k in range(-8, 14):
            ctx.move_to(960 + k*160, OFF_FLOOR); ctx.line_to(960 + k*320, H); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.set_line_width(2); ctx.stroke()
        ctx.rectangle(0, OFF_FLOOR - 4, W, 8); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
        # ceiling tube light
        rrect(ctx, 760, 40, 400, 26, 12); ctx.set_source_rgba(*hexc('#f4f8ff')); ctx.fill()
        if lit: glow(ctx, 960, 60, 700, (0.95, 1, 1), 0.25)
        # notice board (English only)
        rrect(ctx, 820, 150, 300, 200, 8); ctx.set_source(lin(ctx, 0, 150, 0, 350, [(0, '#a8783a'), (1, '#7a5222')])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
        for (x, y, w_, h_, c) in ((840, 170, 110, 80, '#ffffff'), (965, 168, 130, 60, '#ffe9a0'), (850, 265, 90, 70, '#c8e8ff'), (960, 245, 140, 90, '#ffffff')):
            ctx.save(); ctx.translate(x + w_/2, y + h_/2); ctx.rotate(random.Random(x).uniform(-0.06, 0.06)); ctx.rectangle(-w_/2, -h_/2, w_, h_); ctx.set_source_rgba(*hexc(c)); ctx.fill()
            for j in range(3): ctx.rectangle(-w_/2 + 10, -h_/2 + 14 + j*16, w_ - 20, 4); ctx.set_source_rgba(0.3, 0.3, 0.35, 0.5); ctx.fill()
            ctx.restore()
        text(ctx, 'NOTICES', 970, 140, 26, '#2a3a30')
        # framed school photo / certificate
        rrect(ctx, 1140, 130, 70, 90, 4); ctx.set_source_rgba(*hexc('#5a3a1a')); ctx.fill(); ctx.rectangle(1148, 138, 54, 74); ctx.set_source_rgba(*hexc('#f4ead0')); ctx.fill()
        # desk with nameplate
        dx, dy = 840, 770
        rrect(ctx, dx, dy, 520, 40, 6); ctx.set_source(lin(ctx, 0, dy, 0, dy + 40, [(0, '#8a5228'), (1, '#5a3014')])); ctx.fill()
        ctx.rectangle(dx + 20, dy + 40, 150, OFF_FLOOR - dy - 40); ctx.rectangle(dx + 350, dy + 40, 150, OFF_FLOOR - dy - 40)
        ctx.set_source(lin(ctx, dx, 0, dx + 520, 0, [(0, '#6a3a1a'), (1, '#4a2410')])); ctx.fill()
        for k in range(3): rrect(ctx, dx + 40, dy + 60 + k*55, 110, 40, 4); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(3); ctx.stroke()
        ctx.move_to(dx + 280, dy); ctx.line_to(dx + 300, dy - 50); ctx.line_to(dx + 500, dy - 50); ctx.line_to(dx + 520, dy); ctx.close_path(); ctx.set_source_rgba(*hexc('#1a1a22')); ctx.fill()
        text(ctx, 'HEADMASTER', dx + 400, dy - 14, 26, '#e8c860')
        for k in range(4): rrect(ctx, dx + 60 + k*12, dy - 30 - k*8, 160, 12, 3); ctx.set_source_rgba(*hexc(['#f4f0e0', '#c8d8f0', '#f0d8c8', '#ffffff'][k])); ctx.fill()
        # chair back
        rrect(ctx, 1000, 620, 200, 150, 20); ctx.set_source(lin(ctx, 0, 620, 0, 770, [(0, '#3a2a22'), (1, '#1a120e')])); ctx.fill()
        # small trophies shelf (right wall)
        ctx.rectangle(1760, 470, 150, 14); ctx.set_source_rgba(*hexc('#5a3216')); ctx.fill()
        for k, c in enumerate(('#c8c8d0', '#d8a050', '#c8c8d0')): small_cup(ctx, 1785 + k*48, 470, 0.45, c)
        # window frame (glass drawn dynamically)
        x, y, w_, h_ = WIN
        ctx.rectangle(x - 22, y - 22, w_ + 44, h_ + 44); ctx.set_source(lin(ctx, x, 0, x + w_, 0, [(0, '#6a3a1a'), (1, '#4a2410')])); ctx.fill()
        ctx.rectangle(x, y, w_, h_); ctx.set_source(lin(ctx, 0, y, 0, y + h_, [(0, '#060a18'), (1, '#1a2040')])); ctx.fill()
        rnd = random.Random(8)
        for k in range(6): ctx.arc(x + rnd.uniform(30, w_ - 30), y + h_ - rnd.uniform(20, 120), rnd.uniform(4, 9), 0, 2*math.pi); ctx.set_source_rgba(1, 0.85, 0.5, 0.6); ctx.fill()
        ctx.rectangle(x - 30, y + h_ + 22, w_ + 60, 20); ctx.set_source_rgba(*hexc('#5a3014')); ctx.fill()
        # cabinet body (glass + contents dynamic)
        cx, cy, cw, ch = CAB
        ctx.rectangle(cx - 16, cy - 30, cw + 32, ch + 30); ctx.set_source(lin(ctx, cx, 0, cx + cw, 0, [(0, '#6a3a1a'), (0.5, '#8a5228'), (1, '#4a2410')])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
        ctx.rectangle(cx, cy, cw, ch - 90); ctx.set_source(lin(ctx, 0, cy, 0, cy + ch, [(0, '#2a1a10'), (1, '#140a04')])); ctx.fill()
        for sy in (cy + 260, cy + 470):
            ctx.rectangle(cx, sy, cw, 12); ctx.set_source_rgba(*hexc('#6a3a1e')); ctx.fill()
        for k, c in enumerate(('#c8c8d0', '#d8a050', '#b8b8c0', '#d8a050')): small_cup(ctx, cx + 60 + k*100, cy + 470, 0.7, c)
        rrect(ctx, cx + 40, cy + ch - 70, cw - 80, 44, 6); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(3); ctx.stroke()
        ctx.rectangle(0, 0, W, H); ctx.set_source(rad(960, 300, 300, 1300, [(0, (0, 0, 0, 0)), (1, (0, 0, 0, 0.3))])); ctx.fill()
    return d

def office_dark():
    def d(ctx):
        office(True)(ctx)
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.02, 0.03, 0.1, 0.78); ctx.fill()
        x, y, w_, h_ = WIN
        glow(ctx, x + w_/2, y + h_/2, 500, (0.35, 0.45, 0.8), 0.18)
    return d

def shed():
    def d(ctx):
        ctx.set_source(lin(ctx, 0, 0, 0, OFF_FLOOR, [(0, '#4a4e58'), (1, '#2e3038')])); ctx.rectangle(0, 0, W, OFF_FLOOR); ctx.fill()
        for k in range(0, W, 60): ctx.rectangle(k, 0, 30, 120); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()   # corrugated roof edge
        ctx.rectangle(0, 120, W, 14); ctx.set_source_rgba(*hexc('#2a2a30')); ctx.fill()
        # open front at the right showing the rainy ground
        ctx.rectangle(1300, 160, 560, OFF_FLOOR - 160); ctx.set_source(lin(ctx, 0, 160, 0, OFF_FLOOR, [(0, '#05070f'), (1, '#12301c')])); ctx.fill()
        goalpost(ctx, 1600, 900, 0.6, (0.7, 0.7, 0.75))
        ctx.rectangle(1290, 150, 24, OFF_FLOOR - 150); ctx.rectangle(1850, 150, 24, OFF_FLOOR - 150); ctx.set_source_rgba(*hexc('#24262c')); ctx.fill()
        # bulb
        ctx.move_to(700, 134); ctx.line_to(700, 230); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.set_line_width(4); ctx.stroke()
        ctx.arc(700, 250, 24, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff2c0')); ctx.fill()
        glow(ctx, 700, 260, 900, (1, 0.85, 0.5), 0.35)
        # concrete floor (dry)
        ctx.rectangle(0, OFF_FLOOR, W, H - OFF_FLOOR); ctx.set_source(lin(ctx, 0, OFF_FLOOR, 0, H, [(0, '#8a8a8e'), (1, '#5a5a60')])); ctx.fill()
        rnd = random.Random(3)
        for k in range(200): ctx.arc(rnd.uniform(0, 1290), rnd.uniform(OFF_FLOOR, H), rnd.uniform(1, 3), 0, 2*math.pi); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()
        ctx.rectangle(1300, OFF_FLOOR, 560, H - OFF_FLOOR); ctx.set_source(lin(ctx, 0, OFF_FLOOR, 0, H, [(0, '#2a4a2a'), (1, '#16301a')])); ctx.fill()
        # banners on the wall (English)
        for (x, y, w_, lab, c) in ((80, 260, 560, 'WELCOME CHAMPIONS', '#e83a3a'), (80, 430, 560, 'WELL DONE KIDS!', '#1f5ac8')):
            ctx.rectangle(x, y, w_, 120); ctx.set_source_rgba(*hexc('#f4f0e6')); ctx.fill_preserve(); outline(ctx, 2, 0.3)
            text(ctx, lab, x + w_/2, y + 78, 44, c)
        # paint tins + brush
        for k, c in enumerate(('#e83a3a', '#1f5ac8', '#2aa84a')):
            x = 760 + k*90
            ctx.rectangle(x, OFF_FLOOR - 90, 70, 90); ctx.set_source(lin(ctx, x, 0, x + 70, 0, [(0, '#c8ccd4'), (1, '#7a7e86')])); ctx.fill()
            ellipse(ctx, x + 35, OFF_FLOOR - 90, 35, 10); ctx.set_source_rgba(*hexc(c)); ctx.fill()
        # high-jump mat + football net bag
        rrect(ctx, 980, OFF_FLOOR - 140, 300, 140, 20); ctx.set_source(lin(ctx, 0, OFF_FLOOR - 140, 0, OFF_FLOOR, [(0, '#2a6ad8'), (1, '#173a8a')])); ctx.fill()
        for k in range(5):
            bx = 120 + (k % 3)*70; by = OFF_FLOOR - 50 - (k // 3)*60
            ctx.arc(bx, by, 36, 0, 2*math.pi); ctx.set_source_rgba(0.95, 0.95, 0.95, 1); ctx.fill()
            for a in range(5): ctx.arc(bx + 18*math.cos(a*1.26), by + 18*math.sin(a*1.26), 8, 0, 2*math.pi); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.fill()
        ctx.set_source_rgba(0.9, 0.9, 0.9, 0.5); ctx.set_line_width(2)
        for k in range(8): ctx.move_to(70 + k*30, OFF_FLOOR - 160); ctx.line_to(80 + k*28, OFF_FLOOR)
        ctx.stroke()
    return d

def gate():
    def d(ctx):
        night_sky(ctx, 760)
        for (x, s) in ((200, 0.9), (1750, 1.05)): palm(ctx, x, 760, s, '#080c18', -0.1)
        # compound wall + gate pillars
        ctx.rectangle(0, 620, W, 180); ctx.set_source(lin(ctx, 0, 620, 0, 800, [(0, '#5a5048'), (1, '#3a322c')])); ctx.fill()
        for x in (560, 1060):
            ctx.rectangle(x - 50, 460, 100, 340); ctx.set_source(lin(ctx, x - 50, 0, x + 50, 0, [(0, '#6a6058'), (1, '#3a322c')])); ctx.fill()
            ctx.rectangle(x - 62, 440, 124, 30); ctx.set_source_rgba(*hexc('#7a7068')); ctx.fill()
        rrect(ctx, 520, 380, 580, 60, 8); ctx.set_source_rgba(*hexc('#1e3a7a')); ctx.fill(); text(ctx, 'GOVT. HSS', 810, 424, 34, '#ffe9a8')
        ctx.set_source_rgba(0.15, 0.15, 0.18, 1); ctx.set_line_width(8)
        for k in range(12): ctx.move_to(615 + k*36, 520); ctx.line_to(615 + k*36, 800)
        ctx.stroke(); ctx.rectangle(610, 540, 400, 10); ctx.rectangle(610, 700, 400, 10); ctx.fill()
        # road
        ctx.rectangle(0, 800, W, H - 800); ctx.set_source(lin(ctx, 0, 800, 0, H, [(0, '#2a2a30'), (1, '#16161a')])); ctx.fill()
        for k in range(8): ellipse(ctx, 150 + k*240, 980, 70, 8); ctx.set_source_rgba(0.6, 0.7, 0.9, 0.18); ctx.fill()
        # street lamp
        ctx.rectangle(1300, 300, 12, 520); ctx.set_source_rgba(0.3, 0.3, 0.32, 1); ctx.fill()
        ctx.move_to(1306, 300); ctx.line_to(1420, 300); ctx.set_line_width(8); ctx.stroke()
        ctx.arc(1420, 312, 16, 0, 2*math.pi); ctx.set_source_rgba(1, 0.9, 0.6, 1); ctx.fill(); glow(ctx, 1420, 330, 520, (1, 0.8, 0.45), 0.45)
        # tea cart
        tx, ty = 1450, 1000
        rrect(ctx, tx - 180, ty - 250, 360, 160, 10); ctx.set_source(lin(ctx, 0, ty - 250, 0, ty - 90, [(0, '#2a8a7a'), (1, '#145a4a')])); ctx.fill()
        ctx.rectangle(tx - 200, ty - 270, 400, 26); ctx.set_source_rgba(*hexc('#6a3a1a')); ctx.fill()
        text(ctx, 'TEA', tx, ty - 150, 54, '#ffe066')
        ctx.move_to(tx - 220, ty - 420); ctx.line_to(tx + 220, ty - 420); ctx.line_to(tx + 190, ty - 470); ctx.line_to(tx - 190, ty - 470); ctx.close_path(); ctx.set_source_rgba(*hexc('#c83a3a')); ctx.fill()
        for x in (tx - 190, tx + 190): ctx.rectangle(x - 4, ty - 420, 8, 160); ctx.set_source_rgba(0.4, 0.4, 0.42, 1); ctx.fill()
        for wx in (tx - 130, tx + 130):
            ctx.arc(wx, ty - 60, 50, 0, 2*math.pi); ctx.set_source_rgba(0.08, 0.08, 0.1, 1); ctx.fill(); ctx.arc(wx, ty - 60, 18, 0, 2*math.pi); ctx.set_source_rgba(0.5, 0.5, 0.55, 1); ctx.fill()
        # kettle + glasses
        ctx.arc(tx - 90, ty - 300, 40, math.pi, 2*math.pi); ctx.rectangle(tx - 130, ty - 300, 80, 30); ctx.set_source(lin(ctx, tx - 130, 0, tx - 50, 0, [(0, '#d8dce4'), (1, '#8a8e96')])); ctx.fill()
        for k in range(4):
            rrect(ctx, tx + k*40, ty - 320, 26, 48, 4); ctx.set_source_rgba(0.85, 0.9, 1, 0.5); ctx.fill(); ctx.rectangle(tx + k*40 + 3, ty - 300, 20, 26); ctx.set_source_rgba(*hexc('#c8884a')); ctx.fill()
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.05, 0.07, 0.2, 0.15); ctx.fill()
    return d

KID1 = {k: v for k, v in dict(ANU, name='KID', h=0.58, top_col='#f4f4f4', bot_col='#1a3a8a', bottom='trousers', shoe='barefoot', hairstyle='side_ponytail').items() if k != 'dupatta'}
KID2 = dict(KID1, sex='m', hairstyle='short', bot_col='#1a3a8a', top='work', top_col='#f4f4f4', shirt='#f4f4f4')
def music():
    def d(ctx):
        wall = '#e8d8b0'
        ctx.set_source(lin(ctx, 0, 0, 0, OFF_FLOOR, [(0, lt(wall, 0.05)), (1, dk(wall, 0.15))])); ctx.rectangle(0, 0, W, OFF_FLOOR); ctx.fill()
        ctx.rectangle(0, OFF_FLOOR, W, H - OFF_FLOOR); ctx.set_source(lin(ctx, 0, OFF_FLOOR, 0, H, [(0, '#b89a6a'), (1, '#7a6040')])); ctx.fill()
        # windows with rain at night
        for x in (220, 1560):
            ctx.rectangle(x, 200, 200, 300); ctx.set_source(lin(ctx, 0, 200, 0, 500, [(0, '#060a18'), (1, '#1a2040')])); ctx.fill()
            ctx.set_source_rgba(*hexc('#5a3a1a')); ctx.set_line_width(14); ctx.rectangle(x, 200, 200, 300); ctx.stroke()
            ctx.move_to(x + 100, 200); ctx.line_to(x + 100, 500); ctx.move_to(x, 350); ctx.line_to(x + 200, 350); ctx.set_line_width(8); ctx.stroke()
        # wall clock
        ctx.arc(960, 170, 70, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f8f4e8')); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#5a3a1a')); ctx.set_line_width(10); ctx.stroke()
        for k in range(12):
            a = k*math.pi/6; ctx.move_to(960 + math.sin(a)*52, 170 - math.cos(a)*52); ctx.line_to(960 + math.sin(a)*62, 170 - math.cos(a)*62)
        ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.set_line_width(3); ctx.stroke()
        # music chart (English)
        rrect(ctx, 1140, 180, 300, 200, 8); ctx.set_source_rgba(*hexc('#ffffff')); ctx.fill_preserve(); outline(ctx, 2, 0.4)
        text(ctx, 'SA RE GA MA', 1290, 250, 36, '#6a3a9a'); text(ctx, 'PA DHA NI SA', 1290, 310, 36, '#6a3a9a')
        # harmonium
        hx, hy = 960, OFF_FLOOR - 30
        rrect(ctx, hx - 170, hy - 120, 340, 120, 10); ctx.set_source(lin(ctx, 0, hy - 120, 0, hy, [(0, '#8a4a22'), (1, '#4a2410')])); ctx.fill()
        for k in range(17): ctx.rectangle(hx - 150 + k*18, hy - 150, 16, 34); ctx.set_source_rgba(*hexc('#f8f4ea' if k % 3 else '#1a1a1a')); ctx.fill()
        # mat + kids sitting (seen from behind-ish, small)
        ctx.rectangle(200, OFF_FLOOR + 10, 1500, 50); ctx.set_source(lin(ctx, 200, 0, 1700, 0, [(0, '#c83a3a'), (0.5, '#e8a83a'), (1, '#c83a3a')])); ctx.fill()
        for k, x in enumerate((330, 520, 1380, 1570, 1760)):
            human(ctx, x, OFF_FLOOR + 40, 0.62, KID1 if k % 2 else KID2, dict(face=1 if x < 960 else -1, expr='smile'), 0.3 + k)
    return d

bgs.BUILDERS.update({'school': lambda: school(True), 'school_dark': lambda: school(False), 'office': lambda: office(True), 'office_dark': office_dark,
                     'shed': shed, 'gate': gate, 'music': music})
