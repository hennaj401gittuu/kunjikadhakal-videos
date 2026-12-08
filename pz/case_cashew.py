"""Kollam cashew-factory whodunit (Kandupidi 1:30 PM Short, 8 Dec 2026). ALL on-screen text Malayalam.
1 LIE case: Thankappan (watchman) "Jayesh didn't do it" / Saleena (cashew peeler) "Thankappan is lying" /
Jayesh (accountant) "Saleena did it".  ANSWER: Saleena (Thankappan + Jayesh true, Saleena lies).
Reuses every Malayalam patch from case_kathakali.py and adds flat() location 'cashew' (Kollam cashew factory at dawn)."""
import sys, math, random
sys.path.insert(0, '/home/claude/pz')
import case_kathakali as K          # imports mlpatch first + installs all Malayalam wd patches
import mltext, cairo
import wd
from wd import W, H, text, rrect, hexc, fill_stroke, OUT

def sack(ctx, x, y, s, col='#c9a46a'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, 0); ctx.curve_to(-75, -60, -55, -120, -40, -135); ctx.line_to(40, -135); ctx.curve_to(55, -120, 75, -60, 60, 0)
    ctx.close_path(); fill_stroke(ctx, col, 4)
    ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(2)
    for j in range(5): ctx.move_to(-55, -20-j*22); ctx.line_to(55, -20-j*22); ctx.stroke()
    ctx.move_to(-40, -135); ctx.curve_to(-20, -150, 20, -150, 40, -135); ctx.set_source_rgba(*hexc('#8a6a3a')); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()

def cashew_tree(ctx, x, y, t):
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(-20, 0); ctx.curve_to(-30, -120, 10, -200, -10, -300); ctx.line_to(20, -300); ctx.curve_to(40, -200, 10, -120, 25, 0); ctx.close_path()
    fill_stroke(ctx, '#3a2414', 4)
    rnd = random.Random(9)
    for k in range(16):
        bx, by = rnd.uniform(-190, 190), rnd.uniform(-470, -260); r = rnd.uniform(70, 110)
        ctx.arc(bx, by, r, 0, 2*math.pi); ctx.set_source_rgba(*hexc(rnd.choice(['#1f4a2a', '#245a30', '#1a3f24']))); ctx.fill()
    for k in range(9):
        fx, fy = rnd.uniform(-160, 160), rnd.uniform(-380, -250) + 4*math.sin(t*2 + k)
        ctx.save(); ctx.translate(fx, fy)
        ctx.move_to(-16, 0); ctx.curve_to(-20, 30, -12, 46, 0, 48); ctx.curve_to(12, 46, 20, 30, 16, 0); ctx.close_path()
        fill_stroke(ctx, rnd.choice(['#e8402a', '#f2b51c', '#ea6a1e']), 3)
        ctx.move_to(-10, 48); ctx.curve_to(-18, 70, 6, 82, 12, 64); ctx.curve_to(16, 54, 6, 48, -10, 48); fill_stroke(ctx, '#8a8f5a', 3)
        ctx.restore()
    ctx.restore()

