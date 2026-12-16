"""9:16 money-story Short (paper-cut Kerala rice mill), ALL on-screen text in Malayalam (mltext).
Story: Anil takes 1000/day for 10 days; Seena asks 10 on day 1, doubled every day. Who got more, by how much?
Answer (never shown): Seena, 230 more (10230 vs 10000) - verified in ledger_salary.py.
python3 salary_short.py stills | audio | render"""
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
OUT = '/home/claude/money/outs_sal'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Ten_Rupees_Doubling_Mini'

# ------------------------------------------------------------------ props
def sack(ctx, x, y, s=1.0):
    """tied rice sack, (x,y) bottom centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-70, 0); ctx.curve_to(-92, -60, -78, -130, -26, -146); ctx.line_to(26, -146); ctx.curve_to(78, -130, 92, -60, 70, 0); ctx.close_path(); paper(ctx, '#ead9b4', 4, 5)
    ctx.move_to(-26, -146); ctx.line_to(-40, -182); ctx.line_to(40, -182); ctx.line_to(26, -146); ctx.close_path(); paper(ctx, '#dcc798', 2, 3)
    ctx.rectangle(-30, -152, 60, 10); ctx.set_source_rgba(*hexc('#b5452f')); ctx.fill()
    ctx.move_to(-62, -8); ctx.curve_to(-80, -60, -68, -118, -30, -136); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(7); ctx.stroke()
    text(ctx, 'അരി', 0, -56, 42, '#8a5a1c'); ctx.restore()

def pile(ctx, x, y, n, s=1.0, col='#8fbf8a', col2='#5d9a63'):
    """stack of n note bundles growing upward from base (x,y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); rnd = random.Random(3)
    for k in range(n):
        dx = rnd.uniform(-8, 8); yy = -k*27
        rrect(ctx, -100+dx, yy-28, 200, 27, 5); paper(ctx, col if k % 2 else col2, 3, 4)
        ctx.rectangle(-18+dx, yy-28, 36, 27); ctx.set_source_rgba(*hexc('#fff4dc')); ctx.fill()
    ctx.restore()

