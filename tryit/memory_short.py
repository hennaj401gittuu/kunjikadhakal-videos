"""9:16 TRY IT Short for Kandupidi (17 Dec 2026, run B): YOUR MEMORY WILL LIE (false memory / DRM effect).
STEP 1: 12 words all related to SLEEP are shown + read one by one, but the word "sleep" itself never is.
STEP 2: quick sum (7 + 5 - 3) as a distractor with a short countdown.  STEP 3: which of 3 words did you see?
lullaby (yes) / mango (no) / SLEEP (no! - the false memory).  Then the proof grid, the word-network science scene,
the name card. (Deese 1959; Roediger & McDermott 1995.)  Words only, no pictures: pictures weaken the effect.
New reusable art: word_card(), quiz() yes/no rows, proof grid, network().   python3 memory_short.py stills | render"""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/money'); sys.path.insert(0, '/home/claude/tryit'); sys.path.insert(0, '/home/claude/pz')
import mlpatch
import wd
from wd import text, text_w
import tryit_short as T
import mae_short as M
from pz import clamp, prog, sprog, back, hexc, rrect, lerp, smooth

W, H = 1080, 1920
NAME = 'KP_Your_Memory_Will_Lie_Mini'
OUT = T.OUT
CD = 4.0
T.CD_LEN = CD
otext, tag, cap2, comment_box, dark = M.otext, M.tag, M.cap2, M.comment_box, M.dark
badge, check, sparkles = T.badge, T.check, T.sparkles
COL_O, COL_G, COL_B, COL_R, COL_Y = T.COL_O, T.COL_G, T.COL_B, T.COL_R, T.COL_Y

WORDS = ['കിടക്ക', 'തലയിണ', 'പുതപ്പ്', 'രാത്രി', 'സ്വപ്നം', 'ക്ഷീണം', 'താരാട്ട്', 'കോട്ടുവായ', 'കൂർക്കംവലി', 'വിശ്രമം', 'മെത്ത', 'പായ']
LURE = 'ഉറക്കം'
assert len(WORDS) == 12 == len(set(WORDS)) and not any('ഉറ' in w for w in WORDS) and 'മാങ്ങ' not in WORDS and 'താരാട്ട്' in WORDS
QUIZ = [('താരാട്ട്', True), ('മാങ്ങ', False), (LURE, False)]
assert all((w in WORDS) == ok for w, ok in QUIZ)
CCOL = ['#ff7a5a', '#3d9be0', '#2fa86a', '#b06ae0', '#f0a020', '#e0508a']

def fsize(ctx, s, size, maxw):
    while text_w(ctx, s, size) > maxw: size -= 2
    return size

def word_card(ctx, x, y, w, h, s, col, sc=1.0, rot=0.0, alpha=1.0, size=170):
    if sc < 0.03 or alpha <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    r = min(40, h*0.2)
    rrect(ctx, -w/2 + 8, -h/2 + 14, w, h, r); ctx.set_source_rgba(0, 0, 0, 0.28*alpha); ctx.fill()
    rrect(ctx, -w/2, -h/2, w, h, r); ctx.set_source_rgba(*hexc('#fffaf0', alpha)); ctx.fill()
    ctx.save(); rrect(ctx, -w/2, -h/2, w, h, r); ctx.clip()
    ctx.rectangle(-w/2, -h/2, w, h*0.13); ctx.rectangle(-w/2, h/2 - h*0.06, w, h*0.06); ctx.set_source_rgba(*hexc(col, alpha)); ctx.fill(); ctx.restore()
    sz = fsize(ctx, s, size, w*0.88)
    text(ctx, s, 0, sz*0.36 + h*0.03, sz, '#2a2140', alpha=alpha)
    ctx.restore()

