"""9:16 STORY RIDDLE Short for Kandupidi (5 Dec 2026, run C).
Riddle: rainy night in Kochi, Rahul and his father slip off their scooter. Father (small leg injury) is in Ward 5.
Rahul needs an operation; the top surgeon walks in and says "I can't operate, he is MY SON!". The surgeon is not lying,
Rahul has only one father, no stepfather, not adopted. How?
ANSWER (hidden): the surgeon is Rahul's MOTHER (surgeon_verify.py).  The surgeon is drawn gender-neutral: scrubs,
cap and mask, eyes only, never a name or pronoun.  rain_short.py look.  python3 surgeon_short.py stills [fake] | render"""
import sys, math, os, random, cairo
sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/ml')
import beard_short as B
import money as M
import money_short as MS
import change_short as CS          # clean bed (high-passed, 21 dB under voice) + -15 LUFS mix
import rain_short as RS
import wd
from wd import text, text_w, caption, pill
from pz import NARR, Timeline, clamp, prog, sprog, back, hexc, rrect, lerp
W, H = 1080, 1920
GROUND = 1100
STORY = NARR
OUT = '/home/claude/money/outs_surgeon'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_The_Surgeon_Said_My_Son_Mini'
grad, palm, bokeh, sunburst, chip, nosign, glowq, sweat, cheeks = B.grad, B.palm, B.bokeh, B.sunburst, B.chip, B.nosign, B.glowq, B.sweat, B.cheeks
SCRUB, SCRUB_D = '#2f9a8a', '#1f6e64'
RAHUL = ('#3a78d8', '#2b3550')
DAD = ('#e07a3a', '#f4f1e8')
NURSE = ('#e98bb0', '#e98bb0')

