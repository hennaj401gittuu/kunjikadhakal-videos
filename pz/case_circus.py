"""Thalassery circus whodunit (Kandupidi 6:30 PM Short, 17 Dec 2026). ALL on-screen text Malayalam.
1 LIE case with a FALSE CONFESSION: Sugunan (clown) "I did it!" / Deepa (trapeze artist) "David didn't do it" / David (magician) "Deepa is telling the truth".
Deepa and David stand or fall together, only ONE lies -> the clown's confession is the lie -> not Sugunan, not David -> ANSWER: Deepa.
Reuses every Malayalam patch from case_kathakali.py. New: flat() location 'circus' (striped big top at night), suspect caps 'clown' and
'magician', and spoken suspect lines in the character's own voice ('narration | character line' in ml + spk on the beat)."""
import sys, math, random, os, hashlib, subprocess
sys.path.insert(0, '/home/claude/pz')
import case_kathakali as K
import mltext, cairo
import numpy as np, soundfile as sf
import wd, pz
from wd import W, H, FLOOR, text, rrect, hexc, fill_stroke, prog, clamp, OUT

# ------------------------------------------------ 'narrator part | character part' -> one wav, two voices
MAN, WOMAN = ('male', 1.0, 0.94), ('female', 1.06, 0.95)
_voice = pz.voice
SPLIT = {}                                   # ml text -> seconds at which the character starts talking
CHAR = {}                                    # ml text -> voice of the character
def voice2(text_, spk=pz.NARR):
    if '|' not in text_: return _voice(text_, spk)
    a, b = [s.strip() for s in text_.split('|')]
    pa, pb = _voice(a, pz.NARR), _voice(b, CHAR[text_])
    ya, sr = sf.read(pa); yb, _ = sf.read(pb); gap = np.zeros(int(0.18*sr))
    out = pb.replace('.wav', '_' + hashlib.md5(text_.encode()).hexdigest()[:6] + '.mix.wav')
    sf.write(out, np.concatenate([ya, gap, yb]), sr); SPLIT[text_] = len(ya)/sr + 0.18
    return out
pz.voice = voice2

