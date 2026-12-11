"""9:16 TRY IT Short for Kandupidi (11 Dec 2026, run C): THE COLOURS WILL DISAPPEAR (Troxler's fading).
Stare at the small black dot in the centre of a perfectly still picture of soft, blurry pastel blobs on grey for 20 s:
the blobs fade into the grey. Blink / move the eyes and they come back.  The picture NEVER changes during the stare
(no zoom, no flash, no fade) so the effect the viewer sees is real.
Why (Troxler 1804): visual neurons adapt to an unchanging stimulus; blurry, low-contrast things in the side vision
stop being signalled and the brain fills the area in with the surrounding grey; blinks / eye movements refresh it.
All on-screen text Malayalam (mlpatch + mltext via mae_short helpers).   python3 troxler_short.py stills | render"""
import sys, math, os, cairo
import numpy as np
sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/tryit'); sys.path.insert(0, '/home/claude/pz')
import mlpatch
import wd
import tryit_short as T
import mae_short as M
import afterimage_short as AI
from pz import clamp, prog, sprog, back, hexc, rrect, lerp, smooth

W, H = 1080, 1920
NAME = 'KP_The_Colours_Will_Disappear_Mini'
OUT = T.OUT
T.CD_LEN = 20.0
CD = 20.0
IX, IY, IS = AI.IX, AI.IY, AI.IS
CX, CY = IX + IS/2, IY + IS/2
otext, tag, cap2, comment_box, dark = M.otext, M.tag, M.cap2, M.comment_box, M.dark
badge, check, sparkles = T.badge, T.check, T.sparkles

# ------------------------------------------------------------------ the Troxler picture
GREY = np.array([0.60, 0.60, 0.62])
BLOBS = [  # (angle deg, colour)
    (0, (1.0, 0.55, 0.70)), (45, (0.55, 0.85, 0.55)), (90, (0.55, 0.70, 1.0)), (135, (1.0, 0.85, 0.45)),
    (180, (0.80, 0.60, 1.0)), (225, (0.45, 0.90, 0.85)), (270, (1.0, 0.65, 0.45)), (315, (0.70, 0.95, 0.50))]
_cache = {}
def trox_surf(fade=0.0, n=IS):
    """fade 0 = full blobs, 1 = plain grey (only used in the small science diagrams)"""
    q = round(fade*24)/24
    key = (q, n)
    if key in _cache: return _cache[key]
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    img = np.ones((n, n, 3), np.float32)*GREY
    sig = n*0.085; R = n*0.32
    for ang, col in BLOBS:
        bx = n/2 + R*math.cos(math.radians(ang - 90)); by = n/2 + R*math.sin(math.radians(ang - 90))
        g = np.exp(-((xx - bx)**2 + (yy - by)**2)/(2*sig*sig))*0.62*(1 - q)
        img = img*(1 - g[..., None]) + np.array(col)[None, None, :]*g[..., None]
    out = np.zeros((n, n, 4), np.uint8)
    out[..., 0] = (img[..., 2]*255).astype(np.uint8); out[..., 1] = (img[..., 1]*255).astype(np.uint8)
    out[..., 2] = (img[..., 0]*255).astype(np.uint8); out[..., 3] = 255
    s = cairo.ImageSurface.create_for_data(bytearray(out.tobytes()), cairo.FORMAT_ARGB32, n, n, n*4)
    _cache[key] = s
    return s

def black_dot(ctx, x, y, s=1.0, alpha=1.0):
    ctx.arc(x, y, 11*s, 0, 2*math.pi); ctx.set_source_rgba(0.05, 0.05, 0.07, alpha); ctx.fill()

def pic(ctx, x=IX, y=IY, s=1.0, fade=0.0, alpha=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -12, -12, IS + 24, IS + 24, 34); ctx.set_source_rgba(1, 1, 1, 0.92*alpha); ctx.fill()
    rrect(ctx, 0, 0, IS, IS, 26); ctx.clip()
    ctx.set_source_surface(trox_surf(fade), 0, 0); ctx.paint_with_alpha(alpha)
    ctx.restore()
    black_dot(ctx, x + IS/2*s, y + IS/2*s, max(0.6, s) if s < 1 else 1.0, alpha)

