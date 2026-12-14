"""Kannur kalari whodunit (Kandupidi 1:30 PM Short, 14 Dec 2026). ALL on-screen text Malayalam.
1 TRUTH case: Sudheer (student) "I didn't do it" / Bindu (massage therapist) "Kannan didn't do it" / Kannan (watchman) "Sudheer did it".
Sudheer and Kannan contradict each other, so exactly one of them is true -> Bindu must be lying -> ANSWER: Kannan.
Reuses every Malayalam patch from case_kathakali.py and adds flat() location 'kalari' (kalari hall at night)."""
import sys, math, random
sys.path.insert(0, '/home/claude/pz')
import case_kathakali as K          # imports mlpatch first + installs all Malayalam wd patches
import cairo
import wd
from wd import W, H, text, rrect, hexc, fill_stroke, OUT


def palm(ctx, x, y, h, t, k=0, col='#0e1a22'):
    """coconut palm silhouette, gently swaying"""
    sw = 10*math.sin(t*0.8 + k)
    ctx.move_to(x - 14, y); ctx.curve_to(x - 10, y - h*0.5, x + 20 + sw*0.5, y - h*0.8, x + sw, y - h)
    ctx.line_to(x + sw + 14, y - h); ctx.curve_to(x + 34 + sw*0.5, y - h*0.8, x + 6, y - h*0.5, x + 14, y)
    ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    cx, cy = x + sw + 7, y - h
    for j in range(8):
        a = -math.pi + j*math.pi/7 + 0.08*math.sin(t*1.3 + j + k)
        ex, ey = cx + math.cos(a)*170, cy + math.sin(a)*90 + 70
        ctx.move_to(cx, cy); ctx.curve_to(cx + math.cos(a)*90, cy + math.sin(a)*70 - 30, ex, ey - 30, ex, ey)
        ctx.set_line_width(16); ctx.set_source_rgba(*hexc(col)); ctx.stroke()
    for j in range(3):
        ctx.arc(cx - 14 + j*14, cy + 14, 11, 0, 2*math.pi); ctx.set_source_rgba(*hexc(col)); ctx.fill()


def staff(ctx, x0, y0, x1, y1):
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.set_source_rgba(*hexc('#3a2210')); ctx.set_line_width(14); ctx.stroke()
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.set_source_rgba(*hexc('#a8743a')); ctx.set_line_width(8); ctx.stroke()