def cross(ctx, x, y, r, p):
    if p <= 0.02: return
    ctx.save(); ctx.translate(x, y); s = back(p)*r/90; ctx.scale(s, s)
    ctx.arc(0, 0, 90, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e2362c')); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(24); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-36, -36); ctx.line_to(36, 36); ctx.move_to(36, -36); ctx.line_to(-36, 36); ctx.stroke(); ctx.restore()

def tick(ctx, x, y, r, p):
    if p <= 0.02: return
    ctx.save(); ctx.translate(x, y); ctx.scale(r/90, r/90); check(ctx, 0, 0, p); ctx.restore()

def rays(ctx, t, c0, c1, cy=900):
    ctx.set_source_rgba(*hexc(c0)); ctx.paint()
    ctx.save(); ctx.translate(540, cy); ctx.rotate(t*0.2)
    for k in range(16):
        ctx.move_to(0, 0); ctx.arc(0, 0, 1700, k*2*math.pi/16, (k + 0.5)*2*math.pi/16); ctx.close_path()
        ctx.set_source_rgba(*hexc(c1, 0.35)); ctx.fill()
    ctx.restore()

def hook_scene(ctx, t, t0):
    ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.35)
    T.kid(ctx, 540, T.FEET + 30, 0.92, t, aR=0.35 + 0.1*math.sin(t*3), aL=0.35, mood='wow')
    p = back(prog(t, t0 + 0.15, 0.4))
    if p > 0.03: T.brain(ctx, 540, 530 + 10*math.sin(t*3), 0.62*p, t)
    for k, (x, y, s) in enumerate(((165, 640, 130), (915, 640, 130), (130, 930, 100), (950, 930, 100))):
        otext(ctx, '?', x, y + 14*math.sin(t*4 + k), s, '#ffd23f', alpha=prog(t, t0 + 0.3 + k*0.12, 0.2))
    tag(ctx, 540, 1300, 'ഓർമ്മ പരീക്ഷണം', prog(t, t0 + 0.9, 0.3), col='#ffffff', bg='#e2362c', size=56)
    sparkles(ctx, t, ymin=480, ymax=1250)

def step1_scene(ctx, t, t0):
    ctx.set_source_surface(T.blur_room()); ctx.paint(); ctx.set_source_rgba(0.06, 0.04, 0.18, 0.55); ctx.paint()
    badge(ctx, 540, 480, 'സ്റ്റെപ്പ് 1', prog(t, t0 + 0.2, 0.35), col='#e2362c')
    for k in range(3):                                    # face-down deck
        p = back(prog(t, t0 + 0.5 + 0.15*k, 0.35))
        if p > 0.03:
            ctx.save(); ctx.translate(540 + (k - 1)*40, 790 - k*10); ctx.rotate((k - 1)*0.07); ctx.scale(p, p)
            rrect(ctx, -330, -160, 660, 320, 40); ctx.set_source_rgba(*hexc(CCOL[k + 1])); ctx.fill_preserve()
            ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(10); ctx.stroke(); ctx.restore()
    otext(ctx, '12', 580, 850, 230, '#ffffff', lw=18, alpha=prog(t, t0 + 1.0, 0.25))
    T.kid(ctx, 540, 1520, 0.58, t, aR=0.2, mood='smile')

def words_scene(ctx, t, tl, k, b):
    ctx.set_source_surface(T.blur_room()); ctx.paint(); ctx.set_source_rgba(0.06, 0.04, 0.18, 0.55); ctx.paint()
    T.kid(ctx, 540, 1520, 0.49, t, aR=0.1, mood='smile')
    t0 = b['t0'] - 0.1
    if k > 0:                                             # previous card flies into the head
        q = sprog(t, t0, 0.3)
        if q < 1: word_card(ctx, 540, lerp(720, 1130, q), 900, 400, WORDS[k-1], CCOL[(k-1) % 6], sc=1 - 0.92*q, alpha=1 - 0.5*q)
    p = prog(t, t0 + 0.02, 0.22)
    word_card(ctx, 540, 720, 900, 400, WORDS[k], CCOL[k % 6], sc=max(0.0, 0.6 + 0.4*back(p)) if p > 0 else 0, rot=0.025*(1 if k % 2 else -1), alpha=clamp(p*2))
    for j in range(12):
        ctx.arc(540 + (j - 5.5)*58, 985, 17, 0, 2*math.pi)
        ctx.set_source_rgba(*(hexc(CCOL[j % 6]) if j <= k else (1, 1, 1, 0.25))); ctx.fill()

