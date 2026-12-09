"""9:16 money-story Short (paper-cut Kerala shop row), ALL on-screen text in Malayalam (mltext).
Story: The Red Bicycle - Kunjappan sells his old red bicycle to Biju for ₹2000, Biju sells it to Leela for ₹2500,
Kunjappan buys it back for ₹3000. Answer (never shown): he lost ₹1000 - verified in ledger_cycle.py.
python3 cycle_short.py stills | audio | render"""
import sys, math, os, random, subprocess, cairo
sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/ml')
import mlpatch, mltext                      # Malayalam text everywhere (must be first)
import money as M
import wd
wd.W, wd.H = 1080, 1920; M.W, M.H = 1080, 1920
import change_short as CS
from wd import text, text_w, pill, render_raw
from pz import NARR, Timeline, clamp, prog, sprog, back, hexc, rrect, sfx2, SR, A, lerp
import numpy as np, soundfile as sf
paper, person, note, bubble, stamp, sign, clock5 = M.paper, M.person, M.note, M.bubble, M.stamp, M.sign, M.clock5
W, H = 1080, 1920
GROUND = CS.GROUND; BAND = CS.BAND
OUT = '/home/claude/money/outs_cy'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Red_Bicycle_Buyback_Mini'

# ------------------------------------------------------------------ background
_bg = {}
def street():
    if 0 in _bg: return _bg[0]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    g = cairo.LinearGradient(0, 0, 0, 900); g.add_color_stop_rgba(0, *hexc('#f59a5e')); g.add_color_stop_rgba(1, *hexc('#fcd9a8'))
    ctx.set_source(g); ctx.paint()
    sx, sy = 800, 300
    ctx.arc(sx, sy, 170, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff3d6', 0.55)); ctx.fill()
    ctx.arc(sx, sy, 125, 0, 2*math.pi); paper(ctx, '#fffaf0', 0, 0)
    rnd = random.Random(7)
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
    shops = (('കുഞ്ഞപ്പന്റെ ചായക്കട', 30, '#a8e0c8'), ('ലീല സ്റ്റോഴ്സ്', 555, '#f6d48a'))
    for i, (nm, x0, col) in enumerate(shops):
        w0 = 495; top = 660 + i*20
        ctx.rectangle(x0, top, w0, GROUND - top); paper(ctx, col)
        ctx.move_to(x0-20, top+10); ctx.line_to(x0+w0/2, top-70); ctx.line_to(x0+w0+20, top+10); ctx.close_path(); paper(ctx, '#b5452f')
        rrect(ctx, x0+40, top+22, w0-80, 64, 10); paper(ctx, '#2b2622')
        mltext.draw(ctx, nm, x0+w0/2, top+54, 40, color=hexc('#ffe9a8')[:3], stroke=None, max_w=w0-110)
        for k in range(7):
            ctx.rectangle(x0+k*w0/7, top+96, w0/7, 22); ctx.set_source_rgba(*hexc('#ffffff' if k % 2 else '#d9483b')); ctx.fill()
        rrect(ctx, x0+30, top+140, 130, GROUND-top-140, 8); paper(ctx, '#6b4428')
        rrect(ctx, x0+w0-190, top+150, 150, 110, 8); paper(ctx, '#fff4dc')
        ctx.set_source_rgba(0.4, 0.25, 0.1, 0.6); ctx.set_line_width(5); ctx.move_to(x0+w0-115, top+150); ctx.line_to(x0+w0-115, top+260); ctx.stroke()
    # tea-glass poster on the tea shop wall
    rrect(ctx, 200, 820, 150, 120, 8); paper(ctx, '#ffffff', 3, 4)
    ctx.move_to(250, 840); ctx.line_to(300, 840); ctx.line_to(293, 920); ctx.line_to(257, 920); ctx.close_path(); ctx.set_source_rgba(*hexc('#c98a4b')); ctx.fill()
    ctx.rectangle(252, 840, 46, 14); ctx.set_source_rgba(*hexc('#fff3d6')); ctx.fill()
    ctx.rectangle(0, GROUND-6, W, 30); paper(ctx, '#c9a57a', 0, -4)
    rrect(ctx, 40, GROUND-250, 200, 250, 10); paper(ctx, '#8a5a34', 4, 5)      # glass display counter
    rrect(ctx, 52, GROUND-232, 176, 90, 8); ctx.set_source_rgba(0.85, 0.95, 1.0, 0.55); ctx.fill()
    ctx.rectangle(30, GROUND-262, 220, 18); paper(ctx, '#5a3a20', 2, 3)
    ctx.move_to(0, BAND+12)
    for xx in range(0, W+30, 30): ctx.line_to(xx, BAND + 8*math.sin(xx*0.37) + 4*math.sin(xx*1.3))
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); paper(ctx, '#1e3a8a', 0, -6)
    ctx.set_source_rgba(1, 1, 1, 0.04)
    for k in range(250):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(BAND, H), rnd.uniform(1, 3), 0, 2*math.pi); ctx.fill()
    _bg[0] = surf
    return surf