# ------------------------------------------------------------------ props
def scooter(ctx, x, y, s, ang=0.0, col='#d9283b'):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    for wx in (-150, 150):
        ctx.arc(wx, -50, 50, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1a1a22')); ctx.fill()
        ctx.arc(wx, -50, 22, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#9aa0aa')); ctx.fill()
    ctx.move_to(-200, -90); ctx.curve_to(-200, -190, -40, -190, -10, -120); ctx.line_to(110, -120); ctx.line_to(150, -100)
    ctx.line_to(140, -60); ctx.line_to(-190, -60); ctx.close_path(); ctx.set_source(grad(ctx, -190, -60, col, '#8a1a22')); ctx.fill()
    rrect(ctx, -170, -200, 150, 34, 14); ctx.set_source_rgba(*hexc('#2b2622')); ctx.fill()           # seat
    ctx.move_to(120, -120); ctx.line_to(170, -260); ctx.set_source_rgba(*hexc('#3a3a44')); ctx.set_line_width(16); ctx.stroke()
    ctx.move_to(140, -270); ctx.line_to(210, -260); ctx.set_line_width(12); ctx.stroke()            # handlebar
    ctx.arc(190, -235, 18, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff2a0')); ctx.fill()        # headlamp
    ctx.restore()

def helmet(ctx, x, y, s, rot=0.0, col='#ffd23f'):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.arc(0, 0, 60, math.pi, 2*math.pi); ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ctx.rectangle(-60, -6, 120, 14); ctx.set_source_rgba(*hexc('#2b2622')); ctx.fill()
    ctx.restore()

def night_road():
    if 'nr' in RS._bg: return RS._bg['nr']
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ctx.set_source_surface(RS.rain_bg()); ctx.paint()
    ctx.set_source_rgba(0.03, 0.04, 0.16, 0.55); ctx.paint()
    for lx in (180, 900):     # street lamps
        ctx.rectangle(lx - 8, 560, 16, 540); ctx.set_source_rgba(*hexc('#2a2a33')); ctx.fill()
        g = cairo.RadialGradient(lx, 570, 10, lx, 570, 260); g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.6); g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
        ctx.set_source(g); ctx.arc(lx, 570, 260, 0, 2*math.pi); ctx.fill()
        ctx.arc(lx, 570, 20, 0, 2*math.pi); ctx.set_source_rgba(1, 0.95, 0.75, 1); ctx.fill()
    RS._bg['nr'] = surf
    return surf

def sling(ctx, x, y, s, face=1):
    """white arm sling on a M.person chest (feet at x,y)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, -340); ctx.line_to(55, -230); ctx.line_to(-55, -220); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
    rrect(ctx, -70, -260, 120, 46, 18); ctx.set_source_rgba(*hexc('#f4e7c8')); ctx.fill()
    ctx.restore()

def hospital(ctx, t):
    ctx.set_source(grad(ctx, 0, 1000, '#0d1440', '#2a2a5a')); ctx.paint()
    rnd = random.Random(5)
    for k in range(60): ctx.arc(rnd.uniform(0, W), rnd.uniform(0, 500), rnd.uniform(1.5, 3.5), 0, 2*math.pi); ctx.set_source_rgba(1, 1, .9, rnd.uniform(.3, .8)); ctx.fill()
    ctx.rectangle(120, 340, 840, 760); ctx.set_source(grad(ctx, 340, 1100, '#e8eef4', '#b8c4d4')); ctx.fill()
    for r in range(4):
        for c in range(5):
            rrect(ctx, 170 + c*160, 520 + r*130, 110, 80, 8); ctx.set_source_rgba(*hexc('#ffe9a8' if (r + c) % 3 else '#6a7a9a')); ctx.fill()
    rrect(ctx, 220, 370, 640, 110, 18); ctx.set_source_rgba(*hexc('#c8202a')); ctx.fill()
    text(ctx, 'CITY HOSPITAL', 600, 448, 62, '#ffffff')
    ctx.rectangle(260 - 14, 395, 28, 60); ctx.rectangle(260 - 30, 411, 60, 28); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ctx.rectangle(0, 1040, W, H); ctx.set_source(grad(ctx, 1040, H, '#3a3a48', '#1e1e28')); ctx.fill()
    RS.rain(ctx, t, a=0.35, n=90)

def ambulance(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -300, -300, 470, 250, 26); ctx.set_source(grad(ctx, -300, -50, '#ffffff', '#d8dde6')); ctx.fill()
    ctx.move_to(170, -230); ctx.line_to(270, -230); ctx.line_to(320, -140); ctx.line_to(320, -50); ctx.line_to(170, -50); ctx.close_path(); ctx.fill()
    ctx.move_to(185, -215); ctx.line_to(260, -215); ctx.line_to(300, -145); ctx.line_to(185, -145); ctx.close_path(); ctx.set_source_rgba(*hexc('#6a8ab8')); ctx.fill()
    ctx.rectangle(-300, -150, 620, 30); ctx.set_source_rgba(*hexc('#d9283b')); ctx.fill()
    ctx.rectangle(-200 - 18, -265, 36, 90); ctx.rectangle(-200 - 45, -238, 90, 36); ctx.set_source_rgba(*hexc('#d9283b')); ctx.fill()
    text(ctx, 'AMBULANCE', 20, -195, 40, '#d9283b')
    on = int(t*6) % 2
    rrect(ctx, -150, -330, 70, 32, 8); ctx.set_source_rgba(*(hexc('#ff2a2a') if on else hexc('#5a1a1a'))); ctx.fill()
    rrect(ctx, -70, -330, 70, 32, 8); ctx.set_source_rgba(*(hexc('#2a6aff') if not on else hexc('#1a2a5a'))); ctx.fill()
    for wx in (-180, 200):
        ctx.arc(wx, -45, 52, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1a1a22')); ctx.fill()
        ctx.arc(wx, -45, 22, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#9aa0aa')); ctx.fill()
    ctx.restore()
    g = cairo.RadialGradient(x - 110*s, y - 315*s, 5, x - 110*s, y - 315*s, 320*s)
    c = (1, 0.15, 0.15) if on else (0.15, 0.35, 1)
    g.add_color_stop_rgba(0, *c, 0.45); g.add_color_stop_rgba(1, *c, 0); ctx.set_source(g); ctx.paint()

def bed(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -330, -120, 660, 70, 16); ctx.set_source_rgba(*hexc('#f4f6fa')); ctx.fill()
    ctx.rectangle(-330, -60, 660, 24); ctx.set_source_rgba(*hexc('#9aa6b8')); ctx.fill()
    for lx in (-310, 300): ctx.rectangle(lx, -60, 14, 120); ctx.set_source_rgba(*hexc('#7a8698')); ctx.fill()
    rrect(ctx, -350, -230, 30, 230, 10); ctx.set_source_rgba(*hexc('#7a8698')); ctx.fill()
    rrect(ctx, -230, -170, 160, 60, 24); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()     # pillow
    ctx.restore()

def ward(ctx, t, p=1.0):
    ctx.set_source(grad(ctx, 0, H, '#dfeee8', '#b8d4cc')); ctx.paint()
    rrect(ctx, 260, 170, 560, 130, 20); ctx.set_source_rgba(*hexc('#1f6e64')); ctx.fill()
    text(ctx, 'WARD 5', W/2, 265, 84, '#ffffff')
    rrect(ctx, 720, 400, 260, 300, 12); ctx.set_source_rgba(*hexc('#3a4a7a')); ctx.fill()     # window, rainy night
    ctx.save(); rrect(ctx, 730, 410, 240, 280, 8); ctx.clip(); RS.rain(ctx, t, a=0.6, n=40, seed=3); ctx.restore()
    ctx.rectangle(0, 1000, W, H); ctx.set_source(grad(ctx, 1000, H, '#c9d6de', '#a8b6c2')); ctx.fill()
    # drip stand
    ctx.rectangle(140, 480, 10, 560); ctx.set_source_rgba(*hexc('#8a96a8')); ctx.fill()
    rrect(ctx, 110, 470, 70, 110, 14); ctx.set_source_rgba(0.8, 0.9, 1, 0.9); ctx.fill()
    bed(ctx, W/2 + 40, 1000, 1.25)
    # father lying on the bed (rotated paper figure), bandaged leg
    ctx.save(); ctx.translate(900, 800); ctx.rotate(-math.pi/2)
    M.person(ctx, 0, 0, 0.95, DAD[0], DAD[1], False, 0.0, 0.0, 1, None, 0.0)
    ctx.restore()
    ctx.save(); ctx.translate(W/2 + 330, 840)
    rrect(ctx, -170, -60, 150, 70, 30); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    for k in range(4): ctx.move_to(-160 + k*36, -58); ctx.line_to(-150 + k*36, 8); ctx.set_source_rgba(0.75, 0.75, 0.8, 1); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def ot(ctx, t):
    ctx.set_source(grad(ctx, 0, H, '#7fc4b8', '#4a9a8e')); ctx.paint()
    for k in range(8): ctx.rectangle(0, 120 + k*120, W, 4); ctx.set_source_rgba(1, 1, 1, 0.15); ctx.fill()
    # surgical lamp
    ctx.rectangle(W/2 - 8, 0, 16, 200); ctx.set_source_rgba(*hexc('#c8d2dc')); ctx.fill()
    ctx.save(); ctx.translate(W/2, 260); ctx.scale(1, 0.55); ctx.arc(0, 0, 220, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(*hexc('#e8eef4')); ctx.fill()
    for (dx, dy) in ((-110, 0), (0, -40), (110, 0), (-55, 45), (55, 45), (0, 0)):
        ctx.arc(W/2 + dx, 265 + dy*0.6, 30, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fffbe0')); ctx.fill()
    g = cairo.LinearGradient(0, 300, 0, 1000); g.add_color_stop_rgba(0, 1, 1, 0.9, 0.35); g.add_color_stop_rgba(1, 1, 1, 0.9, 0)
    ctx.move_to(W/2 - 180, 300); ctx.line_to(W/2 + 180, 300); ctx.line_to(W/2 + 420, 1000); ctx.line_to(W/2 - 420, 1000); ctx.close_path(); ctx.set_source(g); ctx.fill()
    # OT sign (lit)
    rrect(ctx, 60, 60, 300, 120, 16); ctx.set_source_rgba(*hexc('#2a1010')); ctx.fill()
    on = 0.75 + 0.25*math.sin(t*5)
    text(ctx, 'OPERATION', 210, 112, 40, '#ff4040', alpha=on); text(ctx, 'THEATRE', 210, 160, 40, '#ff4040', alpha=on)
    # monitor
    rrect(ctx, 840, 470, 190, 150, 14); ctx.set_source_rgba(*hexc('#1a2230')); ctx.fill()
    ctx.move_to(860, 560)
    for k in range(17):
        xx = 860 + k*9; yy = 560 - (40 if (k + int(t*8)) % 8 == 4 else 0); ctx.line_to(xx, yy)
    ctx.set_source_rgba(0.3, 1, 0.5, 1); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(925, 620, 20, 480); ctx.set_source_rgba(*hexc('#8a96a8')); ctx.fill()
    ctx.rectangle(0, 1040, W, H); ctx.set_source(grad(ctx, 1040, H, '#cfe0dc', '#a8c0ba')); ctx.fill()

def ot_table(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -300, -150, 600, 60, 16); ctx.set_source_rgba(*hexc('#e8eef4')); ctx.fill()
    ctx.rectangle(-40, -90, 80, 90); ctx.set_source_rgba(*hexc('#7a8698')); ctx.fill()
    rrect(ctx, -160, -10, 320, 26, 10); ctx.fill()
    ctx.restore()

def surgeon(ctx, x, y, s, t, talk=0.0, face=-1):
    """gender-neutral surgeon: green scrubs, cap over all hair, mask over mouth (eyes only)."""
    M.person(ctx, x, y, s, SCRUB, SCRUB_D, False, 0.0, 0.0, face, None, t)
    bob = 3*math.sin(t*3 + x)
    ctx.save(); ctx.translate(x, y + bob*s); ctx.scale(s, s)
    hy = -430
    ctx.move_to(-70, hy - 2); ctx.curve_to(-74, hy - 96, 74, hy - 96, 70, hy - 2); ctx.curve_to(40, hy - 30, -40, hy - 30, -70, hy - 2)
    ctx.close_path(); ctx.set_source(grad(ctx, hy - 90, hy, '#3fb0a0', SCRUB_D)); ctx.fill()                # cap
    for k in range(5): ctx.arc(-48 + k*24, hy - 52, 5, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    ctx.move_to(-62, hy + 6); ctx.curve_to(-50, hy + 70 + 8*talk, 50, hy + 70 + 8*talk, 62, hy + 6); ctx.close_path()
    ctx.set_source_rgba(*hexc('#bfe4f0')); ctx.fill()                                                     # mask
    for k in range(3): ctx.move_to(-48, hy + 18 + k*12); ctx.line_to(48, hy + 18 + k*12)
    ctx.set_source_rgba(0.5, 0.7, 0.8, 0.8); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(-62, hy + 10); ctx.line_to(-70, hy - 18); ctx.move_to(62, hy + 10); ctx.line_to(70, hy - 18)
    ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def door_glow(ctx, x, y, w, h, p):
    if p <= 0: return
    rrect(ctx, x - w/2, y - h, w, h, 10); ctx.set_source_rgba(1, 0.97, 0.85, 0.9*p); ctx.fill()

def mini_card(ctx, x, y, p, label, sub):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    rrect(ctx, -260, -110, 520, 220, 26); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    rrect(ctx, -260, -120, 520, 220, 26); ctx.set_source_rgba(*hexc('#ffffff')); ctx.fill()
    rrect(ctx, -260, -120, 520, 80, 26); ctx.set_source_rgba(*hexc('#1f6e64')); ctx.fill()
    text(ctx, label, 0, -62, 50, '#ffffff'); text(ctx, sub, 0, 40, 46, '#2b2622')
    ctx.restore()

# ------------------------------------------------------------------ beats
BEATS = [
 dict(id='h1', sc='road', ml='ബുദ്ധിയുള്ളവർ മാത്രം ഇത് കാണുക!', en='Only people with *brains* should watch this!'),
 dict(id='s1', sc='slip', ml='രാത്രി, കൊച്ചിയിൽ. രാഹുലും അച്ഛനും പോയ സ്കൂട്ടർ, മഴയത്ത് തെന്നി വീണു.',
      en='A rainy night in *Kochi.* *Rahul* and his *father* slip off their *scooter.*'),
 dict(id='s2', sc='hosp', ml='ആംബുലൻസിൽ ആശുപത്രിയിൽ എത്തി. അച്ഛന് കാലിൽ ചെറിയ പരിക്ക്, അഞ്ചാം വാർഡിൽ.',
      en='*Ambulance* to hospital. *Father:* small leg injury, *WARD 5.*'),
 dict(id='s3', sc='ot', ml='രാഹുലിന്റെ കൈ ഒടിഞ്ഞു, ഓപ്പറേഷൻ വേണം. ഏറ്റവും വലിയ സർജൻ വന്നു.',
      en='*Rahul\'s* arm is *broken.* Needs an *operation.* The top *surgeon* walks in.'),
 dict(id='s4', sc='surgeon', ml='രാഹുലിനെ കണ്ടതും സർജൻ പറഞ്ഞു. എനിക്ക് ഓപ്പറേഷൻ ചെയ്യാൻ പറ്റില്ല, ഇവൻ എന്റെ മകനാണ്!',
      en='The surgeon says: *"I can\'t operate. He is MY SON!"*'),
 dict(id='s5', sc='shock', ml='നേഴ്സ് ഞെട്ടിപ്പോയി! രാഹുലിന്റെ അച്ഛൻ, അഞ്ചാം വാർഡിൽ കിടക്കുകയല്ലേ!',
      en='The *nurse* is *shocked!* Rahul\'s *father* is lying in *WARD 5!*'),
 dict(id='s6', sc='no', ml='സർജൻ കള്ളം പറയുന്നില്ല. രാഹുലിന് ഒരു അച്ഛൻ മാത്രം. രണ്ടാനച്ഛനില്ല, ദത്തെടുത്തതുമല്ല.',
      en='The surgeon is *not lying.* Rahul has only *ONE father.* No *stepfather.* Not *adopted.*'),
 dict(id='q1', sc='night', ml='അപ്പോൾ, ഇത് എങ്ങനെ സാധിക്കും?', en='So how is this *possible?*', pre=0.3),
 dict(id='th', sc='think', ml='ഉത്തരം ആലോചിക്കൂ!', en='Think about the *answer...*', post=4.3),
 dict(id='c1', sc='cta', ml='നിങ്ങളുടെ ഉത്തരം കമന്റിൽ ടൈപ്പ് ചെയ്യൂ!', en='Type *ANSWER* in the comments!'),
 dict(id='c2', sc='share', ml='ബുദ്ധിമാനായ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ!', en='Send this to your *smartest* friend!'),
 dict(id='c3', sc='follow', ml='കൂടുതൽ കടങ്കഥകൾക്കായി ഫോളോ ചെയ്യൂ!', en='*Follow* for more mysteries!', post=1.6),
]

def draw_factory(tl):
    def draw(ctx, t):
        i = 0
        for j, b in enumerate(tl.beats):
            if t >= b['t0'] - 0.12: i = j
        b = tl.beats[i]; t0, t1 = b['t0'], b['t1']; sc = b['sc']; d = t1 - t0
        z = 1.0 + 0.07*(1 - sprog(t, t0-0.12, 0.35)) + 0.02*prog(t, t0, d+0.5)
        ctx.save(); ctx.translate(W/2, H*0.42); ctx.scale(z, z); ctx.translate(-W/2, -H*0.42)
        if sc == 'road':
            ctx.set_source_surface(B.bg('road')); ctx.paint(); bokeh(ctx, t)
            MS.bulb(ctx, W/2, 420, prog(t, t0+0.1, 0.4), t)
            for k, (qx, qy) in enumerate(((150, 360), (930, 340), (200, 760), (880, 760))):
                text(ctx, '?', qx, qy + 12*math.sin(t*4+k), 130, '#ffffff', alpha=prog(t, t0+0.3+k*0.1, 0.2))
        elif sc == 'slip':
            ctx.set_source_surface(night_road()); ctx.paint()
            half = t0 + d*0.5
            if t < half:   # riding in
                p = sprog(t, t0, d*0.5)
                x = lerp(-250, 560, p)
                M.person(ctx, x - 40, 1010, 0.8, DAD[0], DAD[1], False, 0, 0.6, 1, None, t)
                M.person(ctx, x - 150, 1000, 0.62, RAHUL[0], RAHUL[1], False, 0, 0.0, 1, None, t)
                helmet(ctx, x - 40, 1010 - 400*0.8 - 40, 0.8); helmet(ctx, x - 150, 1000 - 400*0.62 - 30, 0.62, col='#ffffff')
                scooter(ctx, x, 1030, 1.0)
            else:
                q = sprog(t, half, 0.35)
                scooter(ctx, 620, 1040, 1.0, ang=lerp(0, 1.25, q))
                helmet(ctx, lerp(560, 860, q), lerp(700, 1040, q), 0.8, rot=q*5)
                M.person(ctx, 330, 1060, 0.95, DAD[0], DAD[1], False, 0.3, 0.0, 1, 'Father', t)
                M.person(ctx, 520, 1060, 0.78, RAHUL[0], RAHUL[1], False, 0.3, 0.0, 1, 'Rahul', t)
                for k in range(3):
                    text(ctx, '*', 760 + k*60, 860 + 15*math.sin(t*8+k), 70, '#ffd23f', alpha=q)
                chip(ctx, 790, 760, 'SLIP!', prog(t, half+0.05, 0.3), '#d9283b', size=64)
            RS.rain(ctx, t, a=0.5); RS.splashes(ctx, t, GROUND, H - 60)
            MS.sign(ctx, W/2, 250, 'KOCHI', prog(t, t0+0.3, 0.35))
        elif sc == 'hosp':
            if t < t0 + d*0.45:
                hospital(ctx, t)
                p = sprog(t, t0, 1.2)
                ambulance(ctx, lerp(1400, 560, p), 1080, 1.1, t)
            else:
                ward(ctx, t)
                mini_card(ctx, W/2, 520, prog(t, t0 + d*0.62, 0.35), 'FATHER', 'Small leg injury')
        elif sc == 'ot':
            ot(ctx, t)
            ot_table(ctx, 430, 1080, 1.1)
            M.person(ctx, 430, 1060, 0.95, RAHUL[0], RAHUL[1], False, 0.0, 0.0, 1, 'Rahul', t)
            sling(ctx, 430, 1060, 0.95)
            chip(ctx, 250, 600, 'BROKEN ARM', prog(t, t0 + 0.5, 0.3), '#d9283b', size=48)
            door_glow(ctx, 860, 1060, 260, 560, 1.0)
            if t > t0 + d*0.55:
                p = sprog(t, t0 + d*0.55, 0.9)
                ctx.save(); ctx.rectangle(730, 400, 1000, 700); ctx.clip()
                surgeon(ctx, lerp(1080, 850, p), 1060, 1.0, t); ctx.restore()
                chip(ctx, 820, 330, 'TOP SURGEON', prog(t, t0 + d*0.7, 0.3), '#1f6e64', size=50)
        elif sc == 'surgeon':
            ot(ctx, t); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.paint()
            sunburst(ctx, W/2, 760, t*2, '#bff5e8', '#7fc4b8', a=0.35)
            surgeon(ctx, W/2, 2150, 3.0, t, talk=0.5 + 0.5*math.sin(t*14), face=-1)
            M.bubble(ctx, W/2, 250, "I can't operate. He is MY SON!", prog(t, t0 + d*0.45, 0.3), size=46)
        elif sc == 'shock':
            ot(ctx, t)
            ctx.save(); zz = 1 + 0.2*sprog(t, t0, 0.5); ctx.translate(W/2, 1060); ctx.scale(zz, zz); ctx.translate(-W/2, -1060)
            sunburst(ctx, W/2, 640, t*3, '#ffcf5a', '#ff8a3c', a=0.35)
            M.person(ctx, W/2, 1300, 1.5, NURSE[0], NURSE[1], True, 0.9, 0.0, 1, None, t)
            cheeks(ctx, W/2, 1300, 1.5, 1); ctx.restore()
            sweat(ctx, W/2 + 160, 520, prog(t, t0+0.5, 1.2))
            for k, (qx, qy) in enumerate(((180, 330), (900, 330))):
                text(ctx, '!' if k == 0 else '?', qx, qy + 10*math.sin(t*6+k), 170, '#2b2622', alpha=prog(t, t0+0.2, 0.2))
            mini_card(ctx, W/2, 340, prog(t, t0 + d*0.5, 0.35), 'WARD 5', "Rahul's father")
        elif sc == 'no':
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.9, 1))
            pill(ctx, W/2, 200, 700, 100, '#1f6e64', 'SURGEON: NOT LYING', size=50, p=prog(t, t0 + 0.1, 0.3))
            pill(ctx, W/2, 360, 700, 100, '#1f4fa8', 'ONLY 1 FATHER', size=54, p=prog(t, t0 + d*0.3, 0.3))
            for k, (lab, yy) in enumerate((('STEPFATHER', 610), ('ADOPTED', 860))):
                tv = d*(0.55 + k*0.2)
                chip(ctx, W/2, yy, lab, prog(t, t0 + tv, 0.3), '#5a4a8a', size=68)
                nosign(ctx, W/2, yy, 120, prog(t, t0 + tv + 0.4, 0.3))
        elif sc == 'night':
            ctx.set_source_surface(B.bg('night')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.8, 1))
            glowq(ctx, W/2, 780, t, prog(t, t0+0.1, 0.45))
        elif sc == 'think':
            ctx.set_source_surface(B.bg('night')); ctx.paint(); ctx.set_source_rgba(0.03, 0.03, 0.1, 0.4); ctx.paint()
            M.bubble(ctx, W/2, 260, 'Father in Ward 5. Who is the surgeon?', 1.0, size=40)
            M.clock5(ctx, W/2, 660, t, b['t1'] + 0.1, r=170)
            pill(ctx, W/2, 980, 640, 96, '#d9483b', 'THINK...', size=54, p=prog(t, t0, 0.3))
        elif sc in ('cta', 'follow'):
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.9, 0.7, 1))
            B.brain(ctx, W/2, 250, 0.9, t)
            MS.comment_box(ctx, 430, 'ANSWER', t, tl.by['c1']['t0'])
            if sc == 'follow':
                MS.follow_btn(ctx, W/2, 860, t, following=(t - t0) > 2.4)
                text(ctx, 'MORE MYSTERIES DAILY', W/2, 1040, 60, '#ffd23f')
            else:
                pill(ctx, W/2, 830, 760, 96, '#2fa86a', 'ANSWER in the comments!', size=46, p=prog(t, t0+0.2, 0.3))
        elif sc == 'share':
            ctx.set_source_surface(B.bg('road')); ctx.paint(); bokeh(ctx, t)
            for x, (sh, lo), fem in ((300, ('#2fa86a', '#ffd23f'), True), (780, ('#e07a3a', '#f4f1e8'), False)):
                face = 1 if x < W/2 else -1
                M.person(ctx, x, GROUND - 10, 1.1, sh, lo, fem, 0, 0.0, face, None, t); cheeks(ctx, x, GROUND - 10, 1.1, face)
            M.bubble(ctx, W/2, 360, 'Send this to your smartest friend!', prog(t, t0, 0.3), size=40)
            for k, x in enumerate((300, 780)): text(ctx, '?', x, 520 + 10*math.sin(t*5+k), 120, '#ffd23f', alpha=prog(t, t0+0.4, 0.2))
        ctx.restore()
        fl = 1 - prog(t, t0 - 0.12, 0.12)
        if 0 < fl < 1 and i: ctx.set_source_rgba(1, 1, 1, 0.25*fl); ctx.paint()
        if b.get('en'):
            for dx, dy in ((-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3), (-3, 3), (3, -3)):
                ctx.save(); ctx.translate(dx, dy); B._shadow_caption(ctx, b, t); ctx.restore()
            caption(ctx, b['en'], t, t0, t1, y=1200, size=66, maxw=980)
    return draw

def sfx_list(tl):
    sfx = []
    for i, b in enumerate(tl.beats):
        t0, d = b['t0'], b['t1'] - b['t0']
        if i: sfx.append((t0-0.12, 'whoosh', 0.5))
        if b['id'] == 'h1': sfx.append((t0+0.15, 'pop', 0.8))
        if b['sc'] == 'slip': sfx.append((t0+0.3, 'pop', 0.5)); sfx.append((t0+d*0.5, 'thud', 0.6)); sfx.append((t0+d*0.5+0.05, 'wrong', 0.3))
        if b['sc'] == 'hosp': sfx.append((t0+d*0.45, 'whoosh', 0.4)); sfx.append((t0+d*0.62, 'pop', 0.6))
        if b['sc'] == 'ot': sfx.append((t0+0.5, 'pop', 0.5)); sfx.append((t0+d*0.7, 'pop', 0.5))
        if b['sc'] == 'surgeon': sfx.append((t0+d*0.45, 'thud', 0.7))
        if b['sc'] == 'shock': sfx.append((t0+0.05, 'thud', 0.8)); sfx.append((t0+d*0.5, 'pop', 0.6))
        if b['sc'] == 'no':
            sfx.append((t0+0.1, 'pop', 0.5)); sfx.append((t0+d*0.3, 'pop', 0.5))
            for k in range(2): sfx.append((t0+d*(0.55+k*0.2)+0.4, 'wrong', 0.4))
        if b['sc'] == 'night': sfx.append((t0+0.1, 'thud', 0.6))
        if b['sc'] == 'think':
            for k in range(5): sfx.append((b['t1']+0.1+k, 'tick', 0.6))
        if b['sc'] == 'cta':
            for k in range(6): sfx.append((t0+0.3+k*0.2, 'tick', 0.25))
        if b['sc'] == 'follow': sfx.append((t0+2.4, 'right', 0.5))
    return sfx

if __name__ == '__main__':
    if 'fake' in sys.argv:
        class FT: pass
        tl = FT(); tl.beats = []; tt = 0.15; tl.by = {}
        for b in BEATS:
            b = dict(b); d = 1.2 + len(b['en'].split())*0.33 + b.get('post', 0)
            b['t0'], b['t1'] = tt, tt + d; tt += d + 0.1; tl.beats.append(b); tl.by[b['id']] = b
        tl.end = tt
    else:
        tl = Timeline(BEATS, lead=0.15, gap=0.2, think=0, spk=STORY)
    total = tl.end + 0.4
    draw = draw_factory(tl)
    print('TOTAL', round(total, 1))
    if 'stills' in sys.argv:
        k = 0
        for b in tl.beats:
            for tt in ((b['t0'] + 0.9, b['t0'] + (b['t1']-b['t0'])*0.6, b['t1'] - 0.05) if b['sc'] != 'think' else (b['t1'] + 2.0,)):
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); draw(ctx, tt)
                surf.write_to_png(f'{OUT}/s{k:02d}.png'); k += 1
    else:
        aud = f'{OUT}/{NAME}.wav'; CS.build_mix(aud, tl, sfx_list(tl), total)
        v, bed_ = CS.STEMS
        import numpy as np
        act = np.abs(v) > 1e-3
        print('voice/bed dB', round(20*np.log10(np.sqrt(np.mean(v[act]**2))/np.sqrt(np.mean(bed_**2))), 1))
        wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
