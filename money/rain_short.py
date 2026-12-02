"""9:16 STORY RIDDLE Short for Kandupidi (2 Dec 2026, run A).
Riddle: Kottayam postman Kuttan walks 2 km in heavy monsoon rain with NO umbrella, raincoat, cap or anything on his head,
the rain falls right on his head, he never stood under a roof or dried it - yet not ONE hair on his head got wet. How?
ANSWER (hidden): he is bald (no hair on his head).  His head is NEVER shown (rain silhouette from behind under a dark
cloud band / neck-down close-ups / post-office shot shows only Leela).  fish_short.py look.
python3 rain_short.py stills [fake] | render"""
import sys, math, os, random, cairo
sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/ml')
import beard_short as B
import money as M
import money_short as MS
import wd
from wd import text, text_w, caption, pill
from pz import Timeline, clamp, prog, sprog, back, hexc, rrect, lerp
W, H = 1080, 1920
GROUND = 1100
STORY = ('male', 0.88, 1.27)
OUT = '/home/claude/money/outs_rain'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Soaked_in_Rain_Not_One_Hair_Wet_Mini'
grad, palm, bokeh, sunburst, chip, nosign, glowq, sweat, cheeks = B.grad, B.palm, B.bokeh, B.sunburst, B.chip, B.nosign, B.glowq, B.sweat, B.cheeks
KHAKI, KHAKI_D = '#b89a5a', '#8a7444'

_bg = {}
def rain_bg():
    """monsoon village road: grey-blue sky, layered hills, palms, tiled houses, wet road with reflections."""
    if 'rain' in _bg: return _bg['rain']
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ctx.set_source(grad(ctx, 0, GROUND, '#4a5a7a', '#9aaac0')); ctx.paint()
    for k, (y, col) in enumerate(((760, '#5a7a7a'), (840, '#3f6a5a'), (920, '#2f5a46'))):
        ctx.move_to(0, H)
        for xx in range(0, W + 40, 40): ctx.line_to(xx, y - 40*math.sin(xx/(140 + k*40) + k))
        ctx.line_to(W, H); ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    for (x, s) in ((70, 0.7), (980, 0.75), (860, 0.5), (200, 0.5)): palm(ctx, x, 960, s, '#1f4a33')
    # two tiled Kerala houses
    for hx, wall in ((300, '#e8dcc0'), (760, '#d8e4d0')):
        ctx.rectangle(hx - 140, 860, 280, 150); ctx.set_source_rgba(*hexc(wall)); ctx.fill()
        ctx.move_to(hx - 180, 870); ctx.line_to(hx, 760); ctx.line_to(hx + 180, 870); ctx.close_path(); ctx.set_source_rgba(*hexc('#a8452a')); ctx.fill()
        for j in range(6): ctx.move_to(hx - 170 + j*12, 865 - j*18); ctx.line_to(hx + 170 - j*12, 865 - j*18)
        ctx.set_source_rgba(0.4, 0.12, 0.05, 0.5); ctx.set_line_width(3); ctx.stroke()
        rrect(ctx, hx - 30, 920, 60, 90, 6); ctx.set_source_rgba(*hexc('#6a4224')); ctx.fill()
    # road (wet)
    ctx.rectangle(0, GROUND - 90, W, H); ctx.set_source(grad(ctx, GROUND - 90, H, '#4a4f5a', '#2a2e38')); ctx.fill()
    ctx.move_to(W/2 - 40, GROUND - 90); ctx.line_to(W/2 + 40, GROUND - 90); ctx.line_to(W/2 + 300, H); ctx.line_to(W/2 - 300, H); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 0.05); ctx.fill()
    for k in range(9):
        y = GROUND + k*k*12; ctx.rectangle(W/2 - 6 - k*2, y, 12 + k*4, 30 + k*6); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    rnd = random.Random(4)
    for k in range(14):   # puddles
        x = rnd.uniform(40, W - 40); y = rnd.uniform(GROUND, H - 100); r = rnd.uniform(40, 120)
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.28); ctx.arc(0, 0, r, 0, 2*math.pi); ctx.restore()
        ctx.set_source_rgba(0.75, 0.82, 0.95, 0.22); ctx.fill()
    _bg['rain'] = surf
    return surf

