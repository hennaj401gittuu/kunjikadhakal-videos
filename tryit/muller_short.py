"""9:16 TRY IT Short for Kandupidi (31 Dec 2026, run C): WHICH LINE IS LONGER? (Mueller-Lyer illusion, 1889).
Two shafts of EXACTLY the same length: line 1 with arrowheads (<-->), line 2 with tails (>--<). Most people say line 2.
Reveal: dashed guides + fins fade -> equal. TRY IT: put two fingers over the ends -> both look the same; lift them -> illusion back.
One explanation (Gregory, debated): arrowheads = outside corner of a building (near), tails = inside corner of a room (far);
the brain scales up what it reads as farther.  Structure = grid_short.py (mlpatch, mae_short cap2/tag/comment box).
python3 muller_short.py stills | render"""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/tryit'); sys.path.insert(0, '/home/claude/pz')
import mlpatch
import wd
import tryit_short as T
import mae_short as M
from pz import clamp, prog, sprog, back, hexc, rrect, lerp, smooth

W, H = 1080, 1920
NAME = 'KP_Which_Line_Is_Longer_Mini'
OUT = T.OUT
T.CD_LEN = 5.0
CD = 5.0
otext, tag, cap2, comment_box, dark = M.otext, M.tag, M.cap2, M.comment_box, M.dark
_tw = M.text_w
M.text_w = lambda ctx, s, size, *a, **k: _tw(ctx, s.replace('*', ''), size, *a, **k)   # highlight marks take no width
badge, check, sparkles = T.badge, T.check, T.sparkles

# ------------------------------------------------------------------ the figure (both shafts exactly 600 px)
CX0, HALF = 540, 300
Y1, Y2 = 720, 1060
FIN, FANG = 95, math.radians(36)
CARD = (60, 520, 960, 720)            # x, y, w, h  (white test card)
assert (CX0 + HALF) - (CX0 - HALF) == 600

def shaft(ctx, y, kind, fin_a=1.0, col=(0.1, 0.1, 0.12), lw=16):
    xa, xb = CX0 - HALF, CX0 + HALF
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_width(lw)
    ctx.set_source_rgb(*col); ctx.move_to(xa, y); ctx.line_to(xb, y); ctx.stroke()
    if fin_a <= 0.01: return
    ctx.set_source_rgba(col[0], col[1], col[2], fin_a)
    dx, dy = FIN*math.cos(FANG), FIN*math.sin(FANG)
    for x, sgn in ((xa, 1), (xb, -1)):
        d = sgn if kind == 'head' else -sgn          # head: fins go back over the shaft; tail: fins go outward
        for s in (-1, 1):
            ctx.move_to(x, y); ctx.line_to(x + d*dx, y + s*dy); ctx.stroke()

def card(ctx, fin_a=1.0, labels=True):
    x, y, w, h = CARD
    rrect(ctx, x + 6, y + 12, w, h, 34); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    rrect(ctx, x, y, w, h, 34); ctx.set_source_rgb(0.98, 0.97, 0.93); ctx.fill()
    shaft(ctx, Y1, 'head', fin_a); shaft(ctx, Y2, 'tail', fin_a)
    if labels:
        for yy, n, c in ((Y1, '1', '#e2362c'), (Y2, '2', '#2a6fdb')):
            ctx.arc(120, yy - 120, 38, 0, 2*math.pi); ctx.set_source_rgba(*hexc(c)); ctx.fill()
            otext(ctx, n, 120, yy - 104, 50, '#ffffff', lw=6)

def guides(ctx, p, t):
    if p <= 0.01: return
    ctx.set_dash([22, 14], -(t*40) % 36); ctx.set_line_width(6); ctx.set_source_rgba(*hexc('#e2362c', p))
    for x in (CX0 - HALF, CX0 + HALF):
        ctx.move_to(x, Y1 - 90); ctx.line_to(x, lerp(Y1 - 90, Y2 + 90, p)); ctx.stroke()
    ctx.set_dash([])

