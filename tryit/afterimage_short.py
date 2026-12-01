"""9:16 TRY IT Short for Kandupidi: a black & white photo turns COLOUR (negative colour afterimage).
Stare at the black dot of a colour-inverted Kerala backwater picture for 20 s, then the picture switches to plain grey
(same dot): your eyes paint it in the real colours (blue sky, green palms). Why: staring adapts (tires) the colour-sensing
cells for the colours you stare at; on grey they respond less, so the opposite colour is seen (negative afterimage).
Reuses tryit_short.py (room, kid, caption2, badge, tag, countdown, check, sparkles, comment box, follow, mix).
New: scene_img() natural / inverted (chroma flipped, luminance compressed) / grey versions, eye(), cell row, swatch arrows.
The stare beats have NO zoom/flash so the picture stays perfectly still.  python3 afterimage_short.py stills | render"""
import sys, math, os, cairo
import numpy as np
sys.path.insert(0, '/home/claude/tryit'); sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/money')
import tryit_short as T
import wd
from wd import text, text_w, pill
from pz import clamp, prog, sprog, back, hexc, rrect, lerp, smooth
W, H = 1080, 1920
NAME = 'KP_Black_and_White_Photo_Turns_Colour_Mini'
OUT = T.OUT
T.CD_LEN = 20.0
CD = 20.0
grad, otext, badge, tag, check, sparkles = T.grad, T.otext, T.badge, T.tag, T.check, T.sparkles
IX, IY, IS = 90, 440, 900          # picture box on screen
DOT = (IX + IS/2, IY + IS/2)

# ------------------------------------------------------------------ the picture (natural colours)
def palm(c, x, y, h, lean, s=1.0):
    c.save(); c.translate(x, y)
    tx, ty = lean*h, -h
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(26*s); c.set_source_rgba(*hexc('#8a5a2e'))
    c.move_to(0, 0); c.curve_to(lean*h*0.2, -h*0.5, tx*0.8, -h*0.8, tx, ty); c.stroke()
    for k in range(7):
        a = -math.pi + k*math.pi/6 + 0.1
        L = 210*s
        ex, ey = tx + math.cos(a)*L, ty + math.sin(a)*L*0.55 + 60*s
        c.move_to(tx, ty); c.curve_to(tx + math.cos(a)*L*0.4, ty - 60*s, ex - math.cos(a)*30, ey - 40*s, ex, ey)
        c.curve_to(ex - math.cos(a)*40, ey - 10*s, tx + math.cos(a)*L*0.4, ty - 20*s, tx, ty); c.close_path()
        c.set_source_rgba(*hexc('#12b03c' if k % 2 else '#0c9a34')); c.fill()
    for k in range(3):
        c.arc(tx - 18*s + k*18*s, ty + 22*s, 16*s, 0, 2*math.pi); c.set_source_rgba(*hexc('#3a7a1a')); c.fill()
    c.restore()