def cashew(ctx, t, s):
    g = cairo.LinearGradient(0, 0, 0, 1250)
    g.add_color_stop_rgba(0, *hexc('#1c1840')); g.add_color_stop_rgba(0.55, *hexc('#7a3a6a')); g.add_color_stop_rgba(1, *hexc('#f08a4a'))
    ctx.set_source(g); ctx.paint()
    rnd = random.Random(4)
    for k in range(45):
        x, y = rnd.uniform(0, W), rnd.uniform(380, 700); a = 0.25 + 0.25*math.sin(t*3 + k)
        ctx.set_source_rgba(1, 1, 1, a); ctx.arc(x, y, rnd.uniform(1.2, 2.6), 0, 2*math.pi); ctx.fill()
    rg = cairo.RadialGradient(780, 1180, 20, 780, 1180, 420); rg.add_color_stop_rgba(0, 1, 0.8, 0.5, 0.65); rg.add_color_stop_rgba(1, 1, 0.6, 0.3, 0)
    ctx.set_source(rg); ctx.paint()
    # chimney with smoke (cashew roasting)
    ctx.move_to(880, 1250); ctx.line_to(900, 760); ctx.line_to(960, 760); ctx.line_to(980, 1250); ctx.close_path(); fill_stroke(ctx, '#5a2e22', 5)
    for j in range(5):
        ctx.rectangle(902, 800 + j*90, 58, 8); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    for k in range(7):
        ph = (t*0.25 + k/7) % 1
        ctx.set_source_rgba(0.85, 0.82, 0.9, 0.35*(1-ph)); ctx.arc(930 - ph*200 + 20*math.sin(k + t), 730 - ph*330, 30 + ph*70, 0, 2*math.pi); ctx.fill()
    # long factory shed with tiled roof
    x0, x1, top, base = 120, 1000, 980, 1250
    ctx.rectangle(x0, top, x1-x0, base-top); fill_stroke(ctx, '#d8c49a', 5)
    ctx.move_to(x0-50, top+10); ctx.line_to(x0+60, top-120); ctx.line_to(x1-60, top-120); ctx.line_to(x1+50, top+10); ctx.close_path(); fill_stroke(ctx, '#a8442a', 5)
    ctx.set_source_rgba(0, 0, 0, 0.22); ctx.set_line_width(3)
    for j in range(1, 6): ctx.move_to(x0-50+j*18, top+10-j*22); ctx.line_to(x1+50-j*18, top+10-j*22); ctx.stroke()
    for k in range(6):
        wx = x0 + 40 + k*80
        rrect(ctx, wx, top+50, 50, 60, 4); ctx.set_source_rgba(*hexc('#ffd27a', 0.8 + 0.15*math.sin(t*2 + k))); ctx.fill()
        ctx.set_source_rgba(0.2, 0.12, 0.08, 0.9); ctx.set_line_width(3); ctx.move_to(wx+25, top+50); ctx.line_to(wx+25, top+110); ctx.stroke()
    # godown door: dark with a red alarm glow (crime spot)
    a = 0.7 + 0.3*math.sin(t*6)
    rrect(ctx, 650, top+40, 230, base-top-40, 6); fill_stroke(ctx, '#2a1a14', 5)
    ctx.set_source_rgba(1, 0.12, 0.1, 0.6*a); rrect(ctx, 665, top+55, 200, base-top-55, 4); ctx.fill()
    rg = cairo.RadialGradient(765, 1150, 10, 765, 1150, 320); rg.add_color_stop_rgba(0, 1, 0.1, 0.1, 0.4*a); rg.add_color_stop_rgba(1, 1, 0, 0, 0)
    ctx.set_source(rg); ctx.paint()
    ctx.set_source_rgba(0, 0, 0, 0.35); ctx.set_line_width(3)
    for j in range(8): ctx.move_to(665, top+60+j*28); ctx.line_to(865, top+60+j*28); ctx.stroke()
    rrect(ctx, 660, top-5, 210, 44, 8); fill_stroke(ctx, '#141826', 3)
    text(ctx, 'ഗോഡൗൺ', 765, top+28, 32, '#ffd23f')
    # name board over the shed
    rrect(ctx, 300, top-215, 560, 92, 12); fill_stroke(ctx, '#f2e6c8', 5)
    text(ctx, 'കശുവണ്ടി ഫാക്ടറി', 580, top-152, 50, '#7a1a1a')
    # cashew tree + sacks in front
    cashew_tree(ctx, 70, 1270, t)
    ctx.rectangle(0, base, W, H); ctx.set_source_rgba(*hexc('#2a1c14')); ctx.fill()
    for (sx, sy, sc) in ((300, 1262, 0.9), (420, 1268, 0.95), (360, 1215, 0.85), (560, 1262, 0.8)):
        sack(ctx, sx, sy, sc)
    # place sign
    rrect(ctx, 260, 1310, 560, 180, 16); fill_stroke(ctx, '#f2e6c8', 6)
    text(ctx, 'കൊല്ലം', 540, 1392, 62, '#7a1a1a')
    rrect(ctx, 300, 1410, 480, 56, 10); ctx.set_source_rgba(*hexc('#7a1a1a')); ctx.fill()
    text(ctx, 'പുലർച്ചെ 5 മണി', 540, 1452, 36, '#ffffff')
    K.tape(ctx, 1640, -0.04, t)

_flat = wd.flat
def flat(ctx, t, s):
    if s.get('place') == 'cashew': return cashew(ctx, t, s)
    return _flat(ctx, t, s)
wd.flat = flat