def rain(ctx, t, a=0.55, n=170, seed=1, ang=0.18):
    rnd = random.Random(seed)
    ctx.set_line_width(3); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(n):
        x0 = rnd.uniform(-200, W); sp = rnd.uniform(1400, 2000); L = rnd.uniform(40, 90); ph = rnd.uniform(0, H)
        y = (ph + t*sp) % (H + 200) - 100; x = x0 + y*ang
        ctx.move_to(x, y); ctx.line_to(x + L*ang, y + L); ctx.set_source_rgba(0.85, 0.9, 1, a*rnd.uniform(0.5, 1)); ctx.stroke()

def splashes(ctx, t, y0, y1, n=24, seed=9):
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(0, W); y = rnd.uniform(y0, y1); ph = rnd.uniform(0, 1)
        q = ((t*2.2 + ph) % 1.0); r = 6 + 40*q
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.3); ctx.arc(0, 0, r, 0, 2*math.pi); ctx.restore()
        ctx.set_source_rgba(0.9, 0.95, 1, 0.5*(1 - q)); ctx.set_line_width(3); ctx.stroke()

def cloud_band(ctx, t, y=0, h=330):
    """dark monsoon clouds across the top (they also hide the walker's head in the wide shot)."""
    ctx.rectangle(0, 0, W, y + h - 60); ctx.set_source(grad(ctx, 0, y + h, '#2a3248', '#3a4560')); ctx.fill()
    rnd = random.Random(2)
    for k in range(16):
        cx = (rnd.uniform(-100, W + 100) + t*12) % (W + 200) - 100; cy = y + h - 70 + rnd.uniform(-30, 40); r = rnd.uniform(70, 140)
        ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.set_source_rgba(*hexc(rnd.choice(('#3a4560', '#46526e', '#2f3850')))); ctx.fill()

def silhouette(ctx, fn, col=(0.10, 0.12, 0.22, 0.82)):
    ctx.push_group(); fn(ctx); pat = ctx.pop_group()
    ctx.set_source_rgba(*col); ctx.mask(pat)

def postbag(ctx, x, y, s, t, wet=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -170, -120, 340, 240, 30); ctx.set_source(grad(ctx, -120, 120, '#8a3a2a', '#5a2218')); ctx.fill()
    rrect(ctx, -170, -120, 340, 100, 30); ctx.set_source_rgba(*hexc('#6a2a1e')); ctx.fill()
    rrect(ctx, -60, -40, 120, 40, 8); ctx.set_source_rgba(*hexc('#d4a640')); ctx.fill()
    text(ctx, 'POST', 0, 70, 52, '#f4e7c8')
    for k in range(3):   # letters sticking out, soggy
        ctx.save(); ctx.translate(-90 + k*80, -130); ctx.rotate(-0.2 + k*0.2)
        rrect(ctx, -55, -70, 110, 80, 6); ctx.set_source_rgba(*hexc('#e9e4d4')); ctx.fill()
        ctx.rectangle(-55, -20, 110, 30); ctx.set_source_rgba(0.55, 0.6, 0.7, 0.35*wet); ctx.fill()
        ctx.restore()
    for k in range(5):   # drips
        q = ((t*1.6 + k*0.37) % 1.0)
        ctx.save(); ctx.translate(-130 + k*65, 125 + q*160)
        ctx.move_to(0, -14); ctx.curve_to(10, 0, 10, 10, 0, 12); ctx.curve_to(-10, 10, -10, 0, 0, -14)
        ctx.set_source_rgba(0.6, 0.8, 1, 0.9*(1 - q)); ctx.fill(); ctx.restore()
    ctx.restore()

def kuttan_body(ctx, x, y, s, t, face=1, walk=0.0):
    M.person(ctx, x, y, s, KHAKI, KHAKI_D, False, 0.0, 0.0, face, None, t + walk)

def walker(ctx, t, x, y, s):
    """postman from behind as a dark rain silhouette (head always under the cloud band / out of frame)."""
    def f(c):
        kuttan_body(c, x, y, s, t)
        postbag(c, x + 80*s, y - 220*s, 0.5*s, t)
    silhouette(ctx, f)