def sum_scene(ctx, t, t0, cd0):
    rays(ctx, t, '#14305a', '#2f78c0', cy=780)
    if t < cd0: badge(ctx, 540, 490, 'സ്റ്റെപ്പ് 2', prog(t, t0 + 0.2, 0.35), col='#e2362c')
    for k, (s, x) in enumerate((('7', 190), ('+', 330), ('5', 470), ('-', 610), ('3', 750), ('=', 890))):
        p = prog(t, t0 + 1.2 + 0.28*k, 0.25)
        if p > 0: otext(ctx, '\u2212' if s == '-' else s, x, 800 - 30*(1 - back(p)), 190 if s.isdigit() else 130, '#ffffff' if s.isdigit() else '#ffd23f', lw=18, alpha=p)
    if t < cd0 + CD:
        otext(ctx, '?', 540, 1080 + 10*math.sin(t*5), 230, '#ffd23f', lw=18, alpha=prog(t, t0 + 2.8, 0.2))
    T.countdown(ctx, 540, 1290, 115*max(0.02, back(prog(t, t0 + 0.6, 0.35))), t, cd0 if t >= cd0 else t)

def quiz(ctx, t, n, ta, res, tr):
    """n = rows visible, ta = time the newest row appeared; res = rows with verdict shown, tr = time of the newest verdict"""
    for k in range(3):
        y = 590 + k*290; w, ok = QUIZ[k]
        if k >= n: 
            rrect(ctx, 90, y - 115, 900, 230, 40); ctx.set_source_rgba(1, 1, 1, 0.10); ctx.fill()
            otext(ctx, '?', 540, y + 45, 130, '#ffffff', alpha=0.45); continue
        p = prog(t, ta, 0.3) if k == n - 1 else 1
        done = k < res
        word_card(ctx, 400 if True else 540, y, 620, 230, w, CCOL[[4, 2, 3][k]], sc=back(p), size=120)
        if not done:
            for (lab, yy, c) in (('കണ്ടു', y - 58, '#2fa86a'), ('ഇല്ല', y + 58, '#e2362c')):
                q = back(prog(t, ta + 0.25, 0.3)) if k == n - 1 else 1
                if q > 0.03:
                    ctx.save(); ctx.translate(865, yy); pu = 1 + (0.04*math.sin(t*9) if k == n - 1 else 0); ctx.scale(q*pu, q*pu)
                    rrect(ctx, -120, -48, 240, 96, 48); ctx.set_source_rgba(*hexc(c)); ctx.fill()
                    text(ctx, lab, 0, 18, 54, '#ffffff'); ctx.restore()
        else:
            q = prog(t, tr, 0.35) if k == res - 1 else 1
            (tick if ok else cross)(ctx, 865, y, 88, q)

def lure_scene(ctx, t, t0):
    rays(ctx, t, '#4a0f1c', '#e2362c', cy=800)
    p = back(prog(t, t0 + 0.05, 0.35)); shake = 10*math.sin(t*50)*(1 - prog(t, t0 + 1.2, 0.4))*(t > t0 + 1.0)
    word_card(ctx, 540 + shake, 760, 880, 420, LURE, '#b06ae0', sc=p, size=220)
    q = prog(t, t0 + 1.0, 0.25)
    if q > 0:
        ctx.save(); ctx.translate(540 + shake, 985); ctx.rotate(-0.08); s = lerp(2.2, 1, smooth(q)); ctx.scale(s, s)
        rrect(ctx, -400, -85, 800, 170, 22); ctx.set_source_rgba(*hexc('#e2362c', 0.94*q)); ctx.fill_preserve()
        ctx.set_source_rgba(1, 1, 1, q); ctx.set_line_width(10); ctx.stroke()
        text(ctx, 'ഇല്ലായിരുന്നു!', 0, 36, 108, '#ffffff', alpha=q); ctx.restore()
    T.kid(ctx, 540, 1680, 0.6, t, aR=0.5, aL=0.5, mood='wow')