def kalari(ctx, t, s):
    g = cairo.LinearGradient(0, 0, 0, 1250)
    g.add_color_stop_rgba(0, *hexc('#081228')); g.add_color_stop_rgba(0.6, *hexc('#1c2452')); g.add_color_stop_rgba(1, *hexc('#3a2e5e'))
    ctx.set_source(g); ctx.paint()
    rnd = random.Random(5)
    for k in range(60):
        x, y = rnd.uniform(0, W), rnd.uniform(380, 820); a = 0.25 + 0.3*math.sin(t*3 + k)
        ctx.set_source_rgba(1, 1, 1, a); ctx.arc(x, y, rnd.uniform(1.2, 2.6), 0, 2*math.pi); ctx.fill()
    # crescent moon
    ctx.arc(190, 560, 62, 0, 2*math.pi); ctx.set_source_rgba(0.98, 0.95, 0.82, 0.95); ctx.fill()
    ctx.arc(220, 545, 56, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#121a3a')); ctx.fill()
    # palms behind
    for k, (px, ph) in enumerate(((70, 430), (330, 360), (960, 470), (1060, 380))):
        palm(ctx, px, 1110, ph, t, k)
    ctx.rectangle(0, 900, W, 300); ctx.set_source_rgba(0.03, 0.05, 0.12, 0.3); ctx.fill()
    # kalari hall: laterite walls, two-tier tiled roof
    x0, x1, top, base = 170, 910, 930, 1250
    ctx.rectangle(x0, top, x1 - x0, base - top); fill_stroke(ctx, '#a0503a', 5)
    ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(2)
    for j in range(1, 8): ctx.move_to(x0, top + j*40); ctx.line_to(x1, top + j*40); ctx.stroke()
    for j in range(8):
        for i in range(10):
            xx = x0 + i*80 + (40 if j % 2 else 0)
            if xx < x1: ctx.move_to(xx, top + j*40); ctx.line_to(xx, top + j*40 + 40); ctx.stroke()
    def roof(yb, yt, inset, col):
        ctx.move_to(x0 - 70 + inset, yb); ctx.line_to(x0 + 60 + inset, yt); ctx.line_to(x1 - 60 - inset, yt); ctx.line_to(x1 + 70 - inset, yb); ctx.close_path()
        fill_stroke(ctx, col, 5)
        ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(3)
        n = 14
        for i in range(n + 1):
            u = i/n
            ctx.move_to(x0 - 70 + inset + u*(x1 - x0 + 140 - 2*inset), yb); ctx.line_to(x0 + 60 + inset + u*(x1 - x0 - 120 - 2*inset), yt); ctx.stroke()
    roof(top + 8, top - 90, 0, '#8a3a22')
    rrect(ctx, x0 + 120, top - 150, x1 - x0 - 240, 62, 6); fill_stroke(ctx, '#7a5236', 4)
    roof(top - 140, top - 230, 150, '#9a4426')
    # name board
    rrect(ctx, 330, top - 330, 420, 86, 12); fill_stroke(ctx, '#f2e6c8', 5)
    text(ctx, 'കളരി', 540, top - 268, 58, '#8a1a1e')
    # open doorway: inside staffs on the wall + puttara with a lamp, red glow = crime spot
    a = 0.7 + 0.3*math.sin(t*6)
    dx0, dx1 = 400, 680
    rrect(ctx, dx0, top + 40, dx1 - dx0, base - top - 40, 6); fill_stroke(ctx, '#2a1610', 5)
    ctx.set_source_rgba(0.9, 0.55, 0.25, 0.55); rrect(ctx, dx0 + 14, top + 54, dx1 - dx0 - 28, base - top - 54, 4); ctx.fill()
    staff(ctx, dx0 + 40, top + 80, dx0 + 150, top + 200); staff(ctx, dx0 + 150, top + 80, dx0 + 40, top + 200)
    staff(ctx, dx1 - 150, top + 80, dx1 - 40, top + 200); staff(ctx, dx1 - 40, top + 80, dx1 - 150, top + 200)
    # puttara: 7 small steps
    cx = (dx0 + dx1)/2
    for i in range(7):
        w = 150 - i*18
        ctx.rectangle(cx - w/2, base - 14 - i*12, w, 12); fill_stroke(ctx, '#c9a070', 2)
    K.lamp(ctx, cx, base - 98, 0.17, t)
    ctx.set_source_rgba(1, 0.12, 0.1, 0.38*a); rrect(ctx, dx0 + 14, top + 54, dx1 - dx0 - 28, base - top - 54, 4); ctx.fill()
    rg = cairo.RadialGradient(cx, 1150, 10, cx, 1150, 330); rg.add_color_stop_rgba(0, 1, 0.1, 0.1, 0.38*a); rg.add_color_stop_rgba(1, 1, 0, 0, 0)
    ctx.set_source(rg); ctx.paint()
    # side windows with wooden bars
    for wx in (220, 760):
        rrect(ctx, wx, top + 70, 110, 120, 6); fill_stroke(ctx, '#1a1220', 4)
        ctx.set_source_rgba(1, 0.75, 0.4, 0.5); rrect(ctx, wx + 8, top + 78, 94, 104, 4); ctx.fill()
        for b in range(4):
            ctx.rectangle(wx + 14 + b*24, top + 74, 8, 112); ctx.set_source_rgba(*hexc('#5a3218')); ctx.fill()
    ctx.rectangle(0, base, W, H); ctx.set_source_rgba(*hexc('#1a1410')); ctx.fill()
    # place sign
    rrect(ctx, 260, 1310, 560, 180, 16); fill_stroke(ctx, '#f2e6c8', 6)
    text(ctx, 'കണ്ണൂർ', 540, 1372, 54, '#8a1a1e')
    rrect(ctx, 300, 1410, 480, 56, 10); ctx.set_source_rgba(*hexc('#8a1a1e')); ctx.fill()
    text(ctx, 'രാത്രി 10 മണി', 540, 1452, 36, '#ffffff')
    K.tape(ctx, 1640, -0.04, t)


_flat = wd.flat
def flat(ctx, t, s):
    if s.get('place') == 'kalari': return kalari(ctx, t, s)
    return _flat(ctx, t, s)
wd.flat = flat

TL, LL = '1 സത്യം ✓', '2 കള്ളം ✕'
RULE = 'ഒരാൾ മാത്രം സത്യം പറയുന്നു'
CASE = dict(
    n_true=1,
    suspects=[
        dict(name='സുധീർ', robe='#c0392b', stmt=('not', 'Sudheer'), short='"ഞാൻ കൊന്നിട്ടില്ല."', mood='sus', key='Sudheer', stache=True),
        dict(name='ബിന്ദു', robe='#7b3fa0', stmt=('not', 'Kannan'), short='"കണ്ണൻ കൊന്നിട്ടില്ല."', mood='sus', stache=False, cap='bun', key='Bindu'),
        dict(name='കണ്ണൻ', robe='#2f7a4a', stmt=('did', 'Sudheer'), short='"സുധീർ ആണ് കൊന്നത്."', mood='sus', key='Kannan', stache=True, cap='bald'),
    ],
    beats=[
        dict(id='k1', scene='lineup', fail='99% തോൽക്കും', ml='ആരാണ് കൊലയാളി? തൊണ്ണൂറ്റൊമ്പത് ശതമാനം പേരും ഇത് തെറ്റിക്കും!',
             en='ആരാണ് *കൊലയാളി?* *99%* പേരും തെറ്റിക്കും!'),
        dict(id='k2', scene='place', place='kalari', ml='കണ്ണൂരിലെ ഒരു പഴയ കളരി. രാത്രി പത്തു മണിക്ക്, കളരി ആശാനെ കളരിക്കുള്ളിൽ മരിച്ച നിലയിൽ കണ്ടെത്തി.',
             en='കണ്ണൂരിലെ *കളരിയിൽ* ആശാൻ *മരിച്ച* നിലയിൽ!'),
        dict(id='k3', scene='police', talking=True, ml='പോലീസ് അവിടെയുണ്ടായിരുന്ന മൂന്നു പേരെ ചോദ്യം ചെയ്തു.', en='പോലീസ് *മൂന്നു പേരെ* ചോദ്യം ചെയ്തു'),
        dict(id='k4', scene='rule', truth_label=TL, lies_label=LL, ml='പോലീസിന് ഒരു കാര്യം മാത്രം ഉറപ്പാണ്.', en='പോലീസിന് *ഒരു കാര്യം* മാത്രം ഉറപ്പാണ്'),
        dict(id='k5', scene='rule', truth_label=TL, lies_label=LL, truth=True, truth_dt=0.5, lies=True, lies_dt=1.6,
             ml='ഇവരിൽ ഒരാൾ മാത്രം സത്യം പറയുന്നു. ബാക്കി രണ്ടുപേരും കള്ളം പറയുന്നു.',
             en='*ഒരാൾ* മാത്രം സത്യം, *രണ്ടുപേർ* കള്ളം!'),
        dict(id='k6', scene='solo', who=0, pose='chest', mood='sus', bubble='ഞാൻ കൊന്നിട്ടില്ല!', bubble_col='#1a1a1a',
             ml='കളരി പഠിക്കുന്ന സുധീർ പറഞ്ഞു, ഞാൻ കൊന്നിട്ടില്ല.', en='ശിഷ്യൻ *സുധീർ:* "*ഞാൻ* കൊന്നിട്ടില്ല"'),
        dict(id='k7', scene='solo', who=1, pose='shrug', mood='sus', bubble='കണ്ണൻ കൊന്നിട്ടില്ല!',
             ml='തിരുമ്മൽ ചികിത്സ ചെയ്യുന്ന ബിന്ദു പറഞ്ഞു, കണ്ണൻ കൊന്നിട്ടില്ല.', en='തിരുമ്മുകാരി *ബിന്ദു:* "*കണ്ണൻ* കൊന്നിട്ടില്ല"'),
        dict(id='k8', scene='solo', who=2, pose='point', mood='angry', bubble='സുധീർ ആണ് കൊന്നത്!', bubble_col='#e8283c',
             ml='കാവൽക്കാരൻ കണ്ണൻ പറഞ്ഞു, സുധീർ ആണ് കൊന്നത്.', en='കാവൽക്കാരൻ *കണ്ണൻ:* "*സുധീർ* ആണ് കൊന്നത്"'),
        dict(id='k9', scene='summary', rule_label=RULE, pre=0.5, ml='ഒരാൾ മാത്രം സത്യം. ഒരാൾ മാത്രം കൊലയാളി. ആരാണത്?', en='ഒരാൾ മാത്രം *സത്യം.* ആരാണ് *കൊലയാളി?*'),
        dict(id='k10', scene='summary', rule_label=RULE, typing=True, follow=True, type_dt=0.3,
             ml='ഉത്തരം കമന്റ് ചെയ്യൂ. കൂടുതൽ രഹസ്യങ്ങൾക്ക് ഫോളോ ചെയ്യൂ!',
             en='*ഉത്തരം* കമന്റ് ചെയ്യൂ! *ഫോളോ* ചെയ്യൂ!', post=1.5),
    ])


def check():
    names = [c['key'] for c in CASE['suspects']]
    stmts = {c['key']: c['stmt'] for c in CASE['suspects']}
    sol = wd.solve(names, stmts, CASE['n_true'])
    for k in names: print(k, wd.evaluate(names, stmts, k))
    assert len(sol) == 1, sol
    return sol[0]


if __name__ == '__main__':
    ans = check(); print('UNIQUE ANSWER', ans)
    k2n = {c['key']: c['name'] for c in CASE['suspects']}
    for c in CASE['suspects']: c['stmt'] = (c['stmt'][0], k2n[c['stmt'][1]])
    if 'check' in sys.argv: sys.exit()
    tl, a2 = wd.build(CASE, '/home/claude/pz/out', 'KP_Kalari_Mystery_Mini', stills='stills' in sys.argv)
    print('TOTAL', round(tl.end, 1), 'ANSWER', a2)
