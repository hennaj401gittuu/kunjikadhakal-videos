"""9:16 money/logic-story Short (paper-cut Kerala), ALL on-screen text Malayalam. Added 31 Dec 2026 (Kandupidi run A).
Story: Zero Wages - climber Kuttan and Mathai's 40 coconut trees: +Rs 30 for each tree climbed, Rs 50 fine for each tree skipped.
At the end nobody owes anyone anything. How many trees did he climb? ANSWER (never shown): 25 (ledger_climber.py).
New art: paper-cut coconut palm `ppalm()` (trunk rings, fronds, coconut bunch), `grove()` 40-tree field in perspective,
climbing close-up with thalappu rope ring, `deal_card()` +Rs30 / -Rs50 cards, `calc_card()` (? x 30 = ? x 50).
python3 climber_short.py stills [fake] | audio | render"""
import sys, math, os, random, cairo
sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/ml')
import mlpatch, mltext                      # must be first
import money as M
import wd
wd.W, wd.H = 1080, 1920; M.W, M.H = 1080, 1920
import change_short as CS
import cycle_short as CY
import hiccup_short as HS
from wd import text, text_w, pill, render_raw
from pz import NARR, MALE, Timeline, clamp, prog, sprog, back, hexc, rrect, SR, lerp
import numpy as np, soundfile as sf
paper, person, note, bubble, stamp, sign, clock5 = M.paper, M.person, M.note, M.bubble, M.stamp, M.sign, M.clock5
caption, comment_box, follow_btn = CY.caption, CY.comment_box, CY.follow_btn
W, H = 1080, 1920
GROUND = CS.GROUND; BAND = CS.BAND
OUT = '/home/claude/money/outs_climber'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Zero_Wages_Coconut_Climber_Mini'

