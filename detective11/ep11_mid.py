# ================================================================== episode 11 cast / props / worlds / cards
def ftext(ctx, s, x, y, size, col='#ffffff', maxw=1700, alpha=1.0, stroke=None, sw=None):
    while size > 14 and text_w(ctx, s, size) > maxw: size *= 0.93
    return text(ctx, s, x, y, size, col, alpha=alpha, stroke=stroke, sw=sw)

GOVIND = dict(name='GOVINDAN', h=0.91, sex='m', skin='#c08a60', hair='#e4e2dc', hairstyle='receding', stache='thick_grey', beard=None,
              top='work', top_col='#f2e2b8', shirt='#f2e2b8', bottom='mundu', bot_col='#faf6ea', border='#d8a83a', shoe='chappal_blue',
              hat=None, glasses='round', build=1.0, chandan=True)
VIKRAM = dict(name='VIKRAMAN', h=1.0, sex='m', skin='#c8946a', hair='#17120f', hairstyle='combed_grey', stache='neat', beard=None,
              top='blazer', top_col='#1f5a54', shirt='#f4ead2', tie='#c83a3a', bottom='trousers', bot_col='#23303a', shoe='leather_black',
              hat=None, glasses=None, build=1.08)
SHEELA = dict(name='SHEELA', h=0.87, sex='f', skin='#c48a5c', hair='#120e0c', hairstyle='bun', stache=None, beard=None,
              top='saree', top_col='#c22a6a', shirt='#e0a82a', bottom='saree', bot_col='#c22a6a', border='#f0c24a', shoe='flat_sandal',
              hat=None, glasses=None, build=0.92)
SALEEM = dict(name='SALEEM', h=0.96, sex='m', skin='#b07a50', hair='#15110e', hairstyle='short', stache='light', beard='short',
              top='uniform', top_col='#2f5aa0', shirt='#2f5aa0', bottom='trousers', bot_col='#1c2c50', shoe='leather_black',
              hat=None, glasses=None, build=0.98)
BABU11 = dict(name='BABU11', h=0.92, sex='m', skin='#9a6440', hair='#15110e', hairstyle='curly', stache='thick_grey', beard=None,
              top='work', top_col='#e07a2a', shirt='#e07a2a', bottom='mundu', bot_col='#f4f1e8', border='#2a7a4a', shoe='chappal_blue',
              hat=None, glasses=None, build=1.05)
SPEC.update({'A': ARJUN, 'M': MEENU, 'O': GOVIND, 'V': VIKRAM, 'D': SHEELA, 'S': SALEEM, 'T': BABU11, 'P': POLICE})
SI = 0.62; F = FLOOR + 14

_orig_head = chars.head
def my_head(ctx, spec, g, pose, t):
    _orig_head(ctx, spec, g, pose, t)
    if spec.get('chandan'):
        x = pose.get('face', 1)*g['rx']*0.10; y = g['hc'] - g['ry']*0.42
        for dy in (-0.1, 0.02, 0.14): rrect(ctx, x - g['rx']*0.26, y + dy*g['ry'], g['rx']*0.52, g['ry']*0.06, 3); ctx.set_source_rgba(*hexc('#fff0c8')); ctx.fill()
        ctx.arc(x, y + g['ry']*0.05, g['rx']*0.07, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d0302a')); ctx.fill()
chars.head = my_head

# ------------------------------------------------------------------ props
GOLD = [(0, '#8a5a10'), (0.25, '#f8d868'), (0.5, '#fff4b8'), (0.7, '#e0a828'), (1, '#7a4a0c')]
def spark(ctx, x, y, r, a=1.0):
    if a <= 0.02 or r <= 0.1: return
    ctx.save(); ctx.translate(x, y); ctx.set_source_rgba(1, 1, 1, a)
    for k in range(2):
        ctx.move_to(0, -r); ctx.line_to(r*0.14, 0); ctx.line_to(0, r); ctx.line_to(-r*0.14, 0); ctx.close_path(); ctx.fill(); ctx.rotate(math.pi/2)
    ctx.restore()

def idol(ctx, x, y, s=1.0, t=0.0, shine=True):
    """golden flute-playing Krishna idol with an arch; (x, y) = base centre, ~420 tall at s=1"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    def gf(x0, x1, w=2.5): ctx.set_source(lin(ctx, x0, 0, x1, 0, GOLD)); ctx.fill_preserve(); ctx.set_source_rgba(0.3, 0.16, 0.02, 0.75); ctx.set_line_width(w); ctx.stroke()
    ctx.move_to(-118, -60); ctx.line_to(-118, -250); ctx.curve_to(-118, -440, 118, -440, 118, -250); ctx.line_to(118, -60); ctx.line_to(92, -60); ctx.line_to(92, -250); ctx.curve_to(92, -402, -92, -402, -92, -250); ctx.line_to(-92, -60); ctx.close_path(); gf(-118, 118)   # arch
    for k in range(15):
        a = math.pi + k*math.pi/14; px, py = 112*math.cos(a), -256 + 136*math.sin(a); ctx.arc(px, py, 11, 0, 2*math.pi); gf(px - 11, px + 11, 1.6)
    rrect(ctx, -135, -26, 270, 26, 6); gf(-135, 135); rrect(ctx, -118, -46, 236, 22, 5); gf(-118, 118)
    for k in range(7): px = -84 + k*28; ctx.move_to(px - 17, -44); ctx.curve_to(px - 20, -66, px - 6, -78, px, -84); ctx.curve_to(px + 6, -78, px + 20, -66, px + 17, -44); ctx.close_path(); gf(px - 18, px + 18, 1.8)
    # legs (one crossed) + dhoti
    ctx.move_to(-30, -190); ctx.curve_to(-46, -150, -34, -110, -26, -76); ctx.line_to(-4, -76); ctx.curve_to(-6, -110, 2, -140, 6, -160); ctx.curve_to(14, -130, -2, -110, -24, -84); ctx.line_to(-8, -74); ctx.curve_to(34, -100, 48, -140, 34, -192); ctx.close_path(); gf(-46, 46)
    for k in range(4): ctx.move_to(-28 + k*17, -184); ctx.curve_to(-32 + k*16, -150, -26 + k*10, -120, -20 + k*7, -96); ctx.set_source_rgba(0.45, 0.25, 0.04, 0.6); ctx.set_line_width(2.2); ctx.stroke()
    ctx.move_to(0, -190); ctx.curve_to(-12, -160, -8, -130, 2, -116); ctx.curve_to(10, -130, 14, -160, 6, -190); ctx.close_path(); gf(-12, 14, 1.8)
    ctx.move_to(-30, -188); ctx.curve_to(-24, -215, -40, -244, -38, -262); ctx.line_to(40, -266); ctx.curve_to(42, -240, 28, -215, 36, -190); ctx.close_path(); gf(-40, 42)         # torso
    rrect(ctx, -34, -198, 72, 13, 5); gf(-34, 38, 1.8)
    ctx.arc(1, -262, 22, 0.1, math.pi - 0.1); ctx.set_source_rgba(0.45, 0.25, 0.04, 0.7); ctx.set_line_width(4); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)                                                                                  # arms
    for pts in (((-34, -254), (-54, -226), (4, -276)), ((36, -256), (72, -238), (46, -280))):
        for (w_, c) in ((21, '#5a3408'), (16, '#eec04a')): ctx.move_to(*pts[0]); ctx.line_to(*pts[1]); ctx.line_to(*pts[2]); ctx.set_source_rgba(*hexc(c)); ctx.set_line_width(w_); ctx.stroke()
    ctx.arc(2, -302, 27, 0, 2*math.pi); gf(-25, 29)                                                                                                                   # head
    for ex in (-8, 10): ctx.move_to(ex - 5, -303); ctx.curve_to(ex - 2, -307, ex + 3, -307, ex + 5, -303); ctx.set_source_rgba(0.3, 0.14, 0.02, 1); ctx.set_line_width(2.4); ctx.stroke()
    ctx.move_to(-5, -289); ctx.curve_to(0, -284, 6, -284, 10, -289); ctx.stroke()
    ctx.move_to(-26, -316); ctx.line_to(-18, -356); ctx.line_to(2, -374); ctx.line_to(22, -356); ctx.line_to(30, -316); ctx.curve_to(14, -326, -10, -326, -26, -316); ctx.close_path(); gf(-26, 30)   # crown
    ctx.move_to(20, -352); ctx.curve_to(48, -366, 46, -400, 28, -410); ctx.curve_to(12, -396, 10, -370, 20, -352); ctx.close_path(); gf(10, 48, 1.8); ctx.arc(29, -384, 7, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1a8a7a')); ctx.fill()
    ctx.move_to(-42, -268); ctx.line_to(96, -290); ctx.set_source_rgba(*hexc('#5a3408')); ctx.set_line_width(11); ctx.stroke(); ctx.move_to(-42, -268); ctx.line_to(96, -290); ctx.set_source_rgba(*hexc('#fff0a0')); ctx.set_line_width(6); ctx.stroke()
    for gx, gy in ((1, -340), (3, -238)): ctx.arc(gx, gy, 6, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d8203a')); ctx.fill()
    if shine:
        for k, (px, py) in enumerate(((-84, -330), (60, -220), (-30, -120), (100, -90), (10, -372))): a = max(0, math.sin(t*2.6 + k*1.7)); spark(ctx, px, py, 34*a, a)
    ctx.restore()

def idol_box(ctx, x, y, s=1.0, full=True, t=0.0, open_=True):
    """velvet-lined wooden travel box standing open; (x, y) = bottom centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 2, 190, 13); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    if open_:
        for sx in (-1, 1):
            ctx.move_to(sx*84, -250); ctx.line_to(sx*176, -232); ctx.line_to(sx*176, 8); ctx.line_to(sx*84, 0); ctx.close_path(); ctx.set_source(lin(ctx, sx*84, 0, sx*176, 0, [(0, '#8a1428'), (1, '#c02a42')])); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#6a3414')); ctx.set_line_width(8); ctx.stroke()
        rrect(ctx, -92, -258, 184, 260, 10); ctx.set_source_rgba(*hexc('#6a3414')); ctx.fill(); rrect(ctx, -80, -246, 160, 236, 8); ctx.set_source(rad(0, -120, 10, 160, [(0, hexc('#c83048')), (1, hexc('#5a0c1c'))])); ctx.fill()
        if full: idol(ctx, 0, -14, 0.53, t)
        else: ellipse(ctx, 0, -20, 58, 9); ctx.set_source_rgba(0, 0, 0, 0.4); ctx.fill()
    else:
        rrect(ctx, -92, -258, 184, 260, 10); ctx.set_source(lin(ctx, -92, 0, 92, 0, [(0, '#a8662e'), (0.5, '#7a4220'), (1, '#4a220c')])); ctx.fill_preserve(); outline(ctx, 3, 0.6)
        for yy in (-220, -50): ctx.rectangle(-92, yy, 184, 12); ctx.set_source(lin(ctx, -92, 0, 92, 0, BRASS)); ctx.fill()
        rrect(ctx, -16, -150, 32, 40, 6); ctx.set_source(lin(ctx, -16, 0, 16, 0, BRASS)); ctx.fill()
    ctx.restore()

