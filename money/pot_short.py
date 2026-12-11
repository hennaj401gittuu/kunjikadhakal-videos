"""9:16 money-story Short (paper-cut Kerala shop row), ALL on-screen text in Malayalam (mltext).
Story: The Magic Pot - magician Jaffer tells shopkeeper Mathai: put money in my pot, it doubles, but pay me ₹200 after each doubling.
Mathai puts in ALL his money; doubled + paid 3 times; the pot is empty. How much did he put in first? Answer (never shown): ₹175 - ledger_pot.py.
python3 pot_short.py stills | audio | render"""
import sys, math, os, random, cairo
sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/ml')
import mlpatch, mltext                      # Malayalam text everywhere (must be first)
import money as M
import wd
wd.W, wd.H = 1080, 1920; M.W, M.H = 1080, 1920
import change_short as CS
import cycle_short as CY
import swap_short as SW
from wd import text, text_w, pill, render_raw
from pz import NARR, Timeline, clamp, prog, sprog, back, hexc, rrect, SR, lerp
import numpy as np, soundfile as sf
paper, person, note, bubble, stamp, sign, clock5 = M.paper, M.person, M.note, M.bubble, M.stamp, M.sign, M.clock5
caption, comment_box, follow_btn, ledger_card = CY.caption, CY.comment_box, CY.follow_btn, CY.ledger_card
W, H = 1080, 1920
GROUND = CS.GROUND; BAND = CS.BAND
OUT = '/home/claude/money/outs_pot'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Magic_Pot_Money_Mini'