# ------------------------------------------------------------------ props
def wheel(ctx, x, y, r, spin):
    ctx.arc(x, y, r, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2b2622')); ctx.set_line_width(13); ctx.stroke()
    ctx.arc(x, y, r-9, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#9a9a9a')); ctx.set_line_width(3); ctx.stroke()
    ctx.set_line_width(2.5); ctx.set_source_rgba(0.75, 0.75, 0.78, 1)
    for k in range(10):
        a = spin + k*math.pi/5
        ctx.move_to(x, y); ctx.line_to(x + math.cos(a)*(r-9), y + math.sin(a)*(r-9)); ctx.stroke()
    ctx.arc(x, y, 8, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#555555')); ctx.fill()

def cycle(ctx, x, y, s=1.0, spin=0.0, tag=None, glow=False, face=1):
    """old red Kerala bicycle, side view; (x,y) = centre between the wheels on the ground"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s*face, s)
    if glow:
        ctx.arc(0, -90, 190, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffe25a', 0.35)); ctx.fill()
    ctx.save(); ctx.scale(1, 0.18); ctx.arc(0, 0, 170, 0, 2*math.pi); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill(); ctx.restore()
    r = 68; bx, fx = -110, 110; wy = -r
    wheel(ctx, bx, wy, r, spin); wheel(ctx, fx, wy, r, spin)
    px, py = -10, wy
    sx, sy = -45, wy - 105
    hx, hy = 75, wy - 120
    red = hexc('#d9283b'); dark = hexc('#8a1622')
    def tube(pts, w=11):
        ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_source_rgba(*dark); ctx.set_line_width(w+5); ctx.stroke_preserve(); ctx.set_source_rgba(*red); ctx.set_line_width(w); ctx.stroke()
    tube([(bx, wy), (px, py), (sx, sy), (bx, wy)])
    tube([(px, py), (hx, hy+18)]); tube([(sx+5, sy+5), (hx, hy+10)])
    tube([(hx, hy), (fx, wy)], 9)
    ctx.set_source_rgba(*hexc('#555555')); ctx.set_line_width(6); ctx.move_to(bx-40, wy-60); ctx.line_to(sx-5, wy-62); ctx.stroke()
    ctx.move_to(bx-30, wy-60); ctx.line_to(bx, wy); ctx.stroke()
    ctx.arc(fx, wy, r+8, math.pi*1.05, math.pi*1.7); ctx.set_source_rgba(*red); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(sx-38, sy-6); ctx.curve_to(sx-20, sy-22, sx+20, sy-18, sx+28, sy-6); ctx.line_to(sx-38, sy-2); ctx.close_path(); paper(ctx, '#2b2622', 2, 3)
    ctx.set_source_rgba(*hexc('#b8b8c0')); ctx.set_line_width(8); ctx.move_to(hx-30, hy-14); ctx.curve_to(hx-5, hy-4, hx+10, hy, hx+30, hy+8); ctx.stroke()
    ctx.arc(hx+8, hy-10, 9, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e0c040')); ctx.fill()
    a = spin*0.6
    ctx.set_source_rgba(*hexc('#555555')); ctx.set_line_width(6)
    ctx.move_to(px, py); ctx.line_to(px + math.cos(a)*30, py + math.sin(a)*30); ctx.stroke()
    ctx.rectangle(px + math.cos(a)*30 - 12, py + math.sin(a)*30 - 4, 24, 8); ctx.fill()
    ctx.arc(px, py, 16, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#777777')); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()
    if tag:
        ctx.save(); ctx.translate(x, y - 250*s)
        w = text_w(ctx, tag, 40) + 40
        rrect(ctx, -w/2, -30, w, 60, 10); paper(ctx, '#ffffff', 3, 3)
        text(ctx, tag, 0, 14, 40, '#2b2622'); ctx.restore()

SHOP_X = 640
CH = {'V': ('കുഞ്ഞപ്പൻ', '#2f6fd6', '#f4f1e8', False), 'C': ('ബിജു', '#c0502a', '#3a3a50', False), 'M': ('ലീല', '#d0457a', '#e8a33a', True)}

def pct_tag(ctx, x, y, lab, col, p):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc); ctx.rotate(-0.06)
    w = text_w(ctx, lab, 62) + 70
    rrect(ctx, -w/2, -58, w, 116, 22); paper(ctx, col, 6, 8)
    text(ctx, lab, 0, 22, 62, '#ffffff'); ctx.restore()

def ledger_card(ctx, x, y, p, rows):
    """small paper card listing what was received (no cost price: the answer stays hidden)"""
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    rrect(ctx, -300, -150, 600, 300, 18); paper(ctx, '#fff8e6', 6, 8)
    for k in range(4): ctx.move_to(-270, -70 + k*62); ctx.line_to(270, -70 + k*62); ctx.set_source_rgba(0.5, 0.6, 0.8, 0.35); ctx.set_line_width(3); ctx.stroke()
    for k, (a, b, col) in enumerate(rows):
        text(ctx, a, -250, -88 + k*92, 50, '#2b2622', align='l')
        text(ctx, b, 250, -88 + k*92, 54, col, align='r')
    ctx.restore()

# ------------------------------------------------------------------ captions (Malayalam, chunk reveal)
def caption(ctx, s, t, t0, t1, y=1320, size=84, maxw=980):
    """words appear in chunks of 1-3 while spoken; *word* = yellow; dark outline; max 2 lines"""
    if not s: return
    f, lines = mltext.layout(s, size, maxw, 2)
    words = []
    for li, ln in enumerate(lines):
        for w_ in ln.split(' '): words.append((li, w_))
    n = len(words); chunks = []
    i = 0
    while i < n:
        k = 3 if len(words[i][1]) < 7 else 2
        chunks.append(list(range(i, min(n, i+k)))); i += k
    dur = max(0.5, (t1 - t0)*0.9)
    shown = 0
    for ci, ch in enumerate(chunks):
        if t >= t0 + dur*ci/len(chunks) - 0.05: shown = ch[-1] + 1
    if shown == 0: return
    # rebuild visible text per line, keeping full-line layout positions (left-aligned at the full line's start)
    sz = f.size; lh = sz*1.2
    for li, ln in enumerate(lines):
        vis = [w_ for j, (l2, w_) in enumerate(words) if l2 == li and j < shown]
        if not vis: continue
        full = ln.replace('*', ''); fw = f.getlength(full, language='ml')
        x0 = W/2 - fw/2
        part = ' '.join(vis)
        if part.count('*') % 2: part += '*'
        mltext.draw(ctx, part, x0, y + li*lh, sz, color=(1, 1, 1), stroke=(0.05, 0.07, 0.2), hi=(1, 0.84, 0.25), anchor='left', max_w=None)

# ------------------------------------------------------------------ beats
BEATS = [
 dict(id='h1', sc='hook', ml='നിങ്ങൾക്ക് ബുദ്ധിയുണ്ടോ? നമുക്ക് നോക്കാം!', cap='നിങ്ങൾക്ക് *ബുദ്ധിയുണ്ടോ?* നമുക്ക് *നോക്കാം!*', pos=dict(V=230, C=540, M=850)),
 dict(id='s1', sc='st', ml='കുഞ്ഞപ്പന്റെ ചായക്കടയുടെ മുന്നിൽ, ഒരു പഴയ ചുവന്ന സൈക്കിൾ.', cap='*കുഞ്ഞപ്പന്റെ* ചായക്കടയുടെ മുന്നിൽ ഒരു *ചുവന്ന സൈക്കിൾ*', pos=dict(V=300), items=dict(cyc='shop'), glow=True),
 dict(id='s2', sc='st', ml='ബിജു വന്നു. രണ്ടായിരം രൂപ കൊടുത്ത്, ആ സൈക്കിൾ വാങ്ങി.', cap='*ബിജു* വന്നു, *₹2000* കൊടുത്ത് സൈക്കിൾ വാങ്ങി', pos=dict(V=300, C=860), walk=['C'], items=dict(cyc=('move', 'shop', 'C', 3.0)), tagp='₹2000', pay=('C', 'V', '₹2000'), paydelay=1.6),
 dict(id='s3', sc='st', ml='അടുത്ത ദിവസം, ബിജു ആ സൈക്കിൾ ലീലയ്ക്ക് വിറ്റു. രണ്ടായിരത്തി അഞ്ഞൂറ് രൂപയ്ക്ക്.', cap='അടുത്ത ദിവസം ബിജു അത് *ലീലയ്ക്ക്* വിറ്റു, *₹2500*', pos=dict(C=300, M=860), walk=['M'], items=dict(cyc=('move', 'C', 'M', 3.4)), tagp='₹2500', pay=('M', 'C', '₹2500'), paydelay=2.0),
 dict(id='s4', sc='st', ml='കുഞ്ഞപ്പന് സങ്കടമായി. അച്ഛൻ കൊടുത്ത സൈക്കിൾ ആയിരുന്നു!', cap='കുഞ്ഞപ്പന് *സങ്കടം!* അച്ഛൻ കൊടുത്ത *സൈക്കിൾ* ആയിരുന്നു', pos=dict(V=540), bub=('V', 'അയ്യോ! എന്റെ സൈക്കിൾ!', '#d9283b')),
 dict(id='s5', sc='st', ml='കുഞ്ഞപ്പൻ മൂവായിരം രൂപ കൊടുത്ത്, സൈക്കിൾ തിരിച്ചു വാങ്ങി.', cap='കുഞ്ഞപ്പൻ *₹3000* കൊടുത്ത് സൈക്കിൾ *തിരിച്ചു വാങ്ങി*', pos=dict(V=300, M=860), items=dict(cyc=('move', 'M', 'V', 2.6)), tagp='₹3000', pay=('V', 'M', '₹3000'), paydelay=1.2),
 dict(id='s6', sc='st', ml='ബിജുവിന് അഞ്ഞൂറ് രൂപ ലാഭം. ലീലയ്ക്കും അഞ്ഞൂറ് രൂപ ലാഭം.', cap='*ബിജുവിന്* ₹500 ലാഭം, *ലീലയ്ക്കും* ₹500 ലാഭം', pos=dict(C=300, M=780), bub=('M', 'ഞങ്ങൾക്ക് ലാഭം!', '#2fa86a'), card=True),
 dict(id='s7', sc='st', ml='കുഞ്ഞപ്പൻ ചിരിച്ചു. സൈക്കിളും കിട്ടി, അഞ്ഞൂറ് രൂപയേ പോയുള്ളൂ!', cap='കുഞ്ഞപ്പൻ: *സൈക്കിളും കിട്ടി,* ₹500 മാത്രമേ പോയുള്ളൂ!', pos=dict(V=330), items=dict(cyc='V'), bub=('V', '₹500 മാത്രം പോയി!', '#2b2622'), stampit='ശരിയാണോ?'),
 dict(id='q1', sc='q', ml='ഇനി ചോദ്യം.', cap='ഇനി *ചോദ്യം:*', pos=dict(V=330), items=dict(cyc='V')),
 dict(id='q2', sc='q', pre=0.3, ml='കുഞ്ഞപ്പന്, ശരിക്കും എത്ര രൂപ നഷ്ടം?', cap='കുഞ്ഞപ്പന് *ശരിക്കും* എത്ര രൂപ *നഷ്ടം?*', pos=dict(V=330), items=dict(cyc='V'), box=True),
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
        if moving and k != 'V': face = -1 if b.get('walk') and k in b['walk'] and x > 600 else face
        y = GROUND - 10 - (abs(math.sin(t*12))*18 if moving else 0)
        talk = abs(math.sin(t*13))*0.8 if (talker == k and b['t0'] < t < b['t1']) else 0
        arm = clamp(prog(t, b['t0'] + b.get('paydelay', 0.3) - 0.3, 0.4)) if arm_of == k else 0.0
        person(ctx, x, y, S, sh, lo, fem, talk, arm, face, nm if b['sc'] in ('st', 'hook') and not moving else None, t)
        if k == 'V': CS.stripes(ctx, x, y, S, t)
        if k == 'C': CS.capx(ctx, x, y, S, face, t)

def hand(ps, k):
    return ps[k][0], GROUND - 300*S

def item_xy(where, ps):
    if where == 'shop': return (SHOP_X, GROUND - 6)
    if where in ps:
        x = ps[where][0]; return (x + (-200 if x > 600 else 200), GROUND - 6)
    return None

def draw_items(ctx, t, b, ps):
    spec = (b.get('items') or {}).get('cyc')
    if spec is None: return
    if isinstance(spec, tuple):
        _, a, c, dl = spec
        pa = item_xy(a, ps) or (SHOP_X, GROUND - 6); pc = item_xy(c, ps) or pa
        p = sprog(t, b['t0'] + dl, 1.0)
        x = lerp(pa[0], pc[0], p)
        cycle(ctx, x, pa[1], 0.95, spin=x/68.0, tag=b.get('tagp') if p < 0.02 else None, face=1 if pc[0] >= pa[0] else -1)
    else:
        xy = item_xy(spec, ps)
        if xy and xy[0] < 1250:
            gl = b.get('glow') and (t*2) % 1 < 0.7
            cycle(ctx, *xy, 0.95, tag=None, glow=gl)

def pos_at(tl, i, t):
    return CS.pos_at(tl, i, t)

def draw_factory(tl):
    def draw(ctx, t):
        i = 0
        for j, b in enumerate(tl.beats):
            if t >= b['t0'] - 0.12: i = j
        b = tl.beats[i]; t0, t1 = b['t0'], b['t1']; sc = b['sc']
        z = 1.0 + 0.06*(1 - sprog(t, t0-0.12, 0.35)) + 0.015*prog(t, t0, t1-t0+0.5)
        ctx.save(); ctx.translate(W/2, H*0.45); ctx.scale(z, z); ctx.translate(-W/2, -H*0.45)
        ctx.set_source_surface(street()); ctx.paint(); CS.clouds(ctx, t, False)
        ps = pos_at(tl, i, t)
        if sc in ('hook', 'st', 'q', 'share'):
            talker = b['bub'][0] if 'bub' in b else None
            arm_of = b['pay'][0] if 'pay' in b else None
            draw_people(ctx, t, b, ps, talker, arm_of)
            draw_items(ctx, t, b, ps)
            if 'pay' in b:
                a, c, lab = b['pay']; pp = sprog(t, t0 + b.get('paydelay', 0.3), 1.1)
                (xa, ya), (xc, yc) = hand(ps, a), hand(ps, c)
                if pp > 0:
                    if pp < 1: note(ctx, lerp(xa, xc, pp), ya - 150*math.sin(math.pi*pp), lab, 1.0, 0.25*math.sin(pp*6))
                    else: note(ctx, xc + 40, ya - 40, lab, 0.9)
            if 'bub' in b:
                k, s, col = b['bub']
                if k in ps:
                    by = 470 if 'tag' in b else (470 if 'stampit' in b else 300)
                    if b.get('card'): by = 230
                    bubble(ctx, clamp(ps[k][0], 330, 750) if len(s) < 12 else W/2, by, s, prog(t, t0+0.2, 0.3), size=58 if len(s) < 12 else 52, col=col)
            if b.get('card'):
                ledger_card(ctx, W/2, 470, prog(t, t0+1.0, 0.35), (('ബിജു', '+₹500', '#2fa86a'), ('ലീല', '+₹500', '#2fa86a'), ('കുഞ്ഞപ്പൻ', '₹ ?', '#d9283b')))
            if 'sign' in b: sign(ctx, W/2, 330, b['sign'], prog(t, t0+0.2, 0.35))
            if 'stampit' in b:
                stamp(ctx, W/2, 270, b['stampit'], prog(t, t0+1.4, 0.35), size=96)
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
                    bubble(ctx, W/2, 290, 'കുഞ്ഞപ്പന് നഷ്ടം ₹?', prog(t, t0+0.15, 0.35), size=72)
                    pill(ctx, W/2, 460, 720, 96, '#2b2622', 'സൈക്കിൾ തിരിച്ചു കിട്ടി', size=48, p=prog(t, t0+0.9, 0.3))
                    for k, (qx, qy) in enumerate(((120, 600), (960, 600))):
                        text(ctx, '?', qx, qy + 10*math.sin(t*4+k), 120, '#ffd23f', alpha=prog(t, t0+0.3+k*0.1, 0.2))
            if sc == 'share':
                bubble(ctx, W/2, 360, 'ബുദ്ധിമാനായ കൂട്ടുകാരന് അയക്കൂ!', prog(t, t0, 0.3), size=48)
                for k, x in enumerate((300, 780)): text(ctx, '?', x, 560 + 10*math.sin(t*5+k), 120, '#ffd23f', alpha=prog(t, t0+0.4, 0.2))
        elif sc == 'think':
            ctx.set_source_rgba(0.05, 0.05, 0.15, 0.55); ctx.rectangle(0, 0, W, BAND); ctx.fill()
            bubble(ctx, W/2, 230, 'കുഞ്ഞപ്പന് നഷ്ടം ₹?', 1.0, size=66)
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

def comment_box(ctx, y, s, t, t0):
    rrect(ctx, 70, y, 940, 260, 26); paper(ctx, '#ffffff', 8, 10)
    ctx.arc(150, y+75, 40, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#8fc7e8')); ctx.fill()
    text(ctx, 'കമന്റ് ചേർക്കൂ...', 215, y+90, 40, '#9a9a9a', align='l')
    # type the word grapheme-cluster by cluster (never split a conjunct): reveal by whole word chunks
    parts = ['ഉ', 'ഉത്ത', 'ഉത്തരം']
    n = int(clamp((t-t0-0.3)/1.2)*len(parts) + 0.001); word = parts[min(n, len(parts))-1] if n else ''
    if word: text(ctx, word, 215, y+200, 74, '#2b2622', align='l')
    if (t*2) % 1 < 0.6: ctx.rectangle(215 + (text_w(ctx, word, 74) + 8 if word else 0), y+138, 7, 72); ctx.set_source_rgba(*hexc('#d9283b')); ctx.fill()

def follow_btn(ctx, x, y, t, following=False):
    pp = 1 + 0.07*math.sin(t*8)
    ctx.save(); ctx.translate(x, y); ctx.scale(pp, pp); rrect(ctx, -250, -62, 500, 124, 62)
    ctx.set_source_rgba(*hexc('#e62117' if not following else '#555555')); ctx.fill()
    ctx.select_font_face('Poppins ExtraBold', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(58)
    s = '+ Follow' if not following else 'Following'
    e = ctx.text_extents(s); ctx.move_to(-e.width/2 - e.x_bearing, 20); ctx.set_source_rgba(1, 1, 1, 1); ctx.show_text(s); ctx.new_path()
    ctx.restore()

def sfx_list(tl):
    sfx = CS.sfx_list(tl)
    for b in tl.beats:
        if 'stampit' in b: sfx.append((b['t0']+1.5, 'pop', 0.7))
        if b.get('card'): sfx.append((b['t0']+1.5, 'pop', 0.6))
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
