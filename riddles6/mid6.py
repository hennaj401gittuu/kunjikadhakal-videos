# ====================================================================== Hard Malayalam Riddles #6 (worlds, props, cards, shots) — ALL on-screen text Malayalam
import rbgs2, rbgs3, rbgs4
from chars import BABU, KUNJAMMA, VELU, SHIBU, ANU, THOMAS, LATHA, SAJEEV, VINOD, FAIZAL
import mlpatch

def ftext(ctx, s, x, y, size, col='#ffffff', alpha=1.0, outline_=True, align='c', maxw=1800):
    """outlined Malayalam text (Manjari via mltext); y = baseline"""
    w = text_w(ctx, s, size)
    if w > maxw: size *= maxw/w
    return mlpatch.text(ctx, s, x, y, size, col, align=align, alpha=alpha, stroke=(0.03, 0.03, 0.08) if outline_ else None)

def poses_for2(b, who):
    if who in ('A', 'M'): return poses_for(b, who)
    sp = b['spk']
    return dict(expr='smile' if sp == who else 'neutral', arm_r='point' if sp == who else 'down', arm_l='hip')

def P_(ctx, b, t, who, spec, x, y, s, face, **kw):
    po = poses_for2(b, who); po['face'] = face; po['talk'] = talk_of(b, who, t); po.update(kw)
    human(ctx, x, y, s, spec, po, t)

APPU = dict(SHIBU); APPU.update(name='APPU', h=0.9, stache=None, beard=None)

# ------------------------------------------------------------------ studio / title / end cards (Malayalam)
def studio_world(ctx, t, b, board=None, lt_=0.0):
    rbgs.paint(ctx, 'studio')
    if board == 'tri':
        ctx.save(); ctx.translate(980, 300); ctx.scale(0.3, 0.3); ctx.translate(-960, -560)
        tri_fig(ctx, 1.0, chalk=True); ctx.restore()
    else:
        ftext(ctx, 'കടങ്കഥ സമയം', 980, 262, 62, '#f6f2e0', outline_=False)
        ftext(ctx, '6 കടുകട്ടി കടങ്കഥകൾ', 980, 350, 46, '#ffd23f', outline_=False)
    for k, (x, y, s) in ST.items():
        po = poses_for(b, k); po['face'] = 1 if k == 'A' else -1; po['talk'] = talk_of(b, k, t)
        human(ctx, x, y, s, ARJUN if k == 'A' else MEENU, po, t)

def title_card(ctx, t, lt_):
    rbgs.paint(ctx, 'studio'); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.55); ctx.paint()
    human(ctx, 380, 1080, 0.85, ARJUN, dict(face=1, arm_l='chin', expr='smug'), t)
    human(ctx, 1560, 1080, 0.85, MEENU, dict(face=-1, arm_l='chips', arm_r='eat', expr='smile'), t)
    s = 1 + 0.03*sprog(lt_, 0, 4)
    ctx.save(); ctx.translate(W/2, 380); ctx.scale(s, s)
    ftext(ctx, 'കടുകട്ടി കടങ്കഥകൾ', 0, 0, 120, '#ffffff', alpha=prog(lt_, 0.1, 0.3), maxw=1100)
    ftext(ctx, '#6', 0, 190, 170, '#ffd23f', alpha=prog(lt_, 0.4, 0.3)); ctx.restore()
    tagb(ctx, W/2, 780, '6% പേർക്ക് മാത്രം', prog(lt_, 1.0, 0.4), '#1a1a1a', bg='#ffd23f', size=58)

