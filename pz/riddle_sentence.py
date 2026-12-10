"""Logic-riddle Short (Kandupidi 10:30 AM, 10 Dec 2026): ONE SENTENCE TO FREEDOM. ALL on-screen text Malayalam.
Jailer: say ONE sentence. TRUE -> dark cell for life; FALSE -> the hungry lions. Shaji speaks one sentence and
the jailer has to set him free. What did he say? ANSWER (never shown): "I will be thrown to the lions."
Checked in sentence_verify.py. Reuses riddle_liars / riddle_guards / riddle_bridge jail-yard art."""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/pz')
import case_kathakali as K          # FIRST: mlpatch + Malayalam caption / bubble / comment box
import mltext, wd
from wd import W, H, NARR, pill, namebox, suspect, spot, build_mix, render_raw
import pz
from pz import clamp, prog, sprog, back, hexc, rrect, fill_stroke
from riddle_bridge import sky, ground, led, clock_pole, prisoner, thought, paper, GROUND
import riddle_guards as G
from riddle_guards import bricks, gate, GX, paw
from riddle_liars import Timeline, talkv, tag
import sentence_verify

CLOCK0 = 600
MALE = ('male', 1.0, 0.94)

def clock(ctx, t, T, x=540, y=420, s=0.5):
    t0 = T['h6']['t0']
    led(ctx, x, y, s, CLOCK0 - max(0, t - t0) if t > t0 else CLOCK0)

def yard(ctx, t, dark=0.0, opens=(0, 0), q=False):
    G.yard(ctx, t, dark, inside=(None, 'lions'), q=q, opens=opens)

def cell_sign(ctx, x, y, p, ang=-0.04):
    paper(ctx, x, y, 330, 130, [('ഇരുട്ടുമുറി', '#2a2a40')], ang=ang, p=p, size=50)

def lion_sign(ctx, x, y, p, ang=0.04):
    if p <= 0: return
    paper(ctx, x, y, 330, 130, [('സിംഹക്കൂട്', '#c0392b')], ang=ang, p=p, size=50)
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(back(p), back(p)); paw(ctx, -138, 40, 0.6); paw(ctx, 138, 40, 0.6); ctx.restore()

def shaji(ctx, t, x=540, s=0.9, mood='sus', talk=0.0, look=0.0, name=True):
    prisoner(ctx, x, GROUND+110, s, t, mood=mood, stache=True, talk=talk, look=look, hair='#22160f')
    if name: namebox(ctx, x, GROUND+175, 'ഷാജി', 36)

def jailer(ctx, t, x, mood='angry', talk=0.0, pose='point', s=0.85):
    suspect(ctx, x, GROUND+60, s, '#55663f', t, cap='police', mood=mood, pose=pose, talk=talk, stache=True)

def crowd_q(ctx, t, b, n=2):
    for k in range(n):
        thought(ctx, 250 + k*560, 900, '?', prog(t, b['t0']+0.2+0.2*k, 0.3), 90)

# ------------------------------------------------------------------ scenes
def sc_hook(ctx, t, b, T):
    yard(ctx, t, 0.35, q=True); clock(ctx, t, T)
    shaji(ctx, t, mood='scared', look=math.sin(t*2)*0.6)
    ctx.save(); ctx.translate(W/2, 640); ctx.rotate(-0.05)
    pill(ctx, 0, 0, 620, 120, '#e8283c', '99% പേരും തോൽക്കും', size=56, p=prog(t, b['t0']+0.6, 0.3)); ctx.restore()

def sc_jailer(ctx, t, b, T):
    sky(ctx, t); bricks(ctx, top=900); ground(ctx); clock(ctx, t, T)
    jailer(ctx, t, 300, talk=talkv(t, b))
    namebox(ctx, 300, GROUND+125, 'ജയിലർ', 34)
    prisoner(ctx, 770, GROUND+60, 0.8, t, mood='scared', stache=True, look=-1, hair='#22160f')
    namebox(ctx, 770, GROUND+125, 'ഷാജി', 34)
    pill(ctx, 540, 700, 600, 100, '#ffd23f', 'ഒരു വിചിത്ര അവസരം!', tcol='#141414', size=50, p=prog(t, b['t0']+0.9, 0.3))