# ------------------------------------------------------------------ background
_bg = {}
def street():
    if 0 in _bg: return _bg[0]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    g = cairo.LinearGradient(0, 0, 0, 900); g.add_color_stop_rgba(0, *hexc('#f59a5e')); g.add_color_stop_rgba(1, *hexc('#fcd9a8'))
    ctx.set_source(g); ctx.paint()
    sx, sy = 250, 290
    ctx.arc(sx, sy, 170, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff3d6', 0.55)); ctx.fill()
    ctx.arc(sx, sy, 125, 0, 2*math.pi); paper(ctx, '#fffaf0', 0, 0)
    rnd = random.Random(11)
    for k, (y0, col) in enumerate(((640, '#5fb3a7'), (700, '#3f978d'), (760, '#2b7a73'))):
        ctx.move_to(0, H); ph = rnd.uniform(0, 6)
        for xx in range(0, W+40, 40): ctx.line_to(xx, y0 + 40*math.sin(xx/220 + ph + k))
        ctx.line_to(W, H); ctx.close_path(); paper(ctx, col, 0, -6)
    for px in (60, 1020):
        ctx.set_source_rgba(*hexc('#2a5a3a')); ctx.set_line_width(14)
        ctx.move_to(px, 800); ctx.curve_to(px+10, 700, px+20, 620, px+30, 540); ctx.stroke()
        for kk in range(7):
            a = -math.pi/2 + (kk-3)*0.5
            ctx.move_to(px+30, 540); ctx.curve_to(px+30+math.cos(a)*70, 540+math.sin(a)*60, px+30+math.cos(a)*130, 540+math.sin(a)*80+30, px+30+math.cos(a)*150, 540+math.sin(a)*70+70)
            ctx.set_line_width(10); ctx.stroke()
    shops = (('മത്തായി സ്റ്റോഴ്സ്', 30, '#f6d48a'), ('ലീല ബേക്കറി', 555, '#f3b9c9'))
    for i, (nm, x0, col) in enumerate(shops):
        w0 = 495; top = 660 + i*20
        ctx.rectangle(x0, top, w0, GROUND - top); paper(ctx, col)
        ctx.move_to(x0-20, top+10); ctx.line_to(x0+w0/2, top-70); ctx.line_to(x0+w0+20, top+10); ctx.close_path(); paper(ctx, '#2f6f4f' if i == 0 else '#b5452f')
        rrect(ctx, x0+40, top+22, w0-80, 64, 10); paper(ctx, '#2b2622')
        mltext.draw(ctx, nm, x0+w0/2, top+54, 40, color=hexc('#ffe9a8')[:3], stroke=None, max_w=w0-110)
        for k in range(7):
            ctx.rectangle(x0+k*w0/7, top+96, w0/7, 22); ctx.set_source_rgba(*hexc(('#ffffff' if k % 2 else '#2f6f4f') if i == 0 else ('#ffffff' if k % 2 else '#d9483b'))); ctx.fill()
        rrect(ctx, x0+30, top+140, 130, GROUND-top-140, 8); paper(ctx, '#6b4428')
        rrect(ctx, x0+w0-190, top+150, 150, 110, 8); paper(ctx, '#fff4dc')
        ctx.set_source_rgba(0.4, 0.25, 0.1, 0.6); ctx.set_line_width(5); ctx.move_to(x0+w0-115, top+150); ctx.line_to(x0+w0-115, top+260); ctx.stroke()
    # rice-sack poster (store) + cake poster (bakery)
    rrect(ctx, 200, 820, 150, 120, 8); paper(ctx, '#ffffff', 3, 4)
    ctx.move_to(235, 930); ctx.line_to(240, 850); ctx.curve_to(260, 835, 290, 835, 310, 850); ctx.line_to(315, 930); ctx.close_path(); ctx.set_source_rgba(*hexc('#e9dcb8')); ctx.fill()
    ctx.rectangle(238, 880, 76, 16); ctx.set_source_rgba(*hexc('#2f6f4f')); ctx.fill()
    rrect(ctx, 730, 840, 150, 120, 8); paper(ctx, '#ffffff', 3, 4)
    rrect(ctx, 760, 900, 90, 44, 6); ctx.set_source_rgba(*hexc('#8a4b2a')); ctx.fill()
    rrect(ctx, 760, 892, 90, 18, 6); ctx.set_source_rgba(*hexc('#fff3f6')); ctx.fill()
    ctx.arc(805, 884, 9, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d9283b')); ctx.fill()
    ctx.rectangle(0, GROUND-6, W, 30); paper(ctx, '#c9a57a', 0, -4)
    ctx.move_to(0, BAND+12)
    for xx in range(0, W+30, 30): ctx.line_to(xx, BAND + 8*math.sin(xx*0.37) + 4*math.sin(xx*1.3))
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); paper(ctx, '#1e3a8a', 0, -6)
    ctx.set_source_rgba(1, 1, 1, 0.04)
    for k in range(250):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(BAND, H), rnd.uniform(1, 3), 0, 2*math.pi); ctx.fill()
    _bg[0] = surf
    return surf

