"""Logic-riddle Short (Kandupidi 6:30 PM, 18 Dec 2026): TWO POTS, TWENTY STONES. ALL on-screen text Malayalam.
Prisoner Mukundan gets 10 white + 10 black stones and 2 clay pots. He must put ALL stones into the pots, no pot empty.
Tomorrow the blindfolded jailer picks one pot at random, then one stone from it: white = free, black = jail for life.
How should he split the stones for the best chance?
ANSWER (never shown): 1 white stone alone in one pot, the other 19 in the other pot (14/19 ~ 74 %). Checked in stones_verify.py.
Reuses riddle_keybox / riddle_bridge / riddle_guards jail-yard art."""
import sys, math, os, random, cairo
sys.path.insert(0, '/home/claude/pz')
import case_kathakali as K          # FIRST: mlpatch + Malayalam caption / bubble / comment box
import mltext, wd
from wd import W, H, NARR, text, pill, namebox, suspect, spot, build_mix, render_raw
from pz import Timeline, clamp, prog, sprog, back, hexc, rrect, fill_stroke, lerp
from riddle_bridge import sky, ground, led, clock_pole, prisoner, dashed_arrow, thought, GROUND
from riddle_guards import bricks
import stones_verify

CLOCK0 = 600
PX = (330, 750)          # pot centres
PY = GROUND - 10         # pot base

# ------------------------------------------------------------------ art
def stone(ctx, x, y, r, white, a=1.0):
    ctx.save(); ctx.translate(x, y)
    ctx.save(); ctx.scale(1, 0.78)
    rg = cairo.RadialGradient(-r*0.35, -r*0.4, r*0.1, 0, 0, r*1.1)
    if white:
        rg.add_color_stop_rgba(0, 1, 1, 1, a); rg.add_color_stop_rgba(1, 0.78, 0.77, 0.74, a)
    else:
        rg.add_color_stop_rgba(0, 0.42, 0.42, 0.46, a); rg.add_color_stop_rgba(1, 0.06, 0.06, 0.08, a)
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source(rg); ctx.fill_preserve()
    ctx.set_source_rgba(0.08, 0.06, 0.1, a); ctx.set_line_width(3); ctx.stroke()
    ctx.restore(); ctx.restore()

