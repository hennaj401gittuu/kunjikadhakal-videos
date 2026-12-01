"""9:16 STORY RIDDLE Short for Kandupidi (1 Dec 2026, run B).
Riddle: in Kumarakom two fathers and two sons go fishing and catch only 3 karimeen. At home each one eats ONE whole
fish. No fish cut, nobody hungry, none bought, nothing left. How?
ANSWER (hidden): only 3 people went - grandfather, father and son (fish_verify.py proves it is the only structure).
The story never shows how many people went (canoe hidden behind reeds, only rods visible; one plate close-up).
wrongway_short.py look.  python3 fish_short.py stills [fake] | render"""
import sys, math, os, random, cairo
sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/ml')
import beard_short as B
import money as M
import money_short as MS
import wrongway_short as WW
import wd
from wd import text, text_w, caption, pill
from pz import Timeline, clamp, prog, sprog, back, hexc, rrect, lerp
W, H = 1080, 1920
GROUND = 1100
STORY = ('male', 0.88, 1.27)
OUT = '/home/claude/money/outs_fish'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Two_Fathers_Two_Sons_Three_Fish_Mini'
grad, palm, bokeh, sunburst, chip, nosign, glowq, sweat, cheeks = B.grad, B.palm, B.bokeh, B.sunburst, B.chip, B.nosign, B.glowq, B.sweat, B.cheeks
WATER = 820

