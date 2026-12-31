"""Detective Arjun ep 13 backgrounds: Fort Kochi Carnival, New Year's Eve.
'ext13' (beach road at night: Chinese fishing nets on the moonlit sea, festoon bulbs, old Dutch-style committee office with
കാർണിവൽ കമ്മിറ്റി ഓഫീസ് board + lit door, gulmohar tree, street lamp, crowd silhouettes), 'ground13' (parade ground: night sky,
spotlight beams, crowd, rain trees; the Pappanji effigy + scaffold are drawn dynamically at PAPP), 'off13' (committee office:
whitewashed walls, teak beams, notice board with posters, wall clock, window to the night sea, printer table; desk + box dynamic),
'stage13' (stage with പുതുവത്സരാശംസകൾ 2027 banner, ticket + tea counters), 'tent13' (striped make-up tent: bulb mirror, costume rack,
glitter jars), 'beach13' (sea wall with steps, fishing net; the high tide water is drawn dynamically).
Registered into bgs.BUILDERS (2x cached). All signs Malayalam."""
import math, random, cairo, sys
sys.path.append('/home/claude/det'); sys.path.append('/home/claude/pz'); sys.path.append('/home/claude/det6')
import mlpatch, mltext
from chars import hexc, mix, lt, dk, ellipse, rrect, outline
import bgs
from bgs import lin, rad, glow, palm, W, H
import bgs12
from bgs12 import wall, floor_boards, wainscot, tile_roof, street_lamp
from wd import text, text_w

FLOOR = 1000
PAPP = (1240, 990)          # Pappanji base on ground13
DESK = (960, 840)           # office desk top centre
PRINTER = (1560, 760)
OFFWIN = (300, 250, 360, 380)
WALL_Y = 760                # beach13: top of the sea wall (people stand on it)

def ml(ctx, s, x, y, size, col=(1, 1, 1), maxw=600, stroke=None):
    mltext.draw(ctx, s, x, y, size, color=col, stroke=stroke, max_w=maxw, max_lines=1)

