"""Detective Arjun ep 14 backgrounds: Nila Govt. College, Palakkad (moonless night before the university exam).
'col14' (college exterior at night: starry moonless sky, palmyra palms, two-storey laterite college with arched verandahs,
central clock tower (dial lit, hands drawn dynamically at TOWER), principal's office window, gate + watchman's booth with a lamp),
'off14' (principal's office: window at OFFWIN14 with the distant clock tower (hands dynamic at WCLK), steel almirah at ALM,
bookshelf, name board, wall calendar frame at CAL (page dynamic), notice board; desk + lamp dynamic),
'pond14' (Kunjumon's village pond at night, no moon: palms, his tiled house with a lit window, still water; moon drawn
dynamically for his (false) story), 'hostel14' (staff-hostel room: bed, table, window, laptop drawn dynamically).
Registered into bgs.BUILDERS (2x cached). All signs Malayalam."""
import math, random, cairo, sys
sys.path.append('/home/claude/det'); sys.path.append('/home/claude/pz'); sys.path.append('/home/claude/det6'); sys.path.append('/home/claude/det12'); sys.path.append('/home/claude/det13')
import mlpatch, mltext
from chars import hexc, mix, lt, dk, ellipse, rrect, outline
import bgs
from bgs import lin, rad, glow, palm, W, H
from bgs12 import wall, floor_boards, wainscot, tile_roof, street_lamp, arch_window
from bgs13 import sky_night, poster

FLOOR = 1000
TOWER = (960, 250, 64)          # col14 clock dial centre + radius
OFFWIN14 = (150, 220, 440, 430) # office window x, y, w, h
WCLK = (420, 330, 40)           # distant tower clock seen through the office window
ALM = (1540, 250, 270, 750)     # steel almirah x, y, w, h (bottom at FLOOR)
DESK14 = (960, 840)
CAL = (1250, 235, 200, 250)     # wall calendar frame
GATE_X = 1640
EDGE_Y = 930                    # col14 ground line (people stand here)

def ml(ctx, s, x, y, size, col=(1, 1, 1), maxw=600, stroke=None):
    mltext.draw(ctx, s, x, y, size, color=col, stroke=stroke, max_w=maxw, max_lines=1)

