"""Logic-riddle Short: two gates (FREEDOM / hungry LIONS), two guards (one always truthful, one always lies),
ONE question to ONE guard. ANSWER (never shown): ask either guard "Which gate would the OTHER guard say is
freedom?" and take the opposite gate. Checked in guards_verify.py. Reuses riddle_bridge / riddle_switch art."""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/pz')
from wd import (W, H, NARR, text, text_w, caption, pill, namebox, bubble, suspect, spot, build_mix, render_raw)
from pz import Timeline, clamp, prog, sprog, back, hexc, rrect, fill_stroke, OUT
from riddle_bridge import sky, ground, led, clock_pole, prisoner, paper, dashed_arrow, thought, GROUND

CLOCK0 = 600
GX = (290, 790); GTOP = 760; GW = 300
GUARD = '#b9a06a'

def bricks(ctx, top=620):
    ctx.rectangle(0, top, W, GROUND-top); ctx.set_source_rgba(*hexc('#6b5763')); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.22); ctx.set_line_width(3)
    for r in range(int((GROUND-top)/40)+1):
        yy = top + r*40; ctx.move_to(0, yy); ctx.line_to(W, yy); ctx.stroke()
        for k in range(14):
            xx = k*90 + (45 if r % 2 else 0); ctx.move_to(xx, yy); ctx.line_to(xx, yy+40); ctx.stroke()
    ctx.rectangle(0, top-20, W, 30); fill_stroke(ctx, '#3c3038', 4)
    ctx.set_source_rgba(*hexc('#2a2230')); ctx.set_line_width(4)
    for k in range(0, W, 60):
        ctx.move_to(k, top-30); ctx.line_to(k+30, top-50); ctx.line_to(k+60, top-30); ctx.stroke()
    # torches on the wall
    for x in (60, 540, 1020):
        rg = cairo.RadialGradient(x, top+70, 5, x, top+70, 150); rg.add_color_stop_rgba(0, 1, 0.8, 0.4, 0.5); rg.add_color_stop_rgba(1, 1, 0.6, 0.2, 0)
        ctx.set_source(rg); ctx.arc(x, top+70, 150, 0, 2*math.pi); ctx.fill()