def cup(ctx, x, y, s=1.0, level=1.0, wet=False, t=0.0, steam=False):
    """white tea cup on a saucer; (x, y) = saucer centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if wet:
        for (px, py, rx, ry) in ((-120, 26, 70, 13), (110, 30, 90, 14), (20, 40, 120, 14)): ellipse(ctx, px, py, rx, ry); ctx.set_source(lin(ctx, 0, py - ry, 0, py + ry, [(0, '#c88a4a'), (1, '#8a5220')])); ctx.fill(); ellipse(ctx, px - rx*0.2, py - ry*0.3, rx*0.4, ry*0.25); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
    ellipse(ctx, 0, 14, 150, 28); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    ellipse(ctx, 0, 4, 150, 28); ctx.set_source(lin(ctx, -150, 0, 150, 0, [(0, '#ffffff'), (0.6, '#f0ece4'), (1, '#b8b4b0')])); ctx.fill_preserve(); outline(ctx, 2, 0.35)
    ellipse(ctx, 0, 0, 128, 21); ctx.set_source_rgba(*hexc('#1f6a8a')); ctx.set_line_width(4); ctx.stroke()
    ellipse(ctx, 0, 1, 104, 15); ctx.set_source_rgba(*(hexc('#a86a2c') if wet else hexc('#e4e0d8'))); ctx.fill()
    if wet: ellipse(ctx, -30, -3, 40, 4); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    ctx.arc(92, -62, 34, -1.5, 1.6); ctx.set_source_rgba(*hexc('#c8c4be')); ctx.set_line_width(17); ctx.stroke(); ctx.arc(92, -62, 34, -1.5, 1.6); ctx.set_source_rgba(*hexc('#ffffff')); ctx.set_line_width(12); ctx.stroke()
    ctx.move_to(-92, -116); ctx.curve_to(-88, -30, -56, 4, -40, 4); ctx.line_to(40, 4); ctx.curve_to(56, 4, 88, -30, 92, -116); ctx.close_path(); ctx.set_source(lin(ctx, -92, 0, 92, 0, [(0, '#ffffff'), (0.55, '#f4f0ea'), (1, '#b4b0ac')])); ctx.fill_preserve(); outline(ctx, 2, 0.35)
    for k in range(5): ctx.arc(-58 + k*29, -62 + 8*math.sin(k*1.5), 8, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1f6a8a', 0.85)); ctx.fill()
    ellipse(ctx, 0, -116, 92, 19); ctx.set_source_rgba(*hexc('#f6f2ea')); ctx.fill_preserve(); outline(ctx, 2, 0.3)
    k = 0.94 if level > 0.8 else (0.80 if level > 0.1 else 0.6); dy = 0 if level > 0.8 else 7
    ellipse(ctx, 0, -115 + dy, 86*k + (2 if level > 0.8 else 0), 15.5*k); ctx.set_source(lin(ctx, -80, 0, 80, 0, [(0, '#d89a5a'), (1, '#a8662c')]) if level > 0.1 else lin(ctx, -80, 0, 80, 0, [(0, '#d8d4cc'), (1, '#fffdf8')])); ctx.fill()
    if level > 0.1: ellipse(ctx, -24, -119 + dy, 30, 4); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    if wet:
        for (dx, L) in ((-60, 70), (-20, 92), (34, 80), (66, 50)): ctx.move_to(dx, -104); ctx.curve_to(dx*0.95, -104 + L*0.4, dx*0.8, -104 + L*0.8, dx*0.75, -104 + L); ctx.set_source_rgba(*hexc('#a86a2c', 0.85)); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    if steam:
        for j in range(3): u = (t*0.4 + j/3) % 1; ellipse(ctx, -36 + j*36 + 12*math.sin(u*6 + j), -136 - 120*u, 12 + 14*u, 16 + 12*u); ctx.set_source_rgba(1, 1, 1, 0.22*(1 - u)); ctx.fill()
    ctx.restore()

def bucket(ctx, x, y, s=1.0, mode='flat', t=0.0):
    """red fire bucket hanging from the brass rail; (x, y) = rim centre. mode flat | heap | dug"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-76, 0); ctx.curve_to(-70, -96, 70, -96, 76, 0); ctx.set_source_rgba(*hexc('#b8b8c4')); ctx.set_line_width(7); ctx.stroke()
    ellipse(ctx, 0, 0, 80, 17); ctx.set_source_rgba(*hexc('#6a0c14')); ctx.fill()
    if mode == 'flat': ellipse(ctx, 0, 3, 73, 13); ctx.set_source(lin(ctx, -73, 0, 73, 0, [(0, '#f0d49a'), (1, '#c09a5a')])); ctx.fill()
    else:
        hgt = 50 if mode == 'heap' else 16
        ctx.move_to(-74, 2); ctx.curve_to(-50, -6, -34, -hgt, 2, -hgt - 4); ctx.curve_to(36, -hgt, 52, -8, 74, 2); ctx.curve_to(50, 18, -50, 18, -74, 2); ctx.close_path(); ctx.set_source(lin(ctx, -74, 0, 74, 0, [(0, '#f6dea8'), (0.5, '#e0bc7a'), (1, '#a8803e')])); ctx.fill()
    rnd = random.Random(3)
    for k in range(40): ctx.arc(rnd.uniform(-58, 58), rnd.uniform(-6, 8), 1.7, 0, 2*math.pi); ctx.set_source_rgba(0.4, 0.26, 0.1, 0.5); ctx.fill()
    ctx.move_to(-80, 2); ctx.curve_to(-70, 24, 70, 24, 80, 2); ctx.line_to(58, 168); ctx.curve_to(40, 180, -40, 180, -58, 168); ctx.close_path(); ctx.set_source(lin(ctx, -80, 0, 80, 0, [(0, '#f05048'), (0.35, '#d8202a'), (1, '#7a0c16')])); ctx.fill_preserve(); outline(ctx, 3, 0.55)
    ctx.move_to(-80, 2); ctx.curve_to(-70, 24, 70, 24, 80, 2); ctx.set_source_rgba(1, 0.7, 0.65, 0.9); ctx.set_line_width(5); ctx.stroke(); text(ctx, 'മണൽ', 0, 112, 46, '#ffffff'); ctx.restore()

def spilled_sand(ctx, x, y, s=1.0, n=170):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for (dx, rx) in ((0, 74), (46, 40), (-52, 36)): ellipse(ctx, dx, 0, rx, rx*0.2); ctx.set_source(lin(ctx, 0, -12, 0, 12, [(0, '#f6dea8'), (1, '#b88e4c')])); ctx.fill()
    rnd = random.Random(9)
    for k in range(n): a = rnd.uniform(0, 6.28); r = rnd.gauss(0, 60); ellipse(ctx, r*1.5*math.cos(a), r*0.32*math.sin(a), 2.6, 1.7); ctx.set_source_rgba(*hexc('#e8c88a')); ctx.fill()
    ctx.restore()

