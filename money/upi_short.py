"""9:16 money-story Short (paper-cut Kerala shop row), ALL on-screen text in Malayalam (mltext).
Story: The Fake Change Note - Vasu's fan shop has no cash; Joby buys a ₹1500 fan, sends ₹2000 by phone and asks ₹500 cash back;
Vasu sends ₹500 by phone to Kunjamma's bakery for a ₹500 note, gives it to Joby; evening: the note is fake, Vasu pays Joby a real ₹500;
Kunjamma: "not my note". Question: Vasu's total loss? Answer (never shown): ₹500 - verified in ledger_upi.py.
python3 upi_short.py stills | audio | render"""
import sys, math, os, random, cairo
sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/ml')
import mlpatch, mltext                      # Malayalam text everywhere (must be first)
import money as M
import wd
wd.W, wd.H = 1080, 1920; M.W, M.H = 1080, 1920
import change_short as CS
import cycle_short as CY
from wd import text, text_w, pill, render_raw
from pz import NARR, Timeline, clamp, prog, sprog, back, hexc, rrect, SR, lerp
import numpy as np, soundfile as sf
paper, person, note, bubble, stamp, sign, clock5 = M.paper, M.person, M.note, M.bubble, M.stamp, M.sign, M.clock5
caption, comment_box, follow_btn, ledger_card = CY.caption, CY.comment_box, CY.follow_btn, CY.ledger_card
W, H = 1080, 1920
GROUND = CS.GROUND; BAND = CS.BAND
OUT = '/home/claude/money/outs_upi'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Fake_Change_Note_Mini'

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
    shops = (('വാസു ഇലക്ട്രിക്കൽസ്', 30, '#a8d4f0'), ('കുഞ്ഞമ്മ ബേക്കറി', 555, '#f6d48a'))
    for i, (nm, x0, col) in enumerate(shops):
        w0 = 495; top = 660 + i*20
        ctx.rectangle(x0, top, w0, GROUND - top); paper(ctx, col)
        ctx.move_to(x0-20, top+10); ctx.line_to(x0+w0/2, top-70); ctx.line_to(x0+w0+20, top+10); ctx.close_path(); paper(ctx, '#2f6fd6' if i == 0 else '#b5452f')
        rrect(ctx, x0+40, top+22, w0-80, 64, 10); paper(ctx, '#2b2622')
        mltext.draw(ctx, nm, x0+w0/2, top+54, 40, color=hexc('#ffe9a8')[:3], stroke=None, max_w=w0-110)
        for k in range(7):
            ctx.rectangle(x0+k*w0/7, top+96, w0/7, 22); ctx.set_source_rgba(*hexc(('#ffffff' if k % 2 else '#2f6fd6') if i == 0 else ('#ffffff' if k % 2 else '#d9483b'))); ctx.fill()
        rrect(ctx, x0+30, top+140, 130, GROUND-top-140, 8); paper(ctx, '#6b4428')
        rrect(ctx, x0+w0-190, top+150, 150, 110, 8); paper(ctx, '#fff4dc')
        ctx.set_source_rgba(0.4, 0.25, 0.1, 0.6); ctx.set_line_width(5); ctx.move_to(x0+w0-115, top+150); ctx.line_to(x0+w0-115, top+260); ctx.stroke()
    # fan poster on the electrical shop (3 blades in a ring)
    rrect(ctx, 200, 820, 150, 120, 8); paper(ctx, '#ffffff', 3, 4)
    ctx.arc(275, 878, 42, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2f6fd6')); ctx.set_line_width(5); ctx.stroke()
    for k in range(3):
        a0 = k*2*math.pi/3
        ctx.save(); ctx.translate(275, 878); ctx.rotate(a0); ctx.scale(1, 0.45); ctx.arc(22, 0, 20, 0, 2*math.pi); ctx.restore()
        ctx.set_source_rgba(*hexc('#5aa0e8')); ctx.fill()
    # cake poster on the bakery
    rrect(ctx, 730, 840, 150, 120, 8); paper(ctx, '#ffffff', 3, 4)
    rrect(ctx, 760, 895, 90, 45, 6); ctx.set_source_rgba(*hexc('#c98a4b')); ctx.fill()
    rrect(ctx, 760, 885, 90, 18, 6); ctx.set_source_rgba(*hexc('#ffd9e6')); ctx.fill()
    ctx.arc(805, 875, 9, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d9283b')); ctx.fill()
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
def fan(ctx, x, y, s=1.0, spin=0.0, tag=None, glow=False, t=0.0):
    """paper-cut table fan, (x,y) = bottom centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if glow:
        ctx.arc(0, -150, 130, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffe25a', 0.35)); ctx.fill()
    ctx.save(); ctx.scale(1, 0.3); ctx.arc(0, -20, 70, 0, 2*math.pi); ctx.restore(); paper(ctx, '#3a4a6a', 3, 4)
    rrect(ctx, -12, -120, 24, 110, 8); paper(ctx, '#e8edf5', 2, 3)
    cy = -170
    ctx.arc(0, cy, 88, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#dfe8f5', 0.55)); ctx.fill()
    for k in range(3):
        ctx.save(); ctx.translate(0, cy); ctx.rotate(spin + k*2*math.pi/3); ctx.scale(1, 0.42)
        ctx.arc(44, 0, 40, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(*hexc('#2f6fd6')); ctx.fill()
    ctx.arc(0, cy, 16, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1c3f8a')); ctx.fill()
    ctx.set_source_rgba(*hexc('#8a96a8')); ctx.set_line_width(4)
    ctx.arc(0, cy, 88, 0, 2*math.pi); ctx.stroke()
    for k in range(10):
        a = k*math.pi/5; ctx.move_to(0, cy); ctx.line_to(88*math.cos(a), cy + 88*math.sin(a))
    ctx.set_line_width(1.5); ctx.stroke()
    ctx.restore()
    if tag:
        ctx.save(); ctx.translate(x, y - 300*s)
        w = text_w(ctx, tag, 44) + 44
        rrect(ctx, -w/2, -34, w, 68, 12); paper(ctx, '#ffffff', 3, 3)
        text(ctx, tag, 0, 16, 44, '#b5452f'); ctx.restore()

def mphone(ctx, x, y, s=1.0, ok=False, lab=None):
    """small phone held up, centre (x,y); green screen with a tick when ok"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.12)
    rrect(ctx, -34, -60, 68, 120, 12); paper(ctx, '#20243a', 3, 4)
    rrect(ctx, -27, -50, 54, 98, 7); ctx.set_source_rgba(*hexc('#2fa86a' if ok else '#5aa0e8')); ctx.fill()
    if ok:
        ctx.move_to(-14, -2); ctx.line_to(-3, 10); ctx.line_to(16, -16); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()

def upi_fly(ctx, xa, ya, xc, yc, lab, p):
    if p <= 0 or p >= 1: return
    x = lerp(xa, xc, p); y = lerp(ya, yc, p) - 170*math.sin(math.pi*p)
    for k in range(4):                                   # little signal dots trailing
        q = p - 0.06*(k+1)
        if q > 0: ctx.arc(lerp(xa, xc, q), lerp(ya, yc, q) - 170*math.sin(math.pi*q), 9-2*k, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2fa86a', 0.7-0.15*k)); ctx.fill()
    pill(ctx, x, y, text_w(ctx, lab, 46) + 70, 80, '#2fa86a', lab, size=46)

def fake_card(ctx, x, y, p, t, stamped):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    note(ctx, 0, 0, '₹500', 2.4, -0.05)
    ctx.restore()

CH = {'V': ('വാസു', '#2f6fd6', '#f4f1e8', False), 'C': ('ജോബി', '#2fa86a', '#3a3a50', False), 'M': ('കുഞ്ഞമ്മ', '#d0457a', '#e8a33a', True)}

# ------------------------------------------------------------------ beats
BEATS = [
 dict(id='h1', sc='hook', ml='നിങ്ങൾക്ക് ബുദ്ധിയുണ്ടോ? നമുക്ക് നോക്കാം!', cap='നിങ്ങൾക്ക് *ബുദ്ധിയുണ്ടോ?* നമുക്ക് *നോക്കാം!*', pos=dict(V=230, C=540, M=850)),
 dict(id='s1', sc='st', ml='വാസുവിന്റെ ഫാൻ കടയിൽ, രാവിലെ ഒരു രൂപ പോലും ഇല്ല.', cap='*വാസുവിന്റെ* ഫാൻ കട: കയ്യിൽ *ഒരു രൂപ പോലുമില്ല*', pos=dict(V=420), items=dict(fan='V'), sign='കയ്യിൽ ₹0', signdelay=1.6),
 dict(id='s2', sc='st', ml='ജോബി വന്ന്, ആയിരത്തി അഞ്ഞൂറ് രൂപയുടെ ഒരു ഫാൻ വാങ്ങി.', cap='*ജോബി* ₹1500-ന്റെ ഒരു *ഫാൻ* വാങ്ങി', pos=dict(V=280, C=820), walk=['C'], enter=['C'], items=dict(fan=('move', 'V', 'C', 2.0)), tag='₹1500', glow=True),
 dict(id='s3', sc='st', ml='ജോബി ഫോണിൽ രണ്ടായിരം അയച്ചു. ബാക്കി അഞ്ഞൂറ്, കയ്യിൽ തരണം!', cap='ജോബി ഫോണിൽ *₹2000* അയച്ചു: ബാക്കി *₹500 കയ്യിൽ!*', pos=dict(V=280, C=820), items=dict(fan='C'), upi=('C', 'V', '₹2000', 0.4), bub=('C', '₹500 കയ്യിൽ തരൂ!', '#2fa86a'), bubdelay=2.2),
 dict(id='s4', sc='st', ml='വാസു കുഞ്ഞമ്മയ്ക്ക് ഫോണിൽ അഞ്ഞൂറ് അയച്ച്, ഒരു അഞ്ഞൂറിന്റെ നോട്ട് വാങ്ങി.', cap='വാസു *കുഞ്ഞമ്മയ്ക്ക്* ഫോണിൽ ₹500 അയച്ച് *നോട്ട് വാങ്ങി*', pos=dict(V=280, M=820), walk=['M'], enter=['M'], upi=('V', 'M', '₹500', 1.4), pay=('M', 'V', '₹500'), paydelay=3.0),
 dict(id='s5', sc='st', ml='ആ നോട്ട്, വാസു ജോബിക്ക് ബാക്കിയായി കൊടുത്തു.', cap='ആ *₹500 നോട്ട്* ജോബിക്ക് *ബാക്കി* കൊടുത്തു', pos=dict(V=280, C=820), walk=['C'], enter=['C'], items=dict(fan='C'), pay=('V', 'C', '₹500'), paydelay=1.0),
 dict(id='s6', sc='st', eve=True, ml='വൈകുന്നേരം, ജോബി ദേഷ്യത്തോടെ തിരിച്ചു വന്നു.', cap='*വൈകുന്നേരം* ജോബി ദേഷ്യത്തോടെ *തിരിച്ചു വന്നു*', pos=dict(V=280, C=820), walk=['C'], enter=['C']),
 dict(id='s6b', sc='st', eve=True, spk='MALE', ml='ഇത് കള്ളനോട്ടാണ്!', cap='ജോബി: ഇത് *കള്ളനോട്ടാണ്!*', pos=dict(V=280, C=820), fake=True, bub=('C', 'ഇത് കള്ളനോട്ട്!', '#d9283b'), bubdelay=0.0, post=0.3),
 dict(id='s7', sc='st', eve=True, ml='വാസു സ്വന്തം പോക്കറ്റിൽ നിന്ന്, നല്ല അഞ്ഞൂറ് രൂപ കൊടുത്തു.', cap='വാസു സ്വന്തം പോക്കറ്റിൽ നിന്ന് *നല്ല ₹500* കൊടുത്തു', pos=dict(V=280, C=820), pay0=('C', 'V', '₹500', 0.2), pay=('V', 'C', '₹500'), paydelay=1.7),
 dict(id='s8', sc='st', eve=True, ml='കുഞ്ഞമ്മ പറഞ്ഞു.', cap='*കുഞ്ഞമ്മ* പറഞ്ഞു', pos=dict(V=280, M=820), walk=['M'], enter=['M']),
 dict(id='s8b', sc='st', eve=True, spk='WOMAN', ml='ആ നോട്ട് എന്റേതല്ല!', cap='കുഞ്ഞമ്മ: ആ നോട്ട് *എന്റേതല്ല!*', pos=dict(V=280, M=820), bub=('M', 'ആ നോട്ട് എന്റേതല്ല!', '#d9283b'), bubdelay=0.0, stampit='കള്ളനോട്ട്', post=0.3),
 dict(id='q1', sc='q', ml='ഇനി ചോദ്യം.', cap='ഇനി *ചോദ്യം:*', pos=dict(V=330)),
 dict(id='q2', sc='q', pre=0.3, ml='വാസുവിന് ആകെ എത്ര രൂപ നഷ്ടം വന്നു?', cap='വാസുവിന് *ആകെ എത്ര രൂപ* നഷ്ടം?', pos=dict(V=330), box=True),
 dict(id='th', sc='think', ml='ഉത്തരം ആലോചിക്കൂ!', cap='ഉത്തരം *ആലോചിക്കൂ...*', post=4.3),
 dict(id='c1', sc='cta', ml='നിങ്ങളുടെ ഉത്തരം കമന്റ് ചെയ്യൂ!', cap='*ഉത്തരം* കമന്റ് ചെയ്യൂ!'),
 dict(id='c2', sc='share', ml='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന കൂട്ടുകാരന് അയക്കൂ!', cap='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന *കൂട്ടുകാരന്* അയക്കൂ!', pos=dict(V=300, C=780)),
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
        if moving and b.get('walk') and k in b['walk']: face = -1
        y = GROUND - 10 - (abs(math.sin(t*12))*18 if moving else 0)
        talk = abs(math.sin(t*13))*0.8 if (talker == k and b['t0'] < t < b['t1']) else 0
        arm = 0.0
        if arm_of and k in arm_of:
            arm = clamp(prog(t, b['t0'] + arm_of[k] - 0.3, 0.4))
        person(ctx, x, y, S, sh, lo, fem, talk, arm, face, nm if b['sc'] in ('st', 'hook') and not moving else None, t)
        if k == 'V': CS.stripes(ctx, x, y, S, t)
        if k == 'C': CS.capx(ctx, x, y, S, face, t)

def hand(ps, k):
    return ps[k][0], GROUND - 300*S

def item_xy(kind, where, ps):
    if where in ps:
        x = ps[where][0]; side = 1 if x < 540 else -1
        if x == 540: side = 1
        return (x + side*150, GROUND - 5)
    return None

def draw_items(ctx, t, b, ps):
    for kind, spec in (b.get('items') or {}).items():
        if isinstance(spec, tuple):
            _, a, c, dl = spec
            pa = item_xy(kind, a, ps); pc = item_xy(kind, c, ps) or pa
            if pa is None: pa = pc
            if pa is None: continue
            p = sprog(t, b['t0'] + dl, 1.0)
            x = lerp(pa[0], pc[0], p); y = lerp(pa[1], pc[1], p) - 160*math.sin(math.pi*p)
            tg = b.get('tag') if p < 0.02 else None
        else:
            xy = item_xy(kind, spec, ps)
            if not xy: continue
            x, y = xy; tg = b.get('tag')
        fan(ctx, x, y, 0.85, spin=t*14, tag=tg, glow=b.get('glow') and t < b['t0'] + 2.0, t=t)

def draw_factory(tl):
    def draw(ctx, t):
        i = 0
        for j, b in enumerate(tl.beats):
            if t >= b['t0'] - 0.12: i = j
        b = tl.beats[i]; t0, t1 = b['t0'], b['t1']; sc = b['sc']
        z = 1.0 + 0.06*(1 - sprog(t, t0-0.12, 0.35)) + 0.015*prog(t, t0, t1-t0+0.5)
        ctx.save(); ctx.translate(W/2, H*0.45); ctx.scale(z, z); ctx.translate(-W/2, -H*0.45)
        ctx.set_source_surface(street()); ctx.paint(); CS.clouds(ctx, t, False)
        if b.get('eve'):
            g = cairo.LinearGradient(0, 0, 0, BAND); g.add_color_stop_rgba(0, 0.35, 0.12, 0.35, 0.45); g.add_color_stop_rgba(1, 0.6, 0.25, 0.2, 0.18)
            ctx.set_source(g); ctx.rectangle(0, 0, W, BAND); ctx.fill()
        ps = CS.pos_at(tl, i, t)
        if sc in ('hook', 'st', 'q', 'share'):
            talker = b['bub'][0] if 'bub' in b else None
            arm_of = {}
            if 'pay' in b: arm_of[b['pay'][0]] = b.get('paydelay', 0.3)
            if 'pay0' in b: arm_of[b['pay0'][0]] = b['pay0'][3]
            if 'upi' in b: arm_of[b['upi'][0]] = b['upi'][3]
            draw_people(ctx, t, b, ps, talker, arm_of)
            draw_items(ctx, t, b, ps)
            if 'upi' in b:
                a, c, lab, dl = b['upi']
                if a in ps and c in ps:
                    (xa, ya), (xc, yc) = hand(ps, a), hand(ps, c)
                    pp = sprog(t, t0 + dl, 1.2)
                    if t > t0 + dl - 0.4:
                        mphone(ctx, xa + (40 if xa < xc else -40), ya - 40, 1.0)
                        mphone(ctx, xc + (40 if xc < xa else -40), yc - 40, 1.0, ok=pp >= 1)
                    upi_fly(ctx, xa, ya - 60, xc, yc - 60, lab, pp)
                    if pp >= 1 and t < t0 + dl + 2.6:
                        pill(ctx, xc, yc - 200, text_w(ctx, lab, 46) + 70, 80, '#2fa86a', '+' + lab, size=46)
            for key in ('pay0', 'pay'):
                if key not in b: continue
                if key == 'pay': a, c, lab = b['pay']; dl = b.get('paydelay', 0.3)
                else: a, c, lab, dl = b['pay0']
                if a not in ps or c not in ps: continue
                pp = sprog(t, t0 + dl, 1.1)
                (xa, ya), (xc, yc) = hand(ps, a), hand(ps, c)
                if pp > 0:
                    if pp < 1: note(ctx, lerp(xa, xc, pp), ya - 150*math.sin(math.pi*pp), lab, 1.1, 0.25*math.sin(pp*6))
                    elif t < t0 + dl + 1.1 + 0.9: note(ctx, xc + (60 if xc < 540 else -60), ya + 10, lab, 1.0)
                if key == 'pay0' and 0 < pp < 1:
                    xx, yy = lerp(xa, xc, pp), ya - 150*math.sin(math.pi*pp) - 80
                    ctx.move_to(xx-26, yy-26); ctx.line_to(xx+26, yy+26); ctx.move_to(xx+26, yy-26); ctx.line_to(xx-26, yy+26)
                    ctx.set_source_rgba(*hexc('#d9283b')); ctx.set_line_width(12); ctx.stroke()
            if b.get('fake'):
                p = prog(t, t0 + 0.05, 0.35)
                fake_card(ctx, W/2, 470, p, t, True)
                stamp(ctx, W/2, 650, 'കള്ളനോട്ട്', prog(t, t0 + 0.55, 0.35), size=70)
            if 'bub' in b:
                k, s, col = b['bub']
                if k in ps:
                    bubble(ctx, W/2, 250, s, prog(t, t0 + b.get('bubdelay', 0.2), 0.3), size=60, col=col)
            if 'sign' in b: sign(ctx, W/2, 300, b['sign'], prog(t, t0 + b.get('signdelay', 2.0), 0.35))
            if 'stampit' in b:
                if t > t0 + 0.4: note(ctx, W/2, 450, '₹500', max(0.01, 1.8*back(prog(t, t0 + 0.4, 0.3))), -0.05)
                stamp(ctx, W/2, 620, b['stampit'], prog(t, t0 + 0.7, 0.35), size=66)
            if sc == 'hook':
                CS.bulb(ctx, W/2, 300, prog(t, t0+0.15, 0.4), t)
                text(ctx, '?', 120, 520 + 12*math.sin(t*4), 140, '#ffd23f'); text(ctx, '?', 960, 500 + 12*math.sin(t*4+1), 140, '#ffd23f')
            if sc == 'q':
                if b['id'] == 'q1':
                    p = back(prog(t, t0+0.1, 0.4)); ctx.save(); ctx.translate(W/2, 360); ctx.scale(p, p)
                    ctx.arc(0, 0, 170, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffd23f', 0.25)); ctx.fill()
                    text(ctx, '?', 0, 110, 330, '#ffd23f'); ctx.restore()
                    bubble(ctx, 850, 230, '-₹ ???', prog(t, t0+0.5, 0.3), size=60, col='#d9283b')
                else:
                    bubble(ctx, W/2, 290, 'ആകെ നഷ്ടം ₹?', prog(t, t0+0.15, 0.35), size=72, col='#d9283b')
                    pill(ctx, W/2, 470, 560, 90, '#1e3a8a', 'ഫാനിന്റെ വില ₹1500', size=46, p=prog(t, t0+0.9, 0.3))
                    for k, (qx, qy) in enumerate(((120, 600), (960, 600))):
                        text(ctx, '?', qx, qy + 10*math.sin(t*4+k), 120, '#ffd23f', alpha=prog(t, t0+0.3+k*0.1, 0.2))
            if sc == 'share':
                bubble(ctx, W/2, 360, 'ബുദ്ധിമാനായ കൂട്ടുകാരന് അയക്കൂ!', prog(t, t0, 0.3), size=48)
                for k, x in enumerate((300, 780)): text(ctx, '?', x, 560 + 10*math.sin(t*5+k), 120, '#ffd23f', alpha=prog(t, t0+0.4, 0.2))
        elif sc == 'think':
            ctx.set_source_rgba(0.05, 0.05, 0.15, 0.55); ctx.rectangle(0, 0, W, BAND); ctx.fill()
            bubble(ctx, W/2, 230, 'വാസുവിന് ആകെ എത്ര നഷ്ടം?', 1.0, size=58)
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
        if 'upi' in b: sfx.append((b['t0']+b['upi'][3]+1.2, 'coin', 0.6))
        if 'pay0' in b: sfx.append((b['t0']+b['pay0'][3]+0.2, 'pop', 0.5))
        if b.get('fake'): sfx.append((b['t0']+0.6, 'wrong', 0.45))
        if b.get('glow'): sfx.append((b['t0']+0.4, 'coin', 0.4))
        if 'sign' in b: sfx.append((b['t0']+b.get('signdelay', 2.0), 'pop', 0.5))
    return sfx

if __name__ == '__main__':
    import pz
    class TL(Timeline):
        def __init__(self, beats, lead=0.15, gap=0.2):
            self.beats = beats; t = lead; self.by = {}
            for b in beats:
                t += b.get('pre', 0)
                spk = {'MALE': pz.MALE, 'WOMAN': pz.WOMAN}.get(b.get('spk'), NARR)
                b['wav'] = pz.voice(b['ml'], spk)
                b['d'] = pz.wav_dur(b['wav']); b['t0'] = t; b['t1'] = t + b['d']
                t = b['t1'] + gap + b.get('post', 0); self.by[b['id']] = b
            self.end = t
    tl = TL(BEATS)
    total = tl.end + 0.4
    draw = draw_factory(tl)
    print('TOTAL', round(total, 1))
    for b in tl.beats: print(b['id'], round(b['t0'], 1), round(b['d'], 1))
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
