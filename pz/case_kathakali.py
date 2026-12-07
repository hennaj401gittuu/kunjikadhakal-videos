"""Kathakali green-room whodunit (Kandupidi 6:30 PM Short, 7 Dec 2026). ALL on-screen text Malayalam (mlpatch + mltext).
1 TRUTH case: Narayanan "Radhika didn't do it" / Krishnankutty "Narayanan did it" / Radhika "Krishnankutty is lying".
New flat() location 'kathakali' (Cheruthuruthy koothambalam at night: tiered roofs, big kalivilakku lamp, coloured
thirasheela curtain, chenda, ANIYARA green room with red window)."""
import sys, math, random
sys.path.insert(0, '/home/claude/pz')
import mlpatch                       # FIRST: Malayalam-safe wd.text
import mltext, cairo
import wd
from wd import W, H, FLOOR, text, text_w, pill, rrect, hexc, back, prog, clamp, mini_icon, fill_stroke, OUT

# ---------------------------------------------------------------- Malayalam caption (chunks of 1-3 words, *yellow*)
def caption(ctx, s, t, t0, t1, y=230, size=80, maxw=980):
    if not s: return
    f, lines = mltext.layout(s, size, maxw, 2)
    words = []
    for li, ln in enumerate(lines):
        for w_ in ln.split(' '): words.append((li, w_))
    n = len(words); chunks = []; i = 0
    while i < n:
        k = 3 if len(words[i][1]) < 7 else 2
        chunks.append(list(range(i, min(n, i+k)))); i += k
    dur = max(0.5, (t1 - t0)*0.9); shown = 0
    for ci, ch in enumerate(chunks):
        if t >= t0 + dur*ci/len(chunks) - 0.05: shown = ch[-1] + 1
    if shown == 0: return
    sz = f.size; lh = sz*1.2
    for li, ln in enumerate(lines):
        vis = [w_ for j, (l2, w_) in enumerate(words) if l2 == li and j < shown]
        if not vis: continue
        full = ln.replace('*', ''); fw = f.getlength(full, language='ml')
        part = ' '.join(vis)
        if part.count('*') % 2: part += '*'
        mltext.draw(ctx, part, W/2 - fw/2, y + li*lh, sz, color=(1, 1, 1), stroke=(0.03, 0.04, 0.1), hi=(1, 0.84, 0.25),
                    anchor='left', max_w=None, stroke_w=max(5, sz*0.11))
wd.caption = caption

# ---------------------------------------------------------------- crime tape in Malayalam
_tape = wd.tape
def tape(ctx, y, ang=-0.05, t=0.0, label='കുറ്റകൃത്യ സ്ഥലം'):
    ctx.save(); ctx.translate(W/2, y); ctx.rotate(ang)
    ctx.rectangle(-W, -30, 2*W, 60); ctx.set_source_rgba(*hexc('#ffd400')); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.85); ctx.rectangle(-W, -30, 2*W, 4); ctx.fill(); ctx.rectangle(-W, 26, 2*W, 4); ctx.fill()
    off = (t*40) % 380; x = -W - 380 + off
    while x < W:
        text(ctx, label + '  ×', x, 11, 30, '#111111', align='l'); x += 380
    ctx.restore()
wd.tape = tape

