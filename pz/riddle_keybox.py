"""Logic-riddle Short (Kandupidi 6:30 PM, 8 Dec 2026): THREE BOXES, ONE KEY. ALL on-screen text Malayalam.
The jail key is in exactly one of 3 locked boxes. Labels: box 1 'key is not here', box 2 'key is not here',
box 3 'the key is in box 2'. ONLY ONE label is true. Prisoner Sudheer may open ONE box.
ANSWER (never shown): box 1. Checked in keybox_verify.py. Reuses riddle_bridge / riddle_guards jail-yard art."""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/pz')
import case_kathakali as K          # FIRST: mlpatch + Malayalam caption / bubble / comment box
import mltext, wd
from wd import W, H, NARR, text, pill, namebox, suspect, spot, build_mix, render_raw
from pz import Timeline, clamp, prog, sprog, back, hexc, rrect, fill_stroke, mark
from riddle_bridge import sky, ground, led, clock_pole, prisoner, dashed_arrow, thought, GROUND
from riddle_guards import bricks
import keybox_verify

CLOCK0 = 600
BX = (210, 540, 870); TABLE = 1250; BW, BH = 250, 190
LABELS = ('താക്കോൽ *ഇതിലില്ല*', 'താക്കോൽ *ഇതിലില്ല*', 'താക്കോൽ *പെട്ടി 2-ൽ*')

# ------------------------------------------------------------------ art
def table(ctx):
    ctx.save()
    rrect(ctx, 40, TABLE, 1000, 46, 8); fill_stroke(ctx, '#7a4a26', 5)
    ctx.rectangle(40, TABLE+8, 1000, 6); ctx.set_source_rgba(1, 1, 1, 0.12); ctx.fill()
    for x in (90, 950):
        ctx.rectangle(x, TABLE+46, 40, GROUND+40-TABLE-46); fill_stroke(ctx, '#5a3418', 4)
    ctx.restore()

def key_icon(ctx, x, y, s=1.0, ang=0.0, glow=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    if glow:
        rg = cairo.RadialGradient(0, 0, 5, 0, 0, 150); rg.add_color_stop_rgba(0, 1, 0.9, 0.4, 0.6); rg.add_color_stop_rgba(1, 1, 0.8, 0.2, 0)
        ctx.set_source(rg); ctx.arc(0, 0, 150, 0, 2*math.pi); ctx.fill()
    ctx.arc(-60, 0, 34, 0, 2*math.pi); ctx.arc_negative(-60, 0, 15, 2*math.pi, 0); fill_stroke(ctx, '#f2c230', 4)
    ctx.rectangle(-28, -9, 110, 18); fill_stroke(ctx, '#f2c230', 4)
    ctx.rectangle(52, 9, 14, 24); fill_stroke(ctx, '#f2c230', 4)
    ctx.rectangle(72, 9, 12, 16); fill_stroke(ctx, '#f2c230', 4)
    ctx.restore()

def box(ctx, cx, n, t, p=1.0, q=False, glow=None, shake=0.0, qlow=False):
    if p <= 0: return
    ctx.save(); ctx.translate(cx + shake*math.sin(t*40), TABLE); sc = back(p); ctx.scale(sc, sc)
    x, y = -BW/2, -BH
    if glow:
        ctx.set_source_rgba(*hexc(glow, 0.45)); rrect(ctx, x-18, y-18, BW+36, BH+30, 22); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.3); ctx.rectangle(x+12, -10, BW, 14); ctx.fill()
    rrect(ctx, x, y+50, BW, BH-50, 8); fill_stroke(ctx, '#9c5a2c', 5)          # body
    ctx.move_to(x, y+56); ctx.curve_to(x, y-10, x+BW, y-10, x+BW, y+56); ctx.close_path(); fill_stroke(ctx, '#b8703a', 5)  # domed lid
    ctx.set_source_rgba(*hexc('#3a2a20'))
    for bx in (x+30, x+BW-48):
        ctx.rectangle(bx, y+8, 18, BH-8); ctx.fill()
    ctx.rectangle(x, y+46, BW, 14); ctx.fill()
    for bx in (x+39, x+BW-39):
        for by in (y+80, y+150): ctx.arc(bx, by, 4, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d9b45a')); ctx.fill()
    # padlock
    ctx.set_source_rgba(*hexc('#c9c9d2')); ctx.set_line_width(8); ctx.arc(0, y+70, 18, math.pi, 0); ctx.stroke()
    rrect(ctx, -26, y+70, 52, 44, 6); fill_stroke(ctx, '#e0b23a', 4)
    ctx.arc(0, y+88, 5, 0, 2*math.pi); ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.fill()
    # number plate
    ctx.arc(0, y+150, 30, 0, 2*math.pi); fill_stroke(ctx, '#ffd23f', 4)
    text(ctx, str(n), 0, y+164, 40, '#141414')
    if q:
        mltext.draw(ctx, '?', 0, (y+BH*0.45) if qlow else (y-90), 150, color=(1, 0.84, 0.25) if qlow else (1, 1, 1), stroke=(0.05, 0.05, 0.12), stroke_w=10)
    ctx.restore()

def label(ctx, i, p=1.0, hl=False, dim=False, ang=None):
    if p <= 0: return
    x = BX[i]; y = 900; w, h = 300, 150
    ang = (-0.04, 0.03, -0.03)[i] if ang is None else ang
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); sc = back(p); ctx.scale(sc, sc)
    if hl:
        ctx.set_source_rgba(1, 0.85, 0.2, 0.55); rrect(ctx, -w/2-16, -h/2-16, w+32, h+32, 18); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.35); ctx.rectangle(-w/2+10, -h/2+12, w, h); ctx.fill()
    ctx.rectangle(-w/2, -h/2, w, h); fill_stroke(ctx, '#f4ead2', 4)
    for tx in (-w/2+40, w/2-40):
        ctx.save(); ctx.translate(tx, -h/2); ctx.rotate(-0.4 if tx < 0 else 0.4); ctx.rectangle(-40, -14, 80, 28); ctx.set_source_rgba(1, 1, 0.8, 0.7); ctx.fill(); ctx.restore()
    mltext.draw(ctx, LABELS[i], 0, 4, 50, color=(0.1, 0.1, 0.12), stroke=None, hi=(0.78, 0.12, 0.1), max_w=262, max_lines=2)
    ctx.restore()
    # string from label down to the box
    ctx.set_source_rgba(0.2, 0.15, 0.1, 0.8); ctx.set_line_width(3)
    ctx.move_to(x, y+h/2); ctx.line_to(x, TABLE-BH-20); ctx.stroke()
    if dim:
        ctx.set_source_rgba(0.03, 0.02, 0.1, 0.45); ctx.rectangle(x-170, y-100, 340, 200); ctx.fill()