def pot(ctx, cx, n, t, p=1.0, q=False, glow=None, s=1.0, by=PY, shake=0.0):
    """terracotta clay pot (manchatti/kudam), base at by"""
    if p <= 0: return
    ctx.save(); ctx.translate(cx + shake*math.sin(t*40), by); sc = back(p)*s; ctx.scale(sc, sc)
    if glow:
        rg = cairo.RadialGradient(0, -170, 20, 0, -170, 300); rg.add_color_stop_rgba(0, *hexc(glow, 0.6)); rg.add_color_stop_rgba(1, *hexc(glow, 0))
        ctx.set_source(rg); ctx.arc(0, -170, 300, 0, 2*math.pi); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.3); ctx.save(); ctx.scale(1, 0.18); ctx.arc(10, 0, 160, 0, 2*math.pi); ctx.restore(); ctx.fill()
    # body
    ctx.move_to(-70, -300); ctx.curve_to(-70, -270, -175, -250, -175, -150)
    ctx.curve_to(-175, -50, -100, 0, 0, 0); ctx.curve_to(100, 0, 175, -50, 175, -150)
    ctx.curve_to(175, -250, 70, -270, 70, -300); ctx.close_path()
    g = cairo.LinearGradient(-175, 0, 175, 0); g.add_color_stop_rgba(0, *hexc('#8e3f1f')); g.add_color_stop_rgba(0.35, *hexc('#d0703c'))
    g.add_color_stop_rgba(1, *hexc('#7a3318')); ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(*wd.OUT); ctx.set_line_width(5); ctx.stroke()
    # decorative bands
    ctx.set_source_rgba(0.35, 0.12, 0.05, 0.8); ctx.set_line_width(6)
    for yy, ww in ((-215, 150), (-195, 160)):
        ctx.move_to(-ww, yy); ctx.curve_to(-ww/2, yy+14, ww/2, yy+14, ww, yy); ctx.stroke()
    ctx.set_source_rgba(1, 0.95, 0.85, 0.5)
    for k in range(7):
        x = -120 + k*40; ctx.arc(x, -205 + 6*math.sin(k), 5, 0, 2*math.pi); ctx.fill()
    # rim + dark mouth
    ctx.save(); ctx.scale(1, 0.3); ctx.arc(0, -300/0.3, 88, 0, 2*math.pi); ctx.restore(); fill_stroke(ctx, '#b65a2c', 5)
    ctx.save(); ctx.scale(1, 0.28); ctx.arc(0, -300/0.28, 64, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(0.12, 0.05, 0.03, 1); ctx.fill()
    # number plate
    ctx.arc(0, -120, 36, 0, 2*math.pi); fill_stroke(ctx, '#ffd23f', 4)
    text(ctx, str(n), 0, -104, 46, '#141414')
    if q:
        mltext.draw(ctx, '?', 0, -420 + 10*math.sin(t*4 + cx), 150, color=(1, 0.84, 0.25), stroke=(0.05, 0.05, 0.12), stroke_w=10)
    ctx.restore()

def heap(ctx, cx, by, n, white, p=1.0, seed=1):
    """triangle-ish pile of n stones; p = how many have popped in"""
    rnd = random.Random(seed); k = 0; rows = [4, 3, 2, 1]
    for r, cnt in enumerate(rows):
        for i in range(cnt):
            if k >= n: break
            if k < n*p + 0.001:
                x = cx + (i - (cnt-1)/2)*58 + rnd.uniform(-6, 6); y = by - 26 - r*40 + rnd.uniform(-4, 4)
                stone(ctx, x, y, 30, white)
            k += 1
    # n may exceed 10: done

def count_chip(ctx, x, y, n, white, p=1.0, size=1.0):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p)*size; ctx.scale(sc, sc)
    rrect(ctx, -105, -46, 210, 92, 46); fill_stroke(ctx, '#1b1f33', 4)
    stone(ctx, -52, 0, 30, white)
    text(ctx, str(n), 38, 22, 62, '#ffffff')
    ctx.restore()

def blindfold(ctx, x, y, s, t):
    """dark cloth band over a suspect()'s eyes (head centre at y-400*s)"""
    ctx.save(); ctx.translate(x, y + 3*math.sin(t*2.2 + x*0.01)); ctx.scale(s, s)
    hy = -400
    ctx.move_to(-66, hy-28); ctx.curve_to(-20, hy-38, 20, hy-38, 66, hy-28); ctx.line_to(66, hy+4); ctx.curve_to(20, hy-6, -20, hy-6, -66, hy+4); ctx.close_path()
    fill_stroke(ctx, '#2a2a3a', 4)
    ctx.move_to(64, hy-18); ctx.curve_to(100, hy-10, 110, hy+30, 96, hy+60); ctx.set_source_rgba(*hexc('#2a2a3a')); ctx.set_line_width(12); ctx.stroke()
    ctx.restore()

def big_x(ctx, x, y, r, p=1.0):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    ctx.set_source_rgba(*hexc('#e8283c')); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-r, -r); ctx.line_to(r, r); ctx.move_to(r, -r); ctx.line_to(-r, r); ctx.stroke(); ctx.restore()

def yard(ctx, t, dark=0.0):
    sky(ctx, t); bricks(ctx, top=760); ground(ctx)
    if dark: ctx.set_source_rgba(0.03, 0.02, 0.1, dark); ctx.paint()

def clock(ctx, t, T, x=880, y=470, s=0.42):
    led(ctx, x, y, s, CLOCK0 - max(0, t - T['h7']['t0']) if t > T['h7']['t0'] else CLOCK0)

def talkv(t, b, a=0.0, c=1.0):
    d = b['t1'] - b['t0']
    return abs(math.sin(t*14))*0.7 if b['t0'] + a*d < t < b['t0'] + c*d else 0