# ------------------------------------------------------------------ science scenes
def mini(ctx, t, fade, y=640, s=0.42):
    pic(ctx, 540 - IS*s/2, y, s, fade)

def adapt_scene(ctx, t, t0):
    dark(ctx)
    sparkles(ctx, t, n=10, ymin=450, ymax=1400, col=(0.6, 0.7, 1))
    T.brain(ctx, 540, 500 + 8*math.sin(t*3), 0.6, t)
    f = sprog(t, t0 + 0.8, 2.6)
    mini(ctx, t, f, y=640, s=0.5)
    tag(ctx, 540, 1115, 'മാറ്റമില്ലാത്ത മങ്ങിയ കാഴ്ച', prog(t, t0 + 0.3, 0.3), col='#ffd23f', size=40)
    tired = sprog(t, t0 + 1.0, 2.0)
    for k, col in enumerate(('#ff8fb0', '#7fd67f', '#7fb0ff')):
        AI.cell(ctx, 400 + k*140, 1380, col, t + k, tired=tired, s=0.65)
    tag(ctx, 540, 1495, 'കോശങ്ങൾ ശ്രദ്ധിക്കാതെയായി', prog(t, t0 + 2.4, 0.3), col='#ffffff', bg='#c0392b', size=40)

def fill_scene(ctx, t, t0):
    dark(ctx)
    T.brain(ctx, 540, 500 + 8*math.sin(t*3), 0.6, t)
    f = sprog(t, t0 + 0.4, 2.4)
    s = 0.66; x0 = 540 - IS*s/2; y0 = 660
    pic(ctx, x0, y0, s, f)
    # grey "paint" arrows from the edge toward each blob
    p = prog(t, t0 + 0.3, 0.4)
    if p > 0:
        R = IS*0.32*s; cx, cy = 540, y0 + IS*s/2
        for ang, _ in BLOBS[::2]:
            a = math.radians(ang - 90)
            ph = (t*0.9) % 1
            d0 = IS*s*0.5 + 30 - ph*40
            ex, ey = cx + math.cos(a)*d0, cy + math.sin(a)*d0
            tx, ty = cx + math.cos(a)*(R + 80), cy + math.sin(a)*(R + 80)
            ctx.set_source_rgba(*hexc('#ffd23f', p)); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(ex, ey); ctx.line_to(tx, ty); ctx.stroke()
            ux, uy = (tx - ex), (ty - ey); L = math.hypot(ux, uy) or 1; ux, uy = ux/L, uy/L
            ctx.move_to(tx + ux*18, ty + uy*18); ctx.line_to(tx - uy*16, ty + ux*16); ctx.line_to(tx + uy*16, ty - ux*16); ctx.close_path(); ctx.fill()
    tag(ctx, 540, 1350, 'ചുറ്റുമുള്ള ചാരനിറം കൊണ്ട് നിറയ്ക്കുന്നു', prog(t, t0 + 1.0, 0.3), col='#ffffff', bg='#2a2a6a', size=38)

def blink_scene(ctx, t, t0):
    dark(ctx)
    ph = (t - t0) % 1.6
    lid = clamp(1 - abs(ph - 0.25)/0.2) if ph < 0.5 else 0.0
    AI.eye(ctx, 540, 580, 0.9, t, tired=lid)
    # colours come back after each blink
    f = clamp((ph - 0.45)/1.0) if ph >= 0.45 else 1 - clamp(ph/0.45)*0.0
    f = 0.0 if ph < 0.45 else clamp((ph - 0.6)/1.0)*0.85
    mini(ctx, t, f, y=790, s=0.52)
    tag(ctx, 540, 1330, 'കണ്ണ് ചിമ്മിയാൽ കാഴ്ച പുതുതാകും', prog(t, t0 + 0.4, 0.3), col='#ffd23f', size=40)