def yard(ctx, t, dark=0.0):
    sky(ctx, t); bricks(ctx, top=760); ground(ctx)
    if dark: ctx.set_source_rgba(0.03, 0.02, 0.1, dark); ctx.paint()

def clock(ctx, t, T, x=880, y=470, s=0.42):
    led(ctx, x, y, s, CLOCK0 - max(0, t - T['h9']['t0']) if t > T['h9']['t0'] else CLOCK0)

def talkv(t, b, a=0.0, c=1.0):
    d = b['t1'] - b['t0']
    return abs(math.sin(t*14))*0.7 if b['t0'] + a*d < t < b['t0'] + c*d else 0

def boxes_scene(ctx, t, T, dark=0.0, q=False, labels=(0, 0, 0), hl=None, glow=(None, None, None), dimlab=None):
    yard(ctx, t, dark); clock(ctx, t, T); table(ctx)
    for i, cx in enumerate(BX):
        label(ctx, i, labels[i], hl=(hl == i), dim=(dimlab is not None and dimlab != i))
        box(ctx, cx, i+1, t, q=q, glow=glow[i], qlow=any(labels))

# ------------------------------------------------------------------ scenes
def sc_hook(ctx, t, b, T):
    boxes_scene(ctx, t, T, dark=0.35, q=True)
    ctx.save(); ctx.translate(W/2, 640); ctx.rotate(-0.05)
    pill(ctx, 0, 0, 620, 120, '#e8283c', '99% പേരും തോൽക്കും', size=56, p=prog(t, b['t0']+0.6, 0.3)); ctx.restore()

def sc_jailer(ctx, t, b, T):
    sky(ctx, t); bricks(ctx, top=900); ground(ctx); clock(ctx, t, T)
    suspect(ctx, 300, GROUND+60, 0.85, '#55663f', t, cap='police', mood='angry', pose='point', talk=talkv(t, b), stache=True)
    namebox(ctx, 300, GROUND+120, 'ജയിലർ', 34)
    prisoner(ctx, 770, GROUND+60, 0.8, t, mood='scared', stache=False, look=-1)
    namebox(ctx, 770, GROUND+120, 'സുധീർ', 34)
    pill(ctx, 540, 700, 560, 100, '#2ecc71', 'ഒരേയൊരു അവസരം!', size=50, p=prog(t, b['t0']+0.9, 0.3))