def drops_on(ctx, t, x0, x1, y0, y1, n=30, seed=5):
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(x0, x1); ph = rnd.uniform(0, 1); q = (t*0.9 + ph) % 1.0; y = lerp(y0, y1, q)
        ctx.save(); ctx.translate(x, y)
        ctx.move_to(0, -12); ctx.curve_to(9, 0, 9, 9, 0, 11); ctx.curve_to(-9, 9, -9, 0, 0, -12)
        ctx.set_source_rgba(0.75, 0.88, 1, 0.85*(1 - q*0.5)); ctx.fill(); ctx.restore()

def post_office(ctx, t):
    ctx.set_source(grad(ctx, 0, H, '#f2d9a8', '#d9b47a')); ctx.paint()
    ctx.rectangle(0, 0, W, 180); ctx.set_source_rgba(*hexc('#c8382a')); ctx.fill()
    text(ctx, 'POST OFFICE', W/2, 120, 78, '#ffffff')
    # pigeon-hole rack
    for r in range(4):
        for c in range(6):
            x = 120 + c*140; y = 300 + r*120
            ctx.rectangle(x, y, 120, 100); ctx.set_source_rgba(*hexc('#8a5a34')); ctx.fill()
            ctx.rectangle(x + 8, y + 8, 104, 84); ctx.set_source_rgba(*hexc('#5a3a1e')); ctx.fill()
            if (r*6 + c) % 3: ctx.rectangle(x + 20, y + 40, 80, 50); ctx.set_source_rgba(*hexc('#f0ead8')); ctx.fill()
    # window with rain
    rrect(ctx, 760, 820, 260, 260, 10); ctx.set_source_rgba(*hexc('#5a6a8a')); ctx.fill()
    ctx.save(); rrect(ctx, 770, 830, 240, 240, 8); ctx.clip(); rain(ctx, t, a=0.7, n=40, seed=3); ctx.restore()
    ctx.rectangle(885, 820, 10, 260); ctx.rectangle(760, 945, 260, 10); ctx.set_source_rgba(*hexc('#3a2a1a')); ctx.fill()
    # red letter box
    rrect(ctx, 80, 860, 160, 240, 60); ctx.set_source(grad(ctx, 860, 1100, '#e2362c', '#a8201a')); ctx.fill()
    rrect(ctx, 110, 930, 100, 16, 6); ctx.set_source_rgba(0.2, 0.05, 0.05, 1); ctx.fill()
    # counter
    rrect(ctx, 0, 1060, W, 400, 0); ctx.set_source(grad(ctx, 1060, 1460, '#8a5a34', '#5a3a1e')); ctx.fill()
    ctx.rectangle(0, 1060, W, 26); ctx.set_source_rgba(*hexc('#b07a4a')); ctx.fill()

CH = {'L': ('Leela', '#2fa86a', '#ffd23f', True), 'R': ('Raju', '#e07a3a', '#f4f1e8', False)}
BEATS = [
 dict(id='h1', sc='road', ml='ബുദ്ധിയുള്ളവർ മാത്രം ഇത് കാണുക!', en='Only people with *brains* should watch this!'),
 dict(id='s1', sc='street', ml='കോട്ടയത്ത്, തുലാമഴ തകർത്തു പെയ്യുന്ന ഒരു ദിവസം. പോസ്റ്റ്മാൻ കുട്ടന്, കത്തുകൾ കൊടുക്കാൻ പോകണം.', en='In *Kottayam,* heavy *monsoon rain.* Postman *Kuttan* must deliver the letters.', sign='KOTTAYAM'),
 dict(id='s2', sc='nocover', ml='കയ്യിൽ കുടയില്ല. റെയിൻകോട്ടില്ല. തൊപ്പിയില്ല. തലയിൽ ഒന്നുമില്ല!', en='*No* umbrella. *No* raincoat. *No* cap. *Nothing* on his head!'),
 dict(id='s3', sc='soaked', ml='രണ്ടു കിലോമീറ്റർ മഴ മുഴുവൻ കൊണ്ട് നടന്നു. ഷർട്ടും, പാന്റും, കത്തുകളും വരെ, നനഞ്ഞു കുതിർന്നു!', en='He walked *2 km* in the rain. Shirt, trousers, even the *letters* got *soaked!*'),
 dict(id='s4', sc='shock', ml='പോസ്റ്റ് ഓഫീസിലെ ലീല ഞെട്ടിപ്പോയി! കുട്ടന്റെ തലയിലെ, ഒരു മുടി പോലും നനഞ്ഞിട്ടില്ല!', en='At the post office, *Leela* is *shocked!* Not *one hair* on his head is *wet!*'),
 dict(id='s5', sc='no', ml='മഴ നേരെ തലയിൽ തന്നെ വീണു. എവിടെയും കയറി നിന്നില്ല. തല തുടച്ചതുമില്ല!', en='The rain fell *right on his head.* He never took *shelter.* Never *dried* it!'),
 dict(id='q1', sc='night', ml='അപ്പോൾ, ഇത് എങ്ങനെ സാധിക്കും?', en='So how is this *possible?*'),
 dict(id='th', sc='think', ml='ഉത്തരം ആലോചിക്കൂ!', en='Think about the *answer...*', post=4.3),
 dict(id='c1', sc='cta', ml='നിങ്ങളുടെ ഉത്തരം കമന്റിൽ ടൈപ്പ് ചെയ്യൂ!', en='Type *ANSWER* in the comments!'),
 dict(id='c2', sc='share', ml='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ!', en='Send this to your friend who thinks he is *smart!*', pos=dict(R=300, L=780)),
 dict(id='c3', sc='follow', ml='ഇതുപോലുള്ള കൂടുതൽ കടങ്കഥകൾക്കായി, ഫോളോ ചെയ്യൂ!', en='*Follow* for more mysteries!', post=1.6),
]