# ---------------------------------------------------------------- Kathakali night location
_flat = wd.flat
def lamp(ctx, x, y, s, t):
    """bell-metal kalivilakku with flames"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rg = cairo.RadialGradient(0, -330, 10, 0, -330, 520); rg.add_color_stop_rgba(0, 1, 0.75, 0.3, 0.55); rg.add_color_stop_rgba(1, 1, 0.5, 0.1, 0)
    ctx.set_source(rg); ctx.arc(0, -330, 520, 0, 2*math.pi); ctx.fill()
    g = cairo.LinearGradient(-80, 0, 80, 0); g.add_color_stop_rgba(0, *hexc('#8a5a14')); g.add_color_stop_rgba(0.45, *hexc('#f2c45a')); g.add_color_stop_rgba(1, *hexc('#7a4c10'))
    ctx.move_to(-90, 0); ctx.curve_to(-90, -40, -30, -50, -24, -70); ctx.line_to(-14, -280); ctx.line_to(14, -280); ctx.line_to(24, -70)
    ctx.curve_to(30, -50, 90, -40, 90, 0); ctx.close_path(); ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(*OUT); ctx.set_line_width(4); ctx.stroke()
    for yy in (-120, -200): ctx.save(); ctx.translate(0, yy); ctx.scale(1, 0.35); ctx.arc(0, 0, 30, 0, 2*math.pi); ctx.restore(); ctx.set_source(g); ctx.fill()
    ctx.move_to(-110, -300); ctx.curve_to(-90, -260, 90, -260, 110, -300); ctx.close_path(); ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(*OUT); ctx.stroke()
    for k, fx in enumerate((-80, -40, 40, 80, 0)):
        fl = 1 + 0.15*math.sin(t*11 + k*1.7); fy = -300 if fx else -330
        ctx.save(); ctx.translate(fx, fy); ctx.scale(1, fl)
        ctx.move_to(0, -62); ctx.curve_to(22, -30, 18, 0, 0, 0); ctx.curve_to(-18, 0, -22, -30, 0, -62); ctx.set_source_rgba(1, 0.62, 0.12, 0.95); ctx.fill()
        ctx.move_to(0, -38); ctx.curve_to(10, -20, 8, 0, 0, 0); ctx.curve_to(-8, 0, -10, -20, 0, -38); ctx.set_source_rgba(1, 0.95, 0.6, 1); ctx.fill()
        ctx.restore()
    ctx.restore()

def kathakali(ctx, t, s):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, *hexc('#0a0f24')); g.add_color_stop_rgba(1, *hexc('#24183e'))
    ctx.set_source(g); ctx.paint()
    rnd = random.Random(5)
    for k in range(80):
        x, y = rnd.uniform(0, W), rnd.uniform(380, 900); a = 0.35 + 0.35*math.sin(t*3 + k)
        ctx.set_source_rgba(1, 1, 1, a); ctx.arc(x, y, rnd.uniform(1.5, 3.2), 0, 2*math.pi); ctx.fill()
    ctx.set_source_rgba(1, 0.97, 0.85, 0.95); ctx.arc(900, 520, 62, 0, 2*math.pi); ctx.fill()
    ctx.set_source_rgba(*hexc('#0a0f24')); ctx.arc(872, 506, 56, 0, 2*math.pi); ctx.fill()
    # palms
    ctx.set_source_rgba(*hexc('#090c1c'))
    for px, ph in ((60, 760), (1010, 800), (190, 860)):
        ctx.move_to(px, 1200); ctx.curve_to(px+10, 1050, px+20, ph+80, px+30, ph); ctx.set_line_width(14); ctx.stroke()
        for kk in range(7):
            a = -math.pi/2 + (kk-3)*0.55; ctx.move_to(px+30, ph); ctx.curve_to(px+30+math.cos(a)*60, ph+math.sin(a)*60-20, px+30+math.cos(a)*120, ph+math.sin(a)*120+20, px+30+math.cos(a)*140, ph+math.sin(a)*120+60)
            ctx.set_line_width(10); ctx.stroke()
    # koothambalam (temple theatre): tiered copper roofs over a long hall
    cx = 470; base = 1250
    ctx.rectangle(cx-330, base-250, 660, 250); fill_stroke(ctx, '#3a2a22', 5)
    for k in range(9):
        ctx.rectangle(cx-300+k*70, base-230, 26, 230); ctx.set_source_rgba(*hexc('#5a3e2c')); ctx.fill()
    for (yy, hw, hh, col) in ((base-250, 420, 120, '#6b3a1e'), (base-370, 300, 110, '#7a4424'), (base-480, 170, 100, '#8a4e2a')):
        ctx.move_to(cx-hw, yy); ctx.line_to(cx-hw*0.62, yy-hh); ctx.line_to(cx+hw*0.62, yy-hh); ctx.line_to(cx+hw, yy); ctx.close_path(); fill_stroke(ctx, col, 5)
        ctx.set_source_rgba(1, 0.8, 0.4, 0.25); ctx.set_line_width(3)
        for j in range(1, 6): ctx.move_to(cx-hw+j*hw*0.06, yy-j*hh/6); ctx.line_to(cx+hw-j*hw*0.06, yy-j*hh/6); ctx.stroke()
    ctx.move_to(cx, base-580); ctx.line_to(cx-14, base-540); ctx.line_to(cx+14, base-540); ctx.close_path(); fill_stroke(ctx, '#e0a83a', 3)
    # stage opening: curtain + lamp glow inside
    sx0, sx1, sy0 = cx-230, cx+230, base-220
    ctx.rectangle(sx0, sy0, sx1-sx0, 220); ctx.set_source_rgba(*hexc('#2a1606')); ctx.fill()
    rg = cairo.RadialGradient(cx, base-60, 10, cx, base-60, 300); rg.add_color_stop_rgba(0, 1, 0.65, 0.2, 0.6); rg.add_color_stop_rgba(1, 1, 0.4, 0, 0)
    ctx.set_source(rg); ctx.rectangle(sx0, sy0, sx1-sx0, 220); ctx.fill()
    # thirasheela curtain held by two men (only hands/poles shown): coloured stripes, wavy top
    wv = 6*math.sin(t*2)
    ctx.save(); ctx.rectangle(sx0+40, sy0+40, sx1-sx0-80, 175); ctx.clip()
    for k, col in enumerate(('#d6262f', '#f2b51c', '#1f8a4c', '#2a56c8', '#f2b51c', '#d6262f')):
        ctx.rectangle(sx0+40, sy0+50+k*30+wv, sx1-sx0-80, 30); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ctx.restore()
    for pxx in (sx0+40, sx1-40):
        ctx.rectangle(pxx-5, sy0+20, 10, 200); ctx.set_source_rgba(*hexc('#c9a26b')); ctx.fill()
    lamp(ctx, cx, base+60, 0.55, t)
    # ground
    ctx.rectangle(0, base, W, H); ctx.set_source_rgba(*hexc('#1a1410')); ctx.fill()
    # green room hut (aniyara) on the right with one red window
    hx0, hx1, ht = 760, 1050, 960
    ctx.rectangle(hx0, ht+60, hx1-hx0, base-ht-60); fill_stroke(ctx, '#4a3a2a', 5)
    ctx.move_to(hx0-30, ht+70); ctx.line_to((hx0+hx1)/2, ht-40); ctx.line_to(hx1+30, ht+70); ctx.close_path(); fill_stroke(ctx, '#2a3a24', 5)
    for j in range(6):
        ctx.move_to(hx0-20+j*10, ht+60-j*18); ctx.line_to(hx1+20-j*10, ht+60-j*18); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(3); ctx.stroke()
    a = 0.75 + 0.25*math.sin(t*6)
    rrect(ctx, hx0+40, ht+120, 100, 90, 8); ctx.set_source_rgba(*hexc('#ff2a2a', a)); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.6); ctx.set_line_width(4); ctx.move_to(hx0+90, ht+120); ctx.line_to(hx0+90, ht+210); ctx.stroke()
    rg = cairo.RadialGradient(hx0+90, ht+165, 10, hx0+90, ht+165, 280); rg.add_color_stop_rgba(0, 1, 0.1, 0.1, 0.42*a); rg.add_color_stop_rgba(1, 1, 0, 0, 0)
    ctx.set_source(rg); ctx.paint()
    rrect(ctx, hx0+170, ht+130, 90, base-ht-130, 6); fill_stroke(ctx, '#2a1c12', 4)
    rrect(ctx, hx0+40, ht+70, 210, 46, 8); fill_stroke(ctx, '#141826', 3)
    text(ctx, 'അണിയറ', hx0+145, ht+105, 34, '#ffd23f')
    # chenda drum leaning by the hut
    ctx.save(); ctx.translate(705, base-10); ctx.rotate(-0.12)
    ctx.rectangle(-40, -150, 80, 150); fill_stroke(ctx, '#a0602a', 4)
    ctx.set_source_rgba(1, 0.9, 0.7, 0.9); ctx.set_line_width(3)
    for j in range(7): ctx.move_to(-40, -150+j*22); ctx.line_to(40, -140+j*22); ctx.stroke()
    ctx.save(); ctx.translate(0, -150); ctx.scale(1, 0.3); ctx.arc(0, 0, 40, 0, 2*math.pi); ctx.restore(); fill_stroke(ctx, '#f2e6c8', 4)
    ctx.restore()
    # place sign
    rrect(ctx, 520, 1300, 520, 180, 16); fill_stroke(ctx, '#f2e6c8', 6)
    text(ctx, 'ചെറുതുരുത്തി', 780, 1380, 56, '#7a1a1a')
    rrect(ctx, 560, 1400, 440, 56, 10); ctx.set_source_rgba(*hexc('#7a1a1a')); ctx.fill()
    text(ctx, 'കഥകളി രാത്രി', 780, 1442, 36, '#ffffff')
    tape(ctx, 1640, -0.04, t)

def flat(ctx, t, s):
    if s.get('place') == 'kathakali': return kathakali(ctx, t, s)
    return _flat(ctx, t, s)
wd.flat = flat

# ---------------------------------------------------------------- summary with Malayalam comment box + CTA
def comment_box(ctx, y, t, t0):
    rrect(ctx, 230, y, 620, 120, 60); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    parts = ['ഉ', 'ഉത്ത', 'ഉത്തരം']
    k = int(clamp((t - t0)/1.0)*len(parts) + 0.0001) if t >= t0 else 0
    s = parts[min(k, 3)-1] if k else ''
    w = 0
    if s:
        w, _ = mltext.draw(ctx, s, 300, y+60, 64, color=(0.08, 0.08, 0.08), stroke=None, anchor='left')
        w -= 8
    if (t*2) % 1 < 0.6:
        ctx.rectangle(300 + w + 6, y+22, 8, 76); ctx.set_source_rgba(*hexc('#e8283c')); ctx.fill()

def summary(ctx, t, s, sus, beat_t0, typing=None, follow=False):
    wd.backdrop(ctx, t, police=False, cone=False, floor=False)
    rg = cairo.RadialGradient(W/2, 1000, 50, W/2, 1000, 800); rg.add_color_stop_rgba(0, *hexc('#3a2a7a', 0.45)); rg.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source(rg); ctx.paint()
    pill(ctx, W/2, 600, 760, 96, '#ffd23f', s.get('rule_label'), tcol='#141414', size=50, p=prog(t, beat_t0, 0.3))
    for i, c in enumerate(sus):
        p = back(prog(t, beat_t0 + 0.15 + i*0.12, 0.3))
        y = 700 + i*175
        if p <= 0: continue
        ctx.save(); ctx.translate(W/2, y+70); ctx.scale(p, p); ctx.translate(-W/2, -(y+70))
        rrect(ctx, 100, y, 880, 145, 18); ctx.set_source_rgba(*hexc('#1d2236')); ctx.fill_preserve()
        ctx.set_source_rgba(1, 1, 1, 0.18); ctx.set_line_width(3); ctx.stroke()
        mini_icon(ctx, 170, y+135, c['robe'], c.get('cap'))
        text(ctx, c['name'], 240, y+55, 38, '#ffd23f', align='l')
        mltext.draw(ctx, c['short'], 240, y+102, 46, color=(1, 1, 1), stroke=None, anchor='left', max_w=720, max_lines=1)
        ctx.restore()
    if typing is not None:
        comment_box(ctx, 1235, t, typing)
    if follow:
        pz_ = 1 + 0.06*math.sin(t*8)
        ctx.save(); ctx.translate(W/2, 1430); ctx.scale(pz_, pz_)
        rrect(ctx, -170, -50, 340, 100, 50); ctx.set_source_rgba(*hexc('#2d6bff')); ctx.fill()
        ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(46)
        xb, yb, w_, h_, xa, ya = ctx.text_extents('+ Follow'); ctx.move_to(-w_/2 - xb, 16); ctx.set_source_rgba(1, 1, 1, 1); ctx.show_text('+ Follow'); ctx.new_path()
        ctx.restore()
        mltext.draw(ctx, 'കൂടുതൽ രഹസ്യങ്ങൾക്ക് ഫോളോ ചെയ്യൂ!', W/2, 1525, 44, color=(0.75, 0.78, 0.88), stroke=None)
wd.summary = summary

# ---------------------------------------------------------------- bigger Malayalam bubble (shrinks to fit)
def bubble(ctx, x, y, s, col='#1a1a1a', size=56, p=1.0, tail=-1):
    if p <= 0: return
    f, lines = mltext.layout(s, size, 760, 2)
    tw = max(f.getlength(l.replace('*', ''), language='ml') for l in lines)
    w = tw + 80; h = f.size*1.25*len(lines) + 50
    x = min(max(x, w/2 + 30), W - w/2 - 30)
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    rrect(ctx, -w/2, -h/2, w, h, 26); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ctx.move_to(tail*30 - 40, h/2-2); ctx.line_to(tail*60 - 40, h/2+38); ctx.line_to(tail*70 - 40, h/2-2); ctx.close_path(); ctx.fill()
    c = hexc(col)
    mltext.draw(ctx, s, 0, 0, size, color=c[:3], stroke=None, max_w=760, max_lines=2)
    ctx.restore()
wd.bubble = bubble


# ---------------------------------------------------------------- lineup: 99% pill above the suspects (bottom 420 px kept clear)
def lineup(ctx, t, s, sus, beat_t0):
    wd.backdrop(ctx, t, cone=False)
    xs = (200, 540, 880)
    for x in xs: wd.spot(ctx, x, 230, a=0.12)
    for i, (x, c) in enumerate(zip(xs, sus)):
        p = back(prog(t, beat_t0 + i*0.12, 0.35))
        ctx.save(); ctx.translate(x, FLOOR); ctx.scale(1, max(p, 1e-3)); ctx.translate(-x, -FLOOR)
        wd.suspect(ctx, x, FLOOR, 0.95, c['robe'], t, cap=c.get('cap'), stache=c.get('stache', True), mood=c.get('mood', 'sus'), look=math.sin(t*1.5+i))
        ctx.restore()
        wd.namebox(ctx, x, FLOOR+70, c['name'], 36)
        wd.qmark(ctx, x, 800, 1.0, t)
    if s.get('fail'):
        p = prog(t, beat_t0 + 0.6, 0.35)
        ctx.save(); ctx.translate(W/2, 560); ctx.rotate(-0.05); pill(ctx, 0, 0, 520, 120, '#e8283c', s['fail'], size=66, p=p); ctx.restore()
    tape(ctx, FLOOR+170, -0.05, t)
wd.lineup = lineup

# ---------------------------------------------------------------- rule scene: bigger names and pills
def avatar(ctx, x, y, r=62, name='', p=1.0, t=0.0):
    if p <= 0: return
    ctx.new_path(); ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#2a3145')); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(5); ctx.stroke()
    ctx.save(); ctx.arc(0, 0, r-5, 0, 2*math.pi); ctx.clip()
    ctx.set_source_rgba(*hexc('#8b93a8')); ctx.arc(0, -14, r*0.36, 0, 2*math.pi); ctx.fill()
    ctx.save(); ctx.translate(0, r*0.85); ctx.scale(1, 0.75); ctx.arc(0, 0, r*0.72, 0, 2*math.pi); ctx.restore(); ctx.fill()
    ctx.restore()
    text(ctx, '?', 0, -r-26 + 5*math.sin(t*4+x), 72, '#ffd23f')
    mltext.draw(ctx, name, 0, r+48, 40, color=(1, 1, 1), stroke=(0, 0, 0), max_w=300, max_lines=1)
    ctx.restore()
wd.avatar = avatar

def rule(ctx, t, s, sus, beat_t0, show_truth, show_lies):
    wd.backdrop(ctx, t, police=False, cone=False, floor=False)
    rg = cairo.RadialGradient(W/2, 1000, 50, W/2, 1000, 620); rg.add_color_stop_rgba(0, 1, 0.92, 0.7, 0.16); rg.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source(rg); ctx.paint()
    for i, x in enumerate((200, 540, 880)):
        avatar(ctx, x, 1000, 110, sus[i]['name'], back(prog(t, beat_t0 + i*0.1, 0.35)), t)
    pill(ctx, W/2, 700, 480, 120, '#2fbf4f', s.get('truth_label'), size=66, p=show_truth)
    pill(ctx, W/2, 1300, 480, 120, '#e8283c', s.get('lies_label'), size=66, p=show_lies)
wd.rule = rule

# ---------------------------------------------------------------- the case
TL, LL = '1 സത്യം ✓', '2 കള്ളം ✕'
RULE = 'ഒരാൾ മാത്രം സത്യം പറയുന്നു'
CASE = dict(
    n_true=1,
    suspects=[
        dict(name='നാരായണൻ', robe='#e08a1e', stmt=('not', 'Radhika'), short='"രാധിക കൊന്നിട്ടില്ല."', mood='sus', key='Narayanan'),
        dict(name='കൃഷ്ണൻകുട്ടി', robe='#2f6fd6', stmt=('did', 'Narayanan'), short='"നാരായണൻ ആണ് കൊന്നത്."', mood='sus', key='Krishnankutty', stache=True),
        dict(name='രാധിക', robe='#b0367c', stmt=('liar', 'Krishnankutty'), short='"കൃഷ്ണൻകുട്ടി കള്ളം പറയുന്നു."', mood='sus', stache=False, cap='bun', key='Radhika'),
    ],
    beats=[
        dict(id='h1', scene='lineup', fail='99% തോൽക്കും', ml='ആരാണ് കൊലയാളി? തൊണ്ണൂറ്റൊമ്പത് ശതമാനം പേരും ഇത് തെറ്റിക്കും!',
             en='ആരാണ് *കൊലയാളി?* *99%* പേരും തെറ്റിക്കും!'),
        dict(id='h2', scene='place', place='kathakali', ml='ചെറുതുരുത്തിയിൽ ഒരു കഥകളി രാത്രി. കളി തുടങ്ങും മുൻപ്, പ്രധാന നടനെ അണിയറയിൽ മരിച്ച നിലയിൽ കണ്ടെത്തി.',
             en='കഥകളി രാത്രി, *അണിയറയിൽ* പ്രധാന നടൻ *മരിച്ച* നിലയിൽ!'),
        dict(id='h3', scene='police', talking=True, ml='പോലീസ് മൂന്നു പേരെ ചോദ്യം ചെയ്തു.', en='പോലീസ് *മൂന്നു പേരെ* ചോദ്യം ചെയ്തു'),
        dict(id='h4', scene='rule', truth_label=TL, lies_label=LL, ml='പോലീസിന് ഒരു കാര്യം മാത്രം ഉറപ്പാണ്.', en='പോലീസിന് *ഒരു കാര്യം* മാത്രം ഉറപ്പാണ്'),
        dict(id='h5', scene='rule', truth_label=TL, lies_label=LL, truth=True, truth_dt=0.5, lies=True, lies_dt=1.6,
             ml='ഇവരിൽ ഒരാൾ മാത്രമേ സത്യം പറയുന്നുള്ളൂ. ബാക്കി രണ്ടുപേരും കള്ളം പറയുന്നു.',
             en='*ഒരാൾ* മാത്രം *സത്യം,* ബാക്കി രണ്ടുപേരും *കള്ളം!*'),
        dict(id='h6', scene='solo', who=0, pose='chest', mood='sus', bubble='രാധിക കൊന്നിട്ടില്ല!', bubble_col='#1a1a1a',
             ml='ചുട്ടി കുത്തുന്ന നാരായണൻ പറഞ്ഞു, രാധിക കൊന്നിട്ടില്ല.', en='ചുട്ടിക്കാരൻ *നാരായണൻ:* "*രാധിക* കൊന്നിട്ടില്ല"'),
        dict(id='h7', scene='solo', who=1, pose='point', mood='angry', bubble='നാരായണൻ ആണ് കൊന്നത്!', bubble_col='#e8283c',
             ml='ചെണ്ടക്കാരൻ കൃഷ്ണൻകുട്ടി പറഞ്ഞു, നാരായണൻ ആണ് കൊന്നത്.', en='ചെണ്ടക്കാരൻ *കൃഷ്ണൻകുട്ടി:* "*നാരായണൻ* ആണ് കൊന്നത്"'),
        dict(id='h8', scene='solo', who=2, pose='shrug', mood='sus', bubble='കൃഷ്ണൻകുട്ടി കള്ളം പറയുന്നു!',
             ml='പാട്ടുകാരി രാധിക പറഞ്ഞു, കൃഷ്ണൻകുട്ടി കള്ളം പറയുകയാണ്.', en='പാട്ടുകാരി *രാധിക:* "*കൃഷ്ണൻകുട്ടി* കള്ളം പറയുന്നു"'),
        dict(id='h9', scene='summary', rule_label=RULE, pre=0.5, ml='ഒരാൾ മാത്രം സത്യം. ഒരാൾ മാത്രം കൊലയാളി. ആരാണത്?', en='ഒരാൾ മാത്രം *സത്യം.* ആരാണ് *കൊലയാളി?*'),
        dict(id='h10', scene='summary', rule_label=RULE, typing=True, follow=True, type_dt=0.3,
             ml='ഉത്തരം കമന്റ് ചെയ്യൂ. കൂടുതൽ രഹസ്യങ്ങൾക്ക് ഫോളോ ചെയ്യൂ!',
             en='*ഉത്തരം* കമന്റ് ചെയ്യൂ! *ഫോളോ* ചെയ്യൂ!', post=1.5),
    ])

def check():
    names = [c['key'] for c in CASE['suspects']]
    stmts = {c['key']: c['stmt'] for c in CASE['suspects']}
    sol = wd.solve(names, stmts, 1)
    for k in names: print(k, wd.evaluate(names, stmts, k))
    assert len(sol) == 1, sol
    return sol[0]

if __name__ == '__main__':
    ans = check(); print('UNIQUE ANSWER', ans)
    # wd.build solves on 'name' (Malayalam) - stmts reference keys, so map statements onto display names for build()
    k2n = {c['key']: c['name'] for c in CASE['suspects']}
    for c in CASE['suspects']: c['stmt'] = (c['stmt'][0], k2n[c['stmt'][1]])
    if 'check' in sys.argv: sys.exit()
    tl, a2 = wd.build(CASE, '/home/claude/pz/out', 'KP_Kathakali_Green_Room_Mystery_Mini', stills='stills' in sys.argv)
    print('TOTAL', round(tl.end, 1), 'ANSWER', a2)