def sc_boxes(ctx, t, b, T):
    yard(ctx, t); clock(ctx, t, T); table(ctx)
    d = t - b['t0']; dur = b['t1'] - b['t0']
    for i, cx in enumerate(BX): box(ctx, cx, i+1, t, p=prog(t, b['t0']+0.2+i*0.3, 0.35))
    # the key glows above the table, then vanishes in a puff (never shows which box)
    kp = prog(t, b['t0']+1.2, 0.4); ka = 1 - prog(t, b['t0']+dur*0.75, 0.25)
    if kp > 0 and ka > 0:
        ctx.save(); ctx.push_group(); key_icon(ctx, W/2, 760 + 8*math.sin(t*4), 1.2*back(kp), ang=-0.15); ctx.pop_group_to_source(); ctx.paint_with_alpha(ka); ctx.restore()
    if ka < 1:
        for k in range(10):
            a = k*0.63; r = 40 + 160*(1-ka)
            ctx.arc(W/2 + r*math.cos(a), 760 + r*math.sin(a), 26*ka + 4, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.5*ka); ctx.fill()
    pill(ctx, W/2, 560, 640, 96, '#141826', 'താക്കോൽ ഒന്നിൽ മാത്രം', size=46, p=prog(t, b['t0']+dur*0.6, 0.3))

def sc_chance(ctx, t, b, T):
    boxes_scene(ctx, t, T, dark=0.2)
    dur = b['t1'] - b['t0']
    pill(ctx, W/2, 620, 600, 100, '#ffd23f', 'ഒരു പെട്ടി മാത്രം!', tcol='#141414', size=52, p=prog(t, b['t0']+0.2, 0.3))
    pill(ctx, W/2, 780, 720, 100, '#e8283c', 'തെറ്റിയാൽ 10 വർഷം കൂടി ജയിൽ', size=44, p=prog(t, b['t0']+dur*0.5, 0.3))

def sc_label(ctx, t, b, T, i):
    labs = [1 if k < i else 0 for k in range(3)]; labs[i] = prog(t, b['t0']+0.25, 0.35)
    boxes_scene(ctx, t, T, dark=0.15, labels=labs, hl=i)
    spot(ctx, BX[i], 300, top=620, a=0.18)
    if i == 2:
        x0, y0 = BX[2]-150, 960; dashed_arrow(ctx, x0, y0, BX[1]+90, TABLE-BH-10, prog(t, b['t0']+(b['t1']-b['t0'])*0.5, 0.5))

def sc_rule(ctx, t, b, T):
    boxes_scene(ctx, t, T, dark=0.3, labels=(1, 1, 1))
    dur = b['t1'] - b['t0']
    pill(ctx, W/2, 610, 760, 96, '#141826', 'ഒരു എഴുത്ത് മാത്രം സത്യം', size=46, p=prog(t, b['t0']+0.2, 0.3))
    pill(ctx, 330, 740, 360, 90, '#2ecc71', '1 സത്യം ✓', size=46, p=prog(t, b['t0']+dur*0.55, 0.3))
    pill(ctx, 750, 740, 360, 90, '#e8283c', '2 കള്ളം ✕', size=46, p=prog(t, b['t0']+dur*0.72, 0.3))

def sc_clock(ctx, t, b, T):
    sky(ctx, t); bricks(ctx, top=1100); ground(ctx)
    v = CLOCK0 - max(0, t - T['h9']['t0'])
    clock_pole(ctx, W/2, v, top=900)
    ctx.save(); ctx.translate(W/2, 900); s = 2.0 + 0.06*math.sin(t*6); ctx.scale(s/0.75, s/0.75); ctx.translate(-W/2, -900)
    led(ctx, W/2, 900, 0.75, v); ctx.restore()
    pill(ctx, W/2, 1250, 460, 96, '#ffd23f', '10 മിനിറ്റ്', tcol='#141414', size=52, p=prog(t, b['t0']+0.4, 0.3))

