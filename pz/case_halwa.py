"""Kozhikode SM Street halwa-shop whodunit (Kandupidi 6:30 PM Short, 13 Dec 2026). ALL on-screen text Malayalam.
1 TRUTH case: Moidu (halwa maker) "Sajna did it" / Sajna (cashier) "I didn't do it" / Anwar (delivery boy) "Moidu didn't do it".
Moidu and Sajna contradict each other, so exactly one of them is true -> Anwar must be lying -> ANSWER: Moidu.
Reuses every Malayalam patch from case_kathakali.py and adds flat() location 'halwa' (Mittai Theruvu at night)."""
import sys, math, random
sys.path.insert(0, '/home/claude/pz')
import case_kathakali as K          # imports mlpatch first + installs all Malayalam wd patches
import cairo
import wd
from wd import W, H, text, rrect, hexc, fill_stroke, OUT

HALWA = ['#d8262e', '#f2b21c', '#2f9e44', '#2a1a16', '#f07a1a', '#b8336a']

def slab(ctx, x, y, w, h, col):
    """glossy halwa slab on a steel tray"""
    rrect(ctx, x-6, y+h-8, w+12, 16, 5); fill_stroke(ctx, '#b9c0c8', 3)
    rrect(ctx, x, y, w, h, 8); fill_stroke(ctx, col, 3)
    ctx.set_source_rgba(1, 1, 1, 0.28); rrect(ctx, x+8, y+6, w*0.5, 8, 4); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(2)
    for j in range(1, 3): ctx.move_to(x + j*w/3, y+4); ctx.line_to(x + j*w/3, y+h-4); ctx.stroke()

def bulbs(ctx, x0, x1, y, t):
    ctx.move_to(x0, y); ctx.curve_to(x0 + (x1-x0)*0.3, y+40, x0 + (x1-x0)*0.7, y+40, x1, y)
    ctx.set_source_rgba(0.1, 0.1, 0.1, 1); ctx.set_line_width(2); ctx.stroke()
    n = 12
    for k in range(n+1):
        u = k/n; bx = x0 + (x1-x0)*u; by = y + 40*4*u*(1-u)*0.75 + 8
        col = [(1, 0.85, 0.2), (1, 0.3, 0.3), (0.3, 0.9, 0.5), (0.4, 0.7, 1)][k % 4]
        a = 0.55 + 0.45*math.sin(t*5 + k*1.3)
        ctx.arc(bx, by, 7, 0, 2*math.pi); ctx.set_source_rgba(*col, a); ctx.fill()

