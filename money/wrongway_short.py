"""9:16 STORY RIDDLE Short for Kandupidi (30 Nov 2026, run C).
Riddle: KSRTC bus driver Thomas goes the WRONG WAY down one-way Market Road (Alappuzha), right in front of
traffic police officer Sunil, who sees him clearly; no fine, no whistle, no warning. Not friends, no bribe,
no emergency, he broke no rule.
ANSWER (hidden): Thomas was WALKING (on foot; one-way rules are for vehicles).
The story never shows Thomas moving on the road (only a red WRONG WAY arrow with his name).
Reuses beard_short.py / ladder_short.py look.  python3 wrongway_short.py stills | render"""
import sys, math, os, random, cairo
sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/ml')
import beard_short as B
import ladder_short as L
import money as M
import money_short as MS
import wd
from wd import text, text_w, caption, pill
from pz import Timeline, clamp, prog, sprog, back, hexc, rrect, lerp, dust
W, H = 1080, 1920
GROUND = 1100
STORY = ('male', 0.88, 1.27)
OUT = '/home/claude/money/outs_wrongway'; os.makedirs(OUT, exist_ok=True)
NAME = 'KP_Wrong_Way_No_Fine_Mini'
grad, palm, bokeh, sunburst, chip, nosign, glowq, sweat, cheeks = B.grad, B.palm, B.bokeh, B.sunburst, B.chip, B.nosign, B.glowq, B.sweat, B.cheeks
ROAD0, ROAD1 = 880, 1070