# ------------------------------------------------------------------ props
PX = 540
def pot(ctx, x, y, s=1.0, t=0.0, glow=0.0, empty=False, shake=0.0):
    """magic clay pot on a little stool; (x, y) = bottom of the stool"""
    ctx.save(); ctx.translate(x + shake*6*math.sin(t*40), y); ctx.scale(s, s)
    # stool
    rrect(ctx, -120, -60, 240, 26, 8); paper(ctx, '#8a5a32', 3, 4)
    for lx in (-95, 80):
        ctx.rectangle(lx, -36, 16, 36); ctx.set_source_rgba(*hexc('#6b4428')); ctx.fill()
    if glow > 0:
        for r, a in ((230, 0.18), (170, 0.25)):
            ctx.arc(0, -190, r*(0.9 + 0.1*math.sin(t*6)), 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffe25a', a*glow)); ctx.fill()
    # body
    ctx.save(); ctx.translate(0, -175); ctx.scale(1.0, 0.92)
    ctx.arc(0, 0, 118, 0, 2*math.pi); paper(ctx, '#a8432a', 5, 6)
    g = cairo.RadialGradient(-40, -40, 10, 0, 0, 125); g.add_color_stop_rgba(0, 1, 0.75, 0.5, 0.45); g.add_color_stop_rgba(1, 0.3, 0.05, 0, 0.25)
    ctx.arc(0, 0, 118, 0, 2*math.pi); ctx.set_source(g); ctx.fill()
    ctx.restore()
    # painted band + stars
    ctx.set_source_rgba(*hexc('#f2c14e')); ctx.set_line_width(10)
    ctx.arc(0, -175, 112, math.radians(20), math.radians(160)); ctx.stroke()
    for k, (sx, sy, r) in enumerate(((-45, -200, 20), (30, -150, 16), (55, -225, 12))):
        ctx.save(); ctx.translate(sx, sy); ctx.rotate(t*0.6 + k)
        for j in range(10):
            a = j*math.pi/5; rr = r if j % 2 == 0 else r*0.45
            (ctx.move_to if j == 0 else ctx.line_to)(rr*math.sin(a), -rr*math.cos(a))
        ctx.close_path(); ctx.set_source_rgba(*hexc('#ffe07a')); ctx.fill(); ctx.restore()
    # neck + rim
    rrect(ctx, -58, -305, 116, 44, 10); paper(ctx, '#9a3a24', 3, 3)
    ctx.save(); ctx.translate(0, -305); ctx.scale(1, 0.32); ctx.arc(0, 0, 78, 0, 2*math.pi); ctx.restore(); paper(ctx, '#b8512f', 2, 3)
    ctx.save(); ctx.translate(0, -303); ctx.scale(1, 0.25); ctx.arc(0, 0, 56, 0, 2*math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc('#2a0e08')); ctx.fill()
    if not empty:   # notes peeking out
        for k, dx in enumerate((-24, 6, 30)):
            ctx.save(); ctx.translate(dx, -318 - 6*math.sin(t*4 + k)); ctx.rotate(-0.3 + 0.3*k)
            rrect(ctx, -22, -34, 44, 52, 4); ctx.set_source_rgba(*hexc('#7fbf6a')); ctx.fill(); ctx.restore()
    ctx.restore()

def x2_pop(ctx, x, y, p, t):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(clamp(p)); ctx.scale(sc, sc); ctx.rotate(-0.08)
    ctx.arc(0, 0, 95, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc('#b5452f')); ctx.set_line_width(8); ctx.stroke()
    text(ctx, '×2', 0, 36, 100, '#b5452f'); ctx.restore()
    if (t*4) % 1 < 0.6:
        for k in range(6):
            a = k*math.pi/3 + t; r = 140
            ctx.move_to(x + r*math.cos(a) - 14, y + r*math.sin(a)); ctx.line_to(x + r*math.cos(a) + 14, y + r*math.sin(a))
            ctx.move_to(x + r*math.cos(a), y + r*math.sin(a) - 14); ctx.line_to(x + r*math.cos(a), y + r*math.sin(a) + 14)
        ctx.set_source_rgba(1, 1, 1, 0.95); ctx.set_line_width(4); ctx.stroke()

def round_pills(ctx, x, y, n, p):
    """three round markers: done rounds filled orange"""
    if p <= 0: return
    for k in range(3):
        cx = x + (k-1)*130
        ctx.arc(cx, y, 52*back(clamp(p)), 0, 2*math.pi)
        ctx.set_source_rgba(*hexc('#f08a24' if k < n else '#ffffff')); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc('#2b2622')); ctx.set_line_width(5); ctx.stroke()
        text(ctx, str(k+1), cx, y + 22, 60, '#ffffff' if k < n else '#2b2622')

CH = {'V': ('മത്തായി', '#2f6fd6', '#f4f1e8', False), 'C': ('ജാഫർ', '#6a2a8a', '#2b2b3a', False), 'M': ('ലീല', '#d9483b', '#f2c14e', True)}