def proof_scene(ctx, t, t0, t1):
    dark(ctx)
    scan = (t - t0 - 0.5)/max(0.5, (t1 - t0 - 1.0))*12
    for k, w in enumerate(WORDS):
        x = 205 + (k % 3)*335; y = 520 + (k // 3)*190
        on = k <= scan < k + 1.0
        word_card(ctx, x, y, 310, 160, w, CCOL[k % 6], sc=back(prog(t, t0 + 0.03*k, 0.25))*(1.07 if on else 1), size=76)
        if scan >= k + 0.5: cross(ctx, x + 135, y - 62, 24, clamp(scan - k - 0.5, 0, 0.5)*2)
    tag(ctx, 540, 1310, 'ഉറക്കം: 0 തവണ', prog(t, t0 + 1.4, 0.3), col='#ffd23f', size=58)

NET = [('കിടക്ക', 215, 520), ('രാത്രി', 865, 520), ('തലയിണ', 190, 800), ('സ്വപ്നം', 890, 800), ('പുതപ്പ്', 250, 1080), ('ക്ഷീണം', 830, 1080)]
def network(ctx, t, t0, tl):
    """word nodes around the missing word: the links light up and switch the centre on"""
    dark(ctx); sparkles(ctx, t, n=10, ymin=430, ymax=1400, col=(0.6, 0.7, 1))
    cx, cy = 540, 800; glow = prog(t, tl, 0.6)
    T.brain(ctx, cx, cy, 1.45, t, glow=0.5 + 0.5*glow)
    for k, (w, x, y) in enumerate(NET):
        p = prog(t, t0 + 0.15 + 0.25*k, 0.3)
        if p <= 0: continue
        d = math.hypot(cx - x, cy - y); ux, uy = (cx - x)/d, (cy - y)/d
        T.signal(ctx, [(x, y), (cx - ux*110, cy - uy*90)], t, sprog(t, t0 + 0.6 + 0.25*k, 0.5), speed=3.0)
    for k, (w, x, y) in enumerate(NET):
        word_card(ctx, x, y, 290, 140, w, CCOL[k], sc=back(prog(t, t0 + 0.15 + 0.25*k, 0.3)), size=72)
    if glow > 0:
        g = cairo.RadialGradient(cx, cy, 20, cx, cy, 330); g.add_color_stop_rgba(0, 1, 0.85, 0.2, 0.65*glow); g.add_color_stop_rgba(1, 1, 0.85, 0.2, 0)
        ctx.set_source(g); ctx.arc(cx, cy, 330, 0, 2*math.pi); ctx.fill()
    s = back(glow)*(1 + 0.04*math.sin(t*8)) if glow > 0.02 else 0
    if s > 0.02:
        ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s); otext(ctx, LURE, 0, 38, 125, '#ffd23f', lw=22); ctx.restore()
    tag(ctx, 540, 1300, 'തലച്ചോറ് തനിയെ ചേർത്ത വാക്ക്', prog(t, tl + 0.7, 0.3), col='#ffffff', bg='#c0392b', size=44)

def name_scene(ctx, t, t0):
    rays(ctx, t, '#12103a', '#5a4ce0')
    T.brain(ctx, 540, 610 + 10*math.sin(t*3), 0.85*max(0.01, back(prog(t, t0, 0.4))), t)
    p = back(prog(t, t0 + 0.4, 0.4))
    if p > 0.03:
        ctx.save(); ctx.translate(540, 1000); ctx.scale(p, p)
        otext(ctx, 'കള്ള ഓർമ്മ', 0, 0, 170, '#ffd23f', lw=20)
        ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(42)
        s = 'False Memory (DRM Effect)'; xb, yb, w_, h_, xa, ya = ctx.text_extents(s)
        ctx.move_to(-w_/2 - xb, 110); ctx.set_source_rgba(0.8, 0.8, 1, 0.85); ctx.show_text(s); ctx.restore()
    tag(ctx, 540, 1250, 'കാണാത്തത് കണ്ടതായി തോന്നും', prog(t, t0 + 1.2, 0.3), col='#ffffff', bg='#2a2a6a', size=42)
    sparkles(ctx, t, n=16, ymin=450, ymax=1350)

