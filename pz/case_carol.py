"""Thrissur Christmas-carol whodunit (Kandupidi 1:30 PM Short, 18 Dec 2026). ALL on-screen text Malayalam.
1 TRUTH case: Jacob (keyboard player) "Shinto did it" / Mercy (choir singer) "Jacob is lying" / Shinto (in Santa costume) "Mercy didn't do it".
Killer Jacob -> Mercy+Shinto true (2); killer Shinto -> Jacob+Shinto true (2); killer Mercy -> only Mercy true -> ANSWER: Mercy.
Reuses case_circus (two-voice suspect beats, solo timing) + case_kathakali patches. New: flat() location 'carol' (white Kerala church
at night with bell tower, hanging star lanterns, lit Christmas tree, red-glowing parish-hall door) and suspect cap 'santa'."""
import sys, math, random
sys.path.insert(0, '/home/claude/pz')
import case_circus as C
import case_kathakali as K
import cairo, wd, pz
from wd import W, H, FLOOR, text, rrect, hexc, fill_stroke, prog, clamp, OUT

MAN, WOMAN = C.MAN, C.WOMAN
_suspect = wd.suspect
def suspect(ctx, x, y, s, robe, t=0.0, pose='down', talk=0.0, cap=None, stache=True, mood='neutral', look=0.0, badge=True, hair='#1b1410'):
    if cap != 'santa':
        return _suspect(ctx, x, y, s, robe, t, pose, talk, cap, stache, mood, look, badge, hair)
    _suspect(ctx, x, y, s, robe, t, pose, talk, None, False, mood, look, False, hair)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(0, 3*math.sin(t*2.2 + x*0.01)); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    hy = -400
    # white beard below the mouth + side whiskers
    ctx.move_to(-66, hy+10); ctx.curve_to(-70, hy+80, -40, hy+132, 0, hy+140); ctx.curve_to(40, hy+132, 70, hy+80, 66, hy+10)
    ctx.curve_to(52, hy+52, 30, hy+66, 22, hy+64); ctx.curve_to(10, hy+74, -10, hy+74, -22, hy+64); ctx.curve_to(-30, hy+66, -52, hy+52, -66, hy+10); ctx.close_path()
    fill_stroke(ctx, '#f7f7f2', 4)
    for (dx, dy) in ((-40, 100), (0, 118), (40, 100), (-52, 60), (52, 60)):
        ctx.arc(dx, hy+dy, 14, 0, 2*math.pi); ctx.set_source_rgba(0.85, 0.87, 0.9, 0.5); ctx.fill()
    # moustache
    for sg in (-1, 1):
        ctx.move_to(0, hy+40); ctx.curve_to(sg*16, hy+30, sg*42, hy+34, sg*48, hy+50); ctx.curve_to(sg*30, hy+52, sg*14, hy+50, 0, hy+46); ctx.close_path(); fill_stroke(ctx, '#ffffff', 3)
    # red cap flopping to the side with fur trim + pompom
    ctx.move_to(-66, hy-40); ctx.curve_to(-50, hy-150, 40, hy-170, 92, hy-120); ctx.curve_to(110, hy-100, 120, hy-60, 116, hy-30)
    ctx.curve_to(100, hy-70, 80, hy-90, 66, hy-40); ctx.close_path(); fill_stroke(ctx, '#d81e2c', 5)
    rrect(ctx, -76, hy-58, 152, 40, 20); fill_stroke(ctx, '#ffffff', 4)
    ctx.arc(116, hy-24, 20, 0, 2*math.pi); fill_stroke(ctx, '#ffffff', 4)
    # white fur trim on the robe
    ctx.set_source_rgba(1, 1, 1, 0.95); ctx.set_line_width(14); ctx.move_to(0, -330); ctx.line_to(0, -120); ctx.stroke()
    rrect(ctx, -70, -150, 140, 22, 8); ctx.set_source_rgba(*hexc('#1b1410')); ctx.fill(); rrect(ctx, -16, -154, 32, 30, 4); fill_stroke(ctx, '#ffd23f', 3)
    ctx.restore()
wd.suspect = suspect
C.suspect = suspect