# ------------------------------------------------------------------ beats
BEATS = [
 dict(id='h1', sc='hook', ml='നിങ്ങൾക്ക് ബുദ്ധിയുണ്ടോ? നമുക്ക് നോക്കാം!', cap='നിങ്ങൾക്ക് *ബുദ്ധിയുണ്ടോ?* നമുക്ക് *നോക്കാം!*', pos=dict(V=230, C=540, M=850)),
 dict(id='s1', sc='st', ml='മത്തായി, ഒരു ചെറിയ കടക്കാരനാണ്.', cap='*മത്തായി* ഒരു ചെറിയ *കടക്കാരനാണ്*', pos=dict(V=420), bub=('V', '₹ ?', '#2fa86a')),
 dict(id='s2', sc='st', ml='ഒരു ദിവസം, ജാലവിദ്യക്കാരൻ ജാഫർ, ഒരു മാന്ത്രികക്കുടവുമായി വന്നു.', cap='*ജാലവിദ്യക്കാരൻ ജാഫർ* ഒരു *മാന്ത്രികക്കുടവുമായി* വന്നു', pos=dict(V=230, C=850), walk=['C'], enter=['C'], potin=True),
 dict(id='s3', sc='st', ml='ഈ കുടത്തിൽ പണം ഇട്ടാൽ, അത് ഇരട്ടിയാകും!', cap='ജാഫർ: ഈ കുടത്തിൽ പണം ഇട്ടാൽ *ഇരട്ടിയാകും!*', pos=dict(V=230, C=850), pot=True, bub=('C', 'പണം ഇരട്ടിയാകും!', '#6a2a8a'), spk='MALE', glow=True),
 dict(id='s4', sc='st', ml='പക്ഷേ, ഓരോ തവണയും, എനിക്ക് ഇരുനൂറ് രൂപ തരണം.', cap='പക്ഷേ *ഓരോ തവണയും* എനിക്ക് *₹200* തരണം', pos=dict(V=230, C=850), pot=True, bub=('C', 'ഓരോ തവണയും ₹200 എനിക്ക്!', '#d9283b'), spk='MALE'),
 dict(id='s5', sc='st', ml='മത്തായി, കയ്യിലുള്ള പണം മുഴുവൻ, കുടത്തിലിട്ടു.', cap='മത്തായി *കയ്യിലുള്ള പണം മുഴുവൻ* കുടത്തിലിട്ടു', pos=dict(V=230, C=850), pot=True, pay=('V', 'P', '₹ ?'), paydelay=0.9),
 dict(id='s6', sc='st', ml='പണം ഇരട്ടിയായി! മത്തായി, ഇരുനൂറ് രൂപ ജാഫറിന് കൊടുത്തു.', cap='പണം *ഇരട്ടിയായി!* ജാഫറിന് *₹200*', pos=dict(V=230, C=850), pot=True, dbl=1, pay=('P', 'C', '₹200'), paydelay=2.0),
 dict(id='s7', sc='st', ml='വീണ്ടും ഇരട്ടി. വീണ്ടും, ഇരുനൂറ് രൂപ.', cap='വീണ്ടും *ഇരട്ടി,* വീണ്ടും *₹200*', pos=dict(V=230, C=850), pot=True, dbl=2, pay=('P', 'C', '₹200'), paydelay=1.4),
 dict(id='s8', sc='st', ml='മൂന്നാം തവണയും അങ്ങനെ തന്നെ. ഇപ്പോൾ, കുടം കാലി!', cap='*മൂന്നാം തവണയും* അങ്ങനെ, ഇപ്പോൾ *കുടം കാലി!*', pos=dict(V=230, C=850), pot=True, dbl=3, pay=('P', 'C', '₹200'), paydelay=1.5, empty_at=2.7, stampit='കാലി!'),
 dict(id='s9', sc='st', ml='ജാഫർ, ചിരിച്ചുകൊണ്ട് ഓടിപ്പോയി!', cap='ജാഫർ ചിരിച്ചുകൊണ്ട് *ഓടിപ്പോയി!*', pos=dict(V=300, C=1400, M=820), walk=['C', 'M'], enter=['M'], potempty=True, bub=('M', 'മത്തായി, പറ്റിക്കപ്പെട്ടു!', '#d9283b'), bubdelay=1.2),
 dict(id='q1', sc='q', ml='ഇനി ചോദ്യം.', cap='ഇനി *ചോദ്യം:*', pos=dict(V=330), potempty=True),
 dict(id='q2', sc='q', pre=0.3, ml='മത്തായി, ആദ്യം കുടത്തിൽ, എത്ര രൂപ ഇട്ടു?', cap='മത്തായി *ആദ്യം* കുടത്തിൽ *എത്ര രൂപ* ഇട്ടു?', pos=dict(V=330), potempty=True, box=True),
 dict(id='th', sc='think', ml='ഉത്തരം ആലോചിക്കൂ!', cap='ഉത്തരം *ആലോചിക്കൂ...*', post=4.3),
 dict(id='c1', sc='cta', ml='നിങ്ങളുടെ ഉത്തരം കമന്റ് ചെയ്യൂ!', cap='*ഉത്തരം* കമന്റ് ചെയ്യൂ!'),
 dict(id='c2', sc='share', ml='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന കൂട്ടുകാരന് അയക്കൂ!', cap='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന *കൂട്ടുകാരന്* അയക്കൂ!', pos=dict(V=300, M=780)),
 dict(id='c3', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', cap='കൂടുതൽ രഹസ്യങ്ങൾക്ക് *ഫോളോ* ചെയ്യൂ!', post=1.0),
]

S = 1.12
def draw_people(ctx, t, b, ps, talker=None, arm_of=None):
    xs = {k: v[0] for k, v in ps.items()}
    for k in ('M', 'V', 'C'):
        if k not in ps: continue
        x, moving = ps[k]
        if x > 1250: continue
        nm, sh, lo, fem = CH[k]
        others = [xs[o] for o in xs if o != k and xs[o] < 1250]
        face = 1 if (not others or sum(others)/len(others) > x) else -1
        if b['sc'] == 'st' and b.get('pot') or b.get('potempty'): face = 1 if x < PX else -1
        if moving and k == 'C' and b['id'] == 's9': face = 1
        if moving and k in (b.get('enter') or []): face = -1
        y = GROUND - 10 - (abs(math.sin(t*12))*18 if moving else 0)
        talk = abs(math.sin(t*13))*0.8 if (talker == k and b['t0'] < t < b['t1']) else 0
        arm = clamp(prog(t, b['t0'] + b.get('paydelay', 0.3) - 0.3, 0.4)) if arm_of == k else 0.0
        person(ctx, x, y, S, sh, lo, fem, talk, arm, face, nm if b['sc'] in ('st', 'hook') and not moving else None, t)
        if k == 'V': CS.stripes(ctx, x, y, S, t)
        if k == 'C': CS.capx(ctx, x, y, S, face, t); SW.shades(ctx, x, y, S, face, t)

def hand(ps, k):
    if k == 'P': return PX, GROUND - 400
    return ps[k][0], GROUND - 300*S

def draw_factory(tl):
    def draw(ctx, t):
        i = 0
        for j, b in enumerate(tl.beats):
            if t >= b['t0'] - 0.12: i = j
        b = tl.beats[i]; t0, t1 = b['t0'], b['t1']; sc = b['sc']
        z = 1.0 + 0.06*(1 - sprog(t, t0-0.12, 0.35)) + 0.015*prog(t, t0, t1-t0+0.5)
        ctx.save(); ctx.translate(W/2, H*0.45); ctx.scale(z, z); ctx.translate(-W/2, -H*0.45)
        ctx.set_source_surface(street()); ctx.paint(); CS.clouds(ctx, t, False)
        ps = CS.pos_at(tl, i, t)
        if sc in ('hook', 'st', 'q', 'share'):
            talker = b['bub'][0] if 'bub' in b else None
            arm_of = b['pay'][0] if 'pay' in b else None
            # pot
            if b.get('potin'):
                px = lerp(1300, PX, sprog(t, t0, 1.3))
                if t > t0 + 1.3: pot(ctx, PX, GROUND - 4, 1.0, t, glow=prog(t, t0+1.3, 0.4))
            elif b.get('pot') or b.get('potempty'):
                emp = b.get('potempty') or ('empty_at' in b and t > t0 + b['empty_at'])
                gl = 0.0
                if b.get('glow'): gl = 1.0
                if b.get('dbl'): gl = clamp(prog(t, t0+0.4, 0.3)) * (1 - prog(t, t0+2.4, 0.5))
                pot(ctx, PX, GROUND - 4, 1.0, t, glow=gl, empty=emp, shake=gl if b.get('dbl') else 0)
            draw_people(ctx, t, b, ps, talker, arm_of)
            if b.get('potin') and t <= t0 + 1.3:   # Jaffer carries the pot in
                cx = ps['C'][0] - 40
                pot(ctx, cx, GROUND - 160, 0.6, t)
            if b.get('dbl'):
                x2_pop(ctx, PX, 980, prog(t, t0+0.5, 0.35)*(1 - prog(t, t0+2.6, 0.3)), t)
                round_pills(ctx, W/2, 330, b['dbl'] if t > t0 + 0.6 else b['dbl']-1, 1.0)
            if 'pay' in b:
                a, c, lab = b['pay']; pp = sprog(t, t0 + b.get('paydelay', 0.3), 1.1)
                (xa, ya), (xc, yc) = hand(ps, a), hand(ps, c)
                if pp > 0:
                    if pp < 1: note(ctx, lerp(xa, xc, pp), lerp(ya, yc, pp) - 150*math.sin(math.pi*pp), lab, 1.1, 0.25*math.sin(pp*6))
                    elif t < t0 + b.get('paydelay', 0.3) + 1.1 + 0.9 and c != 'P': note(ctx, xc + (60 if xc < 540 else -60), yc + 10, lab, 1.0)
            if b.get('dbl') and b['dbl'] >= 2:   # Jaffer's growing pile of ₹200 notes
                n = b['dbl'] - 1 + (1 if t > t0 + b['paydelay'] + 1.1 else 0)
                for k in range(n): note(ctx, 960, GROUND - 60 - k*26, '₹200', 0.7, 0.05*(k-1))
            if 'bub' in b:
                k, s, col = b['bub']
                bubble(ctx, W/2, 230 if b['id'] != 's1' else 300, s, prog(t, t0+0.2+b.get('bubdelay', 0), 0.3), size=56 if b['id'] != 's1' else 90, col=col)
            if 'stampit' in b:
                stamp(ctx, PX, 640, b['stampit'], prog(t, t0+b['empty_at'], 0.35), size=110)
            if sc == 'hook':
                CS.bulb(ctx, W/2, 300, prog(t, t0+0.15, 0.4), t)
                text(ctx, '?', 120, 520 + 12*math.sin(t*4), 140, '#ffd23f'); text(ctx, '?', 960, 500 + 12*math.sin(t*4+1), 140, '#ffd23f')
            if sc == 'q':
                if b['id'] == 'q1':
                    p = back(prog(t, t0+0.1, 0.4)); ctx.save(); ctx.translate(W/2, 360); ctx.scale(p, p)
                    ctx.arc(0, 0, 170, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffd23f', 0.25)); ctx.fill()
                    text(ctx, '?', 0, 110, 330, '#ffd23f'); ctx.restore()
                    bubble(ctx, 850, 230, '₹ ???', prog(t, t0+0.5, 0.3), size=60, col='#d9283b')
                else:
                    bubble(ctx, W/2, 270, 'ആദ്യം എത്ര രൂപ?', prog(t, t0+0.15, 0.35), size=72)
                    pill(ctx, W/2, 430, 640, 96, '#d9283b', '×2  –₹200  (3 തവണ)', size=50, p=prog(t, t0+0.9, 0.3))
                    for k, (qx, qy) in enumerate(((120, 600), (960, 600))):
                        text(ctx, '?', qx, qy + 10*math.sin(t*4+k), 120, '#ffd23f', alpha=prog(t, t0+0.3+k*0.1, 0.2))
            if sc == 'share':
                bubble(ctx, W/2, 360, 'ബുദ്ധിമാനായ കൂട്ടുകാരന് അയക്കൂ!', prog(t, t0, 0.3), size=48)
                for k, x in enumerate((300, 780)): text(ctx, '?', x, 560 + 10*math.sin(t*5+k), 120, '#ffd23f', alpha=prog(t, t0+0.4, 0.2))
        elif sc == 'think':
            ctx.set_source_rgba(0.05, 0.05, 0.15, 0.55); ctx.rectangle(0, 0, W, BAND); ctx.fill()
            bubble(ctx, W/2, 230, 'ആദ്യം കുടത്തിൽ എത്ര രൂപ?', 1.0, size=60)
            clock5(ctx, W/2, 640, t, b['t1'] + 0.1, r=170)
            pill(ctx, W/2, 960, 640, 100, '#d9483b', 'ആലോചിക്കൂ...', size=58, p=prog(t, t0, 0.3))
        elif sc in ('cta', 'follow'):
            ctx.set_source_rgba(0.05, 0.05, 0.15, 0.45); ctx.rectangle(0, 0, W, BAND); ctx.fill()
            comment_box(ctx, 300, 'ഉത്തരം', t, tl.by['c1']['t0'])
            if sc == 'follow':
                follow_btn(ctx, W/2, 820, t, following=(t - t0) > 2.6)
                text(ctx, 'എല്ലാ ദിവസവും പുതിയ കടങ്കഥകൾ', W/2, 1020, 54, '#ffd23f')
            else:
                pill(ctx, W/2, 720, 760, 100, '#2fa86a', 'ഉത്തരം കമന്റ് ചെയ്യൂ!', size=54, p=prog(t, t0+0.2, 0.3))
        ctx.restore()
        fl = 1 - prog(t, t0 - 0.12, 0.12)
        if 0 < fl < 1 and i: ctx.set_source_rgba(1, 1, 1, 0.25*fl); ctx.paint()
        caption(ctx, b.get('cap'), t, t0, t1)
    return draw

def sfx_list(tl):
    sfx = CS.sfx_list(tl)
    for b in tl.beats:
        if b.get('dbl'): sfx.append((b['t0']+0.5, 'pop', 0.6)); sfx.append((b['t0']+0.6, 'coin', 0.45))
        if 'stampit' in b: sfx.append((b['t0']+b['empty_at'], 'pop', 0.6))
        if b.get('glow'): sfx.append((b['t0']+0.4, 'coin', 0.4))
    return sfx

if __name__ == '__main__':
    import pz
    class TL(Timeline):
        def __init__(self, beats, lead=0.15, gap=0.2):
            self.beats = beats; t = lead; self.by = {}
            for b in beats:
                t += b.get('pre', 0)
                b['wav'] = pz.voice(b['ml'], pz.MALE if b.get('spk') == 'MALE' else NARR)
                b['d'] = pz.wav_dur(b['wav']); b['t0'] = t; b['t1'] = t + b['d']
                t = b['t1'] + gap + b.get('post', 0); self.by[b['id']] = b
            self.end = t
    tl = TL(BEATS)
    total = tl.end + 0.4
    draw = draw_factory(tl)
    print('TOTAL', round(total, 1))
    if 'stills' in sys.argv:
        k = 0
        for b in tl.beats:
            for tt in ((b['t0'] + 1.0, b['t1'] - 0.05) if b['sc'] != 'think' else (b['t1'] + 2.0,)):
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); draw(ctx, tt)
                surf.write_to_png(f'{OUT}/s{k:02d}.png'); k += 1
    else:
        aud = f'{OUT}/{NAME}.wav'; CS.build_mix(aud, tl, sfx_list(tl), total)
        sf.write(f'{OUT}/stem_voice.wav', CS.STEMS[0].astype(np.float32), SR); sf.write(f'{OUT}/stem_bed.wav', CS.STEMS[1].astype(np.float32), SR)
        if 'audio' in sys.argv: sys.exit()
        render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