TL, LL = '2 സത്യം ✓', '1 കള്ളം ✕'
RULE = 'ഒരാൾ മാത്രം കള്ളം പറയുന്നു'
CASE = dict(
    n_true=2,
    suspects=[
        dict(name='തങ്കപ്പൻ', robe='#3d6b4a', stmt=('not', 'Jayesh'), short='"ജയേഷ് കൊന്നിട്ടില്ല."', mood='sus', key='Thankappan', cap='bald'),
        dict(name='സലീന', robe='#c2410c', stmt=('liar', 'Thankappan'), short='"തങ്കപ്പൻ കള്ളം പറയുന്നു."', mood='sus', stache=False, cap='bun', key='Saleena'),
        dict(name='ജയേഷ്', robe='#2f5fb8', stmt=('did', 'Saleena'), short='"സലീന ആണ് കൊന്നത്."', mood='sus', key='Jayesh', stache=True),
    ],
    beats=[
        dict(id='h1', scene='lineup', fail='99% തോൽക്കും', ml='ആരാണ് കൊലയാളി? തൊണ്ണൂറ്റൊമ്പത് ശതമാനം പേരും ഇത് തെറ്റിക്കും!',
             en='ആരാണ് *കൊലയാളി?* *99%* പേരും തെറ്റിക്കും!'),
        dict(id='h2', scene='place', place='cashew', ml='കൊല്ലത്തെ ഒരു കശുവണ്ടി ഫാക്ടറി. പുലർച്ചെ, മുതലാളിയെ ഗോഡൗണിൽ മരിച്ച നിലയിൽ കണ്ടെത്തി.',
             en='കശുവണ്ടി ഫാക്ടറി, *ഗോഡൗണിൽ* മുതലാളി *മരിച്ച* നിലയിൽ!'),
        dict(id='h3', scene='police', talking=True, ml='പോലീസ് മൂന്നു പേരെ ചോദ്യം ചെയ്തു.', en='പോലീസ് *മൂന്നു പേരെ* ചോദ്യം ചെയ്തു'),
        dict(id='h4', scene='rule', truth_label=TL, lies_label=LL, ml='പോലീസിന് ഒരു കാര്യം മാത്രം ഉറപ്പാണ്.', en='പോലീസിന് *ഒരു കാര്യം* മാത്രം ഉറപ്പാണ്'),
        dict(id='h5', scene='rule', truth_label=TL, lies_label=LL, truth=True, truth_dt=0.5, lies=True, lies_dt=1.6,
             ml='ഇവരിൽ രണ്ടുപേർ സത്യം പറയുന്നു. ഒരാൾ മാത്രം കള്ളം പറയുന്നു.',
             en='*രണ്ടുപേർ* സത്യം, *ഒരാൾ* മാത്രം *കള്ളം!*'),
        dict(id='h6', scene='solo', who=0, pose='chest', mood='sus', bubble='ജയേഷ് കൊന്നിട്ടില്ല!', bubble_col='#1a1a1a',
             ml='കാവൽക്കാരൻ തങ്കപ്പൻ പറഞ്ഞു, ജയേഷ് കൊന്നിട്ടില്ല.', en='കാവൽക്കാരൻ *തങ്കപ്പൻ:* "*ജയേഷ്* കൊന്നിട്ടില്ല"'),
        dict(id='h7', scene='solo', who=1, pose='shrug', mood='angry', bubble='തങ്കപ്പൻ കള്ളം പറയുന്നു!', bubble_col='#e8283c',
             ml='അണ്ടി തല്ലുന്ന സലീന പറഞ്ഞു, തങ്കപ്പൻ കള്ളം പറയുകയാണ്.', en='തൊഴിലാളി *സലീന:* "*തങ്കപ്പൻ* കള്ളം പറയുന്നു"'),
        dict(id='h8', scene='solo', who=2, pose='point', mood='sus', bubble='സലീന ആണ് കൊന്നത്!',
             ml='കണക്കപ്പിള്ള ജയേഷ് പറഞ്ഞു, സലീന ആണ് കൊന്നത്.', en='കണക്കപ്പിള്ള *ജയേഷ്:* "*സലീന* ആണ് കൊന്നത്"'),
        dict(id='h9', scene='summary', rule_label=RULE, pre=0.5, ml='ഒരാൾ മാത്രം കള്ളം. ഒരാൾ മാത്രം കൊലയാളി. ആരാണത്?', en='ഒരാൾ മാത്രം *കള്ളം.* ആരാണ് *കൊലയാളി?*'),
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
    tl, a2 = wd.build(CASE, '/home/claude/pz/out', 'KP_Cashew_Factory_Mystery_Mini', stills='stills' in sys.argv)
    print('TOTAL', round(tl.end, 1), 'ANSWER', a2)
