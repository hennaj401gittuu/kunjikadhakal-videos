"""Kottayam rubber-estate whodunit (Kandupidi 10:30 AM Short, 9 Dec 2026). ALL on-screen text Malayalam.
1 TRUTH case: Kuriakose (rubber tapper) "Rajesh didn't do it" / Annamma (cook) "Kuriakose did it" /
Rajesh (lorry driver) "Annamma is lying".  ANSWER: Rajesh (only Rajesh's statement is true).
Reuses every Malayalam patch from case_kathakali.py and adds flat() location 'rubber' (rubber estate + smokehouse before dawn)."""
import sys, math, random
sys.path.insert(0, '/home/claude/pz')
import case_kathakali as K          # imports mlpatch first + installs all Malayalam wd patches
import cairo
import wd
from wd import W, H, text, rrect, hexc, fill_stroke, OUT

def rubber_tree(ctx, x, y, h, t, k=0):
    """slim grey rubber tree with a slanted tapping cut and a coconut-shell cup of white latex"""
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(-18, 0); ctx.curve_to(-20, -h*0.5, -10, -h*0.8, -12, -h); ctx.line_to(12, -h); ctx.curve_to(10, -h*0.8, 20, -h*0.5, 18, 0); ctx.close_path()
    g = cairo.LinearGradient(-18, 0, 18, 0); g.add_color_stop_rgba(0, *hexc('#4a4640')); g.add_color_stop_rgba(0.45, *hexc('#8a857a')); g.add_color_stop_rgba(1, *hexc('#3a3632'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(0.05, 0.05, 0.08, 1); ctx.set_line_width(3); ctx.stroke()
    # tapping cut (spiral groove) + latex line
    for j in range(3):
        ctx.move_to(-17, -150 - j*14); ctx.line_to(17, -175 - j*14)
        ctx.set_source_rgba(0.95, 0.93, 0.85, 0.9 if j == 0 else 0.35); ctx.set_line_width(4 if j == 0 else 2); ctx.stroke()
    ctx.move_to(-15, -150); ctx.line_to(-12, -110); ctx.set_source_rgba(0.98, 0.97, 0.92, 0.9); ctx.set_line_width(3); ctx.stroke()
    # spout + coconut-shell cup
    ctx.move_to(-14, -108); ctx.line_to(-30, -100); ctx.set_source_rgba(0.75, 0.75, 0.78, 1); ctx.set_line_width(3); ctx.stroke()
    ctx.arc(-32, -96, 16, 0, math.pi); fill_stroke(ctx, '#6a4426', 3)
    ctx.save(); ctx.scale(1, 0.35); ctx.arc(-32, -96/0.35, 15, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(0.97, 0.96, 0.9, 1); ctx.fill()
    # drip
    ph = (t*0.8 + k*0.37) % 1
    ctx.arc(-13, -108 + ph*10, 2.5, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 0.95, 1 - ph); ctx.fill()
    # canopy
    rnd = random.Random(30 + k)
    for j in range(9):
        bx, by = rnd.uniform(-110, 110), -h + rnd.uniform(-90, 40); r = rnd.uniform(50, 80)
        ctx.arc(bx + 3*math.sin(t + j), by, r, 0, 2*math.pi); ctx.set_source_rgba(*hexc(rnd.choice(['#123a24', '#18472b', '#0e3020']))); ctx.fill()
    ctx.restore()

def sheets(ctx, x0, y0, n, t):
    """rubber sheets hanging on a line"""
    ctx.move_to(x0 - 20, y0); ctx.line_to(x0 + n*95, y0 + 6); ctx.set_source_rgba(0.85, 0.85, 0.8, 1); ctx.set_line_width(3); ctx.stroke()
    for k in range(n):
        sx = x0 + k*95; sw = math.sin(t*1.2 + k)*4
        ctx.save(); ctx.translate(sx, y0 + k*0.7)
        ctx.move_to(0, 0); ctx.line_to(80, 0); ctx.line_to(80 + sw, 120); ctx.line_to(sw, 120); ctx.close_path()
        fill_stroke(ctx, '#e8d9a8' if k % 2 else '#d9c48a', 3)
        ctx.set_source_rgba(0.5, 0.35, 0.15, 0.25); ctx.set_line_width(2)
        for j in range(4): ctx.move_to(6, 20 + j*26); ctx.line_to(74 + sw, 20 + j*26); ctx.stroke()
        ctx.restore()

def rubber(ctx, t, s):
    g = cairo.LinearGradient(0, 0, 0, 1250)
    g.add_color_stop_rgba(0, *hexc('#0c1430')); g.add_color_stop_rgba(0.6, *hexc('#1e2a5a')); g.add_color_stop_rgba(1, *hexc('#3a3a6a'))
    ctx.set_source(g); ctx.paint()
    rnd = random.Random(7)
    for k in range(60):
        x, y = rnd.uniform(0, W), rnd.uniform(380, 820); a = 0.25 + 0.3*math.sin(t*3 + k)
        ctx.set_source_rgba(1, 1, 1, a); ctx.arc(x, y, rnd.uniform(1.2, 2.6), 0, 2*math.pi); ctx.fill()
    # moon behind the hill
    ctx.arc(820, 560, 70, 0, 2*math.pi); ctx.set_source_rgba(0.98, 0.95, 0.82, 0.95); ctx.fill()
    rg = cairo.RadialGradient(820, 560, 60, 820, 560, 260); rg.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.35); rg.add_color_stop_rgba(1, 1, 1, 1, 0)
    ctx.set_source(rg); ctx.paint()
    # distant hills
    for (yy, col, amp) in ((860, '#141c3a', 60), (930, '#101630', 45)):
        ctx.move_to(0, H)
        for x in range(0, W + 41, 40): ctx.line_to(x, yy - amp*math.sin(x/170 + yy))
        ctx.line_to(W, H); ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    # back row of rubber trees (silhouettes)
    for k in range(7):
        rubber_tree(ctx, 60 + k*160, 1100, 330, t, k)
        ctx.rectangle(0, 0, 0, 0)
    ctx.rectangle(0, 760, W, 400); ctx.set_source_rgba(0.04, 0.06, 0.14, 0.35); ctx.fill()
    # smokehouse (pukappura): laterite walls, tin roof, chimney smoke, red glowing door = crime spot
    x0, x1, top, base = 380, 1000, 1000, 1250
    ctx.rectangle(x0, top, x1-x0, base-top); fill_stroke(ctx, '#9a4a32', 5)
    ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(2)
    for j in range(1, 6): ctx.move_to(x0, top + j*42); ctx.line_to(x1, top + j*42); ctx.stroke()
    for j in range(6):
        for i in range(8): ctx.move_to(x0 + i*80 + (40 if j % 2 else 0), top + j*42); ctx.line_to(x0 + i*80 + (40 if j % 2 else 0), top + j*42 + 42); ctx.stroke()
    ctx.move_to(x0-40, top+5); ctx.line_to(x0+40, top-110); ctx.line_to(x1-40, top-110); ctx.line_to(x1+40, top+5); ctx.close_path(); fill_stroke(ctx, '#7a8694', 5)
    ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(3)
    for i in range(12): ctx.move_to(x0 - 30 + i*58, top + 2); ctx.line_to(x0 + 45 + i*50, top - 108); ctx.stroke()
    ctx.rectangle(900, top-200, 50, 100); fill_stroke(ctx, '#5a2e22', 4)
    for k in range(7):
        ph = (t*0.25 + k/7) % 1
        ctx.set_source_rgba(0.8, 0.8, 0.88, 0.35*(1-ph)); ctx.arc(925 - ph*180 + 20*math.sin(k + t), 780 - ph*300 + 0, 26 + ph*70, 0, 2*math.pi); ctx.fill()
    a = 0.7 + 0.3*math.sin(t*6)
    rrect(ctx, 610, top+40, 200, base-top-40, 6); fill_stroke(ctx, '#2a1a14', 5)
    ctx.set_source_rgba(1, 0.12, 0.1, 0.6*a); rrect(ctx, 624, top+55, 172, base-top-55, 4); ctx.fill()
    rg = cairo.RadialGradient(710, 1150, 10, 710, 1150, 320); rg.add_color_stop_rgba(0, 1, 0.1, 0.1, 0.4*a); rg.add_color_stop_rgba(1, 1, 0, 0, 0)
    ctx.set_source(rg); ctx.paint()
    rrect(ctx, 605, top-2, 210, 44, 8); fill_stroke(ctx, '#141826', 3)
    text(ctx, 'പുകപ്പുര', 710, top+31, 32, '#ffd23f')
    # name board
    rrect(ctx, 330, top-225, 520, 90, 12); fill_stroke(ctx, '#f2e6c8', 5)
    text(ctx, 'റബ്ബർ എസ്റ്റേറ്റ്', 590, top-163, 50, '#1a4a2a')
    # sheets on the line at left + front tree
    sheets(ctx, 70, 1030, 3, t)
    rubber_tree(ctx, 1010, 1270, 520, t, 9)
    ctx.rectangle(0, base, W, H); ctx.set_source_rgba(*hexc('#1a1410')); ctx.fill()
    # place sign
    rrect(ctx, 260, 1310, 560, 180, 16); fill_stroke(ctx, '#f2e6c8', 6)
    text(ctx, 'കോട്ടയം', 540, 1392, 62, '#1a4a2a')
    rrect(ctx, 300, 1410, 480, 56, 10); ctx.set_source_rgba(*hexc('#1a4a2a')); ctx.fill()
    text(ctx, 'പുലർച്ചെ 4 മണി', 540, 1452, 36, '#ffffff')
    K.tape(ctx, 1640, -0.04, t)

_flat = wd.flat
def flat(ctx, t, s):
    if s.get('place') == 'rubber': return rubber(ctx, t, s)
    return _flat(ctx, t, s)
wd.flat = flat

TL, LL = '1 സത്യം ✓', '2 കള്ളം ✕'
RULE = 'ഒരാൾ മാത്രം സത്യം പറയുന്നു'
CASE = dict(
    n_true=1,
    suspects=[
        dict(name='കുര്യാക്കോസ്', robe='#3d6b4a', stmt=('not', 'Rajesh'), short='"രാജേഷ് കൊന്നിട്ടില്ല."', mood='sus', key='Kuriakose', cap='bald'),
        dict(name='അന്നമ്മ', robe='#7a3fa8', stmt=('did', 'Kuriakose'), short='"കുര്യാക്കോസ് ആണ് കൊന്നത്."', mood='sus', stache=False, cap='bun', key='Annamma'),
        dict(name='രാജേഷ്', robe='#c2410c', stmt=('liar', 'Annamma'), short='"അന്നമ്മ കള്ളം പറയുന്നു."', mood='sus', key='Rajesh', stache=True),
    ],
    beats=[
        dict(id='h1', scene='lineup', fail='99% തോൽക്കും', ml='ആരാണ് കൊലയാളി? തൊണ്ണൂറ്റൊമ്പത് ശതമാനം പേരും ഇത് തെറ്റിക്കും!',
             en='ആരാണ് *കൊലയാളി?* *99%* പേരും തെറ്റിക്കും!'),
        dict(id='h2', scene='place', place='rubber', ml='കോട്ടയത്തെ ഒരു റബ്ബർ എസ്റ്റേറ്റ്. പുലർച്ചെ നാല് മണിക്ക്, മുതലാളിയെ പുകപ്പുരയിൽ മരിച്ച നിലയിൽ കണ്ടെത്തി.',
             en='റബ്ബർ എസ്റ്റേറ്റ്, *പുകപ്പുരയിൽ* മുതലാളി *മരിച്ച* നിലയിൽ!'),
        dict(id='h3', scene='police', talking=True, ml='പോലീസ് മൂന്നു പേരെ ചോദ്യം ചെയ്തു.', en='പോലീസ് *മൂന്നു പേരെ* ചോദ്യം ചെയ്തു'),
        dict(id='h4', scene='rule', truth_label=TL, lies_label=LL, ml='പോലീസിന് ഒരു കാര്യം മാത്രം ഉറപ്പാണ്.', en='പോലീസിന് *ഒരു കാര്യം* മാത്രം ഉറപ്പാണ്'),
        dict(id='h5', scene='rule', truth_label=TL, lies_label=LL, truth=True, truth_dt=0.5, lies=True, lies_dt=1.6,
             ml='ഇവരിൽ ഒരാൾ മാത്രം സത്യം പറയുന്നു. ബാക്കി രണ്ടുപേരും കള്ളം പറയുന്നു.',
             en='*ഒരാൾ* മാത്രം സത്യം, *രണ്ടുപേർ* കള്ളം!'),
        dict(id='h6', scene='solo', who=0, pose='chest', mood='sus', bubble='രാജേഷ് കൊന്നിട്ടില്ല!', bubble_col='#1a1a1a',
             ml='റബ്ബർ വെട്ടുകാരൻ കുര്യാക്കോസ് പറഞ്ഞു, രാജേഷ് കൊന്നിട്ടില്ല.', en='വെട്ടുകാരൻ *കുര്യാക്കോസ്:* "*രാജേഷ്* കൊന്നിട്ടില്ല"'),
        dict(id='h7', scene='solo', who=1, pose='point', mood='angry', bubble='കുര്യാക്കോസ് ആണ് കൊന്നത്!', bubble_col='#e8283c',
             ml='പാചകക്കാരി അന്നമ്മ പറഞ്ഞു, കുര്യാക്കോസ് ആണ് കൊന്നത്.', en='പാചകക്കാരി *അന്നമ്മ:* "*കുര്യാക്കോസ്* ആണ് കൊന്നത്"'),
        dict(id='h8', scene='solo', who=2, pose='shrug', mood='sus', bubble='അന്നമ്മ കള്ളം പറയുന്നു!',
             ml='ലോറി ഡ്രൈവർ രാജേഷ് പറഞ്ഞു, അന്നമ്മ കള്ളം പറയുകയാണ്.', en='ഡ്രൈവർ *രാജേഷ്:* "*അന്നമ്മ* കള്ളം പറയുന്നു"'),
        dict(id='h9', scene='summary', rule_label=RULE, pre=0.5, ml='ഒരാൾ മാത്രം സത്യം. ഒരാൾ മാത്രം കൊലയാളി. ആരാണത്?', en='ഒരാൾ മാത്രം *സത്യം.* ആരാണ് *കൊലയാളി?*'),
        dict(id='h10', scene='summary', rule_label=RULE, typing=True, follow=True, type_dt=0.3,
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
    tl, a2 = wd.build(CASE, '/home/claude/pz/out', 'KP_Rubber_Estate_Mystery_Mini', stills='stills' in sys.argv)
    print('TOTAL', round(tl.end, 1), 'ANSWER', a2)