def sc_one(ctx, t, b, T):
    sky(ctx, t); bricks(ctx, top=900); ground(ctx); clock(ctx, t, T)
    spot(ctx, W/2, 340, top=600, a=0.16)
    shaji(ctx, t, mood='sus')
    paper(ctx, W/2, 720, 640, 150, [('ഒരു വാക്യം മാത്രം!', '#c0392b')], ang=-0.03, p=prog(t, b['t0']+0.3, 0.3), size=60)
    ctx.save(); ctx.translate(W/2+260, 850); sc = back(prog(t, b['t0']+0.8, 0.3)); ctx.scale(sc, sc)
    if sc > 0.05:
        ctx.arc(0, 0, 70, 0, 2*math.pi); fill_stroke(ctx, '#ffd23f', 5)
        mltext.draw(ctx, '1', 0, 4, 80, color=(0.08, 0.08, 0.08), stroke=None)
    ctx.restore()

def sc_true(ctx, t, b, T):
    yard(ctx, t, 0.15, opens=(0.85*sprog(t, b['t0']+0.8, 0.6), 0)); clock(ctx, t, T)
    tag(ctx, W/2, 600, 'സത്യമെങ്കിൽ ✓', '#2ecc71', prog(t, b['t0']+0.2, 0.3), size=46, w=520)
    cell_sign(ctx, GX[0], 720, prog(t, b['t0']+1.0, 0.3))
    G.dashed_arrow(ctx, W/2-60, 650, GX[0]+40, 770, prog(t, b['t0']+0.6, 0.5)) if hasattr(G, 'dashed_arrow') else None
    mltext.draw(ctx, 'ജീവിതകാലം മുഴുവൻ!', GX[0], 1120, 46, color=(1, 1, 1), stroke=(0.03, 0.04, 0.1), stroke_w=6, max_w=440) if t > b['t0'] + b['d']*0.55 else None

def sc_false(ctx, t, b, T):
    yard(ctx, t, 0.15, opens=(0, 0.85*sprog(t, b['t0']+0.8, 0.6))); clock(ctx, t, T)
    tag(ctx, W/2, 600, 'കള്ളമെങ്കിൽ ✕', '#e8283c', prog(t, b['t0']+0.2, 0.3), size=46, w=520)
    lion_sign(ctx, GX[1], 720, prog(t, b['t0']+1.0, 0.3))
    G.dashed_arrow(ctx, W/2+60, 650, GX[1]-40, 770, prog(t, b['t0']+0.6, 0.5)) if hasattr(G, 'dashed_arrow') else None
    mltext.draw(ctx, 'വിശന്ന സിംഹങ്ങൾ!', GX[1], 1120, 46, color=(1, 0.85, 0.3), stroke=(0.03, 0.04, 0.1), stroke_w=6, max_w=440) if t > b['t0'] + b['d']*0.55 else None

def sc_both(ctx, t, b, T):
    yard(ctx, t, 0.3, opens=(0.85, 0.85)); clock(ctx, t, T)
    cell_sign(ctx, GX[0], 700, 1.0); lion_sign(ctx, GX[1], 700, 1.0)
    shaji(ctx, t, s=0.75, mood='scared', look=math.sin(t*3))

def sc_clock(ctx, t, b, T):
    sky(ctx, t); bricks(ctx, top=1100); ground(ctx)
    v = CLOCK0 - max(0, t - T['h6']['t0'])
    clock_pole(ctx, W/2, v, top=900)
    ctx.save(); ctx.translate(W/2, 900); s = 2.0 + 0.06*math.sin(t*6); ctx.scale(s/0.75, s/0.75); ctx.translate(-W/2, -900)
    led(ctx, W/2, 900, 0.75, v); ctx.restore()
    pill(ctx, W/2, 1250, 460, 96, '#ffd23f', '10 മിനിറ്റ്', tcol='#141414', size=52, p=prog(t, b['t0']+0.4, 0.3))

def sc_think_s(ctx, t, b, T):
    yard(ctx, t, 0.35); clock(ctx, t, T)
    spot(ctx, W/2, 360, top=600, a=0.18)
    d = b['t1'] - b['t0']; aha = t > b['t0'] + d*0.6
    shaji(ctx, t, mood='happy' if aha else 'sus', look=0.3*math.sin(t*1.5))
    thought(ctx, W/2+170, 880, '!' if aha else '?', prog(t, b['t0']+0.2, 0.3), 100)
    if aha:
        rg = cairo.RadialGradient(W/2+170, 840, 5, W/2+170, 840, 200); rg.add_color_stop_rgba(0, 1, 0.95, 0.5, 0.35); rg.add_color_stop_rgba(1, 1, 0.9, 0.3, 0)
        ctx.set_source(rg); ctx.arc(W/2+170, 840, 200, 0, 2*math.pi); ctx.fill()

