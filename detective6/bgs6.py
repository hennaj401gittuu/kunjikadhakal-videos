"""Detective Arjun ep 6 backgrounds: Joy Bakery, Thrissur, Christmas week.
'ext_eve' / 'ext_night' / 'ext_rain' (bakery + Varghese's star-lantern shop + church tower), 'bak' / 'bak_dark' (bakery interior:
back door, flour-sack rack, hidden main switchboard, glass cake counter, bread shelves, big steel oven, office door, CCTV),
'off6' (office: open steel cupboard, calendar, rainy window), 'church' (carol practice hall), 'road6' (rainy town road),
'bus6' (Bakery Junction bus stop + private bus). Registered into bgs.BUILDERS (2x cached). All signs Malayalam."""
import math, random, cairo, sys
sys.path.append('/home/claude/det'); sys.path.append('/home/claude/pz')
import mlpatch
from chars import hexc, mix, lt, dk, shade, vshade, ellipse, rrect, outline
import bgs
from bgs import lin, rad, glow, palm, W, H
from wd import text

FLOOR = 1000
EXT_FLOOR = 930
BACKDOOR = (110, 500, 190, 500)
RACK = (330, 380, 330, 620)
SWITCH = (690, 520, 96, 150)
COUNTER = (800, 740, 460, 260)
OVEN = (1300, 380, 290, 620)
OFFDOOR = (1640, 450, 190, 550)
CCTV = (1850, 150)
CUP = (1180, 360, 360, 600)

def star(ctx, x, y, r, col='#ffd23f', a=1.0, rot=0.0, tail=True, lit=True):
    """Kerala paper star lantern with tail ribbons."""
    if lit: glow(ctx, x, y, r*2.6, tuple(c for c in hexc(col)[:3]), 0.35*a)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    if tail:
        for k, dx in enumerate((-0.35, 0, 0.35)):
            ctx.move_to(dx*r, r*0.5); ctx.curve_to(dx*r - 6, r*1.2, dx*r + 6, r*1.6, dx*r, r*2.1)
            ctx.set_source_rgba(*hexc(lt(col, 0.2), a)); ctx.set_line_width(max(2, r*0.08)); ctx.stroke()
    ctx.move_to(0, -r)
    for k in range(1, 10):
        ang = -math.pi/2 + k*math.pi/5; rr = r if k % 2 == 0 else r*0.45
        ctx.line_to(rr*math.cos(ang), rr*math.sin(ang))
    ctx.close_path()
    ctx.set_source(rad(0, 0, r*0.1, r, [(0, (1, 1, 0.92, a)), (0.5, (*hexc(lt(col, 0.2))[:3], a)), (1, (*hexc(dk(col, 0.15))[:3], a))]) if lit
                   else lin(ctx, 0, -r, 0, r, [(0, lt(col, 0.1)), (1, dk(col, 0.4))]))
    ctx.fill_preserve(); ctx.set_source_rgba(*hexc(dk(col, 0.45), 0.8*a)); ctx.set_line_width(max(1.5, r*0.05)); ctx.stroke()
    ctx.restore()

def tile_roof(ctx, x0, x1, y, h, col='#a8442a'):
    ctx.move_to(x0 - 40, y + h); ctx.line_to(x0 + 60, y); ctx.line_to(x1 - 60, y); ctx.line_to(x1 + 40, y + h); ctx.close_path()
    ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, lt(col, 0.1)), (1, dk(col, 0.35))])); ctx.fill()
    for k in range(int((x1 - x0)/26)):
        xx = x0 - 20 + k*26; ctx.move_to(xx + 40, y); ctx.line_to(xx - 10, y + h); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(3); ctx.stroke()
    for j in range(1, 4):
        ctx.move_to(x0 - 40 + j*25, y + h - j*h/4); ctx.line_to(x1 + 40 - j*25, y + h - j*h/4); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.set_line_width(2); ctx.stroke()

def sign(ctx, x, y, w, h, lab, bg='#c8202a', fg='#ffffff', size=44, lit=True):
    if lit: glow(ctx, x + w/2, y + h/2, w*0.7, (1, 0.9, 0.6), 0.25)
    rrect(ctx, x, y, w, h, 10); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, lt(bg, 0.12)), (1, dk(bg, 0.25))])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
    ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(3); rrect(ctx, x + 8, y + 8, w - 16, h - 16, 6); ctx.stroke()
    text(ctx, lab, x + w/2, y + h/2 + size*0.35, size, fg)

def fairy(ctx, x0, x1, y, sag, t=0.0, seed=1, a=1.0):
    ctx.move_to(x0, y); ctx.curve_to(x0 + (x1 - x0)*0.3, y + sag, x0 + (x1 - x0)*0.7, y + sag, x1, y)
    ctx.set_source_rgba(0.1, 0.1, 0.1, 0.6*a); ctx.set_line_width(2); ctx.stroke()
    rnd = random.Random(seed); cols = ['#ff4a4a', '#ffd23f', '#4ad8ff', '#7aff6a', '#ff7ae0']
    n = int(abs(x1 - x0)/40)
    for k in range(n + 1):
        u = k/max(n, 1); xx = x0 + (x1 - x0)*u; yy = y + sag*4*u*(1 - u)*0.75
        c = cols[rnd.randrange(5)]; glow(ctx, xx, yy + 4, 16, hexc(c)[:3], 0.5*a)
        ctx.arc(xx, yy + 4, 5, 0, 2*math.pi); ctx.set_source_rgba(*hexc(c, a)); ctx.fill()