def gate(ctx, cx, n, t, open_=0.0, inside=None, q=False, glow=None):
    x = cx - GW/2; y = GTOP; h = GROUND - y
    ctx.save()
    # stone arch frame
    ctx.move_to(x-34, GROUND); ctx.line_to(x-34, y+GW/2); ctx.arc(cx, y+GW/2, GW/2+34, math.pi, 0); ctx.line_to(x+GW+34, GROUND); ctx.close_path()
    fill_stroke(ctx, '#8a7f86', 5)
    for k in range(9):
        a = math.pi + k*math.pi/8
        ctx.move_to(cx + (GW/2)*math.cos(a), y+GW/2 + (GW/2)*math.sin(a)); ctx.line_to(cx + (GW/2+34)*math.cos(a), y+GW/2 + (GW/2+34)*math.sin(a))
    ctx.set_source_rgba(0, 0, 0, 0.3); ctx.set_line_width(3); ctx.stroke()
    # opening
    ctx.move_to(x, GROUND); ctx.line_to(x, y+GW/2); ctx.arc(cx, y+GW/2, GW/2, math.pi, 0); ctx.line_to(x+GW, GROUND); ctx.close_path()
    ctx.save(); ctx.clip_preserve(); ctx.new_path()
    if inside == 'lions':
        ctx.set_source_rgba(*hexc('#0b0710')); ctx.paint()
        for (ex, ey, s) in ((cx-70, y+420, 1.0), (cx+60, y+520, 0.8), (cx-10, y+620, 1.1)):
            bl = (t*0.7 + ex*0.01) % 2.6 < 0.12
            for d in (-18*s, 18*s):
                rg = cairo.RadialGradient(ex+d, ey, 1, ex+d, ey, 26*s); rg.add_color_stop_rgba(0, 1, 0.9, 0.2, 0.9); rg.add_color_stop_rgba(1, 1, 0.6, 0, 0)
                ctx.set_source(rg); ctx.arc(ex+d, ey, 26*s, 0, 2*math.pi); ctx.fill()
                if not bl:
                    ctx.save(); ctx.translate(ex+d, ey); ctx.scale(1, 0.55); ctx.arc(0, 0, 9*s, 0, 2*math.pi); ctx.restore()
                    ctx.set_source_rgba(*hexc('#ffe14a')); ctx.fill()
    elif inside == 'free':
        g = cairo.LinearGradient(0, y, 0, GROUND); g.add_color_stop_rgba(0, *hexc('#8fd3ff')); g.add_color_stop_rgba(1, *hexc('#e8f7ff')); ctx.set_source(g); ctx.paint()
        ctx.move_to(x, y+520); ctx.curve_to(cx-60, y+430, cx+80, y+450, x+GW, y+500); ctx.line_to(x+GW, GROUND); ctx.line_to(x, GROUND); ctx.close_path()
        ctx.set_source_rgba(*hexc('#5cb85c')); ctx.fill()
        ctx.move_to(cx-20, y+480); ctx.line_to(cx+20, y+480); ctx.line_to(cx+110, GROUND); ctx.line_to(cx-110, GROUND); ctx.close_path(); ctx.set_source_rgba(*hexc('#d9c38f')); ctx.fill()
        ctx.arc(cx+70, y+250, 40, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff3a0')); ctx.fill()
    else:
        ctx.set_source_rgba(*hexc('#1a1420')); ctx.paint()
    # iron bars door (slides up when open)
    oy = -open_*(h+40)
    ctx.translate(0, oy)
    ctx.set_source_rgba(*hexc('#2d2d35'));
    for k in range(7):
        bx = x + 22 + k*(GW-44)/6; ctx.rectangle(bx-7, y-40, 14, h+40); ctx.fill()
    for yy in (y+GW/2, y+GW/2+300, GROUND-60): ctx.rectangle(x, yy, GW, 16); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.12)
    for k in range(7):
        bx = x + 22 + k*(GW-44)/6; ctx.rectangle(bx-5, y-40, 4, h+40); ctx.fill()
    ctx.restore()
    if glow:
        ctx.set_source_rgba(*hexc(glow, 0.5)); ctx.set_line_width(14)
        ctx.move_to(x, GROUND); ctx.line_to(x, y+GW/2); ctx.arc(cx, y+GW/2, GW/2, math.pi, 0); ctx.line_to(x+GW, GROUND); ctx.stroke()
    # number plate
    ctx.arc(cx, y-6, 44, 0, 2*math.pi); fill_stroke(ctx, '#ffd23f', 5)
    text(ctx, str(n), cx, y+12, 52, '#141414')
    if q: text(ctx, '?', cx, y+330, 170, '#ffffff', alpha=0.9)
    ctx.restore()

def yard(ctx, t, dark=0.0, inside=(None, None), q=False, opens=(0, 0)):
    sky(ctx, t); bricks(ctx)
    for i, cx in enumerate(GX): gate(ctx, cx, i+1, t, open_=opens[i], inside=inside[i], q=q)
    ground(ctx)
    if dark: ctx.set_source_rgba(0.03, 0.02, 0.1, dark); ctx.paint()

def clock(ctx, t, T, x=540, y=420, s=0.5):
    led(ctx, x, y, s, CLOCK0 - max(0, t - T['h8']['t0']) if t > T['h8']['t0'] else CLOCK0)

def guard(ctx, x, t, mood='neutral', talk=0.0, look=0.0, s=0.8, pose='down'):
    suspect(ctx, x, GROUND+60, s, GUARD, t, cap='police', mood=mood, talk=talk, look=look, pose=pose, stache=True)