def sc_said(ctx, t, b, T):
    sky(ctx, t); bricks(ctx, top=900); ground(ctx); clock(ctx, t, T)
    jailer(ctx, t, 280, mood='sus', pose='down')
    namebox(ctx, 280, GROUND+125, 'ജയിലർ', 34)
    prisoner(ctx, 790, GROUND+60, 0.8, t, mood='happy', stache=True, look=-1, talk=talkv(t, b, 0.1, 0.9), hair='#22160f')
    namebox(ctx, 790, GROUND+125, 'ഷാജി', 34)
    K.bubble(ctx, 690, 860, '? ? ? ? ?', size=70, p=prog(t, b['t0']+0.2, 0.3), tail=1)

def sc_stuck(ctx, t, b, T):
    yard(ctx, t, 0.35, opens=(0.85, 0.85)); clock(ctx, t, T)
    d = b['t1'] - b['t0']
    jailer(ctx, t, W/2, mood='scared', pose='down', s=0.95, talk=0)
    # sweat drop
    ctx.save(); ctx.translate(W/2+90, GROUND-600 + 12*((t*1.5) % 1)); ctx.move_to(0, -22); ctx.curve_to(16, 0, 14, 18, 0, 18); ctx.curve_to(-14, 18, -16, 0, 0, -22)
    ctx.set_source_rgba(*hexc('#8fd3ff')); ctx.fill(); ctx.restore()
    for i, x in enumerate(GX):
        p = prog(t, b['t0'] + d*(0.25 + 0.25*i), 0.3)
        if p > 0:
            ctx.save(); ctx.translate(x, 950); sc = back(p); ctx.scale(sc, sc)
            ctx.set_source_rgba(*hexc('#e8283c')); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(-90, -90); ctx.line_to(90, 90); ctx.move_to(90, -90); ctx.line_to(-90, 90); ctx.stroke(); ctx.restore()
    pill(ctx, W/2, 600, 560, 100, '#ffd23f', 'ജയിലർ കുടുങ്ങി!', tcol='#141414', size=52, p=prog(t, b['t0']+d*0.7, 0.3))

def sc_freed(ctx, t, b, T):
    sky(ctx, t); bricks(ctx)
    gate(ctx, W/2, '', t, open_=0.9*sprog(t, b['t0']+0.2, 0.8), inside='free')
    ground(ctx); clock(ctx, t, T)
    d = b['t1'] - b['t0']
    x = W/2 + 0 * prog(t, b['t0'], d)
    s = 0.85 - 0.25*sprog(t, b['t0']+d*0.4, d*0.6)
    prisoner(ctx, x, GROUND+110 - 140*sprog(t, b['t0']+d*0.4, d*0.6), s, t, mood='happy', stache=True, look=0, hair='#22160f')
    pill(ctx, W/2, 600, 600, 104, '#2ecc71', 'ഷാജി സ്വതന്ത്രൻ!', size=54, p=prog(t, b['t0']+0.6, 0.3))

def bubble_q(ctx, x, y, p):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    rrect(ctx, -230, -110, 460, 200, 40); fill_stroke(ctx, '#ffffff', 6)
    ctx.move_to(-40, 88); ctx.line_to(0, 160); ctx.line_to(40, 88); fill_stroke(ctx, '#ffffff', 6)
    ctx.rectangle(-44, 80, 88, 14); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    mltext.draw(ctx, '? ? ?', 0, -6, 110, color=(0.91, 0.16, 0.24), stroke=None); ctx.restore()

def sc_question(ctx, t, b, T):
    yard(ctx, t, 0.45, q=True); clock(ctx, t, T)
    shaji(ctx, t, s=0.8, mood='happy')
    bubble_q(ctx, W/2+150, 760, prog(t, b['t0']+0.3, 0.3))
    pill(ctx, W/2, 600, 760, 104, '#ffd23f', 'ഷാജി എന്താണ് പറഞ്ഞത്?', tcol='#141414', size=50, p=prog(t, b['t0']+0.7, 0.3))

def sc_think(ctx, t, b, T):
    yard(ctx, t, 0.65, q=True)
    left = 5 - (t - b['t1'])
    led(ctx, W/2, 620, 1.6, clamp(left, 0, 5) if t > b['t1'] else 5)

