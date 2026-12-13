"""9:16 TRY IT Short for Kandupidi (13 Dec 2026, run A): HOW MANY BLACK DOTS? (Hermann grid + scintillating grid).
STEP 1: Hermann grid (black squares, white streets): grey ghost spots at the crossings, gone where you look straight.
STEP 2: scintillating grid (Lingelbach 1994: grey bars, WHITE discs on black): count the black dots for 10 s -> answer 0.
Both pictures are drawn perfectly still (no zoom/flash) so the illusion the viewer sees is real.
Why: lateral inhibition (a crossing has light on 4 sides -> more inhibition -> looks darker); the centre of vision
(fovea) has tiny receptive fields so the spot vanishes where you look.   python3 grid_short.py stills | render"""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/tryit'); sys.path.insert(0, '/home/claude/pz')
import mlpatch
import wd
import tryit_short as T
import mae_short as M
import afterimage_short as AI
from pz import clamp, prog, sprog, back, hexc, rrect, lerp, smooth

W, H = 1080, 1920
NAME = 'KP_How_Many_Black_Dots_Mini'
OUT = T.OUT
T.CD_LEN = 10.0
CD = 10.0
IX, IY, IS = AI.IX, AI.IY, AI.IS
otext, tag, cap2, comment_box, dark = M.otext, M.tag, M.cap2, M.comment_box, M.dark
badge, check, sparkles = T.badge, T.check, T.sparkles

# ------------------------------------------------------------------ the two grids (vector, cached as surfaces)
HN, HM, HG = 6, 40, 26                     # Hermann: 6x6 black squares, margin, street width
HSQ = (IS - 2*HM - (HN - 1)*HG)/HN
def h_cross(i, j):                          # centre of crossing i,j (0..HN-2)
    x = IX + HM + (i + 1)*HSQ + i*HG + HG/2; y = IY + HM + (j + 1)*HSQ + j*HG + HG/2
    return x, y
SN = 8; SP = IS/SN; SBW = 15; SR = 12.5    # scintillating: 8x8 lines, bar width, disc radius
def s_pt(i, j): return IX + SP/2 + i*SP, IY + SP/2 + j*SP

def draw_hermann(c, ox=0, oy=0):
    c.rectangle(ox, oy, IS, IS); c.set_source_rgb(1, 1, 1); c.fill()
    c.set_source_rgb(0, 0, 0)
    for i in range(HN):
        for j in range(HN):
            c.rectangle(ox + HM + i*(HSQ + HG), oy + HM + j*(HSQ + HG), HSQ, HSQ)
    c.fill()

def draw_scint(c, ox=0, oy=0):
    c.rectangle(ox, oy, IS, IS); c.set_source_rgb(0, 0, 0); c.fill()
    c.set_source_rgb(0.50, 0.50, 0.50)
    for k in range(SN):
        p = SP/2 + k*SP
        c.rectangle(ox, oy + p - SBW/2, IS, SBW); c.rectangle(ox + p - SBW/2, oy, SBW, IS)
    c.fill()
    c.set_source_rgb(1, 1, 1)
    for i in range(SN):
        for j in range(SN):
            c.arc(ox + SP/2 + i*SP, oy + SP/2 + j*SP, SR, 0, 2*math.pi); c.fill()

_surf = {}
def gsurf(kind):
    if kind not in _surf:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, IS, IS); c = cairo.Context(s)
        (draw_hermann if kind == 'h' else draw_scint)(c); _surf[kind] = s
    return _surf[kind]

def pic(ctx, kind, x=IX, y=IY, s=1.0, alpha=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -12, -12, IS + 24, IS + 24, 30); ctx.set_source_rgba(0.95, 0.95, 1, 0.9*alpha); ctx.fill()
    ctx.rectangle(0, 0, IS, IS); ctx.clip()
    ctx.set_source_surface(gsurf(kind), 0, 0); ctx.paint_with_alpha(alpha)
    ctx.restore()