# ------------------------------------------------------------------ scenes
def sc_hook(ctx, t, b, T):
    yard(ctx, t, 0.35); clock(ctx, t, T)
    for i, cx in enumerate(PX): pot(ctx, cx, i+1, t, q=True)
    for k in range(8):   # stones orbiting
        a = t*1.6 + k*math.pi/4; stone(ctx, W/2 + 380*math.cos(a), 900 + 120*math.sin(a), 30, k % 2 == 0)
    ctx.save(); ctx.translate(W/2, 640); ctx.rotate(-0.05)
    pill(ctx, 0, 0, 620, 120, '#e8283c', '99% പേരും തോൽക്കും', size=56, p=prog(t, b['t0']+0.6, 0.3)); ctx.restore()

def sc_jailer(ctx, t, b, T):
    sky(ctx, t); bricks(ctx, top=900); ground(ctx); clock(ctx, t, T)
    suspect(ctx, 300, GROUND+60, 0.85, '#55663f', t, cap='police', mood='angry', pose='point', talk=talkv(t, b), stache=True)
    namebox(ctx, 300, GROUND+120, 'ജയിലർ', 34)
    prisoner(ctx, 770, GROUND+60, 0.8, t, mood='scared', stache=False, look=-1)
    namebox(ctx, 770, GROUND+120, 'മുകുന്ദൻ', 34)
    pill(ctx, 540, 700, 600, 100, '#2ecc71', 'ഒരേയൊരു അവസരം!', size=48, p=prog(t, b['t0']+0.9, 0.3))

def sc_stones(ctx, t, b, T):
    yard(ctx, t); clock(ctx, t, T)
    dur = b['t1'] - b['t0']
    pw = prog(t, b['t0']+0.2, dur*0.3); pb = prog(t, b['t0']+0.2+dur*0.3, dur*0.3)
    heap(ctx, 300, 1080, 10, True, pw, 3); heap(ctx, 780, 1080, 10, False, pb, 5)
    count_chip(ctx, 300, 1150, 10, True, prog(t, b['t0']+0.2+dur*0.28, 0.3))
    count_chip(ctx, 780, 1150, 10, False, prog(t, b['t0']+0.2+dur*0.58, 0.3))
    for i, cx in enumerate(PX): pot(ctx, cx, i+1, t, p=prog(t, b['t0']+dur*0.72+i*0.2, 0.35), s=0.7)

def sc_fill(ctx, t, b, T):
    yard(ctx, t, 0.1); clock(ctx, t, T)
    dur = b['t1'] - b['t0']
    for i, cx in enumerate(PX): pot(ctx, cx, i+1, t)
    # stones fly in a mixed, non-revealing pattern (looping)
    rnd = random.Random(7)
    for k in range(10):
        st = b['t0'] + 0.2 + k*dur/11; f = prog(t, st, 0.6)
        if 0 < f < 1:
            tgt = PX[rnd.randint(0, 1)]; x0 = W/2 + rnd.uniform(-80, 80)
            x = lerp(x0, tgt, f); y = lerp(820, PY-300, f) - 220*math.sin(math.pi*f)
            stone(ctx, x, y, 28, rnd.random() < 0.5)
    pill(ctx, W/2, 620, 720, 100, '#ffd23f', 'എല്ലാ കല്ലും ഇടണം', tcol='#141414', size=48, p=prog(t, b['t0']+0.3, 0.3))
    pill(ctx, W/2, 760, 760, 100, '#e8283c', 'ഒരു കുടവും ഒഴിയരുത്!', size=48, p=prog(t, b['t0']+dur*0.55, 0.3))