_bg = {}
def street_bg():
    if 'street' in _bg: return _bg['street']
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ctx.set_source(grad(ctx, 0, 900, '#ff8a4c', '#ffd8a0')); ctx.paint()
    g = cairo.RadialGradient(820, 260, 30, 820, 260, 420); g.add_color_stop_rgba(0, 1, 0.97, 0.85, 0.9); g.add_color_stop_rgba(1, 1, 0.8, 0.5, 0)
    ctx.set_source(g); ctx.paint()
    ctx.arc(820, 260, 90, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#fff2c4')); ctx.fill()
    for (x, y, s) in ((80, 520, 0.9), (1000, 500, 0.8)): palm(ctx, x, y, s, '#2c5a3e')
    # shop row
    shops = (('LEELA STORES', '#2f8a7a', '#ffd23f'), ('BABU TEXTILES', '#c2307a', '#ffffff'), ('HOTEL RAHMAN', '#1f4fa8', '#ffffff'))
    for i, (nm, col, tc) in enumerate(shops):
        x0 = 20 + i*350
        ctx.rectangle(x0, 470, 340, ROAD0 - 470 - 40); ctx.set_source(grad(ctx, 470, ROAD0, '#fff4dc', '#ead7b0')); ctx.fill()
        # roof tiles
        ctx.move_to(x0 - 14, 480); ctx.line_to(x0 + 170, 400); ctx.line_to(x0 + 354, 480); ctx.close_path(); ctx.set_source_rgba(*hexc('#b8482a')); ctx.fill()
        rrect(ctx, x0 + 20, 500, 300, 76, 10); ctx.set_source_rgba(*hexc(col)); ctx.fill()
        text(ctx, nm, x0 + 170, 552, 36, tc)
        # open shutter with goods
        ctx.rectangle(x0 + 30, 600, 280, ROAD0 - 680); ctx.set_source_rgba(*hexc('#5a3a2a')); ctx.fill()
        rnd = random.Random(i)
        for k in range(10):
            ctx.arc(x0 + 60 + (k % 5)*55, 650 + (k // 5)*70, 20, 0, 2*math.pi)
            ctx.set_source_rgba(*hexc(rnd.choice(('#ffd23f', '#2fa86a', '#e0603a', '#f4f1e8')))); ctx.fill()
        # awning stripes
        for k in range(7):
            ctx.rectangle(x0 + 10 + k*46, 584, 46, 22); ctx.set_source_rgba(*hexc(('#d9283b', '#ffffff')[k % 2])); ctx.fill()
    # pavement + kerb
    ctx.rectangle(0, ROAD0 - 40, W, 40); ctx.set_source(grad(ctx, ROAD0 - 40, ROAD0, '#c9c2b4', '#a9a294')); ctx.fill()
    for k in range(14): ctx.rectangle(k*80, ROAD0 - 10, 40, 10); ctx.set_source_rgba(*hexc(('#f4f1e8', '#2b2622')[k % 2])); ctx.fill()
    # road
    ctx.rectangle(0, ROAD0, W, ROAD1 - ROAD0); ctx.set_source(grad(ctx, ROAD0, ROAD1, '#55555f', '#3d3d47')); ctx.fill()
    for k in range(4):   # white one-way arrows pointing RIGHT
        x = 90 + k*260; y = (ROAD0 + ROAD1)/2
        ctx.move_to(x, y - 12); ctx.line_to(x + 90, y - 12); ctx.line_to(x + 90, y - 34); ctx.line_to(x + 140, y)
        ctx.line_to(x + 90, y + 34); ctx.line_to(x + 90, y + 12); ctx.line_to(x, y + 12); ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
    # lower pavement
    ctx.rectangle(0, ROAD1, W, H - ROAD1); ctx.set_source(grad(ctx, ROAD1, H, '#bdb6a8', '#8f887a')); ctx.fill()
    for k in range(14): ctx.rectangle(k*80, ROAD1, 40, 10); ctx.set_source_rgba(*hexc(('#f4f1e8', '#2b2622')[k % 2])); ctx.fill()
    _bg['street'] = surf
    return surf

def no_entry(ctx, x, y, r, p=1.0):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y)
    ctx.rectangle(-8, 0, 16, 330); ctx.set_source_rgba(*hexc('#6a6a72')); ctx.fill()
    sc = back(p); ctx.scale(sc, sc)
    ctx.arc(4, 6, r, 0, 2*math.pi); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffffff')); ctx.fill()
    ctx.arc(0, 0, r - 10, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d9283b')); ctx.fill()
    rrect(ctx, -r*0.66, -r*0.16, r*1.32, r*0.32, 6); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ctx.restore()

def oneway_sign(ctx, x, y, p=1.0):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    rrect(ctx, -170, -60, 340, 120, 12); ctx.set_source_rgba(*hexc('#1f4fa8')); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(6); rrect(ctx, -160, -50, 320, 100, 8); ctx.stroke()
    ctx.move_to(-120, -10); ctx.line_to(60, -10); ctx.line_to(60, -34); ctx.line_to(130, 0); ctx.line_to(60, 34); ctx.line_to(60, 10); ctx.line_to(-120, 10); ctx.close_path(); ctx.fill()
    text(ctx, 'ONE WAY', -30, -18, 30, '#ffffff')
    ctx.restore()

def car(ctx, x, y, col, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -110, -70, 220, 60, 18); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ctx.move_to(-60, -70); ctx.line_to(-35, -115); ctx.line_to(45, -115); ctx.line_to(70, -70); ctx.close_path(); ctx.fill()
    ctx.move_to(-48, -74); ctx.line_to(-30, -106); ctx.line_to(5, -106); ctx.line_to(5, -74); ctx.close_path(); ctx.set_source_rgba(0.75, 0.9, 1, 0.9); ctx.fill()
    ctx.move_to(15, -74); ctx.line_to(15, -106); ctx.line_to(40, -106); ctx.line_to(58, -74); ctx.close_path(); ctx.fill()
    for wx in (-62, 62):
        ctx.arc(wx, -10, 24, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1d1d22')); ctx.fill()
        ctx.arc(wx, -10, 10, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#b0b0b8')); ctx.fill()
    ctx.arc(104, -50, 8, 0, 2*math.pi); ctx.set_source_rgba(1, 0.95, 0.6, 1); ctx.fill()
    ctx.restore()

def traffic(ctx, t, t0):
    """cars driving the RIGHT way (left -> right) along the road."""
    for k, (col, sp, off) in enumerate((('#ffd23f', 260, 0), ('#2fa86a', 230, 500), ('#e0603a', 280, 900))):
        x = ((t - t0)*sp + off) % 1500 - 200
        car(ctx, x, ROAD1 - 18 - (k % 2)*36, col, 0.8)

def bus(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -380, -330, 760, 300, 30); ctx.set_source(grad(ctx, -330, -30, '#fff2d8', '#f0dcb0')); ctx.fill()
    rrect(ctx, -380, -160, 760, 130, 26); ctx.set_source(grad(ctx, -160, -30, '#d9283b', '#a81a2a')); ctx.fill()
    ctx.rectangle(-380, -168, 760, 12); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
    for k in range(5):
        rrect(ctx, -350 + k*130, -300, 110, 110, 10); ctx.set_source(grad(ctx, -300, -190, '#bfe6ff', '#7ab8e0')); ctx.fill()
    rrect(ctx, -330, -370, 300, 50, 8); ctx.set_source_rgba(*hexc('#1d1d22')); ctx.fill()
    text(ctx, 'ALAPPUZHA', -180, -333, 30, '#ffb020')
    for wx in (-230, 240):
        ctx.arc(wx, -30, 52, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1d1d22')); ctx.fill()
        ctx.arc(wx, -30, 22, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#b0b0b8')); ctx.fill()
    ctx.restore()

def police_kit(ctx, x, y, s, face, t, blow=False):
    """white traffic-police cap + whistle cord, same transform as M.person."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(0, 3*math.sin(t*3 + x))
    hy = -430
    ctx.move_to(-70, hy - 40); ctx.curve_to(-60, hy - 110, 60, hy - 110, 70, hy - 40); ctx.close_path(); ctx.set_source_rgba(*hexc('#ffffff')); ctx.fill()
    ctx.rectangle(-68, hy - 52, 136, 18); ctx.set_source_rgba(*hexc('#d9283b')); ctx.fill()
    ctx.save(); ctx.translate(face*40, hy - 34); ctx.scale(1, 0.3); ctx.arc(0, 0, 50, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(*hexc('#1d1d22')); ctx.fill()
    ctx.arc(0, hy - 70, 10, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
    ctx.set_source_rgba(*hexc('#d9283b')); ctx.set_line_width(5)
    ctx.move_to(-40, -350); ctx.curve_to(-20, -300, 20, -300, 40, -350); ctx.stroke()
    # epaulettes + belt
    for sd in (-1, 1): rrect(ctx, sd*60 - 22, -362, 44, 14, 4); ctx.set_source_rgba(*hexc('#7a5a2a')); ctx.fill()
    ctx.rectangle(-72, -205, 144, 18); ctx.set_source_rgba(*hexc('#5a3a1a')); ctx.fill()
    ctx.rectangle(-14, -205, 28, 18); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
    ctx.restore()

def eye_line(ctx, x0, y0, x1, y1, p):
    if p <= 0: return
    ctx.save(); ctx.set_source_rgba(*hexc('#ff9a1f')); ctx.set_line_width(9); ctx.set_dash([24, 16])
    xe, ye = lerp(x0, x1, p), lerp(y0, y1, p)
    ctx.move_to(x0, y0); ctx.line_to(xe, ye); ctx.stroke(); ctx.set_dash([])
    a = math.atan2(ye - y0, xe - x0)
    ctx.move_to(xe + math.cos(a)*30, ye + math.sin(a)*30)
    ctx.line_to(xe + math.cos(a + 2.4)*30, ye + math.sin(a + 2.4)*30); ctx.line_to(xe + math.cos(a - 2.4)*30, ye + math.sin(a - 2.4)*30)
    ctx.close_path(); ctx.fill(); ctx.restore()

def wrong_arrow(ctx, t, t0, y=905):
    """big red dashed arrow travelling RIGHT -> LEFT against the one-way arrows, tagged THOMAS (never shows how he travels)."""
    p = sprog(t, t0 + 0.3, 2.2)
    if p <= 0: return 0, y
    x0 = 1040; xe = lerp(x0, 120, p)
    ctx.save(); ctx.set_source_rgba(*hexc('#d9283b')); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_dash([46, 26])
    ctx.move_to(x0, y); ctx.line_to(xe + 40, y); ctx.stroke(); ctx.set_dash([])
    ctx.move_to(xe - 40, y); ctx.line_to(xe + 50, y - 60); ctx.line_to(xe + 50, y + 60); ctx.close_path(); ctx.fill(); ctx.restore()
    chip(ctx, min(880, xe + 150), y - 100, 'THOMAS', prog(t, t0 + 0.4, 0.3), '#1f4fa8', size=50)
    return xe, y

def action_card(ctx, x, y, p, rows, t, t0):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc); ctx.rotate(-0.03)
    rrect(ctx, -330, -230, 660, 470, 20); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.fill()
    rrect(ctx, -340, -240, 660, 470, 20); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    rrect(ctx, -340, -240, 660, 90, 20); ctx.set_source_rgba(*hexc('#1f4fa8')); ctx.fill()
    text(ctx, 'POLICE ACTION', -10, -175, 50, '#ffffff')
    for i, (lab, tv) in enumerate(rows):
        yy = -60 + i*110
        text(ctx, lab, -290, yy, 46, '#444444', align='l')
        ctx.rectangle(-300, yy+24, 580, 4); ctx.set_source_rgba(0.75, 0.75, 0.75, 1); ctx.fill()
        if t >= t0 + tv:
            q = prog(t, t0 + tv, 0.25)
            ctx.save(); ctx.translate(130, yy - 16); ctx.scale(back(q), back(q))
            ctx.set_source_rgba(*hexc('#e62117')); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(-22, -22); ctx.line_to(22, 22); ctx.move_to(22, -22); ctx.line_to(-22, 22); ctx.stroke(); ctx.restore()
            text(ctx, 'NONE', 280, yy, 46, '#e62117', align='r', alpha=q)
    ctx.restore()

def stamp(ctx, x, y, s, p, col='#d9283b', rot=-0.15, size=90):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); sc = 1 + 1.2*(1 - sprog(p, 0, 1)); ctx.scale(sc, sc)
    w = text_w(ctx, s, size) + 70
    ctx.set_source_rgba(*hexc(col, min(1, p*2))); ctx.set_line_width(12); rrect(ctx, -w/2, -size*0.9, w, size*1.5, 16); ctx.stroke()
    text(ctx, s, 0, size*0.32, size, col, alpha=min(1, p*2)); ctx.restore()

# ------------------------------------------------------------------ beats
CH = {'T': ('Thomas', '#c8a865', '#a8894f', False), 'S': ('Sunil', '#c8a865', '#9a7a3f', False), 'L': ('Leela', '#2fa86a', '#ffd23f', True)}
BEATS = [
 dict(id='h1', sc='road', ml='ബുദ്ധിയുള്ളവർ മാത്രം ഇത് കാണുക!', en='Only people with *brains* should watch this!'),
 dict(id='s1', sc='depot', ml='ഇത് ആലപ്പുഴയിലെ കെ എസ് ആർ ടി സി ബസ് ഡ്രൈവർ തോമസ്.', en='This is *Thomas,* a *KSRTC bus driver* in *Alappuzha.*', pos=dict(T=300), walk='T', sign='ALAPPUZHA'),
 dict(id='s2', sc='street', ml='മാർക്കറ്റ് റോഡ് ഒരു വൺവേ റോഡാണ്. ഈ വശത്തു നിന്ന് പ്രവേശനമില്ല!', en='*Market Road* is a *ONE-WAY* road. *NO ENTRY* from this side!'),
 dict(id='s3', sc='wrong', ml='ഒരു വൈകുന്നേരം, തോമസ് മാർക്കറ്റ് റോഡിലൂടെ തെറ്റായ ദിശയിൽ പോയി!', en='One evening, Thomas goes down *Market Road* the *WRONG WAY!*'),
 dict(id='s4', sc='police', ml='അതും, ട്രാഫിക് പോലീസ് സുനിലിന്റെ തൊട്ടുമുന്നിലൂടെ!', en='Right in front of *traffic police* officer *Sunil!*', pos=dict(S=760), walk='S'),
 dict(id='s5', sc='card', ml='സുനിൽ അവനെ വ്യക്തമായി കണ്ടു. പക്ഷേ പിഴയില്ല, വിസിലില്ല, ഒന്നുമില്ല!', en='Sunil sees him *clearly.* But *no fine,* *no whistle,* nothing!'),
 dict(id='s6', sc='shock', ml='കടക്കാരി ലീല ഞെട്ടിപ്പോയി! തെറ്റായ ദിശയിൽ, പോലീസിന്റെ മുന്നിലൂടെ പോയിട്ടും, പിഴയില്ലേ?', en='Shopkeeper *Leela* is *shocked!* Wrong way, past the *police,* and *no fine?*'),
 dict(id='s7', sc='no', ml='സുനിൽ അവന്റെ കൂട്ടുകാരനല്ല. കൈക്കൂലിയില്ല. എമർജൻസിയുമില്ല. തോമസ് ഒരു നിയമവും തെറ്റിച്ചിട്ടുമില്ല!', en='Not his *friend.* *No* bribe. *No* emergency. And Thomas broke *no rule!*'),
 dict(id='q1', sc='night', ml='അപ്പോൾ, ഇത് എങ്ങനെ സാധിക്കും?', en='So how is this *possible?*'),
 dict(id='th', sc='think', ml='ഉത്തരം ആലോചിക്കൂ!', en='Think about the *answer...*', post=4.3),
 dict(id='c1', sc='cta', ml='നിങ്ങളുടെ ഉത്തരം കമന്റിൽ ടൈപ്പ് ചെയ്യൂ!', en='Type *ANSWER* in the comments!'),
 dict(id='c2', sc='share', ml='ബുദ്ധിമാനാണെന്ന് കരുതുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ!', en='Send this to your friend who thinks he is *smart!*', pos=dict(S=300, L=780)),
 dict(id='c3', sc='follow', ml='ഇതുപോലുള്ള കൂടുതൽ കടങ്കഥകൾക്കായി, ഫോളോ ചെയ്യൂ!', en='*Follow* for more riddles!', post=1.6),
]

def draw_person(ctx, k, x, y, s, t, talk=0.0, face=1, name=True):
    nm, sh, lo, fem = CH[k]
    M.person(ctx, x, y, s, sh, lo, fem, talk, 0.0, face, nm if name else None, t)
    cheeks(ctx, x, y, s, face)
    if k == 'S': police_kit(ctx, x, y, s, face, t)

def pos_at(b, t):
    out = {}
    for k, x in (b.get('pos') or {}).items():
        if b.get('walk') == k:
            p = sprog(t, b['t0'], 1.2); x0 = 1350
            out[k] = (lerp(x0, x, p), p < 1)
        else: out[k] = (x, False)
    return out

def people(ctx, t, b, ps, s=1.1, name=True, face_override=None):
    xs = {k: v[0] for k, v in ps.items()}
    for k, (x, moving) in ps.items():
        others = [xs[o] for o in xs if o != k]
        face = 1 if (not others or sum(others)/len(others) > x) else -1
        if face_override: face = face_override
        y = GROUND - 10 - (abs(math.sin(t*12))*14 if moving else 0)
        draw_person(ctx, k, x, y, s, t, 0, face, name)

def draw_factory(tl):
    def draw(ctx, t):
        i = 0
        for j, b in enumerate(tl.beats):
            if t >= b['t0'] - 0.12: i = j
        b = tl.beats[i]; t0, t1 = b['t0'], b['t1']; sc = b['sc']
        z = 1.0 + 0.07*(1 - sprog(t, t0-0.12, 0.35)) + 0.02*prog(t, t0, t1-t0+0.5)
        ctx.save(); ctx.translate(W/2, H*0.42); ctx.scale(z, z); ctx.translate(-W/2, -H*0.42)
        ps = pos_at(b, t)
        if sc == 'road':
            ctx.set_source_surface(B.bg('road')); ctx.paint(); bokeh(ctx, t)
            MS.bulb(ctx, W/2, 420, prog(t, t0+0.1, 0.4), t)
            for k, (qx, qy) in enumerate(((150, 360), (930, 340), (200, 760), (880, 760))):
                text(ctx, '?', qx, qy + 12*math.sin(t*4+k), 130, '#ffffff', alpha=prog(t, t0+0.3+k*0.1, 0.2))
        elif sc == 'depot':
            ctx.set_source_surface(B.bg('road')); ctx.paint(); bokeh(ctx, t)
            bus(ctx, 640, GROUND - 30, 0.95)
            people(ctx, t, b, ps, s=1.05, face_override=1)
            MS.sign(ctx, W/2, 330, b['sign'], prog(t, t0+0.3, 0.35))
            chip(ctx, 300, 470, 'BUS DRIVER', prog(t, t0 + 1.5, 0.35), '#d9283b', size=50)
        elif sc in ('street', 'wrong', 'police'):
            ctx.set_source_surface(street_bg()); ctx.paint()
            traffic(ctx, t, 0)
            no_entry(ctx, 930, 330, 90, prog(t, t0 + 0.2, 0.35) if sc == 'street' else 1)
            if sc == 'street':
                oneway_sign(ctx, 330, 360, prog(t, t0 + 1.2, 0.35))
                chip(ctx, 560, 170, 'MARKET ROAD', prog(t, t0 + 0.6, 0.35), '#2b2622', size=54)
                pill(ctx, 930, 196, 250, 64, '#d9283b', 'NO ENTRY', size=36, p=prog(t, t0 + 0.5, 0.3))
            elif sc == 'wrong':
                oneway_sign(ctx, 330, 360)
                xe, ye = wrong_arrow(ctx, t, t0)
                stamp(ctx, 640, 210, 'WRONG WAY!', prog(t, t0 + 2.2, 0.35), size=80)
            else:
                ctx.save(); ctx.set_source_rgba(0.05, 0.05, 0.15, 0.25); ctx.paint(); ctx.restore()
                # red arrow already passing the policeman
                ctx.save(); ctx.set_source_rgba(*hexc('#d9283b', 0.85)); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_dash([46, 26])
                ctx.move_to(1040, 905); ctx.line_to(lerp(560, 220, sprog(t, t0, 2.5)), 905); ctx.stroke(); ctx.restore()
                people(ctx, t, b, ps, s=1.1, face_override=-1)
                if t > t0 + 1.2: eye_line(ctx, 700, 640, 400, 880, prog(t, t0 + 1.2, 0.6))
                chip(ctx, 760, 330, 'TRAFFIC POLICE', prog(t, t0 + 0.9, 0.35), '#1f4fa8', size=50)
        elif sc == 'card':
            ctx.set_source_surface(street_bg()); ctx.paint()
            ctx.set_source_rgba(0.05, 0.08, 0.2, 0.6); ctx.paint()
            sunburst(ctx, W/2, 640, t, '#3a5ab8', '#2a4296', a=0.35)
            d = (t1 - t0)
            action_card(ctx, W/2, 600, prog(t, t0, 0.35), (('FINE', d*0.3), ('WHISTLE', d*0.5), ('WARNING', d*0.72)), t, t0)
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
            chip(ctx, W/2, 230, 'WRONG WAY + NO FINE?', prog(t, t0+1.2, 0.35), '#d9283b', size=54)
        elif sc == 'no':
            ctx.set_source_surface(B.bg('road')); ctx.paint(); ctx.set_source_rgba(0.05, 0.05, 0.2, 0.5); ctx.paint(); bokeh(ctx, t)
            d = t1 - t0
            for k, (lab, yy) in enumerate((('FRIEND', 300), ('BRIBE', 560), ('EMERGENCY', 820))):
                tv = d*(0.02 + k*0.2)
                chip(ctx, W/2, yy, lab, prog(t, t0 + tv, 0.3), '#5a4a8a', size=70)
                nosign(ctx, W/2, yy, 140, prog(t, t0 + tv + 0.6, 0.3))
            pill(ctx, W/2, 1030, 640, 100, '#2fa86a', 'BROKE NO RULE', size=56, p=prog(t, t0 + d*0.7, 0.3))
        elif sc == 'night':
            ctx.set_source_surface(B.bg('night')); ctx.paint(); bokeh(ctx, t, col=(0.7, 0.8, 1))
            glowq(ctx, W/2, 780, t, prog(t, t0+0.1, 0.45))
        elif sc == 'think':
            ctx.set_source_surface(B.bg('night')); ctx.paint(); ctx.set_source_rgba(0.03, 0.03, 0.1, 0.4); ctx.paint()
            M.bubble(ctx, W/2, 260, 'Wrong way, police saw, no fine?', 1.0, size=48)
            M.clock5(ctx, W/2, 660, t, b['t1'] + 0.1, r=170)
            pill(ctx, W/2, 980, 640, 96, '#d9483b', 'THINK...', size=54, p=prog(t, t0, 0.3))
        elif sc in ('cta', 'follow'):
            ctx.set_source_surface(B.bg('dark')); ctx.paint(); bokeh(ctx, t, col=(0.9, 0.7, 1))
            B.brain(ctx, W/2, 250, 0.9, t)
            MS.comment_box(ctx, 430, 'ANSWER', t, tl.by['c1']['t0'])
            if sc == 'follow':
                MS.follow_btn(ctx, W/2, 860, t, following=(t - t0) > 2.4)
                text(ctx, 'MORE RIDDLES DAILY', W/2, 1040, 60, '#ffd23f')
            else:
                pill(ctx, W/2, 830, 760, 96, '#2fa86a', 'ANSWER in the comments!', size=46, p=prog(t, t0+0.2, 0.3))
        elif sc == 'share':
            ctx.set_source_surface(B.bg('road')); ctx.paint(); bokeh(ctx, t)
            people(ctx, t, b, ps)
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
        if i: sfx.append((b['t0']-0.12, 'whoosh', 0.5))
        if b['id'] == 'h1': sfx.append((b['t0']+0.15, 'pop', 0.8))
        if 'sign' in b: sfx.append((b['t0']+0.25, 'pop', 0.6)); sfx.append((b['t0']+1.5, 'pop', 0.5))
        if b['sc'] == 'street': sfx.append((b['t0']+0.2, 'pop', 0.6)); sfx.append((b['t0']+1.2, 'pop', 0.6))
        if b['sc'] == 'wrong': sfx.append((b['t0']+0.3, 'whoosh', 0.7)); sfx.append((b['t0']+2.2, 'thud', 0.9))
        if b['sc'] == 'police': sfx.append((b['t0']+0.9, 'pop', 0.5))
        if b['sc'] == 'card':
            d = b['t1'] - b['t0']
            for tv in (d*0.3, d*0.5, d*0.72): sfx.append((b['t0']+tv, 'wrong', 0.35))
        if b['sc'] == 'shock': sfx.append((b['t0']+0.05, 'thud', 0.8)); sfx.append((b['t0']+1.2, 'pop', 0.6))
        if b['sc'] == 'no':
            d = b['t1'] - b['t0']
            for k in range(3): sfx.append((b['t0']+d*(0.02+k*0.2)+0.6, 'wrong', 0.4))
            sfx.append((b['t0']+d*0.7, 'right', 0.5))
        if b['sc'] == 'night': sfx.append((b['t0']+0.1, 'thud', 0.6))
        if b['sc'] == 'think':
            for k in range(5): sfx.append((b['t1']+0.1+k, 'tick', 0.6))
        if b['sc'] == 'cta':
            for k in range(6): sfx.append((b['t0']+0.3+k*0.2, 'tick', 0.25))
        if b['sc'] == 'follow': sfx.append((b['t0']+2.4, 'right', 0.5))
    return sfx

if __name__ == '__main__':
    if 'fake' in sys.argv:   # stills before the voice model exists: fixed beat lengths
        class FT:
            pass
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