def tri(ctx, x, y, ang, col='#ffd23f', a=1.0, sz=26):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.move_to(sz, 0); ctx.line_to(-sz*0.8, -sz*0.8); ctx.line_to(-sz*0.8, sz*0.8); ctx.close_path()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill(); ctx.restore()

def magnifier(ctx, kind, cx, cy, sx, sy, zoom, r, p, t):
    """round lens at (cx,cy) showing the picture around picture-point (sx,sy) magnified"""
    if p <= 0.02: return
    rr = r*back(p)
    ctx.save(); ctx.arc(cx, cy, rr, 0, 2*math.pi); ctx.clip()
    ctx.translate(cx, cy); ctx.scale(zoom, zoom); ctx.translate(-(sx - IX), -(sy - IY))
    ctx.set_source_surface(gsurf(kind), 0, 0); ctx.paint(); ctx.restore()
    ctx.arc(cx, cy, rr, 0, 2*math.pi); ctx.set_line_width(16); ctx.set_source_rgba(*hexc('#3a2a1a', p)); ctx.stroke()
    ctx.arc(cx, cy, rr + 8, 0, 2*math.pi); ctx.set_line_width(4); ctx.set_source_rgba(*hexc('#ffd23f', p)); ctx.stroke()
    a = math.radians(45); hx, hy = cx + math.cos(a)*(rr + 10), cy + math.sin(a)*(rr + 10)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(34); ctx.set_source_rgba(*hexc('#5a3a20', p))
    ctx.move_to(hx, hy); ctx.line_to(hx + math.cos(a)*130*p, hy + math.sin(a)*130*p); ctx.stroke()

# ------------------------------------------------------------------ science scenes
def field(ctx, x, y, r, t, lab_col='#ffd23f'):
    """receptive field: centre + dashed surround ring"""
    ctx.arc(x, y, r*0.32, 0, 2*math.pi); ctx.set_source_rgba(1, 0.82, 0.2, 0.35 + 0.15*math.sin(t*5)); ctx.fill()
    ctx.set_dash([14, 10], (t*30) % 24); ctx.set_line_width(7); ctx.set_source_rgba(*hexc(lab_col))
    ctx.arc(x, y, r, 0, 2*math.pi); ctx.stroke(); ctx.set_dash([])

def piece(ctx, x, y, s):
    """2x2 Hermann squares around one crossing (crossing at x,y)"""
    q = HSQ*s; g = HG*s
    ctx.rectangle(x - g/2 - q - 20*s, y - g/2 - q - 20*s, 2*q + g + 40*s, 2*q + g + 40*s); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.set_source_rgb(0, 0, 0)
    for dx in (-1, 1):
        for dy in (-1, 1):
            ctx.rectangle(x + (g/2 if dx > 0 else -g/2 - q), y + (g/2 if dy > 0 else -g/2 - q), q, q)
    ctx.fill()

def lateral_scene(ctx, t, t0):
    dark(ctx)
    sparkles(ctx, t, n=8, ymin=420, ymax=1450, col=(0.6, 0.7, 1))
    s = 1.25; g = HG*s; q = HSQ*s
    xA, xB, y = 300, 780, 830
    pA = back(prog(t, t0 + 0.2, 0.4)); pB = back(prog(t, t0 + 1.2, 0.4))
    if pA > 0.02:
        ctx.save(); ctx.translate(xA, y); ctx.scale(pA, pA); piece(ctx, 0, 0, s); field(ctx, 0, 0, 62, t); ctx.restore()
        tag(ctx, xA, 1110, '4 വശം വെള്ള', pA, col='#ffffff', bg='#c0392b', size=40)
    if pB > 0.02:
        ctx.save(); ctx.translate(xB, y); ctx.scale(pB, pB); piece(ctx, 0, 0, s)
        field(ctx, 0, -g/2 - q/2, 62, t, '#7fd67f'); ctx.restore()
        tag(ctx, xB, 1110, '2 വശം മാത്രം', pB, col='#ffffff', bg='#2fa86a', size=40)
    tag(ctx, 540, 1300, 'ചുറ്റും കൂടുതൽ വെളിച്ചം = ഇരുണ്ട് തോന്നും', prog(t, t0 + 2.6, 0.3), col='#ffd23f', bg='#1b1440', size=40)