def sc_blind(ctx, t, b, T):
    yard(ctx, t, 0.2); clock(ctx, t, T)
    dur = b['t1'] - b['t0']
    for i, cx in enumerate(PX):
        sel = int((t - b['t0'])*2.2) % 2 == i and t > b['t0'] + dur*0.35
        pot(ctx, cx, i+1, t, s=0.8, glow='#ffd23f' if sel else None)
    jx = W/2; suspect(ctx, jx, GROUND-260, 0.75, '#55663f', t, cap='police', mood='neutral', pose='point' if t > b['t0']+dur*0.35 else 'down', stache=True)
    blindfold(ctx, jx, GROUND-260, 0.75, t)
    pill(ctx, W/2, 560, 520, 96, '#141826', 'കണ്ണുകെട്ടി', size=50, p=prog(t, b['t0']+0.3, 0.3))
    # one stone rises out with '?'
    f = prog(t, b['t0']+dur*0.7, 0.5)
    if f > 0:
        ctx.save(); ctx.translate(W/2+260, 760 - 40*f); sc = back(f); ctx.scale(sc, sc)
        ctx.arc(0, 0, 70, 0, 2*math.pi); fill_stroke(ctx, '#8a8a92', 5)
        mltext.draw(ctx, '?', 0, 0, 100, color=(1, 1, 1), stroke=(0.05, 0.05, 0.12), stroke_w=8)
        ctx.restore()

def sc_outcome(ctx, t, b, T):
    yard(ctx, t, 0.35); clock(ctx, t, T)
    dur = b['t1'] - b['t0']
    p1 = prog(t, b['t0']+0.2, 0.35); p2 = prog(t, b['t0']+dur*0.5, 0.35)
    for (y, white, lab, col, p) in ((800, True, 'വെള്ള = മോചനം!', '#2ecc71', p1), (1130, False, 'കറുപ്പ് = ജീവപര്യന്തം', '#e8283c', p2)):
        if p <= 0: continue
        ctx.save(); ctx.translate(W/2, y); sc = back(p); ctx.scale(sc, sc)
        rrect(ctx, -440, -120, 880, 240, 30); fill_stroke(ctx, col, 6)
        stone(ctx, -320, 0, 70, white)
        mltext.draw(ctx, lab, 90, 0, 62, color=(1, 1, 1), stroke=(0.05, 0.05, 0.1), stroke_w=6, max_w=600, max_lines=1)
        ctx.restore()
    # open gate glow behind green / prison bars on red: small icons
    if p2 > 0.5:
        ctx.save(); ctx.set_source_rgba(0.1, 0.1, 0.12, 0.8); ctx.set_line_width(10)
        for k in range(5): ctx.move_to(W/2-430+60+k*30, 1015); ctx.line_to(W/2-430+60+k*30, 1015)
        ctx.restore()

def sc_clock(ctx, t, b, T):
    sky(ctx, t); bricks(ctx, top=1100); ground(ctx)
    v = CLOCK0 - max(0, t - T['h7']['t0'])
    clock_pole(ctx, W/2, v, top=900)
    ctx.save(); ctx.translate(W/2, 900); s = 2.0 + 0.06*math.sin(t*6); ctx.scale(s/0.75, s/0.75); ctx.translate(-W/2, -900)
    led(ctx, W/2, 900, 0.75, v); ctx.restore()
    pill(ctx, W/2, 1250, 460, 96, '#ffd23f', '10 മിനിറ്റ്', tcol='#141414', size=52, p=prog(t, b['t0']+0.4, 0.3))

def sc_try(ctx, t, b, T):
    yard(ctx, t, 0.15); clock(ctx, t, T)
    dur = b['t1'] - b['t0']
    for i, cx in enumerate(PX):
        pot(ctx, cx, i+1, t, s=0.85)
        count_chip(ctx, cx-110, 880, 5, True, prog(t, b['t0']+0.3+i*0.3, 0.3), 0.85)
        count_chip(ctx, cx+110, 880, 5, False, prog(t, b['t0']+0.45+i*0.3, 0.3), 0.85)
    ctx.save(); ctx.translate(W/2, 650); sc = back(prog(t, b['t0']+dur*0.55, 0.35)); ctx.scale(max(sc, 0.001), max(sc, 0.001))
    if sc > 0.05:
        rrect(ctx, -300, -70, 600, 140, 20); fill_stroke(ctx, '#f4ead2', 5)
        mltext.draw(ctx, 'സാധ്യത *50%* മാത്രം', 0, 0, 60, color=(0.1, 0.1, 0.12), stroke=None, hi=(0.78, 0.12, 0.1), max_w=560, max_lines=1)
    ctx.restore()