def scene_rgb():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, IS, IS); c = cairo.Context(s)
    c.set_source(grad(0, 520, '#0a5ce8', '#6cc0ff')); c.paint()
    c.arc(690, 190, 88, 0, 2*math.pi); c.set_source_rgba(*hexc('#ffd800')); c.fill()
    for (x, y, r) in ((170, 150, 55), (230, 135, 70), (300, 155, 55)):
        c.arc(x, y, r, 0, 2*math.pi)
    c.set_source_rgba(1, 1, 1, 1); c.fill()
    # far green hills
    c.move_to(0, 520); c.curve_to(150, 400, 300, 430, 420, 480); c.curve_to(560, 420, 760, 400, 900, 500); c.line_to(900, 560); c.line_to(0, 560); c.close_path()
    c.set_source_rgba(*hexc('#1e9e48')); c.fill()
    # water
    c.rectangle(0, 540, IS, IS - 540); c.set_source(grad(540, 900, '#2f8fe8', '#0a4fb8')); c.fill()
    for k in range(9):
        y = 600 + k*32; c.rectangle(80 + (k*137) % 500, y, 180, 6); c.set_source_rgba(1, 1, 1, 0.35); c.fill()
    # left island bank with palms
    c.move_to(0, 600); c.curve_to(120, 560, 260, 570, 360, 640); c.line_to(0, 700); c.close_path(); c.set_source_rgba(*hexc('#2cc24a')); c.fill()
    palm(c, 90, 640, 380, 0.25, 1.0); palm(c, 230, 620, 300, -0.15, 0.85)
    # red country boat on the right
    c.move_to(470, 700); c.line_to(860, 700); c.curve_to(840, 760, 780, 780, 700, 780); c.line_to(560, 780); c.curve_to(510, 770, 480, 740, 470, 700); c.close_path()
    c.set_source_rgba(*hexc('#7a3a12')); c.fill()
    c.move_to(540, 700); c.curve_to(560, 610, 760, 610, 790, 700); c.close_path(); c.set_source_rgba(*hexc('#e8231e')); c.fill()
    # bright yellow flowers in the foreground grass
    c.move_to(0, 830); c.curve_to(300, 790, 600, 800, 900, 830); c.line_to(900, 900); c.line_to(0, 900); c.close_path(); c.set_source_rgba(*hexc('#2cc24a')); c.fill()
    for x in range(40, 900, 110):
        c.arc(x, 855 + (x % 3)*8, 16, 0, 2*math.pi); c.set_source_rgba(*hexc('#ffd800')); c.fill()
    s.flush()
    a = np.ndarray((IS, IS, 4), np.uint8, s.get_data()).copy()
    return a[:, :, 2].astype(float), a[:, :, 1].astype(float), a[:, :, 0].astype(float)

def to_surface(r, g, b):
    a = np.zeros((IS, IS, 4), np.uint8)
    a[:, :, 2] = np.clip(r, 0, 255); a[:, :, 1] = np.clip(g, 0, 255); a[:, :, 0] = np.clip(b, 0, 255); a[:, :, 3] = 255
    data = bytearray(a.tobytes()); s = cairo.ImageSurface.create_for_data(data, cairo.FORMAT_ARGB32, IS, IS, IS*4)
    _keep.append(data); return s
_keep = []; _img = {}
def images():
    if _img: return _img
    r, g, b = scene_rgb()
    Y = 0.299*r + 0.587*g + 0.114*b; Cb = -0.168736*r - 0.331264*g + 0.5*b; Cr = 0.5*r - 0.418688*g - 0.081312*b
    def ycc(Y, Cb, Cr): return Y + 1.402*Cr, Y - 0.344136*Cb - 0.714136*Cr, Y + 1.772*Cb
    _img['nat'] = to_surface(r, g, b)
    Yi = 0.45*Y + 0.32*255
    _img['inv'] = to_surface(*ycc(Yi, -1.35*Cb, -1.35*Cr))
    _img['grey'] = to_surface(Y, Y, Y)
    return _img

def picture(ctx, kind, x=IX, y=IY, s=1.0, alpha=1.0, dot=True, frame=True):
    im = images()[kind]
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if frame:
        rrect(ctx, -14, -14, IS + 28, IS + 28, 18); ctx.set_source_rgba(1, 1, 1, alpha); ctx.fill()
    ctx.rectangle(0, 0, IS, IS); ctx.clip()
    ctx.set_source_surface(im, 0, 0); ctx.paint_with_alpha(alpha)
    if dot:
        ctx.arc(IS/2, IS/2, 17, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, alpha); ctx.fill()
        ctx.arc(IS/2, IS/2, 11, 0, 2*math.pi); ctx.set_source_rgba(0, 0, 0, alpha); ctx.fill()
    ctx.restore()

def dark(ctx):
    ctx.set_source_rgba(*hexc('#14122a')); ctx.paint()

def phone(ctx, x, y, s, t, kind='grey'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.08)
    rrect(ctx, -95, -180, 190, 360, 28); ctx.set_source_rgba(*hexc('#1d1d24')); ctx.fill()
    ctx.save(); ctx.translate(-80, -150); ctx.scale(160/IS, 300/IS)
    ctx.rectangle(0, 0, IS, IS); ctx.clip(); ctx.set_source_surface(images()[kind], 0, 0); ctx.paint(); ctx.restore()
    ctx.restore()