def flask(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -34, -150, 68, 150, 12); ctx.set_source(lin(ctx, -34, 0, 34, 0, [(0, '#5a8ad8'), (0.4, '#2a5aa8'), (1, '#142c5a')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.5); rrect(ctx, -28, -190, 56, 46, 10); ctx.set_source(lin(ctx, -28, 0, 28, 0, [(0, '#f4f6fa'), (0.5, '#c8ccd4'), (1, '#80848e')])); ctx.fill()
    ctx.rectangle(-34, -104, 68, 10); ctx.rectangle(-34, -40, 68, 10); ctx.set_source_rgba(*hexc('#e8ecf4')); ctx.fill(); ctx.restore()

def kettle(ctx, x, y, s=1.0, tilt=0.0, f=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*f, s); ctx.rotate(tilt)
    ctx.move_to(52, -44); ctx.curve_to(90, -50, 88, -92, 112, -104); ctx.line_to(122, -94); ctx.curve_to(104, -76, 108, -24, 56, -12); ctx.close_path(); ctx.set_source(lin(ctx, 50, 0, 120, 0, [(0, '#c8ccd4'), (1, '#8a8e98')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    ctx.move_to(-62, 0); ctx.curve_to(-80, -70, -44, -108, 0, -108); ctx.curve_to(44, -108, 80, -70, 62, 0); ctx.close_path(); ctx.set_source(lin(ctx, -70, 0, 70, 0, [(0, '#f6f8fc'), (0.4, '#c8ccd6'), (1, '#6a6e7a')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.5)
    ellipse(ctx, 0, -108, 30, 8); ctx.set_source_rgba(*hexc('#e8ecf2')); ctx.fill(); ctx.arc(0, -120, 9, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2a2a30')); ctx.fill(); ctx.arc(0, -100, 62, math.pi*1.08, math.pi*1.92); ctx.set_source_rgba(*hexc('#3a2a20')); ctx.set_line_width(9); ctx.stroke(); ctx.restore()

def bells(ctx, x, y, s=1.0, t=0.0, shake=1.0):
    """chilanka: dance anklet, rows of brass bells on red cloth"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.12*math.sin(t*16)*shake); ctx.scale(s, s)
    rrect(ctx, -110, -60, 220, 110, 20); ctx.set_source(lin(ctx, 0, -60, 0, 50, [(0, '#c8283a'), (1, '#7a1020')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    for r in range(4):
        for k in range(8): px, py = -94 + k*27, -42 + r*27; ctx.arc(px, py, 12, 0, 2*math.pi); ctx.set_source(rad(px - 3, py - 4, 1, 13, [(0, hexc('#fff0a0')), (0.6, hexc('#e0a828')), (1, hexc('#8a5a10'))])); ctx.fill(); ctx.rectangle(px - 5, py + 4, 10, 2.4); ctx.set_source_rgba(0.3, 0.15, 0, 1); ctx.fill()
    ctx.restore()

def phone11(ctx, x, y, s=1.0, t=0.0, spike=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); rrect(ctx, -110, -210, 220, 420, 30); ctx.set_source_rgba(0.06, 0.06, 0.09, 1); ctx.fill(); rrect(ctx, -98, -190, 196, 380, 16); ctx.set_source(lin(ctx, 0, -190, 0, 190, [(0, '#1a1e3a'), (1, '#3a1a4a')])); ctx.fill()
    ftext(ctx, 'റെക്കോർഡ്', 0, -130, 32, '#ffffff', 180)
    rnd = random.Random(2)
    for k in range(19):
        h_ = (12 + 40*rnd.random())*(0.7 + 0.3*math.sin(t*8 + k)) if not (spike and 9 <= k <= 13) else 120
        ctx.rectangle(-86 + k*9.2, -20 - h_/2, 5.5, h_); ctx.set_source_rgba(*hexc('#ff5a4a' if spike and 9 <= k <= 13 else '#7affd0')); ctx.fill()
    ctx.arc(0, 120, 34, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e8283a')); ctx.fill(); rrect(ctx, -12, 108, 24, 24, 4); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill(); ctx.restore()

def book(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sx in (-1, 1): ctx.move_to(0, -44); ctx.curve_to(sx*30, -60, sx*70, -56, sx*92, -46); ctx.line_to(sx*92, 40); ctx.curve_to(sx*70, 30, sx*30, 28, 0, 44); ctx.close_path(); ctx.set_source(lin(ctx, 0, 0, sx*92, 0, [(0, '#8a2a2a'), (1, '#c84a3a')])); ctx.fill_preserve(); outline(ctx, 2, 0.5)
    ctx.restore()

def shoe(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-150, -110); ctx.curve_to(-160, -40, -165, 20, -160, 40); ctx.line_to(170, 40); ctx.curve_to(196, 10, 170, -22, 110, -34); ctx.curve_to(50, -46, 10, -70, -20, -110); ctx.close_path(); ctx.set_source(lin(ctx, 0, -110, 0, 40, [(0, '#5a4038'), (0.5, '#2a1a18'), (1, '#100808')])); ctx.fill_preserve(); outline(ctx, 4, 0.7)
    ellipse(ctx, -85, -110, 66, 15); ctx.set_source_rgba(*hexc('#8a6a4a')); ctx.fill(); rrect(ctx, -164, 36, 340, 18, 6); ctx.set_source_rgba(*hexc('#0a0606')); ctx.fill(); rrect(ctx, -164, 50, 90, 22, 4); ctx.fill()
    for k in range(3): ctx.move_to(0 + k*30, -78 + k*13); ctx.line_to(22 + k*30, -52 + k*9)
    ctx.set_source_rgba(*hexc('#d8c8a8')); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(60, -30); ctx.curve_to(110, -24, 150, -10, 164, 8); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(7); ctx.stroke(); ctx.restore()

_orig_prop = chars.draw_prop
def my_prop(ctx, prop, x, y, hh, f, side, t):
    if prop == 'kettle': kettle(ctx, x, y + hh*0.75, hh/110, 0.0, f)
    elif prop == 'kettle_pour':
        kx, ky = x + f*hh*0.1, y - hh*0.12; kettle(ctx, kx, ky, hh/110, 0.42, f)
        sx_, sy_ = kx + f*hh*1.36, ky - hh*0.36; ctx.move_to(sx_, sy_); ctx.curve_to(sx_ + f*hh*0.1, sy_ + hh*0.3, sx_ + f*hh*0.12, sy_ + hh*0.6, sx_ + f*hh*0.12, sy_ + hh*1.1); ctx.set_source_rgba(*hexc('#b8743a')); ctx.set_line_width(hh*0.09); ctx.stroke()
    elif prop == 'idol': idol(ctx, x + f*hh*0.1, y + hh*0.9, hh/190, t)
    elif prop == 'bells': bells(ctx, x, y + hh*0.25, hh/170, t)
    elif prop == 'phone': phone11(ctx, x, y - hh*0.2, hh/480, t)
    elif prop == 'book': book(ctx, x + f*hh*0.2, y - hh*0.1, hh/130)
    elif prop == 'flask': flask(ctx, x, y + hh*0.3, hh/130)
    elif prop == 'towel': rrect(ctx, x - hh*0.2, y - hh*0.1, hh*0.4, hh*0.95, hh*0.08); ctx.set_source(lin(ctx, x - hh*0.2, 0, x + hh*0.2, 0, [(0, '#ffffff'), (1, '#c8d0dc')])); ctx.fill(); [(ctx.rectangle(x - hh*0.2, y + hh*(0.6 + k*0.1), hh*0.4, hh*0.04), ctx.set_source_rgba(*hexc('#d8303a')), ctx.fill()) for k in range(2)]
    else: _orig_prop(ctx, prop, x, y, hh, f, side, t)
chars.draw_prop = my_prop

_ST = []
def stamp(ctx, lab, x=1740, y=90): _ST.append(lab)      # drawn in SCREEN space after the camera (draw_frame)
def stamp_now(ctx, lab, x=1740, y=90):
    w = text_w(ctx, lab, 34) + 40; x = min(x, W - w/2 - 30)
    rrect(ctx, x - w/2, y - 34, w, 62, 10); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.78); ctx.fill(); text(ctx, lab, x, y + 10, 34, '#ffd23f')
def sepia(ctx): ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.55, 0.38, 0.15, 0.30); ctx.fill()
def nightwash(ctx, a=0.45): ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.02, 0.04, 0.16, a); ctx.fill()

def people_draw(ctx, t, b, people, floor_default):
    for (k, x, y, s, po) in sorted(people, key=lambda p: (p[2] if p[2] is not None else floor_default, p[1])):
        pp = dict(face=1, expr='neutral'); pp.update(po); pp['talk'] = talk_of(b, k, t)
        human(ctx, x, y if y is not None else floor_default, s, SPEC[k], pp, t)

def seated(ctx, t, b, k, x, pose, seat=796):
    """person sitting on a berth, knees towards the viewer"""
    sp = SPEC[k]; g = geo(sp); s = SI; pp = dict(face=1, expr='neutral'); pp.update(pose); pp['talk'] = talk_of(b, k, t)
    ctx.save(); ctx.rectangle(x - 400, 0, 800, seat + 14); ctx.clip(); human(ctx, x, seat - g['hy']*s, s, sp, pp, t, shadow=False); ctx.restore()
    col = sp['top_col'] if sp['top'] == 'kurta' else sp['bot_col']; kn = seat + 62; fl = 992
    for sd in (-1, 1): ctx.save(); ctx.translate(x + sd*36, fl); ctx.scale(s, s); chars.shoe(ctx, sp, 0, 0, g['hh'], pp['face'], sd); ctx.restore()
    if sp['bottom'] in ('mundu', 'saree'):
        ctx.move_to(x - 66, seat); ctx.line_to(x + 66, seat); ctx.curve_to(x + 92, kn, x + 78, kn + 40, x + 80, fl - 14); ctx.line_to(x - 80, fl - 14); ctx.curve_to(x - 78, kn + 40, x - 92, kn, x - 66, seat); ctx.close_path(); ctx.set_source(lin(ctx, x - 90, 0, x + 90, 0, [(0, lt(col, 0.06)), (0.6, col), (1, dk(col, 0.28))])); ctx.fill_preserve(); outline(ctx, 2.4, 0.4)
        ctx.rectangle(x - 80, fl - 26, 160, 12); ctx.set_source_rgba(*hexc(sp['border'])); ctx.fill(); ctx.move_to(x, kn); ctx.line_to(x - 4, fl - 26); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(4); ctx.stroke()
        ctx.move_to(x - 70, seat + 30); ctx.curve_to(x - 30, kn + 14, x + 30, kn + 14, x + 70, seat + 30); ctx.set_source_rgba(0, 0, 0, 0.14); ctx.stroke()
    else:
        for sd in (-1, 1):
            c2 = sp['bot_col']; rrect(ctx, x + sd*38 - 25, kn - 10, 50, fl - kn - 4, 18); ctx.set_source(lin(ctx, x + sd*38 - 25, 0, x + sd*38 + 25, 0, [(0, lt(c2, 0.1)), (1, dk(c2, 0.3))])); ctx.fill_preserve(); outline(ctx, 2, 0.4)
        for sd in (-1, 1):
            rrect(ctx, x + sd*37 - 36, seat - 6, 72, 76, 32); ctx.set_source(lin(ctx, 0, seat - 6, 0, seat + 70, [(0, lt(col, 0.12)), (1, dk(col, 0.22))])); ctx.fill_preserve(); outline(ctx, 2.2, 0.4)

def panel(ctx, x, y, w_, h_, col='#24305a', edge='#1e6ae8'):
    rrect(ctx, x, y, w_, h_, 26); ctx.set_source(lin(ctx, 0, y, 0, y + h_, [(0, col), (1, dk(col, 0.45))])); ctx.fill_preserve(); ctx.set_source_rgba(*hexc(edge)); ctx.set_line_width(5); ctx.stroke()

# ------------------------------------------------------------------ worlds
def moving(t): return 2.2*math.sin(t*11) + 1.3*math.sin(t*17.3)
def chain_live(ctx, t, pull=0.0, hand=None):
    x, y = CHAIN; d = 26*pull
    for sx in (-72, 72): ctx.move_to(x + sx, y - 16); ctx.line_to(x + sx*0.75, y + 4 + d); ctx.set_source_rgba(*hexc('#c8ccd4')); ctx.set_line_width(6); ctx.stroke()
    rrect(ctx, x - 78, y + d, 156, 24, 12); ctx.set_source(lin(ctx, 0, y + d, 0, y + 24 + d, [(0, '#ff5a50'), (1, '#a81420')])); ctx.fill_preserve(); outline(ctx, 2.5, 0.5)
    if hand is not None:            # gloved dark sleeve + hand pulling the handle
        hx, hy = x + 10, y + 16 + d; q = hand
        ctx.move_to(hx + 420, hy + 560 - 60*q); ctx.line_to(hx + 34, hy + 60); ctx.set_source(lin(ctx, hx, 0, hx + 260, 0, [(0, '#2a2a3a'), (1, '#0e0e18')])); ctx.set_line_width(104); ctx.set_line_cap(cairo.LINE_CAP_BUTT); ctx.stroke()
        ctx.move_to(hx + 74, hy + 122); ctx.line_to(hx + 10, hy + 26); ctx.set_source_rgba(*hexc('#16161f')); ctx.set_line_width(64); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        for k in range(4): rrect(ctx, hx - 46 + k*25, hy - 26, 22, 48, 11); ctx.set_source(lin(ctx, 0, hy - 26, 0, hy + 22, [(0, '#3a3a4a'), (1, '#16161f')])); ctx.fill_preserve(); outline(ctx, 2, 0.6)

def corr_world(ctx, t, b, people=(), pull=0.0, hand=None, mv=False):
    ctx.save()
    if mv: ctx.translate(0, moving(t))
    bgs.paint(ctx, 'corr11'); chain_live(ctx, t, pull, hand); people_draw(ctx, t, b, people, F + 26); ctx.restore()

def outside(ctx, t, x, y, w, h, scroll=0.0, rainy=True):
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip(); ctx.save(); ctx.translate(x - 500 + w/2 - (scroll % 900), y - 40); bgs.paint(ctx, 'field11'); ctx.restore()
    if rainy: rain(ctx, t, 0.6, 420)
    ctx.restore()

def vest_world(ctx, t, b, people=(), door=True, bk='heap', mv=False, sand=True, rise=None):
    ctx.save()
    if mv: ctx.translate(0, moving(t))
    bgs.paint(ctx, 'vest11'); x, y, w, h = VDOOR
    if door:
        outside(ctx, t, x, y, w, h); ctx.move_to(x + w, y); ctx.line_to(x + w - 74, y + 30); ctx.line_to(x + w - 74, y + h - 24); ctx.line_to(x + w, y + h); ctx.close_path(); ctx.set_source(lin(ctx, x + w - 74, 0, x + w, 0, [(0, '#b0344a'), (1, '#5a1020')])); ctx.fill_preserve(); outline(ctx, 3, 0.5)
        ctx.rectangle(x, y + h - 30, w - 74, 30); ctx.set_source(lin(ctx, 0, y + h - 30, 0, y + h, [(0, '#8aa0c8'), (1, '#5a5a6a')])); ctx.fill()
    else:
        teak(ctx, x + 4, y + 4, w - 8, h - 4, '#9a2a3c', 5); rrect(ctx, x + 80, y + 70, w - 160, 250, 14); ctx.set_source_rgba(0.04, 0.06, 0.14, 1); ctx.fill_preserve(); ctx.set_source(lin(ctx, x + 80, 0, x + w - 80, 0, BRASS)); ctx.set_line_width(10); ctx.stroke()
        rrect(ctx, x + 60, y + 400, w - 120, 320, 10); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill(); ctx.rectangle(x + w - 60, y + 340, 18, 80); ctx.set_source(lin(ctx, x + w - 60, 0, x + w - 42, 0, BRASS)); ctx.fill()
    for i, (bx, by) in enumerate(BUCK):
        md = bk if i == 2 else 'flat'
        if i == 2 and rise is not None: idol(ctx, bx, by + 90 - 200*rise, 0.42, t)
        bucket(ctx, bx, by, 1.0, md, t)
    if sand: spilled_sand(ctx, BUCK[2][0] - 10, 1002, 0.9)
    people_draw(ctx, t, b, people, F + 16); ctx.restore()
    if door:   # wind-blown rain coming in
        ctx.save(); ctx.rectangle(x - 60, y, w + 60, h + 60); ctx.clip(); rain(ctx, t*1.1, 0.35, 90, 5); ctx.restore()

def win_live(ctx, t, refl=None, off=False):
    """cabin window at night. light on -> mirror of the room (refl = list of people draw calls); off -> the fields outside"""
    x, y, w, h = WIN; ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
    if off: outside(ctx, t, x, y, w, h, t*60)
    else:
        ctx.rectangle(x, y, w, h); ctx.set_source(lin(ctx, 0, y, 0, y + h, [(0, '#0a0f26'), (1, '#131a36')])); ctx.fill()
        ctx.push_group(); ctx.translate(x + w/2, y + h/2 + 40); ctx.scale(-0.62, 0.62); ctx.translate(-960, -520); bgs.paint(ctx, 'cabdoor11')
        if refl: refl(ctx)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(0.42 if not refl else 0.62)
        for k in range(26):
            rnd = random.Random(k); px = x + rnd.uniform(0, w); ph = (rnd.random() + t*rnd.uniform(0.1, 0.35)) % 1; py = y + ph*h; ctx.move_to(px, py - 26); ctx.line_to(px - 5, py); ctx.set_source_rgba(0.75, 0.85, 1, 0.45); ctx.set_line_width(3); ctx.stroke(); ctx.arc(px - 5, py, 4, 0, 2*math.pi); ctx.fill()
    ctx.move_to(x, y + h); ctx.line_to(x + w*0.36, y); ctx.line_to(x + w*0.5, y); ctx.line_to(x + w*0.14, y + h); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.05); ctx.fill(); ctx.restore()

def cab_world(ctx, t, b, people=(), seats=(), items=None, mv=True, refl=None, off=False, num=None):
    ctx.save()
    if mv: ctx.translate(0, moving(t))
    bgs.paint(ctx, 'cab11'); win_live(ctx, t, refl, off)
    for (k, x, po) in seats: seated(ctx, t, b, k, x, po)
    back = [p for p in people if (p[2] or F) < F + 4]; front = [p for p in people if p not in back]
    people_draw(ctx, t, b, back, F); cab_table(ctx)
    if items: items(ctx)
    people_draw(ctx, t, b, front, F + 6); ctx.restore()
    if num: stamp(ctx, num)

def track_world(ctx, t, x, door=False, s=1.0, people=(), b=None, scroll=0.0):
    bgs.paint(ctx, 'track11')
    draw_train(ctx, x, RAIL, door, s)
    for k in range(5):       # telegraph poles in front
        px = ((k*620 - scroll) % 3100) - 400
        ctx.rectangle(px, 360, 15, 640); ctx.set_source(lin(ctx, px, 0, px + 15, 0, [(0, '#3a3040'), (1, '#120e18')])); ctx.fill(); ctx.rectangle(px - 60, 400, 135, 10); ctx.fill()
    rain(ctx, t, 0.5, 330)

LX = {'T': 330, 'S': 750, 'D': 1170, 'V': 1590}
LLAB = {'T': 'ചായക്കാരൻ', 'S': 'അറ്റൻഡർ', 'D': 'നൃത്താധ്യാപിക', 'V': 'രത്നവ്യാപാരി'}
LNAME = {'T': 'ബാബു', 'S': 'സലീം', 'D': 'ഷീല', 'V': 'വിക്രമൻ'}
ORDER = ('T', 'S', 'D', 'V')
def lineup_world(ctx, t, b, focus=None, poses=None):
    bgs.paint(ctx, 'lineup'); poses = poses or {}
    for k in ORDER:
        x = LX[k]; po = dict(face=1 if x <= 960 else -1, expr='neutral'); po.update(poses.get(k, {})); po['talk'] = talk_of(b, k, t)
        if focus and k != focus: ctx.push_group(); human(ctx, x, bgs.LINE_FLOOR, bgs.LINE_S, SPEC[k], po, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.45)
        else:
            if focus: glow(ctx, x, 600, 300, (1, 0.95, 0.75), 0.2)
            human(ctx, x, bgs.LINE_FLOOR, bgs.LINE_S, SPEC[k], po, t)
        rrect(ctx, x - 198, bgs.LINE_FLOOR + 8, 396, 70, 12); ctx.set_source_rgba(0.03, 0.03, 0.08, 0.9); ctx.fill(); ftext(ctx, LNAME[k] + ' – ' + LLAB[k], x, bgs.LINE_FLOOR + 54, 30, '#ffd23f', 376)
def lineup_head_cam(k, z=2.6): g = geo(SPEC[k]); return (LX[k], bgs.LINE_FLOOR + g['hc']*bgs.LINE_S + 80, z)

# ------------------------------------------------------------------ cards
def title_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_red'); glow(ctx, 480, 540, 520, (1, 0.85, 0.45), 0.5); q = back(prog(lt_, 0.1, 0.5)); idol(ctx, 480, 900, 1.65*q + 0.001, t)
    text(ctx, '?', W/2 + 740, 900 + 12*math.sin(t*3), 190, '#ffd23f'); ftext(ctx, 'ഡിറ്റക്ടീവ് അർജുൻ', W/2 + 330, 190, 56, '#f0c860', alpha=prog(lt_, 0.1, 0.4)); s = 1 + 0.03*sprog(lt_, 0, 3)
    ctx.save(); ctx.translate(W/2 + 330, 450); ctx.scale(s, s)
    for k, (tx, yy, sz, c) in enumerate((('ആരാണ്', 0, 100, '#ffffff'), ('സ്വർണ്ണ വിഗ്രഹം', 160, 140, '#ffd23f'), ('മോഷ്ടിച്ചത്?', 310, 100, '#ffffff'))): ftext(ctx, tx, 0, yy, sz, c, 900, alpha=prog(lt_, 0.2 + k*0.2, 0.3))
    ctx.restore()

def idol_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue'); glow(ctx, 600, 560, 560, (1, 0.85, 0.45), 0.5); idol(ctx, 600, 950, 1.85*back(prog(lt_, 0.0, 0.45)) + 0.001, t)
    ftext(ctx, 'കൃഷ്ണ വിഗ്രഹം', 1340, 300, 84, '#ffd23f', 900, alpha=prog(lt_, 0.2, 0.3)); ftext(ctx, '200 വർഷം പഴക്കം', 1340, 410, 56, '#9ad0ff', 900, alpha=prog(lt_, 0.4, 0.3)); ftext(ctx, 'തൂക്കം: 8 കിലോ', 1340, 510, 64, '#ffffff', 900, alpha=prog(lt_, 0.5, 0.3))
    sc = back(prog(lt_, 2.0, 0.4)) + 0.001; ctx.save(); ctx.translate(1340, 730); ctx.scale(sc, sc); rrect(ctx, -330, -110, 660, 190, 30); ctx.set_source_rgba(0.04, 0.24, 0.12, 0.95); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#2ad06a')); ctx.set_line_width(8); ctx.stroke(); ftext(ctx, '₹10 കോടി', 0, 25, 120, '#ffffff', 600); ctx.restore()

def bigmark(ctx, x, y, n, label, p, side=1, k=1.5):
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); marker(ctx, 0, 0, n, label, p, side); ctx.restore()

def mud_panel(ctx, x, y, w_, h_, feet, t, p=1.0):
    """wet mud seen from the coach door; feet = deep footprints"""
    if p <= 0.02: return
    ctx.save(); ctx.translate(x + w_/2, y + h_/2); s = back(clamp(p)); ctx.scale(s, s); ctx.translate(-w_/2, -h_/2); rrect(ctx, 0, 0, w_, h_, 22); ctx.save(); ctx.clip()
    ctx.rectangle(0, 0, w_, h_); ctx.set_source(lin(ctx, 0, 0, 0, h_, [(0, '#4a3424'), (0.5, '#6e4e34'), (1, '#8a6444')])); ctx.fill(); rnd = random.Random(6)
    for k in range(60): ellipse(ctx, rnd.uniform(0, w_), rnd.uniform(0, h_), rnd.uniform(50, 160), rnd.uniform(5, 12)); ctx.set_source_rgba(*((0.95, 0.85, 0.75, 0.07) if k % 2 else (0.15, 0.08, 0.04, 0.12))); ctx.fill()
    for (px, py, rx, ry) in ((0.2, 0.3, w_*0.14, h_*0.05), (0.82, 0.42, w_*0.15, h_*0.06), (0.6, 0.86, w_*0.18, h_*0.06)):
        ellipse(ctx, w_*px, h_*py, rx, ry); ctx.set_source(lin(ctx, 0, h_*py - ry, 0, h_*py + ry, [(0, '#9ab0e0'), (1, '#3a4a7a')])); ctx.fill()
        for k in range(2): u = (t*0.7 + k*0.5 + px) % 1; ellipse(ctx, w_*px, h_*py, rx*0.8*u, ry*0.8*u); ctx.set_source_rgba(1, 1, 1, 0.6*(1 - u)); ctx.set_line_width(3); ctx.stroke()
    # coach step at the top
    ctx.rectangle(0, 0, w_, h_*0.13); ctx.set_source(lin(ctx, 0, 0, 0, h_*0.13, [(0, '#7a1c2e'), (1, '#3a0c16')])); ctx.fill(); ctx.rectangle(w_*0.22, h_*0.10, w_*0.56, h_*0.07); ctx.set_source(lin(ctx, 0, h_*0.10, 0, h_*0.17, [(0, '#b0b4c0'), (1, '#50545e')])); ctx.fill()
    if feet:
        for k in range(6):
            fx = w_*(0.40 + 0.12*(k % 2) + 0.02*k); fy = h_*(0.27 + k*0.125); sc = 0.8 + k*0.11; ctx.save(); ctx.translate(fx, fy); ctx.rotate(0.12); ctx.scale(sc, sc*0.8)
            for (dx, dy, c, a) in ((3, 5, '#c89a70', 0.8), (0, 0, '#24140a', 1)): ellipse(ctx, dx, dy + 12, 26, 38); ctx.set_source_rgba(*hexc(c, a)); ctx.fill(); ellipse(ctx, dx - 2, dy - 46, 19, 20); ctx.fill()
            ctx.restore()
    glow(ctx, w_*0.5, h_*0.5, w_*0.42, (1, 0.95, 0.7), 0.30)
    ctx.restore(); rrect(ctx, 0, 0, w_, h_, 22); ctx.set_source_rgba(*hexc('#f0e6d4')); ctx.set_line_width(9); ctx.stroke(); ctx.restore()

def mud_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card_blue')
    if mode in ('show', 'q'): mud_panel(ctx, 260, 215, 1400, 700, False, t, 1 if mode == 'q' else prog(lt_, 0, 0.35))
    else:
        for i, (x, ft, lab, c) in enumerate(((110, True, 'ആരെങ്കിലും ചാടിയാൽ', '#ff8a7a'), (990, False, 'ഇവിടെ: കാൽപ്പാട് ഇല്ല', '#2ad06a'))): q = prog(lt_, 0.05 + i*1.6, 0.4); mud_panel(ctx, x, 190, 820, 600, ft, t, q); ftext(ctx, lab, x + 410, 885, 56, c, 800, alpha=q)
        xmark(ctx, 850, 260, 48, prog(lt_, 4.2, 0.3)); tick(ctx, 1730, 260, 50, prog(lt_, 4.5, 0.3))

def mini_window(ctx, x, y, w_, h_, light, t, p=1.0, who='M'):
    """window from inside: light on -> own face; light off -> the fields"""
    if p <= 0.02: return
    ctx.save(); ctx.translate(x + w_/2, y + h_/2); s = back(clamp(p)); ctx.scale(s, s); ctx.translate(-w_/2, -h_/2)
    rrect(ctx, -34, -34, w_ + 68, h_ + 68, 18); ctx.set_source(lin(ctx, 0, -34, w_, h_, [(0, '#a86030' if light else '#4a2c1c'), (1, '#4a220c' if light else '#1c0e08')])); ctx.fill(); ctx.save(); rrect(ctx, 0, 0, w_, h_, 10); ctx.clip()
    if light:
        ctx.rectangle(0, 0, w_, h_); ctx.set_source(lin(ctx, 0, 0, 0, h_, [(0, '#1a1c38'), (1, '#2a2240')])); ctx.fill(); glow(ctx, w_*0.76, h_*0.2, w_*0.4, (1, 0.8, 0.45), 0.6)
        ctx.push_group(); human(ctx, w_*0.45, h_*0.52 - geo(SPEC[who])['hc']*1.6*h_/500, 1.6*h_/500, SPEC[who], dict(face=-1, expr='shock', arm_l='chips' if who == 'M' else 'down'), t, shadow=False); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.8)
        ctx.rectangle(0, 0, w_, h_); ctx.set_source_rgba(0.3, 0.45, 0.9, 0.12); ctx.fill()
    else:
        ctx.save(); ctx.scale(w_/1100, w_/1100); ctx.translate(-700, -160); bgs.paint(ctx, 'field11'); ctx.restore()
    ctx.move_to(0, h_); ctx.line_to(w_*0.35, 0); ctx.line_to(w_*0.5, 0); ctx.line_to(w_*0.15, h_); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.07); ctx.fill(); ctx.restore(); ctx.restore()

def bulb(ctx, x, y, on, s=1.0):
    if on: glow(ctx, x, y, 130*s, (1, 0.85, 0.4), 0.8)
    ctx.arc(x, y, 34*s, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffe27a' if on else '#4a4e60')); ctx.fill(); rrect(ctx, x - 15*s, y + 30*s, 30*s, 26*s, 4); ctx.set_source_rgba(*hexc('#b0b4c0')); ctx.fill()

def window_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card')
    if mode == 'q': mini_window(ctx, 480, 250, 960, 600, True, t); return
    for i, (x, on, lab, sub, c) in enumerate(((130, True, 'അകത്ത് ലൈറ്റ് ഉണ്ട്', 'ജനൽ = കണ്ണാടി', '#ffd23f'), (1020, False, 'ലൈറ്റ് അണച്ചാൽ', 'പുറത്തെ കാഴ്ച കാണാം', '#9ad0ff'))):
        q = prog(lt_, 0.1, 0.4) if (i == 0 and mode == 'e1') else (1 if i == 0 else (prog(lt_, 0.1, 0.4) if mode == 'e2' else 0))
        if q <= 0.02: continue
        mini_window(ctx, x, 290, 770, 480, on, t, q); bulb(ctx, x + 60, 150, on); ftext(ctx, lab, x + 430, 170, 54, '#ffffff', 620, alpha=q); ftext(ctx, sub, x + 385, 868, 56, c, 780, alpha=q)
    if mode == 'e1': ftext(ctx, 'സ്വന്തം മുഖം മാത്രം!', 1400, 560, 92, '#ffd23f', 800, alpha=prog(lt_, 4.2, 0.4))

def cups_card(ctx, t, lt_, mode):
    bgs.paint(ctx, 'card')
    for i, (n, full) in enumerate(((2, False), (3, False), (4, True))):
        x = 340 + i*620; q = prog(lt_, 0.1 + i*0.3, 0.35) if mode == 'q' else 1; hl = mode == 'e2' and full; dim = mode == 'e2' and not full
        if q <= 0.02: continue
        ctx.save(); ctx.translate(x, 560); ctx.scale(back(q), back(q)); panel(ctx, -285, -290, 570, 570, '#4a2c1c' if not hl else '#6a4420', '#ffd23f' if hl else '#8a5a34')
        ctx.rectangle(-280, 90, 560, 160); ctx.set_source(lin(ctx, 0, 90, 0, 250, [(0, '#c88450'), (1, '#8a5228')])); ctx.fill()
        cup(ctx, 0, 150, 1.45, 1.0 if full else 0.5, not full, t, False); rrect(ctx, -170, -270, 340, 76, 14); ctx.set_source_rgba(*hexc('#1c2a4a')); ctx.fill(); ftext(ctx, f'ക്യാബിൻ {n}', 0, -216, 50, '#ffe08a', 320)
        if dim: ctx.rectangle(-285, -290, 570, 570); ctx.set_source_rgba(0.05, 0.05, 0.12, 0.45); ctx.fill()
        ctx.restore()
        if mode != 'q' and not dim: ftext(ctx, 'തുളുമ്പി' if not full else 'തുളുമ്പിയില്ല!', x, 890, 56, '#ff8a7a' if not full else '#2ad06a', 560, alpha=prog(lt_, 0.5 if not full else (0.3 if mode == 'e2' else 2.5), 0.3) if not (mode == 'e2' and not full) else 1)
    if mode == 'e2': bigmark(ctx, 1420, 380, 1, 'നിറഞ്ഞ കപ്പ്', prog(lt_, 1.6, 0.3), 1, 1.35); bigmark(ctx, 1380, 742, 2, 'ഉണങ്ങിയ സോസർ', prog(lt_, 2.6, 0.3), 1, 1.35)

def search_card(ctx, t, lt_):
    bgs.paint(ctx, 'card')
    for i, (c, lab) in enumerate((('#8a5a2a', 'പെട്ടികൾ'), ('#3a5a7a', 'ബാഗുകൾ'), ('#a83a4a', 'ബെർത്തുകൾ'))):
        x = 400 + i*560; q = prog(lt_, 0.1 + i*0.6, 0.35)
        if q <= 0.02: continue
        ctx.save(); ctx.translate(x, 520); ctx.scale(back(q), back(q)); panel(ctx, -240, -230, 480, 480)
        if i < 2:
            ctx.move_to(-150, -10); ctx.line_to(-120, -150); ctx.line_to(150, -150); ctx.line_to(170, -10); ctx.close_path(); ctx.set_source_rgba(*hexc(dk(c, 0.25))); ctx.fill_preserve(); outline(ctx, 3, 0.5); rrect(ctx, -170, -14, 345, 170, 18); ctx.set_source(lin(ctx, 0, -14, 0, 156, [(0, lt(c, 0.2)), (1, dk(c, 0.3))])); ctx.fill_preserve(); outline(ctx, 3, 0.5); ellipse(ctx, 2, -8, 150, 15); ctx.set_source_rgba(0.1, 0.05, 0.05, 1); ctx.fill()
            for dx, cc in ((-80, '#f0e0c0'), (0, '#8ac0e0'), (80, '#e8a0b0')): rrect(ctx, dx - 40, -36, 80, 34, 12); ctx.set_source_rgba(*hexc(cc)); ctx.fill()
            for dx in (-100, 90): ctx.rectangle(dx, 0, 22, 154); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
        else: rrect(ctx, -190, -30, 380, 80, 26); ctx.set_source(lin(ctx, 0, -30, 0, 50, [(0, '#d84a58'), (1, '#6a1020')])); ctx.fill(); ctx.rectangle(-180, 50, 360, 100); ctx.set_source_rgba(*hexc('#1a0c06')); ctx.fill(); rrect(ctx, -190, -150, 380, 110, 12); ctx.set_source(lin(ctx, 0, -150, 0, -40, [(0, '#b82e3e'), (1, '#8a1a28')])); ctx.fill()
        ftext(ctx, lab, 0, 222, 46, '#ffffff', 440); ctx.restore(); xmark(ctx, x, 480, 100, prog(lt_, 0.6 + i*0.6, 0.3))
    ftext(ctx, 'വിഗ്രഹം എവിടെ?', 960, 900, 90, '#ffd23f', 1400, alpha=prog(lt_, 2.4, 0.4))

def buckets_card(ctx, t, lt_, mode):
    ctx.save(); z = 2.0; ctx.translate(960, 620); ctx.scale(z, z); ctx.translate(-1440, -735); bgs.paint(ctx, 'vest11')
    for i, (bx, by) in enumerate(BUCK): bucket(ctx, bx, by, 1.0, 'heap' if i == 2 else 'flat', t)
    spilled_sand(ctx, BUCK[2][0] - 10, 958, 0.9); ctx.restore()
    if mode == 'e':
        for i, n in enumerate((0, 1)): ftext(ctx, 'നിരപ്പ്', 740 + i*380, 330, 64, '#ffffff', 300, alpha=prog(lt_, 0.5, 0.3), stroke='#000000', sw=8)
        bigmark(ctx, 1530, 225, 1, 'കൂമ്പാരം!', prog(lt_, 2.0, 0.3), -1, 1.6); bigmark(ctx, 1240, 990, 2, 'ചിതറിയ മണൽ', prog(lt_, 4.0, 0.3), -1, 1.6)

def phone_card(ctx, t, lt_, b):
    bgs.paint(ctx, 'card_blue'); phone11(ctx, 560, 560, 1.75, t, lt_ > 2.0)
    ftext(ctx, '1:05', 1330, 420, 150, '#ffffff', 800, alpha=prog(lt_, 0.8, 0.3)); ftext(ctx, 'ബ്രേക്കിന്റെ ശബ്ദം!', 1330, 600, 80, '#ff8a7a', 900, alpha=prog(lt_, 2.0, 0.3))
    if lt_ > 2.0: ctx.move_to(930, 560); ctx.line_to(650, 520); ctx.set_source_rgba(*hexc('#ff5a4a')); ctx.set_line_width(9); ctx.stroke()

def runner_card(ctx, t, lt_, red=False):
    bgs.paint(ctx, 'field11'); x = lerp(300, 1500, prog(lt_, 0, 4.2)); ctx.push_group(); human(ctx, x, 860, 0.5, POLICE | dict(hat=None), dict(face=1, walk=1.0, arm_r='hold'), t*1.5); ctx.pop_group(); 
    ctx.push_group(); human(ctx, x, 870, 0.5, VIKRAM, dict(face=1, walk=1.0), t*1.6); rrect(ctx, x + 30, 620, 70, 90, 8); ctx.fill(); g_ = ctx.pop_group(); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.95); ctx.mask(g_)
    rain(ctx, t, 0.6, 330)

def lie_card(ctx, t, lt_, n):
    bgs.paint(ctx, 'card_red'); ftext(ctx, f'കള്ളം {n}', 960, 150, 90, '#ff8a7a', 900)
    if n == 1:
        mini_window(ctx, 140, 330, 700, 440, True, t, 1.0, 'V'); ctx.save(); rrect(ctx, 1080, 296, 700, 508, 18); ctx.clip(); ctx.save(); ctx.translate(1080, 296); ctx.scale(0.47, 0.47); ctx.translate(-260, 0); runner_card(ctx, t, lt_*0.6); ctx.restore(); ctx.restore(); rrect(ctx, 1080, 296, 700, 508, 18); ctx.set_source_rgba(*hexc('#f0e6d4')); ctx.set_line_width(9); ctx.stroke()
        tick(ctx, 490, 880, 50, prog(lt_, 4.5, 0.3)); xmark(ctx, 1430, 550, 170, prog(lt_, 2.8, 0.3)); ftext(ctx, 'കണ്ടത്: സ്വന്തം മുഖം', 490, 990, 54, '#2ad06a', 760, alpha=prog(lt_, 4.5, 0.3)); ftext(ctx, 'പുറത്ത് ഓടുന്ന ആൾ', 1430, 880, 54, '#ff8a7a', 700, alpha=prog(lt_, 2.4, 0.3))
    elif n == 2: mud_panel(ctx, 410, 240, 1100, 600, False, t, prog(lt_, 0.2, 0.4)); ftext(ctx, 'ഒരു കാൽപ്പാട് പോലും ഇല്ല!', 960, 950, 72, '#ffd23f', 1400, alpha=prog(lt_, 1.8, 0.3))
    else:
        ctx.rectangle(0, 800, W, 280); ctx.set_source(lin(ctx, 0, 800, 0, H, [(0, '#c88450'), (1, '#7a4420')])); ctx.fill(); cup(ctx, 620, 830, 2.5, 1.0, False, t, True); ctx.save(); ctx.translate(1330, 840); flask(ctx, 0, 0, 2.6); ctx.restore(); bigmark(ctx, 1560, 520, 1, 'ഫ്ലാസ്ക്', prog(lt_, 1.8, 0.3), 1, 1.5); ftext(ctx, 'തുളുമ്പിയില്ല!', 620, 1020, 74, '#ffffff', 900, alpha=prog(lt_, 1.2, 0.3), stroke='#3a1a08', sw=8)

def shoe_card(ctx, t, lt_):
    bgs.paint(ctx, 'card'); glow(ctx, 960, 560, 620, (1, 0.9, 0.6), 0.25); q = sprog(lt_, 0.1, 0.6); sh = 12*math.sin(t*26)*(1 if lt_ < 2.6 else 0)
    if q > 0.8:
        rnd = random.Random(2)
        for k in range(230): u = (t*1.4 + rnd.random()) % 1; px = 742 + rnd.gauss(0, 34) - 40*u; ctx.arc(px, 420 + u*480, rnd.uniform(2.5, 5), 0, 2*math.pi); ctx.set_source_rgba(*hexc(rnd.choice(('#f6dea8', '#d8b070', '#e8c88a')))); ctx.fill()
        spilled_sand(ctx, 720, 930, 1.5 + 1.5*prog(lt_, 0.6, 2.5), 260)
    shoe(ctx, 900 + sh, 330, 1.7, math.pi*0.0 - 2.5*q); ftext(ctx, 'ബക്കറ്റിലെ അതേ മണൽ!', 1330, 700, 72, '#ffd23f', 860, alpha=prog(lt_, 1.6, 0.3)); bucket(ctx, 1330, 790, 1.15, 'dug', t)

def recap_card(ctx, t, lt_):
    bgs.paint(ctx, 'card')
    tiles = [('കാൽപ്പാടില്ലാത്ത ചെളി', 'ആരും ഇറങ്ങിയിട്ടില്ല'), ('രാത്രിയിലെ ജനൽ', 'ലൈറ്റ് ഇട്ടാൽ കണ്ണാടി'), ('ക്യാബിൻ 4-ലെ ചായ', 'തുളുമ്പിയിട്ടില്ല'), ('മണൽ ബക്കറ്റ്', 'വിഗ്രഹം ഒളിപ്പിച്ചു')]
    for i, (a, b2) in enumerate(tiles):
        x = 140 + (i % 2)*840; y = 250 + (i//2)*325; q = prog(lt_, 0.1 + i*0.2, 0.3); panel(ctx, x, y, 800, 300); cx, cy = x + 200, y + 165
        if i == 0: mud_panel(ctx, x + 70, y + 70, 270, 190, False, t, 1)
        elif i == 1: mini_window(ctx, x + 85, y + 85, 240, 160, True, t)
        elif i == 2: cup(ctx, cx - 10, cy + 60, 0.95, 1.0, False, t)
        else: bucket(ctx, cx, cy - 20, 0.8, 'heap', t); spilled_sand(ctx, cx, cy + 124, 0.6)
        marker(ctx, x + 50, y + 50, i + 1, None, q); ftext(ctx, a, x + 575, y + 135, 40, '#ffffff', 410, alpha=q); ftext(ctx, b2, x + 575, y + 210, 44, '#ffd23f', 410, alpha=q)

def plan_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_red'); ftext(ctx, 'വിക്രമന്റെ പദ്ധതി', 960, 120, 64, '#ffd23f', 1400)
    for i, lab in enumerate(('വിഗ്രഹം എടുത്തു', 'മണലിൽ ഒളിപ്പിച്ചു', 'വാതിൽ തുറന്നിട്ടു', 'ചങ്ങല വലിച്ചു')):
        q = prog(lt_, 0.1 + i*0.55, 0.35); x = 90 + i*440
        if q <= 0.02: continue
        ctx.save(); ctx.translate(x + 205, 540); ctx.scale(back(q), back(q)); panel(ctx, -205, -280, 410, 560, '#3a1a34', '#ffd23f')
        if i == 0: idol(ctx, 0, 100, 0.7, t)
        elif i == 1: bucket(ctx, 0, -90, 1.05, 'heap', t)
        elif i == 2: ctx.rectangle(-80, -190, 160, 290); ctx.set_source(lin(ctx, 0, -190, 0, 100, [(0, '#0a1430'), (1, '#1e3e40')])); ctx.fill(); ctx.set_source_rgba(*hexc('#8a4c24')); ctx.set_line_width(16); ctx.rectangle(-80, -190, 160, 290); ctx.stroke(); ctx.move_to(80, -190); ctx.line_to(140, -160); ctx.line_to(140, 120); ctx.line_to(80, 100); ctx.close_path(); ctx.set_source_rgba(*hexc('#a83044')); ctx.fill()
        else: ctx.save(); ctx.translate(-CHAIN[0]*0.9, -CHAIN[1]*0.9 - 60); ctx.scale(0.9, 0.9); rrect(ctx, CHAIN[0] - 120, CHAIN[1] - 40, 240, 110, 12); ctx.set_source_rgba(*hexc('#2a1408')); ctx.fill(); chain_live(ctx, t, 0.5 + 0.5*math.sin(t*5)); ctx.restore()
        marker(ctx, -150, -225, i + 1, None, 1); ftext(ctx, lab, 0, 210, 42, '#ffd23f', 370); ctx.restore()

def end_card(ctx, t, lt_):
    bgs.paint(ctx, 'card_blue'); glow(ctx, 960, 860, 280, (1, 0.85, 0.45), 0.5); idol(ctx, 960, 1050, 0.78, t)
    human(ctx, 230, 1040, 0.95, ARJUN, dict(face=1, expr='smile', arm_r='wave'), t); human(ctx, 1640, 1040, 0.95, MEENU, dict(face=-1, expr='laugh', arm_l='chips', arm_r='eat'), t)
    ftext(ctx, 'നിങ്ങൾ കള്ളനെ കണ്ടുപിടിച്ചോ?', W/2, 220, 70, '#ffffff', 1100, alpha=prog(lt_, 0.1, 0.4)); ftext(ctx, 'ഉത്തരം കമന്റ് ചെയ്യൂ!', W/2, 330, 58, '#ffd23f', 1100, alpha=prog(lt_, 0.6, 0.4))
    q = prog(lt_, 2.5, 0.4); pp = 1 + 0.05*math.sin(t*6); ctx.save(); ctx.translate(W/2, 480); ctx.scale(back(q)*pp + 0.001, back(q)*pp + 0.001); rrect(ctx, -330, -70, 660, 140, 70); ctx.set_source_rgba(*hexc('#e62117')); ctx.fill()
    ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(66); e = ctx.text_extents('SUBSCRIBE'); ctx.move_to(-e.width/2 - e.x_bearing, 24); ctx.set_source_rgba(1, 1, 1, 1); ctx.show_text('SUBSCRIBE'); ctx.restore()
    ftext(ctx, 'കൂടുതൽ രഹസ്യങ്ങൾക്ക്', W/2, 625, 50, '#ffffff', 1000, alpha=q)

# ------------------------------------------------------------------ shots
def sub_index(lt_, dur, n_sub): return min(n_sub - 1, int(lt_/(dur/n_sub)))
def fcam(k, x, z=3.0, floor=F, s=SI, dy=40): g = geo(SPEC[k]); return (x, floor + g['hc']*s + dy*(3.0/z), z)
def scam(k, x, z=2.4, seat=796): g = geo(SPEC[k]); return (x, seat + (g['hc'] - g['hy'])*SI + 60*(2.4/z), z)
def wk(p): return 0.6 if 0 < p < 1 else 0

CORR = ('corr_gather', 'corr_gather_cu', 'kettle_gag', 'kettle_gag2', 'corr_wide', 'arjun_corr', 'gov_leave', 'chain_hand', 'gov_shock', 'corr_search', 'meenu_corr_cu', 'meenu_corr_cu2', 'arjun_corr2', 'gov_corr_cu', 'point_wide', 'vik_shock', 'vik_angry', 'vik_angry2', 'arjun_point_cu', 'vik_confess', 'steal')
VEST = ('vest_open', 'vest_door', 'saleem_door', 'meenu_vest', 'meenu_vest_cu', 'arjun_torch', 'arjun_vest', 'arjun_vest2', 'meenu_shock', 'vest_buckets', 'idol_dig', 'idol_rise', 'gov_happy', 'fb_saleem', 'bury')
CAB = ('gov_cabin', 'idol_cu', 'gov_cu', 'am_cabin', 'meenu_cab_cu', 'idol_alone', 'tea_pour', 'spill', 'spill_cu', 'spill_replay', 'meenu_window', 'window_refl', 'arjun_cab_laugh', 'tea_round', 'meenu_trunk', 'sheela_bells', 'fb_tea', 'fb_read', 'fb_look', 'vik_flask')
TRACK = ('train_wide', 'train_close', 'train_stop', 'train_go')
STAT = ('station_police', 'gov_thanks', 'end_group', 'meenu_end', 'meenu_end_cu', 'arjun_laugh')

def shot(name, b, t, lt_, dur):
    sec = b['sec']
    mp = dict(arm_l='chips', arm_r='eat' if b.get('meenu_eat') else 'down', expr='smile' if b['spk'] == 'M' else 'neutral'); ap = dict(arm_l='notebook', arm_r='write' if b['spk'] != 'A' else 'chin', expr='think')
    if name in TRACK:
        x = {'train_wide': lerp(-3300, -1500, prog(lt_, 0, max(dur, 4))), 'train_close': -1700, 'train_stop': -480, 'train_go': lerp(-1300, -300, prog(lt_, 0, 4)**2)}[name]
        scr = {'train_close': t*900}.get(name, 0)
        def d(ctx):
            track_world(ctx, t, x, name == 'train_stop', 1.0, scroll=scr)
            if name == 'train_stop': stamp(ctx, 'രാത്രി 1:05')
            if name == 'train_wide': stamp(ctx, 'രാത്രി 12:30')
        return d, {'train_wide': [(960, 560, 1.05), (900, 640, 1.2)], 'train_close': [(1060, 740, 1.8), (760, 740, 1.9)], 'train_stop': [(760, 640, 1.2), (570, 740, 2.1)], 'train_go': [(900, 640, 1.2)]}[name]
    if name in CORR:
        E = F + 26; people = []; pull = 0.0; hand = None; st = None; dark = False; mv = sec in ('intro', 'c3', 'sus', 'rev') and name not in ('arjun_corr', 'gov_shock')
        if name == 'corr_wide': people = [('S', 1480, E, SI, dict(face=-1, expr='scared')), ('A', 820, E, SI, dict(face=1, arm_l='hip', arm_r='up', expr='neutral')), ('M', 640, E, SI, dict(mp, face=1)), ('O', 430, E, SI, dict(face=1, expr='sad'))]; mv = False
        if name.startswith('corr_gather'): mv = False; people = [('O', 560, E, SI, dict(face=1, expr='sad')), ('S', 900, E, SI, dict(face=-1, expr='shock')), ('D', 1200, E, SI, dict(face=-1, expr='shock', arm_l='up')), ('V', 1480, E, SI, dict(face=-1, expr='neutral', arm_l='hip'))]
        if name.startswith('kettle_gag'): mv = True; people = [('T', 1180, E, SI, dict(face=-1, expr='shock', arm_l='hold', hold_prop='kettle')), ('M', 930, E, SI, dict(mp, face=1, expr='think' if name == 'kettle_gag' else 'smile', look=(0.6, 0.6))), ('A', 680, E, SI, dict(face=1, arm_l='hip', arm_r='chin', expr='smug'))]
        if name in ('arjun_corr',): people = [('A', 900, E, SI, dict(face=1, arm_l='hip', arm_r='up', expr='neutral')), ('M', 700, E, SI, dict(mp, face=1, expr='shock')), ('O', 480, E, SI, dict(face=1, expr='sad'))]
        if name == 'gov_leave': p = prog(lt_, 0, 3.2); people = [('O', lerp(650, 1500, p), E, SI, dict(face=1, walk=wk(p)))]; st = 'രാത്രി 1:00'
        if name == 'chain_hand': pull = sprog(t, b['t0'] + 1.2, 0.35); hand = prog(lt_, 0, 0.8); dark = True; st = 'രാത്രി 1:05'
        if name == 'gov_shock': people = [('O', 760, E, SI, dict(face=1, expr='shock', arm_l='up', arm_r='up')), ('A', 250 + 60*prog(lt_, 0, 1), E, SI, dict(face=1, walk=0.5 if lt_ < 1 else 0)), ('S', 1330, E, SI, dict(face=-1, expr='shock'))]
        if name == 'corr_search': p = prog(lt_, 0, 3.4); people = [('A', lerp(200, 900, p), E, SI, dict(ap, face=1, walk=wk(p))), ('M', lerp(20, 700, p), E, SI, dict(mp, face=1, walk=wk(p)))]
        if name in ('meenu_corr_cu', 'arjun_corr2', 'meenu_corr_cu2'): people = [('A', 1040, E, SI, dict(ap, face=-1)), ('M', 800, E, SI, dict(mp, face=1, expr='think' if name == 'meenu_corr_cu' else 'shock'))]
        if name == 'gov_corr_cu': people = [('O', 760, E, SI, dict(face=1, expr='neutral', arm_r='up')), ('S', 960, E, SI, dict(face=-1, expr='smile'))]
        if name in ('point_wide', 'vik_shock', 'vik_angry', 'vik_angry2', 'arjun_point_cu', 'vik_confess'):
            ve = {'point_wide': 'shock', 'vik_shock': 'shock', 'vik_angry': 'angry', 'vik_angry2': 'angry', 'arjun_point_cu': 'scared', 'vik_confess': 'sad'}[name]
            people = [('O', 300, E, SI, dict(face=1, expr='angry')), ('M', 520, E, SI, dict(mp, face=1, expr='shock' if name == 'point_wide' else 'smile')), ('A', 760, E, SI, dict(face=1, arm_l='hip', arm_r='point' if name in ('point_wide', 'vik_shock', 'arjun_point_cu') else 'chin', expr='smug')),
                      ('V', 1250, E, SI, dict(face=-1, expr=ve, arm_l='up' if ve == 'shock' else ('hip' if ve == 'angry' else 'down'), look=(0, 0.9) if ve == 'sad' else (0, 0))), ('D', 1500, E, SI, dict(face=-1, expr='shock')), ('S', 1640, E, SI, dict(face=-1, expr='angry')), ('T', 1790, E, SI, dict(face=-1, expr='shock'))]
        if name == 'steal': p = prog(lt_, 0, 3); people = [('V', lerp(650, 1180, p), E, SI, dict(face=1, walk=0.6, expr='smug', arm_r='give', give_prop='idol'))]; dark = True; st = 'സംഭവിച്ചത്'
        def d(ctx):
            corr_world(ctx, t, b, people, pull, hand, mv)
            if dark: nightwash(ctx, 0.38)
            if st: stamp(ctx, st)
        pos = {p_[0]: p_[1] for p_ in people}
        def fc(k, z=2.4): return fcam(k, pos.get(k, 960), z, E)
        cams = {'corr_gather': [(1050, 580, 1.2)], 'corr_gather_cu': [fc('S', 2.1), fc('D', 2.2), fc('V', 2.2)], 'kettle_gag': [(1030, 640, 1.8)], 'kettle_gag2': [fc('A', 2.3), (930, 640, 1.6)], 'corr_wide': [(960, 540, 1.0)], 'arjun_corr': [fc('A', 2.2), (760, 640, 1.5)], 'gov_leave': [(960, 600, 1.15)], 'chain_hand': [(980, 380, 2.1), (980, 360, 2.9)], 'gov_shock': [fc('O', 2.4), (800, 620, 1.4)], 'corr_search': [(700, 600, 1.3)],
                'meenu_corr_cu': [fc('M', 2.4)], 'meenu_corr_cu2': [fc('M', 2.5), fc('M', 2.1)], 'arjun_corr2': [fc('A', 2.4), (920, 640, 1.7)], 'gov_corr_cu': [(850, 620, 1.9)], 'point_wide': [(1000, 600, 1.12), (1000, 620, 1.5)], 'vik_shock': [fc('V', 2.5)], 'vik_angry': [fc('V', 2.4), fc('V', 2.8)], 'vik_angry2': [fc('V', 2.6)],
                'arjun_point_cu': [fc('A', 2.4), (1000, 640, 1.6)], 'vik_confess': [fc('V', 2.4), (1150, 640, 1.6)], 'steal': [(920, 640, 1.5)]}[name]
        return d, cams
    if name in VEST:
        E = F + 16; people = []; door = True; bk = 'heap'; mv = False; st = None; dark = False; fl = False; rise = None; sand = True
        if name in ('vest_open', 'vest_door'): people = [('A', 560, E, SI, dict(ap, face=1)), ('M', 380, E, SI, dict(mp, face=1))] if name == 'vest_open' else []
        if name == 'saleem_door': people = [('S', 1160, E, SI, dict(face=-1, expr='shock', arm_l='point')), ('A', 560, E, SI, dict(ap, face=1))]
        if name in ('meenu_vest', 'meenu_vest_cu', 'meenu_shock'): people = [('M', 720 if name != 'meenu_shock' else 620, E, SI, dict(mp, face=1, arm_r='up' if name == 'meenu_vest' else 'down', expr='shock' if name != 'meenu_vest' else 'angry')), ('A', 480 if name != 'meenu_shock' else 420, E, SI, dict(face=1, arm_l='hip', expr='smug'))]
        if name in ('arjun_torch', 'arjun_vest'): people = [('A', 700, E, SI, dict(face=1, arm_r='torch' if name == 'arjun_torch' else 'chin', arm_l='hip', expr='think', look=(0.4, 0.8))), ('M', 500, E, SI, dict(mp, face=1))]
        if name in ('vest_buckets', 'idol_dig', 'idol_rise', 'gov_happy', 'arjun_vest2'):
            door = False; mv = True; p = prog(lt_, 0, 2.2)
            if name == 'vest_buckets': people = [('A', lerp(700, 1120, p), E, SI, dict(ap, face=1, walk=wk(p))), ('M', lerp(500, 930, p), E, SI, dict(mp, face=1, walk=wk(p)))]
            if name == 'idol_dig': people = [('A', 1500, E, SI, dict(face=1, arm_l='hip', arm_r='hold', expr='think', look=(0.5, 0.7))), ('M', 1180, E, SI, dict(mp, face=1))]
            if name == 'idol_rise': rise = sprog(lt_, 0.1, 1.2); bk = 'dug'
            if name in ('gov_happy', 'arjun_vest2'): bk = 'dug'; people = [('O', 1080, E, SI, dict(face=1, expr='laugh', arm_r='give', give_prop='idol')), ('A', 1480, E, SI, dict(face=-1, expr='smile', arm_l='hip')), ('M', 1640, E, SI, dict(mp, face=-1, expr='laugh'))]
        if name == 'fb_saleem': door = False; bk = 'flat'; sand = False; fl = True; mv = True; people = [('O', 640, E, SI, dict(face=1, expr='smile', arm_r='down')), ('S', 860, E, SI, dict(face=-1, expr='smile', arm_l='give', give_prop='towel'))]; st = 'സലീം പറഞ്ഞത്'
        if name == 'bury': door = False; dark = True; mv = True; people = [('V', 1580, E, SI, dict(face=1, arm_l='hip', arm_r='hold', hold_prop='idol', expr='smug'))]; st = 'സംഭവിച്ചത്'
        def d(ctx):
            sh = 0.0
            vest_world(ctx, t, b, people, door, bk, mv, sand, rise)
            if name == 'arjun_torch': glow(ctx, 930, 900, 240, (1, 0.95, 0.7), 0.5)
            if dark: nightwash(ctx, 0.38)
            if fl: sepia(ctx)
            if name in ('idol_rise',): glow(ctx, 1710, 560, 260, (1, 0.85, 0.4), 0.5*prog(lt_, 0.3, 0.6))
            if st: stamp(ctx, st)
            if name == 'vest_door': marker(ctx, 790, 400, 1, 'തുറന്ന വാതിൽ', prog(lt_, 0.4, 0.3))
        pos = {p_[0]: p_[1] for p_ in people}
        def fc(k, z=2.4): return fcam(k, pos.get(k, 960), z, E)
        cams = {'vest_open': [(820, 560, 1.15)], 'vest_door': [(900, 600, 1.6)], 'saleem_door': [(1000, 620, 1.6), fc('S', 2.3)], 'meenu_vest': [(760, 620, 1.7)], 'meenu_vest_cu': [fc('M', 2.5)], 'arjun_torch': [(820, 700, 1.6)], 'arjun_vest': [fc('A', 2.3), (760, 620, 1.5)], 'meenu_shock': [fc('M', 2.5), fc('M', 2.1)],
                'vest_buckets': [(1250, 620, 1.3), (1500, 740, 2.0)], 'idol_dig': [(1520, 680, 1.8)], 'idol_rise': [(1700, 600, 2.4)], 'gov_happy': [fc('O', 2.2), (1280, 640, 1.6)], 'arjun_vest2': [fc('A', 2.3), (1330, 640, 1.5)], 'fb_saleem': [(760, 620, 1.6), (760, 600, 1.9)], 'bury': [(1540, 680, 1.8)]}[name]
        return d, cams
    if name in CAB:
        people = []; seats = []; items = None; mv = True; refl = None; st = None; fl = False; off = False; num = None
        tx, ty = TABLE; ty -= 8
        if name in ('gov_cabin', 'idol_cu', 'gov_cu'): seats = [('O', 400, dict(face=1, expr='smile'))]; items = lambda c: idol_box(c, tx, ty, 0.85, True, t); num = 'ക്യാബിൻ 2' if name == 'gov_cabin' else None
        if name == 'idol_alone': items = lambda c: idol_box(c, tx, ty, 0.85, True, t); st = 'രാത്രി 1:00'
        jerk = 0.0
        if name in ('am_cabin', 'meenu_cab_cu', 'tea_pour', 'spill', 'spill_cu', 'spill_replay', 'arjun_cab_laugh', 'fb_tea'):
            sp = name.startswith('spill'); seats = [('A', 1520, dict(face=-1, expr='smile' if not sp else 'shock', arm_l='notebook', arm_r='down')), ('M', 400, dict(face=1, expr='smile' if not sp else 'shock', arm_l='chips', arm_r=('eat' if name in ('am_cabin', 'meenu_cab_cu') else ('up' if sp else 'down'))))]
            if name in ('tea_pour', 'fb_tea') or sp: people = [('T', 690 if not sp else 720, F + 8, SI, dict(face=1 if not sp else -1, expr='smile' if not sp else 'shock', arm_r='give' if not sp else 'up', give_prop='kettle_pour', arm_l='down'))]
            def items(c, sp=sp):
                cup(c, tx + 90, ty + 4, 0.48, 0.5 if sp else 1.0, sp, t, not sp)
                if name in ('tea_pour', 'fb_tea'): pass
                if sp and lt_ < 1.4:
                    rnd = random.Random(4)
                    for k in range(34): u = lt_*1.4; vx, vy = rnd.uniform(-330, 110), rnd.uniform(-420, -150); c.arc(tx + 90 + vx*u, ty - 60 + vy*u + 520*u*u, rnd.uniform(4, 10), 0, 2*math.pi); c.set_source_rgba(*hexc('#b8743a', 0.95)); c.fill()
            if name == 'am_cabin': num = 'ക്യാബിൻ 1'
            if name in ('tea_pour', 'spill', 'spill_replay'): st = 'രാത്രി 1:05'
            if sp: mv = False; jerk = math.exp(-3*lt_)*math.sin(lt_*30)
            if name == 'arjun_cab_laugh': people = []; seats = [('A', 1520, dict(face=-1, expr='laugh', arm_l='notebook')), ('M', 640, dict(face=1, expr='shock', arm_l='chips'))][:1]; people = [('M', 860, F + 8, SI, dict(face=1, expr='shock', arm_l='chips'))]
            if name == 'fb_tea': fl = True; st = 'ബാബു പറഞ്ഞത്'
        if name in ('meenu_window', 'window_refl'):
            refl = lambda c: human(c, 1010, F + 190, SI*1.5, MEENU, dict(face=1, expr='shock', arm_l='chips', arm_r='up' if name == 'window_refl' else 'down'), t, shadow=False)
            people = [('M', 800, F + 30, SI*1.08, dict(face=1, expr='shock', arm_l='chips', look=(0.6, -0.4)))]
        if name == 'tea_round': people = [('T', 830, F + 8, SI, dict(face=1, expr='smile', arm_r='give', give_prop='kettle_pour'))]; seats = [('O', 380, dict(face=1, expr='smile'))]; items = lambda c: (idol_box(c, tx - 190, ty, 0.5, True, t, False), cup(c, tx + 160, ty + 4, 0.48, 1.0, False, t, True)); st = 'രാത്രി 12:45'
        if name in ('meenu_trunk', 'sheela_bells'):
            seats = [('D', 1520, dict(face=-1, expr='shock' if name == 'meenu_trunk' else 'laugh', arm_l='down' if name == 'meenu_trunk' else 'give', give_prop='bells', arm_r='down'))]; people = [('M', 760, F + 10, SI, dict(face=1, expr='laugh' if name == 'meenu_trunk' else 'shock', arm_l='chips', arm_r='give' if name == 'meenu_trunk' else 'down', give_prop='bells'))]; num = 'ക്യാബിൻ 3'
            items = lambda c: cup(c, tx + 60, ty + 4, 0.48, 0.5, True, t)
        if name in ('fb_read', 'fb_look', 'vik_flask'):
            num = 'ക്യാബിൻ 4' if name == 'vik_flask' else None; fl = name != 'vik_flask'; st = 'വിക്രമൻ പറഞ്ഞത്' if fl else None
            if name == 'fb_read': seats = [('V', 400, dict(face=1, expr='neutral', arm_l='down', arm_r='hold', hold_prop='book'))]
            elif name == 'fb_look': people = [('V', 760, F + 10, SI, dict(face=1, expr='shock', arm_r='point'))]; mv = False
            else: people = [('V', 700, F + 10, SI, dict(face=1, expr='smug', arm_r='give', give_prop='flask'))]; mv = False
            items = lambda c: (cup(c, tx - 10, ty + 4, 0.48, 1.0, False, t, True), flask(c, tx + 170, ty + 2, 0.6) if name != 'vik_flask' else None)
        def d(ctx):
            ctx.save(); ctx.translate(26*jerk, 10*jerk); cab_world(ctx, t, b, people, seats, items, mv, refl, off); ctx.restore()
            if fl: sepia(ctx)
            if name == 'vik_flask': nightwash(ctx, 0.2)
            if st or num: stamp(ctx, st or num)
            if name == 'idol_alone': glow(ctx, tx, ty - 110, 300, (1, 0.85, 0.4), 0.25 + 0.1*math.sin(t*3))
        pos = {p_[0]: p_[1] for p_ in people}; sps = {q_[0]: q_[1] for q_ in seats}
        def fc(k, z=2.4): return fcam(k, pos[k], z, F + 8) if k in pos else scam(k, sps.get(k, 960), z)
        cams = {'gov_cabin': [(760, 600, 1.15), (700, 640, 1.5)], 'idol_cu': [(960, 620, 2.6)], 'gov_cu': [fc('O', 2.3), fc('O', 2.0)], 'am_cabin': [(960, 560, 1.02)], 'meenu_cab_cu': [fc('M', 2.4), fc('M', 2.0)], 'idol_alone': [(960, 600, 1.9)], 'tea_pour': [(640, 640, 1.7), (820, 680, 2.3)],
                'spill': [(700, 620, 1.5)], 'spill_cu': [fc('M', 2.3)], 'spill_replay': [(720, 650, 1.6)], 'meenu_window': [(930, 480, 1.35), (960, 430, 1.9)], 'window_refl': [(960, 420, 2.0), (900, 440, 1.7)], 'arjun_cab_laugh': [fc('A', 2.3)], 'tea_round': [(720, 620, 1.5)],
                'meenu_trunk': [(900, 640, 1.7)], 'sheela_bells': [fc('D', 2.1), (1250, 660, 1.5)], 'fb_tea': [(700, 640, 1.6)], 'fb_read': [(640, 620, 1.6)], 'fb_look': [(900, 560, 1.6)], 'vik_flask': [(860, 640, 1.8)]}[name]
        return d, cams
    if name in STAT:
        Y = 1010; st = None
        if name == 'station_police': p = prog(lt_, 0.1, 3.2); people = [('P', lerp(900, 420, p), Y, SI, dict(face=-1, walk=wk(p))), ('V', lerp(1080, 600, p), Y, SI, dict(face=-1, expr='sad', arm_l='cuffed', arm_r='cuffed', walk=wk(p), look=(0, 0.8))), ('A', 1340, Y, SI, dict(face=-1, arm_l='hip', expr='smile')), ('M', 1520, Y, SI, dict(mp, face=-1, expr='smile'))]; st = 'പുലർച്ചെ 5:00'
        else: people = [('O', 620, Y, SI, dict(face=1, expr='laugh', arm_r='give', give_prop='idol')), ('A', 1010, Y, SI, dict(face=-1 if name != 'arjun_laugh' else 1, expr='laugh' if name == 'arjun_laugh' else 'smile', arm_l='hip')), ('M', 1220, Y, SI, dict(mp, face=-1, expr='laugh', arm_r='eat')), ('D', 1450, Y - 14, SI, dict(face=-1, expr='smile')), ('S', 1620, Y - 14, SI, dict(face=-1, expr='smile', arm_r='wave')), ('T', 350, Y - 14, SI, dict(face=1, expr='smile', arm_r='hold', hold_prop='kettle'))]
        def d(ctx):
            bgs.paint(ctx, 'stat11'); people_draw(ctx, t, b, people, Y)
            if st: stamp(ctx, st)
        pos = {p_[0]: p_[1] for p_ in people}
        def fc(k, z=2.4): return fcam(k, pos.get(k, 960), z, Y)
        return d, {'station_police': [(920, 560, 1.1), (760, 640, 1.5)], 'gov_thanks': [fc('O', 2.1), (760, 640, 1.6)], 'end_group': [(960, 560, 1.08)], 'meenu_end': [(1120, 640, 1.8)], 'meenu_end_cu': [fc('M', 2.4), fc('M', 2.0)], 'arjun_laugh': [(1080, 620, 1.9)]}[name]
    if name.startswith('lineup'):
        foc = {'lineup_T': 'T', 'lineup_S': 'S', 'lineup_D': 'D', 'lineup_V': 'V'}.get(name); po = {'T': dict(expr='scared', arm_l='hold', hold_prop='kettle'), 'S': dict(expr='neutral', arm_r='hold', hold_prop='towel'), 'D': dict(expr='neutral', arm_l='hold', hold_prop='phone'), 'V': dict(expr='smug', arm_l='hip')}
        def d(ctx): lineup_world(ctx, t, b, focus=foc, poses=po)
        return d, ([(960, 560, 1.0)] if not foc else [lineup_head_cam(foc, 2.4), lineup_head_cam(foc, 1.6)])
    C = {
        'title': lambda c: title_card(c, t, lt_), 'idol_card': lambda c: idol_card(c, t, lt_), 'mud_card': lambda c: mud_card(c, t, lt_, 'show'), 'q_mud': lambda c: mud_card(c, t, lt_, 'q'), 'mud_explain': lambda c: mud_card(c, t, lt_, 'e'),
        'q_window': lambda c: window_card(c, t, lt_, 'q'), 'window_explain': lambda c: window_card(c, t, lt_, 'e1'), 'window_explain2': lambda c: window_card(c, t, lt_, 'e2'),
        'q_cups': lambda c: cups_card(c, t, lt_, 'q'), 'cups_explain': lambda c: cups_card(c, t, lt_, 'e1'), 'cups_explain2': lambda c: cups_card(c, t, lt_, 'e2'), 'search_card': lambda c: search_card(c, t, lt_),
        'q_buckets': lambda c: buckets_card(c, t, lt_, 'q'), 'buckets_explain': lambda c: buckets_card(c, t, lt_, 'e'), 'phone_rec': lambda c: phone_card(c, t, lt_, b),
        'fb_runner': lambda c: (runner_card(c, t, lt_), sepia(c), stamp(c, 'വിക്രമൻ പറഞ്ഞത്')), 'lie1': lambda c: lie_card(c, t, lt_, 1), 'lie2': lambda c: lie_card(c, t, lt_, 2), 'lie3': lambda c: lie_card(c, t, lt_, 3),
        'recap': lambda c: recap_card(c, t, lt_), 'plan_card': lambda c: plan_card(c, t, lt_), 'shoe_card': lambda c: shoe_card(c, t, lt_), 'end_card': lambda c: end_card(c, t, lt_),
    }
    return C[name], None

