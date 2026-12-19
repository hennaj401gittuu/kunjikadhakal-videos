"""9:16 money-story Short (paper-cut Kerala street), ALL on-screen text in Malayalam (mltext). Added 19 Dec 2026 (run C).
Story: The Lost ₹500 Note - Raju buys ₹300 of mangoes from Kuttan on credit; that night Kuttan drops a ₹500 note,
Raju finds it and next morning pays his debt with it, Kuttan gives ₹200 change. Answer (never shown): ₹500 (ledger_drop.py).
New: mango()/basket() props, night street (dark overlay, moon, lamp glow), falling note + pick-up, credit-book sign with strike.
python3 drop_short.py stills | audio | render"""
import sys, math, os, random, cairo
sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/ml')
import mlpatch, mltext                      # must be first
import money as M
import wd
wd.W, wd.H = 1080, 1920; M.W, M.H = 1080, 1920
import change_short as CS
import cycle_short as CY
from wd import text, text_w, pill, render_raw
from pz import NARR, Timeline, clamp, prog, sprog, back, hexc, rrect, SR, lerp
import numpy as np, soundfile as sf
paper, person, note, bubble, stamp, sign, clock5 = M.paper, M.person, M.note, M.bubble, M.stamp, M.sign, M.clock5
caption, comment_box, follow_btn = CY.caption, CY.comment_box, CY.follow_btn
W, H = 1080, 1920
GROUND = CS.GROUND; BAND = CS.BAND
OUT = '/home/claude/money/outs_drop'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Lost_500_Note_Mini'