# ------------------------------------------------------------------ science art
def eye(ctx, x, y, s, t, tired=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, 0.62); ctx.arc(0, 0, 200, 0, 2*math.pi); ctx.restore()
    g = cairo.RadialGradient(-40, -40, 20, 0, 0, 210); g.add_color_stop_rgba(0, 1, 1, 1, 1); g.add_color_stop_rgba(1, 0.82, 0.84, 0.9, 1)
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#2b1a12')); ctx.set_line_width(10); ctx.stroke()
    ctx.arc(0, 0, 100, 0, 2*math.pi); g = cairo.RadialGradient(0, 0, 30, 0, 0, 100); g.add_color_stop_rgba(0, *hexc('#7a4a22')); g.add_color_stop_rgba(1, *hexc('#3a2210'))
    ctx.set_source(g); ctx.fill()
    ctx.arc(0, 0, 45, 0, 2*math.pi); ctx.set_source_rgba(0.03, 0.03, 0.05, 1); ctx.fill()
    ctx.arc(-30, -32, 18, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
    if tired > 0:   # droopy lid
        ctx.save(); ctx.scale(1, 0.62); ctx.arc(0, 0, 200, 0, 2*math.pi); ctx.restore(); ctx.clip()
        ctx.rectangle(-210, -140, 420, 140*tired + 30); ctx.set_source(grad(-140, 40, '#e8a878', '#c9845a')); ctx.fill()
    ctx.restore()

def cell(ctx, x, y, col, t, tired=0.0, s=1.0, alpha=1.0):
    ctx.save(); ctx.translate(x, y + (6*math.sin(t*3 + x) if tired < 0.5 else 0)); ctx.scale(s, s)
    rrect(ctx, -40, -95, 80, 190, 40)
    g = cairo.LinearGradient(-40, 0, 40, 0); fade = 1 - 0.65*tired
    cc = hexc(col); g.add_color_stop_rgba(0, cc[0]*fade + 0.35*(1 - fade), cc[1]*fade + 0.35*(1 - fade), cc[2]*fade + 0.35*(1 - fade), alpha)
    g.add_color_stop_rgba(1, cc[0]*0.7*fade + 0.25*(1 - fade), cc[1]*0.7*fade + 0.25*(1 - fade), cc[2]*0.7*fade + 0.25*(1 - fade), alpha)
    ctx.set_source(g); ctx.fill()
    ctx.restore()
    if tired > 0.3:
        for k in range(3):
            ph = (t*0.8 + k/3) % 1
            otext(ctx, 'z', x + 30 + ph*40, y - 110 - ph*90, 34 + 14*k, '#ffffff', lw=8, alpha=(1 - ph)*alpha)

def swatch(ctx, x, y, col, label, p, size=200):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    rrect(ctx, -size/2, -size/2 + 10, size, size, 26); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    rrect(ctx, -size/2, -size/2, size, size, 26); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(6); rrect(ctx, -size/2, -size/2, size, size, 26); ctx.stroke()
    ctx.restore()
    if label: otext(ctx, label, x, y + size/2 + 62, 42, '#ffffff', lw=10, alpha=clamp(p*2))

def arrow(ctx, x0, x1, y, p, col='#ffd23f'):
    if p <= 0: return
    xe = lerp(x0, x1, smooth(p))
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x0, y); ctx.line_to(xe - 20, y); ctx.stroke()
    ctx.move_to(xe + 18, y); ctx.line_to(xe - 34, y - 34); ctx.line_to(xe - 34, y + 34); ctx.close_path(); ctx.fill()