def paw(ctx, x, y, s=1.0, col='#c0392b'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.set_source_rgba(*hexc(col))
    ctx.save(); ctx.scale(1.2, 1); ctx.arc(0, 10, 22, 0, 2*math.pi); ctx.restore(); ctx.fill()
    for (dx, dy) in ((-26, -18), (-9, -32), (9, -32), (26, -18)): ctx.arc(dx, dy, 9, 0, 2*math.pi); ctx.fill()
    ctx.restore()

def sign(ctx, x, y, kind, p=1.0, ang=0.0):
    if p <= 0: return
    if kind == 'free': paper(ctx, x, y, 300, 120, [('FREEDOM', '#1e8e3e')], ang=ang, p=p, size=50)
    else:
        paper(ctx, x, y, 300, 120, [('LIONS', '#c0392b')], ang=ang, p=p, size=54)
        ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(back(p), back(p)); paw(ctx, -118, -4, 0.75); paw(ctx, 118, -4, 0.75); ctx.restore()

def truth_tag(ctx, x, y, kind, p=1.0):
    if p <= 0: return
    col, lab = ('#2ecc71', 'ALWAYS TRUTH') if kind == 't' else ('#e8283c', 'ALWAYS LIES') if kind == 'l' else ('#6a6a80', '? ? ?')
    pill(ctx, x, y, 330, 76, col, lab, size=34, p=p)

def talkv(t, b, a=0.0, c=1.0):
    d = b['t1'] - b['t0']
    return abs(math.sin(t*14))*0.7 if b['t0'] + a*d < t < b['t0'] + c*d else 0

# ------------------------------------------------------------------ scenes
def sc_hook(ctx, t, b, T):
    yard(ctx, t, 0.3, q=True)
    for i, cx in enumerate(GX): guard(ctx, cx, t, mood='sus', look=0.5 if i == 0 else -0.5)
    ctx.save(); ctx.translate(W/2, 520); ctx.rotate(-0.05); pill(ctx, 0, 0, 520, 120, '#e8283c', '99% FAIL', size=62, p=prog(t, b['t0']+0.6, 0.3)); ctx.restore()

def sc_jailer(ctx, t, b, T):
    sky(ctx, t); bricks(ctx, top=900); ground(ctx); clock(ctx, t, T)
    suspect(ctx, 300, GROUND+60, 0.85, '#55663f', t, cap='police', mood='angry', pose='point', talk=talkv(t, b))
    namebox(ctx, 300, GROUND+120, 'JAILER', 30)
    prisoner(ctx, 770, GROUND+60, 0.8, t, mood='scared', stache=True, look=-1)
    namebox(ctx, 770, GROUND+120, 'SAJAN', 30)
    pill(ctx, 540, 660, 480, 100, '#2ecc71', 'RIGHT GATE = FREE', size=44, p=prog(t, b['t0']+0.9, 0.3))

def sc_gates(ctx, t, b, T):
    d = t - b['t0']
    yard(ctx, t, inside=('free', 'lions') if d < 2.2 else ('lions', 'free'), opens=(sprog(t, b['t0']+0.3, 0.6)*0.85, sprog(t, b['t0']+0.3, 0.6)*0.85))
    clock(ctx, t, T)
    sw = int(d / 0.8) % 2
    sign(ctx, GX[sw], 640, 'free', prog(t, b['t0']+0.8, 0.3), ang=-0.04)
    sign(ctx, GX[1-sw], 640, 'lions', prog(t, b['t0']+1.4, 0.3), ang=0.04)
    pill(ctx, W/2, 500, 520, 90, '#141826', 'WHICH IS WHICH?', size=44, p=prog(t, b['t0']+2.2, 0.3))

def sc_guards(ctx, t, b, T):
    yard(ctx, t); clock(ctx, t, T)
    for i, cx in enumerate(GX):
        p = sprog(t, b['t0']+0.2+i*0.35, 0.45)
        guard(ctx, cx + (1-p)*(-500 if i == 0 else 500), t, look=0.4 if i == 0 else -0.4)
        namebox(ctx, cx, GROUND+120, 'GUARD %s' % 'AB'[i], 30)

def sc_rule(ctx, t, b, T):
    yard(ctx, t, 0.35); clock(ctx, t, T)
    half = b['t0'] + (b['t1']-b['t0'])*0.48
    spot(ctx, GX[0], 330, top=640, a=0.2 if t < half else 0.06); spot(ctx, GX[1], 330, top=640, a=0.2 if t >= half else 0.06)
    guard(ctx, GX[0], t, mood='neutral', talk=talkv(t, b, 0, 0.45), look=0.3)
    guard(ctx, GX[1], t, mood='sus', talk=talkv(t, b, 0.5, 1.0), look=-0.3)
    truth_tag(ctx, GX[0], 650, 't', prog(t, b['t0']+0.3, 0.3))
    truth_tag(ctx, GX[1], 650, 'l', prog(t, half, 0.3))
    if t > b['t0']+0.5: pz_mark(ctx, GX[0], 540, True, prog(t, b['t0']+0.5, 0.3))
    if t > half+0.2: pz_mark(ctx, GX[1], 540, False, prog(t, half+0.2, 0.3))

def pz_mark(ctx, x, y, ok, p):
    from pz import mark
    mark(ctx, x, y, 50, ok, p)

def sc_unknown(ctx, t, b, T):
    yard(ctx, t, 0.2); clock(ctx, t, T)
    d = t - b['t0']; sw = int(d/0.6) % 2
    for i, cx in enumerate(GX):
        guard(ctx, cx, t, mood='sus', look=math.sin(t*3+i))
        thought(ctx, cx+110, 1000, '?', prog(t, b['t0']+0.3+i*0.2, 0.3), 80)
    # tags shuffle between the guards then become ???
    if d < 1.6:
        truth_tag(ctx, GX[sw], 650, 't', 1); truth_tag(ctx, GX[1-sw], 650, 'l', 1)
    else:
        for cx in GX: truth_tag(ctx, cx, 650, '?', 1)
    prisoner(ctx, W/2, GROUND+90, 0.55, t, mood='scared', stache=True, look=math.sin(t*4))

def sc_one(ctx, t, b, T):
    yard(ctx, t, 0.15); clock(ctx, t, T)
    guard(ctx, GX[0], t, look=0.4); guard(ctx, GX[1], t, look=-0.4)
    paper(ctx, W/2, 620, 520, 220, [('1 GUARD', '#1a1a1a'), ('1 QUESTION', '#c0392b')], ang=-0.04, p=prog(t, b['t0']+0.2, 0.3), size=58)
    prisoner(ctx, W/2, GROUND+90, 0.6, t, mood='sus', stache=True, look=-0.6)

def sc_clock(ctx, t, b, T):
    sky(ctx, t); bricks(ctx, top=1100); ground(ctx)
    v = CLOCK0 - max(0, t - T['h8']['t0'])
    clock_pole(ctx, W/2, v, top=900)
    ctx.save(); ctx.translate(W/2, 900); s = 2.0 + 0.06*math.sin(t*6); ctx.scale(s/0.75, s/0.75); ctx.translate(-W/2, -900)
    led(ctx, W/2, 900, 0.75, v); ctx.restore()
    pill(ctx, W/2, 1250, 420, 90, '#ffd23f', '10 MINUTES', tcol='#141414', size=48, p=prog(t, b['t0']+0.4, 0.3))

def sc_sajan(ctx, t, b, T):
    yard(ctx, t, 0.3); clock(ctx, t, T)
    happy = t > b['t0'] + (b['t1']-b['t0'])*0.55
    guard(ctx, GX[0], t, s=0.6); guard(ctx, GX[1], t, s=0.6)
    spot(ctx, W/2, 360, top=640, a=0.2)
    prisoner(ctx, W/2, GROUND+110, 0.9, t, mood='happy' if happy else 'sus', stache=True, look=-0.8, talk=talkv(t, b, 0.55, 1.0) if happy else 0)
    thought(ctx, W/2+150, 1000, '!' if happy else '?', prog(t, b['t0']+0.2, 0.3), 90)

def sc_question(ctx, t, b, T):
    yard(ctx, t, 0.45, q=True); clock(ctx, t, T)
    guard(ctx, GX[0], t, mood='sus', look=0.4); guard(ctx, GX[1], t, mood='sus', look=-0.4)
    bubble_q(ctx, W/2, 620, prog(t, b['t0']+0.3, 0.3))
    pill(ctx, W/2, 440, 560, 96, '#ffd23f', 'WHAT QUESTION?', tcol='#141414', size=50, p=prog(t, b['t0']+0.7, 0.3))

def bubble_q(ctx, x, y, p):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    rrect(ctx, -230, -110, 460, 200, 40); fill_stroke(ctx, '#ffffff', 6)
    ctx.move_to(-40, 88); ctx.line_to(0, 160); ctx.line_to(40, 88); fill_stroke(ctx, '#ffffff', 6)
    ctx.rectangle(-44, 80, 88, 14); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    text(ctx, '? ? ?', 0, 30, 110, '#e8283c'); ctx.restore()

def sc_think(ctx, t, b, T):
    yard(ctx, t, 0.6, q=True)
    left = 5 - (t - b['t1'])
    led(ctx, W/2, 600, 1.8, clamp(left, 0, 5) if t > b['t1'] else 5)

def sc_end(ctx, t, b, T):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, *hexc('#2a1546')); g.add_color_stop_rgba(1, *hexc('#0c0e18')); ctx.set_source(g); ctx.paint()
    paper(ctx, W/2, 700, 840, 300, [('WHAT WOULD', '#1a1a1a'), ('YOU ASK?', '#c0392b')], p=1, size=64)
    rrect(ctx, 250, 1000, 580, 110, 55); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    word = 'ANSWER'; ty = b['t0'] + 0.3; n = int(clamp((t - ty)/1.0)*len(word)) if t >= ty else 0
    full = text_w(ctx, word, 56)
    if n: text(ctx, word[:n], W/2 - full/2, 1076, 56, '#141414', align='l')
    cx = W/2 - full/2 + (text_w(ctx, word[:n], 56) + 6 if n else 0)
    if (t*2) % 1 < 0.6: ctx.rectangle(cx, 1020, 8, 70); ctx.set_source_rgba(*hexc('#e8283c')); ctx.fill()
    text(ctx, 'Type ANSWER in the comments!', W/2, 1200, 46, '#ffd23f')
    p = 1 + 0.06*math.sin(t*8)
    ctx.save(); ctx.translate(W/2, 1340); ctx.scale(p, p); rrect(ctx, -170, -50, 340, 100, 50); ctx.set_source_rgba(*hexc('#2d6bff')); ctx.fill()
    text(ctx, '+ Follow', 0, 16, 46, '#ffffff'); ctx.restore()
    text(ctx, 'Follow for more mysteries!', W/2, 1450, 38, '#ffffff')