def sc_confused(ctx, t, b, T):
    yard(ctx, t, 0.25); clock(ctx, t, T)
    spot(ctx, W/2, 380, top=560, a=0.18)
    prisoner(ctx, W/2, GROUND+110, 1.0, t, mood='scared', stache=False, look=math.sin(t*3))
    ctx.save(); ctx.translate(W/2+95, GROUND-560 + 10*((t*1.5) % 1)); ctx.move_to(0, -22); ctx.curve_to(16, 0, 14, 18, 0, 18); ctx.curve_to(-14, 18, -16, 0, 0, -22)
    ctx.set_source_rgba(*hexc('#8fd3ff')); ctx.fill(); ctx.restore()
    dur = b['t1'] - b['t0']
    thought(ctx, 240, 820, '?', prog(t, b['t0']+0.2, 0.3), 90)
    thought(ctx, 840, 760, '?', prog(t, b['t0']+0.5, 0.3), 90)
    ctx.save(); ctx.translate(W/2, 640); sc = back(prog(t, b['t0']+dur*0.35, 0.3)); ctx.scale(max(sc, 0.001), max(sc, 0.001))
    if sc > 0.05:
        rrect(ctx, -330, -60, 660, 120, 16); fill_stroke(ctx, '#f4ead2', 4)
        mltext.draw(ctx, 'ഇതിലും നല്ല വഴിയുണ്ടോ?', 0, 2, 54, color=(0.1, 0.1, 0.12), stroke=None, max_w=620, max_lines=1)
    ctx.restore()

def sc_question(ctx, t, b, T):
    yard(ctx, t, 0.4); clock(ctx, t, T)
    for i, cx in enumerate(PX): pot(ctx, cx, i+1, t, q=True, s=0.9)
    count_chip(ctx, 330, 860, 10, True, 1); count_chip(ctx, 750, 860, 10, False, 1)
    pill(ctx, W/2, 640, 740, 100, '#ffd23f', 'കല്ലുകൾ എങ്ങനെ ഇടണം?', tcol='#141414', size=50, p=prog(t, b['t0']+0.6, 0.3))

def sc_think(ctx, t, b, T):
    yard(ctx, t, 0.65)
    for i, cx in enumerate(PX): pot(ctx, cx, i+1, t, q=True, s=0.9)
    left = 5 - (t - b['t1'])
    led(ctx, W/2, 680, 1.6, clamp(left, 0, 5) if t > b['t1'] else 5)

def sc_end(ctx, t, b, T):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, *hexc('#2a1546')); g.add_color_stop_rgba(1, *hexc('#0c0e18')); ctx.set_source(g); ctx.paint()
    ctx.save(); ctx.translate(W/2, 640); ctx.rotate(-0.03)
    ctx.set_source_rgba(0, 0, 0, 0.35); ctx.rectangle(-410, -130, 840, 280); ctx.fill()
    ctx.rectangle(-420, -140, 840, 280); fill_stroke(ctx, '#f4ead2', 4)
    mltext.draw(ctx, 'കല്ലുകൾ *എങ്ങനെ ഇടണം?*', 0, 0, 72, color=(0.1, 0.1, 0.12), stroke=None, hi=(0.78, 0.12, 0.1), max_w=760, max_lines=2)
    ctx.restore()
    K.comment_box(ctx, 900, t, b['t0']+0.3)
    mltext.draw(ctx, '*ഉത്തരം* കമന്റ് ചെയ്യൂ!', W/2, 1110, 62, color=(1, 1, 1), stroke=(0.03, 0.04, 0.1), stroke_w=7)
    pz_ = 1 + 0.06*math.sin(t*8)
    ctx.save(); ctx.translate(W/2, 1260); ctx.scale(pz_, pz_)
    rrect(ctx, -170, -50, 340, 100, 50); ctx.set_source_rgba(*hexc('#2d6bff')); ctx.fill()
    ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(46)
    xb, yb, w_, h_, xa, ya = ctx.text_extents('+ Follow'); ctx.move_to(-w_/2 - xb, 16); ctx.set_source_rgba(1, 1, 1, 1); ctx.show_text('+ Follow'); ctx.new_path()
    ctx.restore()
    mltext.draw(ctx, 'കൂടുതൽ രഹസ്യങ്ങൾക്ക് ഫോളോ ചെയ്യൂ!', W/2, 1370, 44, color=(0.75, 0.78, 0.88), stroke=None)
    mltext.draw(ctx, 'ബുദ്ധിമാനാണെന്ന് കരുതുന്ന കൂട്ടുകാരന് അയക്കൂ', W/2, 1450, 40, color=(1, 0.84, 0.25), stroke=None, max_w=940, max_lines=1)