def church_far(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-60, -420, 120, 420); ctx.set_source(lin(ctx, -60, 0, 60, 0, [(0, '#2a2a48'), (0.5, '#3e3e66'), (1, '#22223a')])); ctx.fill()
    ctx.move_to(-75, -420); ctx.line_to(0, -540); ctx.line_to(75, -420); ctx.close_path(); ctx.set_source_rgba(*hexc('#1e1e36')); ctx.fill()
    ctx.rectangle(-4, -600, 8, 64); ctx.rectangle(-22, -580, 44, 8); ctx.set_source_rgba(1, 0.95, 0.7, 1); ctx.fill()
    glow(ctx, 0, -575, 60, (1, 0.9, 0.6), 0.5)
    for k in range(3):
        ctx.move_to(-22, -330 + k*110); ctx.line_to(-22, -380 + k*110); ctx.arc(0, -380 + k*110, 22, math.pi, 0); ctx.line_to(22, -330 + k*110); ctx.close_path()
        ctx.set_source_rgba(1, 0.85, 0.45, 0.9); ctx.fill()
    ctx.rectangle(-220, -220, 160, 220); ctx.rectangle(60, -220, 160, 220); ctx.set_source_rgba(*hexc('#2e2e50')); ctx.fill()
    for xx in (-190, -120, 90, 160):
        ctx.rectangle(xx, -170, 34, 60); ctx.set_source_rgba(1, 0.85, 0.45, 0.8); ctx.fill()
    ctx.restore()

def town_far(ctx, night=True, seed=3, y=640):
    rnd = random.Random(seed)
    x = -40
    while x < W + 40:
        w_ = rnd.uniform(120, 240); h_ = rnd.uniform(160, 330)
        ctx.rectangle(x, y - h_, w_, h_ + 300); ctx.set_source_rgba(*hexc(rnd.choice(['#1c1a36', '#221f40', '#191730']))); ctx.fill()
        for r_ in range(int(h_/60)):
            for c_ in range(int(w_/50)):
                if rnd.random() < 0.45:
                    ctx.rectangle(x + 14 + c_*50, y - h_ + 20 + r_*60, 22, 28); ctx.set_source_rgba(1, 0.82, 0.45, rnd.uniform(0.4, 0.85)); ctx.fill()
        x += w_ + rnd.uniform(4, 20)