# ------------------------------------------------ clown + magician
_suspect = wd.suspect
def suspect(ctx, x, y, s, robe, t=0.0, pose='down', talk=0.0, cap=None, stache=True, mood='neutral', look=0.0, badge=True, hair='#1b1410'):
    if cap in ('bun', 'clown'): stache = False
    _suspect(ctx, x, y, s, robe, t, pose, talk, None if cap in ('clown', 'magician') else cap, stache, mood, look,
             badge and cap not in ('clown', 'magician', 'bun'), hair)
    if cap not in ('clown', 'magician'): return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(0, 3*math.sin(t*2.2 + x*0.01)); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    hy = -400
    if cap == 'clown':
        for sx in (-1, 1):                    # curly orange side wig
            for (dx, dy, r) in ((62, -34, 26), (78, -4, 28), (66, 26, 22)):
                ctx.arc(sx*dx, hy + dy, r, 0, 2*math.pi); fill_stroke(ctx, '#ff7a1e', 4)
        ctx.move_to(-46, hy-46); ctx.line_to(6, hy-158); ctx.line_to(46, hy-46); ctx.curve_to(20, hy-34, -20, hy-34, -46, hy-46); ctx.close_path(); fill_stroke(ctx, '#2d6bff', 5)
        for (dx, dy) in ((-8, -70), (16, -66), (6, -108)): ctx.arc(dx, hy+dy, 8, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
        ctx.arc(6, hy-160, 15, 0, 2*math.pi); fill_stroke(ctx, '#ff3b4e', 4)
        for ex in (-40, 40): ctx.arc(ex, hy+26, 13, 0, 2*math.pi); ctx.set_source_rgba(1, 0.4, 0.45, 0.55); ctx.fill()
        ctx.arc(0, hy+16, 17, 0, 2*math.pi); fill_stroke(ctx, '#ff2233', 4)
        ctx.arc(-5, hy+10, 5, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()
        for k in range(7):                    # ruffled collar
            a = math.pi*(0.08 + 0.84*k/6); ctx.arc(74*math.cos(a), -342 + 26*math.sin(a), 19, 0, 2*math.pi); fill_stroke(ctx, '#ffffff' if k % 2 else '#ffd23f', 4)
        for k, yy in enumerate((-250, -190, -130)): ctx.arc(0, yy, 16, 0, 2*math.pi); fill_stroke(ctx, ('#ff3b4e', '#2d6bff', '#2fbf4f')[k], 4)
    else:
        ctx.save(); ctx.translate(0, hy-44); ctx.scale(1, 0.24); ctx.arc(0, 0, 92, 0, 2*math.pi); ctx.restore(); fill_stroke(ctx, '#15151f', 5)
        ctx.move_to(-54, hy-48); ctx.line_to(-60, hy-152); ctx.curve_to(-30, hy-166, 30, hy-166, 60, hy-152); ctx.line_to(54, hy-48); ctx.curve_to(26, hy-36, -26, hy-36, -54, hy-48); ctx.close_path(); fill_stroke(ctx, '#20202e', 5)
        ctx.move_to(-55, hy-56); ctx.curve_to(-26, hy-44, 26, hy-44, 55, hy-56); ctx.line_to(57, hy-82); ctx.curve_to(26, hy-70, -26, hy-70, -57, hy-82); ctx.close_path(); ctx.set_source_rgba(*hexc('#d6262f')); ctx.fill()
        for sg in (-1, 1): ctx.move_to(0, -322); ctx.line_to(sg*34, -342); ctx.line_to(sg*34, -302); ctx.close_path(); fill_stroke(ctx, '#d6262f', 4)
        ctx.arc(0, -322, 9, 0, 2*math.pi); fill_stroke(ctx, '#ffd23f', 3)
        for yy in (-260, -210, -160): ctx.arc(0, yy, 8, 0, 2*math.pi); fill_stroke(ctx, '#ffd23f', 3)
    ctx.restore()
wd.suspect = suspect

# ------------------------------------------------ solo: bubble + mouth start with the character's own voice
def solo(ctx, t, s, c, beat_t0, t1, idx):
    wd.backdrop(ctx, t, cone=True, lamp_x=W/2)
    ts = beat_t0 + SPLIT.get(s['ml'], 0.35)
    talk = clamp(abs(math.sin(t*13))*0.9) if ts < t < t1 - 0.08 else 0.0
    pose = s.get('pose', 'point') if t >= ts - 0.15 else 'down'
    suspect(ctx, W/2-20, FLOOR+20, 1.25, c['robe'], t, pose=pose, talk=talk, cap=c.get('cap'), stache=c.get('stache', True),
            mood=s.get('mood', 'angry'), look=0.6 if pose == 'point' else 0)
    wd.namebox(ctx, W/2-20, FLOOR+100, c['name'], 46)
    wd.pill(ctx, W/2-20, FLOOR-870, 560, 84, '#2a3566', s['role'], tcol='#ffffff', size=46, p=prog(t, beat_t0 + 0.1, 0.3) if t < ts else 0)
    wd.bubble(ctx, W/2+60, FLOOR-805, s['bubble'], col=s.get('bubble_col', '#1a1a1a'), size=62, p=prog(t, ts - 0.1, 0.3), tail=-1)
wd.solo = solo

# ------------------------------------------------ the circus ground at night
def star(ctx, x, y, r, col):
    ctx.new_path()
    for k in range(10):
        a = -math.pi/2 + k*math.pi/5; q = r if k % 2 == 0 else r*0.42
        ctx.line_to(x + q*math.cos(a), y + q*math.sin(a))
    ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill()

def circus(ctx, t, s):
    g = cairo.LinearGradient(0, 0, 0, 1250); g.add_color_stop_rgba(0, *hexc('#080b22')); g.add_color_stop_rgba(0.6, *hexc('#24185a')); g.add_color_stop_rgba(1, *hexc('#6a2a64'))
    ctx.set_source(g); ctx.paint()
    rnd = random.Random(12)
    for k in range(80):
        x, y = rnd.uniform(0, W), rnd.uniform(370, 900); ctx.set_source_rgba(1, 1, 1, 0.3 + 0.3*math.sin(t*3 + k)); ctx.arc(x, y, rnd.uniform(1.2, 3), 0, 2*math.pi); ctx.fill()
    cx, base = 540, 1250
    for sg, x0 in ((-1, 170), (1, 910)):       # sweeping search lights
        a = -math.pi/2 + sg*(0.28 + 0.22*math.sin(t*1.1 + sg)); L = 1000
        ctx.move_to(x0, base); ctx.line_to(x0 + L*math.cos(a - 0.07), base + L*math.sin(a - 0.07)); ctx.line_to(x0 + L*math.cos(a + 0.07), base + L*math.sin(a + 0.07)); ctx.close_path()
        lg = cairo.RadialGradient(x0, base, 10, x0, base, L); lg.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.42); lg.add_color_stop_rgba(1, 1, 0.95, 0.75, 0)
        ctx.set_source(lg); ctx.fill()
    # giant wheel behind the tent
    wx, wy, wr = 905, 840, 165
    ctx.set_source_rgba(*hexc('#191238')); ctx.set_line_width(12); ctx.move_to(wx, wy); ctx.line_to(wx-90, base); ctx.move_to(wx, wy); ctx.line_to(wx+90, base); ctx.stroke()
    ctx.set_source_rgba(*hexc('#8a6ad0')); ctx.set_line_width(6); ctx.arc(wx, wy, wr, 0, 2*math.pi); ctx.stroke(); ctx.arc(wx, wy, wr*0.8, 0, 2*math.pi); ctx.set_line_width(3); ctx.stroke()
    for k in range(10):
        a = t*0.25 + k*math.pi/5; px, py = wx + wr*math.cos(a), wy + wr*math.sin(a)
        ctx.set_source_rgba(*hexc('#8a6ad0')); ctx.set_line_width(3); ctx.move_to(wx, wy); ctx.line_to(px, py); ctx.stroke()
        rrect(ctx, px-15, py, 30, 24, 6); fill_stroke(ctx, ('#ff5a6a', '#ffd23f', '#3bd0c0')[k % 3], 3)
        ctx.arc(px, py, 6, 0, 2*math.pi); ctx.set_source_rgba(1, 0.9, 0.5, 0.6 + 0.4*math.sin(t*8 + k)); ctx.fill()
    # small side tent
    ctx.move_to(40, base); ctx.line_to(60, 1090); ctx.line_to(250, 1090); ctx.line_to(270, base); ctx.close_path(); fill_stroke(ctx, '#1f7a8a', 5)
    ctx.move_to(30, 1095); ctx.line_to(155, 985); ctx.line_to(280, 1095); ctx.close_path(); fill_stroke(ctx, '#2aa0b0', 5)
    # big top: scalloped eave, curved striped roof, striped wall
    eave, wl, wr_ = 1000, 170, 910
    n = 12
    for i in range(n):                         # wall stripes
        a, b = wl + (wr_-wl)*i/n, wl + (wr_-wl)*(i+1)/n
        ctx.rectangle(a, eave, b-a+1, base-eave); ctx.set_source_rgba(*hexc('#c8242f' if i % 2 == 0 else '#f6ead2')); ctx.fill()
    sh = cairo.LinearGradient(wl, 0, wr_, 0); sh.add_color_stop_rgba(0, 0, 0, 0.1, 0.45); sh.add_color_stop_rgba(0.35, 0, 0, 0, 0.0); sh.add_color_stop_rgba(0.65, 0, 0, 0, 0); sh.add_color_stop_rgba(1, 0, 0, 0.1, 0.55)
    ctx.rectangle(wl, eave, wr_-wl, base-eave); ctx.set_source(sh); ctx.fill_preserve(); ctx.set_source_rgba(*OUT); ctx.set_line_width(5); ctx.stroke()
    top, tw = 660, 34; rl, rr = wl-50, wr_+50
    def edge(u):                               # roof seam from the crown to the eave
        x0 = cx - tw + 2*tw*u; x1 = rl + (rr-rl)*u
        return x0, x1
    for i in range(n):
        a0, a1 = edge(i/n); b0, b1 = edge((i+1)/n)
        ctx.move_to(a0, top); ctx.curve_to(a0 + (a1-a0)*0.2, top+190, a0 + (a1-a0)*0.6, eave-70, a1, eave)
        ctx.curve_to(a1, eave+46, b1, eave+46, b1, eave); ctx.curve_to(b0 + (b1-b0)*0.6, eave-70, b0 + (b1-b0)*0.2, top+190, b0, top); ctx.close_path()
        ctx.set_source_rgba(*hexc('#e02c3a' if i % 2 == 0 else '#fff4dc')); ctx.fill_preserve(); ctx.set_source_rgba(*OUT); ctx.set_line_width(3); ctx.stroke()
    # flags on the crown
    ctx.set_source_rgba(*hexc('#d8c8a0')); ctx.set_line_width(8); ctx.move_to(cx, top); ctx.line_to(cx, top-130); ctx.stroke()
    wv = 10*math.sin(t*6); ctx.move_to(cx+4, top-130); ctx.curve_to(cx+40, top-150+wv, cx+70, top-100-wv, cx+112, top-112+wv); ctx.line_to(cx+4, top-70); ctx.close_path(); fill_stroke(ctx, '#ffd23f', 4)
    # festoon bulbs
    for (xa, ya, xb, yb) in ((cx, top-20, 20, 900), (cx, top-20, 1060, 1010)):
        px = []
        for k in range(15):
            u = k/14; px.append((xa + (xb-xa)*u, ya + (yb-ya)*u + 70*math.sin(math.pi*u)))
        ctx.move_to(*px[0]); [ctx.line_to(*q) for q in px[1:]]; ctx.set_source_rgba(0, 0, 0, 0.7); ctx.set_line_width(3); ctx.stroke()
        for k, (x, y) in enumerate(px):
            on = 0.45 + 0.55*(0.5 + 0.5*math.sin(t*7 + k*1.3))
            rg = cairo.RadialGradient(x, y+8, 1, x, y+8, 24); rg.add_color_stop_rgba(0, 1, 0.85, 0.4, 0.9*on); rg.add_color_stop_rgba(1, 1, 0.8, 0.3, 0); ctx.set_source(rg); ctx.arc(x, y+8, 24, 0, 2*math.pi); ctx.fill()
            ctx.arc(x, y+8, 7, 0, 2*math.pi); ctx.set_source_rgba(*hexc(('#fff2b0', '#ff9a9a', '#9ae8ff')[k % 3])); ctx.fill()
    # entrance with blood-red light
    a = 0.7 + 0.3*math.sin(t*6)
    ctx.move_to(cx-110, base); ctx.curve_to(cx-110, base-120, cx-50, base-180, cx, base-185); ctx.curve_to(cx+50, base-180, cx+110, base-120, cx+110, base); ctx.close_path()
    ctx.set_source_rgba(*hexc('#1a0610')); ctx.fill_preserve(); ctx.save(); ctx.clip()
    rg = cairo.RadialGradient(cx, base-30, 10, cx, base-30, 190); rg.add_color_stop_rgba(0, 1, 0.16, 0.12, 0.95*a); rg.add_color_stop_rgba(1, 0.5, 0, 0, 0.25); ctx.set_source(rg); ctx.paint()
    ctx.set_source_rgba(0, 0, 0, 0.6); ctx.set_line_width(4); sw = 16*math.sin(t*1.6)   # empty swinging trapeze
    ctx.move_to(cx-28, base-185); ctx.line_to(cx-28+sw, base-85); ctx.move_to(cx+28, base-185); ctx.line_to(cx+28+sw, base-85); ctx.stroke()
    ctx.set_line_width(9); ctx.move_to(cx-38+sw, base-85); ctx.line_to(cx+38+sw, base-85); ctx.stroke(); ctx.restore()
    for sg in (-1, 1):                         # tied curtains
        ctx.move_to(cx, base-192); ctx.curve_to(cx+sg*40, base-150, cx+sg*70, base-110, cx+sg*96, base-70); ctx.line_to(cx+sg*90, base); ctx.line_to(cx+sg*135, base); ctx.curve_to(cx+sg*140, base-120, cx+sg*80, base-190, cx, base-192); ctx.close_path(); fill_stroke(ctx, '#e8a41c', 4)
    # name board over the entrance
    rrect(ctx, cx-215, eave+2-40, 430, 100, 18); fill_stroke(ctx, '#1a2260', 6); ctx.set_source_rgba(1, 0.82, 0.25, 0.9); ctx.set_line_width(4); rrect(ctx, cx-204, eave-27, 408, 78, 12); ctx.stroke()
    text(ctx, 'മിന്നാമിന്നി സർക്കസ്', cx, eave+25, 37, '#ffd23f')
    for sg in (-1, 1): star(ctx, cx+sg*245, eave+14, 24, '#ffd23f')
    # ground
    g = cairo.LinearGradient(0, base, 0, H); g.add_color_stop_rgba(0, *hexc('#3a2230')); g.add_color_stop_rgba(1, *hexc('#120c18')); ctx.rectangle(0, base, W, H); ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.translate(cx, base+10); ctx.scale(1, 0.22); rg = cairo.RadialGradient(0, 0, 10, 0, 0, 420); rg.add_color_stop_rgba(0, 1, 0.15, 0.12, 0.55*a); rg.add_color_stop_rgba(1, 1, 0, 0, 0); ctx.set_source(rg); ctx.arc(0, 0, 420, 0, 2*math.pi); ctx.fill(); ctx.restore()
    # ball + podium
    ctx.arc(950, base-28, 50, 0, 2*math.pi); fill_stroke(ctx, '#ffd23f', 5)
    ctx.save(); ctx.arc(950, base-28, 47, 0, 2*math.pi); ctx.clip()
    for k in range(3): ctx.move_to(950, base-28); ctx.arc(950, base-28, 50, t*0.3 + k*2*math.pi/3, t*0.3 + k*2*math.pi/3 + math.pi/3); ctx.close_path(); ctx.set_source_rgba(*hexc('#e02c3a')); ctx.fill()
    ctx.restore()
    # place sign
    rrect(ctx, 250, 1310, 580, 180, 16); fill_stroke(ctx, '#f2e6c8', 6)
    text(ctx, 'തലശ്ശേരി', 540, 1380, 66, '#8a1a1e')
    rrect(ctx, 330, 1406, 420, 60, 10); ctx.set_source_rgba(*hexc('#8a1a1e')); ctx.fill()
    text(ctx, 'രാത്രി 11 മണി', 540, 1450, 40, '#ffffff')
    K.tape(ctx, 1640, -0.04, t)

_flat = wd.flat
wd.flat = lambda ctx, t, s: circus(ctx, t, s) if s.get('place') == 'circus' else _flat(ctx, t, s)

TL, LL = '2 സത്യം ✓', '1 കള്ളം ✕'
RULE = 'ഒരാൾ മാത്രം കള്ളം പറയുന്നു'
CASE = dict(
    n_true=2,
    suspects=[
        dict(name='സുഗുണൻ', robe='#7a3ad0', stmt=('did', 'Sugunan'), short='"ഞാനാണ് കൊന്നത്."', mood='sus', cap='clown', stache=False, key='Sugunan'),
        dict(name='ദീപ', robe='#d02a78', stmt=('not', 'David'), short='"ഡേവിഡ് കൊന്നിട്ടില്ല."', mood='sus', cap='bun', stache=False, key='Deepa'),
        dict(name='ഡേവിഡ്', robe='#2b2b44', stmt=('honest', 'Deepa'), short='"ദീപ പറഞ്ഞത് സത്യമാണ്."', mood='sus', cap='magician', stache=True, key='David'),
    ],
    beats=[
        dict(id='c1', scene='lineup', fail='99% തോൽക്കും', ml='ആരാണ് കൊലയാളി? തൊണ്ണൂറ്റൊമ്പത് ശതമാനം പേരും ഇത് തെറ്റിക്കും!',
             en='ആരാണ് *കൊലയാളി?* *99%* പേരും തെറ്റിക്കും!'),
        dict(id='c2', scene='place', place='circus', ml='തലശ്ശേരിയിലെ ഒരു സർക്കസ് കൂടാരം. രാത്രി കളി കഴിഞ്ഞപ്പോൾ, സർക്കസ് ഉടമയെ കൂടാരത്തിൽ മരിച്ച നിലയിൽ കണ്ടെത്തി.',
             en='സർക്കസ് *കൂടാരത്തിൽ* ഉടമ *മരിച്ച* നിലയിൽ!'),
        dict(id='c3', scene='police', talking=True, ml='പോലീസ് അവിടെയുണ്ടായിരുന്ന മൂന്നു പേരെ ചോദ്യം ചെയ്തു.', en='പോലീസ് *മൂന്നു പേരെ* ചോദ്യം ചെയ്തു'),
        dict(id='c4', scene='rule', truth_label=TL, lies_label=LL, truth=True, truth_dt=0.5, lies=True, lies_dt=1.9,
             ml='ഇവരിൽ രണ്ടുപേർ സത്യം പറയുന്നു. ഒരാൾ മാത്രം കള്ളം പറയുന്നു.', en='*രണ്ടുപേർ* സത്യം, *ഒരാൾ* മാത്രം *കള്ളം!*'),
        dict(id='c5', scene='solo', who=0, role='കോമാളി', pose='chest', mood='scared', bubble='ഞാനാണ് കൊന്നത്!', bubble_col='#e8283c', spk=MAN,
             ml='കോമാളി സുഗുണൻ പറഞ്ഞു, | ഞാനാണ് കൊന്നത്!', en='കോമാളി *സുഗുണൻ:* "*ഞാനാണ്* കൊന്നത്!"'),
        dict(id='c6', scene='solo', who=1, role='ഊഞ്ഞാൽ അഭ്യാസി', pose='shrug', mood='sus', bubble='ഡേവിഡ് കൊന്നിട്ടില്ല!', spk=WOMAN,
             ml='ഊഞ്ഞാൽ അഭ്യാസി ദീപ പറഞ്ഞു, | ഡേവിഡ് കൊന്നിട്ടില്ല.', en='ഊഞ്ഞാൽ അഭ്യാസി *ദീപ:* "*ഡേവിഡ്* കൊന്നിട്ടില്ല"'),
        dict(id='c7', scene='solo', who=2, role='മാന്ത്രികൻ', pose='chest', mood='sus', bubble='ദീപ പറഞ്ഞത് സത്യമാണ്!', spk=MAN,
             ml='മാന്ത്രികൻ ഡേവിഡ് പറഞ്ഞു, | ദീപ പറഞ്ഞത് സത്യമാണ്.', en='മാന്ത്രികൻ *ഡേവിഡ്:* "ദീപ പറഞ്ഞത് *സത്യമാണ്*"'),
        dict(id='c8', scene='summary', rule_label=RULE, pre=0.4, ml='കോമാളി കുറ്റം സമ്മതിച്ചു. പക്ഷേ, അത് സത്യമാണോ?', en='കോമാളി *കുറ്റം സമ്മതിച്ചു!* അത് *സത്യമാണോ?*'),
        dict(id='c9', scene='summary', rule_label=RULE, pre=0.3, ml='ഒരാൾ മാത്രം കള്ളം. ഒരാൾ മാത്രം കൊലയാളി. ആരാണത്?', en='ഒരാൾ മാത്രം *കള്ളം.* ആരാണ് *കൊലയാളി?*'),
        dict(id='c10', scene='summary', rule_label=RULE, typing=True, follow=True, type_dt=0.3,
             ml='ഉത്തരം കമന്റ് ചെയ്യൂ. കൂടുതൽ രഹസ്യങ്ങൾക്ക് ഫോളോ ചെയ്യൂ!', en='*ഉത്തരം* കമന്റ് ചെയ്യൂ! *ഫോളോ* ചെയ്യൂ!', post=1.5),
    ])
for b in CASE['beats']:
    if 'spk' in b: CHAR[b['ml']] = b['spk']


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
    tl, a2 = wd.build(CASE, '/home/claude/pz/out', 'KP_Circus_Tent_Mystery_Mini', stills='stills' in sys.argv)
    print('TOTAL', round(tl.end, 1), 'ANSWER', a2)
