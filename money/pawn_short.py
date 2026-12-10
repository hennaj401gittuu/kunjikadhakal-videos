"""9:16 money-story Short (paper-cut Kerala shop row), ALL on-screen text in Malayalam (mltext).
Story: The Pawn Receipt - Vinu's gold chain is worth ₹60000; he pawns it at Suma Finance for ₹40000 (+ pawn receipt),
next day sells the receipt to his friend Ashraf for ₹10000; Ashraf pays Suma ₹40000 (no interest) and takes the chain.
Question: did Vinu gain or lose, how much? Answer (never shown): LOST ₹10000 - verified in ledger_pawn.py.
python3 pawn_short.py stills | audio | render"""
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
OUT = '/home/claude/money/outs_pw'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Pawn_Receipt_Chain_Mini'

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
    shops = (('സുമ ഫിനാൻസ്', 30, '#f6d48a'), ('അഷ്റഫ് ചായക്കട', 555, '#a8e0c8'))
    for i, (nm, x0, col) in enumerate(shops):
        w0 = 495; top = 660 + i*20
        ctx.rectangle(x0, top, w0, GROUND - top); paper(ctx, col)
        ctx.move_to(x0-20, top+10); ctx.line_to(x0+w0/2, top-70); ctx.line_to(x0+w0+20, top+10); ctx.close_path(); paper(ctx, '#7a3fa0' if i == 0 else '#b5452f')
        rrect(ctx, x0+40, top+22, w0-80, 64, 10); paper(ctx, '#2b2622')
        mltext.draw(ctx, nm, x0+w0/2, top+54, 40, color=hexc('#ffe9a8')[:3], stroke=None, max_w=w0-110)
        for k in range(7):
            ctx.rectangle(x0+k*w0/7, top+96, w0/7, 22); ctx.set_source_rgba(*hexc(('#ffffff' if k % 2 else '#7a3fa0') if i == 0 else ('#ffffff' if k % 2 else '#d9483b'))); ctx.fill()
        rrect(ctx, x0+30, top+140, 130, GROUND-top-140, 8); paper(ctx, '#6b4428')
        rrect(ctx, x0+w0-190, top+150, 150, 110, 8); paper(ctx, '#fff4dc')
        ctx.set_source_rgba(0.4, 0.25, 0.1, 0.6); ctx.set_line_width(5); ctx.move_to(x0+w0-115, top+150); ctx.line_to(x0+w0-115, top+260); ctx.stroke()
    # gold-loan poster on the finance shop wall: a gold coin + ring
    rrect(ctx, 200, 820, 150, 120, 8); paper(ctx, '#ffffff', 3, 4)
    ctx.arc(250, 880, 30, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e8b830')); ctx.fill()
    ctx.arc(250, 880, 22, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#c99520')); ctx.set_line_width(3); ctx.stroke()
    ctx.arc(310, 885, 20, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e8b830')); ctx.set_line_width(7); ctx.stroke()
    # tea-glass poster on the tea shop
    rrect(ctx, 730, 840, 150, 120, 8); paper(ctx, '#ffffff', 3, 4)
    ctx.move_to(780, 860); ctx.line_to(830, 860); ctx.line_to(823, 940); ctx.line_to(787, 940); ctx.close_path(); ctx.set_source_rgba(*hexc('#c98a4b')); ctx.fill()
    ctx.rectangle(782, 860, 46, 14); ctx.set_source_rgba(*hexc('#fff3d6')); ctx.fill()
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
def chain(ctx, x, y, s=1.0, glow=False, t=0.0, tag=None):
    """gold chain hanging in a U with a small pendant; (x,y) = top centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(0.05*math.sin(t*3))
    if glow:
        ctx.arc(0, 70, 120, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffe25a', 0.38)); ctx.fill()
    n = 26
    for k in range(n+1):
        a = math.pi*k/n
        bx, by = -70*math.cos(a), 110*math.sin(a)
        ctx.arc(bx+2, by+3, 9, 0, 2*math.pi); ctx.set_source_rgba(0.45, 0.3, 0.05, 0.35); ctx.fill()
        ctx.arc(bx, by, 9, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e8b830')); ctx.fill()
        ctx.arc(bx-3, by-3, 3.5, 0, 2*math.pi); ctx.set_source_rgba(1, 0.97, 0.75, 0.9); ctx.fill()
    # pendant (mango-shaped, Kerala style)
    ctx.move_to(0, 112); ctx.curve_to(28, 125, 26, 165, 0, 178); ctx.curve_to(-26, 165, -28, 125, 0, 112); ctx.close_path()
    ctx.set_source_rgba(*hexc('#d9a420')); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#9a6e10')); ctx.set_line_width(3); ctx.stroke()
    ctx.arc(0, 145, 8, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d9283b')); ctx.fill()
    if glow and (t*3) % 1 < 0.5:
        for (sx, sy) in ((-60, 30), (55, 70), (-20, 150)):
            ctx.move_to(sx-12, sy); ctx.line_to(sx+12, sy); ctx.move_to(sx, sy-12); ctx.line_to(sx, sy+12)
            ctx.set_source_rgba(1, 1, 1, 0.95); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()
    if tag:
        ctx.save(); ctx.translate(x, y - 60*s)
        w = text_w(ctx, tag, 44) + 44
        rrect(ctx, -w/2, -34, w, 68, 12); paper(ctx, '#ffffff', 3, 3)
        text(ctx, tag, 0, 16, 44, '#b5452f'); ctx.restore()

def receipt(ctx, x, y, s=1.0, ang=0.0):
    """pawn receipt: small cream paper with ruled lines, red seal and the word രസീത്"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    rrect(ctx, -80, -100, 160, 200, 8); paper(ctx, '#fffbe8', 4, 5)
    rrect(ctx, -80, -100, 160, 52, 8); ctx.set_source_rgba(*hexc('#7a3fa0')); ctx.fill()
    text(ctx, 'രസീത്', 0, -62, 34, '#ffffff')
    for k in range(4):
        ctx.move_to(-60, -20 + k*26); ctx.line_to(60 - (k == 3)*40, -20 + k*26); ctx.set_source_rgba(0.4, 0.4, 0.5, 0.6); ctx.set_line_width(4); ctx.stroke()
    ctx.arc(40, 70, 18, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d9283b', 0.85)); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

CH = {'V': ('വിനു', '#2f6fd6', '#f4f1e8', False), 'C': ('അഷ്റഫ്', '#2fa86a', '#3a3a50', False), 'M': ('സുമ', '#7a3fa0', '#e8a33a', True)}

# ------------------------------------------------------------------ beats
BEATS = [
 dict(id='h1', sc='hook', ml='നിങ്ങൾക്ക് ബുദ്ധിയുണ്ടോ? നമുക്ക് നോക്കാം!', cap='നിങ്ങൾക്ക് *ബുദ്ധിയുണ്ടോ?* നമുക്ക് *നോക്കാം!*', pos=dict(V=230, C=540, M=850)),
 dict(id='s1', sc='st', ml='വിനുവിന്റെ സ്വർണ്ണമാലയുടെ വില, അറുപതിനായിരം രൂപ.', cap='*വിനുവിന്റെ* സ്വർണ്ണമാലയുടെ വില *₹60,000*', pos=dict(V=420), items=dict(chain='V'), glow=True, tag='₹60,000'),
 dict(id='s2', sc='st', ml='വിനു ആ മാല, സുമ ഫിനാൻസിൽ പണയം വെച്ചു.', cap='വിനു മാല *സുമ ഫിനാൻസിൽ* പണയം വെച്ചു', pos=dict(V=280, M=820), walk=['M'], enter=['M'], items=dict(chain=('move', 'V', 'M', 2.0))),
 dict(id='s3', sc='st', ml='സുമ നാൽപ്പതിനായിരം രൂപയും, ഒരു പണയ രസീതും കൊടുത്തു.', cap='സുമ *₹40,000* കൊടുത്തു, ഒപ്പം ഒരു *പണയ രസീതും*', pos=dict(V=280, M=820), items=dict(chain='M', rcpt=('move', 'M', 'V', 2.4)), pay=('M', 'V', '₹40000'), paydelay=0.7),
 dict(id='s4', sc='st', ml='അടുത്ത ദിവസം, അഷ്റഫ് ആ രസീത്, പതിനായിരം രൂപയ്ക്ക് വാങ്ങി.', cap='അടുത്ത ദിവസം *അഷ്റഫ്* രസീത് *₹10,000*-ന് വാങ്ങി', pos=dict(V=280, C=820), walk=['C'], enter=['C'], items=dict(rcpt=('move', 'V', 'C', 3.0)), pay=('C', 'V', '₹10000'), paydelay=1.7),
 dict(id='s5', sc='st', ml='അഷ്റഫ് നാൽപ്പതിനായിരം രൂപ കൊടുത്ത്, മാല എടുത്തു. പലിശ ഇല്ല.', cap='അഷ്റഫ് *₹40,000* കൊടുത്ത് *മാല എടുത്തു*', pos=dict(C=280, M=820), walk=['M'], enter=['M'], items=dict(rcpt=('move', 'C', 'M', 1.4), chain=('move', 'M', 'C', 3.0)), pay=('C', 'M', '₹40000'), paydelay=1.6, sign='പലിശ ഇല്ല'),
 dict(id='s6', sc='st', ml='വിനു സന്തോഷത്തോടെ പറഞ്ഞു. എനിക്ക് അമ്പതിനായിരം രൂപ കിട്ടി!', cap='വിനു: *എനിക്ക് ₹50,000 കിട്ടി!*', pos=dict(V=540), bub=('V', 'എനിക്ക് ₹50,000 കിട്ടി!', '#2fa86a'), card=True),
 dict(id='s7', sc='st', ml='പക്ഷേ, ആ മാലയുടെ വില, അറുപതിനായിരം രൂപ ആയിരുന്നു!', cap='പക്ഷേ *മാലയുടെ വില* ₹60,000 ആയിരുന്നു!', pos=dict(V=280, C=820), items=dict(chain='C'), glow=True, stampit='ശരിയാണോ?'),
 dict(id='q1', sc='q', ml='ഇനി ചോദ്യം.', cap='ഇനി *ചോദ്യം:*', pos=dict(V=330)),
 dict(id='q2', sc='q', pre=0.3, ml='വിനുവിന് ലാഭമാണോ, നഷ്ടമാണോ? എത്ര രൂപ?', cap='വിനുവിന് *ലാഭമോ, നഷ്ടമോ?* എത്ര രൂപ?', pos=dict(V=330), box=True),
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
        arm = clamp(prog(t, b['t0'] + b.get('paydelay', 0.3) - 0.3, 0.4)) if arm_of == k else 0.0
        person(ctx, x, y, S, sh, lo, fem, talk, arm, face, nm if b['sc'] in ('st', 'hook') and not moving else None, t)
        if k == 'V': CS.stripes(ctx, x, y, S, t)
        if k == 'C': CS.capx(ctx, x, y, S, face, t)

def hand(ps, k):
    return ps[k][0], GROUND - 300*S

def item_xy(kind, where, ps):
    if where in ps:
        x = ps[where][0]; side = 1 if x < 540 else -1
        if x == 540: side = 1
        if kind == 'chain': return (x + side*150, GROUND - 470)
        return (x + side*150, GROUND - 330)
    return None

def draw_items(ctx, t, b, ps):
    for kind, spec in (b.get('items') or {}).items():
        if isinstance(spec, tuple):
            _, a, c, dl = spec
            pa = item_xy(kind, a, ps); pc = item_xy(kind, c, ps) or pa
            if pa is None: pa = pc
            if pa is None: continue
            p = sprog(t, b['t0'] + dl, 1.0)
            x = lerp(pa[0], pc[0], p); y = lerp(pa[1], pc[1], p) - 140*math.sin(math.pi*p)
        else:
            xy = item_xy(kind, spec, ps)
            if not xy: continue
            x, y = xy
        if kind == 'chain':
            gl = b.get('glow') and not isinstance(spec, tuple)
            chain(ctx, x, y, 0.9, glow=gl, t=t, tag=b.get('tag') if not isinstance(spec, tuple) else None)
        else:
            receipt(ctx, x, y, 0.8, 0.08*math.sin(t*3))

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
            draw_people(ctx, t, b, ps, talker, arm_of)
            draw_items(ctx, t, b, ps)
            if 'pay' in b:
                a, c, lab = b['pay']; pp = sprog(t, t0 + b.get('paydelay', 0.3), 1.1)
                (xa, ya), (xc, yc) = hand(ps, a), hand(ps, c)
                if pp > 0:
                    if pp < 1: note(ctx, lerp(xa, xc, pp), ya - 150*math.sin(math.pi*pp), lab, 1.1, 0.25*math.sin(pp*6))
                    elif t < t0 + b.get('paydelay', 0.3) + 1.1 + 0.9: note(ctx, xc + (60 if xc < 540 else -60), ya + 10, lab, 1.0)
            if 'bub' in b:
                k, s, col = b['bub']
                if k in ps:
                    bubble(ctx, W/2, 230, s, prog(t, t0+0.2, 0.3), size=56, col=col)
            if b.get('card'):
                ledger_card(ctx, W/2, 520, prog(t, t0+1.2, 0.35), (('സുമ', '+₹40,000', '#2fa86a'), ('അഷ്റഫ്', '+₹10,000', '#2fa86a'), ('ആകെ', '₹50,000', '#1e3a8a')))
            if 'sign' in b: sign(ctx, W/2, 300, b['sign'], prog(t, t0+3.4, 0.35))
            if 'stampit' in b:
                stamp(ctx, W/2, 300, b['stampit'], prog(t, t0+1.4, 0.35), size=96)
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
                    bubble(ctx, W/2, 290, 'ലാഭമോ? നഷ്ടമോ?', prog(t, t0+0.15, 0.35), size=72)
                    pill(ctx, W/2, 460, 520, 96, '#d9283b', 'എത്ര രൂപ?', size=56, p=prog(t, t0+0.9, 0.3))
                    for k, (qx, qy) in enumerate(((120, 600), (960, 600))):
                        text(ctx, '?', qx, qy + 10*math.sin(t*4+k), 120, '#ffd23f', alpha=prog(t, t0+0.3+k*0.1, 0.2))
            if sc == 'share':
                bubble(ctx, W/2, 360, 'ബുദ്ധിമാനായ കൂട്ടുകാരന് അയക്കൂ!', prog(t, t0, 0.3), size=48)
                for k, x in enumerate((300, 780)): text(ctx, '?', x, 560 + 10*math.sin(t*5+k), 120, '#ffd23f', alpha=prog(t, t0+0.4, 0.2))
        elif sc == 'think':
            ctx.set_source_rgba(0.05, 0.05, 0.15, 0.55); ctx.rectangle(0, 0, W, BAND); ctx.fill()
            bubble(ctx, W/2, 230, 'വിനുവിന് ലാഭമോ നഷ്ടമോ?', 1.0, size=60)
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
        if b.get('card'): sfx.append((b['t0']+1.3, 'pop', 0.6))
        if 'sign' in b: sfx.append((b['t0']+3.4, 'pop', 0.5))
        if b.get('glow'): sfx.append((b['t0']+0.4, 'coin', 0.4))
    return sfx

if __name__ == '__main__':
    tl = Timeline(BEATS, lead=0.15, gap=0.2, think=0, spk=NARR)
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