def ext(mode):
    def d(ctx):
        night = mode != 'eve'
        ctx.set_source(lin(ctx, 0, 0, 0, 700, [(0, '#0a0c2a' if night else '#1a1a4a'), (1, '#2a2050' if night else '#5a3a6a')])); ctx.paint()
        rnd = random.Random(2)
        if mode != 'rain':
            for k in range(70): ctx.arc(rnd.uniform(0, W), rnd.uniform(0, 380), rnd.uniform(1, 2.6), 0, 2*math.pi); ctx.set_source_rgba(1, 1, 0.9, rnd.uniform(0.3, 0.8)); ctx.fill()
        town_far(ctx, True, 3, 660)
        church_far(ctx, 1640, 660, 0.85)
        palm(ctx, 1250, 700, 0.9, '#0a0c1a'); palm(ctx, 120, 700, 1.0, '#0a0c1a')
        # ---- bakery building
        bx0, bx1 = 300, 1170
        ctx.rectangle(bx0, 300, bx1 - bx0, EXT_FLOOR - 300); ctx.set_source(lin(ctx, 0, 300, 0, EXT_FLOOR, [(0, '#e8d2a8'), (1, '#b89a70')])); ctx.fill()
        ctx.rectangle(bx0, 300, bx1 - bx0, EXT_FLOOR - 300); ctx.set_source(lin(ctx, bx0, 0, bx1, 0, [(0, (0, 0, 0, 0.25)), (0.5, (0, 0, 0, 0)), (1, (0, 0, 0, 0.3))])); ctx.fill()
        tile_roof(ctx, bx0, bx1, 200, 110)
        for wx in (380, 640, 900):   # upper windows
            rrect(ctx, wx, 330, 150, 110, 8); ctx.set_source_rgba(*hexc('#ffcf7a' if wx != 640 or mode == 'eve' else '#3a3050')); ctx.fill_preserve(); outline(ctx, 3, 0.5)
            ctx.rectangle(wx + 72, 330, 6, 110); ctx.set_source_rgba(0.3, 0.2, 0.1, 0.8); ctx.fill()
        sign(ctx, 360, 460, 750, 110, 'ജോയ് ബേക്കറി', '#b8182a', '#fff2c8', 66, lit=True)
        fairy(ctx, bx0, bx1, 450, 40, seed=4)
        # shop front: glass display (eve) or rolling shutter
        fx0, fx1, fy0 = 380, 1090, 600
        if mode == 'eve':
            ctx.rectangle(fx0, fy0, fx1 - fx0, EXT_FLOOR - fy0); ctx.set_source(lin(ctx, 0, fy0, 0, EXT_FLOOR, [(0, '#fff0c8'), (1, '#e8b870')])); ctx.fill()
            glow(ctx, (fx0 + fx1)/2, 760, 500, (1, 0.85, 0.5), 0.35)
            for r_ in range(3):
                ctx.rectangle(fx0 + 20, fy0 + 70 + r_*90, fx1 - fx0 - 40, 8); ctx.set_source_rgba(*hexc('#8a5a30')); ctx.fill()
                for c_ in range(12):
                    cx_ = fx0 + 50 + c_*56; cy_ = fy0 + 50 + r_*90
                    rrect(ctx, cx_, cy_, 44, 22, 6); ctx.set_source_rgba(*hexc(['#6a3a1a', '#c8783a', '#f4e0b0', '#a82a3a'][(c_ + r_) % 4])); ctx.fill()
            for k in range(5): ctx.rectangle(fx0 + k*(fx1 - fx0)/4 - 3, fy0, 6, EXT_FLOOR - fy0); ctx.set_source_rgba(0.5, 0.35, 0.2, 0.9); ctx.fill()
        else:
            ctx.rectangle(fx0, fy0, fx1 - fx0, EXT_FLOOR - fy0); ctx.set_source(lin(ctx, 0, fy0, 0, EXT_FLOOR, [(0, '#8a8e9a'), (1, '#5a5e6a')])); ctx.fill()
            for k in range(int((EXT_FLOOR - fy0)/16)):
                ctx.rectangle(fx0, fy0 + k*16, fx1 - fx0, 3); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
            rrect(ctx, (fx0 + fx1)/2 - 40, EXT_FLOOR - 40, 80, 24, 5); ctx.set_source_rgba(*hexc('#3a3a42')); ctx.fill()
        # side lane to the back door
        ctx.rectangle(200, 520, 100, EXT_FLOOR - 520); ctx.set_source(lin(ctx, 200, 0, 300, 0, [(0, '#0a0a14'), (1, '#1a1a28')])); ctx.fill()
        text(ctx, 'പിൻവശം', 250, 500, 22, '#c8c0a8')
        # big star hanging at the front
        star(ctx, 300, 590, 58, '#ffd23f', lit=True)
        # ---- star lantern shop (Varghese)
        sx0, sx1 = 1260, 1900
        ctx.rectangle(sx0, 400, sx1 - sx0, EXT_FLOOR - 400); ctx.set_source(lin(ctx, 0, 400, 0, EXT_FLOOR, [(0, '#5a7aa8'), (1, '#3a5278')])); ctx.fill()
        ctx.move_to(sx0 - 30, 420); ctx.line_to(sx1 + 30, 420); ctx.line_to(sx1, 380); ctx.line_to(sx0, 380); ctx.close_path(); ctx.set_source_rgba(*hexc('#2a3a5a')); ctx.fill()
        sign(ctx, 1300, 290, 560, 90, 'വർഗീസ് നക്ഷത്രക്കട', '#1f6a3a', '#ffffff', 44)
        ctx.rectangle(sx0 + 40, 470, sx1 - sx0 - 80, EXT_FLOOR - 470); ctx.set_source(lin(ctx, 0, 470, 0, EXT_FLOOR, [(0, '#2a2440'), (1, '#4a3a5a')])); ctx.fill()
        cols = ['#ffd23f', '#ff4a6a', '#4ad8ff', '#7aff6a', '#ff9a3a', '#c87aff', '#ffffff']
        for k in range(14):
            xx = sx0 + 90 + (k % 7)*80; yy = 520 + (k // 7)*120 + (k % 2)*20
            ctx.move_to(xx, 470); ctx.line_to(xx, yy - 30); ctx.set_source_rgba(0.8, 0.8, 0.8, 0.5); ctx.set_line_width(1.5); ctx.stroke()
            star(ctx, xx, yy, 30, cols[k % 7], lit=True)
        rrect(ctx, sx0 + 80, 800, 480, 110, 8); ctx.set_source(lin(ctx, 0, 800, 0, 910, [(0, '#8a5a30'), (1, '#5a3a1a')])); ctx.fill()
        # ---- street
        ctx.rectangle(0, EXT_FLOOR, W, H - EXT_FLOOR); ctx.set_source(lin(ctx, 0, EXT_FLOOR, 0, H, [(0, '#3a3a48'), (1, '#1a1a24')])); ctx.fill()
        ctx.rectangle(0, EXT_FLOOR, W, 18); ctx.set_source_rgba(*hexc('#8a8a90')); ctx.fill()
        for k in range(8): ctx.rectangle(60 + k*260, 1040, 140, 10); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
        if mode == 'rain':
            ctx.rectangle(0, EXT_FLOOR + 18, W, H); ctx.set_source(lin(ctx, 0, EXT_FLOOR, 0, H, [(0, (1, 0.85, 0.5, 0.18)), (1, (1, 0.85, 0.5, 0))])); ctx.fill()
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.05, 0.07, 0.15, 0.3); ctx.fill()
        ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 540, 500, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0, 0.05, 0.45))])); ctx.fill()
    return d

