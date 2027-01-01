"""9:16 TRY IT Short for Kandupidi (1 Jan 2027, run B): WHICH IS YOUR BOSS EYE? (ocular dominance, Miles test).
Arms out, thumbs + index fingers make a small triangle, frame a far clock with both eyes open, then close one eye at a time:
the eye that keeps the clock inside the triangle is the dominant eye (~70% right, 29% left; need not match handedness).
Structure = muller_short.py (mlpatch, mae_short cap2/tag/comment box).  python3 eye_short.py stills | render"""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/tryit'); sys.path.insert(0, '/home/claude/pz')
import mlpatch
import wd
import tryit_short as T
import mae_short as M
import blindspot_short as BS
import finger_short as FS
from pz import clamp, prog, sprog, back, hexc, rrect, lerp, smooth

W, H = 1080, 1920
NAME = 'KP_Which_Is_Your_Boss_Eye_Mini'
OUT = T.OUT
T.CD_LEN = 5.0
CD = 5.0
otext, tag, cap2, comment_box, dark = M.otext, M.tag, M.cap2, M.comment_box, M.dark
_tw = M.text_w
M.text_w = lambda ctx, s, size, *a, **k: _tw(ctx, s.replace('*', ''), size, *a, **k)
badge, check, sparkles, grad = T.badge, T.check, T.sparkles, T.grad
SKIN0, SKIN1, SKIN2 = '#f2b98f', '#e39a6c', '#b96f48'

# ------------------------------------------------------------------ POV wall (cached, wider than the frame so it can jump sideways)
CX, CY = 540, 930            # clock + triangle centre
_wall = {}
def wall_surf():
    if 'w' in _wall: return _wall['w']
    PAD = 500
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W + 2*PAD, H); c = cairo.Context(s); c.translate(PAD, 0)
    c.set_source(grad(0, H, '#f3e2c4', '#e2c79d', 0, 0)); c.rectangle(-PAD, 0, W + 2*PAD, H); c.fill()
    for k in range(-12, 30):                                  # soft wallpaper stripes
        c.rectangle(k*80, 0, 36, 1500); c.set_source_rgba(1, 1, 1, 0.12); c.fill()
    c.rectangle(-PAD, 1500, W + 2*PAD, 420); c.set_source(grad(1500, H, '#9a6a44', '#6e4628')); c.fill()
    c.rectangle(-PAD, 1480, W + 2*PAD, 30); c.set_source_rgba(*hexc('#fff4e0')); c.fill()
    # window (left) with bars
    wx, wy = -330, 560
    rrect(c, wx - 12, wy - 12, 324, 444, 14); c.set_source_rgba(*hexc('#7a4e2c')); c.fill()
    c.rectangle(wx, wy, 300, 420); c.set_source(grad(wy, wy + 420, '#8fd3ff', '#d8f3ff')); c.fill()
    c.arc(wx + 90, wy + 300, 70, 0, 2*math.pi); c.set_source_rgba(*hexc('#4caf50')); c.fill()
    c.arc(wx + 200, wy + 330, 90, 0, 2*math.pi); c.set_source_rgba(*hexc('#3d9a45')); c.fill()
    for k in range(1, 5):
        c.rectangle(wx + k*60 - 4, wy, 8, 420); c.set_source_rgba(*hexc('#5a3a22')); c.fill()
    # framed picture (right)
    px, py = 1180, 620
    rrect(c, px, py, 240, 300, 10); c.set_source_rgba(*hexc('#c9963c')); c.fill()
    c.rectangle(px + 20, py + 20, 200, 260); c.set_source(grad(py, py + 280, '#ffb36a', '#ff7a5a')); c.fill()
    c.move_to(px + 20, py + 280); c.line_to(px + 100, py + 150); c.line_to(px + 220, py + 280); c.close_path(); c.set_source_rgba(*hexc('#2f7a5a')); c.fill()
    # potted plant on the floor
    c.move_to(880, 1620); c.line_to(1040, 1620); c.line_to(1010, 1760); c.line_to(910, 1760); c.close_path(); c.set_source_rgba(*hexc('#c0603a')); c.fill()
    for k in range(7):
        a = -2.4 + k*0.32
        c.save(); c.translate(960, 1620); c.rotate(a + math.pi/2); c.scale(1, 0.35); c.arc(0, -120, 120, 0, 2*math.pi); c.restore()
        c.set_source_rgba(*hexc('#3e9a4a')); c.fill()
    _wall['w'] = (s, PAD); return _wall['w']