SCENES = dict(hook=sc_hook, jailer=sc_jailer, stones=sc_stones, fill=sc_fill, blind=sc_blind, outcome=sc_outcome,
              clock=sc_clock, tryit=sc_try, confused=sc_confused, question=sc_question, think=sc_think, end=sc_end)

BEATS = [
    dict(id='h1', sc='hook', ml='ഒരു ശതമാനം പേർക്കു മാത്രമേ ഇതിന് ശരിയുത്തരം കിട്ടൂ!', en='*1%* പേർക്കു മാത്രമേ *ശരിയുത്തരം* കിട്ടൂ!'),
    dict(id='h2', sc='jailer', ml='തടവുകാരൻ മുകുന്ദന്, ജയിലർ ഒരു അവസരം കൊടുത്തു.', en='തടവുകാരൻ *മുകുന്ദന്* ഒരു *അവസരം!*'),
    dict(id='h3', sc='stones', ml='പത്തു വെള്ളക്കല്ലുകൾ, പത്തു കറുത്ത കല്ലുകൾ, പിന്നെ രണ്ടു മൺകുടങ്ങൾ.', en='*10 വെള്ളക്കല്ല്*, *10 കറുത്ത കല്ല്*, *2 കുടം*'),
    dict(id='h4', sc='fill', ml='എല്ലാ കല്ലുകളും, രണ്ടു കുടങ്ങളിൽ ഇഷ്ടം പോലെ ഇടാം. ഒരു കുടവും ഒഴിയരുത്.', en='എല്ലാ കല്ലും *ഇഷ്ടം പോലെ* ഇടാം, ഒരു കുടവും *ഒഴിയരുത്*'),
    dict(id='h5', sc='blind', ml='നാളെ ജയിലർ കണ്ണുകെട്ടി, ഒരു കുടത്തിൽ നിന്ന് ഒരു കല്ല് എടുക്കും.', en='ജയിലർ *കണ്ണുകെട്ടി* ഒരു കുടത്തിൽ നിന്ന് *ഒരു കല്ല്* എടുക്കും'),
    dict(id='h6', sc='outcome', ml='വെള്ളയാണെങ്കിൽ മോചനം! കറുപ്പാണെങ്കിൽ ജീവപര്യന്തം!', en='*വെള്ള* എങ്കിൽ മോചനം! *കറുപ്പ്* എങ്കിൽ ജീവപര്യന്തം!'),
    dict(id='h7', sc='clock', ml='ആലോചിക്കാൻ, പത്തു മിനിറ്റ് മാത്രം!', en='സമയം *10 മിനിറ്റ്* മാത്രം!'),
    dict(id='h8', sc='tryit', ml='അഞ്ചും അഞ്ചും വീതം ഇട്ടാൽ, സാധ്യത പകുതി മാത്രം.', en='5-ഉം 5-ഉം വീതം? സാധ്യത *പകുതി* മാത്രം'),
    dict(id='h9', sc='confused', ml='മുകുന്ദൻ ആകെ കുഴങ്ങി. ഇതിലും നല്ല ഒരു വഴിയുണ്ടോ?', en='ഇതിലും *നല്ല വഴി* ഉണ്ടോ?'),
    dict(id='h10', sc='question', ml='ഇനി ചോദ്യം, ഏറ്റവും കൂടുതൽ സാധ്യതയ്ക്ക്, കല്ലുകൾ എങ്ങനെ ഇടണം?', en='ഇനി ചോദ്യം: കല്ലുകൾ *എങ്ങനെ ഇടണം?*', pre=0.3),
    dict(id='h11', sc='think', ml='അഞ്ചു സെക്കൻഡ് ആലോചിക്കൂ!', en='*ആലോചിക്കൂ...*', post=4.6),
    dict(id='h12', sc='end', ml='ഉത്തരം കമന്റ് ചെയ്യൂ! കൂടുതൽ രഹസ്യങ്ങൾക്ക് ഫോളോ ചെയ്യൂ!', en=None, post=1.1),
]

