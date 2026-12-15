"""9:16 money-story Short (paper-cut Kerala market), ALL on-screen text in Malayalam (mltext).
Story: Suku's Fake Weight - buys 8 kg sardines at 200/kg, sells "at cost" 200/kg, but his 1 kg weight is really 800 g.
Answer (never shown): profit 400 - verified in ledger_weight.py.
python3 weight_short.py stills | audio | render"""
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
OUT = '/home/claude/money/outs_wt'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Fake_Weight_Fish_Mini'

# ------------------------------------------------------------------ props
def fish(ctx, x, y, s=1.0, ang=0.0):
    """paper sardine (mathi)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(-62, 0); ctx.curve_to(-30, -24, 25, -24, 55, 0); ctx.curve_to(25, 22, -30, 22, -62, 0); ctx.close_path(); paper(ctx, '#a9c4d6', 2, 3)
    ctx.move_to(48, 0); ctx.line_to(84, -20); ctx.line_to(74, 0); ctx.line_to(84, 20); ctx.close_path(); paper(ctx, '#7f9fb5', 2, 3)
    ctx.move_to(-50, -5); ctx.curve_to(-25, -20, 25, -20, 48, -3); ctx.curve_to(20, -8, -25, -8, -50, -5); ctx.close_path(); ctx.set_source_rgba(*hexc('#3f6b8a')); ctx.fill()
    ctx.arc(-42, -3, 6, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill(); ctx.arc(-42, -3, 3, 0, 2*math.pi); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
    ctx.arc(-28, 0, 12, -1.1, 1.1); ctx.set_source_rgba(*hexc('#5d7f97')); ctx.set_line_width(2.5); ctx.stroke()
    ctx.restore()

def heap(ctx, x, y, n, s=0.62, seed=4):
    """pile of n fish on a base line centred at (x,y)"""
    rnd = random.Random(seed); row = 4; k = 0; lv = 0
    while k < n and row > 0:
        for j in range(row):
            if k >= n: break
            fish(ctx, x + (j - (row-1)/2)*54*s*1.5, y - 14*s - lv*27*s, s, rnd.uniform(-0.18, 0.18)); k += 1
        row = max(1, row-1) if lv else row; lv += 1

def crate(ctx, x, y, n, s=1.0, tag=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -140, -100, 280, 60, 10); ctx.set_source_rgba(*hexc('#1d4f78')); ctx.fill()
    heap(ctx, 0, -62, n, 0.75)
    rrect(ctx, -150, -82, 300, 82, 12); paper(ctx, '#2f80b8', 4, 5)
    for k in range(5): rrect(ctx, -126 + k*54, -60, 36, 16, 8); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
    if tag: text(ctx, tag, 0, -10, 36, '#ffffff')
    ctx.restore()

def weight(ctx, x, y, s=1.0, lab='1 കിലോ', col='#4a4f58', labcol='#ffffff', size=30):
    """iron weight; (x,y) = bottom centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, -92, 17, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2d3138')); ctx.set_line_width(9); ctx.stroke()
    ctx.move_to(-62, 0); ctx.line_to(-52, -66); ctx.curve_to(-48, -80, 48, -80, 52, -66); ctx.line_to(62, 0); ctx.close_path(); paper(ctx, col, 3, 4)
    ctx.move_to(-54, -8); ctx.line_to(-45, -64); ctx.line_to(-34, -67); ctx.line_to(-40, -8); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.fill()
    if lab: text(ctx, lab, 2, -24, size, labcol)
    ctx.restore()