def finger(ctx, x, ytip, p, t):
    """big POV fingertip coming up from below, covering the ends of both lines"""
    if p <= 0.01: return
    w = 190; y = lerp(1500, ytip, sprog(p, 0, 1))
    ctx.save()
    g = cairo.LinearGradient(x - w/2, 0, x + w/2, 0)
    g.add_color_stop_rgba(0, *hexc('#b9785a')); g.add_color_stop_rgba(0.45, *hexc('#e7a888')); g.add_color_stop_rgba(1, *hexc('#a8654a'))
    ctx.move_to(x - w/2, 1700); ctx.line_to(x - w/2, y + w/2); ctx.arc(x, y + w/2, w/2, math.pi, 2*math.pi); ctx.line_to(x + w/2, 1700); ctx.close_path()
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(0.35, 0.18, 0.1, 0.6); ctx.set_line_width(5); ctx.stroke()
    rrect(ctx, x - 52, y + 28, 104, 120, 46); ctx.set_source_rgba(1, 0.86, 0.82, 0.75); ctx.fill()     # nail
    for k in range(3):
        yy = y + 330 + k*26
        ctx.move_to(x - 60, yy); ctx.curve_to(x - 20, yy + 10, x + 20, yy + 10, x + 60, yy)
        ctx.set_source_rgba(0.45, 0.25, 0.15, 0.45); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

# ------------------------------------------------------------------ corner scenes (science)
def corner(ctx, x0, yt, yb, kind, p, glow=0.0, t=0.0):
    """kind 'out': outside corner of a building (near, arrowhead); 'in': inside corner of a room (far, tails)"""
    if p <= 0.02: return
    ctx.save(); ctx.translate(x0, (yt + yb)/2); ctx.scale(p, p); ctx.translate(-x0, -(yt + yb)/2)
    L, d = 190, 70
    if kind == 'out':
        sky = cairo.LinearGradient(0, yt - 120, 0, yb + 80); sky.add_color_stop_rgba(0, *hexc('#8fd0ff')); sky.add_color_stop_rgba(1, *hexc('#d8f1ff'))
        rrect(ctx, x0 - 220, yt - 120, 440, yb - yt + 220, 26); ctx.set_source(sky); ctx.fill()
        ctx.rectangle(x0 - 220, yb + 30, 440, 70); ctx.set_source_rgba(*hexc('#6cbf5a')); ctx.fill()
        for s, c in ((-1, '#e9b97a'), (1, '#c98d52')):
            ctx.move_to(x0, yt); ctx.line_to(x0 + s*L, yt + d); ctx.line_to(x0 + s*L, yb - d); ctx.line_to(x0, yb); ctx.close_path()
            ctx.set_source_rgba(*hexc(c)); ctx.fill()
            for k in range(2):                       # windows
                wx = x0 + s*(55 + k*75); wy = (yt + yb)/2 - 40
                ctx.save(); ctx.translate(wx, wy); ctx.transform(cairo.Matrix(1, s*d/L*0.0, 0, 1, 0, 0))
                ctx.rectangle(-22, -30, 44, 70); ctx.set_source_rgba(*hexc('#5a7fa8')); ctx.fill(); ctx.restore()
        ctx.move_to(x0 - L - 20, yt + d - 8); ctx.line_to(x0, yt - 40); ctx.line_to(x0 + L + 20, yt + d - 8); ctx.close_path()
        ctx.set_source_rgba(*hexc('#b8452f')); ctx.fill()
        col = '#e2362c'
        lines = [((x0, yt), (x0, yb)), ((x0, yt), (x0 - L*0.5, yt + d*0.5)), ((x0, yt), (x0 + L*0.5, yt + d*0.5)),
                 ((x0, yb), (x0 - L*0.5, yb - d*0.5)), ((x0, yb), (x0 + L*0.5, yb - d*0.5))]
    else:
        rrect(ctx, x0 - 220, yt - 120, 440, yb - yt + 220, 26); ctx.set_source_rgba(*hexc('#3a2f5a')); ctx.fill()
        ctx.move_to(x0 - 220, yt - 120); ctx.line_to(x0 + 220, yt - 120); ctx.line_to(x0 + L, yt - d); ctx.line_to(x0, yt); ctx.line_to(x0 - L, yt - d); ctx.close_path()
        ctx.set_source_rgba(*hexc('#f3efe6')); ctx.fill()                         # ceiling
        ctx.move_to(x0 - 220, yb + 100); ctx.line_to(x0 + 220, yb + 100); ctx.line_to(x0 + L, yb + d); ctx.line_to(x0, yb); ctx.line_to(x0 - L, yb + d); ctx.close_path()
        ctx.set_source_rgba(*hexc('#a06a3c')); ctx.fill()                         # floor
        for s, c in ((-1, '#9fd3c7'), (1, '#7fbfb1')):
            ctx.move_to(x0, yt); ctx.line_to(x0 + s*L, yt - d); ctx.line_to(x0 + s*L, yb + d); ctx.line_to(x0, yb); ctx.close_path()
            ctx.set_source_rgba(*hexc(c)); ctx.fill()
        ctx.save(); ctx.translate(x0 - 110, (yt + yb)/2 - 20)                      # framed picture
        rrect(ctx, -40, -50, 80, 90, 6); ctx.set_source_rgba(*hexc('#c9963c')); ctx.fill()
        ctx.rectangle(-30, -40, 60, 70); ctx.set_source_rgba(*hexc('#ffcf6a')); ctx.fill(); ctx.restore()
        col = '#2a6fdb'
        lines = [((x0, yt), (x0, yb)), ((x0, yt), (x0 - L*0.5, yt - d*0.5)), ((x0, yt), (x0 + L*0.5, yt - d*0.5)),
                 ((x0, yb), (x0 - L*0.5, yb + d*0.5)), ((x0, yb), (x0 + L*0.5, yb + d*0.5))]
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if glow > 0:
        ctx.set_line_width(30); ctx.set_source_rgba(1, 0.85, 0.2, 0.35*glow*(0.7 + 0.3*math.sin(t*6)))
        for a, b in lines: ctx.move_to(*a); ctx.line_to(*b)
        ctx.stroke()
    ctx.set_line_width(12); ctx.set_source_rgba(*hexc(col))
    for a, b in lines: ctx.move_to(*a); ctx.line_to(*b)
    ctx.stroke()
    ctx.restore()