def daycard(ctx, x, y, d, amt, p, t, s=1.0, hot=False):
    """tear-off calendar card: day number + wage"""
    if p <= 0: return
    q = back(clamp(p)); ctx.save(); ctx.translate(x, y); ctx.rotate(0.03*math.sin(t*2 + d)); ctx.scale(max(0.02, s*q), max(0.02, s*q))
    rrect(ctx, -140, -170, 280, 340, 22); paper(ctx, '#fffaf0', 6, 8)
    rrect(ctx, -140, -170, 280, 104, 22); ctx.set_source_rgba(*hexc('#d9483b')); ctx.fill(); ctx.rectangle(-140, -100, 280, 34); ctx.fill()
    for hx in (-70, 70): ctx.arc(hx, -170, 13, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#3a3a50')); ctx.fill()
    text(ctx, f'ദിവസം {d}', 0, -100, 56, '#ffffff')
    text(ctx, amt, 0, 65, 112 if len(amt) < 5 else 92, '#1f7a4a' if not hot else '#d9283b')
    ctx.restore()

def envelope(ctx, x, y, s, lab, col, t, ph=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.04*math.sin(t*2.4 + ph)); ctx.scale(s, s)
    rrect(ctx, -110, -72, 220, 144, 12); paper(ctx, col, 5, 6)
    ctx.move_to(-110, -66); ctx.line_to(0, 16); ctx.line_to(110, -66); ctx.set_source_rgba(0, 0, 0, 0.22); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(0, 18, 34, 0, 2*math.pi); paper(ctx, '#fff4dc', 2, 3); text(ctx, lab, 0, 34, 48, '#d9283b'); ctx.restore()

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
    for k, (y0, col) in enumerate(((480, '#5fb3a7'), (550, '#3f978d'), (620, '#2b7a73'))):
        ctx.move_to(0, H); ph = rnd.uniform(0, 6)
        for xx in range(0, W+40, 40): ctx.line_to(xx, y0 + 40*math.sin(xx/220 + ph + k))
        ctx.line_to(W, H); ctx.close_path(); paper(ctx, col, 0, -6)
    for px in (660, 1030):
        ctx.set_source_rgba(*hexc('#2a5a3a')); ctx.set_line_width(14)
        ctx.move_to(px, 800); ctx.curve_to(px+10, 650, px+20, 520, px+20, 420); ctx.stroke()
        for kk in range(7):
            a = -math.pi/2 + (kk-3)*0.5
            ctx.move_to(px+20, 420); ctx.curve_to(px+20+math.cos(a)*70, 420+math.sin(a)*60, px+20+math.cos(a)*130, 420+math.sin(a)*80+30, px+20+math.cos(a)*150, 420+math.sin(a)*70+70)
            ctx.set_line_width(10); ctx.stroke()
    # mill: tall building with chimney, and a godown
    ctx.rectangle(470, 340, 66, 160); paper(ctx, '#a8543a'); ctx.rectangle(460, 325, 86, 24); paper(ctx, '#7d3a27')
    for k in range(4): ctx.rectangle(470, 366+k*30, 66, 5); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
    for (x0, w0, top, col, roof, nm, bw) in ((15, 610, 492, '#f2c98a', '#b5452f', 'ചാക്കോ റൈസ് മിൽ', 480), (650, 415, 508, '#bfe0c8', '#2b7a73', 'അരി ഗോഡൗൺ', 330)):
        ctx.rectangle(x0, top, w0, GROUND-top); paper(ctx, col)
        ctx.move_to(x0-20, top+10); ctx.line_to(x0+w0*0.5, top-80); ctx.line_to(x0+w0+20, top+10); ctx.close_path(); paper(ctx, roof)
        for k in range(1, 8): ctx.move_to(x0+w0*0.5, top-78); ctx.line_to(x0-20+k*(w0+40)/8, top+8)
        ctx.set_source_rgba(0, 0, 0, 0.12); ctx.set_line_width(4); ctx.stroke()
        rrect(ctx, x0+w0/2-bw/2, top+18, bw, 74, 10); paper(ctx, '#2b2622')
        fs = min(50, 50*(bw-36)/text_w(ctx, nm, 50)); text(ctx, nm, x0+w0/2, top+56+fs*0.34, fs, '#ffe9a8')
        # big shutter door
        dx, dw = x0+w0*0.30, w0*0.40
        rrect(ctx, dx, top+118, dw, GROUND-top-118, 8); paper(ctx, '#6b4428')
        for k in range(1, 9): ctx.rectangle(dx+6, top+118+k*(GROUND-top-118)/9, dw-12, 4); ctx.set_source_rgba(0, 0, 0, 0.22); ctx.fill()
        for wx in (x0+w0*0.05, x0+w0*0.77):
            rrect(ctx, wx, top+140, w0*0.18, 100, 6); paper(ctx, '#fff4dc'); ctx.set_source_rgba(0.4, 0.25, 0.1, 0.6); ctx.set_line_width(5)
            for j in (1, 2): ctx.move_to(wx+j*w0*0.06, top+142); ctx.line_to(wx+j*w0*0.06, top+238)
            ctx.stroke()
    ctx.rectangle(0, GROUND-6, W, 30); paper(ctx, '#c9a57a', 0, -4)
    ctx.move_to(0, BAND+12)
    for xx in range(0, W+30, 30): ctx.line_to(xx, BAND + 8*math.sin(xx*0.37) + 4*math.sin(xx*1.3))
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); paper(ctx, '#1e3a8a', 0, -6)
    ctx.set_source_rgba(1, 1, 1, 0.04)
    for k in range(250):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(BAND, H), rnd.uniform(1, 3), 0, 2*math.pi); ctx.fill()
    _bg[0] = surf
    return surf