def bread(ctx, x, y, kind, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if kind == 0:
        rrect(ctx, -30, -22, 60, 26, 12); ctx.set_source(lin(ctx, 0, -22, 0, 4, [(0, '#e0a050'), (1, '#9a5a20')])); ctx.fill()
    elif kind == 1:
        ellipse(ctx, 0, -10, 28, 14); ctx.set_source(lin(ctx, 0, -24, 0, 4, [(0, '#f0c070'), (1, '#b07030')])); ctx.fill()
    else:
        rrect(ctx, -26, -30, 52, 32, 6); ctx.set_source(lin(ctx, 0, -30, 0, 2, [(0, '#6a3a1a'), (1, '#3a1a0a')])); ctx.fill()
        rrect(ctx, -26, -34, 52, 10, 5); ctx.set_source_rgba(*hexc('#f4ead8')); ctx.fill()
    ctx.restore()

def plum_cake(ctx, x, y, s=1.0, raw=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, 0.25); ctx.arc(0, 0, 70, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    col = '#5a2a14' if not raw else '#c89a6a'
    rrect(ctx, -60, -60, 120, 60, 10); ctx.set_source(lin(ctx, 0, -60, 0, 0, [(0, lt(col, 0.15)), (1, dk(col, 0.3))])); ctx.fill()
    if raw:
        ellipse(ctx, 0, -60, 56, 12); ctx.set_source_rgba(*hexc('#e8c898')); ctx.fill()
        ellipse(ctx, 0, -56, 30, 6); ctx.set_source_rgba(*hexc('#d8b07a')); ctx.fill()
    else:
        rnd = random.Random(int(x))
        for k in range(10):
            ctx.arc(rnd.uniform(-50, 50), rnd.uniform(-52, -8), 4, 0, 2*math.pi); ctx.set_source_rgba(*hexc(rnd.choice(['#c8202a', '#2a8a3a', '#f0c040']))); ctx.fill()
        ellipse(ctx, 0, -60, 58, 10); ctx.set_source_rgba(*hexc('#7a3a1a')); ctx.fill()
    ctx.restore()

def bak(lit=True):
    def d(ctx):
        # back wall: cream tiles + lower brown dado
        ctx.set_source(lin(ctx, 0, 0, 0, FLOOR, [(0, '#f4e8d0'), (1, '#d8c4a0')])); ctx.paint()
        for k in range(0, W, 64): ctx.rectangle(k, 0, 2, 600); ctx.set_source_rgba(0, 0, 0, 0.05); ctx.fill()
        for k in range(0, 600, 64): ctx.rectangle(0, k, W, 2); ctx.set_source_rgba(0, 0, 0, 0.05); ctx.fill()
        ctx.rectangle(0, 640, W, FLOOR - 640); ctx.set_source(lin(ctx, 0, 640, 0, FLOOR, [(0, '#8a5a3a'), (1, '#6a4028')])); ctx.fill()
        ctx.rectangle(0, 632, W, 10); ctx.set_source_rgba(*hexc('#5a3a20')); ctx.fill()
        # ceiling beam + tube lights
        ctx.rectangle(0, 0, W, 70); ctx.set_source(lin(ctx, 0, 0, 0, 70, [(0, '#c8b898'), (1, '#a89878')])); ctx.fill()
        for lx in (500, 1100):
            rrect(ctx, lx, 74, 260, 18, 8); ctx.set_source_rgba(*hexc('#ffffff' if lit else '#9a9a9a')); ctx.fill()
            if lit: glow(ctx, lx + 130, 100, 400, (1, 1, 0.9), 0.3)
        # back door (left)
        x, y, w_, h_ = BACKDOOR
        ctx.rectangle(x - 14, y - 14, w_ + 28, h_ + 14); ctx.set_source_rgba(*hexc('#5a3a1a')); ctx.fill()
        ctx.rectangle(x, y, w_, h_); ctx.set_source(lin(ctx, x, 0, x + w_, 0, [(0, '#3a5a7a'), (1, '#2a4058')])); ctx.fill()
        for k in range(4): ctx.rectangle(x + 16, y + 20 + k*120, w_ - 32, 96); ctx.set_source_rgba(1, 1, 1, 0.06); ctx.fill()
        rrect(ctx, x + w_ - 44, y + 240, 24, 60, 6); ctx.set_source_rgba(*hexc('#c8a040')); ctx.fill()
        ctx.arc(x + w_ - 32, y + 320, 7, 0, 2*math.pi); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.fill()
        text(ctx, 'പിൻവാതിൽ', x + w_/2, y - 30, 26, '#5a3a1a')
        # main switchboard (half hidden behind the rack)
        sx, sy, sw, sh = SWITCH
        rrect(ctx, sx, sy, sw, sh, 8); ctx.set_source(lin(ctx, sx, 0, sx + sw, 0, [(0, '#e8e8e0'), (1, '#b8b8b0')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
        for k in range(3):
            rrect(ctx, sx + 14 + k*24, sy + 30, 16, 36, 3); ctx.set_source_rgba(*hexc('#2a2a30')); ctx.fill()
        rrect(ctx, sx + 20, sy + 86, 56, 44, 6); ctx.set_source_rgba(*hexc('#c8202a')); ctx.fill()
        # flour-sack rack (in front)
        x, y, w_, h_ = RACK
        for px in (x, x + w_ - 16): ctx.rectangle(px, y, 16, h_); ctx.set_source(lin(ctx, px, 0, px + 16, 0, [(0, '#6a6e78'), (1, '#3a3e48')])); ctx.fill()
        for k in range(4):
            yy = y + 140 + k*150
            ctx.rectangle(x, yy, w_, 12); ctx.set_source_rgba(*hexc('#5a5e68')); ctx.fill()
            for j in range(3):
                cx_ = x + 60 + j*105
                rrect(ctx, cx_ - 46, yy - 120, 92, 120, 22); ctx.set_source(lin(ctx, 0, yy - 120, 0, yy, [(0, '#f4ecd8'), (1, '#c8b890')])); ctx.fill_preserve(); outline(ctx, 2, 0.35)
                text(ctx, 'മൈദ', cx_, yy - 50, 22, '#7a3a1a')
        # flour bin (blue drum) under the rack edge
        rrect(ctx, 250, 860, 120, 140, 14); ctx.set_source(lin(ctx, 250, 0, 370, 0, [(0, '#2a6ac8'), (0.5, '#5a9ae8'), (1, '#1a4a98')])); ctx.fill()
        ellipse(ctx, 310, 862, 60, 12); ctx.set_source_rgba(*hexc('#1a3a78')); ctx.fill()
        # bread shelves on the wall behind the counter
        ctx.rectangle(800, 250, 460, 400); ctx.set_source(lin(ctx, 0, 250, 0, 650, [(0, '#a8784a'), (1, '#7a5030')])); ctx.fill()
        for r_ in range(3):
            yy = 340 + r_*110
            ctx.rectangle(810, yy, 440, 12); ctx.set_source_rgba(*hexc('#5a3a1a')); ctx.fill()
            for c_ in range(6): bread(ctx, 850 + c_*72, yy, (c_ + r_) % 3, 1.0)
        # glass counter with plum cakes
        x, y, w_, h_ = COUNTER
        rrect(ctx, x, y, w_, h_, 8); ctx.set_source(lin(ctx, 0, y, 0, y + h_, [(0, '#e8f4f8'), (1, '#a8c0c8')])); ctx.fill()
        ctx.rectangle(x, y + 120, w_, 8); ctx.set_source_rgba(*hexc('#8a9aa0')); ctx.fill()
        for c_ in range(4): plum_cake(ctx, x + 70 + c_*108, y + 112, 0.62)
        for c_ in range(4): plum_cake(ctx, x + 70 + c_*108, y + 230, 0.62)
        ctx.move_to(x + 20, y + 10); ctx.line_to(x + 80, y + h_ - 10); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(14); ctx.stroke()
        rrect(ctx, x - 10, y - 16, w_ + 20, 20, 6); ctx.set_source_rgba(*hexc('#6a4028')); ctx.fill()
        # small Christmas tree on the counter end + bells + paper star
        tx, ty = 1220, y - 16
        for k in range(3):
            ctx.move_to(tx - 60 + k*12, ty - k*45); ctx.line_to(tx, ty - 70 - k*45); ctx.line_to(tx + 60 - k*12, ty - k*45); ctx.close_path(); ctx.set_source_rgba(*hexc('#1f7a3a')); ctx.fill()
        star(ctx, tx, ty - 165, 18, '#ffd23f', lit=lit, tail=False)
        star(ctx, 1030, 170, 52, '#ff4a6a', lit=lit)
        fairy(ctx, 60, 1880, 110, 50, seed=8, a=1.0 if lit else 0.3)
        # big steel oven
        x, y, w_, h_ = OVEN
        rrect(ctx, x, y, w_, h_, 12); ctx.set_source(lin(ctx, x, 0, x + w_, 0, [(0, '#8a8e98'), (0.3, '#e0e4ea'), (0.6, '#b8bcc4'), (1, '#6a6e78')])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
        for k in range(3):
            yy = y + 160 + k*140
            rrect(ctx, x + 20, yy, w_ - 40, 120, 8); ctx.set_source(lin(ctx, 0, yy, 0, yy + 120, [(0, '#3a3a42'), (1, '#1a1a20')])); ctx.fill()
            rrect(ctx, x + 40, yy + 14, w_ - 80, 12, 6); ctx.set_source_rgba(*hexc('#c8ccd4')); ctx.fill()
        rrect(ctx, x + 30, y + 30, w_ - 60, 100, 10); ctx.set_source_rgba(*hexc('#14181e')); ctx.fill()     # display panel (drawn live)
        # office door
        x, y, w_, h_ = OFFDOOR
        ctx.rectangle(x - 12, y - 12, w_ + 24, h_ + 12); ctx.set_source_rgba(*hexc('#5a3a1a')); ctx.fill()
        ctx.rectangle(x, y, w_, h_); ctx.set_source(lin(ctx, x, 0, x + w_, 0, [(0, '#b8783a'), (1, '#8a5428')])); ctx.fill()
        rrect(ctx, x + 30, y + 40, w_ - 60, 60, 8); ctx.set_source_rgba(*hexc('#fff2c8')); ctx.fill()
        text(ctx, 'ഓഫീസ്', x + w_/2, y + 82, 30, '#5a2a10')
        ctx.arc(x + 30, y + 290, 9, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e0c060')); ctx.fill()
        # CCTV camera
        cx_, cy_ = CCTV
        ctx.rectangle(cx_ + 20, 60, 8, cy_ - 60); ctx.set_source_rgba(*hexc('#4a4a52')); ctx.fill()
        ctx.save(); ctx.translate(cx_, cy_); ctx.rotate(0.35)
        rrect(ctx, -50, -20, 90, 40, 10); ctx.set_source(lin(ctx, 0, -20, 0, 20, [(0, '#f0f0f0'), (1, '#a8a8b0')])); ctx.fill()
        ctx.arc(-50, 0, 14, 0, 2*math.pi); ctx.set_source_rgba(0.1, 0.1, 0.15, 1); ctx.fill()
        ctx.restore()
        # floor
        ctx.rectangle(0, FLOOR, W, H - FLOOR); ctx.set_source(lin(ctx, 0, FLOOR, 0, H, [(0, '#c8b490'), (1, '#9a8460')])); ctx.fill()
        for k in range(-10, 30):
            ctx.move_to(k*110, FLOOR); ctx.line_to(k*110 - 300, H); ctx.set_source_rgba(0, 0, 0, 0.08); ctx.set_line_width(2); ctx.stroke()
        for k in range(4): ctx.rectangle(0, FLOOR + 14 + k*k*7, W, 2); ctx.set_source_rgba(0, 0, 0, 0.08); ctx.fill()
        if not lit:
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.02, 0.03, 0.1, 0.72); ctx.fill()
        else:
            ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 450, 500, 1200, [(0, (1, 0.95, 0.8, 0.06)), (1, (0, 0, 0, 0.32))])); ctx.fill()
    return d

def office6():
    def d(ctx):
        ctx.set_source(lin(ctx, 0, 0, 0, FLOOR, [(0, '#d8e0c8'), (1, '#a8b090')])); ctx.paint()
        ctx.rectangle(0, 620, W, FLOOR - 620); ctx.set_source(lin(ctx, 0, 620, 0, FLOOR, [(0, '#7a6a4a'), (1, '#5a4a30')])); ctx.fill()
        # rainy window
        rrect(ctx, 220, 220, 420, 330, 10); ctx.set_source(lin(ctx, 0, 220, 0, 550, [(0, '#1a2244'), (1, '#2a3a5a')])); ctx.fill()
        rnd = random.Random(4)
        for k in range(60):
            xx = rnd.uniform(230, 630); yy = rnd.uniform(230, 540)
            ctx.move_to(xx, yy); ctx.line_to(xx + 3, yy + 22); ctx.set_source_rgba(0.7, 0.8, 1, 0.5); ctx.set_line_width(2); ctx.stroke()
        ctx.set_source_rgba(*hexc('#f0f0e8')); ctx.set_line_width(14); rrect(ctx, 220, 220, 420, 330, 10); ctx.stroke()
        ctx.move_to(430, 220); ctx.line_to(430, 550); ctx.stroke()
        # calendar
        rrect(ctx, 760, 200, 230, 280, 6); ctx.set_source_rgba(*hexc('#ffffff')); ctx.fill_preserve(); outline(ctx, 2, 0.3)
        ctx.rectangle(760, 200, 230, 70); ctx.set_source_rgba(*hexc('#c8202a')); ctx.fill()
        text(ctx, 'ഡിസംബർ', 875, 248, 34, '#ffffff')
        for r_ in range(5):
            for c_ in range(7):
                ctx.rectangle(778 + c_*30, 290 + r_*36, 20, 20); ctx.set_source_rgba(0.6, 0.6, 0.65, 0.6); ctx.fill()
        star(ctx, 1100, 160, 36, '#ffd23f')
        # desk
        rrect(ctx, 620, 700, 520, 30, 6); ctx.set_source(lin(ctx, 0, 700, 0, 730, [(0, '#a8703a'), (1, '#7a4a20')])); ctx.fill()
        ctx.rectangle(650, 730, 30, 270); ctx.rectangle(1080, 730, 30, 270); ctx.set_source_rgba(*hexc('#6a4018')); ctx.fill()
        rrect(ctx, 700, 640, 160, 60, 6); ctx.set_source_rgba(*hexc('#2a2a30')); ctx.fill()   # cash register
        rrect(ctx, 900, 670, 180, 30, 4); ctx.set_source_rgba(*hexc('#f4f0e0')); ctx.fill()  # papers
        # steel cupboard (open, contents drawn live)
        x, y, w_, h_ = CUP
        rrect(ctx, x, y, w_, h_, 8); ctx.set_source(lin(ctx, x, 0, x + w_, 0, [(0, '#7a8a8a'), (0.5, '#b8c4c4'), (1, '#5a6a6a')])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
        ctx.rectangle(x + 20, y + 20, w_ - 40, h_ - 40); ctx.set_source(lin(ctx, 0, y, 0, y + h_, [(0, '#2a3030'), (1, '#1a2020')])); ctx.fill()
        for k in range(3): ctx.rectangle(x + 20, y + 160 + k*140, w_ - 40, 10); ctx.set_source_rgba(*hexc('#8a9a9a')); ctx.fill()
        ctx.move_to(x + w_, y + 10); ctx.line_to(x + w_ + 120, y + 50); ctx.line_to(x + w_ + 120, y + h_ - 50); ctx.line_to(x + w_, y + h_ - 10); ctx.close_path()
        ctx.set_source(lin(ctx, x + w_, 0, x + w_ + 120, 0, [(0, '#9aa8a8'), (1, '#6a7878')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
        ctx.rectangle(0, FLOOR, W, H); ctx.set_source(lin(ctx, 0, FLOOR, 0, H, [(0, '#8a7a5a'), (1, '#5a4a30')])); ctx.fill()
        ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 450, 500, 1200, [(0, (0, 0, 0, 0)), (1, (0, 0, 0, 0.35))])); ctx.fill()
    return d

def church():
    def d(ctx):
        ctx.set_source(lin(ctx, 0, 0, 0, FLOOR, [(0, '#3a2a4a'), (1, '#7a5a5a')])); ctx.paint()
        for k in range(5):   # arches
            x = 120 + k*420
            ctx.move_to(x, FLOOR); ctx.line_to(x, 380); ctx.arc(x + 160, 380, 160, math.pi, 0); ctx.line_to(x + 320, FLOOR)
            ctx.set_source(lin(ctx, 0, 220, 0, FLOOR, [(0, '#f0d8a8'), (1, '#b89870')])); ctx.set_line_width(26); ctx.stroke()
        for k in range(5):
            x = 280 + k*420
            ctx.arc(x, 420, 70, math.pi, 0); ctx.line_to(x + 70, 560); ctx.line_to(x - 70, 560); ctx.close_path()
            ctx.set_source(lin(ctx, 0, 350, 0, 560, [(0, '#4ac8ff'), (0.5, '#ffd23f'), (1, '#ff6a4a')])); ctx.fill()
            glow(ctx, x, 470, 160, (1, 0.9, 0.6), 0.25)
        fairy(ctx, 0, W, 180, 80, seed=11)
        star(ctx, W/2, 260, 70, '#ffd23f')
        # stage / steps
        ctx.rectangle(0, FLOOR - 60, W, 60); ctx.set_source(lin(ctx, 0, FLOOR - 60, 0, FLOOR, [(0, '#8a3a2a'), (1, '#5a2018')])); ctx.fill()
        ctx.rectangle(0, FLOOR, W, H); ctx.set_source(lin(ctx, 0, FLOOR, 0, H, [(0, '#6a2a1e'), (1, '#3a140c')])); ctx.fill()
        # candles
        for x in (160, 1760):
            ctx.rectangle(x - 10, FLOOR - 200, 20, 140); ctx.set_source_rgba(*hexc('#f4ecd8')); ctx.fill()
            ellipse(ctx, x, FLOOR - 214, 9, 16); ctx.set_source_rgba(1, 0.8, 0.3, 1); ctx.fill(); glow(ctx, x, FLOOR - 214, 90, (1, 0.8, 0.4), 0.5)
        sign(ctx, W/2 - 300, 60, 600, 80, 'ക്രിസ്മസ് കരോൾ പരിശീലനം', '#1f4a8a', '#ffffff', 36)
        ctx.rectangle(0, 0, W, H); ctx.set_source(rad(W/2, 450, 500, 1200, [(0, (1, 0.9, 0.7, 0.05)), (1, (0, 0, 0, 0.4))])); ctx.fill()
    return d

def road6():
    def d(ctx):
        ctx.set_source(lin(ctx, 0, 0, 0, 700, [(0, '#080a20'), (1, '#1a1a3a')])); ctx.paint()
        town_far(ctx, True, 7, 700)
        for x in (300, 900, 1500):
            ctx.rectangle(x - 6, 380, 12, 520); ctx.set_source_rgba(*hexc('#3a3a42')); ctx.fill()
            ctx.move_to(x, 384); ctx.line_to(x + 90, 370); ctx.set_line_width(8); ctx.stroke()
            ellipse(ctx, x + 90, 378, 30, 10); ctx.set_source_rgba(1, 0.85, 0.5, 1); ctx.fill()
            ctx.move_to(x + 70, 384); ctx.line_to(x + 110, 384); ctx.line_to(x + 230, 900); ctx.line_to(x - 50, 900); ctx.close_path()
            ctx.set_source(lin(ctx, 0, 384, 0, 900, [(0, (1, 0.85, 0.5, 0.22)), (1, (1, 0.85, 0.5, 0.02))])); ctx.fill()
        ctx.rectangle(0, 880, W, H); ctx.set_source(lin(ctx, 0, 880, 0, H, [(0, '#2a2a36'), (1, '#121218')])); ctx.fill()
        for k in range(8): ctx.rectangle(40 + k*260, 980, 150, 10); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
        for x in (390, 990, 1590):
            ctx.rectangle(x - 60, 890, 120, 190); ctx.set_source(lin(ctx, 0, 890, 0, 1080, [(0, (1, 0.85, 0.5, 0.25)), (1, (1, 0.85, 0.5, 0))])); ctx.fill()
        sign(ctx, 1500, 560, 300, 80, 'ഒല്ലൂർ 9 km', '#1f6a3a', '#ffffff', 36, lit=False)
    return d

def bus6():
    def d(ctx):
        ctx.set_source(lin(ctx, 0, 0, 0, 700, [(0, '#0a0c24'), (1, '#24204a')])); ctx.paint()
        town_far(ctx, True, 12, 640)
        # shelter
        ctx.rectangle(160, 380, 760, 40); ctx.set_source(lin(ctx, 0, 380, 0, 420, [(0, '#c8c8d0'), (1, '#8a8a94')])); ctx.fill()
        for x in (190, 870): ctx.rectangle(x, 420, 20, 500); ctx.set_source_rgba(*hexc('#6a6a74')); ctx.fill()
        sign(ctx, 220, 290, 640, 80, 'ജോയ് ബേക്കറി ജംഗ്ഷൻ', '#1f4a8a', '#ffffff', 40)
        rrect(ctx, 260, 760, 560, 30, 6); ctx.set_source_rgba(*hexc('#7a5a3a')); ctx.fill()
        glow(ctx, 540, 450, 300, (1, 0.95, 0.8), 0.3)
        # private bus (colourful)
        x0, y0 = 1000, 420
        rrect(ctx, x0, y0, 860, 420, 30); ctx.set_source(lin(ctx, 0, y0, 0, y0 + 420, [(0, '#f4f0e8'), (0.45, '#e8402a'), (1, '#a8201a')])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
        ctx.rectangle(x0, y0 + 230, 860, 22); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
        for k in range(6):
            rrect(ctx, x0 + 40 + k*130, y0 + 50, 110, 120, 10); ctx.set_source_rgba(*hexc('#ffe8a8')); ctx.fill()
        rrect(ctx, x0 + 60, y0 - 2, 420, 50, 8); ctx.set_source_rgba(*hexc('#1a1a22')); ctx.fill()
        text(ctx, 'കൂർക്കഞ്ചേരി', x0 + 270, y0 + 36, 34, '#ffd23f')
        for wx in (x0 + 160, x0 + 700):
            ctx.arc(wx, y0 + 420, 60, 0, 2*math.pi); ctx.set_source_rgba(0.06, 0.06, 0.08, 1); ctx.fill()
            ctx.arc(wx, y0 + 420, 28, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#a8a8b0')); ctx.fill()
        ctx.rectangle(0, 900, W, H); ctx.set_source(lin(ctx, 0, 900, 0, H, [(0, '#3a3a46'), (1, '#16161e')])); ctx.fill()
        ctx.rectangle(0, 900, W, 14); ctx.set_source_rgba(*hexc('#8a8a90')); ctx.fill()
    return d

bgs.BUILDERS.update({'ext_eve': lambda: ext('eve'), 'ext_night': lambda: ext('night'), 'ext_rain': lambda: ext('rain'),
                     'bak': lambda: bak(True), 'bak_dark': lambda: bak(False), 'off6': office6, 'church': church,
                     'road6': road6, 'bus6': bus6})

if __name__ == '__main__':
    from PIL import Image
    names = ('ext_eve', 'ext_night', 'ext_rain', 'bak', 'bak_dark', 'off6', 'church', 'road6', 'bus6')
    ims = []
    for n in names:
        s = bgs.get(n); small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 640, 360); c = cairo.Context(small); c.scale(1/6, 1/6); c.set_source_surface(s); c.paint()
        small.write_to_png(f'/home/claude/det6/bg_{n}.png'); ims.append(Image.open(f'/home/claude/det6/bg_{n}.png'))
    sh = Image.new('RGB', (1920, 1080))
    for i, im in enumerate(ims): sh.paste(im, ((i % 3)*640, (i // 3)*360))
    sh.save('/home/claude/det6/bg_sheet.jpg')