def mini_fig(ctx, x, y, kind, s=0.45, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(-CX0, -Y1 if kind == 'head' else -Y2)
    ctx.push_group(); shaft(ctx, Y1 if kind == 'head' else Y2, kind, 1.0, col=(1, 1, 1), lw=18); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()

def brain_scene(ctx, t, t0):
    dark(ctx); sparkles(ctx, t, n=10, ymin=420, ymax=1450, col=(0.6, 0.7, 1))
    T.brain(ctx, 540, 640 + 8*math.sin(t*3), 0.7, t)
    p1 = back(prog(t, t0 + 0.5, 0.4)); p2 = back(prog(t, t0 + 1.0, 0.4))
    if p1 > 0.02: mini_fig(ctx, 300, 1000, 'head', 0.42*p1)
    if p2 > 0.02: mini_fig(ctx, 780, 1000, 'tail', 0.42*p2)
    tag(ctx, 540, 1200, 'വരകൾ = മൂലകൾ?', prog(t, t0 + 1.6, 0.3), col='#ffd23f', bg='#1b1440', size=46)

def corners_scene(ctx, t, t0, grow=False):
    dark(ctx)
    corner(ctx, 290, 700, 1080, 'out', back(prog(t, t0 + 0.1, 0.45)))
    g = sprog(t, t0 + 0.8, 1.2) if grow else 0.0
    ctx.save(); ctx.translate(790, 890); ctx.scale(1 + 0.12*g, 1 + 0.12*g); ctx.translate(-790, -890)
    corner(ctx, 790, 700, 1080, 'in', back(prog(t, t0 + 0.6, 0.45)), glow=g, t=t); ctx.restore()
    tag(ctx, 290, 1310, 'കെട്ടിടം: അടുത്ത്', prog(t, t0 + 0.5, 0.3), col='#ffffff', bg='#e2362c', size=38)
    tag(ctx, 790, 1310, 'മുറി: ദൂരെ', prog(t, t0 + 1.0, 0.3), col='#ffffff', bg='#2a6fdb', size=38)
    if grow: tag(ctx, 790, 1420, 'വലുതായി തോന്നും', prog(t, t0 + 1.4, 0.3), col='#ffd23f', bg='#1b1440', size=40)

def name_scene(ctx, t, t0):
    ctx.set_source_rgba(*hexc('#12103a')); ctx.paint()
    ctx.save(); ctx.translate(540, 900); ctx.rotate(t*0.2)
    for k in range(16):
        ctx.move_to(0, 0); ctx.arc(0, 0, 1600, k*2*math.pi/16, (k + 0.5)*2*math.pi/16); ctx.close_path(); ctx.set_source_rgba(0.35, 0.3, 0.9, 0.18); ctx.fill()
    ctx.restore()
    p0 = back(prog(t, t0, 0.4))
    if p0 > 0.02:
        mini_fig(ctx, 540, 520, 'head', 0.5*p0); mini_fig(ctx, 540, 640, 'tail', 0.5*p0)
    p = back(prog(t, t0 + 0.5, 0.4))
    if p > 0.05:
        ctx.save(); ctx.translate(540, 900); ctx.scale(p, p)
        otext(ctx, 'മുള്ളർ-ലയർ', 0, 0, 130, '#ffd23f', lw=18)
        otext(ctx, 'മായക്കാഴ്ച', 0, 160, 115, '#ffffff', lw=18)
        ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(38)
        s = "Muller-Lyer illusion (1889)"; xb, yb, w_, h_, xa, ya = ctx.text_extents(s)
        ctx.move_to(-w_/2 - xb, 250); ctx.set_source_rgba(0.8, 0.8, 1, 0.85); ctx.show_text(s)
        ctx.restore()
    tag(ctx, 540, 1330, 'കണ്ണല്ല, തലച്ചോറാണ് പറ്റിക്കുന്നത്', prog(t, t0 + 1.4, 0.3), col='#ffffff', bg='#2a2a6a', size=40)
    sparkles(ctx, t, n=16, ymin=450, ymax=1350)

# ------------------------------------------------------------------ beats
COL_O, COL_G, COL_B, COL_R, COL_Y = T.COL_O, T.COL_G, T.COL_B, T.COL_R, T.COL_Y
BEATS = [
 dict(id='h1', sc='hook', ml='ഏത് വരയ്ക്കാണ് നീളം കൂടുതൽ? നൂറിൽ തൊണ്ണൂറ്റി ഒൻപത് പേരും തെറ്റിക്കും!', l1='ഏത് വരയ്ക്കാണ് *നീളം* കൂടുതൽ?', l2='99% പേരും തെറ്റിക്കും!', col=COL_O),
 dict(id='h2', sc='hook2', ml='എന്റെ കൂടെ ചെയ്തു നോക്കൂ!', l1='എന്റെ കൂടെ', l2='ചെയ്തു നോക്കൂ!', col=COL_G),
 dict(id='s1', sc='fig', ml='സ്റ്റെപ്പ് ഒന്ന്. ഈ രണ്ടു വരകളും നോക്കൂ. ഒന്നാമത്തെ വര, അതോ രണ്ടാമത്തെ വര?', l1='വര *1* അതോ വര *2*?', l2='ഏതാണ് നീളം കൂടുതൽ?', col=COL_Y, badge='സ്റ്റെപ്പ് 1'),
 dict(id='s2', sc='fig', ml='അഞ്ചു സെക്കൻഡ് ആലോചിക്കൂ!', l1='ആലോചിക്കൂ...', l2='5 സെക്കൻഡ്!', col=COL_R, cd=True),
 dict(id='c1', sc='figcd', at=0.3, ml='ഉത്തരം മനസ്സിൽ ഉറപ്പിക്കൂ.', l1='ഉത്തരം മനസ്സിൽ', l2='*ഉറപ്പിക്കൂ*', col=COL_B),
 dict(id='r1', sc='fig', at=5.0, ml='മിക്കവരും പറയും, രണ്ടാമത്തെ വര. പക്ഷേ നോക്കൂ!', l1='മിക്കവരും പറയും: വര *2*', l2='പക്ഷേ നോക്കൂ!', col=COL_O),
 dict(id='r2', sc='measure', ml='രണ്ടു വരകൾക്കും, കൃത്യം ഒരേ നീളമാണ്!', l1='രണ്ടു വരകൾക്കും', l2='കൃത്യം *ഒരേ* നീളം!', col=COL_G),
 dict(id='s3', sc='fingers', ml='സ്റ്റെപ്പ് രണ്ട്. രണ്ടു വിരലുകൾ, സ്ക്രീനിൽ വരകളുടെ രണ്ട് അറ്റത്തും വെക്കൂ.', l1='രണ്ടു വിരലുകൾ', l2='അറ്റങ്ങളിൽ *വെക്കൂ*', col=COL_R, badge='സ്റ്റെപ്പ് 2'),
 dict(id='s4', sc='fingers2', ml='ഇപ്പോൾ നോക്കൂ. രണ്ടും ഒരുപോലെ, അല്ലേ?', l1='ഇപ്പോൾ നോക്കൂ', l2='രണ്ടും *ഒരുപോലെ!*', col=COL_G),
 dict(id='s5', sc='lift', ml='ഇനി വിരൽ മാറ്റൂ. വീണ്ടും രണ്ടാമത്തെ വര, നീളം കൂടിയതായി തോന്നും!', l1='വിരൽ മാറ്റിയാൽ', l2='വീണ്ടും വര *2* വലുത്!', col=COL_O),
 dict(id='n1', sc='brain', ml='എന്തുകൊണ്ട്? തലച്ചോർ, ഈ വരകളെ കെട്ടിടത്തിന്റെയും മുറിയുടെയും മൂലകളായി കാണുന്നു, എന്നാണ് ഒരു വിശദീകരണം.', l1='തലച്ചോർ കാണുന്നത്', l2='*മൂലകൾ!*', col=COL_B),
 dict(id='n2', sc='corners', ml='കെട്ടിടത്തിന്റെ പുറത്തെ മൂല അടുത്താണെന്നും, മുറിയുടെ ഉള്ളിലെ മൂല ദൂരെയാണെന്നും തോന്നും.', l1='കെട്ടിടത്തിന്റെ മൂല: *അടുത്ത്*', l2='മുറിയുടെ മൂല: *ദൂരെ*', col=COL_Y),
 dict(id='n3', sc='corners2', ml='ദൂരെയാണെന്ന് തോന്നുന്ന വരയെ, തലച്ചോർ വലുതാക്കി കാണിക്കും.', l1='ദൂരെ എന്ന് തോന്നിയാൽ', l2='തലച്ചോർ *വലുതാക്കും*', col=COL_G),
 dict(id='n4', sc='name', ml='ഇതിന്റെ പേരാണ്, മുള്ളർ ലയർ മായക്കാഴ്ച.', l1='ഇതിന്റെ പേര്', l2='മുള്ളർ-ലയർ മായക്കാഴ്ച', col=COL_Y),
 dict(id='e1', sc='end1', ml='നിങ്ങൾ ആദ്യം ഏത് വരയാണ് പറഞ്ഞത്? കമന്റ് ചെയ്യൂ!', l1='ആദ്യം ഏത് വര പറഞ്ഞു?', l2='കമന്റ് ചെയ്യൂ!', col=COL_G),
 dict(id='e2', sc='share', ml='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന കൂട്ടുകാരന് അയക്കൂ!', l1='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന', l2='കൂട്ടുകാരന് *അയക്കൂ!*', col=COL_O),
 dict(id='e3', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', l1='കൂടുതൽ രഹസ്യങ്ങൾക്ക്', l2='ഫോളോ ചെയ്യൂ!', col=COL_Y, post=0.8),
]
STILL = ('fig', 'figcd', 'fingers2')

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
            T.kid(ctx, 250, T.FEET, 0.85, t, aR=0.9 if sc == 'hook' else 0.3, mood='wow' if sc == 'hook' else 'smile')
            p = back(prog(t, t0 + 0.15, 0.4)) if sc == 'hook' else 1.0
            if p > 0.02:
                ctx.save(); ctx.translate(690, 760); ctx.scale(0.5*p, 0.5*p); ctx.translate(-540, -880); card(ctx); ctx.restore()
            otext(ctx, '?', 690, 1150 + 12*math.sin(t*4), 170, '#ffd23f', alpha=prog(t, t0 + 0.6, 0.2) if sc == 'hook' else 1.0)
            if sc == 'hook': tag(ctx, 690, 1300, '99% തെറ്റിക്കും', prog(t, t0 + 0.9, 0.3), col='#ffffff', bg='#e2362c', size=44)
            else: badge(ctx, 690, 1300, 'കൂടെ ചെയ്യൂ', prog(t, t0 + 0.3, 0.3), col='#2fa86a')
            sparkles(ctx, t, ymin=480, ymax=1250)
        elif sc in ('fig', 'figcd'):
            dark(ctx); card(ctx)
            if b.get('badge'): badge(ctx, 540, 1400, b['badge'], prog(t, t0 + 0.2, 0.35), col='#e2362c')
            if b['id'] == 's2':
                a = back(prog(t, t0 + 0.2, 0.4))
                if a > 0.12: T.countdown(ctx, 540, 1400, 64*a, t, t, label=None)
            elif sc == 'figcd' or (b['id'] == 'r1' and False):
                T.countdown(ctx, 540, 1400, 64, t, cd0)
            elif b['id'] == 'r1':
                tag(ctx, 540, 1400, 'വര 2 ആണോ?', prog(t, t0 + 0.3, 0.3), col='#ffffff', bg='#2a6fdb', size=46)
        elif sc == 'measure':
            dark(ctx)
            fa = 1 - 0.85*sprog(t, t0 + 1.4, 0.7)
            card(ctx, fin_a=fa); guides(ctx, sprog(t, t0 + 0.2, 0.8), t)
            p = back(prog(t, t0 + 1.6, 0.35))
            if p > 0.05: check(ctx, 900, 890, p)
            tag(ctx, 540, 1400, 'രണ്ടും 100% ഒരേ നീളം', prog(t, t0 + 1.2, 0.3), col='#ffffff', bg='#2fa86a', size=46)
        elif sc in ('fingers', 'fingers2', 'lift'):
            dark(ctx); card(ctx)
            if sc == 'fingers': fp = sprog(t, t0 + 0.6, 1.0)
            elif sc == 'fingers2': fp = 1.0
            else: fp = 1 - sprog(t, t0 + 0.5, 0.8)
            for x in (CX0 - HALF, CX0 + HALF): finger(ctx, x, Y1 - 120, fp, t)
            if sc == 'fingers': badge(ctx, 540, 1400, b['badge'], prog(t, t0 + 0.2, 0.35), col='#e2362c')
            if sc == 'fingers2':
                tag(ctx, 540, 610, 'ഒരുപോലെ!', prog(t, t0 + 0.6, 0.3), col='#ffffff', bg='#2fa86a', size=46)
            if sc == 'lift':
                tag(ctx, 540, 1400, 'മായാജാലം തിരിച്ചു വന്നു!', prog(t, t0 + 1.4, 0.3), col='#ffd23f', bg='#1b1440', size=44)
        elif sc == 'brain': brain_scene(ctx, t, t0)
        elif sc == 'corners': corners_scene(ctx, t, t0)
        elif sc == 'corners2': corners_scene(ctx, t, t0 - 2.0, grow=True)
        elif sc == 'name': name_scene(ctx, t, t0)
        elif sc in ('end1', 'share'):
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.3)
            T.kid(ctx, 540, T.FEET, 1.0, t, aR=0.9 + 0.1*math.sin(t*3), mood='smile' if sc == 'end1' else 'wow')
            if sc == 'end1': comment_box(ctx, 1150, ['2', 'വര 2', 'വര 2 ആയിരുന്നു!'], t, t0)
            else:
                for k, x in enumerate((200, 880)): otext(ctx, '?', x, 640 + 10*math.sin(t*6 + k), 120, '#ffd23f', alpha=prog(t, t0 + 0.3 + 0.2*k, 0.2))
                tag(ctx, 540, 1330, 'കൂട്ടുകാരന് അയക്കൂ', prog(t, t0 + 0.2, 0.3), col='#ffffff', bg='#ff7a2a', size=50)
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
        if b['sc'] in ('brain', 'corners', 'name'): sfx.append((b['t0'] + 0.5, 'pop', 0.5))
        if b['id'] == 'r2': sfx.append((b['t0'] + 1.6, 'right', 0.6))
        if b['sc'] == 'end1':
            for k in range(6): sfx.append((b['t0'] + 0.35 + k*0.25, 'tick', 0.25))
        if b['sc'] == 'follow': sfx.append((b['t0'] + 2.4, 'pop', 0.6))
    for k in range(int(CD)):
        sfx.append((cd0 + k, 'tick', 0.3))
    return sfx

if __name__ == '__main__':
    tl = T.TL(BEATS, gap=0.2)
    total = tl.end + 0.4
    draw = draw_factory(tl)
    print('TOTAL', round(total, 1), 'cd0', round(tl.cd0, 1))
    for b in tl.beats: print(b['id'], round(b['t0'], 1), round(b['t1'], 1))
    if 'stills' in sys.argv:
        k = 0
        for b in tl.beats:
            for tt in (b['t0'] + 0.9, b['t1'] - 0.05):
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); draw(ctx, tt)
                surf.write_to_png(f'{OUT}/m{k:02d}.png'); k += 1
    elif 'render' in sys.argv:
        aud = f'{OUT}/{NAME}.wav'; T.build_mix(aud, tl, sfx_list(tl), total)
        wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