# ------------------------------------------------------------------ beats
COL_O, COL_G, COL_B, COL_R, COL_Y = T.COL_O, T.COL_G, T.COL_B, T.COL_R, T.COL_Y
BEATS = [
 dict(id='h1', sc='hook', ml='ഈ ബ്ലാക്ക് ആൻഡ് വൈറ്റ് ഫോട്ടോ, കളർ ആകും! എന്റെ കൂടെ ചെയ്യൂ!', l1='This BLACK & WHITE photo', l2='will turn COLOUR!', col=COL_O),
 dict(id='s1', sc='phone', ml='സ്റ്റെപ്പ് ഒന്ന്. ഫോണിന്റെ ബ്രൈറ്റ്നസ് കൂട്ടൂ.', l1='STEP 1: turn your phone', l2='BRIGHTNESS UP', col=COL_G, badge='STEP 1'),
 dict(id='s2', sc='show', ml='സ്റ്റെപ്പ് രണ്ട്. ചിത്രത്തിന്റെ നടുവിലെ, കറുത്ത പുള്ളിയിൽ മാത്രം നോക്കണം!', l1='STEP 2: stare ONLY at', l2='the BLACK DOT!', col=COL_R, badge='STEP 2'),
 dict(id='s3', sc='show', ml='ഇരുപത് സെക്കൻഡ്. കണ്ണ് അനക്കരുത്. തുടങ്ങാം!', l1='Stare for', l2='20 SECONDS – GO!', col=COL_G, cd=True),
 dict(id='c1', sc='stare', at=0.2, ml='പുള്ളിയിൽ തന്നെ നോക്കിക്കൊണ്ടിരിക്കൂ. കണ്ണ് അനക്കരുത്.', l1="Don't move your eyes,", l2='keep staring at the DOT', col=COL_Y),
 dict(id='c2', sc='stare', ml='ഓറഞ്ച് ആകാശം, പിങ്ക് തെങ്ങുകൾ, നീല സൂര്യൻ! വിചിത്രം അല്ലേ?', l1='ORANGE sky, PINK palms,', l2='a BLUE sun – weird, right?', col=COL_O),
 dict(id='c3', sc='stare', at=10.0, ml='പത്ത് സെക്കൻഡ് കൂടി. പുള്ളിയിൽ നിന്ന് കണ്ണെടുക്കരുത്!', l1='10 seconds left –', l2='STAY ON THE DOT!', col=COL_R),
 dict(id='c4', sc='stare', ml='ഇപ്പോൾ നിങ്ങളുടെ കണ്ണിനുള്ളിൽ, ഒരു രഹസ്യം നടക്കുന്നുണ്ട്.', l1='Something secret is', l2='happening in your EYES', col=COL_B),
 dict(id='c6', sc='stare', at=17.3, ml='അഞ്ച്, നാല്, മൂന്ന്, രണ്ട്, ഒന്ന്!', l1='Get ready...', l2='5, 4, 3, 2, 1!', col=COL_Y),
 dict(id='g1', sc='grey', at=20.0, ml='ഇപ്പോൾ! പുള്ളിയിൽ തന്നെ നോക്കൂ. ചിത്രം കളറിൽ കാണുന്നുണ്ടോ?', l1='NOW! Keep looking at the DOT', l2='– do you see COLOUR?', col=COL_G),
 dict(id='g2', sc='grey', ml='നീല ആകാശം, പച്ച തെങ്ങുകൾ! പക്ഷേ ഈ ഫോട്ടോ, ശരിക്കും ബ്ലാക്ക് ആൻഡ് വൈറ്റ് ആണ്!', l1='BLUE sky, GREEN palms!', l2='But this photo is GREY!', col=COL_B),
 dict(id='g3', sc='reveal', ml='നിങ്ങളുടെ കണ്ണാണ്, ഇതിന് കളർ നൽകിയത്!', l1='YOUR EYES painted', l2='the real colours!', col=COL_G),
 dict(id='n0', sc='cells', ml='ഓറഞ്ച് നിറത്തിൽ കുറേ നേരം നോക്കിയപ്പോൾ, കണ്ണിലെ ആ നിറം കാണുന്ന കോശങ്ങൾ ക്ഷീണിച്ചു.', l1='Staring at ORANGE made', l2='those colour cells TIRED', col=COL_O),
 dict(id='n1', sc='swap', ml='ചാരനിറം നോക്കുമ്പോൾ, ക്ഷീണിച്ച കോശങ്ങൾ മിണ്ടില്ല. അപ്പോൾ തലച്ചോർ, എതിർ നിറമായ നീല കാണുന്നു!', l1='On GREY, your brain sees', l2='the OPPOSITE colour: BLUE!', col=COL_B),
 dict(id='n2', sc='name', ml='ഇതിന്റെ പേരാണ്, നെഗറ്റീവ് ആഫ്റ്റർ ഇമേജ്.', l1='This is called a', l2='NEGATIVE AFTERIMAGE', col=COL_Y),
 dict(id='e1', sc='end1', ml='നിങ്ങൾ കളർ കണ്ടോ? കമന്റിൽ പറയൂ!', l1='Did you see colour?', l2='Tell me in the comments!', col=COL_G),
 dict(id='e2', sc='share', ml='ഇത് ഒരു കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ, അവരും ഞെട്ടും!', l1='Send this to a friend', l2='and watch them FREAK OUT!', col=COL_O),
 dict(id='e3', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', l1='Follow for more', l2='MYSTERIES!', col=COL_Y, post=1.4),
]
STILL = ('stare', 'grey')

def draw_factory(tl):
    cd0 = tl.cd0
    def draw(ctx, t):
        i = 0
        for j, b in enumerate(tl.beats):
            if t >= b['t0'] - 0.12: i = j
        b = tl.beats[i]; t0, t1 = b['t0'], b['t1']; sc = b['sc']
        # the picture switches to grey exactly at the end of the countdown
        if sc == 'stare' and t >= cd0 + CD: sc = 'grey'
        if sc == 'grey' and t < cd0 + CD: sc = 'stare'
        still = sc in STILL
        z = 1.0 if still else 1.0 + 0.07*(1 - sprog(t, t0 - 0.12, 0.35)) + 0.025*prog(t, t0, max(1, t1 - t0 + 0.5))
        ctx.save(); ctx.translate(W/2, H*0.45); ctx.scale(z, z); ctx.translate(-W/2, -H*0.45)
        if sc == 'hook':
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.35)
            T.kid(ctx, 300, T.FEET, 0.85, t, aR=0.9, mood='wow')
            p = back(prog(t, t0 + 0.2, 0.4))
            picture(ctx, 'grey', 560, 560, 0.5*max(0.01, p), dot=False)
            otext(ctx, '?', 785, 840 + 12*math.sin(t*4), 200, '#ffd23f', alpha=prog(t, t0 + 0.6, 0.2))
            sparkles(ctx, t, ymin=480, ymax=1250)
        elif sc == 'phone':
            ctx.set_source_surface(T.blur_room()); ctx.paint(); T.vignette(ctx, 0.3)
            T.kid(ctx, 380, 1700, 0.75, t, aR=1.0, mood='smile')
            phone(ctx, 760, 980, 1.25, t)
            for k in range(3):
                a = prog(t, t0 + 0.8 + 0.25*k, 0.3)
                ctx.set_source_rgba(1, 0.9, 0.3, a); ctx.set_line_width(10)
                ctx.arc(760, 980, 260 + 40*k + 10*math.sin(t*5), -0.6, 0.6); ctx.stroke()
            tag(ctx, 760, 1290, 'BRIGHTNESS 100%', prog(t, t0 + 1.2, 0.3), col='#ffd23f')
            badge(ctx, 540, 470, 'STEP 1', prog(t, t0 + 0.2, 0.35))
        elif sc == 'show':
            dark(ctx)
            picture(ctx, 'inv')
            if b['id'] == 's2':
                p = prog(t, t0 + 0.8, 0.3)
                ctx.set_source_rgba(1, 0.85, 0.2, p); ctx.set_line_width(10)
                ctx.arc(DOT[0], DOT[1], 60 + 10*math.sin(t*8), 0, 2*math.pi); ctx.stroke()
                tag(ctx, DOT[0], DOT[1] + 140, 'LOOK HERE ONLY', p, col='#ffd23f')
                badge(ctx, 540, 1460, 'STEP 2', prog(t, t0 + 0.2, 0.35), col='#e2362c')
            else:
                a = back(prog(t, t0 + 0.2, 0.4))
                T.countdown(ctx, 540, 1422, 64*max(0.01, a), t, t, label=None)
        elif sc == 'stare':
            dark(ctx); picture(ctx, 'inv')
            T.countdown(ctx, 540, 1422, 64, t, cd0)
        elif sc == 'grey':
            dark(ctx); picture(ctx, 'grey')
            if b['id'] == 'g2': tag(ctx, 540, 1440, '100% BLACK & WHITE', prog(t, t0 + 2.2, 0.3), col='#ffffff', bg='#333344', size=44)
        elif sc == 'reveal':
            dark(ctx)
            picture(ctx, 'grey', 140, 470, 0.42, dot=False); picture(ctx, 'nat', 560, 470, 0.42, dot=False)
            otext(ctx, 'ON SCREEN', 330, 920, 44, '#cccccc', lw=10)
            otext(ctx, 'WHAT YOU SAW', 750, 920, 44, '#3fe08a', lw=10, alpha=prog(t, t0 + 0.5, 0.3))
            T.kid(ctx, 540, 1600, 0.6, t, aR=0.9, mood='wow')
            check(ctx, 880, 1150, prog(t, t0 + 1.2, 0.35))
        elif sc == 'cells':
            dark(ctx)
            T.sparkles(ctx, t, n=10, ymin=450, ymax=1400, col=(0.6, 0.7, 1))
            swatch(ctx, 270, 620, '#ff8a1e', 'ORANGE SKY', prog(t, t0 + 0.1, 0.3), 220)
            eye(ctx, 760, 620, 0.85, t, tired=0.5*prog(t, t0 + 2.0, 1.0))
            tag(ctx, 540, 900, 'COLOUR CELLS IN YOUR EYE', prog(t, t0 + 0.8, 0.3), col='#ffd23f', size=38)
            tired = prog(t, t0 + 1.6, 1.5)
            for k, col in enumerate(('#ff8a1e', '#3a7bff', '#ff8a1e', '#3a7bff', '#ff8a1e')):
                cell(ctx, 240 + k*150, 1130, col, t, tired=tired if col == '#ff8a1e' else 0, alpha=prog(t, t0 + 0.9 + 0.1*k, 0.3))
            tag(ctx, 540, 1330, 'ORANGE CELLS: TIRED', prog(t, t0 + 2.6, 0.3), col='#ff8a1e', size=44)
        elif sc == 'swap':
            dark(ctx)
            swatch(ctx, 230, 640, '#8a8a8a', 'GREY', prog(t, t0 + 0.1, 0.3), 200)
            arrow(ctx, 370, 690, 640, prog(t, t0 + 0.8, 0.5))
            swatch(ctx, 850, 640, '#2f6dff', 'YOU SEE BLUE', prog(t, t0 + 1.4, 0.3), 200)
            pq = prog(t, t0 + 2.6, 0.3)
            swatch(ctx, 230, 1080, '#ff3fc8', 'PINK PALMS', pq, 170)
            arrow(ctx, 370, 690, 1080, prog(t, t0 + 3.0, 0.5))
            swatch(ctx, 850, 1080, '#22c04a', 'GREEN PALMS', prog(t, t0 + 3.5, 0.3), 170)
            tag(ctx, 540, 1360, 'OPPOSITE COLOURS', prog(t, t0 + 4.2, 0.3), col='#ffd23f', size=46)
        elif sc == 'name':
            ctx.set_source_rgba(*hexc('#12103a')); ctx.paint()
            ctx.save(); ctx.translate(540, 900); ctx.rotate(t*0.2)
            for k in range(16):
                ctx.move_to(0, 0); ctx.arc(0, 0, 1600, k*2*math.pi/16, (k + 0.5)*2*math.pi/16); ctx.close_path(); ctx.set_source_rgba(0.35, 0.3, 0.9, 0.18); ctx.fill()
            ctx.restore()
            eye(ctx, 540, 650 + 10*math.sin(t*3), 0.9*max(0.01, back(prog(t, t0, 0.4))), t)
            p = back(prog(t, t0 + 0.5, 0.4))
            if p > 0:
                ctx.save(); ctx.translate(540, 1000); ctx.scale(p, p)
                otext(ctx, 'NEGATIVE', 0, 0, 128, '#ffd23f', lw=18)
                otext(ctx, 'AFTERIMAGE', 0, 140, 118, '#ffffff', lw=18)
                ctx.restore()
            tag(ctx, 540, 1260, 'tired colour cells = opposite colour', prog(t, t0 + 1.2, 0.3), col='#ffffff', bg='#2a2a6a', size=36)
            sparkles(ctx, t, n=16, ymin=450, ymax=1350)
        elif sc in ('end1', 'share'):
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.3)
            T.kid(ctx, 540, T.FEET, 1.0, t, aR=0.9 + 0.1*math.sin(t*3), mood='smile' if sc == 'end1' else 'wow')
            if sc == 'end1': T.comment_box(ctx, 480, 'I SAW BLUE SKY!', t, t0)
            else:
                for k, x in enumerate((210, 870)): otext(ctx, 'HA', x, 620 + 10*math.sin(t*6 + k), 90, '#ffd23f', alpha=prog(t, t0 + 0.3 + 0.2*k, 0.2))
                tag(ctx, 540, 500, 'SEND TO A FRIEND', prog(t, t0 + 0.2, 0.3), col='#ffffff', bg='#ff7a2a', size=50)
        elif sc == 'follow':
            ctx.set_source(grad(0, H, '#1a1440', '#3a1a5a')); ctx.paint()
            sparkles(ctx, t, n=18, ymin=420, ymax=1400, col=(0.9, 0.8, 1))
            eye(ctx, 540, 640 + 10*math.sin(t*3), 0.8, t)
            T.follow_btn(ctx, 540, 960, t, following=(t - t0) > 2.4)
            T.hand_tap(ctx, 540, 960, t, t0 + 1.8)
            otext(ctx, 'NEW TRICKS EVERY DAY', 540, 1180, 56, '#ffd23f', alpha=prog(t, t0 + 0.5, 0.3))
        ctx.restore()
        fl = 1 - prog(t, t0 - 0.12, 0.12)
        if 0 < fl < 1 and i and not still: ctx.set_source_rgba(1, 1, 1, 0.22*fl); ctx.paint()
        g = cairo.LinearGradient(0, 0, 0, 420); g.add_color_stop_rgba(0, 0, 0, 0, 0.45); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.set_source(g); ctx.rectangle(0, 0, W, 420); ctx.fill()
        T.caption2(ctx, b['l1'], b['l2'], b['col'], t, t0, t1)
    return draw