def palmyra(ctx, x, y, s, col='#070a1c'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.set_source_rgba(*hexc(col))
    ctx.move_to(-10, 0); ctx.curve_to(-8, -200, -6, -400, -4, -560); ctx.line_to(6, -560); ctx.curve_to(8, -400, 10, -200, 12, 0); ctx.close_path(); ctx.fill()
    for k in range(18):
        a = -math.pi/2 + (k - 8.5)*0.2; L = 90 + (k % 3)*14
        ctx.save(); ctx.translate(0, -560); ctx.rotate(a); ctx.move_to(0, 0)
        for j in range(7): ctx.line_to(L, (j - 3)*10)
        ctx.close_path(); ctx.fill(); ctx.restore()
    ctx.restore()

def tower_clock_face(ctx, x, y, r, lit=True):
    ctx.arc(x, y, r + 10, 0, 2*math.pi); ctx.set_source(lin(ctx, 0, y - r, 0, y + r, [(0, '#c8a050'), (1, '#6a4a1a')])); ctx.fill()
    if lit: glow(ctx, x, y, r*3, (1, 0.93, 0.7), 0.4)
    ctx.arc(x, y, r, 0, 2*math.pi); ctx.set_source(rad(x, y, 4, r, [(0, (1, 0.98, 0.88, 1)), (1, (0.95, 0.86, 0.6, 1))] if lit else [(0, (0.6, 0.6, 0.6, 1)), (1, (0.4, 0.4, 0.4, 1))])); ctx.fill()
    for k in range(12):
        a = k*math.pi/6; ctx.move_to(x + r*0.82*math.cos(a), y + r*0.82*math.sin(a)); ctx.line_to(x + r*0.95*math.cos(a), y + r*0.95*math.sin(a))
        ctx.set_source_rgba(0.15, 0.1, 0.05, 1); ctx.set_line_width(max(1.5, r*0.06)); ctx.stroke()

def college(ctx, x0, x1, base, lit_office=False):
    """two-storey laterite college with arched verandahs; central tower is drawn separately"""
    top = base - 420
    tile_roof(ctx, x0, x1, top, top - 120, '#8a3422')
    ctx.rectangle(x0, top, x1 - x0, base - top); ctx.set_source(lin(ctx, 0, top, 0, base, [(0, '#c86a3a'), (1, '#7a3a1e')])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
    rnd = random.Random(7)
    for k in range(240):                           # laterite texture
        ctx.arc(rnd.uniform(x0, x1), rnd.uniform(top, base), rnd.uniform(2, 5), 0, 2*math.pi); ctx.set_source_rgba(0.35, 0.12, 0.05, 0.25); ctx.fill()
    ctx.rectangle(x0, top + 200, x1 - x0, 16); ctx.set_source_rgba(*hexc('#f0e6d0')); ctx.fill()     # floor band
    n = int((x1 - x0)/140)
    for row, (yy, hh_) in enumerate(((top + 30, 160), (top + 240, 170))):
        for k in range(n):
            ax = x0 + 20 + k*140
            lit = lit_office and row == 1 and k == 1
            arch_window(ctx, ax, yy, 100, hh_, lit)
    ctx.rectangle(x0 - 10, base - 20, x1 - x0 + 20, 20); ctx.set_source_rgba(*hexc('#5a2a14')); ctx.fill()

def col14():
    def d(ctx):
        sky_night(ctx, 760, 14, None)
        for k in range(9): palmyra(ctx, 60 + k*230 + (k % 2)*60, 720, 0.75 + (k % 3)*0.1)
        ctx.rectangle(0, 700, W, 260); ctx.set_source(lin(ctx, 0, 700, 0, 960, [(0, '#0e1430'), (1, '#1a1a2a')])); ctx.fill()
        college(ctx, 160, 820, 900); college(ctx, 1100, 1560, 900, False)
        # central clock tower
        tx, ty, r = TOWER
        ctx.rectangle(tx - 150, 380, 300, 520); ctx.set_source(lin(ctx, tx - 150, 0, tx + 150, 0, [(0, '#8a4424'), (0.5, '#c86a3a'), (1, '#7a3a1e')])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
        ctx.rectangle(tx - 110, 130, 220, 260); ctx.set_source(lin(ctx, tx - 110, 0, tx + 110, 0, [(0, '#8a4424'), (0.5, '#d07a44'), (1, '#7a3a1e')])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
        ctx.move_to(tx - 140, 135); ctx.line_to(tx, 30); ctx.line_to(tx + 140, 135); ctx.close_path(); ctx.set_source(lin(ctx, 0, 30, 0, 135, [(0, '#a8442a'), (1, '#5a1a0c')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
        tower_clock_face(ctx, tx, ty, r, True)
        rrect(ctx, tx - 130, 420, 260, 70, 10); ctx.set_source(lin(ctx, 0, 420, 0, 490, [(0, '#1a3a6a'), (1, '#0e2446')])); ctx.fill_preserve(); outline(ctx, 3, 0.7)
        ml(ctx, 'നിളാ ഗവ. കോളേജ്', tx, 458, 36, (1, 0.92, 0.6), 240)
        arch_window(ctx, tx - 60, 560, 120, 220, False)
        ctx.rectangle(tx - 70, 800, 140, 100); ctx.set_source_rgba(*hexc('#2a1408')); ctx.fill()
        # gate + watchman's booth (right)
        gx = GATE_X
        for px in (gx, gx + 260): ctx.rectangle(px - 24, 640, 48, 300); ctx.set_source(lin(ctx, px - 24, 0, px + 24, 0, [(0, '#d8d0c0'), (1, '#8a8478')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
        for k in range(12): ctx.rectangle(gx + 30 + k*19, 700, 5, 235); ctx.set_source_rgba(*hexc('#2a2e36')); ctx.fill()
        ctx.rectangle(gx + 24, 700, 212, 8); ctx.rectangle(gx + 24, 820, 212, 8); ctx.set_source_rgba(*hexc('#2a2e36')); ctx.fill()
        rrect(ctx, 1760, 600, 150, 300, 6); ctx.set_source(lin(ctx, 0, 600, 0, 900, [(0, '#e8e0c8'), (1, '#a8a088')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.5)
        ctx.rectangle(1785, 660, 100, 90); ctx.set_source(lin(ctx, 0, 660, 0, 750, [(0, '#ffe6a0'), (1, '#f0a84a')])); ctx.fill_preserve(); outline(ctx, 2, 0.6)
        glow(ctx, 1835, 700, 200, (1, 0.85, 0.5), 0.35)
        tile_roof(ctx, 1760, 1910, 600, 540, '#6a2a1a')
        street_lamp(ctx, 1560, 930, True)
        # ground
        ctx.rectangle(0, 900, W, H - 900); ctx.set_source(lin(ctx, 0, 900, 0, H, [(0, '#2a2620'), (1, '#121010')])); ctx.fill()
        rnd = random.Random(3)
        for k in range(160): ctx.arc(rnd.uniform(0, W), rnd.uniform(910, H), rnd.uniform(1, 3), 0, 2*math.pi); ctx.set_source_rgba(0.6, 0.5, 0.4, 0.15); ctx.fill()
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.02, 0.03, 0.12, 0.18); ctx.fill()
    return d

def off14():
    def d(ctx):
        wall(ctx, 0, FLOOR, '#d8d2b8')
        ctx.rectangle(0, 0, W, 40); ctx.set_source(lin(ctx, 0, 0, 0, 40, [(0, '#4a3420'), (1, '#2a1a0c')])); ctx.fill()
        # window: night, distant clock tower
        x, y, w, h = OFFWIN14
        rrect(ctx, x - 26, y - 26, w + 52, h + 52, 8); ctx.set_source(lin(ctx, 0, 0, 1, 0, [(0, '#6a4a2a'), (1, '#4a2e14')])); ctx.fill()
        ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
        ctx.rectangle(x, y, w, h); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#050822'), (1, '#1a1a40')])); ctx.fill()
        rnd = random.Random(5)
        for k in range(50): ctx.arc(x + rnd.uniform(0, w), y + rnd.uniform(0, h*0.6), rnd.uniform(0.8, 2), 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, rnd.uniform(0.3, 0.8)); ctx.fill()
        cx, cy, r = WCLK
        ctx.rectangle(cx - 70, cy + 20, 140, 400); ctx.set_source(lin(ctx, cx - 70, 0, cx + 70, 0, [(0, '#3a1a0e'), (0.5, '#6a3418'), (1, '#2a1208')])); ctx.fill()
        ctx.move_to(cx - 80, cy - 50); ctx.line_to(cx, cy - 110); ctx.line_to(cx + 80, cy - 50); ctx.close_path(); ctx.set_source_rgba(*hexc('#3a1208')); ctx.fill()
        ctx.rectangle(cx - 60, cy - 52, 120, 80); ctx.set_source_rgba(*hexc('#4a2010')); ctx.fill()
        tower_clock_face(ctx, cx, cy, r, True)
        for k in range(3): palmyra(ctx, x + 40 + k*170, y + h + 40, 0.5, '#04061a')
        ctx.restore()
        for k in range(1, 4): ctx.rectangle(x + w*k/4 - 4, y, 8, h); ctx.set_source_rgba(*hexc('#3a3e46')); ctx.fill()   # iron bars
        ctx.rectangle(x, y + h/2 - 4, w, 8); ctx.set_source_rgba(*hexc('#4a2e14')); ctx.fill()
        ctx.rectangle(x - 40, y + h + 24, w + 80, 22); ctx.set_source_rgba(*hexc('#5a3418')); ctx.fill()
        # name board
        rrect(ctx, 760, 110, 400, 80, 10); ctx.set_source(lin(ctx, 0, 110, 0, 190, [(0, '#2a2a2e'), (1, '#121214')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
        ml(ctx, 'പ്രിൻസിപ്പൽ', 960, 152, 44, (1, 0.85, 0.35), 360)
        # notice board + framed landscape
        rrect(ctx, 700, 250, 480, 300, 10); ctx.set_source(lin(ctx, 0, 250, 0, 550, [(0, '#b07a46'), (1, '#8a5a2e')])); ctx.fill_preserve(); outline(ctx, 4, 0.6)
        rrect(ctx, 716, 266, 448, 268, 6); ctx.set_source_rgba(*hexc('#c8945a')); ctx.fill()
        poster(ctx, 735, 285, 150, 190, '#2a6aa8', 'പരീക്ഷ', 'തിങ്കൾ 10 AM')
        poster(ctx, 905, 282, 120, 150, '#2a8a4a', 'ടൈംടേബിൾ', '2027')
        poster(ctx, 1045, 290, 105, 170, '#c8302a', 'അറിയിപ്പ്', 'യോഗം')
        # calendar frame (page drawn dynamically)
        cx_, cy_, cw, ch_ = CAL
        ctx.rectangle(cx_ + cw/2 - 3, cy_ - 30, 6, 32); ctx.set_source_rgba(0.3, 0.3, 0.3, 1); ctx.fill()
        # bookshelf (right of the window, behind the desk)
        rrect(ctx, 1240, 520, 250, 480, 8); ctx.set_source(lin(ctx, 1240, 0, 1490, 0, [(0, '#6a4020'), (1, '#4a2a10')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
        for k in range(3):
            yy = 540 + k*150; ctx.rectangle(1255, yy + 130, 220, 10); ctx.set_source_rgba(*hexc('#3a200c')); ctx.fill()
            for j in range(7): rrect(ctx, 1262 + j*30, yy + 30 + (j % 3)*8, 24, 100 - (j % 3)*8, 3); ctx.set_source_rgba(*hexc(('#8a2a2a', '#2a4a8a', '#c8a030', '#2a6a4a', '#6a2a6a')[(j + k) % 5])); ctx.fill()
        # steel almirah
        ax, ay, aw, ah = ALM
        ctx.rectangle(ax - 10, FLOOR - 6, aw + 20, 10); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
        wainscot(ctx, 820, FLOOR, '#6a4426')
        floor_boards(ctx, FLOOR, '#7a5a3a')
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.05, 0.05, 0.2, 0.12); ctx.fill()
    return d

def pond14():
    def d(ctx):
        sky_night(ctx, 640, 21, None)
        ctx.rectangle(0, 560, W, 100); ctx.set_source_rgba(*hexc('#060818')); ctx.fill()
        for k in range(12): palm(ctx, 40 + k*170, 600 + (k % 3)*10, 0.6 + (k % 2)*0.15, '#04061a')
        # Kunjumon's tiled house (far right) with a lit window
        tile_roof(ctx, 1380, 1780, 460, 380, '#3a1a10')
        ctx.rectangle(1380, 460, 400, 160); ctx.set_source_rgba(*hexc('#1a1820')); ctx.fill()
        ctx.rectangle(1520, 500, 70, 60); ctx.set_source(lin(ctx, 0, 500, 0, 560, [(0, '#ffe6a0'), (1, '#f0a84a')])); ctx.fill(); glow(ctx, 1555, 530, 140, (1, 0.8, 0.4), 0.35)
        # pond
        ctx.rectangle(0, 640, W, 280); ctx.set_source(lin(ctx, 0, 640, 0, 920, [(0, '#0a1030'), (1, '#060a1c')])); ctx.fill()
        rnd = random.Random(8)
        for k in range(60): ctx.rectangle(rnd.uniform(0, W), rnd.uniform(650, 910), rnd.uniform(30, 120), 2); ctx.set_source_rgba(0.5, 0.6, 0.9, rnd.uniform(0.04, 0.12)); ctx.fill()
        ctx.rectangle(1520, 650, 70, 120); ctx.set_source(lin(ctx, 0, 650, 0, 770, [(0, (1, 0.8, 0.4, 0.25)), (1, (1, 0.8, 0.4, 0))])); ctx.fill()
        # near bank with laterite steps
        ctx.rectangle(0, 900, W, H - 900); ctx.set_source(lin(ctx, 0, 900, 0, H, [(0, '#2a2218'), (1, '#100c08')])); ctx.fill()
        for k in range(4): ctx.rectangle(500 + k*20, 900 - k*0 + k*40, 600 - k*40, 40); ctx.set_source(lin(ctx, 0, 0, 0, 40, [(0, '#8a4a2a'), (1, '#5a2a14')])); ctx.fill_preserve(); outline(ctx, 2, 0.4)
        for k in range(30):
            x = rnd.uniform(0, W); ctx.move_to(x, 905); ctx.line_to(x + rnd.uniform(-20, 20), 905 - rnd.uniform(30, 90)); ctx.set_source_rgba(0.05, 0.08, 0.05, 1); ctx.set_line_width(4); ctx.stroke()
    return d

def hostel14():
    def d(ctx):
        wall(ctx, 0, FLOOR, '#b8c8c0')
        ctx.rectangle(0, 0, W, 30); ctx.set_source_rgba(*hexc('#3a4a44')); ctx.fill()
        rrect(ctx, 1300, 200, 380, 360, 8); ctx.set_source(lin(ctx, 0, 200, 0, 560, [(0, '#050822'), (1, '#1a1a40')])); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#e8e8e0')); ctx.set_line_width(16); ctx.stroke()
        rnd = random.Random(4)
        for k in range(30): ctx.arc(1310 + rnd.uniform(0, 360), 210 + rnd.uniform(0, 250), rnd.uniform(0.8, 2), 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, rnd.uniform(0.3, 0.8)); ctx.fill()
        ctx.rectangle(1486, 200, 8, 360); ctx.set_source_rgba(*hexc('#e8e8e0')); ctx.fill()
        # bed
        rrect(ctx, 80, 700, 620, 160, 12); ctx.set_source(lin(ctx, 0, 700, 0, 860, [(0, '#e8e0f0'), (1, '#a8a0b8')])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
        rrect(ctx, 100, 660, 200, 70, 20); ctx.set_source_rgba(*hexc('#f8f8ff')); ctx.fill_preserve(); outline(ctx, 2, 0.4)
        ctx.rectangle(80, 860, 620, 140); ctx.set_source_rgba(*hexc('#5a3a22')); ctx.fill()
        # shelf with files
        rrect(ctx, 760, 260, 420, 40, 6); ctx.set_source_rgba(*hexc('#6a4a2a')); ctx.fill()
        for j in range(9): rrect(ctx, 780 + j*42, 170, 34, 90, 3); ctx.set_source_rgba(*hexc(('#c8302a', '#2a6aa8', '#d8a020', '#2a8a4a')[j % 4])); ctx.fill()
        floor_boards(ctx, FLOOR, '#8a7a6a')
    return d

bgs.BUILDERS.update({'col14': col14, 'off14': off14, 'pond14': pond14, 'hostel14': hostel14})

if __name__ == '__main__':
    import os; os.makedirs('/home/claude/det14/out', exist_ok=True)
    for n in ('col14', 'off14', 'pond14', 'hostel14'):
        s = bgs.get(n); small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 960, 540); c = cairo.Context(small); c.scale(0.25, 0.25); c.set_source_surface(s); c.paint()
        small.write_to_png(f'/home/claude/det14/out/bg_{n}.png')