def clock(ctx, x, y, r, t):
    ctx.arc(x + 6, y + 10, r + 14, 0, 2*math.pi); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
    ctx.arc(x, y, r + 14, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d23a2c')); ctx.fill()
    ctx.arc(x, y, r, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 0.97, 1); ctx.fill()
    for k in range(12):
        a = k*math.pi/6
        ctx.move_to(x + r*0.78*math.cos(a), y + r*0.78*math.sin(a)); ctx.line_to(x + r*0.92*math.cos(a), y + r*0.92*math.sin(a))
        ctx.set_source_rgba(0.15, 0.15, 0.2, 1); ctx.set_line_width(6 if k % 3 == 0 else 3); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for ang, L, lw in ((t*0.05 - math.pi/2 + 1.0, 0.5, 9), (t*0.6 - math.pi/2, 0.75, 6)):
        ctx.move_to(x, y); ctx.line_to(x + r*L*math.cos(ang), y + r*L*math.sin(ang)); ctx.set_source_rgba(0.1, 0.1, 0.15, 1); ctx.set_line_width(lw); ctx.stroke()
    sa = t*6.28/2
    ctx.move_to(x, y); ctx.line_to(x + r*0.85*math.cos(sa), y + r*0.85*math.sin(sa)); ctx.set_source_rgba(*hexc('#e2362c')); ctx.set_line_width(3); ctx.stroke()
    ctx.arc(x, y, 8, 0, 2*math.pi); ctx.set_source_rgba(0.1, 0.1, 0.15, 1); ctx.fill()

def wall(ctx, t, dx=0.0, dim=0.0):
    s, PAD = wall_surf()
    ctx.set_source_surface(s, -PAD + dx, 0); ctx.paint()
    clock(ctx, CX + dx, CY, 95, t)
    if dim > 0: ctx.set_source_rgba(0, 0, 0.05, dim); ctx.paint()

# ------------------------------------------------------------------ POV hands making a triangle (hole = A, B, C)
def tri_pts(cx, cy, s=1.0):
    return (cx, cy - 165*s), (cx - 185*s, cy + 120*s), (cx + 185*s, cy + 120*s)

def hands(ctx, cx, cy, p, s=1.0, t=0.0):
    if p <= 0.01: return
    A, B, C = tri_pts(cx, cy, s)
    yoff = lerp(900, 0, sprog(p, 0, 1))
    ctx.save(); ctx.translate(0, yoff)
    ctx.push_group()
    fw = 92*s
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for sd in (-1, 1):
        base = B if sd < 0 else C
        # unit vectors
        ex, ey = base[0] - A[0], base[1] - A[1]; L = math.hypot(ex, ey); ux, uy = ex/L, ey/L
        nx, ny = -uy*(-sd), ux*(-sd)                      # outward normal of the index edge
        if nx*sd < 0: nx, ny = -nx, -ny
        o = fw/2
        # forearm + palm
        palm = (cx + sd*390*s, cy + 390*s)
        ctx.set_source_rgba(*hexc(SKIN1)); ctx.set_line_width(300*s)
        ctx.move_to(*palm); ctx.line_to(cx + sd*620*s, cy + 1300*s); ctx.stroke()
        ctx.arc(palm[0], palm[1], 190*s, 0, 2*math.pi); ctx.fill()
        # index finger along A-base (offset outward), down to the palm
        k0 = (A[0] + nx*o, A[1] + ny*o); k1 = (base[0] + ux*120*s + nx*o, base[1] + uy*120*s + ny*o)
        ctx.set_line_width(fw); ctx.set_source_rgba(*hexc(SKIN0))
        ctx.move_to(*k0); ctx.line_to(*k1); ctx.line_to(*palm); ctx.stroke()
        # thumb along the base (offset down) towards the centre
        t0_ = (cx, cy + 120*s + o); t1_ = (base[0] + sd*60*s, base[1] + o)
        ctx.set_source_rgba(*hexc('#eaa97e')); ctx.move_to(*t0_); ctx.line_to(*t1_); ctx.line_to(palm[0] - sd*40*s, palm[1] - 20*s); ctx.stroke()
    # cut the exact triangular opening
    ctx.set_operator(cairo.OPERATOR_CLEAR)
    ctx.move_to(*A); ctx.line_to(*B); ctx.line_to(*C); ctx.close_path(); ctx.fill()
    ctx.set_operator(cairo.OPERATOR_OVER)
    # shading: darker toward the outside
    pat = ctx.pop_group()
    ctx.set_source(pat); ctx.paint()
    # details: knuckle creases, nails at the tips
    ctx.set_source_rgba(*hexc(SKIN2, 0.55)); ctx.set_line_width(5*s)
    for sd in (-1, 1):
        base = B if sd < 0 else C
        for f in (0.45, 0.62):
            x = lerp(A[0], base[0], f); y = lerp(A[1], base[1], f)
            ctx.move_to(x - sd*20*s, y - 38*s); ctx.line_to(x - sd*(-55)*s, y + 8*s); ctx.stroke()
        rrect(ctx, A[0] + sd*16*s - 22*s, A[1] - 48*s, 44*s, 52*s, 18*s); ctx.set_source_rgba(1, 0.86, 0.8, 0.8); ctx.fill()
        ctx.set_source_rgba(*hexc(SKIN2, 0.55))
        rrect(ctx, cx + sd*48*s - 26*s, cy + 120*s + 26*s, 52*s, 44*s, 18*s); ctx.set_source_rgba(1, 0.86, 0.8, 0.8); ctx.fill()
        ctx.set_source_rgba(*hexc(SKIN2, 0.55))
    ctx.restore()

def eyes_ind(ctx, t, closedL=0.0, closedR=0.0, p=1.0, y=560):
    """viewer's own eyes: left on screen left"""
    if p <= 0.02: return
    for x, c, lab, col in ((380, closedL, 'ഇടത്', '#2f6fd0'), (700, closedR, 'വലത്', '#d0702a')):
        BS.eye(ctx, x, y, 0.33*p, t, closed=c)
        tag(ctx, x, y + 100, lab, p, col='#ffffff', bg=col, size=30)

# ------------------------------------------------------------------ science scenes
def person(ctx, x, y, s, col):
    ctx.arc(x, y - 60*s, 30*s, 0, 2*math.pi); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    rrect(ctx, x - 38*s, y - 24*s, 76*s, 96*s, 30*s); ctx.fill()

def topdown(ctx, t, t0, mode):
    dark(ctx); sparkles(ctx, t, n=8, ymin=450, ymax=1450, col=(0.6, 0.7, 1))
    rrect(ctx, 90, 470, 900, 70, 14); ctx.set_source(grad(470, 540, '#8a7a6a', '#5a4a3e')); ctx.fill()
    ctx.arc(540, 505, 30, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#d23a2c')); ctx.fill()
    ctx.arc(540, 505, 20, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 0.95, 1); ctx.fill()
    tag(ctx, 800, 610, 'ദൂരെ ക്ലോക്ക്', prog(t, t0 + 0.2, 0.3), col='#ffd23f', bg='#2a1a50', size=32)
    eL, eR, ey = 430, 650, 1380
    ctx.save(); ctx.translate(540, ey + 150); ctx.scale(1.0, 0.8); ctx.arc(0, 0, 230, 0, 2*math.pi); ctx.restore()
    ctx.set_source(grad(ey, ey + 330, '#4a2e1e', '#20120a')); ctx.fill()
    for ex in (eL, eR): FS.eyeball(ctx, ex, ey, 52, look=((540 - ex)/900, -1), p=prog(t, t0, 0.3))
    # the triangle gap between the hands, in line with the RIGHT eye and the clock
    fy = 1040; gx = lerp(eR, 540, (ey - fy)/(ey - 505))
    pa = prog(t, t0 + 0.4, 0.3)
    if pa > 0:
        rrect(ctx, 140, fy - 24, gx - 40 - 140, 48, 24); ctx.set_source_rgba(*hexc(SKIN0, pa)); ctx.fill()
        rrect(ctx, gx + 40, fy - 24, 900 - gx - 40, 48, 24); ctx.fill()
        tag(ctx, 250, fy + 90, 'കൈകൾ', pa, col='#ffffff', bg='#c06a2a', size=32)
    ph = -t*40
    a = prog(t, t0 + 0.8, 0.4)
    FS.dash(ctx, eR, ey - 50, 540, 530, '#3fe08a', a, phase=ph)
    q = prog(t, t0 + 1.4, 0.4)
    if q > 0:
        ctx.save(); ctx.translate(eR + 20, ey - 110); ctx.scale(back(q), back(q))       # crown on the boss eye
        ctx.move_to(-50, 20); ctx.line_to(-50, -25); ctx.line_to(-25, 0); ctx.line_to(0, -40); ctx.line_to(25, 0); ctx.line_to(50, -25); ctx.line_to(50, 20); ctx.close_path()
        ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill(); ctx.restore()
        tag(ctx, eR + 190, ey + 10, 'ബോസ് കണ്ണ്', q, col='#1b1440', bg='#ffd23f', size=32)
    tag(ctx, eL - 170, ey + 10, 'ഇടതു കണ്ണ്', prog(t, t0 + 0.6, 0.3), col='#ffffff', bg='#2f6fd0', size=32)
    if mode == 'other':
        r = prog(t, t0 + 0.6, 0.5)
        FS.dash(ctx, eL, ey - 50, lerp(eL, 540, 0.62), lerp(ey - 50, 530, 0.62), '#ff4a4a', r, phase=ph)
        if r > 0.5:
            bx, by = lerp(eL, 540, (ey - 50 - fy)/(ey - 50 - 530)), fy
            ctx.set_source_rgba(*hexc('#ff4a4a', r)); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(bx - 30, by - 90); ctx.line_to(bx + 30, by - 150); ctx.move_to(bx + 30, by - 90); ctx.line_to(bx - 30, by - 150); ctx.stroke()
        tag(ctx, 300, 800, 'കൈയിൽ തട്ടുന്നു', prog(t, t0 + 1.6, 0.3), col='#ffffff', bg='#c0392b', size=34)

def stat_scene(ctx, t, t0):
    dark(ctx); sparkles(ctx, t, n=10, ymin=450, ymax=1400)
    for k in range(10):
        r, cidx = divmod(k, 5)
        x = 190 + cidx*175; y = 720 + r*260
        p = back(prog(t, t0 + 0.1 + k*0.08, 0.3))
        if p < 0.02: continue
        col = '#ff9a2a' if k < 7 else '#4fb4ff'
        person(ctx, x, y, 1.3*p, col)
    tag(ctx, 540, 1230, '7 പേർ: വലതു കണ്ണ്', prog(t, t0 + 1.2, 0.3), col='#ffffff', bg='#d0702a', size=44)
    tag(ctx, 540, 1350, '3 പേർ: ഇടതു കണ്ണ്', prog(t, t0 + 1.6, 0.3), col='#ffffff', bg='#2f6fd0', size=40)

def handeye_scene(ctx, t, t0):
    dark(ctx); sparkles(ctx, t, n=10, ymin=450, ymax=1400)
    p = back(prog(t, t0 + 0.1, 0.4))
    if p > 0.02: BS.palm_hand(ctx, 280, 860, 1.0*p, 1.0)
    q = back(prog(t, t0 + 0.5, 0.4))
    if q > 0.02: BS.eye(ctx, 800, 860, 0.5*q, t)
    r = prog(t, t0 + 0.9, 0.3)
    if r > 0:
        ctx.set_source_rgba(*hexc('#ffd23f', r)); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(490, 830); ctx.line_to(600, 830); ctx.move_to(490, 890); ctx.line_to(600, 890)
        ctx.move_to(580, 790); ctx.line_to(510, 930); ctx.stroke()
    tag(ctx, 280, 1130, 'കൈ: വലത്', prog(t, t0 + 0.4, 0.3), col='#ffffff', bg='#d0702a', size=40)
    tag(ctx, 800, 1130, 'കണ്ണ്: ഇടത്', prog(t, t0 + 0.8, 0.3), col='#ffffff', bg='#2f6fd0', size=40)
    tag(ctx, 540, 1300, 'ഒരുപോലെ ആകണമെന്നില്ല!', prog(t, t0 + 1.3, 0.3), col='#1b1440', bg='#ffd23f', size=42)

def name_scene(ctx, t, t0):
    ctx.set_source_rgba(*hexc('#12103a')); ctx.paint()
    ctx.save(); ctx.translate(540, 900); ctx.rotate(t*0.2)
    for k in range(16):
        ctx.move_to(0, 0); ctx.arc(0, 0, 1600, k*2*math.pi/16, (k + 0.5)*2*math.pi/16); ctx.close_path(); ctx.set_source_rgba(0.35, 0.3, 0.9, 0.18); ctx.fill()
    ctx.restore()
    p0 = back(prog(t, t0, 0.4))
    if p0 > 0.05: BS.eye(ctx, 540, 590, 0.42*p0, t)
    p = back(prog(t, t0 + 0.5, 0.4))
    if p > 0.05:
        ctx.save(); ctx.translate(540, 900); ctx.scale(p, p)
        otext(ctx, 'ഡോമിനന്റ് ഐ', 0, 0, 120, '#ffd23f', lw=18)
        otext(ctx, 'മൈൽസ് ടെസ്റ്റ്', 0, 150, 96, '#ffffff', lw=16)
        ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(38)
        s = "Ocular dominance - Miles test"; xb, yb, w_, h_, xa, ya = ctx.text_extents(s)
        ctx.move_to(-w_/2 - xb, 240); ctx.set_source_rgba(0.8, 0.8, 1, 0.85); ctx.show_text(s)
        ctx.restore()
    tag(ctx, 540, 1330, 'കണ്ണിനും ഉണ്ട് ഒരു ബോസ്!', prog(t, t0 + 1.4, 0.3), col='#ffffff', bg='#2a2a6a', size=40)
    sparkles(ctx, t, n=16, ymin=450, ymax=1350)

# ------------------------------------------------------------------ beats
COL_O, COL_G, COL_B, COL_R, COL_Y = T.COL_O, T.COL_G, T.COL_B, T.COL_R, T.COL_Y
BEATS = [
 dict(id='h1', sc='hook', ml='നിങ്ങളുടെ ഒരു കണ്ണാണ് ബോസ്! ഏതാണെന്ന് നോക്കാം!', l1='നിങ്ങളുടെ *ബോസ്* കണ്ണ്', l2='ഏതാണ്? നോക്കാം!', col=COL_O),
 dict(id='s1', sc='tri', ml='സ്റ്റെപ്പ് ഒന്ന്. കൈ നീട്ടി, വിരലുകൾ ചേർത്ത്, ഒരു ചെറിയ ത്രികോണം ഉണ്ടാക്കൂ.', l1='കൈ നീട്ടി വിരലുകൾ ചേർത്ത്', l2='ചെറിയ *ത്രികോണം*', col=COL_Y, badge='സ്റ്റെപ്പ് 1'),
 dict(id='s2', sc='frame', ml='സ്റ്റെപ്പ് രണ്ട്. രണ്ടു കണ്ണും തുറന്ന്, ദൂരെയുള്ള ക്ലോക്ക് നടുവിൽ വരുത്തൂ.', l1='രണ്ടു കണ്ണും തുറന്ന്', l2='ക്ലോക്ക് *നടുവിൽ* വരുത്തൂ', col=COL_G, badge='സ്റ്റെപ്പ് 2'),
 dict(id='s3', sc='frame', ml='അഞ്ചു സെക്കൻഡ് അനക്കരുത്!', l1='കൈ അനക്കരുത്!', l2='5 സെക്കൻഡ്', col=COL_R, cd=True),
 dict(id='c1', sc='framecd', at=0.3, ml='ക്ലോക്ക് നടുവിൽ തന്നെയല്ലേ? നല്ലത്.', l1='ക്ലോക്ക് നടുവിൽ', l2='തന്നെയല്ലേ?', col=COL_B),
 dict(id='L1', sc='closeL', at=5.0, ml='സ്റ്റെപ്പ് മൂന്ന്. ഇനി ഇടതു കണ്ണ് മാത്രം അടയ്ക്കൂ. ക്ലോക്ക് അനങ്ങിയോ?', l1='*ഇടതു* കണ്ണ് അടയ്ക്കൂ', l2='ക്ലോക്ക് അനങ്ങിയോ?', col=COL_B, badge='സ്റ്റെപ്പ് 3'),
 dict(id='R1', sc='closeR', ml='ഇനി ഇടതു കണ്ണ് തുറന്ന്, വലതു കണ്ണ് അടയ്ക്കൂ. ക്ലോക്ക് ചാടിപ്പോയോ?', l1='ഇനി *വലതു* കണ്ണ് അടയ്ക്കൂ', l2='ക്ലോക്ക് ചാടിപ്പോയോ?', col=COL_O),
 dict(id='r1', sc='resR', ml='വലതു കണ്ണ് അടച്ചപ്പോൾ ക്ലോക്ക് ചാടിപ്പോയെങ്കിൽ, നിങ്ങളുടെ ബോസ് കണ്ണ് വലതാണ്!', l1='വലത് അടച്ചപ്പോൾ ചാടിയാൽ', l2='ബോസ്: *വലതു കണ്ണ്*', col=COL_O),
 dict(id='r2', sc='resL', ml='ഇടത് അടച്ചപ്പോൾ ചാടിയെങ്കിൽ, ഇടതാണ് ബോസ്.', l1='ഇടത് അടച്ചപ്പോൾ ചാടിയാൽ', l2='ബോസ്: *ഇടതു കണ്ണ്*', col=COL_B),
 dict(id='n1', sc='td', ml='എന്തുകൊണ്ട്? ഉന്നം പിടിക്കാൻ, തലച്ചോർ ബോസ് കണ്ണാണ് ഉപയോഗിക്കുന്നത്.', l1='ഉന്നം പിടിക്കാൻ തലച്ചോർ', l2='*ബോസ് കണ്ണ്* ഉപയോഗിക്കുന്നു', col=COL_Y),
 dict(id='n2', sc='td2', ml='മറ്റേ കണ്ണ് വശത്തു നിന്നാണ് നോക്കുന്നത്. അതുകൊണ്ട് ക്ലോക്ക് ചാടുന്നു.', l1='മറ്റേ കണ്ണ് വശത്തു നിന്ന്', l2='അതുകൊണ്ട് *ചാടുന്നു!*', col=COL_R),
 dict(id='n3', sc='stat', ml='പത്തിൽ ഏഴു പേർക്കും, വലതു കണ്ണാണ് ബോസ്.', l1='10-ൽ 7 പേർക്കും', l2='*വലതു കണ്ണ്* ബോസ്', col=COL_O),
 dict(id='n4', sc='handeye', ml='പക്ഷേ വലതു കൈയ്യൻ ആണെങ്കിലും, ബോസ് കണ്ണ് ഇടത് ആകാം!', l1='വലതു കൈയ്യൻ ആണെങ്കിലും', l2='കണ്ണ് *ഇടത്* ആകാം!', col=COL_B),
 dict(id='n5', sc='name', ml='ഇതിന്റെ പേരാണ്, ഡോമിനന്റ് ഐ. ഈ ടെസ്റ്റ്, മൈൽസ് ടെസ്റ്റ്.', l1='ഇതിന്റെ പേര്', l2='ഡോമിനന്റ് ഐ', col=COL_Y),
 dict(id='e1', sc='end1', ml='നിങ്ങളുടെ ബോസ് കണ്ണ് ഏത്? കമന്റ് ചെയ്യൂ!', l1='ബോസ് കണ്ണ് ഏത്?', l2='കമന്റ് ചെയ്യൂ!', col=COL_G),
 dict(id='e2', sc='share', ml='കൂട്ടുകാർക്കും അയച്ചു കൊടുക്കൂ!', l1='കൂട്ടുകാർക്കും', l2='*അയച്ചു* കൊടുക്കൂ!', col=COL_O),
 dict(id='e3', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', l1='കൂടുതൽ രഹസ്യങ്ങൾക്ക്', l2='ഫോളോ ചെയ്യൂ!', col=COL_Y, post=0.8),
]
STILL = ('frame', 'framecd', 'closeL')
JUMP = -300      # clock shift when only the (non-dominant) left eye looks

def draw_factory(tl):
    cd0 = tl.cd0
    def draw(ctx, t):
        i = 0
        for j, b in enumerate(tl.beats):
            if t >= b['t0'] - 0.12: i = j
        b = tl.beats[i]; t0, t1 = b['t0'], b['t1']; sc = b['sc']
        still = sc in STILL
        z = 1.0 if still else 1.0 + 0.07*(1 - sprog(t, t0 - 0.12, 0.35)) + 0.025*prog(t, t0, max(1, t1 - t0 + 0.5))
        ctx.save(); ctx.translate(W/2, H*0.45); ctx.scale(z, z); ctx.translate(-W/2, -H*0.45)
        if sc in ('hook', 'hook2'):
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.35)
            T.kid(ctx, 250, T.FEET, 0.85, t, aR=0.9 if sc == 'hook' else 0.3, mood='wow' if sc == 'hook' else 'smile')
            p = back(prog(t, t0 + 0.15, 0.4)) if sc == 'hook' else 1.0
            if p > 0.05:
                BS.eye(ctx, 600, 820, 0.3*p, t, look=0.3*math.sin(t*2))
                BS.eye(ctx, 860, 820, 0.3*p, t, look=0.3*math.sin(t*2))
            otext(ctx, '?', 730, 700 + 12*math.sin(t*4), 150, '#ffd23f', alpha=prog(t, t0 + 0.6, 0.2) if sc == 'hook' else 1.0)
            if sc == 'hook': tag(ctx, 730, 1060, 'ഇടതോ? വലതോ?', prog(t, t0 + 0.9, 0.3), col='#ffffff', bg='#e2362c', size=44)
            else: badge(ctx, 730, 1060, 'കൂടെ ചെയ്യൂ', prog(t, t0 + 0.3, 0.3), col='#2fa86a')
            sparkles(ctx, t, ymin=480, ymax=1250)
        elif sc == 'tri':
            dark(ctx); sparkles(ctx, t, n=10, ymin=450, ymax=1400)
            hands(ctx, CX, CY, prog(t, t0 + 0.3, 1.0), 1.0, t)
            p = prog(t, t0 + 1.6, 0.4)
            if p > 0:
                A, B, C = tri_pts(CX, CY)
                ctx.set_dash([18, 12], -t*30); ctx.set_line_width(7); ctx.set_source_rgba(*hexc('#ffd23f', p))
                ctx.move_to(*A); ctx.line_to(*B); ctx.line_to(*C); ctx.close_path(); ctx.stroke(); ctx.set_dash([])
            badge(ctx, 540, 1400, b['badge'], prog(t, t0 + 0.2, 0.35), col='#e2362c')
        elif sc in ('frame', 'framecd', 'closeL', 'closeR', 'resR', 'resL'):
            dx = 0.0; cl = cr = 0.0
            if sc == 'closeL': cl = sprog(t, t0 + 1.0, 0.3)
            if sc == 'closeR':
                cl = 1 - sprog(t, t0 + 0.6, 0.3); cr = sprog(t, t0 + 1.2, 0.3)
                dx = JUMP*back(prog(t, t0 + 1.5, 0.35))
            if sc == 'resR': cr = 1.0; dx = JUMP
            if sc == 'resL': cl = 1.0; dx = 0.0
            wall(ctx, t, dx=dx, dim=0.25 if sc == 'resL' else 0.0)
            hands(ctx, CX, CY, 1.0 if sc != 'frame' or b['id'] != 's2' else prog(t, t0 + 0.2, 0.8), 1.0, t)
            eyes_ind(ctx, t, cl, cr, p=1.0 if sc != 'frame' else prog(t, t0 + 0.6, 0.3))
            if b.get('badge'): badge(ctx, 540, 1430, b['badge'], prog(t, t0 + 0.2, 0.35), col='#e2362c')
            if b['id'] == 's3':
                a = back(prog(t, t0 + 0.2, 0.4))
                if a > 0.12: T.countdown(ctx, 540, 1400, 64*a, t, t, label=None)
            elif sc == 'framecd':
                T.countdown(ctx, 540, 1400, 64, t, cd0)
            if sc == 'closeL': tag(ctx, 540, 1400 if not b.get('badge') else 1300, 'നടുവിൽ തന്നെ', prog(t, t0 + 2.2, 0.3), col='#ffffff', bg='#2fa86a', size=44)
            if sc == 'closeR': tag(ctx, 540, 1400, 'ചാടിപ്പോയി!', prog(t, t0 + 1.9, 0.3), col='#ffffff', bg='#e2362c', size=50)
            if sc == 'resR':
                tag(ctx, 540, 1400, 'ബോസ്: വലതു കണ്ണ്', prog(t, t0 + 0.6, 0.3), col='#1b1440', bg='#ffd23f', size=48)
                check(ctx, 540, 1250, back(prog(t, t0 + 1.0, 0.35)))
            if sc == 'resL':
                tag(ctx, 540, 1400, 'ബോസ്: ഇടതു കണ്ണ്', prog(t, t0 + 0.6, 0.3), col='#ffffff', bg='#2f6fd0', size=48)
        elif sc == 'td': topdown(ctx, t, t0, 'boss')
        elif sc == 'td2': topdown(ctx, t, t0, 'other')
        elif sc == 'stat': stat_scene(ctx, t, t0)
        elif sc == 'handeye': handeye_scene(ctx, t, t0)
        elif sc == 'name': name_scene(ctx, t, t0)
        elif sc in ('end1', 'share'):
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.3)
            T.kid(ctx, 540, T.FEET, 1.0, t, aR=0.9 + 0.1*math.sin(t*3), mood='smile' if sc == 'end1' else 'wow')
            if sc == 'end1': comment_box(ctx, 1150, ['വ', 'വലത്', 'വലതു കണ്ണ്!'], t, t0)
            else:
                for k, x in enumerate((200, 880)): otext(ctx, '?', x, 640 + 10*math.sin(t*6 + k), 120, '#ffd23f', alpha=prog(t, t0 + 0.3 + 0.2*k, 0.2))
                tag(ctx, 540, 1330, 'കൂട്ടുകാർക്ക് അയക്കൂ', prog(t, t0 + 0.2, 0.3), col='#ffffff', bg='#ff7a2a', size=50)
        elif sc == 'follow':
            ctx.set_source(T.grad(0, H, '#1a1440', '#3a1a5a')); ctx.paint()
            sparkles(ctx, t, n=18, ymin=420, ymax=1400, col=(0.9, 0.8, 1))
            T.brain(ctx, 540, 640 + 10*math.sin(t*3), 0.8, t)
            T.follow_btn(ctx, 540, 960, t, following=(t - t0) > 2.4)
            T.hand_tap(ctx, 540, 960, t, t0 + 1.8)
            otext(ctx, 'ദിവസവും പുതിയ ട്രിക്കുകൾ', 540, 1190, 60, '#ffd23f', alpha=prog(t, t0 + 0.5, 0.3))
        ctx.restore()
        fl = 1 - prog(t, t0 - 0.12, 0.12)
        if 0 < fl < 1 and i and not still: ctx.set_source_rgba(1, 1, 1, 0.22*fl); ctx.paint()
        g = cairo.LinearGradient(0, 0, 0, 420); g.add_color_stop_rgba(0, 0, 0, 0, 0.45); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.set_source(g); ctx.rectangle(0, 0, W, 420); ctx.fill()
        cap2(ctx, b['l1'], b['l2'], b['col'], t, t0, t1)
    return draw

def sfx_list(tl):
    sfx = []; cd0 = tl.cd0
    for i, b in enumerate(tl.beats):
        if i and b['sc'] not in STILL: sfx.append((b['t0'] - 0.12, 'whoosh', 0.5))
        if b['id'] == 'h1': sfx.append((b['t0'] + 0.3, 'pop', 0.7))
        if b.get('badge'): sfx.append((b['t0'] + 0.2, 'pop', 0.7))
        if b['sc'] in ('stat', 'handeye', 'name', 'td'): sfx.append((b['t0'] + 0.5, 'pop', 0.5))
        if b['sc'] == 'closeR': sfx.append((b['t0'] + 1.5, 'whoosh', 0.6))
        if b['sc'] == 'resR': sfx.append((b['t0'] + 1.0, 'right', 0.6))
        if b['sc'] == 'end1':
            for k in range(6): sfx.append((b['t0'] + 0.35 + k*0.25, 'tick', 0.25))
        if b['sc'] == 'follow': sfx.append((b['t0'] + 2.4, 'pop', 0.6))
    for k in range(int(CD)):
        sfx.append((cd0 + k, 'tick', 0.3))
    return sfx

class FakeTL:
    """estimated timings (for stills before the voice model is ready)"""
    def __init__(self, beats, gap=0.2):
        t = 0.15; self.cd0 = None; self.beats = beats
        for b in beats:
            d = max(1.5, len(b['ml'].split())/2.1)
            if 'at' in b and self.cd0 is not None: t = max(t, self.cd0 + b['at'])
            b['t0'] = t; b['t1'] = t + d; t = b['t1'] + gap + b.get('post', 0)
            if b.get('cd'): self.cd0 = b['t1'] + 0.25; t = max(t, self.cd0)
        self.end = t

if __name__ == '__main__':
    tl = FakeTL(BEATS) if 'fake' in sys.argv else T.TL(BEATS, gap=0.2)
    total = tl.end + 0.4
    draw = draw_factory(tl)
    print('TOTAL', round(total, 1), 'cd0', round(tl.cd0, 1))
    for b in tl.beats: print(b['id'], round(b['t0'], 1), round(b['t1'], 1))
    if 'stills' in sys.argv:
        k = 0
        for b in tl.beats:
            for tt in (b['t0'] + 0.9, b['t1'] - 0.05):
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); draw(ctx, tt)
                surf.write_to_png(f'{OUT}/e{k:02d}.png'); k += 1
    elif 'render' in sys.argv:
        aud = f'{OUT}/{NAME}.wav'; T.build_mix(aud, tl, sfx_list(tl), total)
        wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
