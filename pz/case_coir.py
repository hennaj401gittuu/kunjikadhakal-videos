"""Alappuzha coir-factory whodunit (Kandupidi 10:30 AM Short, 19 Dec 2026). ALL on-screen text Malayalam.
1 LIE case (2 tell the truth): Shibu (coir weaver) "I didn't do it" / Ammini (rope seller) "Shibu is telling the truth" / Varkey (boatman) "Ammini did it".
Killer Shibu -> Shibu false, Ammini false -> 2 lies (x); killer Ammini -> all 3 true (x); killer Varkey -> Shibu true, Ammini true, Varkey false -> ANSWER: Varkey.
Reuses case_circus (two-voice suspect beats) + case_kathakali patches. New flat() location 'coir' (Alappuzha coir factory by the canal at night:
coconut-husk heaps, coir rope spools, hanging coir mats, a wooden loom shed with a red-glowing door, a country boat on the canal)."""
import sys, math, random
sys.path.insert(0, '/home/claude/pz')
import case_circus as C
import case_kathakali as K
import cairo, wd, pz
from wd import W, H, FLOOR, text, rrect, hexc, fill_stroke, prog, clamp, OUT

MAN, WOMAN = C.MAN, C.WOMAN

def spool(ctx, x, y, r, t):
    ctx.save(); ctx.translate(x, y)
    ctx.arc(0, 0, r, 0, 2*math.pi); g = cairo.RadialGradient(-r*0.3, -r*0.3, 4, 0, 0, r); g.add_color_stop_rgba(0, *hexc('#e0a868')); g.add_color_stop_rgba(1, *hexc('#8a5428'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(*OUT); ctx.set_line_width(4); ctx.stroke()
    for k in range(1, 6):
        ctx.arc(0, 0, r*k/6, 0, 2*math.pi); ctx.set_source_rgba(0.35, 0.18, 0.06, 0.35); ctx.set_line_width(2.5); ctx.stroke()
    ctx.arc(0, 0, r*0.18, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#3a2210')); ctx.fill()
    ctx.restore()

def husk_heap(ctx, x, y, w, h, seed):
    rnd = random.Random(seed)
    for k in range(int(w/14)):
        u = rnd.random(); px = x - w/2 + u*w; top = y - h*math.sin(math.pi*u)*rnd.uniform(0.6, 1.0)
        py = rnd.uniform(top, y)
        ctx.save(); ctx.translate(px, py); ctx.rotate(rnd.uniform(-1, 1))
        ctx.move_to(-26, 0); ctx.curve_to(-20, -22, 20, -22, 26, 0); ctx.curve_to(20, 14, -20, 14, -26, 0); ctx.close_path()
        ctx.set_source_rgba(*hexc(rnd.choice(('#8a5a2c', '#a06a34', '#6e4420', '#b87e44')))); ctx.fill_preserve(); ctx.set_source_rgba(0.12, 0.06, 0.02, 0.8); ctx.set_line_width(2); ctx.stroke()
        ctx.restore()

def coir(ctx, t, s):
    g = cairo.LinearGradient(0, 0, 0, 1250); g.add_color_stop_rgba(0, *hexc('#06102a')); g.add_color_stop_rgba(0.6, *hexc('#163a5a')); g.add_color_stop_rgba(1, *hexc('#2a5a6a'))
    ctx.set_source(g); ctx.paint()
    rnd = random.Random(31)
    for k in range(80):
        x, y = rnd.uniform(0, W), rnd.uniform(360, 900); ctx.set_source_rgba(1, 1, 1, 0.3 + 0.3*math.sin(t*3 + k)); ctx.arc(x, y, rnd.uniform(1.2, 3), 0, 2*math.pi); ctx.fill()
    rg = cairo.RadialGradient(820, 480, 10, 820, 480, 200); rg.add_color_stop_rgba(0, 1, 0.97, 0.85, 0.35); rg.add_color_stop_rgba(1, 1, 1, 1, 0); ctx.set_source(rg); ctx.arc(820, 480, 200, 0, 2*math.pi); ctx.fill()
    ctx.arc(820, 480, 58, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f6f0d8')); ctx.fill()
    # far bank palms
    for k in range(9):
        px = 40 + k*130 + 30*math.sin(k*2.1); h = 260 + 60*math.sin(k*1.7)
        ctx.set_source_rgba(*hexc('#081a2a')); ctx.set_line_width(10); ctx.move_to(px, 1000); ctx.curve_to(px+10, 1000-h*0.5, px-6, 1000-h*0.8, px+14, 1000-h); ctx.stroke()
        for j in range(6):
            a = -math.pi/2 + (j-2.5)*0.5 + 0.05*math.sin(t*1.4 + k + j)
            ctx.move_to(px+14, 1000-h); ctx.curve_to(px+14+50*math.cos(a), 1000-h-30, px+14+100*math.cos(a), 1000-h+20+60*math.sin(a)+40, px+14+110*math.cos(a), 1000-h+60+60*math.sin(a)); ctx.set_line_width(7); ctx.stroke()
    # canal water band
    ctx.rectangle(0, 990, W, 110); wg = cairo.LinearGradient(0, 990, 0, 1100); wg.add_color_stop_rgba(0, *hexc('#1c4a64')); wg.add_color_stop_rgba(1, *hexc('#0c2436')); ctx.set_source(wg); ctx.fill()
    for k in range(22):
        x = (k*97 + t*30) % (W + 100) - 50; y = 1000 + (k*37) % 90
        ctx.move_to(x, y); ctx.line_to(x + 50, y); ctx.set_source_rgba(0.9, 0.95, 1, 0.18 + 0.1*math.sin(t*2 + k)); ctx.set_line_width(3); ctx.stroke()
    ctx.save(); ctx.translate(820, 1030); ctx.scale(1, 0.25); ctx.arc(0, 0, 70, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 0.9, 0.25); ctx.fill(); ctx.restore()
    # country boat (vallam) on the canal
    bx = 860 + 20*math.sin(t*0.6); by = 1052 + 4*math.sin(t*1.3)
    ctx.move_to(bx-200, by-30); ctx.curve_to(bx-120, by+26, bx+120, by+26, bx+200, by-30); ctx.curve_to(bx+120, by-6, bx-120, by-6, bx-200, by-30); ctx.close_path(); fill_stroke(ctx, '#3a2410', 4)
    ctx.move_to(bx-60, by-12); ctx.curve_to(bx-40, by-70, bx+40, by-70, bx+60, by-12); ctx.close_path(); fill_stroke(ctx, '#7a5a2a', 3)
    ctx.move_to(bx+120, by-20); ctx.line_to(bx+250, by-150); ctx.set_source_rgba(*hexc('#2a1a0c')); ctx.set_line_width(6); ctx.stroke()
    # near bank (ground)
    base = 1250
    ctx.move_to(0, 1100); ctx.curve_to(400, 1080, 700, 1110, W, 1090); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path()
    gg = cairo.LinearGradient(0, 1090, 0, H); gg.add_color_stop_rgba(0, *hexc('#4a3a2a')); gg.add_color_stop_rgba(1, *hexc('#120c08')); ctx.set_source(gg); ctx.fill()
    # factory shed (tiled roof, plank walls)
    x0, x1, eave = 170, 910, 900
    ctx.rectangle(x0, eave, x1-x0, base-eave); wg = cairo.LinearGradient(x0, 0, x1, 0); wg.add_color_stop_rgba(0, *hexc('#6a4a2a')); wg.add_color_stop_rgba(1, *hexc('#3a2614')); ctx.set_source(wg); ctx.fill_preserve(); ctx.set_source_rgba(*OUT); ctx.set_line_width(5); ctx.stroke()
    for k in range(1, 15):
        xx = x0 + k*(x1-x0)/15; ctx.move_to(xx, eave); ctx.line_to(xx, base); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(x0-60, eave+10); ctx.line_to((x0+x1)/2, 720); ctx.line_to(x1+60, eave+10); ctx.close_path()
    rgd = cairo.LinearGradient(0, 720, 0, eave); rgd.add_color_stop_rgba(0, *hexc('#a8402a')); rgd.add_color_stop_rgba(1, *hexc('#6a2416')); ctx.set_source(rgd); ctx.fill_preserve(); ctx.set_source_rgba(*OUT); ctx.set_line_width(5); ctx.stroke()
    for k in range(1, 7):
        y = 720 + k*(eave-720)/7; hw = (x1-x0)/2 + 60*(y-720)/(eave-720) + 0
        ctx.move_to((x0+x1)/2 - hw*(y-720)/(eave-720+10) - 10, y); ctx.line_to((x0+x1)/2 + hw*(y-720)/(eave-720+10) + 10, y); ctx.set_source_rgba(0.25, 0.08, 0.04, 0.6); ctx.set_line_width(3); ctx.stroke()
    # hanging coir mats on a bamboo line
    ctx.move_to(930, 930); ctx.line_to(1070, 920); ctx.set_source_rgba(*hexc('#c8a86a')); ctx.set_line_width(6); ctx.stroke()
    for k, col in enumerate(('#c88a4a', '#a8682c', '#d8a060')):
        mx = 948 + k*42; ctx.rectangle(mx, 928 - k*3, 36, 150); ctx.set_source_rgba(*hexc(col)); ctx.fill_preserve(); ctx.set_source_rgba(*OUT); ctx.set_line_width(3); ctx.stroke()
        for j in range(6): ctx.move_to(mx+4, 950 - k*3 + j*22); ctx.line_to(mx+32, 950 - k*3 + j*22); ctx.set_source_rgba(0.3, 0.15, 0.05, 0.5); ctx.set_line_width(2); ctx.stroke()
    # loom-shed door with red glow
    cx = 540; a = 0.7 + 0.3*math.sin(t*6)
    ctx.rectangle(cx-100, 1050, 200, base-1050); ctx.set_source_rgba(*hexc('#1a0610')); ctx.fill_preserve(); ctx.save(); ctx.clip()
    rg = cairo.RadialGradient(cx, base-30, 10, cx, base-30, 210); rg.add_color_stop_rgba(0, 1, 0.16, 0.12, 0.95*a); rg.add_color_stop_rgba(1, 0.5, 0, 0, 0.25); ctx.set_source(rg); ctx.paint(); ctx.restore()
    ctx.rectangle(cx-100, 1050, 200, base-1050); ctx.set_source_rgba(*OUT); ctx.set_line_width(5); ctx.stroke()
    # windows (warm)
    for wx in (250, 760):
        ctx.rectangle(wx, 1000, 80, 80); fill_stroke(ctx, '#ffcf6a', 4)
        for j in range(1, 4): ctx.move_to(wx + j*20, 1000); ctx.line_to(wx + j*20, 1080); ctx.set_source_rgba(*OUT); ctx.set_line_width(3); ctx.stroke()
    # board
    rrect(ctx, cx-200, 930, 400, 76, 14); fill_stroke(ctx, '#1a3a2a', 5)
    text(ctx, 'കയർ ഫാക്ടറി', cx, 982, 42, '#ffd23f')
    # spools + husk heaps in front
    husk_heap(ctx, 1000, 1250, 220, 120, 4)
    for (sx, sy, r) in ((60, 1210, 52), (120, 1230, 40), (950, 1200, 46)): spool(ctx, sx, sy, r, t)
    ctx.save(); ctx.translate(cx, base+10); ctx.scale(1, 0.22); rg = cairo.RadialGradient(0, 0, 10, 0, 0, 420); rg.add_color_stop_rgba(0, 1, 0.15, 0.12, 0.55*a); rg.add_color_stop_rgba(1, 1, 0, 0, 0); ctx.set_source(rg); ctx.arc(0, 0, 420, 0, 2*math.pi); ctx.fill(); ctx.restore()
    # place sign
    rrect(ctx, 250, 1310, 580, 180, 16); fill_stroke(ctx, '#f2e6c8', 6)
    text(ctx, 'ആലപ്പുഴ', 540, 1380, 66, '#8a1a1e')
    rrect(ctx, 330, 1406, 420, 60, 10); ctx.set_source_rgba(*hexc('#8a1a1e')); ctx.fill()
    text(ctx, 'രാത്രി 10 മണി', 540, 1450, 40, '#ffffff')
    K.tape(ctx, 1640, -0.04, t)

_flat = wd.flat
wd.flat = lambda ctx, t, s: coir(ctx, t, s) if s.get('place') == 'coir' else _flat(ctx, t, s)

TL, LL = '2 സത്യം ✓', '1 കള്ളം ✕'
RULE = 'ഒരാൾ മാത്രം കള്ളം പറയുന്നു'
CASE = dict(
    n_true=2,
    suspects=[
        dict(name='ഷിബു', robe='#2a7a6a', stmt=('not', 'Shibu'), short='"ഞാൻ കൊന്നിട്ടില്ല."', mood='sus', stache=True, key='Shibu'),
        dict(name='അമ്മിണി', robe='#c2502a', stmt=('honest', 'Shibu'), short='"ഷിബു സത്യം പറയുന്നു."', mood='sus', cap='bun', stache=False, key='Ammini'),
        dict(name='വർക്കി', robe='#3a4a8a', stmt=('did', 'Ammini'), short='"അമ്മിണിയാണ് കൊന്നത്."', mood='sus', stache=True, key='Varkey'),
    ],
    beats=[
        dict(id='c1', scene='lineup', fail='99% തോൽക്കും', ml='ആരാണ് കൊലയാളി? തൊണ്ണൂറ്റൊമ്പത് ശതമാനം പേരും ഇത് തെറ്റിക്കും!',
             en='ആരാണ് *കൊലയാളി?* *99%* പേരും തെറ്റിക്കും!'),
        dict(id='c2', scene='place', place='coir', ml='ആലപ്പുഴയിലെ ഒരു കയർ ഫാക്ടറി. രാത്രി, ഫാക്ടറി മുതലാളിയെ, തറിപ്പുരയിൽ മരിച്ച നിലയിൽ കണ്ടെത്തി.',
             en='കയർ ഫാക്ടറിയിൽ *മുതലാളി* *മരിച്ച* നിലയിൽ!'),
        dict(id='c3', scene='police', talking=True, ml='പോലീസ് അവിടെയുണ്ടായിരുന്ന മൂന്നു പേരെ ചോദ്യം ചെയ്തു.', en='പോലീസ് *മൂന്നു പേരെ* ചോദ്യം ചെയ്തു'),
        dict(id='c4', scene='rule', truth_label=TL, lies_label=LL, truth=True, truth_dt=0.5, lies=True, lies_dt=1.9,
             ml='ഇവരിൽ ഒരാൾ മാത്രം കള്ളം പറയുന്നു. ബാക്കി രണ്ടുപേരും സത്യം പറയുന്നു.', en='*ഒരാൾ* മാത്രം *കള്ളം,* *രണ്ടുപേർ* സത്യം!'),
        dict(id='c5', scene='solo', who=0, role='കയർ നെയ്ത്തുകാരൻ', pose='chest', mood='sus', bubble='ഞാൻ കൊന്നിട്ടില്ല!', spk=MAN,
             ml='കയർ നെയ്യുന്ന ഷിബു പറഞ്ഞു, | ഞാൻ കൊന്നിട്ടില്ല!', en='നെയ്ത്തുകാരൻ *ഷിബു:* "ഞാൻ *കൊന്നിട്ടില്ല!*"'),
        dict(id='c6', scene='solo', who=1, role='കയർ കച്ചവടക്കാരി', pose='point', mood='sus', bubble='ഷിബു സത്യം പറയുന്നു!', spk=WOMAN,
             ml='കയർ വിൽക്കുന്ന അമ്മിണി പറഞ്ഞു, | ഷിബു സത്യമാണ് പറയുന്നത്.', en='കച്ചവടക്കാരി *അമ്മിണി:* "*ഷിബു* സത്യം പറയുന്നു"'),
        dict(id='c7', scene='solo', who=2, role='വള്ളക്കാരൻ', pose='point', mood='angry', bubble='അമ്മിണിയാണ് കൊന്നത്!', bubble_col='#e8283c', spk=MAN,
             ml='വള്ളക്കാരൻ വർക്കി പറഞ്ഞു, | അമ്മിണിയാണ് കൊന്നത്!', en='വള്ളക്കാരൻ *വർക്കി:* "*അമ്മിണിയാണ്* കൊന്നത്!"'),
        dict(id='c8', scene='summary', rule_label=RULE, pre=0.4, ml='രണ്ടുപേർ സത്യം. ഒരാൾ മാത്രം കള്ളം. സൂക്ഷിച്ചു നോക്കൂ!', en='*രണ്ടുപേർ* സത്യം, *ഒരാൾ* കള്ളം! *സൂക്ഷിച്ചു* നോക്കൂ!'),
        dict(id='c9', scene='summary', rule_label=RULE, pre=0.3, ml='ആരാണ് കള്ളം പറയുന്നത്? ആരാണ് കൊലയാളി?', en='ആരാണ് *കള്ളം* പറയുന്നത്? ആരാണ് *കൊലയാളി?*'),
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
    tl, a2 = wd.build(CASE, '/home/claude/pz/out', 'KP_Coir_Factory_Mystery_Mini', stills='stills' in sys.argv)
    print('TOTAL', round(tl.end, 1), 'ANSWER', a2)