# ------------------------------------------------------------------ beats
BEATS = [
 dict(id='h1', sc='hook', ml='നിങ്ങളുടെ ഓർമ്മ, ഇപ്പോൾ കള്ളം പറയും! കൂടെ ചെയ്യൂ!', l1='നിങ്ങളുടെ ഓർമ്മ', l2='കള്ളം പറയും! കൂടെ ചെയ്യൂ', col=COL_O),
 dict(id='s1', sc='step1', ml='സ്റ്റെപ്പ് ഒന്ന്. ഈ പന്ത്രണ്ട് വാക്കുകൾ, ഓർത്തുവെക്കൂ!', l1='ഈ 12 വാക്കുകൾ', l2='ഓർത്തുവെക്കൂ!', col=COL_G, badge=1, post=0.1),
] + [dict(id=f'w{k}', sc='word', k=k, ml=w + '.', post=0.18) for k, w in enumerate(WORDS)] + [
 dict(id='s2', sc='sum', ml='സ്റ്റെപ്പ് രണ്ട്. ഏഴും അഞ്ചും കൂട്ടി, മൂന്ന് കുറച്ചാൽ എത്ര?', l1='വേഗം പറയൂ', l2='ഉത്തരം എത്ര?', col=COL_Y, cd=True, badge=1),
 dict(id='s3', sc='quiz', n=0, at=CD, ml='ഒൻപത്! ഇനി സത്യം പറയൂ. ഇതിൽ ഏതൊക്കെ വാക്കുകൾ, നിങ്ങൾ കണ്ടു?', l1='ഇതിൽ ഏതൊക്കെ', l2='വാക്കുകൾ കണ്ടു?', col=COL_B),
 dict(id='q1', sc='quiz', n=1, ml='താരാട്ട്?', l1='ഈ വാക്ക്', l2='കണ്ടോ?', col=COL_Y, post=0.8),
 dict(id='q2', sc='quiz', n=2, ml='മാങ്ങ?', l1='ഈ വാക്ക്', l2='കണ്ടോ?', col=COL_Y, post=0.8),
 dict(id='q3', sc='quiz', n=3, ml='ഉറക്കം?', l1='ഈ വാക്ക്', l2='കണ്ടോ?', col=COL_Y, post=1.3),
 dict(id='r1', sc='quiz', n=3, res=1, ml='താരാട്ട്, ഉണ്ടായിരുന്നു.', l1='താരാട്ട്', l2='ഉണ്ടായിരുന്നു', col=COL_G),
 dict(id='r2', sc='quiz', n=3, res=2, ml='മാങ്ങ, ഇല്ല.', l1='മാങ്ങ', l2='ഇല്ല', col=COL_R),
 dict(id='r3', sc='lure', ml='പക്ഷേ, ഉറക്കം? അതും ഇല്ലായിരുന്നു!', l1='പക്ഷേ ഉറക്കം?', l2='അതും ഇല്ലായിരുന്നു!', col=COL_O, post=0.3),
 dict(id='p1', sc='proof', ml='സംശയമുണ്ടെങ്കിൽ, വീഡിയോ പിന്നോട്ട് ഇട്ടു നോക്കൂ!', l1='സംശയമുണ്ടോ?', l2='പിന്നോട്ട് ഇട്ടു നോക്കൂ!', col=COL_Y),
 dict(id='n1', sc='net', ml='കണ്ട വാക്കുകളെല്ലാം, ഉറക്കവുമായി ബന്ധമുള്ളവ. അതുകൊണ്ട് തലച്ചോറ്, ഇല്ലാത്ത വാക്ക് തനിയെ കൂട്ടിച്ചേർത്തു!', l1='തലച്ചോറ് ഇല്ലാത്ത വാക്ക്', l2='കൂട്ടിച്ചേർത്തു!', col=COL_B),
 dict(id='n2', sc='name', ml='ഇതാണ്, കള്ള ഓർമ്മ!', l1='ഇതാണ്', l2='കള്ള ഓർമ്മ!', col=COL_Y, post=0.7),
 dict(id='e1', sc='end1', ml='നിങ്ങളും പെട്ടുപോയോ? സത്യം കമന്റ് ചെയ്യൂ!', l1='നിങ്ങളും പെട്ടുപോയോ?', l2='സത്യം കമന്റ് ചെയ്യൂ!', col=COL_G),
 dict(id='e2', sc='share', ml='കൂട്ടുകാർക്കും അയച്ചു കൊടുക്കൂ!', l1='കൂട്ടുകാർക്കും', l2='അയച്ചു കൊടുക്കൂ!', col=COL_O),
 dict(id='e3', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', l1='കൂടുതൽ രഹസ്യങ്ങൾക്ക്', l2='ഫോളോ ചെയ്യൂ!', col=COL_Y, post=0.6),
]
for b in BEATS:                                   # the lure must never be said or shown before the test
    if b['id'] == 'q3': break
    assert 'ഉറക്ക' not in b['ml'] + b.get('l1', '') + b.get('l2', ''), b['id']

def draw_factory(tl):
    cd0 = tl.cd0; by = tl.by
    def draw(ctx, t):
        i = 0
        for j, b in enumerate(tl.beats):
            if t >= b['t0'] - 0.12: i = j
        b = tl.beats[i]; t0, t1 = b['t0'], b['t1']; sc = b['sc']
        cont = sc in ('word', 'quiz') and i and tl.beats[i-1]['sc'] == sc
        z = 1.0 if cont else 1.0 + 0.07*(1 - sprog(t, t0 - 0.12, 0.35)) + (0.02*prog(t, t0, max(1, t1 - t0 + 0.5)) if sc not in ('word', 'quiz') else 0)
        ctx.save(); ctx.translate(W/2, H*0.45); ctx.scale(z, z); ctx.translate(-W/2, -H*0.45)
        if sc == 'hook': hook_scene(ctx, t, t0)
        elif sc == 'step1': step1_scene(ctx, t, t0)
        elif sc == 'word': words_scene(ctx, t, tl, b['k'], b)
        elif sc == 'sum': sum_scene(ctx, t, t0, cd0)
        elif sc == 'quiz':
            dark(ctx)
            if b['id'] == 's3':
                a = prog(t, t0 + 1.0, 0.3)
                if a < 1: rays(ctx, t, '#14305a', '#2f78c0', cy=780); otext(ctx, '9', 540, 900, 420, '#3fe08a', lw=24, alpha=1 - a)
                if a > 0:
                    ctx.push_group(); dark(ctx); quiz(ctx, t, 0, t0, 0, 0); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
                    badge(ctx, 540, 1400, 'സ്റ്റെപ്പ് 3', prog(t, t0 + 1.1, 0.35), col='#e2362c')
            else:
                r = b.get('res', 0)
                quiz(ctx, t, b['n'], -10 if r else t0 - 0.05, r - (1 if r and t < t0 + 0.5 else 0), t0 + 0.5 if t >= t0 + 0.5 else -10)
        elif sc == 'lure': lure_scene(ctx, t, t0)
        elif sc == 'proof': proof_scene(ctx, t, t0, t1)
        elif sc == 'net': network(ctx, t, t0, t0 + (t1 - t0)*0.55)
        elif sc == 'name': name_scene(ctx, t, t0)
        elif sc in ('end1', 'share'):
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.3)
            T.kid(ctx, 540, T.FEET, 1.0, t, aR=0.9 + 0.1*math.sin(t*3), mood='smile' if sc == 'end1' else 'wow')
            if sc == 'end1': comment_box(ctx, 1230, ['ഞാ', 'ഞാനും', 'ഞാനും പെ', 'ഞാനും പെട്ടു!'], t, t0)
            else:
                for k, x in enumerate((180, 900)): otext(ctx, 'ഹ ഹ', x, 660 + 10*math.sin(t*6 + k), 80, '#ffd23f', alpha=prog(t, t0 + 0.3 + 0.2*k, 0.2))
                tag(ctx, 540, 1330, 'കൂട്ടുകാരന് അയക്കൂ', prog(t, t0 + 0.2, 0.3), col='#ffffff', bg='#ff7a2a', size=56)
        elif sc == 'follow':
            ctx.set_source(T.grad(0, H, '#1a1440', '#3a1a5a')); ctx.paint()
            sparkles(ctx, t, n=18, ymin=420, ymax=1400, col=(0.9, 0.8, 1))
            T.brain(ctx, 540, 640 + 10*math.sin(t*3), 0.8, t)
            T.follow_btn(ctx, 540, 960, t, following=(t - t0) > 2.0)
            T.hand_tap(ctx, 540, 960, t, t0 + 1.4)
            otext(ctx, 'ദിവസവും പുതിയ ട്രിക്കുകൾ', 540, 1190, 60, '#ffd23f', alpha=prog(t, t0 + 0.5, 0.3))
        ctx.restore()
        fl = 1 - prog(t, t0 - 0.12, 0.12)
        if 0 < fl < 1 and i and not cont: ctx.set_source_rgba(1, 1, 1, 0.22*fl); ctx.paint()
        g = cairo.LinearGradient(0, 0, 0, 420); g.add_color_stop_rgba(0, 0, 0, 0, 0.45); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.set_source(g); ctx.rectangle(0, 0, W, 420); ctx.fill()
        if sc == 'word':
            cap2(ctx, 'ഓർത്തുവെക്കൂ', f"വാക്ക് {b['k'] + 1} / 12", COL_Y, t, -10, -9)
        elif b['id'] in ('q2', 'q3'): cap2(ctx, b['l1'], b['l2'], b['col'], t, -10, -9)     # same caption as before: no re-reveal
        else: cap2(ctx, b['l1'], b['l2'], b['col'], t, t0, t1)
    return draw

