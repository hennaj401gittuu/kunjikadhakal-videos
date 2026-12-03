"""9:16 TRY IT Short for Kandupidi: this RED DOT will DISAPPEAR (blind spot / optic disc).
Close the LEFT eye, look ONLY at the + on the left with the RIGHT eye, slowly move the phone closer/farther:
at ~15-25 cm the red dot on the right falls on the optic disc (no photoreceptors) and vanishes.
Round 2: a black line with a gap at the dot position looks whole -> the brain fills in.
Test card stays perfectly still during the test (no zoom/flash).  python3 blindspot_short.py stills | render"""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/tryit'); sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/money')
import tryit_short as T
import wd
from wd import text, pill
from pz import clamp, prog, sprog, back, hexc, rrect, lerp, smooth
W, H = 1080, 1920
NAME = 'KP_This_Red_Dot_Will_Disappear_Mini'
OUT = T.OUT
T.CD_LEN = 15.0
CD = 15.0
grad, otext, badge, tag, check, sparkles = T.grad, T.otext, T.badge, T.tag, T.check, T.sparkles
CROSS = (170, 980)
DOT = (910, 980)

# ------------------------------------------------------------------ the test card
def card(ctx, mode='dot', hl=0.0, t=0.0, alpha=1.0, fill=0.0):
    ctx.set_source_rgba(*hexc('#f6f4ee')); ctx.rectangle(0, 0, W, H); ctx.fill()
    # cross
    ctx.set_source_rgba(0.05, 0.05, 0.08, alpha)
    ctx.rectangle(CROSS[0] - 48, CROSS[1] - 11, 96, 22); ctx.fill()
    ctx.rectangle(CROSS[0] - 11, CROSS[1] - 48, 22, 96); ctx.fill()
    if mode == 'dot':
        ctx.arc(DOT[0], DOT[1], 46, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e8231c', alpha)); ctx.fill()
    elif mode == 'line':
        ctx.set_source_rgba(0.05, 0.05, 0.08, alpha)
        ctx.rectangle(560, DOT[1] - 12, DOT[0] - 45 - 560, 24); ctx.fill()
        ctx.rectangle(DOT[0] + 45, DOT[1] - 12, W - DOT[0] - 45, 24); ctx.fill()
        if fill > 0:
            ctx.set_source_rgba(0.05, 0.05, 0.08, fill); ctx.rectangle(DOT[0] - 46, DOT[1] - 12, 92, 24); ctx.fill()
    if hl > 0:
        ctx.set_source_rgba(1, 0.75, 0.1, hl); ctx.set_line_width(10)
        ctx.arc(CROSS[0], CROSS[1], 95 + 8*math.sin(t*8), 0, 2*math.pi); ctx.stroke()

def dark(ctx, c0='#14122a', c1='#2a1a50'):
    ctx.set_source(grad(0, H, c0, c1)); ctx.paint()

def eye(ctx, x, y, s, t, closed=0.0, look=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, 0.62); ctx.arc(0, 0, 200, 0, 2*math.pi); ctx.restore()
    g = cairo.RadialGradient(-40, -40, 20, 0, 0, 210); g.add_color_stop_rgba(0, 1, 1, 1, 1); g.add_color_stop_rgba(1, 0.82, 0.84, 0.9, 1)
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#2b1a12')); ctx.set_line_width(10); ctx.stroke()
    ctx.save(); ctx.scale(1, 0.62); ctx.arc(0, 0, 200, 0, 2*math.pi); ctx.restore(); ctx.save(); ctx.clip()
    ox = look*60
    ctx.arc(ox, 0, 100, 0, 2*math.pi); g = cairo.RadialGradient(ox, 0, 30, ox, 0, 100); g.add_color_stop_rgba(0, *hexc('#7a4a22')); g.add_color_stop_rgba(1, *hexc('#3a2210'))
    ctx.set_source(g); ctx.fill()
    ctx.arc(ox, 0, 45, 0, 2*math.pi); ctx.set_source_rgba(0.03, 0.03, 0.05, 1); ctx.fill()
    ctx.arc(ox - 30, -32, 18, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
    if closed > 0:
        ctx.rectangle(-210, -140, 420, 280*closed + 2); ctx.set_source(grad(-140, 140, '#e8a878', '#c9845a')); ctx.fill()
        if closed > 0.95:
            ctx.set_source_rgba(*hexc('#2b1a12')); ctx.set_line_width(10)
            ctx.move_to(-190, 40); ctx.curve_to(-80, 120, 80, 120, 190, 40); ctx.stroke()
            for k in range(5):
                xx = -120 + k*60; ctx.move_to(xx, 95); ctx.line_to(xx - 10, 140); ctx.stroke()
    ctx.restore()
    ctx.restore()

def palm_hand(ctx, x, y, s, p):
    """open palm covering (beige rounded hand)"""
    if p <= 0: return
    ctx.save(); ctx.translate(x, y + (1 - smooth(p))*500); ctx.scale(s, s)
    skin = grad(-150, 200, '#f2bf92', '#d89466')
    for k, (fx, fl) in enumerate(((-105, 150), (-38, 190), (30, 200), (96, 170))):
        rrect(ctx, fx - 30, -fl - 40, 60, fl + 60, 30); ctx.set_source(skin); ctx.fill()
    ctx.save(); ctx.translate(-150, 60); ctx.rotate(-0.7); rrect(ctx, -30, -120, 60, 150, 30); ctx.set_source(skin); ctx.fill(); ctx.restore()
    rrect(ctx, -140, -40, 280, 260, 80); ctx.set_source(skin); ctx.fill()
    ctx.restore()

def phone(ctx, x, y, s, mode='dot'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -110, -200, 220, 400, 30); ctx.set_source_rgba(*hexc('#1d1d24')); ctx.fill()
    ctx.save(); ctx.translate(-95, -180); ctx.scale(190/W, 360/H)
    ctx.rectangle(0, 0, W, H); ctx.clip(); card(ctx, mode); ctx.restore()
    ctx.restore()

def eyeball(ctx, x, y, s, t, p_nerve=1.0, p_ring=0.0, p_rays=0.0):
    """side cross-section of an eye: light enters on the left, retina on the back wall, optic nerve leaves at the back"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # optic nerve
    if p_nerve > 0:
        ctx.save(); ctx.rotate(0.25)
        ctx.rectangle(150, -42, 320*smooth(p_nerve), 84); ctx.set_source(grad(-42, 42, '#ffd86a', '#e0a020')); ctx.fill()
        ctx.restore()
    ctx.arc(0, 0, 240, 0, 2*math.pi); g = cairo.RadialGradient(-60, -60, 40, 0, 0, 250)
    g.add_color_stop_rgba(0, 1, 1, 1, 1); g.add_color_stop_rgba(1, 0.86, 0.86, 0.92, 1); ctx.set_source(g); ctx.fill()
    # retina (pink back wall)
    ctx.set_line_width(26); ctx.set_source_rgba(*hexc('#ff6f9a')); ctx.arc(0, 0, 222, -1.9, 1.9); ctx.stroke()
    # light cells dots on the retina, except at the disc
    for k in range(40):
        a = -1.85 + k*3.7/39
        if abs(a - 0.25) < 0.12: continue
        ctx.arc(222*math.cos(a), 222*math.sin(a), 6, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    # disc (where the nerve leaves)
    ctx.arc(222*math.cos(0.25), 222*math.sin(0.25), 26, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f2c040')); ctx.fill()
    # iris + lens at the front (left)
    ctx.set_line_width(18); ctx.set_source_rgba(*hexc('#5a3418')); ctx.arc(0, 0, 238, math.pi - 0.45, math.pi - 0.22); ctx.stroke(); ctx.arc(0, 0, 238, math.pi + 0.22, math.pi + 0.45); ctx.stroke()
    ctx.save(); ctx.translate(-195, 0); ctx.scale(0.45, 1); ctx.arc(0, 0, 70, 0, 2*math.pi); ctx.restore()
    ctx.set_source_rgba(0.75, 0.9, 1, 0.9); ctx.fill()
    ctx.set_source_rgba(0.1, 0.1, 0.15, 1); ctx.set_line_width(8); ctx.arc(0, 0, 240, 0, 2*math.pi); ctx.stroke()
    if p_rays > 0:
        tx, ty = 222*math.cos(0.25), 222*math.sin(0.25)
        e = smooth(p_rays)
        ctx.set_line_width(8); ctx.set_source_rgba(1, 0.2, 0.15, 0.9)
        for dy in (-40, 40):
            ctx.move_to(-560, -150 + dy*0.6); ctx.line_to(-195, dy); ctx.line_to(lerp(-195, tx, e), lerp(dy, ty, e)); ctx.stroke()
        ctx.arc(-580, -150, 30, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e8231c')); ctx.fill()
    if p_ring > 0:
        tx, ty = 222*math.cos(0.25), 222*math.sin(0.25)
        ctx.set_source_rgba(1, 0.2, 0.2, p_ring); ctx.set_line_width(12)
        ctx.arc(tx, ty, 60 + 8*math.sin(t*8), 0, 2*math.pi); ctx.stroke()
    ctx.restore()

def arrow2(ctx, x0, x1, y, p, col='#ffd23f'):
    if p <= 0: return
    ctx.set_source_rgba(*hexc(col, p)); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x0 + 30, y); ctx.line_to(x1 - 30, y); ctx.stroke()
    for (xa, d) in ((x0, 1), (x1, -1)):
        ctx.move_to(xa, y); ctx.line_to(xa + d*44, y - 30); ctx.line_to(xa + d*44, y + 30); ctx.close_path(); ctx.fill()

# ------------------------------------------------------------------ beats
COL_O, COL_G, COL_B, COL_R, COL_Y = T.COL_O, T.COL_G, T.COL_B, T.COL_R, T.COL_Y
BEATS = [
 dict(id='h1', sc='hook', ml='ഈ ചുവന്ന പുള്ളി, ഇപ്പോൾ മാഞ്ഞു പോകും! എന്റെ കൂടെ ചെയ്യൂ!', l1='This RED DOT will', l2='DISAPPEAR – try it!', col=COL_R),
 dict(id='s1', sc='cover', ml='സ്റ്റെപ്പ് ഒന്ന്. നിങ്ങളുടെ ഇടത്തെ കണ്ണ്, കൈ കൊണ്ട് പൊത്തൂ.', l1='STEP 1: cover your', l2='LEFT EYE', col=COL_G, badge='STEP 1'),
 dict(id='s2', sc='look', ml='സ്റ്റെപ്പ് രണ്ട്. വലത്തെ കണ്ണു കൊണ്ട്, ഈ പ്ലസിൽ മാത്രം നോക്കൂ.', l1='STEP 2: RIGHT eye looks', l2='ONLY at the + sign', col=COL_Y, badge='STEP 2'),
 dict(id='s3', sc='phone', ml='സ്റ്റെപ്പ് മൂന്ന്. ഫോൺ പതുക്കെ, മുഖത്തിന് അടുത്തേക്കും, പിന്നെ അകലേക്കും നീക്കൂ.', l1='STEP 3: SLOWLY move the phone', l2='CLOSER and FARTHER', col=COL_B, badge='STEP 3'),
 dict(id='s4', sc='ready', ml='തയ്യാറാണോ? തുടങ്ങാം!', l1='Ready?', l2="LET'S GO!", col=COL_G, cd=True),
 dict(id='c1', sc='test', at=0.2, ml='പ്ലസിൽ നിന്ന് കണ്ണെടുക്കരുത്. ചുവന്ന പുള്ളി നോക്കരുത്.', l1='Keep looking at the +', l2="DON'T look at the dot!", col=COL_Y),
 dict(id='c2', sc='test', at=5.0, ml='ഒരു സ്ഥലത്ത് എത്തുമ്പോൾ, പുള്ളി പെട്ടെന്ന് മാഞ്ഞു പോകും!', l1='At one spot, the dot', l2='will suddenly VANISH!', col=COL_O),
 dict(id='c3', sc='test', at=10.0, ml='പോയോ? ചുവന്ന പുള്ളി കാണാനില്ല, അല്ലേ?', l1='GONE? The red dot', l2='has DISAPPEARED!', col=COL_R),
 dict(id='r1', sc='line', at=15.2, ml='ഇനി റൗണ്ട് രണ്ട്. ഈ വരയിൽ ഒരു വിടവ് ഉണ്ട്. അതേ പോലെ ചെയ്യൂ.', l1='ROUND 2: this line has', l2='a GAP – do it again!', col=COL_Y),
 dict(id='r3', sc='line', at=21.5, ml='വിടവ് മാഞ്ഞു! വര, മുഴുവനായി കാണുന്നു, അല്ലേ?', l1='The GAP is gone –', l2='the line looks WHOLE!', col=COL_O, post=0.6),
 dict(id='n0', sc='eyeball', ml='കാരണം, നമ്മുടെ ഓരോ കണ്ണിലും, ഒന്നും കാണാത്ത ഒരു ചെറിയ സ്ഥലമുണ്ട്.', l1='EVERY eye has a spot', l2='that sees NOTHING!', col=COL_R),
 dict(id='n1', sc='eyeball2', ml='കണ്ണിൽ നിന്ന് തലച്ചോറിലേക്കുള്ള ഞരമ്പ് പുറത്തു പോകുന്ന ഇടത്ത്, വെളിച്ചം അറിയുന്ന കോശങ്ങളേ ഇല്ല.', l1='Where the NERVE leaves the eye,', l2='there are NO light cells', col=COL_Y),
 dict(id='n2', sc='fill', ml='പക്ഷേ തലച്ചോർ, ചുറ്റുമുള്ളത് നോക്കി, ആ വിടവ് തനിയെ നിറയ്ക്കുന്നു!', l1='Your BRAIN fills the gap', l2="with what's AROUND it!", col=COL_G),
 dict(id='n3', sc='name', ml='ഇതിന്റെ പേരാണ്, ബ്ലൈൻഡ് സ്പോട്ട്.', l1='This is called your', l2='BLIND SPOT', col=COL_Y),
 dict(id='e1', sc='end1', ml='പുള്ളി മാഞ്ഞോ? കമന്റിൽ പറയൂ!', l1='Did the dot vanish?', l2='Tell me in the comments!', col=COL_G),
 dict(id='e2', sc='share', ml='കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ!', l1='Send this to a friend', l2='and watch them FREAK OUT!', col=COL_O),
 dict(id='e3', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', l1='Follow for more', l2='BRAIN TRICKS!', col=COL_Y, post=0.8),
]
STILL = ('test', 'line')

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
        if sc == 'hook':
            card(ctx, 'dot')
            p = prog(t, t0 + 0.2, 0.3)
            ctx.set_source_rgba(1, 0.2, 0.15, p*0.8); ctx.set_line_width(10)
            ctx.arc(DOT[0], DOT[1], 80 + 10*math.sin(t*7), 0, 2*math.pi); ctx.stroke()
            otext(ctx, '?', DOT[0] - 20, DOT[1] - 160 + 10*math.sin(t*4), 150, '#ffd23f', alpha=prog(t, t0 + 0.6, 0.2))
            T.kid(ctx, 470, 1720, 0.55, t, aR=0.9, mood='wow')
        elif sc == 'cover':
            dark(ctx)
            eye(ctx, 300, 820, 0.95, t, closed=sprog(t, t0 + 1.4, 0.4))
            palm_hand(ctx, 300, 860, 0.95, prog(t, t0 + 0.9, 0.5))
            eye(ctx, 780, 820, 0.95, t)
            tag(ctx, 300, 1080, 'LEFT: CLOSED', prog(t, t0 + 1.6, 0.3), col='#ffffff', bg='#c0392b', size=44)
            tag(ctx, 780, 1080, 'RIGHT: OPEN', prog(t, t0 + 1.9, 0.3), col='#ffffff', bg='#1f9a55', size=44)
            badge(ctx, 540, 1320, 'STEP 1', prog(t, t0 + 0.2, 0.35))
        elif sc == 'look':
            card(ctx, 'dot', hl=prog(t, t0 + 0.6, 0.3), t=t)
            tag(ctx, CROSS[0] + 60, CROSS[1] + 170, 'LOOK HERE ONLY', prog(t, t0 + 0.9, 0.3), col='#ffd23f', size=40)
            p = prog(t, t0 + 1.6, 0.3)
            if p > 0:
                ctx.set_source_rgba(0.85, 0.1, 0.1, p); ctx.set_line_width(14)
                for d in (-1, 1):
                    ctx.move_to(DOT[0] - 70, DOT[1] - 70*d); ctx.line_to(DOT[0] + 70, DOT[1] + 70*d); ctx.stroke()
                tag(ctx, DOT[0] - 60, DOT[1] + 170, "DON'T LOOK", p, col='#ffffff', bg='#c0392b', size=40)
            badge(ctx, 540, 1460, 'STEP 2', prog(t, t0 + 0.2, 0.35), col='#e2362c')
        elif sc == 'phone':
            dark(ctx, '#132040', '#1c3a5a')
            eye(ctx, 230, 900, 0.6, t, look=0.6)
            x = 760 + 120*math.sin((t - t0)*1.6)
            phone(ctx, x, 900, 1.05)
            arrow2(ctx, 460, 1040, 1200, prog(t, t0 + 1.0, 0.3))
            tag(ctx, 750, 1290, 'ABOUT 15 - 30 cm', prog(t, t0 + 1.3, 0.3), col='#ffd23f', size=42)
            tag(ctx, 750, 600, 'SLOWLY', prog(t, t0 + 2.0, 0.3), col='#ffffff', bg='#2a5aa0', size=46)
            badge(ctx, 540, 1460, 'STEP 3', prog(t, t0 + 0.2, 0.35), col='#2f7ae0')
        elif sc == 'ready':
            card(ctx, 'dot', hl=1.0, t=t)
            a = back(prog(t, t0 + 0.2, 0.4))
            T.countdown(ctx, 540, 1460, 70*max(0.01, a), t, t, label=None)
        elif sc == 'test':
            card(ctx, 'dot')
            T.countdown(ctx, 540, 1460, 70, t, cd0)
        elif sc == 'line':
            card(ctx, 'line')
        elif sc == 'eyeball':
            dark(ctx)
            eyeball(ctx, 520, 900, 1.15, t, p_nerve=prog(t, t0 + 0.3, 0.6), p_ring=prog(t, t0 + 2.2, 0.3))
            tag(ctx, 540, 1330, 'YOUR EYE (INSIDE)', prog(t, t0 + 0.5, 0.3), col='#ffffff', bg='#2a2a6a', size=42)
            tag(ctx, 870, 1170, 'SEES NOTHING', prog(t, t0 + 2.4, 0.3), col='#ffffff', bg='#c0392b', size=38)
        elif sc == 'eyeball2':
            dark(ctx)
            eyeball(ctx, 560, 900, 1.15, t, p_ring=1.0, p_rays=prog(t, t0 + 1.8, 1.2))
            tag(ctx, 860, 640, 'OPTIC NERVE', prog(t, t0 + 0.4, 0.3), col='#ffd23f', size=42)
            tag(ctx, 380, 1300, 'LIGHT CELLS', prog(t, t0 + 1.0, 0.3), col='#ff8fb0', size=40)
            tag(ctx, 830, 1300, '0 LIGHT CELLS', prog(t, t0 + 1.4, 0.3), col='#ffffff', bg='#c0392b', size=40)
        elif sc == 'fill':
            dark(ctx, '#1a1440', '#3a1a5a')
            T.brain(ctx, 540, 760, 2.2, t, glow=0.6 + 0.4*math.sin(t*4)**2)
            fillp = sprog(t, t0 + 1.6, 1.2)
            ctx.save(); ctx.translate(0, 300)
            rrect(ctx, 120, 820, 840, 220, 30); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
            ctx.set_source_rgba(0.05, 0.05, 0.08, 1)
            ctx.rectangle(180, 918, 300, 24); ctx.fill(); ctx.rectangle(600, 918, 300, 24); ctx.fill()
            ctx.set_source_rgba(1, 0.75, 0.1, fillp); ctx.rectangle(480, 918, 120*fillp, 24); ctx.fill()
            ctx.restore()
            tag(ctx, 540, 1450, 'BRAIN FILLS IN THE GAP', prog(t, t0 + 2.6, 0.3), col='#ffd23f', size=42)
            check(ctx, 900, 1130, prog(t, t0 + 2.9, 0.3))
        elif sc == 'name':
            ctx.set_source_rgba(*hexc('#12103a')); ctx.paint()
            ctx.save(); ctx.translate(540, 900); ctx.rotate(t*0.2)
            for k in range(16):
                ctx.move_to(0, 0); ctx.arc(0, 0, 1600, k*2*math.pi/16, (k + 0.5)*2*math.pi/16); ctx.close_path(); ctx.set_source_rgba(0.35, 0.3, 0.9, 0.18); ctx.fill()
            ctx.restore()
            eye(ctx, 540, 650 + 10*math.sin(t*3), 0.9*max(0.01, back(prog(t, t0, 0.4))), t)
            p = back(prog(t, t0 + 0.4, 0.4))
            if p > 0:
                ctx.save(); ctx.translate(540, 1010); ctx.scale(p, p)
                otext(ctx, 'BLIND', 0, 0, 150, '#ffd23f', lw=18)
                otext(ctx, 'SPOT', 0, 160, 150, '#ffffff', lw=18)
                ctx.restore()
            tag(ctx, 540, 1320, 'optic disc = no light cells', prog(t, t0 + 1.0, 0.3), col='#ffffff', bg='#2a2a6a', size=38)
            sparkles(ctx, t, n=16, ymin=450, ymax=1350)
        elif sc in ('end1', 'share'):
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.3)
            T.kid(ctx, 540, T.FEET, 1.0, t, aR=0.9 + 0.1*math.sin(t*3), mood='smile' if sc == 'end1' else 'wow')
            if sc == 'end1': T.comment_box(ctx, 480, 'THE DOT VANISHED!', t, t0)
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
        g = cairo.LinearGradient(0, 0, 0, 440); g.add_color_stop_rgba(0, 0, 0, 0, 0.75); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.set_source(g); ctx.rectangle(0, 0, W, 440); ctx.fill()
        T.caption2(ctx, b['l1'], b['l2'], b['col'], t, t0, t1)
    return draw

def sfx_list(tl):
    sfx = []; cd0 = tl.cd0
    for i, b in enumerate(tl.beats):
        if i and b['sc'] not in STILL: sfx.append((b['t0'] - 0.12, 'whoosh', 0.5))
        if b['id'] == 'h1': sfx.append((b['t0'] + 0.3, 'pop', 0.7))
        if b.get('badge'): sfx.append((b['t0'] + 0.2, 'pop', 0.7))
        if b['sc'] in ('eyeball', 'name', 'fill'): sfx.append((b['t0'] + 0.5, 'pop', 0.5))
        if b['sc'] == 'fill': sfx.append((b['t0'] + 2.9, 'right', 0.6))
        if b['sc'] == 'end1':
            for k in range(8): sfx.append((b['t0'] + 0.35 + k*0.15, 'tick', 0.25))
        if b['sc'] == 'follow': sfx.append((b['t0'] + 2.4, 'pop', 0.6))
    for k in range(int(CD)):
        sfx.append((cd0 + k, 'tick', 0.2 if k < 11 else 0.4))
    sfx.append((cd0 + CD, 'right', 0.5))
    return sfx

if __name__ == '__main__':
    import pz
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
                surf.write_to_png(f'{OUT}/b{k:02d}.png'); k += 1
    elif 'render' in sys.argv:
        aud = f'{OUT}/{NAME}.wav'; T.build_mix(aud, tl, sfx_list(tl), total)
        wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
