"""Nilambur teak-depot whodunit (Kandupidi 6:30 PM Short, 2 Jan 2027). ALL on-screen text Malayalam.
1 TRUTH case: Sainudheen (sawmill worker) "Shobha is lying" / Shobha (canteen cook) "Dileep did it" / Dileep (lorry loader) "Sainudheen didn't do it".
Killer Sainudheen -> Shobha false, Dileep false, Sainudheen true -> 1 truth (ok); killer Shobha -> Dileep true + Sainudheen true (x);
killer Dileep -> Shobha true + Dileep true (x) -> ANSWER: Sainudheen.
New flat() location 'teak' (Nilambur teak depot at night: tall teak trees with big leaves, stacked teak logs with ring ends,
tin-roofed sawmill shed with a red-glowing door, circular saw blade, മരമില്ല board, നിലമ്പൂർ sign)."""
import sys, math, random
sys.path.insert(0, '/home/claude/pz')
import case_circus as C
import case_kathakali as K
import cairo, wd, pz
from wd import W, H, FLOOR, text, rrect, hexc, fill_stroke, prog, clamp, OUT

MAN, WOMAN = C.MAN, C.WOMAN

def log_end(ctx, x, y, r, seed):
    rnd = random.Random(seed)
    ctx.arc(x, y, r, 0, 2*math.pi); g = cairo.RadialGradient(x - r*0.2, y - r*0.2, 2, x, y, r)
    g.add_color_stop_rgba(0, *hexc('#e8b878')); g.add_color_stop_rgba(0.8, *hexc('#b87a40')); g.add_color_stop_rgba(1, *hexc('#5a3418'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(*OUT); ctx.set_line_width(3.5); ctx.stroke()
    for k in range(1, 5):
        ctx.arc(x + rnd.uniform(-2, 2), y + rnd.uniform(-2, 2), r*k/5.5, 0, 2*math.pi); ctx.set_source_rgba(0.4, 0.2, 0.06, 0.45); ctx.set_line_width(2); ctx.stroke()
    ctx.arc(x, y, r*0.08, 0, 2*math.pi); ctx.set_source_rgba(0.3, 0.14, 0.04, 0.9); ctx.fill()

def log_stack(ctx, x, y, r, rows, seed):
    k = 0
    for row in range(rows):
        n = rows - row
        for i in range(n):
            log_end(ctx, x + (i - (n-1)/2)*2*r, y - row*r*1.72, r, seed + k); k += 1

def teak_tree(ctx, x, base, h, t, k):
    ctx.set_source_rgba(*hexc('#0a1a14')); ctx.set_line_width(18)
    ctx.move_to(x, base); ctx.line_to(x + 6, base - h); ctx.stroke()
    for j in range(7):
        a = (j/7)*2*math.pi + 0.05*math.sin(t*1.2 + k)
        lx, ly = x + 6 + 90*math.cos(a), base - h + 60*math.sin(a) - 20
        ctx.save(); ctx.translate(lx, ly); ctx.rotate(a); ctx.scale(1, 0.55)
        ctx.arc(0, 0, 80, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#0e2a1e')); ctx.fill(); ctx.restore()

def saw(ctx, x, y, r, t):
    ctx.save(); ctx.translate(x, y); ctx.rotate(t*0.6)
    n = 24
    for i in range(n):
        a0 = 2*math.pi*i/n; a1 = a0 + 2*math.pi/n
        ctx.line_to(r*math.cos(a0), r*math.sin(a0)); ctx.line_to((r+14)*math.cos(a0 + 0.05), (r+14)*math.sin(a0 + 0.05)); ctx.line_to(r*math.cos(a1), r*math.sin(a1))
    ctx.close_path(); g = cairo.RadialGradient(-r*0.3, -r*0.3, 4, 0, 0, r); g.add_color_stop_rgba(0, *hexc('#f0f4f8')); g.add_color_stop_rgba(1, *hexc('#7a8490'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(*OUT); ctx.set_line_width(3); ctx.stroke()
    ctx.arc(0, 0, r*0.2, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#3a4048')); ctx.fill()
    ctx.restore()

def teak(ctx, t, s):
    g = cairo.LinearGradient(0, 0, 0, 1250); g.add_color_stop_rgba(0, *hexc('#050c1e')); g.add_color_stop_rgba(0.65, *hexc('#142a44')); g.add_color_stop_rgba(1, *hexc('#24445a'))
    ctx.set_source(g); ctx.paint()
    rnd = random.Random(7)
    for k in range(90):
        x, y = rnd.uniform(0, W), rnd.uniform(340, 860); ctx.set_source_rgba(1, 1, 1, 0.3 + 0.3*math.sin(t*3 + k)); ctx.arc(x, y, rnd.uniform(1.2, 3), 0, 2*math.pi); ctx.fill()
    rg = cairo.RadialGradient(230, 470, 10, 230, 470, 210); rg.add_color_stop_rgba(0, 1, 0.97, 0.85, 0.35); rg.add_color_stop_rgba(1, 1, 1, 1, 0); ctx.set_source(rg); ctx.arc(230, 470, 210, 0, 2*math.pi); ctx.fill()
    ctx.arc(230, 470, 56, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f6f0d8')); ctx.fill()
    # far hills + teak forest
    ctx.move_to(0, 900); ctx.curve_to(300, 800, 600, 880, W, 820); ctx.line_to(W, 1100); ctx.line_to(0, 1100); ctx.close_path(); ctx.set_source_rgba(*hexc('#0c2030')); ctx.fill()
    for k in range(8):
        teak_tree(ctx, 30 + k*145 + 25*math.sin(k*1.9), 1100, 430 + 70*math.sin(k*2.3), t, k)
    # fireflies
    for k in range(14):
        fx = (k*173 + 40*math.sin(t*0.7 + k)) % W; fy = 880 + (k*53) % 180 + 20*math.sin(t*1.1 + k*2)
        a = 0.5 + 0.5*math.sin(t*4 + k*1.7)
        ctx.arc(fx, fy, 4, 0, 2*math.pi); ctx.set_source_rgba(1, 0.95, 0.4, 0.8*a); ctx.fill()
    # ground
    base = 1250
    ctx.move_to(0, 1090); ctx.curve_to(400, 1070, 700, 1100, W, 1080); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path()
    gg = cairo.LinearGradient(0, 1080, 0, H); gg.add_color_stop_rgba(0, *hexc('#4a3420')); gg.add_color_stop_rgba(1, *hexc('#120a06')); ctx.set_source(gg); ctx.fill()
    # sawmill shed (tin roof, plank walls)
    x0, x1, eave = 200, 880, 920
    ctx.rectangle(x0, eave, x1-x0, base-eave); wg = cairo.LinearGradient(x0, 0, x1, 0); wg.add_color_stop_rgba(0, *hexc('#6a4a2a')); wg.add_color_stop_rgba(1, *hexc('#3a2614')); ctx.set_source(wg); ctx.fill_preserve(); ctx.set_source_rgba(*OUT); ctx.set_line_width(5); ctx.stroke()
    for k in range(1, 14):
        xx = x0 + k*(x1-x0)/14; ctx.move_to(xx, eave); ctx.line_to(xx, base); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(x0-70, eave+14); ctx.line_to(x0+40, 780); ctx.line_to(x1-40, 780); ctx.line_to(x1+70, eave+14); ctx.close_path()
    rgd = cairo.LinearGradient(0, 780, 0, eave); rgd.add_color_stop_rgba(0, *hexc('#8a98a4')); rgd.add_color_stop_rgba(1, *hexc('#4a545e')); ctx.set_source(rgd); ctx.fill_preserve(); ctx.set_source_rgba(*OUT); ctx.set_line_width(5); ctx.stroke()
    for k in range(1, 18):
        xx = x0 - 60 + k*(x1 - x0 + 120)/18
        ctx.move_to(xx, eave + 10); ctx.line_to(x0 + 40 + (xx - x0 + 60)*(x1 - x0 - 80)/(x1 - x0 + 120), 782); ctx.set_source_rgba(0.2, 0.24, 0.28, 0.5); ctx.set_line_width(2.5); ctx.stroke()
    # red-glowing door
    cx = 540; a = 0.7 + 0.3*math.sin(t*6)
    ctx.rectangle(cx-100, 1050, 200, base-1050); ctx.set_source_rgba(*hexc('#1a0610')); ctx.fill_preserve(); ctx.save(); ctx.clip()
    rg = cairo.RadialGradient(cx, base-30, 10, cx, base-30, 210); rg.add_color_stop_rgba(0, 1, 0.16, 0.12, 0.95*a); rg.add_color_stop_rgba(1, 0.5, 0, 0, 0.25); ctx.set_source(rg); ctx.paint(); ctx.restore()
    ctx.rectangle(cx-100, 1050, 200, base-1050); ctx.set_source_rgba(*OUT); ctx.set_line_width(5); ctx.stroke()
    for wx in (260, 740):
        ctx.rectangle(wx, 1010, 80, 70); fill_stroke(ctx, '#ffcf6a', 4)
        for j in range(1, 4): ctx.move_to(wx + j*20, 1010); ctx.line_to(wx + j*20, 1080); ctx.set_source_rgba(*OUT); ctx.set_line_width(3); ctx.stroke()
    saw(ctx, 300, 960, 34, t)
    rrect(ctx, cx-170, 940, 340, 76, 14); fill_stroke(ctx, '#2a3a1a', 5)
    text(ctx, 'മരമില്ല', cx, 992, 44, '#ffd23f')
    # teak log stacks
    log_stack(ctx, 985, 1225, 30, 4, 3)
    log_stack(ctx, 95, 1230, 26, 3, 40)
    ctx.save(); ctx.translate(cx, base+10); ctx.scale(1, 0.22); rg = cairo.RadialGradient(0, 0, 10, 0, 0, 420); rg.add_color_stop_rgba(0, 1, 0.15, 0.12, 0.55*a); rg.add_color_stop_rgba(1, 1, 0, 0, 0); ctx.set_source(rg); ctx.arc(0, 0, 420, 0, 2*math.pi); ctx.fill(); ctx.restore()
    # place sign
    rrect(ctx, 250, 1310, 580, 180, 16); fill_stroke(ctx, '#f2e6c8', 6)
    text(ctx, 'നിലമ്പൂർ', 540, 1380, 66, '#8a1a1e')
    rrect(ctx, 330, 1406, 420, 60, 10); ctx.set_source_rgba(*hexc('#8a1a1e')); ctx.fill()
    text(ctx, 'രാത്രി 11 മണി', 540, 1450, 40, '#ffffff')
    K.tape(ctx, 1640, -0.04, t)

_flat = wd.flat
wd.flat = lambda ctx, t, s: teak(ctx, t, s) if s.get('place') == 'teak' else _flat(ctx, t, s)

TL, LL = '1 സത്യം ✓', '2 കള്ളം ✕'
RULE = 'ഒരാൾ മാത്രം സത്യം പറയുന്നു'
CASE = dict(
    n_true=1,
    suspects=[
        dict(name='സൈനുദ്ദീൻ', robe='#3a6a3a', stmt=('liar', 'Shobha'), short='"ശോഭ കള്ളം പറയുന്നു."', mood='sus', stache=True, key='Sainudheen'),
        dict(name='ശോഭ', robe='#b0306a', stmt=('did', 'Dileep'), short='"ദിലീപാണ് കൊന്നത്."', mood='sus', cap='bun', stache=False, key='Shobha'),
        dict(name='ദിലീപ്', robe='#8a5a1a', stmt=('not', 'Sainudheen'), short='"സൈനുദ്ദീൻ കൊന്നിട്ടില്ല."', mood='sus', stache=False, key='Dileep'),
    ],
    beats=[
        dict(id='c1', scene='lineup', fail='99% തോൽക്കും', ml='ആരാണ് കൊലയാളി? തൊണ്ണൂറ്റൊമ്പത് ശതമാനം പേരും ഇത് തെറ്റിക്കും!',
             en='ആരാണ് *കൊലയാളി?* *99%* പേരും തെറ്റിക്കും!'),
        dict(id='c2', scene='place', place='teak', ml='നിലമ്പൂരിലെ ഒരു തേക്ക് മരമില്ല. രാത്രി, മില്ലിന്റെ മുതലാളിയെ, മരിച്ച നിലയിൽ കണ്ടെത്തി.',
             en='തേക്ക് *മരമില്ലിൽ* മുതലാളി *മരിച്ച* നിലയിൽ!'),
        dict(id='c3', scene='police', talking=True, ml='പോലീസ് അവിടെയുണ്ടായിരുന്ന മൂന്നു പേരെ ചോദ്യം ചെയ്തു.', en='പോലീസ് *മൂന്നു പേരെ* ചോദ്യം ചെയ്തു'),
        dict(id='c4', scene='rule', truth_label=TL, lies_label=LL, truth=True, truth_dt=0.5, lies=True, lies_dt=1.9,
             ml='ഇവരിൽ ഒരാൾ മാത്രം സത്യം പറയുന്നു. ബാക്കി രണ്ടുപേരും കള്ളം പറയുന്നു.', en='*ഒരാൾ* മാത്രം *സത്യം,* *രണ്ടുപേർ* കള്ളം!'),
        dict(id='c5', scene='solo', who=0, role='മില്ലിലെ പണിക്കാരൻ', pose='point', mood='sus', bubble='ശോഭ കള്ളം പറയുന്നു!', spk=MAN,
             ml='മില്ലിലെ പണിക്കാരൻ സൈനുദ്ദീൻ പറഞ്ഞു, | ശോഭ കള്ളമാണ് പറയുന്നത്!', en='പണിക്കാരൻ *സൈനുദ്ദീൻ:* "*ശോഭ* കള്ളം പറയുന്നു!"'),
        dict(id='c6', scene='solo', who=1, role='കാന്റീനിലെ പാചകക്കാരി', pose='point', mood='angry', bubble='ദിലീപാണ് കൊന്നത്!', bubble_col='#e8283c', spk=WOMAN,
             ml='കാന്റീനിലെ പാചകക്കാരി ശോഭ പറഞ്ഞു, | ദിലീപാണ് കൊന്നത്!', en='പാചകക്കാരി *ശോഭ:* "*ദിലീപാണ്* കൊന്നത്!"'),
        dict(id='c7', scene='solo', who=2, role='ലോറിയിൽ മരം കയറ്റുന്നയാൾ', pose='chest', mood='sus', bubble='സൈനുദ്ദീൻ കൊന്നിട്ടില്ല!', spk=MAN,
             ml='ലോറിയിൽ മരം കയറ്റുന്ന ദിലീപ് പറഞ്ഞു, | സൈനുദ്ദീൻ കൊന്നിട്ടില്ല.', en='ലോഡിങ്ങുകാരൻ *ദിലീപ്:* "*സൈനുദ്ദീൻ* കൊന്നിട്ടില്ല"'),
        dict(id='c8', scene='summary', rule_label=RULE, pre=0.4, ml='ഒരാൾ മാത്രം സത്യം. രണ്ടുപേർ കള്ളം. സൂക്ഷിച്ചു നോക്കൂ!', en='*ഒരാൾ* സത്യം, *രണ്ടുപേർ* കള്ളം! *സൂക്ഷിച്ചു* നോക്കൂ!'),
        dict(id='c9', scene='summary', rule_label=RULE, pre=0.3, ml='ആരാണ് സത്യം പറയുന്നത്? ആരാണ് കൊലയാളി?', en='ആരാണ് *സത്യം* പറയുന്നത്? ആരാണ് *കൊലയാളി?*'),
        dict(id='c10', scene='summary', rule_label=RULE, typing=True, follow=True, type_dt=0.3,
             ml='ഉത്തരം കമന്റ് ചെയ്യൂ. കൂടുതൽ രഹസ്യങ്ങൾക്ക് ഫോളോ ചെയ്യൂ!', en='*ഉത്തരം* കമന്റ് ചെയ്യൂ! *ഫോളോ* ചെയ്യൂ!', post=1.5),
    ])
for b in CASE['beats']:
    if 'spk' in b: C.CHAR[b['ml']] = b['spk']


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
    tl, a2 = wd.build(CASE, '/home/claude/pz/out', 'KP_Teak_Mill_Mystery_Mini', stills='stills' in sys.argv)
    print('TOTAL', round(tl.end, 1), 'ANSWER', a2)