# ------------------------------------------------------------------ props
def mango(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.save(); ctx.scale(1.0, 0.78); ctx.arc(0, 0, 40, 0, 2*math.pi); ctx.restore(); paper(ctx, '#f6b21c', 2, 3)
    ctx.save(); ctx.scale(1.0, 0.78); ctx.arc(14, 6, 26, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(*hexc('#e2581f', 0.45)); ctx.fill()
    ctx.arc(-14, -12, 9, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
    ctx.move_to(-4, -30); ctx.curve_to(10, -60, 46, -56, 52, -44); ctx.curve_to(36, -30, 10, -28, -4, -30); ctx.close_path(); paper(ctx, '#3f9a45', 2, 2)
    ctx.restore()

def basket(ctx, x, y, s=1.0, n=7, tag=None):
    """woven basket of mangoes; (x,y) = bottom centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rnd = random.Random(3); pts = [(-70, -92), (-25, -98), (22, -96), (68, -90), (-46, -128), (2, -132), (46, -126)]
    for k, (mx, my) in enumerate(pts[:n]): mango(ctx, mx, my, 0.85, rnd.uniform(-0.4, 0.4))
    ctx.move_to(-115, -82); ctx.line_to(115, -82); ctx.line_to(88, 0); ctx.line_to(-88, 0); ctx.close_path(); paper(ctx, '#b07a3a', 4, 5)
    ctx.set_source_rgba(0.42, 0.25, 0.08, 0.55); ctx.set_line_width(4)
    for k in range(1, 4): yy = -82 + k*20; ctx.move_to(-115 + k*7, yy); ctx.line_to(115 - k*7, yy); ctx.stroke()
    for k in range(-4, 5): ctx.move_to(k*26, -82); ctx.line_to(k*20, 0); ctx.stroke()
    rrect(ctx, -122, -94, 244, 20, 9); paper(ctx, '#8a5a1c', 2, 3)
    if tag:
        rrect(ctx, -70, -40, 140, 48, 10); paper(ctx, '#fff4dc', 2, 3); text(ctx, tag, 0, -5, 36, '#b5452f')
    ctx.restore()

def bignote(ctx, x, y, p, t, mark=0.0):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc*2.5, sc*2.5); ctx.rotate(-0.06)
    note(ctx, 0, 0, '₹500', 1.0)
    ctx.restore()
    if mark > 0:                                         # Kuttan's little pen mark "K"-tick + red circle
        mx, my = x + 150, y + 50
        ctx.save(); ctx.set_source_rgba(*hexc('#1a3fbf')); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(mx-28, my); ctx.line_to(mx-6, my+18); ctx.line_to(mx+30, my-22); ctx.stroke(); ctx.restore()
        ctx.save(); ctx.set_source_rgba(*hexc('#d9283b')); ctx.set_line_width(10)
        ctx.arc(mx, my, 66, -math.pi/2, -math.pi/2 + 2*math.pi*clamp(mark)); ctx.stroke(); ctx.restore()

TABLE_Y = GROUND - 150
def table(ctx):
    rrect(ctx, 350, TABLE_Y, 380, 146, 8); paper(ctx, '#9b6a3c', 4, 5)
    for k in range(1, 4): ctx.rectangle(350 + k*95 - 2, TABLE_Y+18, 4, 128); ctx.set_source_rgba(0.3, 0.17, 0.06, 0.35); ctx.fill()
    rrect(ctx, 330, TABLE_Y-14, 420, 30, 8); paper(ctx, '#6b4428', 3, 4)
    for k in range(10):
        ctx.arc(350 + k*42, TABLE_Y+16, 21, 0, math.pi); ctx.set_source_rgba(*hexc('#ffffff' if k % 2 else '#2fa86a')); ctx.fill()

def creditbook(ctx, x, y, p, strike=0.0):
    """paper credit book page: പറ്റ് - രാജു ₹300"""
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc); ctx.rotate(-0.03)
    rrect(ctx, -300, -120, 600, 240, 12); paper(ctx, '#fffaf0', 6, 8)
    for k in range(4): ctx.rectangle(-280, -60 + k*48, 560, 3); ctx.set_source_rgba(0.3, 0.5, 0.8, 0.35); ctx.fill()
    ctx.rectangle(-220, -120, 4, 240); ctx.set_source_rgba(0.85, 0.3, 0.3, 0.6); ctx.fill()
    text(ctx, 'പറ്റ് ബുക്ക്', 40, -70, 46, '#b5452f')
    text(ctx, 'രാജു  ₹300', 40, 40, 74, '#1a3fbf')
    if strike > 0:
        ctx.set_source_rgba(*hexc('#d9283b')); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-150, 10); ctx.line_to(-150 + 400*clamp(strike), 10 - 10*clamp(strike)); ctx.stroke()
    ctx.restore()

# ------------------------------------------------------------------ background
_bg = {}
def street(night=False):
    if night in _bg: return _bg[night]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    g = cairo.LinearGradient(0, 0, 0, 900); g.add_color_stop_rgba(0, *hexc('#f59a5e')); g.add_color_stop_rgba(1, *hexc('#fcd9a8'))
    ctx.set_source(g); ctx.paint()
    if not night:
        ctx.arc(800, 300, 170, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff3d6', 0.55)); ctx.fill()
        ctx.arc(800, 300, 125, 0, 2*math.pi); paper(ctx, '#fffaf0', 0, 0)
    rnd = random.Random(11)
    for k, (y0, col) in enumerate(((640, '#5fb3a7'), (700, '#3f978d'), (760, '#2b7a73'))):
        ctx.move_to(0, H); ph = rnd.uniform(0, 6)
        for xx in range(0, W+40, 40): ctx.line_to(xx, y0 + 40*math.sin(xx/220 + ph + k))
        ctx.line_to(W, H); ctx.close_path(); paper(ctx, col, 0, -6)
    for px in (40, 1030):
        ctx.set_source_rgba(*hexc('#2a5a3a')); ctx.set_line_width(14)
        ctx.move_to(px, 800); ctx.curve_to(px+10, 700, px+20, 620, px+20, 540); ctx.stroke()
        for kk in range(7):
            a = -math.pi/2 + (kk-3)*0.5
            ctx.move_to(px+20, 540); ctx.curve_to(px+20+math.cos(a)*70, 540+math.sin(a)*60, px+20+math.cos(a)*130, 540+math.sin(a)*80+30, px+20+math.cos(a)*150, 540+math.sin(a)*70+70)
            ctx.set_line_width(10); ctx.stroke()
    for i, (nm, x0, w0, col, roof) in enumerate((('കുട്ടൻ പഴക്കട', 20, 560, '#fbe3a0', '#2f8a4a'), ('മിനി ടെയ്‌ലേഴ്സ്', 610, 450, '#cfe3f4', '#b5452f'))):
        top = 660 + i*20
        ctx.rectangle(x0, top, w0, GROUND - top); paper(ctx, col)
        ctx.move_to(x0-20, top+10); ctx.line_to(x0+w0/2, top-70); ctx.line_to(x0+w0+20, top+10); ctx.close_path(); paper(ctx, roof)
        bx, bw = (x0+250, 295) if i == 0 else (x0+12, 240)
        rrect(ctx, bx, top+20, bw, 68, 10); paper(ctx, '#2b2622')
        fs = min(46, 46*(bw-28)/text_w(ctx, nm, 46)); text(ctx, nm, bx+bw/2, top+54+fs*0.34, fs, '#ffe9a8')
        for k in range(7):
            ctx.rectangle(x0+k*w0/7, top+96, w0/7, 22); ctx.set_source_rgba(*hexc('#ffffff' if k % 2 else ('#2f8a4a' if i == 0 else '#d9483b'))); ctx.fill()
        rrect(ctx, x0+30, top+140, 130, GROUND-top-140, 8); paper(ctx, '#6b4428')
        rrect(ctx, x0+w0-190, top+150, 150, 110, 8); paper(ctx, '#fff4dc')
    for k in range(4): mango(ctx, 395 + k*44, 870 + (k % 2)*8, 0.6, 0.2*k)     # mangoes painted on Kuttan's window
    if night:
        ctx.rectangle(0, 0, W, BAND); ctx.set_source_rgba(0.03, 0.05, 0.2, 0.62); ctx.fill()
        for k in range(60): ctx.arc(rnd.uniform(0, W), rnd.uniform(0, 560), rnd.uniform(1, 3), 0, 2*math.pi); ctx.set_source_rgba(1, 1, 0.9, rnd.uniform(0.4, 0.9)); ctx.fill()
        ctx.arc(820, 260, 95, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff6d0', 0.25)); ctx.fill()
        ctx.arc(820, 260, 70, 0, 2*math.pi); paper(ctx, '#fff6d0', 0, 0)
        ctx.arc(848, 246, 62, 0, 2*math.pi); ctx.set_source_rgba(0.07, 0.09, 0.27, 1); ctx.fill()
        # street lamp with warm pool of light
        ctx.rectangle(586, 620, 14, GROUND-620); paper(ctx, '#3a3a4a', 2, 2)
        ctx.move_to(593, 630); ctx.curve_to(593, 590, 640, 590, 660, 600); ctx.set_source_rgba(*hexc('#3a3a4a')); ctx.set_line_width(10); ctx.stroke()
        gl = cairo.RadialGradient(660, 640, 10, 660, 1000, 520); gl.add_color_stop_rgba(0, 1, 0.9, 0.55, 0.55); gl.add_color_stop_rgba(1, 1, 0.9, 0.55, 0)
        ctx.move_to(660, 620); ctx.line_to(380, GROUND); ctx.line_to(940, GROUND); ctx.close_path(); ctx.set_source(gl); ctx.fill()
        ctx.arc(662, 614, 20, 0, 2*math.pi); paper(ctx, '#ffe9a0', 0, 0)
        ctx.rectangle(0, GROUND-6, W, 30); paper(ctx, '#5b4a6a', 0, -4)
    else:
        ctx.rectangle(0, GROUND-6, W, 30); paper(ctx, '#c9a57a', 0, -4)
    ctx.move_to(0, BAND+12)
    for xx in range(0, W+30, 30): ctx.line_to(xx, BAND + 8*math.sin(xx*0.37) + 4*math.sin(xx*1.3))
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); paper(ctx, '#1e3a8a', 0, -6)
    ctx.set_source_rgba(1, 1, 1, 0.04)
    for k in range(250):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(BAND, H), rnd.uniform(1, 3), 0, 2*math.pi); ctx.fill()
    _bg[night] = surf
    return surf

CH = {'V': ('കുട്ടൻ', '#2f6fd6', '#f4f1e8', False), 'C': ('രാജു', '#c0502a', '#3a3a50', False)}

# ------------------------------------------------------------------ beats
VX, CX = 200, 880
P = dict(V=VX, C=CX)
BEATS = [
 dict(id='h1', sc='hook', ml='നിങ്ങൾക്ക് ബുദ്ധിയുണ്ടോ? നമുക്ക് നോക്കാം!', cap='നിങ്ങൾക്ക് *ബുദ്ധിയുണ്ടോ?* നമുക്ക് *നോക്കാം!*', pos=P, tb='basket'),
 dict(id='s1', sc='st', ml='കുട്ടന് ഒരു പഴക്കടയുണ്ട്.', cap='*കുട്ടന്* ഒരു *പഴക്കട* ഉണ്ട്', pos=dict(V=VX), tb='basket'),
 dict(id='s2', sc='st', ml='രാജു വന്ന്, മുന്നൂറ് രൂപയുടെ മാങ്ങ വാങ്ങി.', cap='*രാജു* വന്ന് *₹300* ന്റെ *മാങ്ങ* വാങ്ങി', pos=P, walk=['C'], tb='basket_go', sign='മാങ്ങ ₹300'),
 dict(id='s3', sc='st', ml='പക്ഷേ, കയ്യിൽ പൈസയില്ല. നാളെ തരാം എന്ന് പറഞ്ഞു.', cap='കയ്യിൽ *പൈസയില്ല!* *നാളെ തരാം!*', pos=P, tb='held', bub=('C', 'നാളെ തരാം!', '#2b2622'), book=True),
 dict(id='n1', sc='night', ml='അന്ന് രാത്രി, കുട്ടൻ കട അടച്ച് വീട്ടിലേക്ക് നടന്നു.', cap='അന്ന് *രാത്രി,* കുട്ടൻ കട അടച്ച് *വീട്ടിലേക്ക്*'),
 dict(id='n2', sc='night', ml='പോക്കറ്റിൽ നിന്ന്, ഒരു അഞ്ഞൂറ് രൂപ നോട്ട്, റോഡിൽ വീണു!', cap='പോക്കറ്റിൽ നിന്ന് *₹500 നോട്ട്* റോഡിൽ *വീണു!*'),
 dict(id='n3', sc='night', ml='പിന്നാലെ വന്ന രാജു, ആ നോട്ട് കണ്ടു. എടുത്തു.', cap='പിന്നാലെ വന്ന *രാജു* ആ നോട്ട് *എടുത്തു*'),
 dict(id='m1', sc='st', ml='പിറ്റേന്ന് രാവിലെ, രാജു ആ അഞ്ഞൂറ് രൂപ, കുട്ടന് കൊടുത്തു.', cap='*പിറ്റേന്ന് രാവിലെ* രാജു ആ *₹500* കുട്ടന് കൊടുത്തു', pos=P, walk=['C'], pay=('C', 'V', '₹500'), paydelay=1.8, tb='empty'),
 dict(id='m2', sc='st', ml='കുട്ടൻ മുന്നൂറ് രൂപ കടം വെട്ടി, ഇരുനൂറ് രൂപ ബാക്കി കൊടുത്തു.', cap='*₹300* കടം വെട്ടി, *₹200 ബാക്കി* കൊടുത്തു', pos=P, pay=('V', 'C', '₹200'), paydelay=2.2, tb='empty', book=True, strike=True),
 dict(id='x1', sc='close', ml='പക്ഷേ, ആ നോട്ടിൽ ഒരു അടയാളം!', cap='പക്ഷേ ആ നോട്ടിൽ ഒരു *അടയാളം!*'),
 dict(id='x2', sc='close', ml='അത് കുട്ടന്റെ സ്വന്തം നോട്ടായിരുന്നു! രാത്രി വീണുപോയ അതേ നോട്ട്!', cap='അത് *കുട്ടന്റെ സ്വന്തം* നോട്ട്! രാത്രി *വീണുപോയത്!*', own=True),
 dict(id='q1', sc='q', ml='ഇനി ചോദ്യം.', cap='ഇനി *ചോദ്യം:*', pos=P, tb='empty'),
 dict(id='q2', sc='q', pre=0.3, ml='കുട്ടന്, ആകെ എത്ര രൂപ നഷ്ടം?', cap='കുട്ടന് ആകെ എത്ര രൂപ *നഷ്ടം?*', pos=P, tb='empty'),
 dict(id='th', sc='think', ml='ഉത്തരം ആലോചിക്കൂ!', cap='ഉത്തരം *ആലോചിക്കൂ...*', post=4.3),
 dict(id='c1', sc='cta', ml='നിങ്ങളുടെ ഉത്തരം കമന്റ് ചെയ്യൂ!', cap='*ഉത്തരം* കമന്റ് ചെയ്യൂ!'),
 dict(id='c2', sc='share', ml='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന കൂട്ടുകാരന് അയക്കൂ!', cap='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന *കൂട്ടുകാരന്* അയക്കൂ!', pos=dict(V=300, C=780)),
 dict(id='c3', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', cap='കൂടുതൽ രഹസ്യങ്ങൾക്ക് *ഫോളോ* ചെയ്യൂ!', post=1.0),
]

S = 1.12
def one(ctx, k, x, t, moving=False, talk=0.0, arm=0.0, face=None, name=None, bob=True):
    nm, sh, lo, fem = CH[k]
    face = face if face is not None else (1 if k == 'V' else -1)
    y = GROUND - 10 - (abs(math.sin(t*12))*18 if (moving and bob) else 0)
    person(ctx, x, y, S, sh, lo, fem, talk, arm, face, name, t)
    if k == 'V': CS.stripes(ctx, x, y, S, t)
    if k == 'C': CS.capx(ctx, x, y, S, face, t)

def draw_people(ctx, t, b, ps, talker=None, arm_of=None):
    for k in ('V', 'C'):
        if k not in ps: continue
        x, moving = ps[k]
        if x > 1250: continue
        talk = abs(math.sin(t*13))*0.8 if (talker == k and b['t0'] < t < b['t1']) else 0
        arm = clamp(prog(t, b['t0'] + b.get('paydelay', 0.3) - 0.3, 0.4)) if arm_of == k else 0.0
        if b.get('tb') == 'held' and k == 'C': arm = 0.6
        one(ctx, k, x, t, moving, talk, arm, name=nm_if(b, moving, k))

def nm_if(b, moving, k): return CH[k][0] if b['sc'] in ('st', 'hook') and not moving else None

def hand(ps, k): return ps[k][0], GROUND - 300*S

def draw_table(ctx, t, b, ps):
    k = b.get('tb')
    if not k: return
    table(ctx); t0 = b['t0']; ty = TABLE_Y - 14; cx = 540
    if k == 'basket': basket(ctx, cx, ty, 1.15, 7, '₹300')
    elif k == 'empty':
        for j in range(3): mango(ctx, 440 + j*100, ty - 26, 0.7, 0.3*j)
    elif k == 'basket_go':
        p = sprog(t, t0 + 2.2, 1.0); x = lerp(cx, ps['C'][0] - 150, p)
        basket(ctx, x, ty - 150*math.sin(math.pi*p) + 40*p, 1.15 - 0.15*p, 7, '₹300')
    elif k == 'held':
        basket(ctx, ps['C'][0] - 150, ty + 40, 1.0, 7, '₹300')

def night(ctx, t, b, tl):
    """n1: Kuttan walks home under the lamp; n2: the note falls; n3: Raju walks in and picks it up"""
    a, c = tl.by['n1'], tl.by['n3']
    drop_t = tl.by['n2']['t0'] + 0.9
    kx = lerp(140, 1300, sprog(t, a['t0'] + 0.2, (c['t0'] - a['t0']) - 0.3))
    if kx < 1250: one(ctx, 'V', kx, t, True)
    nx = 660                                                           # where the note lands (in the lamp light)
    rx = lerp(1300, nx + 150, sprog(t, c['t0'] + 0.1, 1.6))
    pick = prog(t, c['t0'] + 1.9, 0.6)
    if t >= drop_t:
        f = clamp((t - drop_t)/0.9)
        if pick <= 0:
            y = lerp(GROUND - 330, GROUND - 22, f*f); ang = 0.6*math.sin(f*9)*(1 - f)
            x = lerp(nx - 60, nx, f)
            if f >= 1:
                ctx.arc(nx, GROUND - 22, 120, 0, 2*math.pi); ctx.set_source_rgba(1, 0.95, 0.5, 0.18 + 0.1*math.sin(t*6)); ctx.fill()
            note(ctx, x, y, '₹500', 0.8, ang if f < 1 else -0.08)
        else:
            note(ctx, lerp(nx, rx - 70, pick), lerp(GROUND - 22, GROUND - 330, pick), '₹500', 0.8, 0.1)
    if t >= c['t0'] - 0.1:
        one(ctx, 'C', rx, t, rx > nx + 152, 0, 0.8*pick)
    if b['id'] == 'n2' and t > drop_t:
        bubble(ctx, nx, 420, 'വീണു!', prog(t, drop_t + 0.6, 0.3), size=70, col='#d9283b')
    if b['id'] == 'n3' and pick > 0.5:
        bubble(ctx, W/2, 420, 'ഹായ്, ₹500!', prog(t, c['t0'] + 2.3, 0.3), size=66, col='#2fa86a')

def closeup(ctx, t, b):
    t0 = b['t0']
    ctx.set_source_rgba(0.06, 0.07, 0.18, 0.72); ctx.rectangle(0, 0, W, BAND); ctx.fill()
    ctx.save(); ctx.rectangle(0, 0, W, BAND); ctx.clip(); ctx.translate(W/2, 700); ctx.rotate(t*0.15)
    for k in range(14):
        a = k*2*math.pi/14; ctx.move_to(0, 0); ctx.line_to(math.cos(a)*900, math.sin(a)*900); ctx.line_to(math.cos(a+0.2)*900, math.sin(a+0.2)*900); ctx.close_path(); ctx.set_source_rgba(1, 0.85, 0.35, 0.10); ctx.fill()
    ctx.restore()
    if not b.get('own'):
        bignote(ctx, W/2, 720, prog(t, t0, 0.4), t, mark=prog(t, t0 + 1.0, 0.6))
        bubble(ctx, W/2, 300, 'ഈ അടയാളം...?', prog(t, t0 + 0.5, 0.3), size=70)
    else:
        bignote(ctx, W/2, 720, 1.0, t, mark=1.0)
        stamp(ctx, W/2, 330, 'കുട്ടന്റെ നോട്ട്!', prog(t, t0 + 0.9, 0.35), size=96)
        # night flashback strip: the same note falling
        p = prog(t, t0 + 1.8, 0.4)
        if p > 0:
            ctx.save(); rrect(ctx, 140, 940, 800, 210, 20); ctx.set_source_rgba(0.05, 0.07, 0.25, 0.92*p); ctx.fill_preserve()
            ctx.set_source_rgba(1, 1, 1, 0.8*p); ctx.set_line_width(5); ctx.stroke(); ctx.restore()
            ctx.arc(250, 1000, 26, 0, 2*math.pi); ctx.set_source_rgba(1, 0.96, 0.8, p); ctx.fill()
            f = clamp((t - t0 - 1.9)/1.0)
            note(ctx, 540, lerp(990, 1100, f*f), '₹500', 0.6, 0.5*(1 - f))
            text(ctx, 'രാത്രി', 820, 1060, 50, '#ffe25a', alpha=p)

def draw_factory(tl):
    def draw(ctx, t):
        i = 0
        for j, b in enumerate(tl.beats):
            if t >= b['t0'] - 0.12: i = j
        b = tl.beats[i]; t0, t1 = b['t0'], b['t1']; sc = b['sc']
        z = 1.0 + 0.06*(1 - sprog(t, t0-0.12, 0.35)) + 0.015*prog(t, t0, t1-t0+0.5)
        ctx.save(); ctx.translate(W/2, H*0.45); ctx.scale(z, z); ctx.translate(-W/2, -H*0.45)
        ctx.set_source_surface(street(sc == 'night')); ctx.paint(); CS.clouds(ctx, t, sc == 'night')
        if sc == 'night': ctx.set_source_surface(street(True)); ctx.rectangle(0, 0, W, 560); ctx.fill(); night(ctx, t, b, tl)  # stars over clouds
        if sc in ('hook', 'st', 'q', 'share'):
            ps = CS.pos_at(tl, i, t)
            draw_table(ctx, t, b, ps)
            draw_people(ctx, t, b, ps, b['bub'][0] if 'bub' in b else None, b['pay'][0] if 'pay' in b else None)
            if 'pay' in b:
                a, c, lab = b['pay']; pp = sprog(t, t0 + b.get('paydelay', 0.3), 1.1)
                (xa, ya), (xc, yc) = hand(ps, a), hand(ps, c)
                if 0 < pp < 1: note(ctx, lerp(xa, xc, pp), ya - 190*math.sin(math.pi*pp), lab, 1.0, 0.25*math.sin(pp*6))
                elif pp >= 1: note(ctx, xc + (40 if c == 'V' else -40), ya + 40, lab, 0.9)
            if 'sign' in b: sign(ctx, W/2, 300, b['sign'], prog(t, t0+0.2, 0.35))
            if b.get('book'):
                creditbook(ctx, W/2, 330, prog(t, t0 + (1.2 if not b.get('strike') else 0.1), 0.35), prog(t, t0 + 1.0, 0.6) if b.get('strike') else 0)
            if 'bub' in b:
                k, s, col = b['bub']; bubble(ctx, 760, 590, s, prog(t, t0+0.4, 0.3), size=58, col=col)
            if b['id'] == 'm1': sign(ctx, W/2, 230, 'പിറ്റേന്ന് രാവിലെ', prog(t, t0+0.1, 0.3))
            if sc == 'hook':
                CS.bulb(ctx, W/2, 300, prog(t, t0+0.05, 0.3), t)
                text(ctx, '?', 130, 520 + 12*math.sin(t*4), 140, '#ffd23f', stroke='#2b2622', sw=9); text(ctx, '?', 950, 500 + 12*math.sin(t*4+1), 140, '#ffd23f', stroke='#2b2622', sw=9)
            if sc == 'q':
                if b['id'] == 'q1':
                    p = back(prog(t, t0+0.1, 0.4)); ctx.save(); ctx.translate(W/2, 360); ctx.scale(max(p, 0.01), max(p, 0.01))
                    ctx.arc(0, 0, 170, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffd23f', 0.25)); ctx.fill()
                    text(ctx, '?', 0, 110, 330, '#ffd23f', stroke='#2b2622', sw=14); ctx.restore()
                    bubble(ctx, 850, 230, '-₹ ???', prog(t, t0+0.5, 0.3), size=60, col='#d9283b')
                else:
                    bubble(ctx, W/2, 230, 'കുട്ടന് നഷ്ടം ₹?', prog(t, t0+0.15, 0.35), size=76, col='#d9283b')
                    pill(ctx, W/2, 380, 900, 86, '#2f8a4a', 'മാങ്ങ ₹300 കടമായി കൊടുത്തു', size=42, p=prog(t, t0+0.6, 0.3))
                    pill(ctx, W/2, 480, 900, 86, '#2b2622', 'സ്വന്തം ₹500 റോഡിൽ വീണു', size=42, p=prog(t, t0+1.0, 0.3))
                    pill(ctx, W/2, 580, 900, 86, '#a3232f', 'അതേ ₹500 കിട്ടി, ₹200 ബാക്കി കൊടുത്തു', size=40, p=prog(t, t0+1.4, 0.3))
            if sc == 'share':
                bubble(ctx, W/2, 360, 'ബുദ്ധിമാനായ കൂട്ടുകാരന് അയക്കൂ!', prog(t, t0, 0.3), size=48)
                for k, x in enumerate((300, 780)): text(ctx, '?', x, 600 + 10*math.sin(t*5+k), 120, '#ffd23f', stroke='#2b2622', sw=8, alpha=prog(t, t0+0.4, 0.2))
        elif sc == 'close': closeup(ctx, t, b)
        elif sc == 'think':
            ctx.set_source_rgba(0.05, 0.05, 0.15, 0.55); ctx.rectangle(0, 0, W, BAND); ctx.fill()
            bubble(ctx, W/2, 230, 'കുട്ടന് നഷ്ടം ₹?', 1.0, size=70, col='#d9283b')
            clock5(ctx, W/2, 600, t, b['t1'] + 0.1, r=170)
            basket(ctx, 230, 1060, 0.95, 7, '₹300'); note(ctx, 850, 960, '₹500', 1.1, -0.1)
            pill(ctx, W/2, 1120, 560, 100, '#d9483b', 'ആലോചിക്കൂ...', size=58, p=prog(t, t0, 0.3))
        elif sc in ('cta', 'follow'):
            ctx.set_source_rgba(0.05, 0.05, 0.15, 0.45); ctx.rectangle(0, 0, W, BAND); ctx.fill()
            comment_box(ctx, 300, 'ഉത്തരം', t, tl.by['c1']['t0'])
            if sc == 'follow':
                follow_btn(ctx, W/2, 820, t, following=(t - t0) > 2.6)
                text(ctx, 'എല്ലാ ദിവസവും പുതിയ കടങ്കഥകൾ', W/2, 1020, 54, '#ffd23f')
            else: pill(ctx, W/2, 720, 760, 100, '#2fa86a', 'ഉത്തരം കമന്റ് ചെയ്യൂ!', size=54, p=prog(t, t0+0.2, 0.3))
        ctx.restore()
        fl = 1 - prog(t, t0 - 0.12, 0.12)
        if 0 < fl < 1 and i: ctx.set_source_rgba(1, 1, 1, 0.25*fl); ctx.paint()
        caption(ctx, b.get('cap'), t, t0, t1)
    return draw

def sfx_list(tl):
    sfx = CS.sfx_list(tl)
    for b in tl.beats:
        t0 = b['t0']
        if b['id'] == 'n2': sfx += [(t0+0.9, 'whoosh', 0.35), (t0+1.8, 'pop', 0.5), (t0+1.5, 'pop', 0.5)]
        if b['id'] == 'n3': sfx += [(t0+1.9, 'coin', 0.5)]
        if b['id'] == 'x1': sfx += [(t0+1.0, 'pop', 0.6)]
        if b['id'] == 'x2': sfx += [(t0+1.0, 'pop', 0.7), (t0+1.1, 'wrong', 0.4)]
        if b.get('tb') == 'basket_go': sfx.append((t0+3.2, 'pop', 0.6))
        if b.get('strike'): sfx.append((t0+1.0, 'whoosh', 0.3))
    return sfx

if __name__ == '__main__':
    fake = 'fake' in sys.argv
    if fake:
        import pz; pz.voice = lambda *a, **k: None
        for b in BEATS: b['dur'] = max(1.5, len(b['ml'])*0.075)
        tl = Timeline([dict(b, ml=None) for b in BEATS], lead=0.15, gap=0.2, think=0)
    else:
        tl = Timeline(BEATS, lead=0.15, gap=0.2, think=0, spk=NARR)
    total = tl.end + 0.4
    draw = draw_factory(tl)
    print('TOTAL', round(total, 1)); [print(b['id'], round(b['t0'], 2), round(b['d'], 2)) for b in tl.beats]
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