# ------------------------------------------------------------------ props
def coco(ctx, x, y, r, col='#6f9a2c'):
    ctx.arc(x, y, r, 0, 2*math.pi); paper(ctx, col, 2, 2)
    ctx.arc(x - r*0.35, y - r*0.35, r*0.3, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill()

def ppalm(ctx, x, y, h, s=1.0, sway=0.0, t=0.0, nuts=True, trunk='#9a6a3a'):
    """paper-cut coconut palm; (x,y)=base, h = trunk height (px at s=1)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    lean = 40 + 10*math.sin(t*1.3 + x)*sway
    tx, ty = lean, -h
    ctx.move_to(-22, 0); ctx.curve_to(-18, -h*0.4, lean*0.6 - 14, -h*0.75, tx - 12, ty)
    ctx.line_to(tx + 12, ty); ctx.curve_to(lean*0.6 + 14, -h*0.75, 18, -h*0.4, 22, 0); ctx.close_path(); paper(ctx, trunk, 4, 4)
    ctx.set_source_rgba(0.25, 0.14, 0.05, 0.35); ctx.set_line_width(3)
    for k in range(1, int(h/34)):
        f = k*34/h; cx = lean*(f**1.6); wv = 22 - 10*f
        ctx.move_to(cx - wv, -h*f); ctx.curve_to(cx - wv*0.4, -h*f + 6, cx + wv*0.4, -h*f + 6, cx + wv, -h*f); ctx.stroke()
    ctx.translate(tx, ty)
    for k in range(9):
        a = -math.pi/2 + (k - 4)*0.42 + 0.05*math.sin(t*1.7 + k + x)*sway
        L = 190 if k not in (0, 8) else 165
        ctx.move_to(0, 0)
        ctx.curve_to(math.cos(a)*L*0.45, math.sin(a)*L*0.4 - 30, math.cos(a)*L*0.85, math.sin(a)*L*0.55, math.cos(a)*L, math.sin(a)*L*0.45 + 70)
        ctx.curve_to(math.cos(a)*L*0.75, math.sin(a)*L*0.45 + 20, math.cos(a)*L*0.4, math.sin(a)*L*0.3, 0, 14); ctx.close_path()
        paper(ctx, '#2f8a3a' if k % 2 else '#3fa04a', 3, 4)
        ctx.move_to(0, 4); ctx.curve_to(math.cos(a)*L*0.45, math.sin(a)*L*0.4 - 20, math.cos(a)*L*0.8, math.sin(a)*L*0.5, math.cos(a)*L*0.97, math.sin(a)*L*0.45 + 62)
        ctx.set_source_rgba(0.1, 0.3, 0.1, 0.5); ctx.set_line_width(3); ctx.stroke()
    if nuts:
        for dx, dy in ((-18, 18), (4, 24), (24, 16), (-6, 40), (16, 40)): coco(ctx, dx, dy, 15)
    ctx.restore()

def thumb_up(ctx, x, y, p, ok=True):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    ctx.arc(0, 0, 34, 0, 2*math.pi); paper(ctx, '#2fa86a' if ok else '#d9283b', 2, 3)
    ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if ok: ctx.move_to(-15, 0); ctx.line_to(-4, 12); ctx.line_to(16, -12); ctx.stroke()
    else: ctx.move_to(-12, -12); ctx.line_to(12, 12); ctx.move_to(12, -12); ctx.line_to(-12, 12); ctx.stroke()
    ctx.restore()

def qtag(ctx, x, y, p, s=1.0):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p)*s; ctx.scale(sc, sc)
    ctx.arc(0, 0, 30, 0, 2*math.pi); paper(ctx, '#ffd23f', 2, 3); text(ctx, '?', 0, 16, 46, '#2b2622'); ctx.restore()

def deal_card(ctx, x, y, p, top, amt, col, icon, s=1.0):
    """big paper deal card: header line + big amount"""
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p)*s; ctx.scale(sc, sc); ctx.rotate(-0.025)
    rrect(ctx, -330, -150, 660, 300, 28); paper(ctx, '#fffaf0', 6, 8)
    rrect(ctx, -330, -150, 660, 100, 28); ctx.set_source_rgba(*hexc(col)); ctx.fill(); ctx.rectangle(-330, -80, 660, 30); ctx.fill()
    mltext.draw(ctx, top, 0, -100, 52, color=(1, 1, 1), stroke=None, max_w=600)
    text(ctx, amt, 40, 108, 150, col)
    ppalm(ctx, -230, 120, 120, 0.42, nuts=True)
    thumb_up(ctx, -180, 30, 1.0, icon)
    ctx.restore()

def calc_card(ctx, x, y, p, rows, t, t0):
    """dark answer-free card: rows of (label, value, colour) appearing one by one"""
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    hgt = 130*len(rows) + 60
    rrect(ctx, -460, -hgt/2, 920, hgt, 30); ctx.set_source_rgba(0.08, 0.1, 0.22, 0.95); ctx.fill_preserve()
    ctx.set_source_rgba(1, 0.86, 0.3, 1); ctx.set_line_width(6); ctx.stroke()
    for k, (lab, val, col) in enumerate(rows):
        a = prog(t, t0 + 0.3 + k*0.9, 0.3)
        if a <= 0: continue
        yy = -hgt/2 + 95 + k*130
        mltext.draw(ctx, lab, -150, yy, 50, color=(1, 1, 1), stroke=None, max_w=560)
        text(ctx, val, 300, yy + 28, 76, col, alpha=a)
    ctx.restore()

# ------------------------------------------------------------------ backgrounds
_bg = {}
def street():
    if 'st' in _bg: return _bg['st']
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    g = cairo.LinearGradient(0, 0, 0, 900); g.add_color_stop_rgba(0, *hexc('#f59a5e')); g.add_color_stop_rgba(1, *hexc('#fcd9a8'))
    ctx.set_source(g); ctx.paint()
    ctx.arc(820, 300, 170, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff3d6', 0.55)); ctx.fill()
    ctx.arc(820, 300, 125, 0, 2*math.pi); paper(ctx, '#fffaf0', 0, 0)
    rnd = random.Random(11)
    for k, (y0, col) in enumerate(((640, '#5fb3a7'), (700, '#3f978d'), (760, '#2b7a73'))):
        ctx.move_to(0, H); ph = rnd.uniform(0, 6)
        for xx in range(0, W+40, 40): ctx.line_to(xx, y0 + 40*math.sin(xx/220 + ph + k))
        ctx.line_to(W, H); ctx.close_path(); paper(ctx, col, 0, -6)
    for (px, hh, s) in ((90, 560, 0.9), (330, 620, 0.75), (980, 600, 0.95), (720, 560, 0.7)):
        ppalm(ctx, px, 820, hh, s)
    # Mathai's house (left) + tea stall (right), Malayalam boards
    for i, (nm, x0, w0, col, roof) in enumerate((('മത്തായിയുടെ പറമ്പ്', 30, 600, '#fbe3a0', '#b5452f'), ('ചായക്കട', 680, 370, '#cfe3f4', '#2f8a4a'))):
        top = 800 + i*20
        ctx.rectangle(x0, top, w0, GROUND - top); paper(ctx, col)
        ctx.move_to(x0-20, top+10); ctx.line_to(x0+w0/2, top-80); ctx.line_to(x0+w0+20, top+10); ctx.close_path(); paper(ctx, roof)
        for k in range(1, 6):
            yy = top - 80 + k*15; f = k/6.0
            ctx.move_to(x0 + w0/2 - (w0/2 + 20)*f, yy); ctx.line_to(x0 + w0/2 + (w0/2 + 20)*f, yy)
            ctx.set_source_rgba(0.3, 0.1, 0.04, 0.25); ctx.set_line_width(3); ctx.stroke()
        bx, bw, by = (345, 280, top+24) if i == 0 else (x0+60, 250, 520)
        if i == 1:
            for px in (bx+30, bx+bw-30): ctx.rectangle(px-5, by+60, 10, top-80-by-10 + 60); paper(ctx, '#6b4428', 2, 2)
        rrect(ctx, bx, by, bw, 70, 10); paper(ctx, '#2b2622')
        mltext.draw(ctx, nm, bx + bw/2, by + 35, 44 if i else 38, color=(1, 0.91, 0.66), stroke=None, max_w=bw - 30)
        for k in range(7):
            ctx.rectangle(x0+k*w0/7, top+104, w0/7, 20); ctx.set_source_rgba(*hexc('#ffffff' if k % 2 else ('#b5452f' if i == 0 else '#2f8a4a'))); ctx.fill()
        rrect(ctx, x0+30, top+150, 120, GROUND-top-150, 8); paper(ctx, '#6b4428')
        rrect(ctx, x0+w0-170, top+160, 130, 100, 8); paper(ctx, '#fff4dc')
        if i == 1:      # glass jar + tea glass on the stall counter
            for k in range(3): rrect(ctx, x0+w0-160 + k*42, top+190, 34, 54, 6); ctx.set_source_rgba(0.85, 0.6, 0.25, 0.8); ctx.fill()
    # coconut heap by the house
    for ri in range(3):
        for j in range(5 - ri): coco(ctx, 470 + (j - (4 - ri)/2)*44, GROUND - 26 - ri*36, 22, '#8a5a2a' if (j + ri) % 2 else '#6f9a2c')
    ctx.rectangle(0, GROUND-6, W, 30); paper(ctx, '#c9a57a', 0, -4)
    ctx.move_to(0, BAND+12)
    for xx in range(0, W+30, 30): ctx.line_to(xx, BAND + 8*math.sin(xx*0.37) + 4*math.sin(xx*1.3))
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); paper(ctx, '#1e3a8a', 0, -6)
    ctx.set_source_rgba(1, 1, 1, 0.04)
    for k in range(250): ctx.arc(rnd.uniform(0, W), rnd.uniform(BAND, H), rnd.uniform(1, 3), 0, 2*math.pi); ctx.fill()
    _bg['st'] = surf; return surf

def band(ctx):
    ctx.move_to(0, BAND+12)
    for xx in range(0, W+30, 30): ctx.line_to(xx, BAND + 8*math.sin(xx*0.37) + 4*math.sin(xx*1.3))
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); paper(ctx, '#1e3a8a', 0, -6)

GROVE = []      # (x, y, s) of the 40 palms, back rows first
for r in range(5):
    for c in range(8):
        s = 0.34 + r*0.075; yy = 560 + r*125; span = 760 + r*80
        GROVE.append((W/2 - span/2 + c*span/7 + (r % 2)*18, yy, s))

def grove_bg(hot=False):
    key = 'gv' + str(hot)
    if key in _bg: return _bg[key]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    g = cairo.LinearGradient(0, 0, 0, 700)
    g.add_color_stop_rgba(0, *hexc('#ffb36a' if hot else '#8fd0e8')); g.add_color_stop_rgba(1, *hexc('#ffe7b8' if hot else '#e9f6f0'))
    ctx.set_source(g); ctx.paint()
    sx, sy = (540, 230) if hot else (860, 240)
    ctx.arc(sx, sy, 150 if hot else 110, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff3c0', 0.5)); ctx.fill()
    ctx.arc(sx, sy, 105 if hot else 80, 0, 2*math.pi); paper(ctx, '#fff2b0' if hot else '#fffaf0', 0, 0)
    for k, (y0, col) in enumerate(((470, '#7fc3a8'), (520, '#5aa98d'))):
        ctx.move_to(0, H)
        for xx in range(0, W+40, 40): ctx.line_to(xx, y0 + 30*math.sin(xx/200 + k*2))
        ctx.line_to(W, H); ctx.close_path(); paper(ctx, col, 0, -6)
    gg = cairo.LinearGradient(0, 540, 0, BAND); gg.add_color_stop_rgba(0, *hexc('#8cc466')); gg.add_color_stop_rgba(1, *hexc('#4c9238'))
    ctx.rectangle(0, 545, W, BAND - 545); ctx.set_source(gg); ctx.fill()
    for r in range(5):      # paper furrows between rows
        yy = 560 + r*125 + 6
        ctx.move_to(0, yy); ctx.line_to(W, yy); ctx.set_source_rgba(0.2, 0.35, 0.1, 0.25); ctx.set_line_width(6); ctx.stroke()
    band(ctx)
    _bg[key] = surf; return surf

def climb_bg():
    if 'cl' in _bg: return _bg['cl']
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    g = cairo.LinearGradient(0, 0, 0, BAND); g.add_color_stop_rgba(0, *hexc('#6fc0e6')); g.add_color_stop_rgba(1, *hexc('#fde4b8'))
    ctx.set_source(g); ctx.paint()
    for cx, cy, s in ((200, 260, 1.0), (820, 420, 0.8)):
        for dx, dy, r in ((0, 0, 44), (52, -18, 54), (108, 0, 44)): ctx.arc(cx + dx*s, cy + dy*s, r*s, 0, 2*math.pi); paper(ctx, '#ffffff', 3, 4)
    for k, (y0, col) in enumerate(((900, '#5fb3a7'), (980, '#2b7a73'))):
        ctx.move_to(0, H)
        for xx in range(0, W+40, 40): ctx.line_to(xx, y0 + 30*math.sin(xx/160 + k*2))
        ctx.line_to(W, H); ctx.close_path(); paper(ctx, col, 0, -6)
    for px, hh, s in ((140, 700, 0.8), (930, 760, 0.85)): ppalm(ctx, px, BAND - 10, hh, s)
    band(ctx)
    _bg['cl'] = surf; return surf

CH = {'V': ('കുട്ടൻ', '#e07a2a', '#2f5fa8', False, False), 'C': ('മത്തായി', '#f4f1e8', '#fbf6e6', False, True)}

def thalappu(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, 0.32); ctx.arc(0, 0, 70, 0, 2*math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc('#c9a23c')); ctx.set_line_width(12); ctx.stroke()
    ctx.restore()

S = 1.12
def one(ctx, k, x, t, moving=False, talk=0.0, arm=0.0, face=None, name=None, y=None, s=S):
    nm, sh, lo, fem, old = CH[k]
    face = face if face is not None else (1 if k == 'V' else -1)
    y = (GROUND - 10 if y is None else y) - (abs(math.sin(t*12))*18 if moving else 0)
    person(ctx, x, y, s, sh, lo, fem, talk, arm, face, name, t, old)
    if k == 'V': HS.towel(ctx, x, y, s, face)
    if k == 'C':        # Mathai: spectacles + grey moustache
        ctx.save(); ctx.translate(x, y + 3*s*math.sin(t*3 + x)); ctx.scale(s, s)
        for ex in (-20, 20): ctx.arc(ex + face*10, -436, 17, 0, 2*math.pi); ctx.set_source_rgba(0.15, 0.1, 0.05, 1); ctx.set_line_width(4); ctx.stroke()
        ctx.move_to(-28 + face*10, -404); ctx.curve_to(-10 + face*10, -414, 10 + face*10, -414, 28 + face*10, -404)
        ctx.set_source_rgba(*hexc('#d8d8d8')); ctx.set_line_width(10); ctx.stroke(); ctx.restore()

# ------------------------------------------------------------------ beats
VX, CX = 250, 830
P = dict(V=VX, C=CX)
BEATS = [
 dict(id='h1', sc='hook', ml='നിങ്ങൾക്ക് ബുദ്ധിയുണ്ടോ? നമുക്ക് നോക്കാം!', cap='നിങ്ങൾക്ക് *ബുദ്ധിയുണ്ടോ?* നമുക്ക് *നോക്കാം!*', pos=P),
 dict(id='s1', sc='st', ml='കുട്ടൻ ഒരു തെങ്ങുകയറ്റക്കാരനാണ്.', cap='*കുട്ടൻ* ഒരു *തെങ്ങുകയറ്റക്കാരൻ*', pos=dict(V=VX), ring=True),
 dict(id='s2', sc='grove', ml='മത്തായിയുടെ പറമ്പിൽ, നാൽപ്പത് തെങ്ങുകളുണ്ട്.', cap='മത്തായിയുടെ പറമ്പിൽ *40 തെങ്ങ്*', count=True),
 dict(id='s3', sc='st', ml='ഒരു തെങ്ങിൽ കയറിയാൽ, മുപ്പത് രൂപ തരാം.', cap='ഒരു തെങ്ങിൽ *കയറിയാൽ ₹30* തരാം', pos=P, walk=['C'], deal=1),
 dict(id='s4', sc='st', ml='പക്ഷേ, ഒരു തെങ്ങ് കയറാതെ വിട്ടാൽ, അമ്പത് രൂപ പിഴ!', cap='കയറാതെ *വിട്ടാൽ ₹50 പിഴ!*', pos=P, deal=2),
 dict(id='s5', sc='st', ml='കുട്ടൻ സമ്മതിച്ചു.', cap='കുട്ടൻ *സമ്മതിച്ചു!*', pos=P, bub=('V', 'ശരി, സമ്മതം!', '#2fa86a')),
 dict(id='s6', sc='climb', ml='രാവിലെ തന്നെ, കുട്ടൻ കയറ്റം തുടങ്ങി.', cap='രാവിലെ കുട്ടൻ *കയറ്റം തുടങ്ങി!*'),
 dict(id='s7', sc='grove', hot=True, ml='ഉച്ചയ്ക്ക് നല്ല വെയിൽ. ക്ഷീണിച്ച കുട്ടൻ, ചില തെങ്ങുകൾ വിട്ടു.', cap='നല്ല *വെയിൽ!* ചില തെങ്ങുകൾ *കയറാതെ വിട്ടു*', marks=True),
 dict(id='s8', sc='grove', hot=True, ml='വൈകുന്നേരം, നാൽപ്പതും തീർന്നു. ഓരോന്നും, കയറി, അല്ലെങ്കിൽ വിട്ടു.', cap='*40-ഉം* തീർന്നു: *കയറി,* അല്ലെങ്കിൽ *വിട്ടു*', allq=True),
 dict(id='s9', sc='st', ml='മത്തായി കണക്ക് നോക്കി. കിട്ടേണ്ട കൂലിയും, തരേണ്ട പിഴയും, ഒരുപോലെ!', cap='കിട്ടേണ്ട *കൂലിയും* തരേണ്ട *പിഴയും* ഒരുപോലെ!', pos=P, calc=True),
 dict(id='s10', sc='st', ml='ആരും ഒന്നും തരേണ്ട. ശമ്പളം, പൂജ്യം!', cap='കുട്ടന്റെ *ശമ്പളം പൂജ്യം!*', pos=P, zero=True),
 dict(id='q1', sc='q', ml='ഇനി ചോദ്യം.', cap='ഇനി *ചോദ്യം:*', pos=P),
 dict(id='q2', sc='q', pre=0.3, ml='കുട്ടൻ, എത്ര തെങ്ങിൽ കയറി?', cap='കുട്ടൻ *എത്ര തെങ്ങിൽ* കയറി?', pos=P),
 dict(id='th', sc='think', ml='ഉത്തരം ആലോചിക്കൂ!', cap='ഉത്തരം *ആലോചിക്കൂ...*', post=4.3),
 dict(id='c1', sc='cta', ml='നിങ്ങളുടെ ഉത്തരം കമന്റ് ചെയ്യൂ!', cap='*ഉത്തരം* കമന്റ് ചെയ്യൂ!'),
 dict(id='c2', sc='share', ml='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന കൂട്ടുകാരന് അയക്കൂ!', cap='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന *കൂട്ടുകാരന്* അയക്കൂ!', pos=dict(V=300, C=780)),
 dict(id='c3', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', cap='കൂടുതൽ രഹസ്യങ്ങൾക്ക് *ഫോളോ* ചെയ്യൂ!', post=1.0),
]
MARKS = {3: True, 9: True, 12: False, 17: True, 22: False, 28: True, 31: False}   # a few sample marks only (never the count)

def draw_people(ctx, t, b, ps):
    for k in ('V', 'C'):
        if k not in ps: continue
        x, moving = ps[k]
        if x > 1250: continue
        talker = b.get('talker', 'C' if b['id'] in ('s3', 's4', 's9', 's10') else ('V' if 'bub' in b else None))
        talk = abs(math.sin(t*13))*0.8 if (talker == k and b['t0'] + 0.6 < t < b['t1']) else 0
        arm = 0.0
        if k == 'C' and b.get('deal'): arm = clamp(prog(t, b['t0'] + 0.3, 0.4))
        if k == 'V' and b.get('ring'): arm = 0.5
        face = None
        if b.get('zero') and k == 'V': face = 1
        nm = CH[k][0] if b['sc'] in ('st', 'hook') and not moving else None
        one(ctx, k, x, t, moving, talk, arm, face, nm)
        if k == 'V' and b.get('ring'): thalappu(ctx, x + 130, GROUND - 230*S, 0.9)
        if k == 'V' and b.get('zero'):         # shocked: sweat drops
            for j in range(2):
                ph = (t*1.4 + j*0.5) % 1
                ctx.save(); ctx.translate(x + 70 + j*30, GROUND - 520*S + ph*60); ctx.move_to(0, -18); ctx.curve_to(12, 0, 10, 14, 0, 14); ctx.curve_to(-10, 14, -12, 0, 0, -18)
                ctx.set_source_rgba(0.55, 0.8, 1, 1 - ph); ctx.fill(); ctx.restore()

def grove_scene(ctx, t, b, tl):
    t0 = b['t0']
    for i, (x, y, s) in enumerate(GROVE):
        p = prog(t, t0 + 0.02*i, 0.25) if b.get('count') else 1.0
        if p <= 0: continue
        ctx.save(); ctx.translate(x, y); ctx.scale(back(p), back(p)); ppalm(ctx, 0, 0, 330, s, sway=1.0, t=t); ctx.restore()
    if b.get('count'):
        n = min(40, int(clamp((t - t0)/0.82)*40) + (1 if t > t0 else 0))
        rrect(ctx, W/2 - 230, 190, 460, 150, 30); paper(ctx, '#fff4dc', 6, 8)
        mltext.draw(ctx, f'{n} തെങ്ങ്', W/2, 265, 92, color=hexc('#2f6a2a')[:3], stroke=None, max_w=420)
    if b.get('marks'):
        for k, (i, ok) in enumerate(MARKS.items()):
            x, y, s = GROVE[i]; thumb_up(ctx, x + 14, y - 330*s - 40, prog(t, t0 + 1.2 + k*0.45, 0.25), ok)
        deal_card(ctx, 300, 300, prog(t, t0 + 0.3, 0.3), 'കയറി', '+₹30', '#2f8a4a', True, 0.55)
        deal_card(ctx, 780, 300, prog(t, t0 + 2.6, 0.3), 'വിട്ടു', '-₹50', '#c0392b', False, 0.55)
    if b.get('allq'):
        for i, (x, y, s) in enumerate(GROVE):
            qtag(ctx, x + 14, y - 330*s - 40, prog(t, t0 + 0.6 + 0.03*i, 0.2), 0.8 + s*0.4)
        rrect(ctx, W/2 - 300, 170, 600, 150, 30); paper(ctx, '#fff4dc', 6, 8)
        mltext.draw(ctx, 'എത്ര കയറി?', W/2, 245, 86, color=hexc('#b5452f')[:3], stroke=None, max_w=560)

def climb_scene(ctx, t, b):
    t0, t1 = b['t0'], b['t1']
    ppalm(ctx, 470, BAND - 6, 900, 1.0, sway=0.6, t=t)
    p = sprog(t, t0 + 0.2, (t1 - t0) - 0.8)
    y = lerp(BAND - 30, 760, p)
    # climber hugging the trunk (back view): body + arms up + rope ring at the feet
    lean = 40*(((BAND - y)/900)**1.6) + 470
    ctx.save(); ctx.translate(lean - 10, y)
    hop = abs(math.sin(t*7))*14
    ctx.translate(0, -hop)
    thalappu(ctx, 0, 0, 0.8)
    for sd in (-1, 1):
        ctx.set_source_rgba(*hexc('#2f5fa8')); ctx.set_line_width(34); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(sd*22, -120); ctx.line_to(sd*44, -40); ctx.line_to(sd*30, 0); ctx.stroke()
    rrect(ctx, -62, -270, 124, 160, 40); paper(ctx, '#e07a2a', 3, 4)
    for sd in (-1, 1):
        ctx.set_source_rgba(*hexc('#c46a2a')); ctx.set_line_width(30); ctx.move_to(sd*50, -250); ctx.line_to(sd*62, -330); ctx.stroke()
        ctx.arc(sd*58, -342, 16, 0, 2*math.pi); ctx.set_source_rgba(*hexc(M.SKIN)); ctx.fill()
    ctx.arc(0, -305, 52, 0, 2*math.pi); paper(ctx, '#1d140f', 2, 3)
    ctx.rectangle(-50, -318, 100, 20); ctx.set_source_rgba(*hexc('#d8483a')); ctx.fill()       # towel band on the head
    ctx.restore()
    # coconuts dropping every ~1.3 s + "+₹30" pops (no running total shown)
    for k in range(4):
        tk = t0 + 0.8 + k*0.8
        if t < tk: continue
        f = clamp((t - tk)/0.8)
        if f < 1: coco(ctx, 560 + 25*k % 70, lerp(330, BAND - 40, f*f), 26, '#6f9a2c')
        a = clamp(1 - (t - tk - 0.8)/0.7) if t > tk + 0.8 else 1.0
        if a > 0 and k % 2 == 0:
            ctx.save(); ctx.translate(810, 640 - 60*clamp((t - tk)/1.4)); text(ctx, '+₹30', 0, 0, 80, '#2f8a4a', stroke='#ffffff', sw=8, alpha=a); ctx.restore()
    sign(ctx, W/2, 230, 'രാവിലെ 7 മണി', prog(t, t0 + 0.1, 0.3))

def draw_factory(tl):
    def draw(ctx, t):
        i = 0
        for j, b in enumerate(tl.beats):
            if t >= b['t0'] - 0.12: i = j
        b = tl.beats[i]; t0, t1 = b['t0'], b['t1']; sc = b['sc']
        z = 1.0 + 0.06*(1 - sprog(t, t0-0.12, 0.35)) + 0.015*prog(t, t0, t1-t0+0.5)
        ctx.save(); ctx.translate(W/2, H*0.45); ctx.scale(z, z); ctx.translate(-W/2, -H*0.45)
        if sc == 'grove':
            ctx.set_source_surface(grove_bg(b.get('hot', False))); ctx.paint(); grove_scene(ctx, t, b, tl)
        elif sc == 'climb':
            ctx.set_source_surface(climb_bg()); ctx.paint(); climb_scene(ctx, t, b)
        else:
            ctx.set_source_surface(street()); ctx.paint(); CS.clouds(ctx, t, False)
        if sc in ('hook', 'st', 'q', 'share'):
            ps = CS.pos_at(tl, i, t)
            draw_people(ctx, t, b, ps)
            if b.get('deal') == 1: deal_card(ctx, W/2, 330, prog(t, t0 + 1.4, 0.35), 'ഒരു തെങ്ങ് കയറിയാൽ', '+₹30', '#2f8a4a', True)
            if b.get('deal') == 2: deal_card(ctx, W/2, 330, prog(t, t0 + 0.9, 0.35), 'കയറാതെ വിട്ടാൽ പിഴ', '-₹50', '#c0392b', False)
            if 'bub' in b:
                k, s, col = b['bub']; bubble(ctx, 380, 560, s, prog(t, t0+0.3, 0.3), size=58, col=col)
            if b.get('calc'):
                calc_card(ctx, W/2, 380, prog(t, t0 + 0.8, 0.35),
                          [('കയറിയ തെങ്ങ് × ₹30', '?', '#7be07b'), ('വിട്ട തെങ്ങ് × ₹50', '?', '#ff7a6a'), ('കൂലി  =  പിഴ', '=', '#ffd23f')], t, t0 + 0.8)
            if b.get('zero'):
                rrect(ctx, W/2 - 300, 200, 600, 280, 30); paper(ctx, '#fffaf0', 6, 8)
                mltext.draw(ctx, 'ശമ്പളം', W/2, 270, 64, color=hexc('#2b2622')[:3], stroke=None, max_w=540)
                text(ctx, '₹0', W/2, 430, 170, '#d9283b')
                stamp(ctx, W/2 + 120, 560, 'പൂജ്യം!', prog(t, t0 + 1.6, 0.35), size=90)
            if sc == 'hook':
                CS.bulb(ctx, W/2, 300, prog(t, t0+0.05, 0.3), t)
                text(ctx, '?', 130, 520 + 12*math.sin(t*4), 140, '#ffd23f', stroke='#2b2622', sw=9); text(ctx, '?', 950, 500 + 12*math.sin(t*4+1), 140, '#ffd23f', stroke='#2b2622', sw=9)
            if sc == 'q':
                if b['id'] == 'q1':
                    p = back(prog(t, t0+0.1, 0.4)); ctx.save(); ctx.translate(W/2, 360); ctx.scale(max(p, 0.01), max(p, 0.01))
                    ctx.arc(0, 0, 170, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffd23f', 0.25)); ctx.fill()
                    text(ctx, '?', 0, 110, 330, '#ffd23f', stroke='#2b2622', sw=14); ctx.restore()
                else:
                    bubble(ctx, W/2, 220, 'എത്ര തെങ്ങിൽ കയറി?', prog(t, t0+0.15, 0.35), size=70, col='#d9283b')
                    pill(ctx, W/2, 370, 860, 84, '#2b2622', 'ആകെ 40 തെങ്ങ്', size=44, p=prog(t, t0+0.6, 0.3))
                    pill(ctx, W/2, 466, 860, 84, '#2f8a4a', 'കയറിയാൽ ₹30 കൂലി', size=44, p=prog(t, t0+0.9, 0.3))
                    pill(ctx, W/2, 562, 860, 84, '#a3232f', 'വിട്ടാൽ ₹50 പിഴ', size=44, p=prog(t, t0+1.2, 0.3))
                    pill(ctx, W/2, 658, 860, 84, '#1e3a8a', 'അവസാനം ബാക്കി ₹0', size=44, p=prog(t, t0+1.5, 0.3))
            if sc == 'share':
                bubble(ctx, W/2, 360, 'ബുദ്ധിമാനായ കൂട്ടുകാരന് അയക്കൂ!', prog(t, t0, 0.3), size=48)
                for k, x in enumerate((300, 780)): text(ctx, '?', x, 600 + 10*math.sin(t*5+k), 120, '#ffd23f', stroke='#2b2622', sw=8, alpha=prog(t, t0+0.4, 0.2))
        elif sc == 'think':
            ctx.set_source_rgba(0.05, 0.05, 0.15, 0.55); ctx.rectangle(0, 0, W, BAND); ctx.fill()
            bubble(ctx, W/2, 220, 'എത്ര തെങ്ങിൽ കയറി?', 1.0, size=66, col='#d9283b')
            clock5(ctx, W/2, 600, t, b['t1'] + 0.1, r=170)
            ppalm(ctx, 180, 1120, 330, 0.8, sway=1.0, t=t); ppalm(ctx, 900, 1120, 330, 0.8, sway=1.0, t=t)
            pill(ctx, W/2, 1070, 560, 100, '#d9483b', 'ആലോചിക്കൂ...', size=58, p=prog(t, t0, 0.3))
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
        if b.get('deal'): sfx += [(t0 + (1.4 if b['deal'] == 1 else 0.9), 'pop', 0.6), (t0 + 1.6, 'coin', 0.4)]
        if b['sc'] == 'climb':
            for k in range(4): sfx.append((t0 + 1.6 + k*0.8, 'pop', 0.35))
            for k in range(0, 4, 2): sfx.append((t0 + 0.8 + k*0.8, 'coin', 0.35))
        if b.get('count'):
            for k in range(0, 40, 5): sfx.append((t0 + k*0.02 + 0.1, 'tick', 0.2))
        if b.get('marks'):
            for k in range(len(MARKS)): sfx.append((t0 + 1.2 + k*0.45, 'pop', 0.35))
        if b.get('allq'): sfx.append((t0 + 0.6, 'whoosh', 0.3))
        if b.get('calc'):
            for k in range(3): sfx.append((t0 + 1.1 + k*0.9, 'pop', 0.45))
        if b.get('zero'): sfx += [(t0 + 1.6, 'pop', 0.7), (t0 + 1.7, 'wrong', 0.4)]
    return sfx

if __name__ == '__main__':
    fake = 'fake' in sys.argv
    if fake:
        import pz; pz.voice = lambda *a, **k: None
        for b in BEATS: b['dur'] = max(1.5, len(b['ml'])*0.075)
        tl = Timeline([dict(b, ml=None) for b in BEATS], lead=0.15, gap=0.2, think=0)
    else:
        tl = Timeline(BEATS, lead=0.15, gap=0.22, think=0, spk=NARR)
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