def cells_scene(ctx, t, t0):
    dark(ctx)
    T.brain(ctx, 540, 520 + 8*math.sin(t*3), 0.6, t)
    cols = ('#ff8fb0', '#7fd67f', '#7fb0ff', '#ffd23f', '#c48fff')
    for k in range(5):
        x = 220 + k*160; p = back(prog(t, t0 + 0.2 + 0.12*k, 0.35))
        if p > 0.02:
            AI.cell(ctx, x, 900, cols[k], t + k, tired=0.0, s=0.7*p)
    # "pushing" arrows between neighbours
    pa = prog(t, t0 + 1.0, 0.4)
    for k in range(4):
        x = 300 + k*160 + 10*math.sin(t*6 + k)
        ctx.set_source_rgba(*hexc('#ffffff', pa)); ctx.set_line_width(7)
        ctx.move_to(x - 26, 900); ctx.line_to(x + 26, 900); ctx.stroke()
        tri(ctx, x + 30, 900, 0, '#ffffff', pa, 14); tri(ctx, x - 30, 900, math.pi, '#ffffff', pa, 14)
    tag(ctx, 540, 1120, 'അടുത്ത കോശങ്ങൾ തമ്മിൽ മത്സരം', prog(t, t0 + 0.6, 0.3), col='#ffd23f', size=42)

def fovea_scene(ctx, t, t0):
    dark(ctx)
    AI.eye(ctx, 540, 560, 0.75, t, tired=0.0)
    s = 0.5; x0 = 540 - IS*s/2; y0 = 760
    pic(ctx, 'h', x0, y0, s)
    # illustration only (small diagram): faint grey ghosts on the side crossings, none where the eye looks
    p = prog(t, t0 + 0.6, 0.5)
    ci, cj = 2, 2
    for i in range(HN - 1):
        for j in range(HN - 1):
            cx, cy = h_cross(i, j); cx = x0 + (cx - IX)*s; cy = y0 + (cy - IY)*s
            if (i, j) == (ci, cj):
                ctx.arc(cx, cy, 30, 0, 2*math.pi); ctx.set_line_width(5); ctx.set_source_rgba(*hexc('#ffd23f', p)); ctx.stroke()
            else:
                ctx.arc(cx, cy, 7, 0, 2*math.pi); ctx.set_source_rgba(0.45, 0.45, 0.45, 0.55*p); ctx.fill()
    tag(ctx, 540, 1290, 'നേരെ നോക്കുന്നിടം: കൃത്യമായ കാഴ്ച', prog(t, t0 + 1.2, 0.3), col='#ffffff', bg='#2a2a6a', size=38)

def name_scene(ctx, t, t0):
    ctx.set_source_rgba(*hexc('#12103a')); ctx.paint()
    ctx.save(); ctx.translate(540, 900); ctx.rotate(t*0.2)
    for k in range(16):
        ctx.move_to(0, 0); ctx.arc(0, 0, 1600, k*2*math.pi/16, (k + 0.5)*2*math.pi/16); ctx.close_path(); ctx.set_source_rgba(0.35, 0.3, 0.9, 0.18); ctx.fill()
    ctx.restore()
    p0 = back(prog(t, t0, 0.4))
    if p0 > 0.02: pic(ctx, 's', 540 - IS*0.3*p0/2, 470, 0.3*p0)
    p = back(prog(t, t0 + 0.5, 0.4))
    if p > 0.05:
        ctx.save(); ctx.translate(540, 900); ctx.scale(p, p)
        otext(ctx, 'ഹെർമൻ', 0, 0, 140, '#ffd23f', lw=18)
        otext(ctx, 'ഗ്രിഡ്', 0, 160, 120, '#ffffff', lw=18)
        ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(36)
        s = "Hermann Grid (1870) · Scintillating Grid (1994)"; xb, yb, w_, h_, xa, ya = ctx.text_extents(s)
        ctx.move_to(-w_/2 - xb, 250); ctx.set_source_rgba(0.8, 0.8, 1, 0.85); ctx.show_text(s)
        ctx.restore()
    tag(ctx, 540, 1330, 'തലച്ചോറിന്റെ ഒരു മായക്കാഴ്ച', prog(t, t0 + 1.4, 0.3), col='#ffffff', bg='#2a2a6a', size=40)
    sparkles(ctx, t, n=16, ymin=450, ymax=1350)