def sky_night(ctx, h=720, seed=8, moon=(1500, 150)):
    ctx.rectangle(0, 0, W, H); ctx.set_source(lin(ctx, 0, 0, 0, h, [(0, '#060a26'), (0.6, '#1c1a52'), (1, '#4a2a5a')])); ctx.fill()
    rnd = random.Random(seed)
    for k in range(140): ctx.arc(rnd.uniform(0, W), rnd.uniform(0, h*0.7), rnd.uniform(0.8, 2.4), 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, rnd.uniform(0.3, 0.85)); ctx.fill()
    if moon:
        glow(ctx, moon[0], moon[1], 220, (0.9, 0.92, 1), 0.35); ctx.arc(moon[0], moon[1], 50, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f4f0dc')); ctx.fill()
        ctx.arc(moon[0] - 14, moon[1] - 8, 9, 0, 2*math.pi); ctx.set_source_rgba(0.8, 0.8, 0.7, 0.4); ctx.fill()

def chinese_net(ctx, x, y, s, col='#0a0c1e'):
    """cantilevered Chinese fishing net silhouette, base at (x, y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-120, 0); ctx.line_to(260, -330); ctx.stroke()              # main boom
    ctx.move_to(-60, 0); ctx.line_to(60, -170); ctx.stroke(); ctx.move_to(60, -170); ctx.line_to(120, 0); ctx.stroke()
    ctx.set_line_width(3)
    for k in range(5):                                                      # rigging ropes to the counterweights
        ctx.move_to(260, -330); ctx.line_to(-200 - k*14, -140 + k*28); ctx.stroke()
    for k in range(4): ctx.arc(-210 - k*14, -120 + k*28, 11, 0, 2*math.pi); ctx.fill()
    # net hanging from the boom tip: four arms + mesh
    tips = [(150, -200), (380, -200), (200, -120), (330, -110)]
    for tx, ty in tips: ctx.move_to(260, -330); ctx.line_to(tx, ty); ctx.stroke()
    ctx.move_to(150, -200); ctx.curve_to(220, -60, 300, -60, 380, -200); ctx.set_line_width(2); ctx.stroke()
    for k in range(1, 8):
        u = k/8; ctx.move_to(260, -330); ctx.line_to(150 + 230*u, -200 + 130*math.sin(math.pi*u)); ctx.set_line_width(1.2); ctx.stroke()
    ctx.restore()

def festoon(ctx, x0, x1, y, sag=40, n=24, cols=('#ff5a5a', '#ffd23f', '#5ad0ff', '#7aff8a', '#ff8af0')):
    ctx.move_to(x0, y)
    for k in range(41):
        u = k/40; ctx.line_to(x0 + (x1 - x0)*u, y + sag*math.sin(math.pi*u))
    ctx.set_source_rgba(0.1, 0.1, 0.12, 0.8); ctx.set_line_width(2.5); ctx.stroke()
    for k in range(n):
        u = (k + 0.5)/n; bx = x0 + (x1 - x0)*u; by = y + sag*math.sin(math.pi*u) + 8
        c = hexc(cols[k % len(cols)]); glow(ctx, bx, by, 26, c[:3], 0.5); ctx.arc(bx, by, 6, 0, 2*math.pi); ctx.set_source_rgba(*c); ctx.fill()

def crowd(ctx, y, n=60, seed=5, col=(0.03, 0.03, 0.08, 1), x0=0, x1=W, sc=1.0):
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(x0, x1); h = rnd.uniform(110, 160)*sc; w = h*0.32
        ctx.set_source_rgba(*col)
        ctx.arc(x, y - h + w*0.45, w*0.42, 0, 2*math.pi); ctx.fill()
        rrect(ctx, x - w/2, y - h + w*0.85, w, h - w*0.85 + 20, w*0.4); ctx.fill()
        if rnd.random() < 0.15: ctx.arc(x + w*0.6, y - h - 6, 7, 0, 2*math.pi); ctx.set_source_rgba(1, 0.95, 0.8, 0.9); ctx.fill()   # phone lights

def gulmohar(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-18, 0); ctx.curve_to(-14, -120, -30, -200, -10, -300); ctx.line_to(14, -300); ctx.curve_to(6, -200, 20, -120, 18, 0); ctx.close_path()
    ctx.set_source(lin(ctx, -20, 0, 20, 0, [(0, '#2a1a14'), (1, '#120a08')])); ctx.fill()
    rnd = random.Random(3)
    for k in range(26):
        a = rnd.uniform(math.pi*1.05, math.pi*1.95); r = rnd.uniform(60, 230)
        cx, cy = math.cos(a)*r*1.2, -300 + math.sin(a)*r*0.55
        ctx.arc(cx, cy, rnd.uniform(45, 80), 0, 2*math.pi); ctx.set_source_rgba(*hexc(rnd.choice(('#0e2a22', '#123426', '#0a2018')))); ctx.fill()
    for k in range(60):
        a = rnd.uniform(math.pi*1.05, math.pi*1.95); r = rnd.uniform(40, 250)
        ctx.arc(math.cos(a)*r*1.2, -300 + math.sin(a)*r*0.55, rnd.uniform(6, 12), 0, 2*math.pi); ctx.set_source_rgba(0.85, 0.2, 0.15, 0.75); ctx.fill()
    ctx.restore()

def ext13():
    def d(ctx):
        sky_night(ctx)
        # sea + moon path
        ctx.rectangle(0, 560, W, 200); ctx.set_source(lin(ctx, 0, 560, 0, 760, [(0, '#1a2a5a'), (1, '#0a1230')])); ctx.fill()
        rnd = random.Random(2)
        for k in range(70): ctx.rectangle(1500 + rnd.uniform(-120, 120), 570 + rnd.uniform(0, 180), rnd.uniform(20, 70), 3); ctx.set_source_rgba(1, 1, 0.85, rnd.uniform(0.15, 0.5)); ctx.fill()
        for x, s in ((120, 0.9), (520, 0.75), (900, 0.6)): chinese_net(ctx, x, 640, s)
        ctx.rectangle(0, 700, W, 30); ctx.set_source_rgba(*hexc('#0c0e1c')); ctx.fill()          # sea wall top
        # committee office (old Dutch-style bungalow)
        x0, x1, base = 1040, 1760, 905
        tile_roof(ctx, x0, x1, 440, 300, '#8a3422')
        ctx.rectangle(x0, 440, x1 - x0, base - 440); ctx.set_source(lin(ctx, 0, 440, 0, base, [(0, '#e8e2d0'), (1, '#b8b0a0')])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
        for k in range(4):
            px = x0 + 40 + k*210; ctx.rectangle(px, 470, 36, base - 470); ctx.set_source(lin(ctx, px, 0, px + 36, 0, [(0, '#f8f4ea'), (1, '#c0b8a8')])); ctx.fill()
        for k, px in enumerate((x0 + 110, x0 + 530)):
            rrect(ctx, px, 560, 120, 180, 8); ctx.set_source(lin(ctx, 0, 560, 0, 740, [(0, '#ffe6a0'), (1, '#f0a04a')])); ctx.fill_preserve(); outline(ctx, 4, 0.7)
            ctx.rectangle(px + 58, 560, 4, 180); ctx.rectangle(px, 648, 120, 4); ctx.set_source_rgba(0.3, 0.2, 0.1, 0.9); ctx.fill()
        rrect(ctx, x0 + 290, 560, 160, base - 560, 6); ctx.set_source(lin(ctx, 0, 560, 0, base, [(0, '#fff0b8'), (1, '#e8a040')])); ctx.fill_preserve(); outline(ctx, 4, 0.7)
        glow(ctx, x0 + 370, 760, 260, (1, 0.85, 0.5), 0.4)
        rrect(ctx, x0 + 120, 455, 480, 86, 12); ctx.set_source(lin(ctx, 0, 455, 0, 541, [(0, '#2a5a8a'), (1, '#173a5e')])); ctx.fill_preserve(); outline(ctx, 3, 0.7)
        ml(ctx, 'കാർണിവൽ കമ്മിറ്റി ഓഫീസ്', x0 + 360, 498, 44, (1, 0.93, 0.7), 450)
        festoon(ctx, x0 - 60, x1 + 80, 330, 40, 26)
        gulmohar(ctx, 960, 905, 0.95)
        festoon(ctx, -20, 1040, 470, 70, 30)
        # road
        ctx.rectangle(0, 900, W, H - 900); ctx.set_source(lin(ctx, 0, 900, 0, H, [(0, '#2e2a36'), (1, '#141218')])); ctx.fill()
        for k in range(8): rrect(ctx, k*280 + 40, 1000, 150, 10, 4); ctx.set_source_rgba(1, 1, 1, 0.4); ctx.fill()
        street_lamp(ctx, 700, 905, True)
        crowd(ctx, 905, 26, 6, (0.04, 0.04, 0.1, 1), 0, 900, 0.8)
    return d

def ground13():
    def d(ctx):
        sky_night(ctx, 760, 9, (300, 140))
        for bx, a in ((300, -0.25), (900, 0.15), (1700, 0.3)):         # search-light beams
            ctx.save(); ctx.translate(bx, 900); ctx.rotate(a); ctx.move_to(-20, 0); ctx.line_to(-160, -1000); ctx.line_to(160, -1000); ctx.line_to(20, 0); ctx.close_path()
            ctx.set_source(lin(ctx, 0, 0, 0, -1000, [(0, (0.8, 0.85, 1, 0.22)), (1, (0.8, 0.85, 1, 0))])); ctx.fill(); ctx.restore()
        for x, s in ((80, 1.1), (1860, 1.0)): gulmohar(ctx, x, 880, s)
        for k in range(10): palm(ctx, 180 + k*190, 760 + (k % 3)*10, 0.5 + (k % 2)*0.12, '#0a0c22')
        ctx.rectangle(0, 860, W, H - 860); ctx.set_source(lin(ctx, 0, 860, 0, H, [(0, '#3a3a2a'), (1, '#1a1a12')])); ctx.fill()
        rnd = random.Random(4)
        for k in range(200): ctx.arc(rnd.uniform(0, W), rnd.uniform(870, H), rnd.uniform(1, 3), 0, 2*math.pi); ctx.set_source_rgba(0.7, 0.65, 0.5, 0.15); ctx.fill()
        festoon(ctx, -20, 760, 300, 90, 26); festoon(ctx, 1700, 1940, 320, 40, 8)
        crowd(ctx, 920, 40, 7, (0.05, 0.05, 0.1, 1), 0, 860, 0.9)
        crowd(ctx, 960, 18, 8, (0.02, 0.02, 0.05, 1), 1600, 1940, 1.1)
    return d

def poster(ctx, x, y, w, h, col, title, sub):
    ctx.save(); ctx.translate(x, y); ctx.rotate(random.Random(int(x)).uniform(-0.04, 0.04))
    ctx.rectangle(0, 0, w, h); ctx.set_source(lin(ctx, 0, 0, 0, h, [(0, lt(col, 0.15)), (1, dk(col, 0.25))])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    ml(ctx, title, w/2, h*0.26, w*0.16, (1, 1, 1), w - 16); ml(ctx, sub, w/2, h*0.62, w*0.11, (1, 0.9, 0.5), w - 16)
    ctx.arc(w/2, -6, 6, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#c82a2a')); ctx.fill(); ctx.restore()

def off13():
    def d(ctx):
        wall(ctx, 0, FLOOR, '#e8dcc4')
        for k in range(5): ctx.rectangle(0, 40 + k*0, W, 0)
        for k in range(7): ctx.rectangle(k*320 - 40, 0, 46, 70); ctx.set_source(lin(ctx, 0, 0, 0, 70, [(0, '#5a3418'), (1, '#3a200c')])); ctx.fill()
        ctx.rectangle(0, 60, W, 26); ctx.set_source(lin(ctx, 0, 60, 0, 86, [(0, '#6a4020'), (1, '#3a200c')])); ctx.fill()
        # window to the night sea
        x, y, w, h = OFFWIN
        rrect(ctx, x - 24, y - 24, w + 48, h + 48, 8); ctx.set_source(lin(ctx, 0, 0, 1, 0, [(0, '#6a4020'), (1, '#4a2a10')])); ctx.fill()
        ctx.rectangle(x, y, w, h); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#0a1030'), (0.65, '#2a2a5a'), (0.66, '#1a2a5a'), (1, '#0a1230')])); ctx.fill()
        ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip(); chinese_net(ctx, x + 60, y + h*0.68, 0.5); festoon(ctx, x - 20, x + w + 20, y + 40, 30, 8); ctx.restore()
        for k in (1, 2): ctx.rectangle(x + w*k/3 - 3, y, 6, h); ctx.set_source_rgba(*hexc('#4a2a10')); ctx.fill()
        ctx.rectangle(x - 30, y + h + 20, w + 60, 20); ctx.set_source_rgba(*hexc('#5a3418')); ctx.fill()
        # notice board with posters
        rrect(ctx, 760, 170, 520, 360, 10); ctx.set_source(lin(ctx, 0, 170, 0, 530, [(0, '#b07a46'), (1, '#8a5a2e')])); ctx.fill_preserve(); outline(ctx, 4, 0.6)
        rrect(ctx, 778, 188, 484, 324, 6); ctx.set_source_rgba(*hexc('#c8945a')); ctx.fill()
        poster(ctx, 800, 210, 150, 200, '#c8302a', 'കാർണിവൽ', 'ഡിസം. 31')
        poster(ctx, 970, 205, 140, 180, '#2a6aa8', 'ഫാൻസി ഡ്രസ്', 'സമ്മാനം')
        poster(ctx, 1130, 215, 120, 160, '#2a8a4a', 'പപ്പാഞ്ഞി', 'രാത്രി 12')
        poster(ctx, 960, 400, 170, 100, '#d8a020', 'സ്വാഗതം', '2027')
        # wall clock
        ctx.arc(1420, 250, 62, 0, 2*math.pi); ctx.set_source(lin(ctx, 0, 190, 0, 310, [(0, '#8a5a2e'), (1, '#5a3418')])); ctx.fill()
        ctx.arc(1420, 250, 50, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f8f2e2')); ctx.fill()
        for k in range(12): a = k*math.pi/6; ctx.move_to(1420 + 42*math.cos(a), 250 + 42*math.sin(a)); ctx.line_to(1420 + 47*math.cos(a), 250 + 47*math.sin(a)); ctx.set_source_rgba(0.2, 0.15, 0.1, 1); ctx.set_line_width(3); ctx.stroke()
        # cupboard with files + trophies
        rrect(ctx, 1620, 160, 260, 600, 8); ctx.set_source(lin(ctx, 1620, 0, 1880, 0, [(0, '#6a4020'), (1, '#4a2a10')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
        for k in range(3):
            yy = 200 + k*170; ctx.rectangle(1640, yy + 140, 220, 10); ctx.set_source_rgba(*hexc('#3a200c')); ctx.fill()
            for j in range(6): rrect(ctx, 1650 + j*34, yy + 40 + (j % 2)*10, 28, 100 - (j % 2)*10, 3); ctx.set_source_rgba(*hexc(('#c8302a', '#2a6aa8', '#d8a020', '#2a8a4a')[(j + k) % 4])); ctx.fill()
        floor_boards(ctx, FLOOR, '#8a5a36')
        wainscot(ctx, 760, FLOOR, '#7a4a26')
        # printer table (right)
        px, py = PRINTER
        ctx.rectangle(px - 160, py + 60, 320, 24); ctx.set_source(lin(ctx, 0, py + 60, 0, py + 84, [(0, '#8a5a2e'), (1, '#5a3418')])); ctx.fill()
        for lx in (px - 140, px + 130): ctx.rectangle(lx, py + 84, 14, FLOOR - py - 84); ctx.set_source_rgba(*hexc('#4a2a10')); ctx.fill()
        rrect(ctx, px - 110, py - 40, 220, 100, 12); ctx.set_source(lin(ctx, 0, py - 40, 0, py + 60, [(0, '#e8e8ea'), (1, '#a8a8b0')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
        rrect(ctx, px - 80, py - 70, 160, 34, 4); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); outline(ctx, 2, 0.4)
        ctx.rectangle(px - 80, py + 10, 160, 8); ctx.set_source_rgba(0.1, 0.1, 0.12, 1); ctx.fill()
        ctx.arc(px + 80, py - 10, 6, 0, 2*math.pi); ctx.set_source_rgba(0.2, 1, 0.4, 1); ctx.fill()
    return d

def booth(ctx, x, w, top, base, col, label, roof='#c8302a'):
    ctx.rectangle(x, top, w, base - top); ctx.set_source(lin(ctx, 0, top, 0, base, [(0, lt(col, 0.1)), (1, dk(col, 0.3))])); ctx.fill()
    for k in range(6):
        ctx.move_to(x - 20 + k*(w + 40)/6, top - 40); ctx.line_to(x - 20 + (k + 1)*(w + 40)/6, top - 40); ctx.line_to(x - 20 + (k + 0.5)*(w + 40)/6, top + 10); ctx.close_path()
        ctx.set_source_rgba(*hexc(roof if k % 2 else '#f4f0e6')); ctx.fill()
    ctx.rectangle(x - 20, top - 70, w + 40, 34); ctx.set_source_rgba(*hexc(dk(roof, 0.2))); ctx.fill()
    rrect(ctx, x + w/2 - 120, top - 132, 240, 64, 10); ctx.set_source_rgba(0.08, 0.06, 0.1, 0.95); ctx.fill_preserve(); outline(ctx, 3, 0.6)
    ml(ctx, label, x + w/2, top - 100, 40, (1, 0.9, 0.5), 220)
    ctx.rectangle(x - 10, base - 190, w + 20, 30); ctx.set_source(lin(ctx, 0, base - 190, 0, base - 160, [(0, '#a8784a'), (1, '#6a4422')])); ctx.fill()
    ctx.rectangle(x, base - 160, w, 160); ctx.set_source(lin(ctx, 0, base - 160, 0, base, [(0, '#8a5a30'), (1, '#4a2a14')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
    glow(ctx, x + w/2, top + 60, 160, (1, 0.9, 0.6), 0.35)

def stage13():
    def d(ctx):
        sky_night(ctx, 700, 11, None)
        festoon(ctx, -20, 1940, 120, 60, 40)
        # stage
        ctx.rectangle(560, 260, 800, 560); ctx.set_source(lin(ctx, 0, 260, 0, 820, [(0, '#3a0e3a'), (1, '#1a0618')])); ctx.fill()
        for k in range(9): ctx.rectangle(560 + k*100, 260, 50, 560); ctx.set_source_rgba(0.6, 0.1, 0.4, 0.15); ctx.fill()
        rrect(ctx, 600, 300, 720, 130, 14); ctx.set_source(lin(ctx, 0, 300, 0, 430, [(0, '#d8301a'), (1, '#8a1a10')])); ctx.fill_preserve(); outline(ctx, 4, 0.6)
        ml(ctx, 'പുതുവത്സരാശംസകൾ 2027', 960, 350, 62, (1, 0.92, 0.5), 680); ml(ctx, 'ഫോർട്ട് കൊച്ചി കാർണിവൽ', 960, 405, 36, (1, 1, 1), 600)
        for k in range(6): glow(ctx, 620 + k*136, 270, 70, (1, 0.9, 0.6), 0.5); ctx.arc(620 + k*136, 270, 12, 0, 2*math.pi); ctx.set_source_rgba(1, 0.95, 0.7, 1); ctx.fill()
        ctx.rectangle(520, 820, 880, 60); ctx.set_source(lin(ctx, 0, 820, 0, 880, [(0, '#6a4422'), (1, '#3a2010')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
        ctx.rectangle(0, 880, W, H - 880); ctx.set_source(lin(ctx, 0, 880, 0, H, [(0, '#3a3530'), (1, '#18161a')])); ctx.fill()
        booth(ctx, 80, 380, 560, 905, '#d8c8a0', 'ടിക്കറ്റ്', '#2a6aa8')
        booth(ctx, 1460, 380, 560, 905, '#e0d0a8', 'ചായ', '#c8302a')
        for k in range(4):         # tea glasses + urn on the tea counter
            rrect(ctx, 1520 + k*40, 690, 26, 40, 4); ctx.set_source_rgba(0.85, 0.55, 0.25, 0.85); ctx.fill()
        rrect(ctx, 1720, 640, 90, 90, 14); ctx.set_source(lin(ctx, 1720, 0, 1810, 0, [(0, '#e8e8ea'), (0.5, '#9a9aa4'), (1, '#e0e0e6')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
        for k in range(3): rrect(ctx, 130 + k*90, 680, 70, 50, 4); ctx.set_source_rgba(*hexc(('#f2d84a', '#ff9a5a', '#7ad0ff')[k])); ctx.fill()   # ticket rolls
        crowd(ctx, 1000, 22, 12, (0.03, 0.03, 0.07, 1), 520, 1400, 0.9)
    return d

def tent13():
    def d(ctx):
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*hexc('#2a1030')); ctx.fill()
        for k in range(14):            # striped canvas, converging to the pole
            ctx.move_to(960, -200); ctx.line_to(k*150 - 80, FLOOR); ctx.line_to((k + 1)*150 - 80, FLOOR); ctx.close_path()
            ctx.set_source(lin(ctx, 0, 0, 0, FLOOR, [(0, '#c8302a' if k % 2 else '#f2e6d0'), (1, dk('#c8302a' if k % 2 else '#f2e6d0', 0.35))])); ctx.fill()
        ctx.rectangle(950, 0, 20, FLOOR); ctx.set_source(lin(ctx, 950, 0, 970, 0, [(0, '#8a5a2e'), (1, '#4a2a10')])); ctx.fill()
        festoon(ctx, 0, 950, 160, 80, 14, ('#fff2c0',)); festoon(ctx, 970, 1920, 160, 80, 14, ('#fff2c0',))
        floor_boards(ctx, FLOOR, '#6a5a4a')
        # mirror table with bulbs (left)
        rrect(ctx, 140, 380, 420, 330, 12); ctx.set_source(lin(ctx, 0, 380, 0, 710, [(0, '#7a5a3a'), (1, '#4a3420')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
        rrect(ctx, 175, 410, 350, 270, 8); ctx.set_source(lin(ctx, 175, 410, 525, 680, [(0, '#c8d8e8'), (0.5, '#8aa0b8'), (1, '#d8e4f0')])); ctx.fill()
        for k in range(8):
            bx = 160 + k*54; glow(ctx, bx, 388, 30, (1, 0.95, 0.75), 0.5); ctx.arc(bx, 388, 10, 0, 2*math.pi); ctx.set_source_rgba(1, 0.97, 0.85, 1); ctx.fill()
        ctx.rectangle(120, 720, 460, 30); ctx.set_source(lin(ctx, 0, 720, 0, 750, [(0, '#a8784a'), (1, '#6a4422')])); ctx.fill()
        ctx.rectangle(140, 750, 420, FLOOR - 750); ctx.set_source(lin(ctx, 0, 750, 0, FLOOR, [(0, '#6a4422'), (1, '#3a2010')])); ctx.fill()
        for k, c in enumerate(('#d8d8e0', '#ffd23f', '#ff6ab0', '#6ad0ff', '#d8d8e0')):     # glitter jars
            jx = 180 + k*80; rrect(ctx, jx, 660, 50, 60, 8); ctx.set_source_rgba(*hexc(c)); ctx.fill_preserve(); outline(ctx, 2, 0.5)
            rnd = random.Random(k)
            for j in range(14): ctx.arc(jx + rnd.uniform(6, 44), 670 + rnd.uniform(0, 44), 1.8, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
        # costume rack (right)
        ctx.rectangle(1300, 330, 520, 12); ctx.set_source_rgba(*hexc('#a8a8b0')); ctx.fill()
        for lx in (1310, 1800): ctx.rectangle(lx, 330, 10, FLOOR - 330); ctx.fill()
        for k, (c, kind) in enumerate((('#ffd23f', 'star'), ('#5ad0ff', 'fish'), ('#ff6ab0', 'dress'), ('#d8d8e0', 'star'), ('#7aff8a', 'dress'), ('#ff8a3a', 'fish'))):
            cx = 1360 + k*80
            ctx.move_to(cx - 30, 345); ctx.line_to(cx + 30, 345); ctx.line_to(cx + 40, 560 + (k % 2)*30); ctx.line_to(cx - 40, 560 + (k % 2)*30); ctx.close_path()
            ctx.set_source(lin(ctx, cx - 40, 0, cx + 40, 0, [(0, dk(c, 0.3)), (0.5, c), (1, dk(c, 0.35))])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
            ctx.arc(cx, 340, 10, math.pi, 2*math.pi); ctx.set_source_rgba(0.6, 0.6, 0.65, 1); ctx.set_line_width(3); ctx.stroke()
    return d

def beach13():
    def d(ctx):
        sky_night(ctx, 640, 13, (1600, 160))
        ctx.rectangle(0, 470, W, 400); ctx.set_source(lin(ctx, 0, 470, 0, 870, [(0, '#1a2a5a'), (1, '#0a1230')])); ctx.fill()
        rnd = random.Random(5)
        for k in range(80): ctx.rectangle(1600 + rnd.uniform(-160, 160), 480 + rnd.uniform(0, 280), rnd.uniform(20, 80), 3); ctx.set_source_rgba(1, 1, 0.85, rnd.uniform(0.15, 0.5)); ctx.fill()
        chinese_net(ctx, 380, 560, 1.0, '#0a0c1e'); chinese_net(ctx, 1100, 520, 0.55, '#0c0e22')
        # laterite sea wall (people stand on the top at WALL_Y); its face goes down to the sand line
        ctx.rectangle(0, WALL_Y, W, H - WALL_Y); ctx.set_source(lin(ctx, 0, WALL_Y, 0, H, [(0, '#8a5a3a'), (1, '#4a2e1c')])); ctx.fill()
        for r in range(6):
            yy = WALL_Y + 30 + r*52
            for k in range(-1, 14):
                rrect(ctx, k*150 + (r % 2)*75, yy, 140, 46, 6); ctx.set_source_rgba(0.35, 0.18, 0.08, 0.35); ctx.set_line_width(3); ctx.stroke()
                rnd2 = random.Random(r*31 + k)
                for j in range(5): ctx.arc(k*150 + (r % 2)*75 + rnd2.uniform(8, 132), yy + rnd2.uniform(6, 40), rnd2.uniform(2, 5), 0, 2*math.pi); ctx.set_source_rgba(0.25, 0.12, 0.05, 0.4); ctx.fill()
        ctx.rectangle(0, WALL_Y, W, 26); ctx.set_source(lin(ctx, 0, WALL_Y, 0, WALL_Y + 26, [(0, '#c8946a'), (1, '#8a5a3a')])); ctx.fill()
        # steps going down (left)
        for k in range(6): ctx.rectangle(1500 + k*30, WALL_Y + 26 + k*50, 260, 50); ctx.set_source(lin(ctx, 0, 0, 0, 50, [(0, '#b07a50'), (1, '#7a4a2a')])); ctx.fill_preserve(); outline(ctx, 2, 0.4)
        street_lamp(ctx, 120, WALL_Y + 4, True)
    return d

bgs.BUILDERS.update({'ext13': ext13, 'ground13': ground13, 'off13': off13, 'stage13': stage13, 'tent13': tent13, 'beach13': beach13})

if __name__ == '__main__':
    for n in ('ext13', 'ground13', 'off13', 'stage13', 'tent13', 'beach13'):
        s = bgs.get(n); small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 960, 540); c = cairo.Context(small); c.scale(0.25, 0.25); c.set_source_surface(s); c.paint()
        small.write_to_png(f'/home/claude/det13/out/bg_{n}.png')