def people(ctx, t, b, s=1.1):
    for k, x in (b.get('pos') or {}).items():
        nm, sh, lo, fem = CH[k]; face = 1 if x < W/2 else -1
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
        elif sc == 'street':
            ctx.set_source_surface(rain_bg()); ctx.paint()
            # walker from behind, going away down the road; big scale so the head sits under the cloud band
            p = sprog(t, t0, d + 0.4); s = lerp(4.0, 3.6, p)
            walker(ctx, t*1.6, W/2 + 40, lerp(2050, 1980, p), s)
            cloud_band(ctx, t, 0, 700)
            rain(ctx, t, a=0.6); splashes(ctx, t, GROUND, H - 60)
            MS.sign(ctx, W/2, 250, b['sign'], prog(t, t0+0.3, 0.35))
            chip(ctx, 270, 1040, 'POSTMAN', prog(t, t0 + d*0.55, 0.35), '#c8382a', size=54)
            chip(ctx, 820, 1040, 'HEAVY RAIN', prog(t, t0 + d*0.3, 0.35), '#1f4fa8', size=50)
        elif sc == 'nocover':
            ctx.set_source_surface(rain_bg()); ctx.paint(); ctx.set_source_rgba(0.05, 0.05, 0.2, 0.5); ctx.paint()
            rain(ctx, t, a=0.45)
            for k, (lab, yy) in enumerate((('UMBRELLA', 240), ('RAINCOAT', 470), ('CAP', 700))):
                tv = d*(0.02 + k*0.2)
                chip(ctx, W/2, yy, lab, prog(t, t0 + tv, 0.3), '#5a4a8a', size=68)
                nosign(ctx, W/2, yy, 120, prog(t, t0 + tv + 0.5, 0.3))
            pill(ctx, W/2, 930, 780, 100, '#d9283b', 'NOTHING ON HIS HEAD', size=52, p=prog(t, t0 + d*0.7, 0.3))
        elif sc == 'soaked':
            ctx.set_source_surface(rain_bg()); ctx.paint(); ctx.set_source_rgba(0.1, 0.12, 0.2, 0.35); ctx.paint()
            # neck-down close-up: head is above the frame
            kuttan_body(ctx, W/2, 2000, 5.5, t)
            ctx.save(); rrect(ctx, W/2 - 385, 80, 770, 900, 200); ctx.clip()
            ctx.set_source_rgba(0.2, 0.25, 0.4, 0.28); ctx.paint(); ctx.restore()   # dark wet patches
            ctx.set_source_rgba(*hexc('#4a2a1a')); ctx.set_line_width(40); ctx.move_to(W/2 - 300, 60); ctx.line_to(W/2 + 260, 700); ctx.stroke()
            postbag(ctx, W/2 + 250, 820, 1.0, t)
            drops_on(ctx, t, 200, 880, 120, 1000, n=40)
            rain(ctx, t, a=0.5)
            ctx.save(); ctx.translate(230, 300); sc2 = back(prog(t, t0 + 0.3, 0.3)); ctx.scale(sc2, sc2)
            ctx.arc(0, 0, 110, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1f4fa8')); ctx.fill()
            ctx.arc(0, 0, 110, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(8); ctx.stroke()
            text(ctx, '2 KM', 0, 22, 66, '#ffffff'); ctx.restore()
            pill(ctx, W/2, 1060, 560, 100, '#1f4fa8', 'SOAKED!', size=60, p=prog(t, t0 + d*0.6, 0.3))
        elif sc == 'shock':
            post_office(ctx, t)
            ctx.save(); zz = 1 + 0.2*sprog(t, t0, 0.5); ctx.translate(W/2, 1060); ctx.scale(zz, zz); ctx.translate(-W/2, -1060)
            sunburst(ctx, W/2, 640, t*3, '#ffcf5a', '#ff8a3c', a=0.35)
            M.person(ctx, W/2, 1300, 1.5, CH['L'][1], CH['L'][2], True, 0.9, 0.0, 1, None, t)
            cheeks(ctx, W/2, 1300, 1.5, 1); ctx.restore()
            sweat(ctx, W/2 + 160, 520, prog(t, t0+0.5, 1.2))
            for k, (qx, qy) in enumerate(((180, 330), (900, 330))):
                text(ctx, '!' if k == 0 else '?', qx, qy + 10*math.sin(t*6+k), 170, '#2b2622', alpha=prog(t, t0+0.2, 0.2))
            chip(ctx, W/2, 270, 'NOT 1 HAIR WET?', prog(t, t0 + d*0.55, 0.35), '#d9283b', size=60)
        elif sc == 'no':
            ctx.set_source_surface(rain_bg()); ctx.paint(); ctx.set_source_rgba(0.05, 0.05, 0.2, 0.55); ctx.paint()
            rain(ctx, t, a=0.5)
            pill(ctx, W/2, 230, 780, 100, '#1f4fa8', 'RAIN ON HIS HEAD', size=54, p=prog(t, t0 + 0.1, 0.3))
            for k, (lab, yy) in enumerate((('SHELTER', 480), ('TOWEL', 720))):
                tv = d*(0.35 + k*0.25)
                chip(ctx, W/2, yy, lab, prog(t, t0 + tv, 0.3), '#5a4a8a', size=68)
                nosign(ctx, W/2, yy, 120, prog(t, t0 + tv + 0.5, 0.3))
            pill(ctx, W/2, 960, 640, 100, '#2fa86a', 'BUT NOT 1 HAIR WET', size=50, p=prog(t, t0 + d*0.85, 0.3))
        elif sc == 'night':
            ctx.set_source_surface(B.bg('night')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.8, 1))
            rain(ctx, t, a=0.3, n=90)
            glowq(ctx, W/2, 780, t, prog(t, t0+0.1, 0.45))
        elif sc == 'think':
            ctx.set_source_surface(B.bg('night')); ctx.paint(); ctx.set_source_rgba(0.03, 0.03, 0.1, 0.4); ctx.paint()
            rain(ctx, t, a=0.25, n=80)
            M.bubble(ctx, W/2, 260, 'Soaked, but no wet hair?', 1.0, size=50)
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
        if b['sc'] == 'street': sfx.append((t0+0.3, 'pop', 0.6)); sfx.append((t0+d*0.3, 'pop', 0.5)); sfx.append((t0+d*0.55, 'pop', 0.5))
        if b['sc'] == 'nocover':
            for k in range(3): sfx.append((t0+d*(0.02+k*0.2)+0.5, 'wrong', 0.4))
            sfx.append((t0+d*0.7, 'thud', 0.6))
        if b['sc'] == 'soaked': sfx.append((t0+0.3, 'pop', 0.6)); sfx.append((t0+d*0.6, 'thud', 0.6))
        if b['sc'] == 'shock': sfx.append((t0+0.05, 'thud', 0.8)); sfx.append((t0+d*0.55, 'pop', 0.6))
        if b['sc'] == 'no':
            sfx.append((t0+0.1, 'pop', 0.5))
            for k in range(2): sfx.append((t0+d*(0.35+k*0.25)+0.5, 'wrong', 0.4))
            sfx.append((t0+d*0.85, 'right', 0.5))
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