def name_scene(ctx, t, t0):
    ctx.set_source_rgba(*hexc('#12103a')); ctx.paint()
    ctx.save(); ctx.translate(540, 900); ctx.rotate(t*0.2)
    for k in range(16):
        ctx.move_to(0, 0); ctx.arc(0, 0, 1600, k*2*math.pi/16, (k + 0.5)*2*math.pi/16); ctx.close_path(); ctx.set_source_rgba(0.35, 0.3, 0.9, 0.18); ctx.fill()
    ctx.restore()
    T.brain(ctx, 540, 620 + 10*math.sin(t*3), 0.8*max(0.01, back(prog(t, t0, 0.4))), t)
    p = back(prog(t, t0 + 0.5, 0.4))
    if p > 0.05:
        ctx.save(); ctx.translate(540, 990); ctx.scale(p, p)
        otext(ctx, 'ട്രോക്സ്ലർ', 0, 0, 130, '#ffd23f', lw=18)
        otext(ctx, 'ഇഫക്റ്റ്', 0, 150, 110, '#ffffff', lw=18)
        ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(40)
        s = "Troxler's Fading (1804)"; xb, yb, w_, h_, xa, ya = ctx.text_extents(s)
        ctx.move_to(-w_/2 - xb, 230); ctx.set_source_rgba(0.8, 0.8, 1, 0.85); ctx.show_text(s)
        ctx.restore()
    tag(ctx, 540, 1350, '1804-ൽ ഇഗ്നാസ് ട്രോക്സ്ലർ കണ്ടെത്തി', prog(t, t0 + 1.4, 0.3), col='#ffffff', bg='#2a2a6a', size=38)
    sparkles(ctx, t, n=16, ymin=450, ymax=1350)