def sc_confused(ctx, t, b, T):
    yard(ctx, t, 0.25); clock(ctx, t, T)
    spot(ctx, W/2, 380, top=560, a=0.18)
    prisoner(ctx, W/2, GROUND+110, 1.0, t, mood='scared', stache=False, look=math.sin(t*3))
    # sweat drop
    ctx.save(); ctx.translate(W/2+95, GROUND-560 + 10*((t*1.5) % 1)); ctx.move_to(0, -22); ctx.curve_to(16, 0, 14, 18, 0, 18); ctx.curve_to(-14, 18, -16, 0, 0, -22)
    ctx.set_source_rgba(*hexc('#8fd3ff')); ctx.fill(); ctx.restore()
    dur = b['t1'] - b['t0']
    thought(ctx, 250, 820, '?', prog(t, b['t0']+0.2, 0.3), 90)
    thought(ctx, 830, 760, '?', prog(t, b['t0']+0.5, 0.3), 90)
    # mini label 3 floating with a question
    ctx.save(); ctx.translate(W/2, 640); sc = back(prog(t, b['t0']+dur*0.35, 0.3)); ctx.scale(max(sc, 0.001), max(sc, 0.001))
    if sc > 0.05:
        rrect(ctx, -250, -60, 500, 120, 16); fill_stroke(ctx, '#f4ead2', 4)
        mltext.draw(ctx, 'പെട്ടി 3 സത്യമാണോ?', 0, 2, 50, color=(0.1, 0.1, 0.12), stroke=None, max_w=460, max_lines=1)
    ctx.restore()

def sc_question(ctx, t, b, T):
    boxes_scene(ctx, t, T, dark=0.4, q=True, labels=(1, 1, 1))
    pill(ctx, W/2, 640, 660, 100, '#ffd23f', 'ഏത് പെട്ടിയിൽ താക്കോൽ?', tcol='#141414', size=48, p=prog(t, b['t0']+0.6, 0.3))

def sc_think(ctx, t, b, T):
    boxes_scene(ctx, t, T, dark=0.65, q=True, labels=(1, 1, 1))
    left = 5 - (t - b['t1'])
    led(ctx, W/2, 620, 1.6, clamp(left, 0, 5) if t > b['t1'] else 5)

def sc_end(ctx, t, b, T):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, *hexc('#2a1546')); g.add_color_stop_rgba(1, *hexc('#0c0e18')); ctx.set_source(g); ctx.paint()
    ctx.save(); ctx.translate(W/2, 640); ctx.rotate(-0.03)
    ctx.set_source_rgba(0, 0, 0, 0.35); ctx.rectangle(-410, -130, 840, 280); ctx.fill()
    ctx.rectangle(-420, -140, 840, 280); fill_stroke(ctx, '#f4ead2', 4)
    mltext.draw(ctx, 'താക്കോൽ *ഏത് പെട്ടിയിൽ?*', 0, 0, 72, color=(0.1, 0.1, 0.12), stroke=None, hi=(0.78, 0.12, 0.1), max_w=760, max_lines=2)
    ctx.restore()
    for i, x in enumerate((300, 540, 780)):
        ctx.save(); ctx.translate(x, 0); ctx.scale(0.55, 0.55); ctx.translate(-x, 0)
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

SCENES = dict(hook=sc_hook, jailer=sc_jailer, boxes=sc_boxes, chance=sc_chance,
              l1=lambda c, t, b, T: sc_label(c, t, b, T, 0), l2=lambda c, t, b, T: sc_label(c, t, b, T, 1),
              l3=lambda c, t, b, T: sc_label(c, t, b, T, 2), rule=sc_rule, clock=sc_clock, confused=sc_confused,
              question=sc_question, think=sc_think, end=sc_end)