def sfx_list(tl):
    sfx = []; cd0 = tl.cd0
    for i, b in enumerate(tl.beats):
        if i and b['sc'] not in STILL: sfx.append((b['t0'] - 0.12, 'whoosh', 0.5))
        if b['id'] == 'h1': sfx.append((b['t0'] + 0.3, 'pop', 0.7))
        if b.get('badge'): sfx.append((b['t0'] + 0.2, 'pop', 0.7))
        if b['sc'] in ('cells', 'name', 'swap'): sfx.append((b['t0'] + 0.5, 'pop', 0.5))
        if b['sc'] == 'reveal': sfx.append((b['t0'] + 1.2, 'right', 0.6))
        if b['sc'] == 'end1':
            for k in range(8): sfx.append((b['t0'] + 0.35 + k*0.15, 'tick', 0.25))
        if b['sc'] == 'follow': sfx.append((b['t0'] + 2.4, 'pop', 0.6))
    for k in range(int(CD)):
        sfx.append((cd0 + k, 'tick', 0.2 if k < 15 else 0.4))
    sfx.append((cd0 + CD, 'right', 0.5))
    return sfx

if __name__ == '__main__':
    import pz
    if 'fake' in sys.argv:
        pz.voice = lambda txt, spk=None: None
    tl = T.TL(BEATS)
    total = tl.end + 0.4
    draw = draw_factory(tl)
    print('TOTAL', round(total, 1), 'cd0', round(tl.cd0, 1))
    for b in tl.beats: print(b['id'], round(b['t0'], 1), round(b['t1'], 1), round(b['t0'] - tl.cd0, 1) if tl.cd0 else '')
    if 'stills' in sys.argv:
        k = 0
        for b in tl.beats:
            for tt in (b['t0'] + 0.9, b['t1'] - 0.05):
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); draw(ctx, tt)
                surf.write_to_png(f'{OUT}/a{k:02d}.png'); k += 1
    elif 'render' in sys.argv:
        aud = f'{OUT}/{NAME}.wav'; T.build_mix(aud, tl, sfx_list(tl), total)
        wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