_bg = {}
def lake_bg():
    if 'lake' in _bg: return _bg['lake']
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ctx.set_source(grad(ctx, 0, WATER, '#ff7a45', '#ffd59a')); ctx.paint()
    g = cairo.RadialGradient(540, 700, 30, 540, 700, 520); g.add_color_stop_rgba(0, 1, 0.97, 0.8, 0.95); g.add_color_stop_rgba(1, 1, 0.8, 0.5, 0)
    ctx.set_source(g); ctx.paint()
    ctx.arc(540, 700, 130, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff2c4')); ctx.fill()
    # far bank with palms
    ctx.move_to(0, WATER)
    for xx in range(0, W + 40, 40): ctx.line_to(xx, WATER - 30 - 14*math.sin(xx/90))
    ctx.line_to(W, WATER); ctx.close_path(); ctx.set_source_rgba(*hexc('#2c5a3e')); ctx.fill()
    for (x, s) in ((60, 0.5), (190, 0.38), (330, 0.45), (760, 0.4), (900, 0.52), (1030, 0.42)): palm(ctx, x, WATER - 30, s, '#234a33')
    # backwater
    ctx.rectangle(0, WATER, W, H - WATER); ctx.set_source(grad(ctx, WATER, H, '#ffb070', '#1f5a6a')); ctx.fill()
    for k in range(26):
        rnd = random.Random(k); y = WATER + 20 + k*k*1.6
        ctx.rectangle(rnd.uniform(0, W - 200), y, rnd.uniform(60, 220), 4); ctx.set_source_rgba(1, 0.95, 0.8, 0.35); ctx.fill()
    # sun path on water
    for k in range(10):
        w = 200 - k*12; ctx.rectangle(540 - w/2, WATER + 15 + k*26, w, 7); ctx.set_source_rgba(1, 0.97, 0.8, 0.6); ctx.fill()
    _bg['lake'] = surf
    return surf

def reeds(ctx, x0, x1, y, t, col='#1f4a2e'):
    rnd = random.Random(7)
    for k in range(int((x1 - x0)/18)):
        x = x0 + k*18 + rnd.uniform(-6, 6); h = rnd.uniform(170, 260); sw = 8*math.sin(t*1.5 + k)
        ctx.move_to(x - 7, y); ctx.curve_to(x - 4, y - h*0.5, x + sw, y - h*0.8, x + sw, y - h); ctx.line_to(x + 7, y); ctx.close_path()
        ctx.set_source_rgba(*hexc(col)); ctx.fill()
        if k % 3 == 0:
            ctx.save(); ctx.translate(x + sw, y - h); ctx.scale(1, 2.6); ctx.arc(0, 0, 9, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(*hexc('#6a4a2a')); ctx.fill()

def canoe(ctx, x, y, t, rods=True):
    ctx.save(); ctx.translate(x, y + 4*math.sin(t*2))
    if rods:   # fishing rods stick up above the reeds (people hidden)
        for k, (rx, ang) in enumerate(((-150, -0.45), (-40, -0.2), (60, 0.25), (170, 0.5))):
            ctx.set_source_rgba(*hexc('#3a2614')); ctx.set_line_width(7)
            ex, ey = rx + math.sin(ang)*380, -60 - math.cos(ang)*380
            ctx.move_to(rx, -60); ctx.line_to(ex, ey); ctx.stroke()
            ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(2); ctx.move_to(ex, ey); ctx.line_to(ex + 10, 120 + 10*math.sin(t*2 + k)); ctx.stroke()
    ctx.move_to(-330, -70); ctx.curve_to(-250, 30, 250, 30, 330, -70); ctx.line_to(-330, -70); ctx.close_path()
    ctx.set_source(grad(ctx, -70, 20, '#7a4a26', '#4a2a14')); ctx.fill()
    ctx.set_source_rgba(*hexc('#c98a4a')); ctx.set_line_width(8); ctx.move_to(-330, -70); ctx.line_to(330, -70); ctx.stroke()
    ctx.restore()

def fish(ctx, x, y, s=1.0, fried=False, ang=0.0, flip=False):
    """karimeen (pearl spot): deep oval body, dark green-grey with pale spots and faint bands."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s * (-1 if flip else 1), s)
    body = ('#8a4a1a', '#c47a2a') if fried else ('#3a5a4a', '#7a9a8a')
    ctx.move_to(70, 0); ctx.line_to(120, -45); ctx.line_to(112, 0); ctx.line_to(120, 45); ctx.close_path()
    ctx.set_source_rgba(*hexc(body[0])); ctx.fill()
    ctx.save(); ctx.scale(1.0, 0.72); ctx.arc(0, 0, 88, 0, 2*math.pi); ctx.restore()
    gr = cairo.LinearGradient(0, -64, 0, 64); gr.add_color_stop_rgb(0, *hexc(body[0])[:3]); gr.add_color_stop_rgb(1, *hexc(body[1])[:3])
    ctx.set_source(gr); ctx.fill()
    for k in range(5):
        ctx.rectangle(-55 + k*24, -55, 9, 110); ctx.set_source_rgba(0, 0, 0, 0.13 if not fried else 0.2); ctx.fill()
    rnd = random.Random(3)
    for k in range(14):
        ctx.arc(rnd.uniform(-50, 50), rnd.uniform(-35, 35), 5, 0, 2*math.pi)
        ctx.set_source_rgba(1, 1, 0.9, 0.55 if not fried else 0.25); ctx.fill()
    ctx.move_to(-30, -60); ctx.curve_to(0, -100, 50, -80, 60, -40); ctx.set_source_rgba(*hexc(body[0])); ctx.fill()
    ctx.arc(-58, -10, 11, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ctx.arc(-60, -10, 6, 0, 2*math.pi); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
    if fried:
        for k in range(3):
            ctx.move_to(-20 + k*30, -30); ctx.line_to(-5 + k*30, 30); ctx.set_source_rgba(*hexc('#5a2a0a')); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()

def basket(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-190, -110); ctx.line_to(190, -110); ctx.line_to(150, 60); ctx.line_to(-150, 60); ctx.close_path()
    ctx.set_source(grad(ctx, -110, 60, '#c9944a', '#8a5a26')); ctx.fill()
    ctx.set_source_rgba(0.35, 0.2, 0.08, 0.6); ctx.set_line_width(4)
    for k in range(7): ctx.move_to(-190 + k*10, -110 + k*24); ctx.line_to(190 - k*10, -110 + k*24); ctx.stroke()
    rrect(ctx, -200, -125, 400, 26, 12); ctx.set_source_rgba(*hexc('#6a4018')); ctx.fill()
    ctx.restore()

def leaf_plate(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1.0, 0.42); ctx.arc(8, 14, 380, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    ctx.move_to(-400, 0); ctx.curve_to(-300, -190, 300, -190, 400, 0); ctx.curve_to(300, 170, -300, 170, -400, 0); ctx.close_path()
    ctx.set_source(grad(ctx, -160, 160, '#3aa85a', '#1f7a3a')); ctx.fill()
    ctx.set_source_rgba(0.8, 1, 0.8, 0.6); ctx.set_line_width(5); ctx.move_to(-390, 0); ctx.line_to(390, 0); ctx.stroke()
    for k in range(9):
        xx = -320 + k*80; ctx.move_to(xx, 0); ctx.line_to(xx + 50, -110); ctx.move_to(xx, 0); ctx.line_to(xx + 50, 110)
    ctx.set_source_rgba(0.8, 1, 0.8, 0.25); ctx.set_line_width(3); ctx.stroke()
    # rice + onion rings
    for k in range(40):
        rnd = random.Random(k); ctx.save(); ctx.translate(-250 + rnd.uniform(-60, 60), 20 + rnd.uniform(-50, 50)); ctx.rotate(rnd.uniform(0, 3))
        ctx.scale(1, 0.4); ctx.arc(0, 0, 9, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(1, 1, 0.97, 1); ctx.fill()
    fish(ctx, 70, 0, 1.6, fried=True)
    for k in range(3):   # steam
        ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(8)
        bx = -20 + k*80; ctx.move_to(bx, -120)
        for j in range(5): ctx.line_to(bx + 18*math.sin(t*3 + j + k), -120 - j*30)
        ctx.stroke()
    ctx.restore()

CH = {'L': ('Leela', '#2fa86a', '#ffd23f', True), 'R': ('Raju', '#e07a3a', '#f4f1e8', False)}
BEATS = [
 dict(id='h1', sc='road', ml='ബുദ്ധിയുള്ളവർ മാത്രം ഇത് കാണുക!', en='Only people with *brains* should watch this!'),
 dict(id='s1', sc='lake', ml='ഒരു ഞായറാഴ്ച, കുമരകത്ത്, രണ്ട് അച്ഛന്മാരും രണ്ട് ആൺമക്കളും മീൻ പിടിക്കാൻ പോയി.', en='One Sunday in *Kumarakom,* *two fathers* and *two sons* went *fishing.*', sign='KUMARAKOM'),
 dict(id='s2', sc='catch', ml='വൈകുന്നേരം വരെ ചൂണ്ടയിട്ടു. പക്ഷേ കിട്ടിയത്, ആകെ മൂന്ന് കരിമീൻ മാത്രം!', en='They fished all day, but caught *only 3 karimeen!*'),
 dict(id='s3', sc='plate', ml='വീട്ടിൽ എത്തി മീൻ പൊരിച്ചു. ഓരോരുത്തരും, ഓരോ മുഴുവൻ കരിമീൻ കഴിച്ചു!', en='At home the fish were *fried.* *Each one* ate *one whole* karimeen!'),
 dict(id='s4', sc='shock', ml='അയൽക്കാരി ലീല ഞെട്ടിപ്പോയി! രണ്ട് അച്ഛന്മാരും രണ്ട് മക്കളും. മൂന്ന് മീൻ എങ്ങനെ തികയും?', en='Neighbour *Leela* is *shocked!* Two fathers, two sons, *only 3 fish?*'),
 dict(id='s5', sc='no', ml='ഒരു മീനും മുറിച്ചിട്ടില്ല. ആരും പട്ടിണി കിടന്നില്ല. കടയിൽ നിന്ന് വാങ്ങിയുമില്ല. ഒന്നും ബാക്കിയുമില്ല!', en='*No* fish was cut. *No one* went hungry. *None* was bought. *Nothing* left!'),
 dict(id='q1', sc='night', ml='അപ്പോൾ, ഇത് എങ്ങനെ സാധിക്കും?', en='So how is this *possible?*'),
 dict(id='th', sc='think', ml='ഉത്തരം ആലോചിക്കൂ!', en='Think about the *answer...*', post=4.3),
 dict(id='c1', sc='cta', ml='നിങ്ങളുടെ ഉത്തരം കമന്റിൽ ടൈപ്പ് ചെയ്യൂ!', en='Type *ANSWER* in the comments!'),
 dict(id='c2', sc='share', ml='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ!', en='Send this to your friend who thinks he is *smart!*', pos=dict(R=300, L=780)),
 dict(id='c3', sc='follow', ml='ഇതുപോലുള്ള കൂടുതൽ കടങ്കഥകൾക്കായി, ഫോളോ ചെയ്യൂ!', en='*Follow* for more mysteries!', post=1.6),
]

def people(ctx, t, b, s=1.1):
    ps = b.get('pos') or {}
    for k, x in ps.items():
        nm, sh, lo, fem = CH[k]
        face = 1 if x < W/2 else -1
        M.person(ctx, x, GROUND - 10, s, sh, lo, fem, 0, 0.0, face, None, t); cheeks(ctx, x, GROUND - 10, s, face)

def draw_factory(tl):
    def draw(ctx, t):
        i = 0
        for j, b in enumerate(tl.beats):
            if t >= b['t0'] - 0.12: i = j
        b = tl.beats[i]; t0, t1 = b['t0'], b['t1']; sc = b['sc']; d = t1 - t0
        z = 1.0 + 0.07*(1 - sprog(t, t0-0.12, 0.35)) + 0.02*prog(t, t0, d+0.5)
        ctx.save(); ctx.translate(W/2, H*0.42); ctx.scale(z, z); ctx.translate(-W/2, -H*0.42)
        if sc == 'road':
            ctx.set_source_surface(B.bg('road')); ctx.paint(); bokeh(ctx, t)
            MS.bulb(ctx, W/2, 420, prog(t, t0+0.1, 0.4), t)
            for k, (qx, qy) in enumerate(((150, 360), (930, 340), (200, 760), (880, 760))):
                text(ctx, '?', qx, qy + 12*math.sin(t*4+k), 130, '#ffffff', alpha=prog(t, t0+0.3+k*0.1, 0.2))
        elif sc == 'lake':
            ctx.set_source_surface(lake_bg()); ctx.paint(); bokeh(ctx, t, ymax=700)
            cx = lerp(1250, 600, sprog(t, t0, 2.0))
            canoe(ctx, cx, 1010, t)
            reeds(ctx, -20, W + 20, 1110, t)
            MS.sign(ctx, W/2, 250, b['sign'], prog(t, t0+0.3, 0.35))
            chip(ctx, 300, 430, '2 FATHERS', prog(t, t0 + d*0.45, 0.35), '#1f4fa8', size=56)
            chip(ctx, 780, 430, '2 SONS', prog(t, t0 + d*0.62, 0.35), '#c2307a', size=56)
        elif sc == 'catch':
            ctx.set_source_surface(lake_bg()); ctx.paint()
            ctx.set_source_rgba(0.3, 0.1, 0.3, 0.25*prog(t, t0, d)); ctx.paint()
            reeds(ctx, -20, W + 20, 1110, t)
            basket(ctx, W/2, 860, 1.25)
            n = 0
            for k in range(3):
                tk = t0 + d*(0.42 + k*0.15)
                if t >= tk:
                    n = k + 1; p = sprog(t, tk, 0.45)
                    fx = W/2 - 150 + k*150; fy = lerp(1100, 640 + (k == 1)*30, p) - 200*math.sin(p*math.pi)
                    fish(ctx, fx, fy, 0.95, ang=-0.25 + k*0.25 + (1 - p)*2.5, flip=k == 2)
            if n:
                ctx.save(); ctx.translate(W/2 + 260, 560); sc2 = back(prog(t, t0 + d*(0.42 + (n-1)*0.15), 0.3)); ctx.scale(sc2, sc2)
                ctx.arc(0, 0, 90, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d9283b')); ctx.fill()
                text(ctx, str(n), 0, 34, 110, '#ffffff'); ctx.restore()
            if t > t0 + d*0.85: pill(ctx, W/2, 330, 560, 100, '#d9283b', 'ONLY 3 FISH', size=58, p=prog(t, t0 + d*0.85, 0.3))
        elif sc == 'plate':
            ctx.set_source_surface(B.bg('dark')); ctx.paint()
            sunburst(ctx, W/2, 700, t, '#ffcf5a', '#ff9a3c', a=0.5)
            leaf_plate(ctx, W/2, 720, 1.15, t)
            chip(ctx, W/2, 300, 'FRIED KARIMEEN', prog(t, t0 + 0.4, 0.35), '#d9483b', size=56)
            pill(ctx, W/2, 1010, 760, 100, '#2fa86a', '1 WHOLE FISH EACH', size=52, p=prog(t, t0 + d*0.55, 0.3))
        elif sc == 'shock':
            ctx.set_source_surface(B.bg('dark')); ctx.paint()
            sunburst(ctx, W/2, 600, t*3, '#ffcf5a', '#ff8a3c')
            zz = 1 + 0.25*sprog(t, t0, 0.5)
            ctx.save(); ctx.translate(W/2, 1000); ctx.scale(zz, zz); ctx.translate(-W/2, -1000)
            M.person(ctx, W/2, 1300, 1.5, CH['L'][1], CH['L'][2], True, 0.9, 0.0, 1, None, t)
            cheeks(ctx, W/2, 1300, 1.5, 1)
            ctx.restore()
            sweat(ctx, W/2 + 160, 520, prog(t, t0+0.5, 1.2))
            for k, (qx, qy) in enumerate(((180, 300), (900, 300))):
                text(ctx, '!' if k == 0 else '?', qx, qy + 10*math.sin(t*6+k), 170, '#ffffff', alpha=prog(t, t0+0.2, 0.2))
            chip(ctx, W/2, 230, '2 + 2 BUT 3 FISH?', prog(t, t0 + d*0.5, 0.35), '#d9283b', size=56)
        elif sc == 'no':
            ctx.set_source_surface(lake_bg()); ctx.paint(); ctx.set_source_rgba(0.05, 0.05, 0.2, 0.55); ctx.paint(); bokeh(ctx, t)
            for k, (lab, yy) in enumerate((('CUT', 260), ('HUNGRY', 490), ('BOUGHT', 720))):
                tv = d*(0.02 + k*0.22)
                chip(ctx, W/2, yy, lab, prog(t, t0 + tv, 0.3), '#5a4a8a', size=68)
                nosign(ctx, W/2, yy, 120, prog(t, t0 + tv + 0.6, 0.3))
            pill(ctx, W/2, 960, 640, 100, '#2fa86a', 'NOTHING LEFT', size=56, p=prog(t, t0 + d*0.72, 0.3))
        elif sc == 'night':
            ctx.set_source_surface(B.bg('night')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.8, 1))
            glowq(ctx, W/2, 780, t, prog(t, t0+0.1, 0.45))
        elif sc == 'think':
            ctx.set_source_surface(B.bg('night')); ctx.paint(); ctx.set_source_rgba(0.03, 0.03, 0.1, 0.4); ctx.paint()
            M.bubble(ctx, W/2, 260, '2 fathers + 2 sons = 3 fish?', 1.0, size=48)
            M.clock5(ctx, W/2, 660, t, b['t1'] + 0.1, r=170)
            pill(ctx, W/2, 980, 640, 96, '#d9483b', 'THINK...', size=54, p=prog(t, t0, 0.3))
        elif sc in ('cta', 'follow'):
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.9, 0.7, 1))
            B.brain(ctx, W/2, 250, 0.9, t)
            MS.comment_box(ctx, 430, 'ANSWER', t, tl.by['c1']['t0'])
            if sc == 'follow':
                MS.follow_btn(ctx, W/2, 860, t, following=(t - t0) > 2.4)
                text(ctx, 'MORE MYSTERIES DAILY', W/2, 1040, 60, '#ffd23f')
            else:
                pill(ctx, W/2, 830, 760, 96, '#2fa86a', 'ANSWER in the comments!', size=46, p=prog(t, t0+0.2, 0.3))
        elif sc == 'share':
            ctx.set_source_surface(B.bg('road')); ctx.paint(); bokeh(ctx, t)
            people(ctx, t, b)
            M.bubble(ctx, W/2, 360, 'Send to a friend who thinks he is smart!', prog(t, t0, 0.3), size=40)
            for k, x in enumerate((300, 780)): text(ctx, '?', x, 520 + 10*math.sin(t*5+k), 120, '#ffd23f', alpha=prog(t, t0+0.4, 0.2))
        ctx.restore()
        fl = 1 - prog(t, t0 - 0.12, 0.12)
        if 0 < fl < 1 and i: ctx.set_source_rgba(1, 1, 1, 0.25*fl); ctx.paint()
        if b.get('en'):
            for dx, dy in ((-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3), (-3, 3), (3, -3)):
                ctx.save(); ctx.translate(dx, dy); B._shadow_caption(ctx, b, t); ctx.restore()
            caption(ctx, b['en'], t, t0, t1, y=1200, size=66, maxw=980)
    return draw

def sfx_list(tl):
    sfx = []
    for i, b in enumerate(tl.beats):
        t0, d = b['t0'], b['t1'] - b['t0']
        if i: sfx.append((t0-0.12, 'whoosh', 0.5))
        if b['id'] == 'h1': sfx.append((t0+0.15, 'pop', 0.8))
        if b['sc'] == 'lake':
            sfx.append((t0+0.3, 'pop', 0.6)); sfx.append((t0+d*0.45, 'pop', 0.5)); sfx.append((t0+d*0.62, 'pop', 0.5))
        if b['sc'] == 'catch':
            for k in range(3): sfx.append((t0+d*(0.42+k*0.15), 'pop', 0.7))
            sfx.append((t0+d*0.85, 'thud', 0.7))
        if b['sc'] == 'plate': sfx.append((t0+0.4, 'pop', 0.5)); sfx.append((t0+d*0.55, 'right', 0.4))
        if b['sc'] == 'shock': sfx.append((t0+0.05, 'thud', 0.8)); sfx.append((t0+d*0.5, 'pop', 0.6))
        if b['sc'] == 'no':
            for k in range(3): sfx.append((t0+d*(0.02+k*0.22)+0.6, 'wrong', 0.4))
            sfx.append((t0+d*0.72, 'right', 0.5))
        if b['sc'] == 'night': sfx.append((t0+0.1, 'thud', 0.6))
        if b['sc'] == 'think':
            for k in range(5): sfx.append((b['t1']+0.1+k, 'tick', 0.6))
        if b['sc'] == 'cta':
            for k in range(6): sfx.append((t0+0.3+k*0.2, 'tick', 0.25))
        if b['sc'] == 'follow': sfx.append((t0+2.4, 'right', 0.5))
    return sfx

if __name__ == '__main__':
    if 'fake' in sys.argv:
        class FT: pass
        tl = FT(); tl.beats = []; tt = 0.15; tl.by = {}
        for b in BEATS:
            b = dict(b); d = 1.2 + len(b['en'].split())*0.33 + b.get('post', 0)
            b['t0'], b['t1'] = tt, tt + d; tt += d + 0.1; tl.beats.append(b); tl.by[b['id']] = b
        tl.end = tt
    else:
        tl = Timeline(BEATS, lead=0.15, gap=0.1, think=0, spk=STORY)
    total = tl.end + 0.4
    draw = draw_factory(tl)
    print('TOTAL', round(total, 1))
    if 'stills' in sys.argv:
        k = 0
        for b in tl.beats:
            for tt in ((b['t0'] + 0.9, b['t1'] - 0.05) if b['sc'] != 'think' else (b['t1'] + 2.0,)):
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); draw(ctx, tt)
                surf.write_to_png(f'{OUT}/s{k:02d}.png'); k += 1
    else:
        aud = f'{OUT}/{NAME}.wav'; MS.build_mix(aud, tl, sfx_list(tl), total)
        wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
