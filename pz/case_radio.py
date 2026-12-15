"""Thiruvananthapuram FM radio station whodunit (Kandupidi 10:30 AM Short, 15 Dec 2026). ALL on-screen text Malayalam.
1 LIE case: Rejith (sound engineer) "Sandhya did it" / Sandhya (news reader) "Rejith didn't do it" / Pappachan (watchman) "Sandhya is telling the truth".
Sandhya and Pappachan stand or fall together, only ONE lies -> Rejith is the liar -> not Sandhya, not Rejith -> ANSWER: Pappachan.
Reuses every Malayalam patch from case_kathakali.py and adds flat() location 'radio' (FM station + tower at night)."""
import sys, math, random
sys.path.insert(0, '/home/claude/pz')
import case_kathakali as K
import cairo
import wd
from wd import W, H, text, rrect, hexc, fill_stroke
from case_kalari import palm


def radio(ctx, t, s):
    g = cairo.LinearGradient(0, 0, 0, 1250)
    g.add_color_stop_rgba(0, *hexc('#070d24')); g.add_color_stop_rgba(0.6, *hexc('#1a2458')); g.add_color_stop_rgba(1, *hexc('#4a2f6a'))
    ctx.set_source(g); ctx.paint()
    rnd = random.Random(9)
    for k in range(70):
        x, y = rnd.uniform(0, W), rnd.uniform(380, 860); a = 0.3 + 0.3*math.sin(t*3 + k)
        ctx.set_source_rgba(1, 1, 1, a); ctx.arc(x, y, rnd.uniform(1.2, 2.8), 0, 2*math.pi); ctx.fill()
    ctx.arc(200, 560, 60, 0, 2*math.pi); ctx.set_source_rgba(0.98, 0.95, 0.82, 0.95); ctx.fill()
    for dx, dy, r in ((-18, -10, 12), (16, 14, 9), (8, -24, 7)):
        ctx.arc(200 + dx, 560 + dy, r, 0, 2*math.pi); ctx.set_source_rgba(0.8, 0.76, 0.62, 0.6); ctx.fill()
    # far city
    rnd = random.Random(4); x = -20
    while x < W:
        w, h = rnd.uniform(60, 120), rnd.uniform(90, 260)
        ctx.rectangle(x, 1180 - h, w, h + 80); ctx.set_source_rgba(*hexc('#121a3c')); ctx.fill()
        for yy in range(int(1180 - h) + 16, 1170, 30):
            for xx in range(int(x) + 12, int(x + w) - 14, 24):
                if rnd.random() < 0.4: ctx.rectangle(xx, yy, 10, 14); ctx.set_source_rgba(1, 0.82, 0.45, 0.55); ctx.fill()
        x += w + 6
    for k, (px, ph) in enumerate(((50, 380), (1050, 420))): palm(ctx, px, 1230, ph, t, k)
    # transmission tower: red/white lattice with signal rings
    tx, ty0, ty1 = 820, 1010, 480
    hw = lambda yy: 8 + 62*(yy - ty1)/(ty0 - ty1)
    for k in range(3):
        u = (t*0.6 + k/3) % 1
        for sg in (-1, 1):
            a0 = 0 if sg > 0 else math.pi
            ctx.new_path(); ctx.arc(tx, ty1 - 10, 40 + 150*u, a0 - 0.6, a0 + 0.6); ctx.set_source_rgba(1, 0.85, 0.35, 0.9*(1 - u)); ctx.set_line_width(8); ctx.stroke()
    n = 9; ys = [ty1 + (ty0 - ty1)*i/n for i in range(n + 1)]
    for i in range(n):
        col = '#e0424a' if i % 2 == 0 else '#f2ece0'; a, b = ys[i], ys[i + 1]
        for dk, lw in ((True, 13), (False, 7)):
            ctx.set_source_rgba(*(hexc('#0c0f20') if dk else hexc(col))); ctx.set_line_width(lw)
            ctx.move_to(tx - hw(a), a); ctx.line_to(tx - hw(b), b); ctx.stroke(); ctx.move_to(tx + hw(a), a); ctx.line_to(tx + hw(b), b); ctx.stroke()
            ctx.set_line_width(lw*0.6)
            ctx.move_to(tx - hw(a), a); ctx.line_to(tx + hw(b), b); ctx.stroke(); ctx.move_to(tx + hw(a), a); ctx.line_to(tx - hw(b), b); ctx.stroke()
            ctx.move_to(tx - hw(b), b); ctx.line_to(tx + hw(b), b); ctx.stroke()
    bl = 0.5 + 0.5*math.sin(t*6)
    rg = cairo.RadialGradient(tx, ty1 - 10, 2, tx, ty1 - 10, 90); rg.add_color_stop_rgba(0, 1, 0.2, 0.2, 0.9*bl); rg.add_color_stop_rgba(1, 1, 0, 0, 0)
    ctx.set_source(rg); ctx.arc(tx, ty1 - 10, 90, 0, 2*math.pi); ctx.fill()
    ctx.arc(tx, ty1 - 10, 13, 0, 2*math.pi); ctx.set_source_rgba(1, 0.3, 0.3, 1); ctx.fill()
    # station building
    x0, x1, top, base = 130, 950, 1000, 1250
    g = cairo.LinearGradient(0, top, 0, base); g.add_color_stop_rgba(0, *hexc('#e6d2b0')); g.add_color_stop_rgba(1, *hexc('#a88a6c'))
    ctx.rectangle(x0, top, x1 - x0, base - top); ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(*hexc('#141018')); ctx.set_line_width(5); ctx.stroke()
    rrect(ctx, x0 - 30, top - 30, x1 - x0 + 60, 36, 6); fill_stroke(ctx, '#7a3a2a', 4)
    # roof name board with lit letters
    for px in (330, 590): ctx.rectangle(px, top - 60, 12, 40); ctx.set_source_rgba(*hexc('#20243a')); ctx.fill()
    rrect(ctx, 250, top - 160, 420, 106, 14); fill_stroke(ctx, '#151c3e', 6)
    ctx.set_source_rgba(1, 0.8, 0.3, 0.8); ctx.set_line_width(3); rrect(ctx, 260, top - 150, 400, 86, 10); ctx.stroke()
    text(ctx, 'റേഡിയോ നിലയം', 460, top - 93, 48, '#ffd23f')
    # studio window: red crime glow, mic, mixing desk, headphone
    a = 0.7 + 0.3*math.sin(t*6); sx, sy, sw, sh = 190, top + 40, 380, 160
    rrect(ctx, sx, sy, sw, sh, 8); fill_stroke(ctx, '#2a1420', 6)
    ctx.save(); rrect(ctx, sx + 8, sy + 8, sw - 16, sh - 16, 5); ctx.clip()
    for i in range(8):
        for j in range(4):
            ctx.rectangle(sx + 10 + i*46, sy + 10 + j*40, 40, 34); ctx.set_source_rgba(*hexc('#4a2838' if (i + j) % 2 else '#5a3244')); ctx.fill()
    rg = cairo.RadialGradient(sx + sw/2, sy + sh, 10, sx + sw/2, sy + sh, 240); rg.add_color_stop_rgba(0, 1, 0.15, 0.12, 0.65*a); rg.add_color_stop_rgba(1, 1, 0, 0, 0.1)
    ctx.set_source(rg); ctx.paint()
    ctx.rectangle(sx, sy + sh - 38, sw, 40); ctx.set_source_rgba(*hexc('#1c1a28')); ctx.fill()
    for i in range(14):
        ctx.arc(sx + 30 + i*25, sy + sh - 22, 5, 0, 2*math.pi); ctx.set_source_rgba(*hexc(('#3be07a', '#ffd23f', '#ff5a5a')[int(i + t*4) % 3])); ctx.fill()
    ctx.set_source_rgba(*hexc('#0c0c14')); ctx.set_line_width(9); ctx.move_to(sx + 110, sy + sh - 36); ctx.line_to(sx + 150, sy + 80); ctx.line_to(sx + 205, sy + 62); ctx.stroke()
    ctx.save(); ctx.translate(sx + 222, sy + 66); ctx.rotate(0.5); rrect(ctx, -20, -30, 40, 62, 20); fill_stroke(ctx, '#c9ced8', 4)
    ctx.set_source_rgba(0, 0, 0, 0.35); ctx.set_line_width(2)
    for j in range(5): ctx.move_to(-18, -18 + j*10); ctx.line_to(18, -18 + j*10); ctx.stroke()
    ctx.restore()
    ctx.restore()
    # on-air light above studio window
    rrect(ctx, sx + 95, sy - 30, 190, 46, 8); fill_stroke(ctx, '#ff2f36' if bl > 0.35 else '#8a1418', 4)
    text(ctx, 'തത്സമയം', sx + 190, sy + 5, 32, '#ffffff')
    # door + small window
    rrect(ctx, 640, top + 60, 110, 190, 6); fill_stroke(ctx, '#4a2a1a', 5)
    ctx.arc(732, top + 160, 6, 0, 2*math.pi); ctx.set_source_rgba(1, 0.8, 0.3, 1); ctx.fill()
    rrect(ctx, 800, top + 70, 110, 90, 6); fill_stroke(ctx, '#ffd98a', 5)
    ctx.set_source_rgba(*hexc('#4a2a1a')); ctx.rectangle(852, top + 70, 6, 90); ctx.fill()
    ctx.rectangle(0, base, W, H); ctx.set_source_rgba(*hexc('#15131c')); ctx.fill()
    rg = cairo.RadialGradient(380, 1265, 10, 380, 1265, 330); rg.add_color_stop_rgba(0, 1, 0.1, 0.1, 0.35*a); rg.add_color_stop_rgba(1, 1, 0, 0, 0)
    ctx.set_source(rg); ctx.paint()
    rrect(ctx, 230, 1310, 620, 180, 16); fill_stroke(ctx, '#f2e6c8', 6)
    text(ctx, 'തിരുവനന്തപുരം', 540, 1375, 56, '#8a1a1e')
    rrect(ctx, 300, 1410, 480, 56, 10); ctx.set_source_rgba(*hexc('#8a1a1e')); ctx.fill()
    text(ctx, 'അർദ്ധരാത്രി 12 മണി', 540, 1452, 36, '#ffffff')
    K.tape(ctx, 1640, -0.04, t)