def smoke(ctx, t):
    for k in range(4):
        q = ((t*0.25 + k/4) % 1); ctx.arc(503 + 30*math.sin(q*5+k) + q*50, 312 - q*170, 20 + 34*q, 0, 2*math.pi); ctx.set_source_rgba(1, 0.97, 0.92, 0.6*(1-q)); ctx.fill()

CH = {'V': ('ചാക്കോ', '#f4f1e8', '#f4f1e8', False), 'C': ('അനിൽ', '#2f6fd6', '#3a3a50', False), 'M': ('സീന', '#d0457a', '#e8a33a', True)}

# ------------------------------------------------------------------ beats
P3 = dict(V=190, C=560, M=890)
BEATS = [
 dict(id='h1', sc='hook', ml='നിങ്ങൾക്ക് ബുദ്ധിയുണ്ടോ? നമുക്ക് നോക്കാം!', cap='നിങ്ങൾക്ക് *ബുദ്ധിയുണ്ടോ?* നമുക്ക് *നോക്കാം!*', pos=P3),
 dict(id='s1', sc='st', ml='ചാക്കോയുടെ അരിമില്ലിൽ, പത്ത് ദിവസത്തെ പണിയുണ്ട്.', cap='ചാക്കോയുടെ അരിമില്ലിൽ *10 ദിവസത്തെ പണി*', pos=dict(V=190), sacks=[440, 600, 780, 930], sign='പണിക്കാരെ വേണം: 10 ദിവസം'),
 dict(id='s2', sc='st', ml='അനിൽ പറഞ്ഞു, എനിക്ക് ദിവസവും ആയിരം രൂപ വേണം.', cap='അനിൽ: എനിക്ക് *ദിവസവും ₹1000* വേണം', pos=dict(V=190, C=600), walk=['C'], sacks=[930], bub=('C', 'ദിവസവും ₹1000!', '#2f6fd6', 600)),
 dict(id='s3', sc='st', ml='സീന പറഞ്ഞു, എനിക്ക് ആദ്യ ദിവസം, വെറും പത്ത് രൂപ മതി!', cap='സീന: എനിക്ക് ആദ്യ ദിവസം *വെറും ₹10* മതി!', pos=P3, walk=['M'], bub=('M', 'വെറും ₹10 മതി!', '#d0457a', 760)),
 dict(id='s4', sc='cal', ml='പക്ഷേ ഓരോ ദിവസവും, തലേന്നത്തെ കൂലിയുടെ ഇരട്ടി തരണം.', cap='പക്ഷേ ഓരോ ദിവസവും *തലേന്നത്തെ ഇരട്ടി* തരണം'),
 dict(id='s5', sc='st', ml='അനിൽ പൊട്ടിച്ചിരിച്ചു. അയ്യോ, പാവം സീന!', cap='അനിൽ *പൊട്ടിച്ചിരിച്ചു:* അയ്യോ, *പാവം സീന!*', pos=P3, bub=('C', 'ഹ ഹ ഹ! പാവം സീന!', '#d9283b', 540), laugh=True),
 dict(id='s6', sc='cmp', ml='അഞ്ച് ദിവസം കഴിഞ്ഞു. അനിലിന് ആകെ, അയ്യായിരം രൂപ. സീനയ്ക്ക് ആകെ, മുന്നൂറ്റിപ്പത്ത് രൂപ മാത്രം!', cap='5 ദിവസം: അനിലിന് *₹5000,* സീനയ്ക്ക് *₹310* മാത്രം!'),
 dict(id='s7', sc='st', ml='പത്താം ദിവസം, പണി തീർന്നു. രണ്ടുപേരും, മുഴുവൻ കൂലിയും വാങ്ങി.', cap='*പത്താം ദിവസം* പണി തീർന്നു, *മുഴുവൻ കൂലിയും* വാങ്ങി', pos=P3, env=True, sign='ദിവസം 10: പണി തീർന്നു'),
 dict(id='q1', sc='q', ml='ഇനി ചോദ്യം.', cap='ഇനി *ചോദ്യം:*', pos=P3, env=True),
 dict(id='q2', sc='q', pre=0.3, ml='ആർക്കാണ് കൂടുതൽ പണം കിട്ടിയത്? എത്ര രൂപ കൂടുതൽ?', cap='ആർക്കാണ് *കൂടുതൽ പണം?* *എത്ര രൂപ* കൂടുതൽ?', pos=P3, env=True),
 dict(id='th', sc='think', ml='ഉത്തരം ആലോചിക്കൂ!', cap='ഉത്തരം *ആലോചിക്കൂ...*', post=4.3),
 dict(id='c1', sc='cta', ml='നിങ്ങളുടെ ഉത്തരം കമന്റ് ചെയ്യൂ!', cap='*ഉത്തരം* കമന്റ് ചെയ്യൂ!'),
 dict(id='c2', sc='share', ml='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന കൂട്ടുകാരന് അയക്കൂ!', cap='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന *കൂട്ടുകാരന്* അയക്കൂ!', pos=dict(C=300, M=780)),
 dict(id='c3', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', cap='കൂടുതൽ രഹസ്യങ്ങൾക്ക് *ഫോളോ* ചെയ്യൂ!', post=1.0),
]

S = 1.12
def draw_people(ctx, t, b, ps, talker=None, names=True):
    for k in ('V', 'M', 'C'):
        if k not in ps: continue
        x, moving = ps[k]
        if x > 1250: continue
        nm, sh, lo, fem = CH[k]
        face = 1 if (k == 'V' or (b['sc'] == 'share' and k == 'C') or (k == 'C' and b.get('laugh'))) else -1
        lg = b.get('laugh') and k == 'C'
        y = GROUND - 10 - (abs(math.sin(t*12))*18 if moving else 0) - (abs(math.sin(t*9))*12 if lg else 0)
        talk = abs(math.sin(t*13))*0.8 if (talker == k and b['t0'] < t < b['t1']) else 0
        arm = clamp(prog(t, b['t0'] + 0.8, 0.4)) if b.get('env') and k != 'V' else 0.0
        if b['sc'] == 'q' and k != 'V': arm = 1.0
        person(ctx, x, y, S, sh, lo, fem, talk, arm, face, nm if names and b['sc'] in ('st', 'hook', 'q') and not moving else None, t, old=(k == 'V'))
        if k == 'C': CS.capx(ctx, x, y, S, face, t)
        if arm > 0: envelope(ctx, x - 150*S*face*-1, y - 350*S*arm - 200*(1-arm), 0.62*arm + 0.01, '?', '#9fc6ea' if k == 'C' else '#f6b6cf', t, 1 if k == 'C' else 2)

def rays(ctx, t):
    ctx.set_source_rgba(0.06, 0.07, 0.18, 0.72); ctx.rectangle(0, 0, W, BAND); ctx.fill()
    ctx.save(); ctx.rectangle(0, 0, W, BAND); ctx.clip(); ctx.translate(W/2, 700); ctx.rotate(t*0.15)
    for k in range(14):
        a = k*2*math.pi/14; ctx.move_to(0, 0); ctx.line_to(math.cos(a)*900, math.sin(a)*900); ctx.line_to(math.cos(a+0.2)*900, math.sin(a+0.2)*900); ctx.close_path(); ctx.set_source_rgba(1, 0.85, 0.35, 0.10); ctx.fill()
    ctx.restore()

def arrow(ctx, x0, y0, x1, y1, p):
    if p <= 0: return
    q = clamp(p); mx, my = (x0+x1)/2, min(y0, y1) - 90
    ctx.set_source_rgba(*hexc('#ffd23f')); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(x0, y0)
    for k in range(1, int(20*q)+1):
        u = k/20; ctx.line_to((1-u)**2*x0 + 2*u*(1-u)*mx + u*u*x1, (1-u)**2*y0 + 2*u*(1-u)*my + u*u*y1)
    ctx.stroke()
    if q >= 1:
        ctx.move_to(x1-4, y1+16); ctx.line_to(x1-38, y1-18); ctx.line_to(x1+12, y1-32); ctx.close_path(); ctx.fill()

def cal(ctx, t, b):
    rays(ctx, t); t0 = b['t0']; d = b['t1'] - t0
    bubble(ctx, W/2, 240, 'ഓരോ ദിവസവും ഇരട്ടി!', prog(t, t0+0.1, 0.3), size=76, col='#d0457a')
    xs = (190, 540, 890); am = ('₹10', '₹20', '₹40')
    for k in range(3):
        tk = t0 + 0.25 + k*d*0.27; daycard(ctx, xs[k], 690, k+1, am[k], prog(t, tk, 0.35), t, 1.08)
        if k:
            arrow(ctx, xs[k-1]+20, 480, xs[k]-20, 480, prog(t, tk-0.25, 0.3)); p = prog(t, tk, 0.25)
            if p > 0: text(ctx, '×2', (xs[k-1]+xs[k])/2, 410, 84, '#ffffff', stroke='#2b2622', sw=8, alpha=p)
    p = prog(t, t0 + d*0.8, 0.3)
    if p > 0: text(ctx, 'ദിവസം 4, 5, 6 ...', W/2, 1010, 80, '#ffe25a', stroke='#2b2622', sw=8, alpha=p)

def cmp_(ctx, t, b):
    rays(ctx, t); t0 = b['t0']; d = b['t1'] - t0
    sign(ctx, W/2, 200, '5 ദിവസം കഴിഞ്ഞപ്പോൾ', prog(t, t0+0.05, 0.3))
    for x, k, n, lab, ta, col in ((280, 'C', 15, '₹5000', 0.24, '#2f6fd6'), (800, 'M', 1, '₹310', 0.62, '#d0457a')):
        rrect(ctx, x-240, 330, 480, 800, 26); ctx.set_source_rgba(1, 1, 1, 0.10); ctx.fill()
        nm, sh, lo, fem = CH[k]
        person(ctx, x-110, 1110, 1.0, sh, lo, fem, 0, 0, 1, None, t)
        if k == 'C': CS.capx(ctx, x-110, 1110, 1.0, 1, t)
        q = clamp((t - t0 - d*ta)/(d*0.16)); m = int(math.ceil(n*q))
        if m: pile(ctx, x+110, 1100, m, 0.98)
        pill(ctx, x, 400, 300, 84, col, nm, size=54, p=prog(t, t0+0.1, 0.25))
        p = prog(t, t0 + d*(ta+0.10), 0.3)
        if p > 0: ctx.save(); ctx.translate(x, 560); c = max(0.02, back(p)); ctx.scale(c, c); text(ctx, lab, 0, 0, 128, '#ffe25a', stroke='#2b2622', sw=10); ctx.restore()

def draw_factory(tl):
    def draw(ctx, t):
        i = 0
        for j, b in enumerate(tl.beats):
            if t >= b['t0'] - 0.12: i = j
        b = tl.beats[i]; t0, t1 = b['t0'], b['t1']; sc = b['sc']
        z = 1.0 + 0.06*(1 - sprog(t, t0-0.12, 0.35)) + 0.015*prog(t, t0, t1-t0+0.5)
        ctx.save(); ctx.translate(W/2, H*0.45); ctx.scale(z, z); ctx.translate(-W/2, -H*0.45)
        ctx.set_source_surface(street()); ctx.paint(); smoke(ctx, t); CS.clouds(ctx, t, False)
        ps = CS.pos_at(tl, i, t)
        if sc in ('hook', 'st', 'q', 'share'):
            for j, sx in enumerate(b.get('sacks') or []): sack(ctx, sx, GROUND-6, 1.0*max(0.02, back(prog(t, t0+0.1+j*0.15, 0.3))))
            draw_people(ctx, t, b, ps, b['bub'][0] if 'bub' in b else None)
            if 'sign' in b: sign(ctx, W/2, 300, b['sign'], prog(t, t0+0.2, 0.35))
            if 'bub' in b:
                k, s, col, bx = b['bub']; bubble(ctx, bx, 330, s, prog(t, t0+1.0, 0.3), size=74, col=col)
            if sc == 'hook':
                CS.bulb(ctx, W/2, 300, prog(t, t0+0.05, 0.3), t)
                note(ctx, 200, 330 + 12*math.sin(t*3), '₹1000', 1.15, -0.12); note(ctx, 880, 330 + 12*math.sin(t*3+2), '₹10', 1.15, 0.12)
                text(ctx, '?', 330, 540 + 12*math.sin(t*4), 130, '#ffd23f', stroke='#2b2622', sw=9); text(ctx, '?', 750, 540 + 12*math.sin(t*4+1), 130, '#ffd23f', stroke='#2b2622', sw=9)
            if sc == 'q':
                if b['id'] == 'q1':
                    p = back(prog(t, t0+0.1, 0.4)); ctx.save(); ctx.translate(W/2, 340); ctx.scale(max(p, 0.01), max(p, 0.01))
                    ctx.arc(0, 0, 170, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffd23f', 0.25)); ctx.fill()
                    text(ctx, '?', 0, 110, 330, '#ffd23f', stroke='#2b2622', sw=14); ctx.restore()
                else:
                    bubble(ctx, W/2, 190, 'ആർക്ക് ₹ കൂടുതൽ?', prog(t, t0+0.15, 0.35), size=80)
                    pill(ctx, W/2, 350, 900, 92, '#1f4fa0', 'അനിൽ: ദിവസവും ₹1000', size=50, p=prog(t, t0+0.7, 0.3))
                    pill(ctx, W/2, 460, 900, 92, '#b02a60', 'സീന: ₹10, ₹20, ₹40 ... ഇരട്ടി', size=50, p=prog(t, t0+1.2, 0.3))
            if sc == 'share':
                bubble(ctx, W/2, 360, 'ബുദ്ധിമാനായ കൂട്ടുകാരന് അയക്കൂ!', prog(t, t0, 0.3), size=48)
                for k, x in enumerate((300, 780)): text(ctx, '?', x, 590 + 10*math.sin(t*5+k), 120, '#ffd23f', stroke='#2b2622', sw=8, alpha=prog(t, t0+0.4, 0.2))
        elif sc == 'cal': cal(ctx, t, b)
        elif sc == 'cmp': cmp_(ctx, t, b)
        elif sc == 'think':
            ctx.set_source_rgba(0.05, 0.05, 0.15, 0.6); ctx.rectangle(0, 0, W, BAND); ctx.fill()
            bubble(ctx, W/2, 200, '10 ദിവസം: ആർക്ക് കൂടുതൽ?', 1.0, size=62)
            clock5(ctx, W/2, 530, t, b['t1'] + 0.1, r=165)
            pill(ctx, W/2, 810, 920, 96, '#1f4fa0', 'അനിൽ: ദിവസവും ₹1000', size=52)
            pill(ctx, W/2, 930, 920, 96, '#b02a60', 'സീന: ₹10, ₹20, ₹40 ... ഇരട്ടി', size=52)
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
        t0 = b['t0']; d = b['t1']-t0
        if b['sc'] == 'cal': sfx += [(t0+0.25+k*d*0.27, 'pop', 0.7) for k in range(3)]
        if b['sc'] == 'cmp': sfx += [(t0+d*0.24+k*0.12, 'coin', 0.35) for k in range(7)] + [(t0+d*0.64, 'coin', 0.5)]
        if b['id'] == 's7': sfx.append((t0+1.0, 'register', 0.5))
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