SCENES = dict(hook=sc_hook, jailer=sc_jailer, gates=sc_gates, guards=sc_guards, rule=sc_rule, unknown=sc_unknown, one=sc_one,
              clock=sc_clock, sajan=sc_sajan, question=sc_question, think=sc_think, end=sc_end)

BEATS = [
    dict(id='h1', sc='hook', ml='ഒരു ശതമാനം പേർക്കു മാത്രമേ ഇത് കണ്ടുപിടിക്കാൻ പറ്റൂ!', en='Only *1%* can solve this!'),
    dict(id='h2', sc='jailer', ml='ജയിലർ തടവുകാരൻ സാജനോട് പറഞ്ഞു, ശരിയായ വാതിൽ തിരഞ്ഞെടുത്താൽ നീ സ്വതന്ത്രൻ!', en='The jailer tells *Sajan:* pick the right gate and you go *FREE!*'),
    dict(id='h3', sc='gates', ml='മുന്നിൽ രണ്ടു വാതിലുകൾ. ഒന്ന് പുറത്തേക്കുള്ള വഴി. മറ്റേത്, വിശന്നിരിക്കുന്ന സിംഹങ്ങളുടെ കുഴിയിലേക്ക്!', en='Two gates: one to *FREEDOM,* one to a pit of *hungry LIONS!*'),
    dict(id='h4', sc='guards', ml='ഓരോ വാതിലിനു മുന്നിലും ഓരോ കാവൽക്കാരൻ.', en='A *guard* stands at each gate.'),
    dict(id='h5', sc='rule', ml='ഒരാൾ എപ്പോഴും സത്യം മാത്രം പറയും. മറ്റേയാൾ എപ്പോഴും കള്ളം മാത്രം പറയും.', en='One *ALWAYS tells the truth.* The other *ALWAYS lies.*'),
    dict(id='h6', sc='unknown', ml='പക്ഷേ, ആരാണ് സത്യം പറയുന്നത്, ആരാണ് കള്ളം പറയുന്നത് എന്ന് സാജന് അറിയില്ല.', en='But Sajan *doesn\'t know* who is who.'),
    dict(id='h7', sc='one', ml='ഒരേയൊരു കാവൽക്കാരനോട്, ഒരേയൊരു ചോദ്യം മാത്രം ചോദിക്കാം!', en='He can ask *ONE guard* just *ONE question!*'),
    dict(id='h8', sc='clock', ml='സമയം, പത്തു മിനിറ്റ് മാത്രം!', en='You have just *10 minutes!*'),
    dict(id='h9', sc='sajan', ml='സാജൻ ഒന്ന് ആലോചിച്ചു, പിന്നെ ചിരിച്ചു, എനിക്കു കിട്ടി!', en='Sajan thinks... then smiles: *"I\'ve got it!"*'),
    dict(id='h10', sc='question', ml='ഏതു ചോദ്യം ചോദിച്ചാലാണ്, സാജൻ ശരിയായ വാതിൽ കണ്ടുപിടിക്കുക?', en='What *ONE question* finds the *FREEDOM* gate?'),
    dict(id='h11', sc='think', ml='അഞ്ചു സെക്കൻഡ് ആലോചിക്കൂ!', en='Think for *5 seconds!*', post=4.6),
    dict(id='h12', sc='end', ml='ഉത്തരം കമന്റ് ചെയ്യൂ! കൂടുതൽ മിസ്റ്ററികൾക്ക് ഫോളോ ചെയ്യൂ!', en='Type *ANSWER* in the comments! *Follow* for more!', post=1.8),
]