def lantern(ctx, x, y, r, col, t, k):
    sw = 0.08*math.sin(t*1.4 + k)
    ctx.save(); ctx.translate(x, y - 260); ctx.rotate(sw)
    ctx.set_source_rgba(0.1, 0.1, 0.1, 0.8); ctx.set_line_width(2.5); ctx.move_to(0, 0); ctx.line_to(0, 260 - r); ctx.stroke()
    ctx.translate(0, 260)
    rg = cairo.RadialGradient(0, 0, 4, 0, 0, r*2.4); c = hexc(col); rg.add_color_stop_rgba(0, c[0], c[1], c[2], 0.55 + 0.15*math.sin(t*5 + k)); rg.add_color_stop_rgba(1, c[0], c[1], c[2], 0)
    ctx.set_source(rg); ctx.arc(0, 0, r*2.4, 0, 2*math.pi); ctx.fill()
    C.star(ctx, 0, 0, r, col); C.star(ctx, 0, 0, r*0.55, '#fff6d8')
    for sg in (-1, 1):                            # paper tails
        ctx.move_to(sg*r*0.25, r*0.6); ctx.line_to(sg*r*0.35, r*1.6 + 6*math.sin(t*4 + k)); ctx.set_source_rgba(c[0], c[1], c[2], 0.9); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()

def tree(ctx, x, base, t):
    ctx.rectangle(x-14, base-60, 28, 60); ctx.set_source_rgba(*hexc('#5a3a1e')); ctx.fill()
    for i, (w, y0) in enumerate(((150, base-60), (120, base-150), (90, base-235), (60, base-310))):
        ctx.move_to(x - w, y0); ctx.line_to(x, y0 - 150); ctx.line_to(x + w, y0); ctx.close_path(); fill_stroke(ctx, ('#1d6b3a', '#228044', '#279150', '#2ea35a')[i], 4)
    rnd = random.Random(7)
    for k in range(22):
        yy = rnd.uniform(base-420, base-70); half = (yy - (base-460))*0.38
        xx = x + rnd.uniform(-half, half)*0.85
        on = 0.5 + 0.5*math.sin(t*6 + k*1.7)
        ctx.arc(xx, yy, 7, 0, 2*math.pi); ctx.set_source_rgba(*(hexc(('#ffdf5a', '#ff5a6a', '#5ad0ff', '#ffffff')[k % 4])[:3]), 0.4 + 0.6*on); ctx.fill()
    C.star(ctx, x, base-470, 30, '#ffd23f')