def sfx_list(tl):
    sfx = []; cd0 = tl.cd0; prev = None
    for i, b in enumerate(tl.beats):
        if i and b['sc'] != prev: sfx.append((b['t0'] - 0.12, 'whoosh', 0.5))
        prev = b['sc']
        if b['sc'] == 'word': sfx.append((b['t0'] - 0.1, 'pop', 0.3))
        if b['id'] == 'h1': sfx.append((b['t0'] + 0.3, 'pop', 0.7))
        if b.get('badge'): sfx.append((b['t0'] + 0.2, 'pop', 0.7))
        if b['id'] in ('q1', 'q2', 'q3'): sfx.append((b['t0'] - 0.05, 'pop', 0.6))
        if b['id'] == 'r1': sfx.append((b['t0'] + 0.5, 'right', 0.5))
        if b['id'] == 'r2': sfx.append((b['t0'] + 0.5, 'wrong', 0.35))
        if b['id'] == 'r3': sfx.append((b['t0'] + 1.0, 'wrong', 0.5))
        if b['sc'] in ('net', 'name'): sfx.append((b['t0'] + 0.4, 'pop', 0.5))
        if b['sc'] == 'end1':
            for k in range(6): sfx.append((b['t0'] + 0.35 + k*0.25, 'tick', 0.25))
        if b['sc'] == 'follow': sfx.append((b['t0'] + 2.0, 'pop', 0.6))
    for k in range(int(CD)): sfx.append((cd0 + k, 'tick', 0.4))
    return sfx