def main():
    stills = 'stills' in sys.argv
    tl = Timeline(BEATS, lead=0.15, gap=0.1, think=0, spk=NARR); T = tl.by; total = tl.end + 0.3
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
        caption(ctx, b.get('en'), t, t0, t1, y=230)
    out = '/home/claude/pz/out'; os.makedirs(out, exist_ok=True)
    name = 'KP_Two_Guards_One_Question_Mini'
    print('TOTAL', round(total, 1))
    if stills:
        for i, b in enumerate(tl.beats):
            for k, f in enumerate((0.35, 0.9)):
                tt = b['t0'] + (b['t1']-b['t0'])*f + (3 if b['sc'] == 'think' and k else 0) + (1.0 if b['sc'] == 'end' and k else 0)
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); draw(ctx, tt); surf.write_to_png(f'{out}/g{i:02d}{k}.png')
        return
    sfx = []
    for i, b in enumerate(tl.beats):
        if i: sfx.append((b['t0']-0.12, 'whoosh', 0.55))
        if b['id'] == 'h1': sfx.append((b['t0']+0.6, 'thud', 0.7))
        if b['sc'] == 'gates': sfx.append((b['t0']+0.3, 'whoosh', 0.4)); sfx.append((b['t0']+0.8, 'pop', 0.6)); sfx.append((b['t0']+1.4, 'pop', 0.6))
        if b['sc'] == 'guards':
            for k in range(2): sfx.append((b['t0']+0.3+k*0.35, 'thud', 0.4))
        if b['sc'] == 'rule': sfx.append((b['t0']+0.5, 'pop', 0.6)); sfx.append((b['t0']+(b['t1']-b['t0'])*0.48+0.2, 'wrong', 0.4))
        if b['sc'] == 'one': sfx.append((b['t0']+0.2, 'pop', 0.6))
        if b['id'] == 'h9': sfx.append((b['t0']+(b['t1']-b['t0'])*0.55, 'pop', 0.7))
        if b['sc'] == 'think':
            for k in range(5): sfx.append((b['t1']+k, 'tick', 0.5))
        if b['sc'] == 'end':
            for k in range(6): sfx.append((b['t0']+0.3+k*0.17, 'tick', 0.25))
    aud = f'{out}/{name}.wav'; build_mix(aud, tl, sfx, total); render_raw(f'{out}/{name}.mp4', total, draw, aud)

if __name__ == '__main__': main()