_flat = wd.flat
def flat(ctx, t, s):
    if s.get('place') == 'radio': return radio(ctx, t, s)
    return _flat(ctx, t, s)
wd.flat = flat

TL, LL = '2 സത്യം ✓', '1 കള്ളം ✕'
RULE = 'ഒരാൾ മാത്രം കള്ളം പറയുന്നു'
CASE = dict(
    n_true=2,
    suspects=[
        dict(name='രജിത്ത്', robe='#2a8a8a', stmt=('did', 'Sandhya'), short='"സന്ധ്യ ആണ് കൊന്നത്."', mood='sus', key='Rejith', stache=True),
        dict(name='സന്ധ്യ', robe='#c2367a', stmt=('not', 'Rejith'), short='"രജിത്ത് കൊന്നിട്ടില്ല."', mood='sus', stache=False, cap='bun', key='Sandhya'),
        dict(name='പാപ്പച്ചൻ', robe='#8a6a2a', stmt=('honest', 'Sandhya'), short='"സന്ധ്യ പറഞ്ഞത് സത്യമാണ്."', mood='sus', key='Pappachan', stache=True, cap='bald'),
    ],
    beats=[
        dict(id='r1', scene='lineup', fail='99% തോൽക്കും', ml='ആരാണ് കൊലയാളി? തൊണ്ണൂറ്റൊമ്പത് ശതമാനം പേരും ഇത് തെറ്റിക്കും!',
             en='ആരാണ് *കൊലയാളി?* *99%* പേരും തെറ്റിക്കും!'),
        dict(id='r2', scene='place', place='radio', ml='തിരുവനന്തപുരത്തെ ഒരു റേഡിയോ നിലയം. അർദ്ധരാത്രി, പരിപാടി അവതരിപ്പിച്ചിരുന്ന അവതാരകനെ സ്റ്റുഡിയോയിൽ മരിച്ച നിലയിൽ കണ്ടെത്തി.',
             en='റേഡിയോ *സ്റ്റുഡിയോയിൽ* അവതാരകൻ *മരിച്ച* നിലയിൽ!'),
        dict(id='r3', scene='police', talking=True, ml='പോലീസ് അവിടെയുണ്ടായിരുന്ന മൂന്നു പേരെ ചോദ്യം ചെയ്തു.', en='പോലീസ് *മൂന്നു പേരെ* ചോദ്യം ചെയ്തു'),
        dict(id='r4', scene='rule', truth_label=TL, lies_label=LL, ml='പോലീസിന് ഒരു കാര്യം മാത്രം ഉറപ്പാണ്.', en='പോലീസിന് *ഒരു കാര്യം* മാത്രം ഉറപ്പാണ്'),
        dict(id='r5', scene='rule', truth_label=TL, lies_label=LL, truth=True, truth_dt=0.5, lies=True, lies_dt=1.9,
             ml='ഇവരിൽ രണ്ടുപേർ സത്യം പറയുന്നു. ഒരാൾ മാത്രം കള്ളം പറയുന്നു.', en='*രണ്ടുപേർ* സത്യം, *ഒരാൾ* മാത്രം *കള്ളം!*'),
        dict(id='r6', scene='solo', who=0, pose='point', mood='angry', bubble='സന്ധ്യ ആണ് കൊന്നത്!', bubble_col='#e8283c',
             ml='ശബ്ദ എൻജിനീയർ രജിത്ത് പറഞ്ഞു, സന്ധ്യ ആണ് കൊന്നത്.', en='ശബ്ദ എൻജിനീയർ *രജിത്ത്:* "*സന്ധ്യ* ആണ് കൊന്നത്"'),
        dict(id='r7', scene='solo', who=1, pose='shrug', mood='sus', bubble='രജിത്ത് കൊന്നിട്ടില്ല!', bubble_col='#1a1a1a',
             ml='വാർത്ത വായിക്കുന്ന സന്ധ്യ പറഞ്ഞു, രജിത്ത് കൊന്നിട്ടില്ല.', en='വാർത്താ അവതാരക *സന്ധ്യ:* "*രജിത്ത്* കൊന്നിട്ടില്ല"'),
        dict(id='r8', scene='solo', who=2, pose='chest', mood='sus', bubble='സന്ധ്യ പറഞ്ഞത് സത്യമാണ്!',
             ml='കാവൽക്കാരൻ പാപ്പച്ചൻ പറഞ്ഞു, സന്ധ്യ പറഞ്ഞത് സത്യമാണ്.', en='കാവൽക്കാരൻ *പാപ്പച്ചൻ:* "സന്ധ്യ പറഞ്ഞത് *സത്യമാണ്*"'),
        dict(id='r9', scene='summary', rule_label=RULE, pre=0.5, ml='ഒരാൾ മാത്രം കള്ളം. ഒരാൾ മാത്രം കൊലയാളി. ആരാണത്?', en='ഒരാൾ മാത്രം *കള്ളം.* ആരാണ് *കൊലയാളി?*'),
        dict(id='r10', scene='summary', rule_label=RULE, typing=True, follow=True, type_dt=0.3,
             ml='ഉത്തരം കമന്റ് ചെയ്യൂ. കൂടുതൽ രഹസ്യങ്ങൾക്ക് ഫോളോ ചെയ്യൂ!', en='*ഉത്തരം* കമന്റ് ചെയ്യൂ! *ഫോളോ* ചെയ്യൂ!', post=1.5),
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
    tl, a2 = wd.build(CASE, '/home/claude/pz/out', 'KP_Radio_Station_Mystery_Mini', stills='stills' in sys.argv)
    print('TOTAL', round(tl.end, 1), 'ANSWER', a2)