def score_card(ctx, t, lt_):
    rbgs.paint(ctx, 'studio'); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.6); ctx.paint()
    ftext(ctx, 'എത്രയെണ്ണം ശരിയായി?', W/2, 230, 88, '#ffffff', alpha=prog(lt_, 0.1, 0.3))
    for k in range(6):
        x = W/2 - 5*120 + k*240; p = prog(lt_, 0.6 + k*0.25, 0.3)
        ctx.arc(x, 470, 80, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2a6ae8', p)); ctx.fill()
        text(ctx, str(k + 1), x, 495, 76, '#ffffff', alpha=p)
    tagb(ctx, W/2, 700, 'സ്കോർ കമന്റ് ചെയ്യൂ: _ / 6', prog(lt_, 2.4, 0.3), '#1a1a1a', bg='#ffd23f', size=58)
    rrect(ctx, 460, 830, 1000, 150, 26); ctx.set_source_rgba(1, 1, 1, 0.95*prog(lt_, 3.0, 0.3)); ctx.fill()
    if lt_ > 3.0:
        text(ctx, 'കമന്റ് ചേർക്കൂ...', 520, 885, 34, '#9a9a9a', align='l')
        parts = ['', '5/6', '5/6 കിട്ടി!']; n = int(clamp((lt_ - 3.3)/1.2)*2.999)
        if parts[n]: text(ctx, parts[n], 520, 955, 56, '#222222', align='l')

def sub_card(ctx, t, lt_):
    rbgs.paint(ctx, 'studio'); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.55); ctx.paint()
    human(ctx, 420, 1080, 0.85, ARJUN, dict(face=1, arm_r='wave', expr='smile'), t)
    human(ctx, 1500, 1080, 0.85, MEENU, dict(face=-1, arm_l='chips', arm_r='wave', expr='laugh'), t)
    ftext(ctx, 'കൂടുതൽ കടങ്കഥകൾക്ക് സബ്സ്ക്രൈബ് ചെയ്യൂ!', W/2, 260, 70, '#ffffff', alpha=prog(lt_, 0.1, 0.3), maxw=1500)
    pp = 1 + 0.06*math.sin(t*7); sub = lt_ > 2.4
    ctx.save(); ctx.translate(W/2, 520); ctx.scale(pp, pp)
    rrect(ctx, -280, -80, 560, 160, 80); ctx.set_source_rgba(*hexc('#555555' if sub else '#e62117')); ctx.fill()
    ctx.select_font_face('Poppins ExtraBold', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(64)
    s_ = 'Subscribed' if sub else 'Subscribe'; e = ctx.text_extents(s_)
    ctx.move_to(-e.width/2 - e.x_bearing, 24); ctx.set_source_rgba(1, 1, 1, 1); ctx.show_text(s_); ctx.new_path(); ctx.restore()
    p = prog(lt_, 1.6, 0.5)
    if p > 0:
        yy = lerp(800, 560, sprog(lt_, 1.6, 0.6)) + 20*prog(lt_, 2.3, 0.15)
        ctx.arc(W/2 + 150, yy, 46, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f3c39a')); ctx.fill()
    ftext(ctx, 'എല്ലാ ദിവസവും പുതിയ രഹസ്യങ്ങൾ', W/2, 770, 52, '#ffd23f', alpha=prog(lt_, 1.0, 0.3))

# ------------------------------------------------------------------ R1 houseboat
def houseboat(ctx, x, wl, s, rungs_hl=0.0, t=0.0):
    """kettuvallam houseboat, hull centre x, waterline wl. Rope ladder on the near side at x + 330*s with 10 rungs above water."""
    ctx.save(); ctx.translate(x, wl); ctx.scale(s, s)
    bob = 3*math.sin(t*1.3); ctx.translate(0, bob)
    # reflection
    ctx.save(); ctx.scale(1, -0.35); ctx.move_to(-470, 0); ctx.curve_to(-300, 90, 300, 90, 470, 0); ctx.close_path(); ctx.restore()
    ctx.set_source_rgba(0.1, 0.06, 0.03, 0.25); ctx.fill()
    # hull
    ctx.move_to(-520, -120); ctx.curve_to(-470, 10, -300, 40, 0, 40); ctx.curve_to(300, 40, 470, 10, 520, -120)
    ctx.line_to(480, -110); ctx.curve_to(300, -95, -300, -95, -480, -110); ctx.close_path()
    ctx.set_source(lin(ctx, 0, -120, 0, 40, [(0, '#8a5a2e'), (0.5, '#5a3618'), (1, '#2e1a0a')])); ctx.fill()
    for k in range(4):
        yy = -90 + k*30
        ctx.move_to(-490 + k*12, yy); ctx.curve_to(-300, yy + 22 + k*4, 300, yy + 22 + k*4, 490 - k*12, yy); ctx.set_source_rgba(0.15, 0.08, 0.03, 0.5); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(-520, -120); ctx.curve_to(-300, -100, 300, -100, 520, -120); ctx.set_source_rgba(*hexc('#c89048')); ctx.set_line_width(8); ctx.stroke()
    # cabin posts + windows
    rrect(ctx, -380, -230, 760, 130, 8); ctx.set_source(lin(ctx, 0, -230, 0, -100, [(0, '#d8b880'), (1, '#a8844a')])); ctx.fill()
    for k in range(6):
        wx = -350 + k*120; rrect(ctx, wx, -210, 80, 70, 10); ctx.set_source_rgba(*hexc('#2a1a0e')); ctx.fill()
        rrect(ctx, wx + 6, -204, 68, 58, 8); ctx.set_source(lin(ctx, 0, -204, 0, -146, [(0, '#ffe2a0'), (1, '#e8a850')])); ctx.fill()
    # arched thatched roof (coir mat)
    ctx.move_to(-430, -225); ctx.curve_to(-380, -420, 380, -420, 430, -225); ctx.close_path()
    ctx.set_source(lin(ctx, 0, -380, 0, -225, [(0, '#e8c27a'), (0.6, '#c8954a'), (1, '#8a5e2a')])); ctx.fill()
    for k in range(13):
        xx = -400 + k*66; ctx.move_to(xx, -226); ctx.curve_to(xx*0.95, -300, xx*0.8, -340, xx*0.6, -360)
        ctx.set_source_rgba(0.45, 0.3, 0.12, 0.45); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(-430, -225); ctx.curve_to(-380, -420, 380, -420, 430, -225); ctx.set_source_rgba(0.35, 0.2, 0.08, 1); ctx.set_line_width(7); ctx.stroke()
    # rope ladder hanging from the upper-deck rail on the near side: rungs 1..10 above the water, 30 px apart
    lx = 330; R = 30; top = -10*R - 30
    ctx.move_to(lx - 60, top); ctx.line_to(lx + 60, top); ctx.set_source_rgba(*hexc('#6a4420')); ctx.set_line_width(10); ctx.stroke()
    for dx in (-26, 26):
        ctx.move_to(lx + dx, top); ctx.line_to(lx + dx, 30); ctx.set_source_rgba(*hexc('#e8d6a0')); ctx.set_line_width(5); ctx.stroke()
    for n in range(1, 11):
        y_ = -n*R + 6
        ctx.move_to(lx - 30, y_); ctx.line_to(lx + 30, y_); ctx.set_source_rgba(*hexc('#a8743e')); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        if rungs_hl > 0:
            q = clamp(rungs_hl*10 - (n - 1))
            if q > 0:
                ctx.arc(lx + 62, y_, 15, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2a6ae8', q)); ctx.fill()
                text(ctx, str(n), lx + 62, y_ + 7, 18, '#ffffff', alpha=q)
    ctx.restore()

HB = dict(x=1130, wl=850, s=0.95)
def hb_world(ctx, t, b, rise=0.0, hl=0.0):
    rbgs.paint(ctx, 'river')
    houseboat(ctx, HB['x'], HB['wl'] - rise, HB['s'], hl, t)
    if rise > 0:
        ctx.rectangle(0, HB['wl'] - rise + 6, W, rise); ctx.set_source_rgba(0.18, 0.45, 0.62, 0.92); ctx.fill()
        for k in range(18):
            xx = (k*130 + t*40) % W; ctx.move_to(xx, HB['wl'] - rise + 14); ctx.line_to(xx + 60, HB['wl'] - rise + 14)
            ctx.set_source_rgba(1, 1, 1, 0.25); ctx.set_line_width(3); ctx.stroke()
    ctx.set_source_rgba(0.1, 0.12, 0.2, 0.0); ctx.paint()
    P_(ctx, b, t, 'V', BABU, 420, 1050, 0.62, 1)
    pm = poses_for(b, 'M'); pm['face'] = 1; pm['talk'] = talk_of(b, 'M', t)
    if b['spk'] == 'M': pm.update(expr='shock')
    human(ctx, 200, 1060, 0.58, MEENU, pm, t)
    if b['spk'] == 'V':
        for k in range(10):   # monsoon rain
            rnd = random.Random(k)
            x0 = rnd.uniform(0, W); y0 = (rnd.uniform(0, H) + t*900) % H
            ctx.move_to(x0, y0); ctx.line_to(x0 - 10, y0 + 40); ctx.set_source_rgba(0.8, 0.9, 1, 0.5); ctx.set_line_width(2); ctx.stroke()

def boat_diag(ctx, x, wl, s, rise, lt_, lab, count=0.0, old=None):
    """simple side-view diagram: water band, boat + ladder (10 rungs above water)"""
    ctx.rectangle(x - 330, wl - rise, 660, 1080 - (wl - rise)); ctx.set_source(lin(ctx, 0, wl - rise, 0, 1080, [(0, '#2a7ab0'), (1, '#0a2a4a')])); ctx.fill()
    if old is not None:
        ctx.set_dash([14, 10]); ctx.move_to(x - 330, old); ctx.line_to(x + 330, old); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(4); ctx.stroke(); ctx.set_dash([])
    houseboat(ctx, x - 150*s, wl - rise, s, count, 0.0)
    ftext(ctx, lab, x, 230, 52, '#ffd23f')

# ------------------------------------------------------------------ R2 snake boat
def chundan(ctx, x0, x1, y, painted=1.0, t=0.0, cols=None):
    """long chundan vallam on wooden blocks; painted = fraction (left to right) painted black"""
    L = x1 - x0
    for bx in (x0 + 0.2*L, x0 + 0.5*L, x0 + 0.8*L):
        rrect(ctx, bx - 40, y + 10, 80, 60, 6); ctx.set_source(lin(ctx, 0, y + 10, 0, y + 70, [(0, '#8a6a42'), (1, '#4a3418')])); ctx.fill()
    def hull():
        ctx.move_to(x0, y - 20); ctx.curve_to(x0 + 0.3*L, y + 20, x0 + 0.7*L, y + 20, x1 - 120, y - 10)
        ctx.curve_to(x1 - 40, y - 30, x1, y - 120, x1 + 10, y - 300)      # raised stern (amaram)
        ctx.line_to(x1 - 20, y - 300); ctx.curve_to(x1 - 40, y - 150, x1 - 100, y - 60, x1 - 160, y - 50)
        ctx.curve_to(x0 + 0.6*L, y - 45, x0 + 0.2*L, y - 45, x0 - 40, y - 60); ctx.close_path()
    hull(); ctx.set_source(lin(ctx, 0, y - 60, 0, y + 20, [(0, '#b8946a'), (1, '#7a5a38')])); ctx.fill()
    if painted > 0:
        ctx.save(); hull(); ctx.clip()
        if cols:
            for k, c in enumerate(cols):
                if c: ctx.rectangle(x0 - 60 + k*(L + 80)/6, y - 320, (L + 80)/6 + 1, 400); ctx.set_source(lin(ctx, 0, y - 60, 0, y + 20, [(0, lt(c, 0.25)), (1, dk(c, 0.2))])); ctx.fill()
        else:
            ctx.rectangle(x0 - 60, y - 320, (L + 80)*painted, 400); ctx.set_source(lin(ctx, 0, y - 60, 0, y + 20, [(0, '#3a3a40'), (1, '#0a0a10')])); ctx.fill()
        ctx.restore()
    ctx.move_to(x0 - 40, y - 60); ctx.curve_to(x0 + 0.2*L, y - 45, x0 + 0.6*L, y - 45, x1 - 160, y - 50)
    ctx.set_source_rgba(*hexc('#e0b850')); ctx.set_line_width(6); ctx.stroke()
    ctx.arc(x1 + 2, y - 305, 14, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f0c848')); ctx.fill()   # brass knob

def paint_pot(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -40, -70, 80, 70, 8); ctx.set_source(lin(ctx, -40, 0, 40, 0, [(0, '#8a96a2'), (0.5, '#d8e0e8'), (1, '#6a7682')])); ctx.fill()
    ellipse(ctx, 0, -70, 40, 10); ctx.set_source_rgba(0.08, 0.08, 0.1, 1); ctx.fill()
    ctx.arc(0, -70, 44, math.pi, 2*math.pi); ctx.set_source_rgba(0.3, 0.3, 0.34, 1); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()

SB = (260, 1560, 830)
def sb_world(ctx, t, b, lt_=0.0, painted=0.35):
    rbgs.paint(ctx, 'river')
    ctx.rectangle(0, 900, W, 180); ctx.set_source(lin(ctx, 0, 900, 0, 1080, [(0, '#9a7448'), (1, '#5a3e20')])); ctx.fill()
    for k in range(24): ctx.move_to(k*84, 900); ctx.line_to(k*84 - 40, 1080); ctx.set_source_rgba(0.25, 0.15, 0.06, 0.4); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(0, 896, W, 8); ctx.set_source_rgba(*hexc('#c8a070')); ctx.fill()
    chundan(ctx, SB[0], SB[1], SB[2], painted, t)
    paint_pot(ctx, 1640, 1040, 0.9)
    P_(ctx, b, t, 'K', KUTTAN, 1760, 1070, 0.6, -1, **({'arm_r': 'give'} if b['spk'] != 'K' else {}))
    P_(ctx, b, t, 'P', APPU, 1080, 1075, 0.6, 1, **({'arm_r': 'give'} if b['spk'] != 'P' else {}))
    pm = poses_for(b, 'M'); pm['face'] = 1; pm['talk'] = talk_of(b, 'M', t)
    human(ctx, 220, 1075, 0.58, MEENU, pm, t)

# ------------------------------------------------------------------ R3 triangles
APX = (960, 190); BX = [460, 710, 960, 1210, 1460]; BY = 900; MY = (APX[1] + BY)/2
def mid_x(k): return (APX[0] + BX[k])/2
def tri_fig(ctx, p=1.0, chalk=False, hl=None):
    """big triangle with 3 inner lines from the apex + a middle horizontal; hl = (i, j, level) filled triangle"""
    col = (0.95, 0.95, 0.9, 1) if chalk else (1, 1, 1, 1)
    if hl:
        i, j, lev = hl; yy = MY if lev == 0 else BY
        xi = mid_x(i) if lev == 0 else BX[i]; xj = mid_x(j) if lev == 0 else BX[j]
        ctx.move_to(*APX); ctx.line_to(xi, yy); ctx.line_to(xj, yy); ctx.close_path()
        ctx.set_source_rgba(1, 0.8, 0.15, 0.55); ctx.fill_preserve(); ctx.set_source_rgba(1, 0.85, 0.2, 1); ctx.set_line_width(10); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(9)
    segs = [(APX, (BX[k], BY)) for k in range(5)] + [((BX[0], BY), (BX[4], BY)), ((mid_x(0), MY), (mid_x(4), MY))]
    for k, (a, b_) in enumerate(segs):
        q = clamp(p*len(segs) - k)
        if q <= 0: continue
        ctx.move_to(*a); ctx.line_to(lerp(a[0], b_[0], q), lerp(a[1], b_[1], q)); ctx.set_source_rgba(*col); ctx.stroke()

TRIS = [(i, j, lev) for lev in (0, 1) for i in range(5) for j in range(i + 1, 5)]

# ------------------------------------------------------------------ R4 elephants
def elephant(ctx, x, y, s, face=1, t=0.0, gold=False, cap=False):
    """temple elephant, side view, feet on y, facing face (+1 right)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s*face, s)
    sw = 6*math.sin(t*1.5 + x*0.01)
    ellipse(ctx, 0, 4, 230, 26); ctx.set_source_rgba(0, 0, 0, 0.22); ctx.fill()
    body = '#6e6a6a' if not gold else '#7a6a5a'
    for k, (lx, dk_) in enumerate(((-150, 0.25), (110, 0.25), (-100, 0.0), (160, 0.0))):
        rrect(ctx, lx - 38, -230, 76, 230, 26); ctx.set_source(lin(ctx, lx - 38, 0, lx + 38, 0, [(0, dk(body, 0.2 + dk_)), (0.5, lt(body, 0.1 - dk_)), (1, dk(body, 0.35 + dk_))])); ctx.fill()
        for nx in (-18, 0, 18): ctx.arc(lx + nx, -6, 8, math.pi, 2*math.pi); ctx.set_source_rgba(0.9, 0.88, 0.82, 0.8); ctx.fill()
    ellipse(ctx, 0, -300, 230, 150); ctx.set_source(rad(-60, -380, 20, 300, [(0, hexc(lt(body, 0.25))), (1, hexc(dk(body, 0.3)))])); ctx.fill()
    ctx.move_to(-225, -300); ctx.curve_to(-250, -260, -258, -230, -250, -200); ctx.set_source_rgba(*hexc(dk(body, 0.3))); ctx.set_line_width(10); ctx.stroke()   # tail
    # head
    ellipse(ctx, 210, -380, 120, 120); ctx.set_source(rad(180, -430, 10, 150, [(0, hexc(lt(body, 0.25))), (1, hexc(dk(body, 0.25)))])); ctx.fill()
    # trunk
    ctx.move_to(290, -360); ctx.curve_to(340, -280, 330 + sw, -160, 300 + sw, -70); ctx.set_source_rgba(*hexc(dk(body, 0.1))); ctx.set_line_width(56); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    for k in range(7):
        tt = 0.2 + k*0.11; xx = lerp(300, 310 + sw, tt); yy = lerp(-330, -90, tt)
        ctx.move_to(xx - 22, yy); ctx.line_to(xx + 22, yy + 4); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(3); ctx.stroke()
    # tusk
    ctx.move_to(260, -300); ctx.curve_to(300, -250, 330, -240, 370, -262); ctx.set_source_rgba(*hexc('#f6efdc')); ctx.set_line_width(18); ctx.stroke()
    # ear
    ctx.move_to(150, -460); ctx.curve_to(60, -470, 40, -340, 90, -270); ctx.curve_to(130, -250, 170, -300, 170, -360); ctx.close_path()
    ctx.set_source(lin(ctx, 40, 0, 170, 0, [(0, dk(body, 0.3)), (1, lt(body, 0.05))])); ctx.fill()
    ctx.arc(250, -410, 9, 0, 2*math.pi); ctx.set_source_rgba(0.05, 0.05, 0.05, 1); ctx.fill()
    ctx.arc(253, -413, 3, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    if cap or gold:   # nettipattam (golden caparison) on the forehead
        ctx.move_to(200, -490); ctx.line_to(320, -470); ctx.line_to(300, -300); ctx.line_to(260, -250); ctx.line_to(230, -310); ctx.close_path()
        ctx.set_source(lin(ctx, 200, 0, 320, 0, [(0, '#f8d84a'), (0.5, '#fff0a0'), (1, '#c89018')])); ctx.fill()
        for k in range(5):
            ctx.arc(255 + (k % 2)*20, -455 + k*38, 9, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#c82a1a')); ctx.fill()
        ctx.move_to(-160, -440); ctx.curve_to(-60, -470, 60, -470, 140, -440); ctx.set_source_rgba(*hexc('#e8b830')); ctx.set_line_width(14); ctx.stroke()
    ctx.restore()

HERD = [(380 + (k % 6)*200 + (k//6 % 2)*90, 780 + (k//6)*70, 0.26 + (k//6)*0.04) for k in range(17)]
SONS = [(1300, SHIBU), (1480, VINOD), (1660, SAJEEV)]
def el_world(ctx, t, b, lt_=0.0, arjun=False, angry=False):
    rbgs.paint(ctx, 'well')
    for k, (x, y, s) in enumerate(HERD):
        elephant(ctx, x, y, s, 1 if k % 3 else -1, t + k)
    P_(ctx, b, t, 'T', THOMAS, 980, 1060, 0.62, 1, arm_l='notebook', **({'arm_r': 'write'} if b['spk'] != 'T' else {}))
    for k, (x, sp) in enumerate(SONS):
        po = dict(face=-1, expr='angry' if angry else ('think' if k != 1 else 'neutral'), arm_l='hip', arm_r='point' if (angry and k == 1) else 'down')
        human(ctx, x, 1062, 0.6, sp, po, t)
    pm = poses_for(b, 'M'); pm['face'] = 1; pm['talk'] = talk_of(b, 'M', t)
    if b['spk'] == 'M': pm.update(expr='shock')
    human(ctx, 170, 1070, 0.56, MEENU, pm, t)
    if arjun:
        pa = poses_for(b, 'A'); pa['face'] = 1; pa['talk'] = talk_of(b, 'A', t); pa['walk'] = t*3 if lt_ < 1.5 else None
        human(ctx, lerp(-100, 400, sprog(lt_, 0, 1.6)), 1068, 0.62, ARJUN, pa, t)

def will_paper(ctx, x, y, s, p=1.0):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*back(p), s*back(p)); ctx.rotate(-0.03)
    rrect(ctx, -330, -220, 660, 440, 12); ctx.set_source(lin(ctx, 0, -220, 0, 220, [(0, '#f6ecd0'), (1, '#e0cfa0')])); ctx.fill()
    ftext(ctx, 'വിൽപത്രം', 0, -140, 60, '#5a2a10', outline_=False)
    for k, (s_, c) in enumerate((('മൂത്ത മകൻ: 1/2', '#2a4a8a'), ('രണ്ടാമൻ: 1/3', '#8a4a10'), ('ഇളയവൻ: 1/9', '#1a6a2a'))):
        ftext(ctx, s_, 0, -40 + k*80, 50, c, outline_=False)
    ftext(ctx, 'ആനയെ മുറിക്കരുത്!', 0, 200, 40, '#a01a1a', outline_=False)
    ctx.restore()

# ------------------------------------------------------------------ R5 cake
ICE, ICE_L, SPONGE = '#5a2e14', '#7a4426', '#f0c878'
def iso(cx, cy, u, x, y, z):
    return cx + (x - y)*0.866*u, cy + (x + y)*0.5*u - z*u

def cube_cake(ctx, cx, cy, u, sep=0.0, hl=None, hl_col='#3fe08a', nums=None, alpha=1.0):
    """3x3x3 iced cake in isometric view. sep: gap between pieces (cut view). hl: set of (x,y,z) highlighted."""
    order = sorted([(x, y, z) for x in range(3) for y in range(3) for z in range(3)], key=lambda c: (c[0] + c[1] + c[2], c[2]))
    k = 0
    for (x, y, z) in order:
        ox, oy, oz = x*(1 + sep), y*(1 + sep), z*(1 + sep)
        P = lambda a, b_, c: iso(cx, cy, u, ox + a, oy + b_, oz + c)
        faces = [([(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)], z == 2, 1.0),      # top
                 ([(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)], x == 2, 0.8),      # +x (right-front)
                 ([(0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)], y == 2, 0.65)]     # +y (left-front)
        for pts, iced, sh in faces:
            ctx.move_to(*P(*pts[0]))
            for q in pts[1:]: ctx.line_to(*P(*q))
            ctx.close_path()
            base = ICE if iced else SPONGE
            r_, g_, b2 = hexc(base)[:3]
            ctx.set_source_rgba(r_*sh + (0.08 if iced and sh == 1.0 else 0), g_*sh, b2*sh, alpha); ctx.fill_preserve()
            ctx.set_source_rgba(0.2, 0.1, 0.05, 0.6*alpha); ctx.set_line_width(2); ctx.stroke()
        if hl and (x, y, z) in hl:
            c0 = P(0.5, 0.5, 1.0) if z == 2 or sep > 0 else P(0.5, 0.5, 1.0)
            ctx.move_to(*P(0, 0, 1)); ctx.line_to(*P(1, 0, 1)); ctx.line_to(*P(1, 0, 0)); ctx.line_to(*P(1, 1, 0)); ctx.line_to(*P(0, 1, 0)); ctx.line_to(*P(0, 1, 1)); ctx.close_path()
            ctx.set_source_rgba(*hexc(hl_col, 0.45*alpha)); ctx.fill_preserve(); ctx.set_source_rgba(*hexc(hl_col, alpha)); ctx.set_line_width(5); ctx.stroke()
            if nums and (x, y, z) in nums:
                cxp, cyp = P(0.5, 0.5, 0.5)
                ctx.arc(cxp, cyp, u*0.26, 0, 2*math.pi); ctx.set_source_rgba(0.05, 0.05, 0.1, 0.85); ctx.fill()
                text(ctx, str(nums[(x, y, z)]), cxp, cyp + u*0.12, u*0.32, '#ffffff')
    # icing drips on the top edge (only for the uncut cake)
    if sep == 0:
        for k in range(9):
            a = iso(cx, cy, u, 3, k/3, 3); ctx.arc(a[0], a[1] + 10, 7, 0, 2*math.pi); ctx.set_source_rgba(*hexc(ICE_L, alpha)); ctx.fill()

def iced_count(c): return sum(v in (0, 2) for v in c)
CUBES = [(x, y, z) for x in range(3) for y in range(3) for z in range(3)]
CORNERS = {c for c in CUBES if iced_count(c) == 3}
EDGES = {c for c in CUBES if iced_count(c) == 2}

def ck_world(ctx, t, b, lt_=0.0, cut=0.0, sign=True):
    rbgs.paint(ctx, 'bakery')
    rrect(ctx, 600, 36, 720, 116, 14); ctx.set_source(lin(ctx, 0, 36, 0, 152, [(0, '#8a2a1a'), (1, '#5a160c')])); ctx.fill()
    rrect(ctx, 612, 48, 696, 92, 10); ctx.set_source_rgba(0.95, 0.85, 0.6, 1); ctx.set_line_width(4); ctx.stroke()
    ftext(ctx, 'അമ്മിണി ബേക്കറി', 960, 120, 62, '#fff4d8', outline_=False)
    # cake stand on the counter
    ellipse(ctx, 960, 846, 230, 26); ctx.set_source(lin(ctx, 730, 0, 1190, 0, [(0, '#c8c8d0'), (0.5, '#ffffff'), (1, '#9a9aa8')])); ctx.fill()
    cube_cake(ctx, 960, 846 - 3*80*1.0 + 40, 80, sep=cut)
    P_(ctx, b, t, 'AM', AMMINI, 1560, 1072, 0.62, -1)
    pm = poses_for(b, 'M'); pm['face'] = 1; pm['talk'] = talk_of(b, 'M', t)
    if b['spk'] == 'M': pm.update(expr='laugh')
    human(ctx, 330, 1072, 0.6, MEENU, pm, t)

# ------------------------------------------------------------------ R6 tea stall: milk + water
MILK, WATER = (0.98, 0.97, 0.92), (0.55, 0.78, 0.95)
def glass(ctx, x, y, s, fill=1.0, milk_frac=0.0, lab=None, bars=None):
    """tumbler glass, bottom centre (x, y). bars: list of (fraction, rgb) stacked from the bottom (diagram mode)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    def shape(): ctx.move_to(-70, -260); ctx.line_to(70, -260); ctx.line_to(56, 0); ctx.line_to(-56, 0); ctx.close_path()
    shape(); ctx.set_source_rgba(0.85, 0.92, 1, 0.18); ctx.fill()
    ctx.save(); shape(); ctx.clip()
    h = 240*fill
    if bars:
        y0 = 0
        for fr, rgb in bars:
            hh_ = 240*fr; ctx.rectangle(-80, y0 - hh_, 160, hh_ + 0.5); ctx.set_source_rgba(*rgb, 0.95); ctx.fill(); y0 -= hh_
    else:
        c = tuple(lerp(WATER[k], MILK[k], milk_frac) for k in range(3))
        ctx.rectangle(-80, -h, 160, h); ctx.set_source_rgba(*c, 0.95); ctx.fill()
        ctx.rectangle(-80, -h, 160, 8); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
    ctx.restore()
    shape(); ctx.set_source_rgba(1, 1, 1, 0.75); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(-52, -240); ctx.line_to(-44, -20); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()
    if lab: tagb(ctx, x, y + 50*s, lab, 1.0, '#ffffff', size=int(34*s/0.9))

def spoon(ctx, x, y, s, rot=0.0, full=None):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, 0, -7, 170, 14, 7); ctx.set_source(lin(ctx, 0, -7, 0, 7, [(0, '#eef2f6'), (1, '#8a96a2')])); ctx.fill()
    ellipse(ctx, -30, 0, 40, 24); ctx.set_source(lin(ctx, -70, 0, 10, 0, [(0, '#f6f8fa'), (1, '#9aa6b2')])); ctx.fill()
    if full: ellipse(ctx, -30, 0, 30, 15); ctx.set_source_rgba(*full, 1); ctx.fill()
    ctx.restore()

def tc_world(ctx, t, b, lt_=0.0, mode='still'):
    rbgs.paint(ctx, 'munnar')
    rrect(ctx, 1425, 74, 270, 58, 8); ctx.set_source_rgba(*hexc('#1a4a2a')); ctx.fill()
    ftext(ctx, 'തേയില ഫാക്ടറി', 1560, 116, 30, '#f6f2d8', outline_=False)
    # tea stall: roof + back
    ctx.rectangle(1000, 380, 900, 520); ctx.set_source(lin(ctx, 0, 380, 0, 900, [(0, '#6a4a2a'), (1, '#4a3018')])); ctx.fill()
    for k in range(10): ctx.rectangle(1000 + k*90, 380, 4, 520); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.fill()
    ctx.move_to(960, 400); ctx.line_to(1940, 400); ctx.line_to(1900, 320); ctx.line_to(1000, 320); ctx.close_path()
    ctx.set_source(lin(ctx, 0, 320, 0, 400, [(0, '#c83a2a'), (1, '#8a2012')])); ctx.fill()
    rrect(ctx, 1240, 420, 420, 80, 10); ctx.set_source_rgba(*hexc('#f6e6b0')); ctx.fill()
    ftext(ctx, 'രാജു ടീ സ്റ്റാൾ', 1450, 480, 50, '#6a1a10', outline_=False)
    for k, c in enumerate(('#d84a2a', '#e8b030', '#4a8a3a')):    # glass jars of snacks
        rrect(ctx, 1080 + k*110, 560, 80, 100, 14); ctx.set_source_rgba(*hexc(c, 0.85)); ctx.fill()
        rrect(ctx, 1080 + k*110, 548, 80, 18, 6); ctx.set_source_rgba(0.9, 0.9, 0.95, 1); ctx.fill()
    P_(ctx, b, t, 'R', RAJU, 1500, 1030, 0.64, -1, **({'arm_r': 'give'} if mode in ('pour1', 'pour2') else {}))
    # counter
    rrect(ctx, 760, 840, 1100, 40, 8); ctx.set_source(lin(ctx, 0, 840, 0, 880, [(0, '#b07a48'), (1, '#6a4220')])); ctx.fill()
    ctx.rectangle(780, 880, 1060, 200); ctx.set_source(lin(ctx, 0, 880, 0, 1080, [(0, '#8a5a30'), (1, '#4a2e14')])); ctx.fill()
    for k in range(8): ctx.rectangle(800 + k*130, 880, 6, 200); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
    mf_w = 0.0 if mode == 'still' else (0.1 if mode in ('pour1',) and lt_ > 1.5 else (0.1 if mode == 'pour2' else 0.0))
    glass(ctx, 1020, 846, 0.5, 1.0, 1.0)
    glass(ctx, 1240, 846, 0.5, 1.0, mf_w*2.5)
    tagb(ctx, 1020, 880, 'പാൽ', 1.0, '#ffffff', size=30); tagb(ctx, 1240, 880, 'വെള്ളം', 1.0, '#7ab8ff', size=30)
    if mode == 'pour1':
        q = clamp(lt_/1.5); sx = lerp(1020, 1240, q); spoon(ctx, sx + 40, 690 - 60*math.sin(q*math.pi), 0.55, -0.2, MILK)
    if mode == 'pour2':
        q = clamp(lt_/1.5); sx = lerp(1240, 1020, q); spoon(ctx, sx + 40, 690 - 60*math.sin(q*math.pi), 0.55, -0.2, tuple(lerp(WATER[k], MILK[k], 0.1) for k in range(3)))
    pm = poses_for(b, 'M'); pm['face'] = 1; pm['talk'] = talk_of(b, 'M', t)
    if b['spk'] == 'M': pm.update(expr='smug', arm_r='point')
    human(ctx, 460, 1072, 0.62, MEENU, pm, t)

# ------------------------------------------------------------------ answer cards
def a1_6(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    if step == 0:
        ftext(ctx, '4 മണിക്കൂർ × 20 സെ.മീ = 80 സെ.മീ', W/2, 140, 62, '#ffd23f')
        rise = 160*sprog(lt_, 0.8, 2.5)
        ctx.save(); ctx.rectangle(0, 0, W, H); ctx.clip()
        # a fixed pole (what most people imagine): rungs drown
        for px in (700, 840): ctx.rectangle(px - 12, 280, 24, 800); ctx.set_source_rgba(*hexc('#8a6a42')); ctx.fill()
        for k in range(10):
            yy = 840 - k*55; ctx.move_to(690, yy); ctx.line_to(850, yy); ctx.set_source_rgba(*hexc('#c89048')); ctx.set_line_width(12); ctx.stroke()
            text(ctx, str(k + 1), 900, yy + 12, 34, '#ffffff')
        ctx.rectangle(200, 870 - rise, 1500, 210 + rise); ctx.set_source_rgba(0.16, 0.48, 0.72, 0.85); ctx.fill()
        ctx.restore()
        measure(ctx, 950, 950 + 0.01, 870, '', 0.0)
        if rise > 2:
            ctx.move_to(940, 870); ctx.line_to(940, 870 - rise); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(5); ctx.stroke()
            tagb(ctx, 1140, 870 - rise/2, '80 സെ.മീ', 1.0, '#ffffff', size=44)
        tagb(ctx, 1400, 560, 'വെള്ളം പൊങ്ങുന്നു', prog(lt_, 0.5, 0.3), '#7ab8ff', size=48)
        return
    ftext(ctx, 'ബോട്ട് വെള്ളത്തിൽ പൊങ്ങിക്കിടക്കുന്നു!', W/2, 130, 62, '#ffd23f')
    for k, (x, lab) in enumerate(((500, 'ഇപ്പോൾ'), (1420, '4 മണിക്കൂർ കഴിഞ്ഞ്'))):
        rise = 0 if k == 0 else 160*sprog(lt_, 0.8, 2.5) if step == 1 else 160
        ctx.save(); ctx.rectangle(x - 420, 170, 840, 910); ctx.clip()
        ctx.rectangle(x - 420, 170, 840, 910); ctx.set_source(lin(ctx, 0, 170, 0, 1080, [(0, '#1a3a6a'), (1, '#0a1830')])); ctx.fill()
        ctx.rectangle(x - 420, 860 - rise, 840, 400); ctx.set_source(lin(ctx, 0, 860 - rise, 0, 1080, [(0, '#2a7ab0'), (1, '#0a2a4a')])); ctx.fill()
        if k == 1:
            ctx.set_dash([14, 10]); ctx.move_to(x - 420, 860); ctx.line_to(x + 420, 860); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(4); ctx.stroke(); ctx.set_dash([])
        cnt = clamp((lt_ - 1.0)/3.0) if step == 2 else 0.0
        houseboat(ctx, x - 150*0.62, 860 - rise, 0.62, cnt if (step == 2) else 0.0, 0.0)
        if k == 1 and step >= 1 and rise > 5:
            ctx.move_to(x - 330, 860 - 300); ctx.line_to(x - 330, 860 - 300 - rise*0.8); ctx.set_source_rgba(0.3, 1, 0.5, 1); ctx.set_line_width(8); ctx.stroke()
            ctx.move_to(x - 350, 860 - 300 - rise*0.8 + 20); ctx.line_to(x - 330, 860 - 300 - rise*0.8); ctx.line_to(x - 310, 860 - 300 - rise*0.8 + 20); ctx.stroke()
        ctx.restore()
        ftext(ctx, lab, x, 230, 50, '#ffffff')
        if step == 2: tagb(ctx, x, 1000, '10 പടികൾ', prog(lt_, 4.0, 0.3), '#7aff8a', size=46)
    if step == 1: tagb(ctx, W/2, 1000, 'ബോട്ടും ഏണിയും ഒപ്പം പൊങ്ങും', prog(lt_, 3.5, 0.3), '#7aff8a', size=48)
    if step == 2: green_box(ctx, W/2, 640, 'ഉത്തരം – 10 പടികൾ', prog(lt_, 5.0, 0.35), 54)

def a2_6(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, 'വള്ളം = 6 ഭാഗം', W/2, 120, 64, '#ffd23f')
    rows = [('കുട്ടൻ: ദിവസം 1 ഭാഗം', '#4a8ae8', 1), ('അപ്പു: ദിവസം 2 ഭാഗം', '#f08a2a', 2)]
    for r, (lab, col, per) in enumerate(rows):
        if r > step and step < 2: continue
        if step == 2: continue
        y = 420 + r*330
        p = prog(lt_, 0.5, 0.3) if r == step else 1.0
        n = int(clamp((lt_ - 1.5)/3.0)*6.99) if r == step else 6
        cols = [col if k < min(per, 6) else None for k in range(6)]
        chundan(ctx, 330, 1430, y, 1.0, t, cols=[col if k < per else '#9a7a58' for k in range(6)])
        for k in range(6):
            marker(ctx, 330 - 30 + (k + 0.5)*1180/6, y + 90, k + 1, p)
        tagb(ctx, 1690, y - 90, lab, p, col, size=44)
    if step == 2:
        for d in range(2):
            y = 430 + d*330
            n_ = 3 if (d == 0 or lt_ > 3.0) else 0
            cols = []
            for k in range(6):
                if d == 0: cols.append('#4a8ae8' if k == 0 else ('#f08a2a' if k in (1, 2) else '#9a7a58'))
                else: cols.append('#4a8ae8' if k in (0, 3) else ('#f08a2a' if k in (1, 2, 4, 5) else '#9a7a58'))
            if d == 1 and lt_ < 2.5: continue
            chundan(ctx, 330, 1430, y, 1.0, t, cols=cols)
            tagb(ctx, 1700, y - 60, f'ദിവസം {d + 1}', 1.0, '#ffffff', size=46)
            tagb(ctx, 1700, y + 20, f'{3*(d + 1)} / 6', 1.0, '#7aff8a', size=46)
        tagb(ctx, 700, 210 + 0, 'ഒരുമിച്ച്: 1 + 2 = 3 ഭാഗം / ദിവസം', prog(lt_, 0.4, 0.3), '#ffffff', size=46)
        green_box(ctx, W/2, 1000, 'ഉത്തരം – 2 ദിവസം', prog(lt_, 4.5, 0.35), 54)

def a3_6(ctx, t, lt_, step):
    card(ctx, 'card_green')
    if step == 0:
        tri_fig(ctx, 1.0, chalk=True)
        cols = ['#ff6a6a', '#ffd23f', '#7aff8a', '#7ab8ff', '#ff9ad0']
        for k in range(5):
            q = prog(lt_, 0.8 + k*0.6, 0.3)
            if q > 0:
                ctx.move_to(*APX); ctx.line_to(BX[k], BY); ctx.set_source_rgba(*hexc(cols[k], q)); ctx.set_line_width(14); ctx.stroke()
                marker(ctx, BX[k], BY + 80, k + 1, q)
        tagb(ctx, 1600, 300, 'മൂലയിൽ നിന്ന് 5 വരകൾ', prog(lt_, 4.0, 0.3), '#ffd23f', size=44)
        return
    if step == 1:
        n = int(clamp((lt_ - 1.0)/6.0)*10)
        hl = TRIS[min(n, 9)] if lt_ > 1.0 else None
        tri_fig(ctx, 1.0, chalk=True, hl=hl)
        tagb(ctx, 1600, 300, '5 വരയിൽ 2: 10 രീതി', prog(lt_, 0.4, 0.3), '#ffd23f', size=44)
        if hl: tagb(ctx, 1600, 460, f'നടുവിലെ വര: {min(n, 9) + 1}', 1.0, '#ffffff', size=48)
        return
    n = 10 + int(clamp((lt_ - 0.5)/4.0)*10)
    hl = TRIS[min(n, 19)]
    tri_fig(ctx, 1.0, chalk=True, hl=hl)
    tagb(ctx, 1600, 300, '10 + 10 = 20', prog(lt_, 4.5, 0.3), '#7aff8a', size=52)
    tagb(ctx, 1600, 460, f'ത്രികോണം: {min(n, 19) + 1}', 1.0, '#ffffff', size=48)
    green_box(ctx, W/2, 1010, 'ഉത്തരം – 20 ത്രികോണം', prog(lt_, 5.5, 0.35), 52)

def herd_grid(ctx, lt_, step):
    pos = [(250 + (k % 6)*240, 420 + (k//6)*230) for k in range(18)]
    groups = [(range(0, 9), '#4a8ae8', 'മൂത്ത മകൻ: 9'), (range(9, 15), '#f08a2a', 'രണ്ടാമൻ: 6'), (range(15, 17), '#3fc76a', 'ഇളയവൻ: 2')]
    for k, (x, y) in enumerate(pos):
        gold = k == 17
        if gold and step == 0: dx = lerp(700, 0, sprog(lt_, 0.5, 2.0))
        elif gold and step == 2: dx = lerp(0, 900, sprog(lt_, 6.5, 2.0))
        else: dx = 0
        if step >= 1 and not gold:
            for gi, (rg, col, lab) in enumerate(groups):
                if k in rg:
                    q = prog(lt_, 0.5 + gi*1.4, 0.3) if step == 1 else 1
                    rrect(ctx, x - 105, y - 170, 210, 190, 20); ctx.set_source_rgba(*hexc(col, 0.35*q)); ctx.fill()
        elephant(ctx, x + dx, y, 0.3, 1, lt_ + k, gold=gold, cap=gold)
        if gold and (step == 0 or step == 2): tagb(ctx, x + dx, y + 50, 'അമ്പലത്തിലെ ആന', 1.0, '#ffd23f', size=30)
    if step >= 1:
        for gi, (rg, col, lab) in enumerate(groups):
            q = prog(lt_, 0.5 + gi*1.4, 0.3) if step == 1 else 1
            tagb(ctx, 1720, 380 + gi*130, lab, q, col, size=46)

def a4_6(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, ['17 + 1 കടം = 18 ആന', '18 ÷ 2 = 9  •  18 ÷ 3 = 6  •  18 ÷ 9 = 2', '9 + 6 + 2 = 17'][step], W/2, 140, 60, '#ffd23f')
    herd_grid(ctx, lt_, step)
    if step == 2: green_box(ctx, 1640, 900, 'ഉത്തരം – 9, 6, 2', prog(lt_, 8.0, 0.35), 50)

def a5_6(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    ftext(ctx, ['മൂലകൾ: 3 വശത്ത് ഐസിംഗ്', 'അരികിന്റെ നടു: 2 വശത്ത് ഐസിംഗ്', '12 അരികുകൾ = 12 കഷണം'][step], W/2, 130, 62, '#ffd23f')
    sep = 0.35
    if step == 0:
        cube_cake(ctx, 820, 560, 105, sep=sep, hl=CORNERS if lt_ > 1.0 else None, hl_col='#ff6a6a')
        tagb(ctx, 1600, 450, '8 മൂലകൾ', prog(lt_, 2.0, 0.3), '#ff8a7a', size=52)
        tagb(ctx, 1600, 580, 'വേണ്ട!', prog(lt_, 4.5, 0.3), '#ffffff', size=48)
        return
    nums = None
    if step == 2:
        order = sorted(EDGES, key=lambda c: (c[2], c[0] + c[1]), reverse=True)
        n = int(clamp((lt_ - 0.5)/4.0)*12)
        nums = {c: k + 1 for k, c in enumerate(order[:n])}
    cube_cake(ctx, 820, 560, 105, sep=sep, hl=EDGES if (step == 2 or lt_ > 1.0) else None, hl_col='#3fe08a', nums=nums)
    if step == 1: tagb(ctx, 1600, 450, 'ഓരോ അരികിലും 1', prog(lt_, 2.5, 0.3), '#7aff8a', size=50)
    if step == 2:
        tagb(ctx, 1600, 450, 'ചതുരക്കട്ട: 12 അരിക്', prog(lt_, 0.4, 0.3), '#ffffff', size=48)
        green_box(ctx, 1600, 900, 'ഉത്തരം – 12 കഷണം', prog(lt_, 5.0, 0.35), 52)

def a6_6(ctx, t, lt_, step):
    card(ctx, 'card_blue')
    titles = ['അവസാനം: രണ്ടിലും 100 മില്ലി', 'പോയ പാലിന്റെ സ്ഥലത്ത് വെള്ളം', 'പോയ പാൽ = വന്ന വെള്ളം', 'സ്പൂൺ 10 മില്ലി ആണെങ്കിൽ']
    ftext(ctx, titles[min(step, 3)], W/2, 130, 62, '#ffd23f')
    x = 100/11.0
    M_, Wt = MILK, WATER
    gx = (620, 1300)
    glass(ctx, gx[0], 900, 2.4, bars=[(1 - x/100, M_), (x/100, Wt)])
    glass(ctx, gx[1], 900, 2.4, bars=[(1 - x/100, Wt), (x/100, M_)])
    tagb(ctx, gx[0], 990, 'പാൽ ഗ്ലാസ്', 1.0, '#ffffff', size=44); tagb(ctx, gx[1], 990, 'വെള്ളം ഗ്ലാസ്', 1.0, '#7ab8ff', size=44)
    yh = 900 - 2.4*240
    if step == 0:
        for g in gx: tagb(ctx, g, yh - 50, '100 മില്ലി', prog(lt_, 1.0, 0.3), '#7aff8a', size=44)
        return
    # highlight the small top/bottom bands
    ya = yh + 2.4*240*0; hb = 2.4*240*x/100
    q = prog(lt_, 0.6, 0.3) if step == 1 else 1
    rrect(ctx, gx[0] - 175, yh - 6, 350, hb + 12, 10); ctx.set_source_rgba(1, 0.85, 0.2, q); ctx.set_line_width(7); ctx.stroke()
    tagb(ctx, gx[0] - 330, yh + hb/2, 'വെള്ളം', q, '#7ab8ff', size=40)
    if step >= 2:
        q2 = prog(lt_, 0.5, 0.3) if step == 2 else 1
        rrect(ctx, gx[1] - 140, 900 - hb - 6, 280, hb + 12, 10); ctx.set_source_rgba(1, 0.85, 0.2, q2); ctx.set_line_width(7); ctx.stroke()
        tagb(ctx, gx[1] + 300, 900 - hb/2, 'പാൽ', q2, '#ffffff', size=40)
        ftext(ctx, '=', W/2 - 20, 560, 160, '#7aff8a', alpha=prog(lt_, 2.5 if step == 2 else 0, 0.3))
    if step == 2: green_box(ctx, W/2, 300, 'ഉത്തരം – രണ്ടും തുല്യം', prog(lt_, 4.5, 0.35), 52)
    if step == 3:
        tagb(ctx, gx[0], 260, 'പാൽ 90.9 + വെള്ളം 9.1', prog(lt_, 1.5, 0.3), '#ffffff', size=40)
        tagb(ctx, gx[1], 260, 'വെള്ളം 90.9 + പാൽ 9.1', prog(lt_, 3.0, 0.3), '#7ab8ff', size=40)

def red(ctx):
    card(ctx, 'card_red'); ftext(ctx, 'എന്തുകൊണ്ട് പലരും തെറ്റിക്കുന്നു?', W/2, 160, 62, '#ff8a7a')

def wrong_lines(lines, xm=None):
    def d(c, lt_):
        red(c)
        for k, (s, col, at) in enumerate(lines):
            tagb(c, W/2, 340 + k*170, s, prog(lt_, at, 0.3), col, size=54)
        if xm: xmark(c, xm, 340, 46, prog(lt_, 1.2, 0.3))
    return d

WRONG = {
 'wrong1': wrong_lines([('"80 ÷ 30 – 7 പടി"', '#ffffff', 0.4), ('ബോട്ട് വെള്ളത്തിൽ പൊങ്ങും!', '#3fe08a', 3.5), ('ഏണിയും പൊങ്ങും – 10 പടി', '#3fe08a', 5.5)], 1250),
 'wrong2': wrong_lines([('"ശരാശരി – 4.5 ദിവസം"', '#ffffff', 0.4), ('ഒരുമിച്ച് = കൂടുതൽ വേഗം', '#3fe08a', 3.0), ('3 ദിവസത്തിലും കുറവ് – 2 ദിവസം', '#3fe08a', 5.0)], 1300),
 'wrong3': wrong_lines([('"4 ചെറിയ ത്രികോണം"', '#ffffff', 0.4), ('വലിയ ത്രികോണങ്ങളും എണ്ണണം', '#3fe08a', 3.0), ('10 + 10 = 20', '#3fe08a', 5.5)], 1250),
 'wrong4': wrong_lines([('1/2 + 1/3 + 1/9 = 17/18', '#ffffff', 0.4), ('മുഴുവൻ ആകുന്നില്ല!', '#ff8a7a', 3.5), ('അതാണ് ഒരു ആന ബാക്കി', '#3fe08a', 5.5)], None),
 'wrong5': wrong_lines([('"8 കഷണം"', '#ffffff', 0.4), ('8 മൂലകൾ = 3 വശത്ത് ഐസിംഗ്', '#ff8a7a', 2.8), ('8 + 12 + 6 + 1 = 27', '#3fe08a', 6.0)], 1200),
 'wrong6': wrong_lines([('"പാലിൽ വെള്ളം കുറവ്"', '#ffffff', 0.4), ('രണ്ടു ഗ്ലാസും 100 മില്ലി', '#3fe08a', 3.5), ('പോയത് = വന്നത്', '#3fe08a', 6.0)], 1300),
}

def q_overlay(ctx, lines, lt_):
    for k, (s, col) in enumerate(lines):
        tagb(ctx, W/2, 340 + k*110, s, prog(lt_, 0.3 + 0.35*k, 0.3), col, size=50)

def dimq(c): c.set_source_rgba(0, 0, 0, 0.58); c.paint()

# ------------------------------------------------------------------ shot table
def shot(name, b, t, lt_, dur):
    st = b.get('step', 0)
    fA = face_cam(ARJUN, *ST['A']); fM = face_cam(MEENU, *ST['M'])
    if name == 'title': return (lambda c: title_card(c, t, lt_)), None
    if name.startswith('st_') or name == 'tr_board':
        cams = {'st_wide': [(960, 540, 1.0), (960, 560, 1.15)], 'st_two': [(960, 640, 1.35)], 'st_arjun': [fA, (700, 640, 1.6)], 'st_meenu': [fM, (1230, 660, 1.6)],
                'st_board': [(980, 300, 2.0), (960, 540, 1.0)], 'tr_board': [(980, 300, 2.6), (980, 300, 2.2)]}[name]
        board = 'tri' if b['sec'] == 'r3' else None
        return (lambda c: studio_world(c, t, b, board, lt_)), cams
    if name in WRONG: return (lambda c: WRONG[name](c, lt_)), None
    # R1 houseboat
    if name.startswith('hb_') or name == 'q1':
        LX = HB['x'] + 330*HB['s']
        cams = {'hb_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'hb_pan': [(700, 700, 1.5), (1300, 640, 1.5)], 'hb_boat': [(1130, 620, 1.6), (1130, 640, 1.35)],
                'hb_ladder': [(LX, 700, 2.4), (LX, 720, 2.0)], 'hb_ladder2': [(LX, 720, 3.0), (LX, 700, 2.6)], 'hb_velu': [face_cam(BABU, 420, 1050, 0.62, z=2.5), (500, 760, 1.7)],
                'hb_water': [(LX - 100, 760, 1.8), (LX - 100, 700, 1.5)], 'hb_meenu': [face_cam(MEENU, 200, 1060, 0.58, z=2.6), (340, 800, 1.7)],
                'hb_two': [(700, 760, 1.25)], 'q1': [(960, 540, 1.0)]}[name]
        if name == 'q1':
            return (lambda c: (hb_world(c, t, b), dimq(c), q_overlay(c, [('10 പടികൾ വെള്ളത്തിനു മുകളിൽ  •  30 സെ.മീ അകലം', '#ffffff'), ('വെള്ളം മണിക്കൂറിൽ 20 സെ.മീ പൊങ്ങുന്നു', '#7ab8ff'), ('4 മണിക്കൂർ കഴിഞ്ഞ് എത്ര പടികൾ?', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        def d(c):
            rise = 40*sprog(lt_, 0.3, max(1.0, dur - 0.5)) if name == 'hb_water' else 0.0
            hl = clamp((lt_ - 0.5)/3.0) if name in ('hb_ladder', 'hb_ladder2') and b['spk'] == 'N' and 'പത്തു' in b['ml'] else 0.0
            hb_world(c, t, b, rise=rise, hl=hl)
            if name == 'hb_ladder2': measure(c, LX + 110, LX + 110.1, 700, '', 0.0); tagb(c, LX + 150, 640, '30 സെ.മീ', prog(lt_, 0.4, 0.3), '#ffd23f', size=22)
            if name == 'hb_water': tagb(c, LX - 100, 620, 'മണിക്കൂറിൽ 20 സെ.മീ', prog(lt_, 0.3, 0.3), '#7ab8ff', size=28)
            if name == 'hb_boat': tagb(c, 1130, 420, 'വേലുവിന്റെ ഹൗസ്ബോട്ട്', prog(lt_, 0.3, 0.3), '#ffd23f', size=30)
        return d, cams
    if name == 'a1': return (lambda c: a1_6(c, t, lt_, st)), None
    # R2 snake boat
    if name.startswith('sb_') or name == 'q2':
        cams = {'sb_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'sb_pan': [(500, 760, 1.6), (1400, 700, 1.6)], 'sb_boat': [(1500, 640, 1.9), (1200, 700, 1.4)],
                'sb_kuttan': [face_cam(KUTTAN, 1760, 1070, 0.6, z=2.5), (1650, 800, 1.7)], 'sb_paint': [(1500, 820, 2.0), (1350, 800, 1.6)],
                'sb_appu': [face_cam(APPU, 1080, 1075, 0.6, z=2.5), (1080, 800, 1.7)], 'sb_meenu': [face_cam(MEENU, 220, 1075, 0.58, z=2.6), (360, 800, 1.7)],
                'sb_two': [(1000, 760, 1.15)], 'q2': [(960, 540, 1.0)]}[name]
        if name == 'q2':
            return (lambda c: (sb_world(c, t, b), dimq(c), q_overlay(c, [('കുട്ടൻ ഒറ്റയ്ക്ക്: 6 ദിവസം', '#ffffff'), ('അപ്പു ഒറ്റയ്ക്ക്: 3 ദിവസം', '#ffb070'), ('ഒരുമിച്ച് എത്ര ദിവസം?', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        def d(c):
            sb_world(c, t, b, lt_)
            if name == 'sb_kuttan' or (name == 'sb_paint'): tagb(c, 1500, 560, 'കുട്ടൻ: 6 ദിവസം', prog(lt_, 0.3, 0.3), '#7ab8ff', size=36)
            if name == 'sb_appu': tagb(c, 1080, 560, 'അപ്പു: 3 ദിവസം', prog(lt_, 0.3, 0.3), '#ffb070', size=36)
            if name == 'sb_two' and b['spk'] == 'M': tagb(c, 520, 600, '(6 + 3) ÷ 2 = 4.5 ?', 1, '#ff8a7a', size=40)
            if name == 'sb_boat': tagb(c, 1200, 420, 'ചുണ്ടൻ വള്ളം', prog(lt_, 0.3, 0.3), '#ffd23f', size=36)
        return d, cams
    if name == 'a2': return (lambda c: a2_6(c, t, lt_, st)), None
    # R3 triangles
    if name in ('tr_draw', 'q3'):
        def d(c):
            card(c, 'card_green')
            tri_fig(c, clamp((lt_ - 0.3)/4.5) if name == 'tr_draw' else 1.0, chalk=True)
            if name == 'q3': dimq(c); q_overlay(c, [('മൂലയിൽ നിന്ന് 3 വര  •  നടുവിൽ 1 വിലങ്ങൻ വര', '#ffffff'), ('ആകെ എത്ര ത്രികോണങ്ങൾ?', '#ffd23f')], lt_)
        return d, ([(960, 540, 1.0), (960, 540, 1.06)] if name != 'q3' else None)
    if name == 'a3': return (lambda c: a3_6(c, t, lt_, st)), None
    # R4 elephants
    if name.startswith('el_') or name == 'q4':
        cams = {'el_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'el_pan': [(600, 760, 1.6), (1300, 760, 1.6)], 'el_herd': [(900, 700, 1.5), (960, 720, 1.25)],
                'el_thomas': [face_cam(THOMAS, 980, 1060, 0.62, z=2.4), (980, 780, 1.6)], 'el_will': [(960, 540, 1.0)],
                'el_sons': [(1480, 760, 1.7), (1480, 780, 1.45)], 'el_meenu': [face_cam(MEENU, 170, 1070, 0.56, z=2.6), (330, 800, 1.7)],
                'el_arjun': [(500, 780, 1.6), (520, 760, 1.4)], 'q4': [(960, 540, 1.0)]}[name]
        if name == 'q4':
            return (lambda c: (el_world(c, t, b), dimq(c), q_overlay(c, [('17 ആനകൾ', '#ffffff'), ('മൂത്തവന് 1/2  •  രണ്ടാമന് 1/3  •  ഇളയവന് 1/9', '#7ab8ff'), ('ആനയെ മുറിക്കാതെ എങ്ങനെ വീതിക്കും?', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        def d(c):
            el_world(c, t, b, lt_, arjun=(name == 'el_arjun'), angry=(name in ('el_sons', 'el_arjun') and b['spk'] == 'N'))
            if name == 'el_herd': tagb(c, 960, 560, '17 ആനകൾ', prog(lt_, 0.3, 0.3), '#ffd23f', size=40)
            if name == 'el_will': dimq(c); will_paper(c, W/2, 560, 1.4, prog(lt_, 0.1, 0.4))
            if name == 'el_sons' and b['spk'] == 'M': tagb(c, 1480, 560, '17 ÷ 2 = 8.5 ?', 1, '#ff8a7a', size=34)
        return d, cams
    if name == 'a4': return (lambda c: a4_6(c, t, lt_, st)), None
    # R5 cake
    if name.startswith('ck_') or name == 'q5':
        cams = {'ck_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'ck_pan': [(600, 640, 1.5), (1300, 640, 1.5)], 'ck_cake': [(960, 700, 2.2), (960, 720, 1.8)],
                'ck_ammini': [face_cam(AMMINI, 1560, 1072, 0.62, z=2.5), (1450, 760, 1.6)], 'ck_cut': [(960, 680, 2.0), (960, 700, 1.7)],
                'ck_meenu': [face_cam(MEENU, 330, 1072, 0.6, z=2.6), (450, 780, 1.7)], 'ck_two': [(960, 700, 1.2)], 'q5': [(960, 540, 1.0)]}[name]
        if name == 'q5':
            return (lambda c: (ck_world(c, t, b), dimq(c), q_overlay(c, [('6 വശത്തും ഐസിംഗ്  •  27 കഷണം', '#ffffff'), ('കൃത്യം 2 വശത്ത് മാത്രം ഐസിംഗ്:', '#7ab8ff'), ('എത്ര കഷണം?', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        def d(c):
            cut = 0.3*sprog(lt_, 0.5, 1.5) if name == 'ck_cut' else 0.0
            ck_world(c, t, b, lt_, cut=cut)
            if name == 'ck_cake' and b['spk'] == 'N' and not b.get('badge'): tagb(c, 960, 520, '6 വശത്തും ഐസിംഗ്', prog(lt_, 0.3, 0.3), '#ffd23f', size=30)
            if name == 'ck_cut': tagb(c, 960, 480, '3 × 3 × 3 = 27', prog(lt_, 0.8, 0.3), '#7aff8a', size=32)
        return d, cams
    if name == 'a5': return (lambda c: a5_6(c, t, lt_, st)), None
    # R6 tea stall
    if name.startswith('tc_') or name == 'q6':
        cams = {'tc_wide': [(960, 540, 1.0), (960, 560, 1.12)], 'tc_pan': [(600, 640, 1.5), (1400, 640, 1.5)], 'tc_glasses': [(1130, 760, 2.4), (1130, 760, 2.0)],
                'tc_raju': [face_cam(RAJU, 1500, 1030, 0.64, z=2.4), (1400, 700, 1.6)], 'tc_spoon1': [(1130, 740, 2.3)], 'tc_spoon2': [(1130, 740, 2.3)],
                'tc_meenu': [face_cam(MEENU, 460, 1072, 0.62, z=2.5), (560, 780, 1.7)], 'tc_two': [(900, 760, 1.2)], 'q6': [(960, 540, 1.0)]}[name]
        if name == 'q6':
            return (lambda c: (tc_world(c, t, b, 0, 'pour2'), dimq(c), q_overlay(c, [('1 സ്പൂൺ പാൽ – വെള്ളത്തിലേക്ക്', '#ffffff'), ('1 സ്പൂൺ മിശ്രിതം – തിരിച്ച് പാലിലേക്ക്', '#7ab8ff'), ('വെള്ളത്തിലെ പാൽ? പാലിലെ വെള്ളം? ഏതാണ് കൂടുതൽ?', '#ffd23f')], lt_))), [(960, 540, 1.0)]
        def d(c):
            mode = {'tc_spoon1': 'pour1', 'tc_spoon2': 'pour2'}.get(name, 'pour2' if b['spk'] == 'M' else 'still')
            tc_world(c, t, b, lt_, mode)
            if name == 'tc_glasses' and not b.get('badge'):
                tagb(c, 1020, 600, '100 മില്ലി', prog(lt_, 0.3, 0.3), '#ffffff', size=26); tagb(c, 1240, 600, '100 മില്ലി', prog(lt_, 1.2, 0.3), '#7ab8ff', size=26)
        return d, cams
    if name == 'a6': return (lambda c: a6_6(c, t, lt_, st)), None
    if name == 'score': return (lambda c: score_card(c, t, lt_)), None
    if name == 'sub': return (lambda c: sub_card(c, t, lt_)), None
    raise KeyError(name)