def uruli(ctx, x, y, t):
    """big brass uruli with a long wooden stirring paddle + steam"""
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(-130, -40); ctx.curve_to(-120, 50, 120, 50, 130, -40); ctx.close_path()
    g = cairo.LinearGradient(-130, 0, 130, 0); g.add_color_stop_rgba(0, *hexc('#7a5212')); g.add_color_stop_rgba(0.4, *hexc('#e0a83a')); g.add_color_stop_rgba(1, *hexc('#6a440e'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(0.05, 0.05, 0.08, 1); ctx.set_line_width(4); ctx.stroke()
    ctx.save(); ctx.scale(1, 0.22); ctx.arc(0, -40/0.22, 130, 0, 2*math.pi); ctx.restore(); fill_stroke(ctx, '#c9902c', 4)
    ctx.save(); ctx.scale(1, 0.18); ctx.arc(0, -40/0.18, 110, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(*hexc('#8a1a1e')); ctx.fill()
    ctx.move_to(40, -45); ctx.line_to(150, -260); ctx.set_source_rgba(*hexc('#6b4423')); ctx.set_line_width(14); ctx.stroke()
    for k in range(5):
        ph = (t*0.35 + k/5) % 1
        ctx.set_source_rgba(1, 1, 1, 0.22*(1-ph)); ctx.arc(-60 + k*30 + 15*math.sin(t + k), -60 - ph*200, 18 + ph*30, 0, 2*math.pi); ctx.fill()
    ctx.restore()

def halwa_bg(ctx, t, s):
    g = cairo.LinearGradient(0, 0, 0, 1250)
    g.add_color_stop_rgba(0, *hexc('#0a1030')); g.add_color_stop_rgba(0.7, *hexc('#24205a')); g.add_color_stop_rgba(1, *hexc('#3a2a5a'))
    ctx.set_source(g); ctx.paint()
    rnd = random.Random(11)
    for k in range(45):
        x, y = rnd.uniform(0, W), rnd.uniform(380, 700); a = 0.25 + 0.3*math.sin(t*3 + k)
        ctx.set_source_rgba(1, 1, 1, a); ctx.arc(x, y, rnd.uniform(1.2, 2.4), 0, 2*math.pi); ctx.fill()
    # back row of old two-storey street buildings
    for i, (bx, bw, bh, col) in enumerate(((0, 260, 420, '#3a2e48'), (250, 300, 470, '#45365a'), (540, 280, 430, '#3a3050'), (810, 270, 480, '#4a3a5e'))):
        ctx.rectangle(bx, 1000 - bh, bw, bh); fill_stroke(ctx, col, 3)
        for j in range(2):
            for q in range(2):
                wx, wy = bx + 50 + q*(bw-150), 1000 - bh + 50 + j*110
                rrect(ctx, wx, wy, 60, 70, 6); lit = (i + j + q) % 3 != 0
                ctx.set_source_rgba(1, 0.82, 0.45, 0.85) if lit else ctx.set_source_rgba(0.1, 0.1, 0.18, 1); ctx.fill()
    # street sign arch
    rrect(ctx, 200, 470, 680, 92, 14); fill_stroke(ctx, '#f2e6c8', 5)
    text(ctx, 'മിഠായിത്തെരുവ്', 540, 535, 56, '#8a1a1e')
    bulbs(ctx, 40, 1040, 610, t)
    # the halwa shop: awning, glass counter with slabs
    x0, x1, top, base = 150, 930, 720, 1250
    ctx.rectangle(x0, top, x1-x0, base-top); fill_stroke(ctx, '#f0e2c0', 5)
    for i in range(9):   # striped awning
        ctx.move_to(x0 - 30 + i*95, top); ctx.line_to(x0 - 30 + (i+1)*95, top); ctx.line_to(x0 - 30 + (i+1)*95 - 10, top + 70); ctx.line_to(x0 - 30 + i*95 - 10, top + 70); ctx.close_path()
        fill_stroke(ctx, '#c62828' if i % 2 == 0 else '#fff3e0', 3)
    rrect(ctx, x0 + 60, top - 110, x1 - x0 - 120, 96, 12); fill_stroke(ctx, '#1a4a2a', 5)
    text(ctx, 'ഹൽവ ബസാർ', (x0 + x1)/2, top - 42, 58, '#ffd23f')
    # shelves of halwa slabs behind the counter
    for r in range(2):
        ctx.rectangle(x0 + 30, top + 120 + r*110, 430, 10); ctx.set_source_rgba(*hexc('#7a5230')); ctx.fill()
        for k in range(4): slab(ctx, x0 + 45 + k*105, top + 70 + r*110, 90, 48, HALWA[(k + r*2) % 6])
    # glass counter
    rrect(ctx, x0 + 20, top + 330, 460, 200, 10); ctx.set_source_rgba(0.75, 0.9, 1, 0.25); ctx.fill_preserve(); ctx.set_source_rgba(0.05, 0.05, 0.08, 1); ctx.set_line_width(4); ctx.stroke()
    for k in range(3): slab(ctx, x0 + 50 + k*140, top + 400, 120, 60, HALWA[(k + 3) % 6])
    # back kitchen door (crime spot) with red glow
    a = 0.7 + 0.3*math.sin(t*6)
    dx = 690
    rrect(ctx, dx, top + 140, 200, base - top - 140, 6); fill_stroke(ctx, '#2a1a14', 5)
    ctx.set_source_rgba(1, 0.12, 0.1, 0.6*a); rrect(ctx, dx + 14, top + 155, 172, base - top - 155, 4); ctx.fill()
    rg = cairo.RadialGradient(dx + 100, 1150, 10, dx + 100, 1150, 320); rg.add_color_stop_rgba(0, 1, 0.1, 0.1, 0.4*a); rg.add_color_stop_rgba(1, 1, 0, 0, 0)
    ctx.set_source(rg); ctx.paint()
    rrect(ctx, dx - 5, top + 98, 210, 44, 8); fill_stroke(ctx, '#141826', 3)
    text(ctx, 'അടുക്കള', dx + 100, top + 130, 32, '#ffd23f')
    uruli(ctx, 560, 1230, t)
    ctx.rectangle(0, base, W, H); ctx.set_source_rgba(*hexc('#1a1410')); ctx.fill()
    # place sign
    rrect(ctx, 260, 1310, 560, 180, 16); fill_stroke(ctx, '#f2e6c8', 6)
    text(ctx, 'കോഴിക്കോട്', 540, 1392, 62, '#8a1a1e')
    rrect(ctx, 300, 1410, 480, 56, 10); ctx.set_source_rgba(*hexc('#8a1a1e')); ctx.fill()
    text(ctx, 'രാത്രി 11 മണി', 540, 1452, 36, '#ffffff')
    K.tape(ctx, 1640, -0.04, t)

_flat = wd.flat
def flat(ctx, t, s):
    if s.get('place') == 'halwa': return halwa_bg(ctx, t, s)
    return _flat(ctx, t, s)
wd.flat = flat

TL, LL = '1 സത്യം ✓', '2 കള്ളം ✕'
RULE = 'ഒരാൾ മാത്രം സത്യം പറയുന്നു'
CASE = dict(
    n_true=1,
    suspects=[
        dict(name='മൊയ്തു', robe='#e08a1e', stmt=('did', 'Sajna'), short='"സജ്ന ആണ് കൊന്നത്."', mood='sus', key='Moidu', cap='kufi', stache=True),
        dict(name='സജ്ന', robe='#2f8f8a', stmt=('not', 'Sajna'), short='"ഞാൻ കൊന്നിട്ടില്ല."', mood='sus', stache=False, cap='bun', key='Sajna'),
        dict(name='അൻവർ', robe='#2f5fb8', stmt=('not', 'Moidu'), short='"മൊയ്തു കൊന്നിട്ടില്ല."', mood='sus', key='Anwar', stache=False),
    ],
    beats=[
        dict(id='h1', scene='lineup', fail='99% തോൽക്കും', ml='ആരാണ് കൊലയാളി? തൊണ്ണൂറ്റൊമ്പത് ശതമാനം പേരും ഇത് തെറ്റിക്കും!',
             en='ആരാണ് *കൊലയാളി?* *99%* പേരും തെറ്റിക്കും!'),
        dict(id='h2', scene='place', place='halwa', ml='കോഴിക്കോട്ടെ മിഠായിത്തെരുവ്. രാത്രി പതിനൊന്ന് മണിക്ക്, ഹൽവക്കടയുടെ മുതലാളിയെ അടുക്കളയിൽ മരിച്ച നിലയിൽ കണ്ടെത്തി.',
             en='മിഠായിത്തെരുവ്, *ഹൽവക്കടയിൽ* മുതലാളി *മരിച്ച* നിലയിൽ!'),
        dict(id='h3', scene='police', talking=True, ml='പോലീസ് കടയിലെ മൂന്നു പേരെ ചോദ്യം ചെയ്തു.', en='പോലീസ് *മൂന്നു പേരെ* ചോദ്യം ചെയ്തു'),
        dict(id='h4', scene='rule', truth_label=TL, lies_label=LL, ml='പോലീസിന് ഒരു കാര്യം മാത്രം ഉറപ്പാണ്.', en='പോലീസിന് *ഒരു കാര്യം* മാത്രം ഉറപ്പാണ്'),
        dict(id='h5', scene='rule', truth_label=TL, lies_label=LL, truth=True, truth_dt=0.5, lies=True, lies_dt=1.6,
             ml='ഇവരിൽ ഒരാൾ മാത്രം സത്യം പറയുന്നു. ബാക്കി രണ്ടുപേരും കള്ളം പറയുന്നു.',
             en='*ഒരാൾ* മാത്രം സത്യം, *രണ്ടുപേർ* കള്ളം!'),
        dict(id='h6', scene='solo', who=0, pose='point', mood='angry', bubble='സജ്ന ആണ് കൊന്നത്!', bubble_col='#e8283c',
             ml='ഹൽവ ഉണ്ടാക്കുന്ന മൊയ്തു പറഞ്ഞു, സജ്ന ആണ് കൊന്നത്.', en='ഹൽവക്കാരൻ *മൊയ്തു:* "*സജ്ന* ആണ് കൊന്നത്"'),
        dict(id='h7', scene='solo', who=1, pose='chest', mood='sus', bubble='ഞാൻ കൊന്നിട്ടില്ല!', bubble_col='#1a1a1a',
             ml='കാഷ്യർ സജ്ന പറഞ്ഞു, ഞാൻ കൊന്നിട്ടില്ല.', en='കാഷ്യർ *സജ്ന:* "*ഞാൻ* കൊന്നിട്ടില്ല"'),
        dict(id='h8', scene='solo', who=2, pose='shrug', mood='sus', bubble='മൊയ്തു കൊന്നിട്ടില്ല!',
             ml='ഡെലിവറി പയ്യൻ അൻവർ പറഞ്ഞു, മൊയ്തു കൊന്നിട്ടില്ല.', en='ഡെലിവറി *അൻവർ:* "*മൊയ്തു* കൊന്നിട്ടില്ല"'),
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
    tl, a2 = wd.build(CASE, '/home/claude/pz/out', 'KP_Halwa_Shop_Mystery_Mini', stills='stills' in sys.argv)
    print('TOTAL', round(tl.end, 1), 'ANSWER', a2)