# ------------------------------------------------------------------ beats
COL_O, COL_G, COL_B, COL_R, COL_Y = T.COL_O, T.COL_G, T.COL_B, T.COL_R, T.COL_Y
BEATS = [
 dict(id='h1', sc='hook', ml='ഈ ചിത്രത്തിൽ, എത്ര കറുത്ത പുള്ളികൾ ഉണ്ട്? നൂറിൽ തൊണ്ണൂറ്റി ഒൻപത് പേരും തെറ്റിക്കും!', l1='എത്ര *കറുത്ത* പുള്ളികൾ?', l2='99% പേരും തെറ്റിക്കും!', col=COL_O),
 dict(id='s1', sc='herm', ml='സ്റ്റെപ്പ് ഒന്ന്. കറുത്ത കട്ടകൾക്കിടയിലെ, വെള്ള വരകൾ നോക്കൂ.', l1='കറുത്ത കട്ടകൾക്കിടയിലെ', l2='വെള്ള വരകൾ നോക്കൂ', col=COL_R, badge='സ്റ്റെപ്പ് 1'),
 dict(id='s1b', sc='herm', ml='വരകൾ കൂടുന്നിടത്ത്, ചാരനിറത്തിലുള്ള മങ്ങിയ പുള്ളികൾ കാണുന്നുണ്ടോ?', l1='വരകൾ കൂടുന്നിടത്ത്', l2='*ചാര* പുള്ളികൾ കാണുന്നുണ്ടോ?', col=COL_Y),
 dict(id='s1c', sc='herm', ml='ഇനി, മഞ്ഞ അടയാളമുള്ള മൂലയിൽ നേരെ നോക്കൂ. അവിടെ പുള്ളി ഇല്ല!', l1='ഒരു മൂലയിൽ നേരെ നോക്കൂ', l2='അവിടത്തെ പുള്ളി *മാഞ്ഞു!*', col=COL_B),
 dict(id='s1d', sc='hzoom', ml='സത്യത്തിൽ, ചിത്രത്തിൽ ചാരനിറമേ ഇല്ല!', l1='ചിത്രത്തിൽ ചാരനിറം', l2='*ഇല്ലേയില്ല!*', col=COL_O),
 dict(id='s2', sc='scshow', ml='സ്റ്റെപ്പ് രണ്ട്. കറുത്ത പുള്ളികൾ എണ്ണൂ!', l1='കറുത്ത പുള്ളികൾ എണ്ണൂ', l2='10 സെക്കൻഡ്!', col=COL_G, cd=True, badge='സ്റ്റെപ്പ് 2'),
 dict(id='c1', sc='count', at=0.2, ml='ഓരോ കറുത്ത പുള്ളിയും, എണ്ണിക്കോളൂ.', l1='ഓരോന്നും', l2='എണ്ണിക്കോളൂ!', col=COL_Y),
 dict(id='c2', sc='count', at=3.6, ml='പുള്ളികൾ, മിന്നി മാറുന്നുണ്ടോ?', l1='പുള്ളികൾ', l2='*മിന്നി* മാറുന്നുണ്ടോ?', col=COL_B),
 dict(id='c3', sc='count', at=7.2, ml='മൂന്ന്, രണ്ട്, ഒന്ന്!', l1='സമയം തീരുന്നു', l2='3, 2, 1!', col=COL_R),
 dict(id='r1', sc='ans', at=10.0, ml='എത്ര കിട്ടി? പത്ത്? ഇരുപത്? ശരിയുത്തരം, പൂജ്യം!', l1='എത്ര കിട്ടി?', l2='ശരിയുത്തരം: *0*!', col=COL_G),
 dict(id='r2', sc='szoom', ml='നോക്കൂ, എല്ലാ പുള്ളികളും വെള്ളയാണ്!', l1='എല്ലാ പുള്ളികളും', l2='*വെള്ള* ആണ്!', col=COL_Y),
 dict(id='n2', sc='lateral', ml='വരകൾ കൂടുന്നിടത്ത്, നാലു വശത്തും വെളിച്ചം. കണ്ണിലെ കോശങ്ങൾ, അവിടം ഇരുണ്ടതായി കാണിക്കും.', l1='ചുറ്റും കൂടുതൽ വെളിച്ചം', l2='അവിടം *ഇരുണ്ട്* തോന്നും', col=COL_B),
 dict(id='n3', sc='fovea', ml='നേരെ നോക്കുന്നിടത്ത് കാഴ്ച കൃത്യമാണ്, അവിടെ പുള്ളി കാണില്ല.', l1='നേരെ നോക്കുന്നിടത്ത്', l2='പുള്ളി *കാണില്ല*', col=COL_G),
 dict(id='n4', sc='name', ml='ഇതിന്റെ പേരാണ്, ഹെർമൻ ഗ്രിഡ് മായക്കാഴ്ച.', l1='ഇതിന്റെ പേര്', l2='ഹെർമൻ ഗ്രിഡ്', col=COL_Y),
 dict(id='e1', sc='end1', ml='നിങ്ങൾ എത്ര കറുത്ത പുള്ളികൾ എണ്ണി? കമന്റിൽ പറയൂ!', l1='എത്ര എണ്ണി?', l2='കമന്റിൽ പറയൂ!', col=COL_G),
 dict(id='e3', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', l1='കൂടുതൽ രഹസ്യങ്ങൾക്ക്', l2='ഫോളോ ചെയ്യൂ!', col=COL_Y, post=0.8),
]
STILL = ('herm', 'scshow', 'count', 'ans')

def draw_factory(tl):
    cd0 = tl.cd0
    def draw(ctx, t):
        i = 0
        for j, b in enumerate(tl.beats):
            if t >= b['t0'] - 0.12: i = j
        b = tl.beats[i]; t0, t1 = b['t0'], b['t1']; sc = b['sc']
        still = sc in STILL
        z = 1.0 if still else 1.0 + 0.07*(1 - sprog(t, t0 - 0.12, 0.35)) + 0.025*prog(t, t0, max(1, t1 - t0 + 0.5))
        ctx.save(); ctx.translate(W/2, H*0.45); ctx.scale(z, z); ctx.translate(-W/2, -H*0.45)
        if sc in ('hook', 'hook2'):
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.35)
            T.kid(ctx, 270, T.FEET, 0.85, t, aR=0.9 if sc == 'hook' else 0.3, mood='wow' if sc == 'hook' else 'smile')
            p = back(prog(t, t0 + 0.15, 0.4)) if sc == 'hook' else 1.0
            if p > 0.02: pic(ctx, 's' if sc == 'hook' else 'h', 520, 520, 0.5*p)
            otext(ctx, '?', 800, 1110 + 12*math.sin(t*4), 170, '#ffd23f', alpha=prog(t, t0 + 0.6, 0.2) if sc == 'hook' else 1.0)
            if sc == 'hook': tag(ctx, 745, 1260, '99% തെറ്റിക്കും', prog(t, t0 + 0.9, 0.3), col='#ffffff', bg='#e2362c', size=44)
            else: badge(ctx, 745, 1260, 'കൂടെ ചെയ്യൂ', prog(t, t0 + 0.3, 0.3), col='#2fa86a')
            sparkles(ctx, t, ymin=480, ymax=1250)
        elif sc == 'herm':
            dark(ctx); pic(ctx, 'h')
            if b['id'] == 's1': badge(ctx, 540, 1430, b['badge'], prog(t, t0 + 0.2, 0.35), col='#e2362c')
            if b['id'] == 's1b': tag(ctx, 540, 1430, 'ചാര പുള്ളികൾ?', prog(t, t0 + 0.6, 0.3), col='#ffd23f', size=46)
            if b['id'] == 's1c':
                # markers OUTSIDE the picture: column (top) and row (left) of crossing (2,2)
                p = prog(t, t0 + 0.4, 0.3); cx, cy = h_cross(2, 2); bob = 6*math.sin(t*6)
                tri(ctx, cx, IY - 36 + bob, math.pi/2, '#ffd23f', p); tri(ctx, cx, IY + IS + 36 - bob, -math.pi/2, '#ffd23f', p)
                tri(ctx, IX - 30 + bob, cy, 0, '#ffd23f', p, 22); tri(ctx, IX + IS + 30 - bob, cy, math.pi, '#ffd23f', p, 22)
                tag(ctx, 540, 1430, 'മഞ്ഞ അടയാളം കൂടുന്നിടം', p, col='#ffd23f', size=42)
        elif sc == 'hzoom':
            dark(ctx); pic(ctx, 'h')
            cx, cy = h_cross(1, 1)
            magnifier(ctx, 'h', 600, 900, cx, cy, 4.0, 230, prog(t, t0 + 0.3, 0.45), t)
            tag(ctx, 540, 1430, '100% വെള്ള', prog(t, t0 + 1.2, 0.3), col='#ffffff', bg='#2fa86a', size=48)
        elif sc in ('scshow', 'count', 'ans'):
            dark(ctx); pic(ctx, 's')
            if sc == 'scshow':
                a = back(prog(t, t0 + 0.2, 0.4))
                if a > 0.12: T.countdown(ctx, 540, 1422, 64*a, t, t, label=None)
                badge(ctx, 860, 1430, b['badge'], prog(t, t0 + 0.2, 0.35), col='#e2362c')
            elif sc == 'count':
                T.countdown(ctx, 540, 1422, 64, t, cd0)
            else:
                p = back(prog(t, t0 + 2.2, 0.4))
                if p > 0.05:
                    ctx.save(); ctx.translate(540, 1420); ctx.scale(p, p)
                    rrect(ctx, -170, -70, 340, 140, 40); ctx.set_source_rgba(*hexc('#2fa86a')); ctx.fill()
                    otext(ctx, '0', 0, 40, 120, '#ffffff', lw=12); ctx.restore()
        elif sc == 'szoom':
            dark(ctx); pic(ctx, 's')
            sx, sy = s_pt(3, 3)
            magnifier(ctx, 's', 560, 880, sx, sy, 4.0, 240, prog(t, t0 + 0.3, 0.45), t)
            tag(ctx, 540, 1430, 'കറുപ്പ് ഇല്ല, എല്ലാം വെള്ള', prog(t, t0 + 1.2, 0.3), col='#ffffff', bg='#2fa86a', size=44)
        elif sc == 'cells': cells_scene(ctx, t, t0)
        elif sc == 'lateral': lateral_scene(ctx, t, t0)
        elif sc == 'fovea': fovea_scene(ctx, t, t0)
        elif sc == 'name': name_scene(ctx, t, t0)
        elif sc in ('end1', 'share'):
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.3)
            T.kid(ctx, 540, T.FEET, 1.0, t, aR=0.9 + 0.1*math.sin(t*3), mood='smile' if sc == 'end1' else 'wow')
            if sc == 'end1': comment_box(ctx, 1230, ['0', '0 പുള്ളി', '0 പുള്ളി!'], t, t0)
            else:
                for k, x in enumerate((200, 880)): otext(ctx, 'ഹ ഹ', x, 640 + 10*math.sin(t*6 + k), 80, '#ffd23f', alpha=prog(t, t0 + 0.3 + 0.2*k, 0.2))
                tag(ctx, 540, 500, 'കൂട്ടുകാരന് അയക്കൂ', prog(t, t0 + 0.2, 0.3), col='#ffffff', bg='#ff7a2a', size=50)
        elif sc == 'follow':
            ctx.set_source(T.grad(0, H, '#1a1440', '#3a1a5a')); ctx.paint()
            sparkles(ctx, t, n=18, ymin=420, ymax=1400, col=(0.9, 0.8, 1))
            T.brain(ctx, 540, 640 + 10*math.sin(t*3), 0.8, t)
            T.follow_btn(ctx, 540, 960, t, following=(t - t0) > 2.4)
            T.hand_tap(ctx, 540, 960, t, t0 + 1.8)
            otext(ctx, 'ദിവസവും പുതിയ ട്രിക്കുകൾ', 540, 1190, 60, '#ffd23f', alpha=prog(t, t0 + 0.5, 0.3))
        ctx.restore()
        fl = 1 - prog(t, t0 - 0.12, 0.12)
        if 0 < fl < 1 and i and not still: ctx.set_source_rgba(1, 1, 1, 0.22*fl); ctx.paint()
        g = cairo.LinearGradient(0, 0, 0, 420); g.add_color_stop_rgba(0, 0, 0, 0, 0.45); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.set_source(g); ctx.rectangle(0, 0, W, 420); ctx.fill()
        cap2(ctx, b['l1'], b['l2'], b['col'], t, t0, t1)
    return draw