# ------------------------------------------------------------------ beats
COL_O, COL_G, COL_B, COL_R, COL_Y = T.COL_O, T.COL_G, T.COL_B, T.COL_R, T.COL_Y
BEATS = [
 dict(id='h1', sc='hook', ml='ഈ നിറങ്ങൾ, നിങ്ങളുടെ കണ്മുന്നിൽ മാഞ്ഞുപോകും! കൂടെ ചെയ്യൂ!', l1='ഈ നിറങ്ങൾ കണ്മുന്നിൽ', l2='മാഞ്ഞുപോകും! കൂടെ ചെയ്യൂ', col=COL_O),
 dict(id='s2', sc='show', ml='സ്റ്റെപ്പ് ഒന്ന്. ഫോൺ അനക്കാതെ, നടുവിലെ കറുത്ത പുള്ളിയിൽ മാത്രം നോക്കൂ.', l1='ഫോൺ അനക്കാതെ', l2='കറുത്ത പുള്ളിയിൽ നോക്കൂ!', col=COL_R, badge='സ്റ്റെപ്പ് 1'),
 dict(id='s3', sc='show', ml='സ്റ്റെപ്പ് രണ്ട്. ഇരുപത് സെക്കൻഡ്, കണ്ണ് അനക്കരുത്!', l1='20 സെക്കൻഡ്', l2='കണ്ണ് അനക്കരുത്!', col=COL_G, cd=True, badge='സ്റ്റെപ്പ് 2'),
 dict(id='c1', sc='stare', at=0.2, ml='പുള്ളിയിൽ തന്നെ നോക്കൂ. ചുറ്റുമുള്ള നിറങ്ങളിലേക്ക് നോക്കരുത്.', l1='പുള്ളിയിൽ തന്നെ നോക്കൂ', l2='നിറങ്ങളിലേക്ക് നോക്കരുത്', col=COL_Y),
 dict(id='c2', sc='stare', at=7.0, ml='നിറങ്ങൾ, മങ്ങി തുടങ്ങിയോ?', l1='നിറങ്ങൾ', l2='മങ്ങി തുടങ്ങിയോ?', col=COL_B),
 dict(id='c3', sc='stare', at=10.5, ml='പത്ത് സെക്കൻഡ് കൂടി. കണ്ണ് മാറ്റരുത്!', l1='10 സെക്കൻഡ് കൂടി', l2='കണ്ണ് മാറ്റരുത്!', col=COL_R),
 dict(id='c4', sc='stare', at=13.6, ml='ഇപ്പോൾ, ചാരനിറം മാത്രം ബാക്കി, അല്ലേ?', l1='ഇപ്പോൾ ചാരനിറം', l2='മാത്രം ബാക്കി, അല്ലേ?', col=COL_O),
 dict(id='c6', sc='stare', at=17.3, ml='അഞ്ച്, നാല്, മൂന്ന്, രണ്ട്, ഒന്ന്!', l1='തയ്യാറാകൂ...', l2='5, 4, 3, 2, 1!', col=COL_Y),
 dict(id='g1', sc='back', at=20.0, ml='ഇനി, കണ്ണ് ചിമ്മൂ! നിറങ്ങൾ തിരിച്ചു വന്നു!', l1='ഇനി കണ്ണ് ചിമ്മൂ!', l2='നിറങ്ങൾ തിരിച്ചു വന്നു!', col=COL_G),
 dict(id='g2', sc='back', ml='പക്ഷേ ചിത്രം മാറിയിട്ടില്ല! മാറിയത് നിങ്ങളുടെ തലച്ചോറാണ്.', l1='ചിത്രം ഒട്ടും മാറിയില്ല!', l2='മാറിയത് *തലച്ചോർ*', col=COL_B),
 dict(id='n1', sc='adapt', ml='മാറ്റമില്ലാത്ത മങ്ങിയ കാഴ്ച, കാഴ്ചയുടെ കോശങ്ങൾ പെട്ടെന്ന് ശ്രദ്ധിക്കാതെയാകും.', l1='മാറ്റമില്ലാത്ത കാഴ്ച', l2='കോശങ്ങൾ ശ്രദ്ധിക്കില്ല', col=COL_O),
 dict(id='n2', sc='fill', ml='അപ്പോൾ തലച്ചോർ, ആ സ്ഥലം ചുറ്റുമുള്ള ചാരനിറം കൊണ്ട് നിറയ്ക്കും.', l1='തലച്ചോർ ചാരനിറം', l2='കൊണ്ട് നിറയ്ക്കുന്നു', col=COL_B),
 dict(id='n3', sc='blink', ml='കണ്ണ് ചിമ്മിയാൽ, കാഴ്ച പുതുതാകും. നിറങ്ങൾ തിരിച്ചു വരും.', l1='കണ്ണ് ചിമ്മിയാൽ', l2='നിറങ്ങൾ തിരിച്ചു വരും', col=COL_G),
 dict(id='n4', sc='name', ml='ഇതിന്റെ പേരാണ്, ട്രോക്സ്ലർ ഇഫക്റ്റ്. ആയിരത്തി എണ്ണൂറ്റി നാലിൽ കണ്ടെത്തിയത്.', l1='ഇതിന്റെ പേര്', l2='ട്രോക്സ്ലർ ഇഫക്റ്റ്', col=COL_Y),
 dict(id='e1', sc='end1', ml='നിങ്ങൾക്ക് നിറങ്ങൾ മാഞ്ഞോ? കമന്റിൽ പറയൂ!', l1='നിങ്ങൾക്ക് മാഞ്ഞോ?', l2='കമന്റിൽ പറയൂ!', col=COL_G),
 dict(id='e2', sc='share', ml='കൂട്ടുകാർക്കും അയച്ചു കൊടുക്കൂ!', l1='കൂട്ടുകാർക്കും', l2='അയച്ചു കൊടുക്കൂ!', col=COL_O),
 dict(id='e3', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', l1='കൂടുതൽ രഹസ്യങ്ങൾക്ക്', l2='ഫോളോ ചെയ്യൂ!', col=COL_Y, post=0.8),
]
STILL = ('stare', 'back')

def draw_factory(tl):
    cd0 = tl.cd0
    def draw(ctx, t):
        i = 0
        for j, b in enumerate(tl.beats):
            if t >= b['t0'] - 0.12: i = j
        b = tl.beats[i]; t0, t1 = b['t0'], b['t1']; sc = b['sc']
        still = sc in STILL or (sc == 'show' and b['id'] == 's3' and t > t1)
        z = 1.0 if still else 1.0 + 0.07*(1 - sprog(t, t0 - 0.12, 0.35)) + 0.025*prog(t, t0, max(1, t1 - t0 + 0.5))
        ctx.save(); ctx.translate(W/2, H*0.45); ctx.scale(z, z); ctx.translate(-W/2, -H*0.45)
        if sc == 'hook':
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.35)
            T.kid(ctx, 290, T.FEET, 0.85, t, aR=0.9, mood='wow')
            p = back(prog(t, t0 + 0.2, 0.4))
            if p > 0.02: pic(ctx, 560, 560, 0.44*p, fade=0.5 + 0.5*math.sin(t*2.2) if t > t0 + 1.2 else 0.0)
            otext(ctx, '?', 780, 1080 + 12*math.sin(t*4), 170, '#ffd23f', alpha=prog(t, t0 + 0.6, 0.2))
            sparkles(ctx, t, ymin=480, ymax=1250)
        elif sc == 'show':
            dark(ctx); pic(ctx)
            if b['id'] == 's2':
                p = prog(t, t0 + 0.8, 0.3)
                ctx.set_source_rgba(1, 0.85, 0.2, p); ctx.set_line_width(9)
                ctx.arc(CX, CY, 48 + 8*math.sin(t*8), 0, 2*math.pi); ctx.stroke()
                tag(ctx, CX, CY + 130, 'ഇവിടെ മാത്രം നോക്കൂ', p, col='#ffd23f')
                badge(ctx, 540, 1460, b['badge'], prog(t, t0 + 0.2, 0.35), col='#e2362c')
            else:
                a = back(prog(t, t0 + 0.2, 0.4))
                if a > 0.12: T.countdown(ctx, 540, 1422, 64*a, t, t, label=None)
                badge(ctx, 860, 1430, b['badge'], prog(t, t0 + 0.2, 0.35), col='#e2362c')
        elif sc == 'stare':
            dark(ctx); pic(ctx)
            T.countdown(ctx, 540, 1422, 64, t, cd0)
        elif sc == 'back':
            dark(ctx); pic(ctx)
            if b['id'] == 'g1': tag(ctx, 540, 1440, 'കണ്ണ് ചിമ്മൂ!', prog(t, t0 + 0.2, 0.3), col='#ffffff', bg='#2fa86a', size=48)
            if b['id'] == 'g2': tag(ctx, 540, 1440, 'ചിത്രം 100% അതുപോലെ', prog(t, t0 + 1.0, 0.3), col='#ffffff', bg='#333344', size=44)
        elif sc == 'adapt': adapt_scene(ctx, t, t0)
        elif sc == 'fill': fill_scene(ctx, t, t0)
        elif sc == 'blink': blink_scene(ctx, t, t0)
        elif sc == 'name': name_scene(ctx, t, t0)
        elif sc in ('end1', 'share'):
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.3)
            T.kid(ctx, 540, T.FEET, 1.0, t, aR=0.9 + 0.1*math.sin(t*3), mood='smile' if sc == 'end1' else 'wow')
            if sc == 'end1': comment_box(ctx, 1230, ['മാ', 'മാഞ്ഞു', 'മാഞ്ഞു!'], t, t0)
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
        if b['sc'] in ('adapt', 'name', 'fill'): sfx.append((b['t0'] + 0.5, 'pop', 0.5))
        if b['sc'] == 'end1':
            for k in range(6): sfx.append((b['t0'] + 0.35 + k*0.25, 'tick', 0.25))
        if b['sc'] == 'follow': sfx.append((b['t0'] + 2.4, 'pop', 0.6))
    for k in range(int(CD)):
        sfx.append((cd0 + k, 'tick', 0.2 if k < 15 else 0.4))
    sfx.append((cd0 + CD, 'right', 0.5))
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
                surf.write_to_png(f'{OUT}/x{k:02d}.png'); k += 1
    elif 'render' in sys.argv:
        aud = f'{OUT}/{NAME}.wav'; T.build_mix(aud, tl, sfx_list(tl), total)
        wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