def scale_(ctx, x, y, s=1.0, tilt=0.0, w=True, nf=0):
    """hand balance on a stand; (x,y) = base centre; tilt>0 = right (fish) pan down"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -70, -20, 140, 20, 8); paper(ctx, '#8a5a1c', 3, 4)
    rrect(ctx, -9, -232, 18, 216, 8); paper(ctx, '#c9922e', 3, 4)
    L = 130; a = tilt
    ends = [(-L*math.cos(a), -222 - L*math.sin(a)), (L*math.cos(a), -222 + L*math.sin(a))]
    ctx.move_to(*ends[0]); ctx.line_to(*ends[1]); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc('#8a5a1c')); ctx.set_line_width(18); ctx.stroke()
    ctx.move_to(*ends[0]); ctx.line_to(*ends[1]); ctx.set_source_rgba(*hexc('#e0b04a')); ctx.set_line_width(11); ctx.stroke()
    ctx.arc(0, -222, 15, 0, 2*math.pi); paper(ctx, '#f2cf6b', 2, 2)
    for k, (ex, ey) in enumerate(ends):
        py = ey + 130
        ctx.set_source_rgba(*hexc('#6b5a3a')); ctx.set_line_width(3.5)
        for dx in (-66, 66): ctx.move_to(ex, ey); ctx.line_to(ex+dx, py)
        ctx.stroke()
        if k == 0 and w: weight(ctx, ex, py+2, 0.82)
        if k == 1 and nf: heap(ctx, ex, py+2, nf, 0.5)
        ctx.move_to(ex-74, py); ctx.curve_to(ex-50, py+34, ex+50, py+34, ex+74, py); ctx.close_path(); paper(ctx, '#d8dde2', 3, 4)
    ctx.restore()

TABLE_Y = GROUND - 150
def table(ctx):
    rrect(ctx, 350, TABLE_Y, 380, 146, 8); paper(ctx, '#9b6a3c', 4, 5)
    for k in range(1, 4): ctx.rectangle(350 + k*95 - 2, TABLE_Y+18, 4, 128); ctx.set_source_rgba(0.3, 0.17, 0.06, 0.35); ctx.fill()
    rrect(ctx, 330, TABLE_Y-14, 420, 30, 8); paper(ctx, '#6b4428', 3, 4)
    for k in range(10):
        ctx.arc(350 + k*42, TABLE_Y+16, 21, 0, math.pi); ctx.set_source_rgba(*hexc('#ffffff' if k % 2 else '#2f80b8')); ctx.fill()

# ------------------------------------------------------------------ background
_bg = {}
def street():
    if 0 in _bg: return _bg[0]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    g = cairo.LinearGradient(0, 0, 0, 900); g.add_color_stop_rgba(0, *hexc('#f59a5e')); g.add_color_stop_rgba(1, *hexc('#fcd9a8'))
    ctx.set_source(g); ctx.paint()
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
    for i, (nm, x0, w0, col, roof) in enumerate((('സുകു മീൻകട', 20, 560, '#a9d6ea', '#1f6f9c'), ('രമ സ്റ്റോഴ്സ്', 610, 450, '#f6d48a', '#b5452f'))):
        top = 660 + i*20
        ctx.rectangle(x0, top, w0, GROUND - top); paper(ctx, col)
        ctx.move_to(x0-20, top+10); ctx.line_to(x0+w0/2, top-70); ctx.line_to(x0+w0+20, top+10); ctx.close_path(); paper(ctx, roof)
        bx, bw = (x0+260, 285) if i == 0 else (x0+12, 225)
        rrect(ctx, bx, top+20, bw, 68, 10); paper(ctx, '#2b2622')
        fs = min(46, 46*(bw-28)/text_w(ctx, nm, 46)); text(ctx, nm, bx+bw/2, top+54+fs*0.34, fs, '#ffe9a8')
        for k in range(7):
            ctx.rectangle(x0+k*w0/7, top+96, w0/7, 22); ctx.set_source_rgba(*hexc('#ffffff' if k % 2 else ('#2f80b8' if i == 0 else '#d9483b'))); ctx.fill()
        rrect(ctx, x0+30, top+140, 130, GROUND-top-140, 8); paper(ctx, '#6b4428')
        rrect(ctx, x0+w0-190, top+150, 150, 110, 8); paper(ctx, '#fff4dc')
    # fish poster on Suku's window, window bars on the other shop
    fish(ctx, 460, 866, 0.8, -0.1)
    ctx.set_source_rgba(0.4, 0.25, 0.1, 0.6); ctx.set_line_width(5); ctx.move_to(945, 830); ctx.line_to(945, 940); ctx.stroke()
    ctx.rectangle(0, GROUND-6, W, 30); paper(ctx, '#c9a57a', 0, -4)
    ctx.move_to(0, BAND+12)
    for xx in range(0, W+30, 30): ctx.line_to(xx, BAND + 8*math.sin(xx*0.37) + 4*math.sin(xx*1.3))
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); paper(ctx, '#1e3a8a', 0, -6)
    ctx.set_source_rgba(1, 1, 1, 0.04)
    for k in range(250):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(BAND, H), rnd.uniform(1, 3), 0, 2*math.pi); ctx.fill()
    _bg[0] = surf
    return surf

CH = {'V': ('സുകു', '#2f6fd6', '#f4f1e8', False), 'C': ('ജോസ്', '#c0502a', '#3a3a50', False), 'M': ('രമ', '#d0457a', '#e8a33a', True)}

# ------------------------------------------------------------------ beats
VX, CX = 200, 880
P = dict(V=VX, C=CX); R = dict(V=VX, M=CX)
BEATS = [
 dict(id='h1', sc='hook', ml='നിങ്ങൾക്ക് ബുദ്ധിയുണ്ടോ? നമുക്ക് നോക്കാം!', cap='നിങ്ങൾക്ക് *ബുദ്ധിയുണ്ടോ?* നമുക്ക് *നോക്കാം!*', pos=R, tb='scale'),
 dict(id='s1', sc='st', ml='സുകുവിന് ചന്തയിൽ ഒരു മീൻകടയുണ്ട്.', cap='*സുകുവിന്* ചന്തയിൽ ഒരു *മീൻകട* ഉണ്ട്', pos=dict(V=VX), tb='empty'),
 dict(id='s2', sc='st', ml='രാവിലെ ജോസിന്റെ കയ്യിൽ നിന്ന്, എട്ട് കിലോ മത്തി വാങ്ങി.', cap='രാവിലെ ജോസിൽ നിന്ന് *8 കിലോ മത്തി* വാങ്ങി', pos=P, walk=['C'], tb='crate_in'),
 dict(id='s3', sc='st', ml='ഒരു കിലോയ്ക്ക്, ഇരുനൂറ് രൂപ കൊടുത്തു.', cap='ഒരു കിലോയ്ക്ക് *₹200* കൊടുത്തു', pos=P, tb='crate', pay=('V', 'C', '₹1600'), paydelay=0.9, sign='8 കിലോ × ₹200'),
 dict(id='s4', sc='st', ml='സുകു പറഞ്ഞു, വാങ്ങിയ വിലയ്ക്ക് തന്നെ വിൽക്കും, എനിക്ക് ലാഭം വേണ്ട!', cap='*വാങ്ങിയ വിലയ്ക്ക്* തന്നെ വിൽക്കും, *ലാഭം വേണ്ട!*', pos=dict(V=VX), tb='crate', sign='1 കിലോ ₹200', bub=('V', 'എനിക്ക് ലാഭം വേണ്ട!', '#2fa86a')),
 dict(id='s5', sc='st', ml='രമ ഒരു കിലോ വാങ്ങി, ഇരുനൂറ് രൂപ കൊടുത്തു.', cap='*രമ* ഒരു കിലോ വാങ്ങി, *₹200* കൊടുത്തു', pos=R, walk=['M'], tb='weigh', pay=('M', 'V', '₹200'), paydelay=2.0),
 dict(id='s6', sc='close', ml='പക്ഷേ, സുകുവിന്റെ തൂക്കക്കട്ടി കള്ളമാണ്!', cap='പക്ഷേ സുകുവിന്റെ *തൂക്കക്കട്ടി കള്ളമാണ്!*'),
 dict(id='s7', sc='close', ml='ഒരു കിലോ എന്ന് എഴുതിയിട്ടുണ്ട്. ശരിക്കും എണ്ണൂറ് ഗ്രാം മാത്രം!', cap='എഴുതിയത് *1 കിലോ,* ശരിക്കും *800 ഗ്രാം* മാത്രം!', flip=True),
 dict(id='s8', sc='st', ml='ആ കള്ളക്കട്ടി വെച്ച്, സുകു എട്ട് കിലോ മത്തിയും വിറ്റു തീർത്തു.', cap='ആ *കള്ളക്കട്ടി* വെച്ച് മത്തി *മുഴുവൻ വിറ്റു തീർത്തു*', pos=dict(V=VX), tb='sellout', bub=('V', 'എല്ലാം വിറ്റു!', '#2fa86a')),
 dict(id='q1', sc='q', ml='ഇനി ചോദ്യം.', cap='ഇനി *ചോദ്യം:*', pos=R, tb='scale'),
 dict(id='q2', sc='q', pre=0.3, ml='സുകുവിന്, ആകെ എത്ര രൂപ ലാഭം കിട്ടി?', cap='സുകുവിന് ആകെ എത്ര രൂപ *ലാഭം* കിട്ടി?', pos=R, tb='scale'),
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
        face = 1 if k == 'V' else -1
        y = GROUND - 10 - (abs(math.sin(t*12))*18 if moving else 0)
        talk = abs(math.sin(t*13))*0.8 if (talker == k and b['t0'] < t < b['t1']) else 0
        arm = clamp(prog(t, b['t0'] + b.get('paydelay', 0.3) - 0.3, 0.4)) if arm_of == k else 0.0
        person(ctx, x, y, S, sh, lo, fem, talk, arm, face, nm if b['sc'] in ('st', 'hook') and not moving else None, t)
        if k == 'V': CS.stripes(ctx, x, y, S, t)
        if k == 'C': CS.capx(ctx, x, y, S, face, t)

def hand(ps, k): return ps[k][0], GROUND - 300*S

def draw_table(ctx, t, b):
    k = b.get('tb')
    if not k: return
    table(ctx); t0 = b['t0']; ty = TABLE_Y - 14; cx = 540
    if k == 'scale': scale_(ctx, cx, ty, 0.98, 0.05*math.sin(t*2.2), True, 8)
    elif k == 'empty': scale_(ctx, cx, ty, 0.98, -0.03 + 0.02*math.sin(t*2), False, 0)
    elif k == 'crate': crate(ctx, cx, ty, 12, 1.15, '8 കിലോ')
    elif k == 'crate_in':
        p = sprog(t, t0 + 1.3, 0.9)
        crate(ctx, lerp(1250, cx, p), ty - 130*math.sin(math.pi*p), 12, 1.15, '8 കിലോ')
    elif k == 'weigh':
        n = int(clamp((t - t0 - 0.7)/1.0)*8); p = sprog(t, t0 + 0.7, 1.1)
        scale_(ctx, cx, ty, 0.98, lerp(-0.22, 0.0, p) + 0.04*math.sin(t*5)*(1 - prog(t, t0 + 1.8, 1.0)), True, n)
    elif k == 'sellout':
        d = max(1.0, b['t1'] - t0 - 0.6); q = clamp((t - t0 - 0.3)/d); n = int(round(12*(1 - q)))
        crate(ctx, cx, ty, n, 1.15)
        for j in range(8):                                  # fish leave to the right, notes arrive on the left
            p = prog(t, t0 + 0.3 + j*d/8, 0.8)
            if 0 < p < 1:
                fish(ctx, lerp(cx, 1150, p), ty - 120 - 170*math.sin(math.pi*p*0.8), 0.9, 0.3*math.sin(p*7))
                note(ctx, lerp(1120, VX + 60, p), ty - 260 - 130*math.sin(math.pi*p), '₹200', 0.8, 0.25*math.sin(p*6 + j))

def closeup(ctx, t, b):
    t0 = b['t0']
    ctx.set_source_rgba(0.06, 0.07, 0.18, 0.72); ctx.rectangle(0, 0, W, BAND); ctx.fill()
    ctx.save(); ctx.rectangle(0, 0, W, BAND); ctx.clip(); ctx.translate(W/2, 700); ctx.rotate(t*0.15)
    for k in range(14):
        a = k*2*math.pi/14; ctx.move_to(0, 0); ctx.line_to(math.cos(a)*900, math.sin(a)*900); ctx.line_to(math.cos(a+0.2)*900, math.sin(a+0.2)*900); ctx.close_path(); ctx.set_source_rgba(1, 0.85, 0.35, 0.10); ctx.fill()
    ctx.restore()
    flip = t - t0 - (b['t1'] - t0)*0.5 if b.get('flip') else -1
    q = clamp(flip/0.4); sx = abs(math.cos(math.pi*q)) if 0 < q < 1 else 1
    fake = b.get('flip') and q >= 0.5
    sh = 6*math.sin(t*40)*(1 - prog(t, t0 + 0.9, 0.4)) if not b.get('flip') else 0
    ctx.save(); ctx.translate(W/2 + sh, 1060); ctx.scale(max(0.02, sx), 1)
    if fake: weight(ctx, 0, 0, 4.7, None, '#a3232f'); text(ctx, '800 ഗ്രാം', 8, -115, 122, '#ffe25a')
    else: weight(ctx, 0, 0, 4.7, None); text(ctx, '1 കിലോ', 8, -115, 140, '#ffffff')
    ctx.restore()
    if not b.get('flip'): 
        p = prog(t, t0 + 1.2, 0.35)
        if p > 0:
            ctx.save(); ctx.translate(W/2, 290); ctx.rotate(-0.12); c = 1 + 1.6*(1-clamp(p*1.5)); ctx.scale(c, c)
            w_ = text_w(ctx, 'കള്ളക്കട്ടി!', 110)/2 + 40; rrect(ctx, -w_, -92, 2*w_, 184, 18); paper(ctx, '#fff4dc', 5, 7); ctx.restore()
        stamp(ctx, W/2, 290, 'കള്ളക്കട്ടി!', p, size=110)
    else:
        bubble(ctx, W/2, 250, 'എഴുതിയത് 1 കിലോ', prog(t, t0 + 0.2, 0.3), size=66)
        bubble(ctx, W/2, 405, 'ശരിക്കും 800 ഗ്രാം!', prog(flip, 0.2, 0.3), size=72, col='#d9283b')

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
            draw_people(ctx, t, b, ps, b['bub'][0] if 'bub' in b else None, b['pay'][0] if 'pay' in b else None)
            draw_table(ctx, t, b)
            if 'pay' in b:
                a, c, lab = b['pay']; pp = sprog(t, t0 + b.get('paydelay', 0.3), 1.1)
                (xa, ya), (xc, yc) = hand(ps, a), hand(ps, c)
                if 0 < pp < 1: note(ctx, lerp(xa, xc, pp), ya - 190*math.sin(math.pi*pp), lab, 1.0, 0.25*math.sin(pp*6))
                elif pp >= 1: note(ctx, xc + (40 if c == 'V' else -40), ya + 40, lab, 0.9)
            if 'sign' in b: sign(ctx, W/2, 300, b['sign'], prog(t, t0+0.2, 0.35))
            if 'bub' in b:
                k, s, col = b['bub']; bubble(ctx, 400 if len(s) > 14 else 330, 520 if 'sign' in b else 400, s, prog(t, t0+0.4, 0.3), size=58, col=col)
            if sc == 'hook':
                CS.bulb(ctx, W/2, 300, prog(t, t0+0.05, 0.3), t)
                text(ctx, '?', 130, 520 + 12*math.sin(t*4), 140, '#ffd23f', stroke='#2b2622', sw=9); text(ctx, '?', 950, 500 + 12*math.sin(t*4+1), 140, '#ffd23f', stroke='#2b2622', sw=9)
            if sc == 'q':
                if b['id'] == 'q1':
                    p = back(prog(t, t0+0.1, 0.4)); ctx.save(); ctx.translate(W/2, 360); ctx.scale(max(p, 0.01), max(p, 0.01))
                    ctx.arc(0, 0, 170, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffd23f', 0.25)); ctx.fill()
                    text(ctx, '?', 0, 110, 330, '#ffd23f', stroke='#2b2622', sw=14); ctx.restore()
                    bubble(ctx, 850, 230, '₹ ???', prog(t, t0+0.5, 0.3), size=60, col='#2fa86a')
                else:
                    bubble(ctx, W/2, 260, 'സുകുവിന് ലാഭം ₹?', prog(t, t0+0.15, 0.35), size=76)
                    pill(ctx, W/2, 420, 860, 92, '#2b2622', '8 കിലോ: വാങ്ങിയത് കിലോ ₹200', size=44, p=prog(t, t0+0.7, 0.3))
                    pill(ctx, W/2, 530, 860, 92, '#a3232f', 'വിറ്റത് 800 ഗ്രാം ₹200', size=44, p=prog(t, t0+1.2, 0.3))
            if sc == 'share':
                bubble(ctx, W/2, 360, 'ബുദ്ധിമാനായ കൂട്ടുകാരന് അയക്കൂ!', prog(t, t0, 0.3), size=48)
                for k, x in enumerate((300, 780)): text(ctx, '?', x, 600 + 10*math.sin(t*5+k), 120, '#ffd23f', stroke='#2b2622', sw=8, alpha=prog(t, t0+0.4, 0.2))
        elif sc == 'close': closeup(ctx, t, b)
        elif sc == 'think':
            ctx.set_source_rgba(0.05, 0.05, 0.15, 0.55); ctx.rectangle(0, 0, W, BAND); ctx.fill()
            bubble(ctx, W/2, 230, 'സുകുവിന് ലാഭം ₹?', 1.0, size=70)
            clock5(ctx, W/2, 600, t, b['t1'] + 0.1, r=170)
            weight(ctx, 210, 1000, 1.7); text(ctx, '= 800 ഗ്രാം', 340, 960, 60, '#ffe25a', align='l')
            pill(ctx, W/2, 1090, 640, 100, '#d9483b', 'ആലോചിക്കൂ...', size=58, p=prog(t, t0, 0.3))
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
        if b['id'] == 's6': sfx += [(t0+1.3, 'pop', 0.7), (t0+1.4, 'wrong', 0.4)]
        if b.get('flip'): sfx += [(t0+(b['t1']-t0)*0.5, 'whoosh', 0.5), (t0+(b['t1']-t0)*0.5+0.3, 'pop', 0.7)]
        if b.get('tb') == 'crate_in': sfx.append((t0+2.1, 'pop', 0.6))
        if b.get('tb') == 'sellout':
            for j in range(8): sfx.append((t0+1.0+j*(b['t1']-t0-0.6)/8, 'coin', 0.35))
    return sfx

if __name__ == '__main__':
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