def sc_end(ctx, t, b, T):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, *hexc('#2a1546')); g.add_color_stop_rgba(1, *hexc('#0c0e18')); ctx.set_source(g); ctx.paint()
    ctx.save(); ctx.translate(W/2, 600); ctx.rotate(-0.03)
    ctx.set_source_rgba(0, 0, 0, 0.35); ctx.rectangle(-410, -150, 840, 300); ctx.fill()
    ctx.rectangle(-420, -160, 840, 300); fill_stroke(ctx, '#f4ead2', 4)
    mltext.draw(ctx, 'ഒരു വാക്യം, *സ്വാതന്ത്ര്യം!*', 0, -55, 62, color=(0.1, 0.1, 0.12), stroke=None, hi=(0.12, 0.55, 0.24), max_w=760, max_lines=1)
    mltext.draw(ctx, 'ഷാജി *എന്താണ് പറഞ്ഞത്?*', 0, 45, 58, color=(0.1, 0.1, 0.12), stroke=None, hi=(0.78, 0.12, 0.1), max_w=760, max_lines=1)
    ctx.restore()
    K.comment_box(ctx, 900, t, b['t0']+0.3)
    mltext.draw(ctx, '*ഉത്തരം* കമന്റ് ചെയ്യൂ!', W/2, 1110, 62, color=(1, 1, 1), stroke=(0.03, 0.04, 0.1), stroke_w=7)
    pz_ = 1 + 0.06*math.sin(t*8)
    ctx.save(); ctx.translate(W/2, 1260); ctx.scale(pz_, pz_)
    rrect(ctx, -170, -50, 340, 100, 50); ctx.set_source_rgba(*hexc('#2d6bff')); ctx.fill()
    ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(46)
    xb, yb, w_, h_, xa, ya = ctx.text_extents('+ Follow'); ctx.move_to(-w_/2 - xb, 16); ctx.set_source_rgba(1, 1, 1, 1); ctx.show_text('+ Follow'); ctx.new_path()
    ctx.restore()
    mltext.draw(ctx, 'കൂടുതൽ രഹസ്യങ്ങൾക്ക് ഫോളോ ചെയ്യൂ!', W/2, 1370, 44, color=(0.75, 0.78, 0.88), stroke=None)
    mltext.draw(ctx, 'ബുദ്ധിമാനാണെന്ന് കരുതുന്ന കൂട്ടുകാരന് അയക്കൂ', W/2, 1450, 40, color=(1, 0.84, 0.25), stroke=None, max_w=940, max_lines=1)

SCENES = dict(hook=sc_hook, jailer=sc_jailer, one=sc_one, true=sc_true, false=sc_false, both=sc_both, clock=sc_clock,
              thinks=sc_think_s, said=sc_said, stuck=sc_stuck, freed=sc_freed, question=sc_question, think=sc_think, end=sc_end)

BEATS = [
    dict(id='h1', sc='hook', ml='നൂറിൽ ഒരാൾക്കു മാത്രമേ ഇത് കണ്ടുപിടിക്കാൻ പറ്റൂ!', en='*1%* പേർക്കു മാത്രമേ ഇത് കണ്ടുപിടിക്കാൻ പറ്റൂ!'),
    dict(id='h2', sc='jailer', ml='തടവുകാരൻ ഷാജിക്ക്, ജയിലർ ഒരു വിചിത്രമായ അവസരം കൊടുത്തു.', en='ഷാജിക്ക് ഒരു *വിചിത്ര അവസരം!*'),
    dict(id='h3', sc='one', ml='ഷാജിക്ക്, ഒരേയൊരു വാക്യം മാത്രം പറയാം.', en='*ഒരേയൊരു വാക്യം* മാത്രം പറയാം'),
    dict(id='h4', sc='true', ml='ആ വാക്യം സത്യമാണെങ്കിൽ, ജീവിതകാലം മുഴുവൻ ഇരുട്ടുമുറിയിൽ.', en='സത്യമെങ്കിൽ: *ഇരുട്ടുമുറി*'),
    dict(id='h5', sc='false', ml='കള്ളമാണെങ്കിൽ, വിശന്ന സിംഹങ്ങളുടെ കൂട്ടിലേക്ക്!', en='കള്ളമെങ്കിൽ: *സിംഹക്കൂട്!*'),
    dict(id='h6', sc='clock', ml='ആലോചിക്കാൻ, പത്തു മിനിറ്റ് മാത്രം!', en='സമയം *10 മിനിറ്റ്* മാത്രം!'),
    dict(id='h6b', sc='both', ml='രണ്ടും ഭയങ്കരം! ഷാജി എന്തു ചെയ്യും?', en='രണ്ടും *ഭയങ്കരം!*'),
    dict(id='h7', sc='thinks', ml='ഷാജി ആലോചിച്ചു. പിന്നെ ഒന്നു ചിരിച്ചു.', en='ഷാജി ആലോചിച്ചു, പിന്നെ *ചിരിച്ചു!*'),
    dict(id='h8', sc='said', ml='അവൻ ഒരേയൊരു വാക്യം പറഞ്ഞു.', en='അവൻ *ഒരു വാക്യം* പറഞ്ഞു'),
    dict(id='h9', sc='stuck', ml='ജയിലർ ഞെട്ടി! ഇരുട്ടുമുറിയിലും ഇടാൻ പറ്റില്ല, സിംഹക്കൂട്ടിലും ഇടാൻ പറ്റില്ല!', en='ഇരുട്ടുമുറിയും *ഇല്ല*, സിംഹക്കൂടും *ഇല്ല!*'),
    dict(id='h10', sc='freed', ml='വാക്കു പാലിക്കാൻ, ജയിലർക്ക് ഷാജിയെ വെറുതെ വിടേണ്ടി വന്നു!', en='ഷാജി *സ്വതന്ത്രൻ!*'),
    dict(id='h11', sc='question', ml='ഇനി ചോദ്യം. ഷാജി പറഞ്ഞ ആ ഒരു വാക്യം എന്താണ്?', en='ഇനി ചോദ്യം: ഷാജി *എന്താണ് പറഞ്ഞത്?*', pre=0.3),
    dict(id='h12', sc='think', ml='അഞ്ചു സെക്കൻഡ് ആലോചിക്കൂ!', en='*ആലോചിക്കൂ...*', post=4.6),
    dict(id='h13', sc='end', ml='ഉത്തരം കമന്റ് ചെയ്യൂ! കൂടുതൽ രഹസ്യങ്ങൾക്ക് ഫോളോ ചെയ്യൂ!', en=None, post=1.1),
]