def main():
    best, splits = stones_verify.solve(); assert splits == [((1, 0), (9, 10))]
    stills = 'stills' in sys.argv
    tl = Timeline(BEATS, lead=0.15, gap=0.2, think=0, spk=NARR); T = tl.by; total = tl.end + 0.3
    def draw(ctx, t):
        cur = tl.beats[0]
        for b in tl.beats:
            if t >= b['t0'] - 0.12: cur = b
        b = cur; t0, t1 = b['t0'], b['t1']
        z = 1.0 + 0.06*(1 - sprog(t, t0-0.12, 0.3)) + 0.025*prog(t, t0, t1-t0+0.5)
        ctx.save(); ctx.translate(W/2, H/2); ctx.scale(z, z); ctx.translate(-W/2, -H/2)
        SCENES[b['sc']](ctx, t, b, T)
        ctx.restore()
        fl = 1 - prog(t, t0 - 0.12, 0.12)
        if 0 < fl < 1 and b is not tl.beats[0]: ctx.set_source_rgba(1, 1, 1, 0.25*fl); ctx.paint()
        wd.caption(ctx, b.get('en'), t, t0, t1, y=230)
    out = '/home/claude/pz/out'; os.makedirs(out, exist_ok=True)
    name = 'KP_Two_Pots_Twenty_Stones_Mini'
    print('TOTAL', round(total, 1))
    if stills:
        for i, b in enumerate(tl.beats):
            for k, f in enumerate((0.35, 0.95)):
                tt = b['t0'] + (b['t1']-b['t0'])*f + (3 if b['sc'] == 'think' and k else 0) + (1.2 if b['sc'] == 'end' and k else 0)
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); draw(ctx, tt); surf.write_to_png(f'{out}/k{i:02d}{k}.png')
        return
    sfx = []
    for i, b in enumerate(tl.beats):
        d = b['t1'] - b['t0']
        if i: sfx.append((b['t0']-0.12, 'whoosh', 0.55))
        if b['id'] == 'h1': sfx.append((b['t0']+0.6, 'thud', 0.7))
        if b['sc'] == 'stones':
            for k in range(4): sfx.append((b['t0']+0.2+k*d*0.15, 'pop', 0.45))
            for k in range(2): sfx.append((b['t0']+d*0.72+k*0.2, 'pop', 0.6))
        if b['sc'] == 'fill':
            for k in range(10): sfx.append((b['t0']+0.8+k*d/11, 'tick', 0.35))
            sfx.append((b['t0']+d*0.55, 'wrong', 0.35))
        if b['sc'] == 'outcome':
            sfx.append((b['t0']+0.2, 'pop', 0.6)); sfx.append((b['t0']+d*0.5, 'wrong', 0.4))
        if b['sc'] == 'tryit': sfx.append((b['t0']+d*0.55, 'pop', 0.6))
        if b['sc'] == 'question': sfx.append((b['t0']+0.6, 'pop', 0.6))
        if b['sc'] == 'think':
            for k in range(5): sfx.append((b['t1']+k, 'tick', 0.5))
        if b['sc'] == 'end':
            for k in range(6): sfx.append((b['t0']+0.3+k*0.17, 'tick', 0.25))
    aud = f'{out}/{name}.wav'; build_mix(aud, tl, sfx, total); render_raw(f'{out}/{name}.mp4', total, draw, aud)

if __name__ == '__main__': main()