def carol(ctx, t, s):
    g = cairo.LinearGradient(0, 0, 0, 1250); g.add_color_stop_rgba(0, *hexc('#050a24')); g.add_color_stop_rgba(0.65, *hexc('#14205a')); g.add_color_stop_rgba(1, *hexc('#2c2a6e'))
    ctx.set_source(g); ctx.paint()
    rnd = random.Random(21)
    for k in range(90):
        x, y = rnd.uniform(0, W), rnd.uniform(360, 1000); ctx.set_source_rgba(1, 1, 1, 0.3 + 0.3*math.sin(t*3 + k)); ctx.arc(x, y, rnd.uniform(1.2, 3), 0, 2*math.pi); ctx.fill()
    ctx.arc(880, 470, 46, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#f4efd6')); ctx.fill()
    ctx.arc(900, 458, 44, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#0a1238')); ctx.fill()
    cx, base = 540, 1250
    # palms
    for (px, h, sg) in ((60, 520, 1), (1020, 560, -1)):
        ctx.set_source_rgba(*hexc('#0b0f26')); ctx.set_line_width(16); ctx.move_to(px, base); ctx.curve_to(px+sg*20, base-h*0.5, px+sg*10, base-h*0.8, px+sg*30, base-h); ctx.stroke()
        for k in range(7):
            a = -math.pi/2 + (k-3)*0.45 + 0.05*math.sin(t*1.5 + k)
            ex, ey = px+sg*30 + 150*math.cos(a), base-h + 60 + 110*math.sin(a) + 50
            ctx.move_to(px+sg*30, base-h); ctx.curve_to(px+sg*30 + 70*math.cos(a), base-h - 40, ex, ey-40, ex, ey); ctx.set_line_width(10); ctx.stroke()
    # church: bell tower + gable facade + side wings
    wl, wr, eave = 230, 850, 1000
    for (x0, x1) in ((150, 260), (820, 930)):
        ctx.rectangle(x0, 1060, x1-x0, base-1060); fill_stroke(ctx, '#e4e0ec', 4)
        ctx.move_to(x0-12, 1062); ctx.line_to((x0+x1)/2, 1010); ctx.line_to(x1+12, 1062); ctx.close_path(); fill_stroke(ctx, '#a8323a', 4)
    ctx.move_to(wl, base); ctx.line_to(wl, eave); ctx.line_to(cx, 780); ctx.line_to(wr, eave); ctx.line_to(wr, base); ctx.close_path()
    fg = cairo.LinearGradient(wl, 0, wr, 0); fg.add_color_stop_rgba(0, *hexc('#d6d2e4')); fg.add_color_stop_rgba(0.5, *hexc('#f6f4fb')); fg.add_color_stop_rgba(1, *hexc('#c9c4da'))
    ctx.set_source(fg); ctx.fill_preserve(); ctx.set_source_rgba(*OUT); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(wl-20, eave+8); ctx.line_to(cx, 765); ctx.line_to(wr+20, eave+8); ctx.set_line_width(14); ctx.set_source_rgba(*hexc('#b8b2cc')); ctx.stroke()
    # tower
    ctx.rectangle(cx-70, 600, 140, 200); fill_stroke(ctx, '#eeeaf6', 5)
    ctx.move_to(cx-84, 602); ctx.line_to(cx, 520); ctx.line_to(cx+84, 602); ctx.close_path(); fill_stroke(ctx, '#a8323a', 5)
    ctx.move_to(cx-30, 720); ctx.line_to(cx-30, 660); ctx.curve_to(cx-30, 630, cx+30, 630, cx+30, 660); ctx.line_to(cx+30, 720); ctx.close_path(); fill_stroke(ctx, '#1c1838', 4)
    sw = 0.25*math.sin(t*2.0)
    ctx.save(); ctx.translate(cx, 650); ctx.rotate(sw); ctx.move_to(-20, 40); ctx.curve_to(-18, 10, 18, 10, 20, 40); ctx.close_path(); fill_stroke(ctx, '#e0a92a', 3); ctx.restore()
    ctx.set_source_rgba(*hexc('#ffe68a')); ctx.rectangle(cx-6, 430, 12, 92); ctx.fill(); ctx.rectangle(cx-30, 452, 60, 12); ctx.fill()
    rg = cairo.RadialGradient(cx, 470, 4, cx, 470, 90); rg.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.5); rg.add_color_stop_rgba(1, 1, 0.9, 0.5, 0); ctx.set_source(rg); ctx.arc(cx, 470, 90, 0, 2*math.pi); ctx.fill()
    # round window
    ctx.arc(cx, 900, 46, 0, 2*math.pi); fill_stroke(ctx, '#3a2a78', 5)
    for k in range(8):
        a = k*math.pi/4; ctx.move_to(cx, 900); ctx.line_to(cx + 46*math.cos(a), 900 + 46*math.sin(a))
    ctx.set_source_rgba(*hexc('#ffd23f')); ctx.set_line_width(3); ctx.stroke()
    # side arched windows (warm)
    for wx in (305, 715):
        ctx.move_to(wx, 1150); ctx.line_to(wx, 1080); ctx.curve_to(wx, 1040, wx+60, 1040, wx+60, 1080); ctx.line_to(wx+60, 1150); ctx.close_path(); fill_stroke(ctx, '#ffcf6a', 4)
        ctx.move_to(wx+30, 1050); ctx.line_to(wx+30, 1150); ctx.set_source_rgba(*OUT); ctx.set_line_width(3); ctx.stroke()
    # hall door with red glow
    a = 0.7 + 0.3*math.sin(t*6)
    ctx.move_to(cx-90, base); ctx.line_to(cx-90, 1110); ctx.curve_to(cx-90, 1040, cx+90, 1040, cx+90, 1110); ctx.line_to(cx+90, base); ctx.close_path()
    ctx.set_source_rgba(*hexc('#1a0610')); ctx.fill_preserve(); ctx.save(); ctx.clip()
    rg = cairo.RadialGradient(cx, base-30, 10, cx, base-30, 190); rg.add_color_stop_rgba(0, 1, 0.16, 0.12, 0.95*a); rg.add_color_stop_rgba(1, 0.5, 0, 0, 0.25); ctx.set_source(rg); ctx.paint(); ctx.restore()
    ctx.move_to(cx-90, base); ctx.line_to(cx-90, 1110); ctx.curve_to(cx-90, 1040, cx+90, 1040, cx+90, 1110); ctx.line_to(cx+90, base); ctx.set_source_rgba(*OUT); ctx.set_line_width(5); ctx.stroke()
    # hall board
    rrect(ctx, cx-170, 968, 340, 70, 14); fill_stroke(ctx, '#1a2260', 5)
    text(ctx, 'പള്ളി ഹാൾ', cx, 1015, 38, '#ffd23f')
    # festoon lights along the gable
    for k in range(14):
        u = k/13; x = wl + (cx-wl)*u*2 if u <= 0.5 else cx + (wr-cx)*(u-0.5)*2
        y = eave + (780-eave)*(1 - abs(u-0.5)*2) + 18
        on = 0.5 + 0.5*math.sin(t*7 + k*1.3); ctx.arc(x, y, 7, 0, 2*math.pi); ctx.set_source_rgba(*hexc(('#fff2b0', '#ff9a9a', '#9ae8ff')[k % 3])[:3], 0.4 + 0.6*on); ctx.fill()
    tree(ctx, 160, base, t)
    # hanging star lanterns (Kerala Christmas stars)
    for k, (lx, ly, r, col) in enumerate(((330, 700, 46, '#ff4a5a'), (770, 650, 52, '#ffd23f'), (960, 860, 40, '#4ad0ff'), (420, 520, 34, '#ffd23f'))):
        lantern(ctx, lx, ly, r, col, t, k)
    # ground
    g = cairo.LinearGradient(0, base, 0, H); g.add_color_stop_rgba(0, *hexc('#2a2440')); g.add_color_stop_rgba(1, *hexc('#0e0b18')); ctx.rectangle(0, base, W, H); ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.translate(cx, base+10); ctx.scale(1, 0.22); rg = cairo.RadialGradient(0, 0, 10, 0, 0, 420); rg.add_color_stop_rgba(0, 1, 0.15, 0.12, 0.55*a); rg.add_color_stop_rgba(1, 1, 0, 0, 0); ctx.set_source(rg); ctx.arc(0, 0, 420, 0, 2*math.pi); ctx.fill(); ctx.restore()
    # place sign
    rrect(ctx, 250, 1310, 580, 180, 16); fill_stroke(ctx, '#f2e6c8', 6)
    text(ctx, 'തൃശ്ശൂർ', 540, 1380, 66, '#8a1a1e')
    rrect(ctx, 330, 1406, 420, 60, 10); ctx.set_source_rgba(*hexc('#8a1a1e')); ctx.fill()
    text(ctx, 'രാത്രി 11 മണി', 540, 1450, 40, '#ffffff')
    K.tape(ctx, 1640, -0.04, t)

_flat = wd.flat
wd.flat = lambda ctx, t, s: carol(ctx, t, s) if s.get('place') == 'carol' else _flat(ctx, t, s)

TL, LL = '1 സത്യം ✓', '2 കള്ളം ✕'
RULE = 'ഒരാൾ മാത്രം സത്യം പറയുന്നു'
CASE = dict(
    n_true=1,
    suspects=[
        dict(name='ജേക്കബ്', robe='#2a6b8a', stmt=('did', 'Shinto'), short='"ഷിന്റോയാണ് കൊന്നത്."', mood='sus', stache=True, key='Jacob'),
        dict(name='മേഴ്സി', robe='#7a3ad0', stmt=('liar', 'Jacob'), short='"ജേക്കബ് കള്ളം പറയുന്നു."', mood='sus', cap='bun', stache=False, key='Mercy'),
        dict(name='ഷിന്റോ', robe='#d81e2c', stmt=('not', 'Mercy'), short='"മേഴ്സി കൊന്നിട്ടില്ല."', mood='sus', cap='santa', stache=False, key='Shinto'),
    ],
    beats=[
        dict(id='c1', scene='lineup', fail='99% തോൽക്കും', ml='ആരാണ് കൊലയാളി? തൊണ്ണൂറ്റൊമ്പത് ശതമാനം പേരും ഇത് തെറ്റിക്കും!',
             en='ആരാണ് *കൊലയാളി?* *99%* പേരും തെറ്റിക്കും!'),
        dict(id='c2', scene='place', place='carol', ml='തൃശ്ശൂരിലെ ഒരു പള്ളി. ക്രിസ്മസ് കരോൾ കഴിഞ്ഞ രാത്രി, കരോൾ സംഘത്തിന്റെ നേതാവിനെ പള്ളി ഹാളിൽ മരിച്ച നിലയിൽ കണ്ടെത്തി.',
             en='കരോൾ രാത്രി, *പള്ളി ഹാളിൽ* നേതാവ് *മരിച്ച* നിലയിൽ!'),
        dict(id='c3', scene='police', talking=True, ml='പോലീസ് കരോൾ സംഘത്തിലെ മൂന്നു പേരെ ചോദ്യം ചെയ്തു.', en='പോലീസ് *മൂന്നു പേരെ* ചോദ്യം ചെയ്തു'),
        dict(id='c4', scene='rule', truth_label=TL, lies_label=LL, truth=True, truth_dt=0.5, lies=True, lies_dt=1.9,
             ml='ഇവരിൽ ഒരാൾ മാത്രം സത്യം പറയുന്നു. രണ്ടുപേരും കള്ളം പറയുന്നു.', en='*ഒരാൾ* മാത്രം *സത്യം,* *രണ്ടുപേർ* കള്ളം!'),
        dict(id='c5', scene='solo', who=0, role='കീബോർഡ് വാദകൻ', pose='point', mood='angry', bubble='ഷിന്റോയാണ് കൊന്നത്!', bubble_col='#e8283c', spk=MAN,
             ml='കീബോർഡ് വായിക്കുന്ന ജേക്കബ് പറഞ്ഞു, | ഷിന്റോയാണ് കൊന്നത്!', en='കീബോർഡ് *ജേക്കബ്:* "*ഷിന്റോയാണ്* കൊന്നത്!"'),
        dict(id='c6', scene='solo', who=1, role='ഗായിക', pose='point', mood='sus', bubble='ജേക്കബ് കള്ളം പറയുന്നു!', spk=WOMAN,
             ml='ഗായിക മേഴ്സി പറഞ്ഞു, | ജേക്കബ് കള്ളം പറയുകയാണ്.', en='ഗായിക *മേഴ്സി:* "*ജേക്കബ്* കള്ളം പറയുന്നു"'),
        dict(id='c7', scene='solo', who=2, role='സാന്താക്ലോസ്', pose='chest', mood='sus', bubble='മേഴ്സി കൊന്നിട്ടില്ല!', spk=MAN,
             ml='സാന്താക്ലോസ് വേഷമിട്ട ഷിന്റോ പറഞ്ഞു, | മേഴ്സി കൊന്നിട്ടില്ല.', en='സാന്താ *ഷിന്റോ:* "*മേഴ്സി* കൊന്നിട്ടില്ല"'),
        dict(id='c8', scene='summary', rule_label=RULE, pre=0.4, ml='എല്ലാവരും സാന്താക്ലോസിനെ സംശയിക്കും. പക്ഷേ, സൂക്ഷിച്ചു നോക്കൂ!', en='എല്ലാവരും *സാന്തയെ* സംശയിക്കും! *സൂക്ഷിച്ചു* നോക്കൂ!'),
        dict(id='c9', scene='summary', rule_label=RULE, pre=0.3, ml='ഒരാൾ മാത്രം സത്യം. ഒരാൾ മാത്രം കൊലയാളി. ആരാണത്?', en='ഒരാൾ മാത്രം *സത്യം.* ആരാണ് *കൊലയാളി?*'),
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
    tl, a2 = wd.build(CASE, '/home/claude/pz/out', 'KP_Christmas_Carol_Mystery_Mini', stills='stills' in sys.argv)
    print('TOTAL', round(tl.end, 1), 'ANSWER', a2)