BEATS = [
    dict(id='h1', sc='hook', ml='ഒരു ശതമാനം പേർക്കു മാത്രമേ ഇത് കണ്ടുപിടിക്കാൻ പറ്റൂ!', en='*1%* പേർക്കു മാത്രമേ ഇത് കണ്ടുപിടിക്കാൻ പറ്റൂ!'),
    dict(id='h2', sc='jailer', ml='തടവുകാരൻ സുധീറിന്, ജയിലർ ഒരു അവസരം കൊടുത്തു.', en='തടവുകാരൻ *സുധീറിന്* ഒരു *അവസരം!*'),
    dict(id='h3', sc='boxes', ml='മേശപ്പുറത്ത് പൂട്ടിയ മൂന്നു പെട്ടികൾ. അതിൽ ഒന്നിൽ മാത്രം, ജയിലിന്റെ താക്കോൽ!', en='പൂട്ടിയ *3 പെട്ടികൾ*, ഒന്നിൽ മാത്രം *താക്കോൽ!*'),
    dict(id='h4', sc='chance', ml='ഒരു പെട്ടി മാത്രമേ തുറക്കാവൂ. തെറ്റിയാൽ, പത്തു വർഷം കൂടി ജയിലിൽ!', en='ഒരു പെട്ടി മാത്രം! തെറ്റിയാൽ *10 വർഷം* കൂടി!'),
    dict(id='h5', sc='l1', ml='ഒന്നാം പെട്ടിയിൽ എഴുതിയിരിക്കുന്നു, താക്കോൽ ഇതിലില്ല.', en='പെട്ടി 1: *താക്കോൽ ഇതിലില്ല*'),
    dict(id='h6', sc='l2', ml='രണ്ടാം പെട്ടിയിലും എഴുതിയിരിക്കുന്നു, താക്കോൽ ഇതിലില്ല.', en='പെട്ടി 2: *താക്കോൽ ഇതിലില്ല*'),
    dict(id='h7', sc='l3', ml='മൂന്നാം പെട്ടിയിൽ എഴുതിയിരിക്കുന്നു, താക്കോൽ രണ്ടാം പെട്ടിയിലാണ്.', en='പെട്ടി 3: *താക്കോൽ പെട്ടി 2-ൽ*'),
    dict(id='h8', sc='rule', ml='പക്ഷേ ജയിലർ പറഞ്ഞു, ഇതിൽ ഒരു എഴുത്ത് മാത്രമാണ് സത്യം. ബാക്കി രണ്ടും കള്ളമാണ്!', en='ഒന്നു മാത്രം *സത്യം*, രണ്ടും *കള്ളം!*'),
    dict(id='h9', sc='clock', ml='സമയം, പത്തു മിനിറ്റ് മാത്രം!', en='സമയം *10 മിനിറ്റ്* മാത്രം!'),
    dict(id='h10', sc='confused', ml='സുധീർ ആകെ കുഴങ്ങി. മൂന്നാം പെട്ടി പറയുന്നത് വിശ്വസിക്കണോ?', en='സുധീർ കുഴങ്ങി. പെട്ടി 3 *വിശ്വസിക്കണോ?*'),
    dict(id='h11', sc='question', ml='ഇനി ചോദ്യം, ഏതു പെട്ടിയിലാണ് താക്കോൽ?', en='ഇനി ചോദ്യം: *ഏത് പെട്ടിയിൽ* താക്കോൽ?', pre=0.3),
    dict(id='h12', sc='think', ml='അഞ്ചു സെക്കൻഡ് ആലോചിക്കൂ!', en='*ആലോചിക്കൂ...*', post=4.6),
    dict(id='h13', sc='end', ml='ഉത്തരം കമന്റ് ചെയ്യൂ! കൂടുതൽ രഹസ്യങ്ങൾക്ക് ഫോളോ ചെയ്യൂ!', en=None, post=1.1),
]

def main():
    assert keybox_verify.solve() == [1]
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
    name = 'KP_Three_Boxes_One_Key_Mini'
    print('TOTAL', round(total, 1))
    if stills:
        for i, b in enumerate(tl.beats):
            for k, f in enumerate((0.35, 0.95)):
                tt = b['t0'] + (b['t1']-b['t0'])*f + (3 if b['sc'] == 'think' and k else 0) + (1.2 if b['sc'] == 'end' and k else 0)
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); draw(ctx, tt); surf.write_to_png(f'{out}/k{i:02d}{k}.png')
        return
    sfx = []
    for i, b in enumerate(tl.beats):
        if i: sfx.append((b['t0']-0.12, 'whoosh', 0.55))
        if b['id'] == 'h1': sfx.append((b['t0']+0.6, 'thud', 0.7))
        if b['sc'] == 'boxes':
            for k in range(3): sfx.append((b['t0']+0.2+k*0.3, 'pop', 0.5))
            sfx.append((b['t0']+1.2, 'pop', 0.7))
        if b['sc'] in ('l1', 'l2', 'l3'): sfx.append((b['t0']+0.25, 'pop', 0.6))
        if b['sc'] == 'rule':
            d = b['t1']-b['t0']; sfx.append((b['t0']+d*0.55, 'pop', 0.6)); sfx.append((b['t0']+d*0.72, 'wrong', 0.4))
        if b['sc'] == 'chance': sfx.append((b['t0']+(b['t1']-b['t0'])*0.5, 'wrong', 0.35))
        if b['sc'] == 'think':
            for k in range(5): sfx.append((b['t1']+k, 'tick', 0.5))
        if b['sc'] == 'end':
            for k in range(6): sfx.append((b['t0']+0.3+k*0.17, 'tick', 0.25))
    aud = f'{out}/{name}.wav'; build_mix(aud, tl, sfx, total); render_raw(f'{out}/{name}.mp4', total, draw, aud)
    import shutil; shutil.copy(f'{out}/{name}.wav', f'{out}/{name}_mix.wav')

if __name__ == '__main__': main()