def main():
    assert set(sentence_verify.free_sentences()) == {'I will be thrown to the lions', 'I will not go to the dark cell'}
    stills = 'stills' in sys.argv
    tl = Timeline(BEATS); T = tl.by; total = tl.end + 0.3
    def draw(ctx, t):
        cur = tl.beats[0]
        for b in tl.beats:
            if t >= b['t0'] - 0.12: cur = b
        b = cur; t0, t1 = b['t0'], b['t1']
        z = 1.0 + 0.06*(1 - sprog(t, t0-0.12, 0.3)) + 0.025*prog(t, t0, t1-t0+0.5)
        ctx.save(); ctx.translate(W/2, H/2); ctx.scale(z, z); ctx.translate(-W/2, -H/2)
        SCENES[b['sc']](ctx, t, b, T)
        ctx.restore()
        fl = 1 - prog(t, t0 - 0.12, 0.12)
        if 0 < fl < 1 and b is not tl.beats[0]: ctx.set_source_rgba(1, 1, 1, 0.25*fl); ctx.paint()
        wd.caption(ctx, b.get('en'), t, t0, t1, y=230)
    out = '/home/claude/pz/out'; os.makedirs(out, exist_ok=True)
    name = 'KP_One_Sentence_To_Freedom_Mini'
    print('TOTAL', round(total, 1))
    if stills:
        for i, b in enumerate(tl.beats):
            for k, f in enumerate((0.35, 0.95)):
                tt = b['t0'] + (b['t1']-b['t0'])*f + (3 if b['sc'] == 'think' and k else 0) + (1.2 if b['sc'] == 'end' and k else 0)
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); draw(ctx, tt); surf.write_to_png(f'{out}/s{i:02d}{k}.png')
        return
    sfx = []
    for i, b in enumerate(tl.beats):
        if i: sfx.append((b['t0']-0.12, 'whoosh', 0.55))
        if b['id'] == 'h1': sfx.append((b['t0']+0.6, 'thud', 0.7))
        if b['sc'] in ('true', 'false'): sfx += [(b['t0']+0.2, 'pop', 0.6), (b['t0']+1.0, 'pop', 0.5)]
        if b['sc'] == 'false': sfx.append((b['t0']+b['d']*0.55, 'wrong', 0.35))
        if b['sc'] in ('one', 'jailer', 'said', 'freed'): sfx.append((b['t0']+0.3, 'pop', 0.5))
        if b['sc'] == 'stuck':
            d = b['d']; sfx += [(b['t0']+d*0.25, 'wrong', 0.35), (b['t0']+d*0.5, 'wrong', 0.35)]
        if b['sc'] == 'think':
            for k in range(5): sfx.append((b['t1']+k, 'tick', 0.5))
        if b['sc'] == 'end':
            for k in range(6): sfx.append((b['t0']+0.3+k*0.17, 'tick', 0.25))
    aud = f'{out}/{name}.wav'; build_mix(aud, tl, sfx, total); render_raw(f'{out}/{name}.mp4', total, draw, aud)

if __name__ == '__main__': main()