if __name__ == '__main__':
    for b in BEATS:                               # steady word rhythm: one word every ~1.1 s
        if b['sc'] == 'word': b['post'] = max(0.18, 1.1 - 0.17 - T.wav_dur(T.voice(b['ml'], T.VOICE))) + (0.35 if b['k'] == 11 else 0)
    tl = T.TL(BEATS, gap=0.17)
    total = tl.end + 0.3
    draw = draw_factory(tl)
    print('TOTAL', round(total, 1), 'cd0', round(tl.cd0, 1))
    for b in tl.beats: print(b['id'], round(b['t0'], 1), round(b['t1'], 1))
    if 'stills' in sys.argv:
        k = 0
        for b in tl.beats:
            if b['sc'] == 'word' and b['k'] not in (0, 7, 8): continue
            for tt in ((b['t0'] + 0.5,) if b['sc'] == 'word' else (b['t0'] + 0.9, b['t1'] + 0.3*(b['sc'] in ('sum', 'quiz', 'lure')) - 0.05)):
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); draw(ctx, tt)
                surf.write_to_png(f'{OUT}/d{k:02d}.png'); k += 1
    elif 'render' in sys.argv:
        aud = f'{OUT}/{NAME}.wav'; T.build_mix(aud, tl, sfx_list(tl), total)
        wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