def sfx_list(tl):
    sfx = []; cd0 = tl.cd0
    for i, b in enumerate(tl.beats):
        if i and b['sc'] not in STILL: sfx.append((b['t0'] - 0.12, 'whoosh', 0.5))
        if b['id'] == 'h1': sfx.append((b['t0'] + 0.3, 'pop', 0.7))
        if b.get('badge'): sfx.append((b['t0'] + 0.2, 'pop', 0.7))
        if b['sc'] in ('cells', 'lateral', 'name', 'fovea', 'hzoom', 'szoom'): sfx.append((b['t0'] + 0.5, 'pop', 0.5))
        if b['id'] == 'r1': sfx.append((b['t0'] + 2.2, 'right', 0.6))
        if b['sc'] == 'end1':
            for k in range(6): sfx.append((b['t0'] + 0.35 + k*0.25, 'tick', 0.25))
        if b['sc'] == 'follow': sfx.append((b['t0'] + 2.4, 'pop', 0.6))
    for k in range(int(CD)):
        sfx.append((cd0 + k, 'tick', 0.2 if k < 7 else 0.4))
    return sfx

if __name__ == '__main__':
    tl = T.TL(BEATS, gap=0.2)
    total = tl.end + 0.4
    draw = draw_factory(tl)
    print('TOTAL', round(total, 1), 'cd0', round(tl.cd0, 1))
    for b in tl.beats: print(b['id'], round(b['t0'], 1), round(b['t1'], 1), round(b['t0'] - tl.cd0, 1) if tl.cd0 else '')
    if 'stills' in sys.argv:
        k = 0
        for b in tl.beats:
            for tt in (b['t0'] + 0.9, b['t1'] - 0.05):
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); draw(ctx, tt)
                surf.write_to_png(f'{OUT}/g{k:02d}.png'); k += 1
    elif 'render' in sys.argv:
        aud = f'{OUT}/{NAME}.wav'; T.build_mix(aud, tl, sfx_list(tl), total)
        wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
