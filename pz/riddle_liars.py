"""Logic-riddle Short (Kandupidi 1:30 PM, 9 Dec 2026): TWO PRISONERS, ONE SENTENCE. ALL on-screen text Malayalam.
Raju and Biju each ALWAYS tell the truth or ALWAYS lie. Raju says "We are BOTH liars." Biju says nothing.
Prisoner Anoop must say what each one is. ANSWER (never shown): Raju = liar, Biju = truth-teller.
Checked in liars_verify.py. Reuses riddle_bridge / riddle_guards / riddle_keybox jail-yard art."""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/pz')
import case_kathakali as K          # FIRST: mlpatch + Malayalam caption / bubble / comment box
import mltext, wd
from wd import W, H, NARR, text, pill, namebox, suspect, spot, build_mix, render_raw
import pz
from pz import clamp, prog, sprog, back, hexc, rrect, fill_stroke
from riddle_bridge import sky, ground, led, clock_pole, prisoner, thought, GROUND
from riddle_guards import bricks
import liars_verify

CLOCK0 = 600
RX, BXX = 330, 750
MALE = ('male', 1.0, 0.94)

class Timeline:
    """pz.Timeline with a per-beat speaker (b['spk'])."""
    def __init__(self, beats, lead=0.15, gap=0.2):
        self.beats = beats; t = lead; self.by = {}
        for b in beats:
            t += b.get('pre', 0)
            b['wav'] = pz.voice(b['ml'], b.get('spk', NARR)) if b.get('ml') else None
            b['d'] = pz.wav_dur(b['wav']) if b['wav'] else b.get('dur', 1.0)
            b['t0'] = t; b['t1'] = t + b['d']; t = b['t1'] + gap + b.get('post', 0)
            self.by[b['id']] = b
        self.end = t

def yard(ctx, t, dark=0.0, top=760):
    sky(ctx, t); bricks(ctx, top=top); ground(ctx)
    if dark: ctx.set_source_rgba(0.03, 0.02, 0.1, dark); ctx.paint()

def clock(ctx, t, T, x=880, y=470, s=0.42):
    t0 = T['h6']['t0']
    led(ctx, x, y, s, CLOCK0 - max(0, t - t0) if t > t0 else CLOCK0)

def talkv(t, b, a=0.0, c=1.0):
    d = b['t1'] - b['t0']
    return abs(math.sin(t*14))*0.7 if b['t0'] + a*d < t < b['t0'] + c*d else 0

def dim_fig(ctx, x, a=0.55):
    ctx.set_source_rgba(0.03, 0.02, 0.1, a); ctx.rectangle(x-200, 700, 400, GROUND-640); ctx.fill()

def two(ctx, t, pr=1.0, pb=1.0, talk_r=0.0, mood_r='sus', mood_b='neutral', names=True):
    for x, p, nm, mood, tk, look in ((RX, pr, 'രാജു', mood_r, talk_r, 0.4), (BXX, pb, 'ബിജു', mood_b, 0.0, -0.4)):
        if p <= 0: continue
        sc = back(p)
        ctx.save(); ctx.translate(x, GROUND+60); ctx.scale(sc, sc); ctx.translate(-x, -(GROUND+60))
        prisoner(ctx, x, GROUND+60, 0.8, t, mood=mood, talk=tk, stache=(nm == 'രാജു'), look=look, hair='#2a1a12' if nm == 'രാജു' else '#101010')
        if names: namebox(ctx, x, GROUND+125, nm, 36)
        ctx.restore()

def tag(ctx, x, y, lab, col, p=1.0, size=42, w=300):
    if p <= 0: return
    pill(ctx, x, y, w, 84, col, lab, size=size, p=p)

def flick_tags(ctx, t, y=820):
    # each prisoner flickers between 'സത്യം?' and 'നുണ?' - nothing is revealed
    for i, x in enumerate((RX, BXX)):
        ph = int(t*1.6 + i) % 2
        tag(ctx, x, y, 'സത്യം?' if ph == 0 else 'നുണ?', '#2ecc71' if ph == 0 else '#e8283c', w=250)

# ------------------------------------------------------------------ scenes
def sc_hook(ctx, t, b, T):
    yard(ctx, t, 0.35); clock(ctx, t, T)
    two(ctx, t)
    thought(ctx, RX+60, 860, '?', prog(t, b['t0']+0.2, 0.3), 110)
    thought(ctx, BXX+60, 860, '?', prog(t, b['t0']+0.4, 0.3), 110)
    ctx.save(); ctx.translate(W/2, 640); ctx.rotate(-0.05)
    pill(ctx, 0, 0, 620, 120, '#e8283c', '99% പേരും തോൽക്കും', size=56, p=prog(t, b['t0']+0.6, 0.3)); ctx.restore()

def sc_jailer(ctx, t, b, T):
    sky(ctx, t); bricks(ctx, top=900); ground(ctx); clock(ctx, t, T)
    suspect(ctx, 300, GROUND+60, 0.85, '#55663f', t, cap='police', mood='angry', pose='point', talk=talkv(t, b), stache=True)
    namebox(ctx, 300, GROUND+125, 'ജയിലർ', 34)
    prisoner(ctx, 770, GROUND+60, 0.8, t, mood='scared', stache=False, look=-1)
    namebox(ctx, 770, GROUND+125, 'അനൂപ്', 34)
    pill(ctx, 540, 700, 560, 100, '#ffd23f', 'ഒരു പരീക്ഷണം!', tcol='#141414', size=50, p=prog(t, b['t0']+0.9, 0.3))

def sc_two(ctx, t, b, T):
    yard(ctx, t); clock(ctx, t, T)
    two(ctx, t, prog(t, b['t0']+0.1, 0.35), prog(t, b['t0']+0.7, 0.35))
    spot(ctx, RX, 300, top=640, a=0.12 * prog(t, b['t0']+0.1, 0.3)); spot(ctx, BXX, 300, top=640, a=0.12*prog(t, b['t0']+0.7, 0.3))

def sc_rule(ctx, t, b, T):
    yard(ctx, t, 0.3); clock(ctx, t, T)
    two(ctx, t)
    d = b['t1'] - b['t0']
    tag(ctx, W/2, 600, 'എപ്പോഴും സത്യം ✓', '#2ecc71', prog(t, b['t0']+0.2, 0.3), size=46, w=560)
    mltext.draw(ctx, 'അല്ലെങ്കിൽ', W/2, 705, 44, color=(1, 1, 1), stroke=(0.03, 0.04, 0.1), stroke_w=6) if t > b['t0']+d*0.45 else None
    tag(ctx, W/2, 810, 'എപ്പോഴും നുണ ✕', '#e8283c', prog(t, b['t0']+d*0.5, 0.3), size=46, w=560)
    if t > b['t0'] + d*0.75:
        thought(ctx, RX+70, 960, '?', prog(t, b['t0']+d*0.75, 0.3), 80); thought(ctx, BXX+70, 960, '?', prog(t, b['t0']+d*0.8, 0.3), 80)

def sc_free(ctx, t, b, T):
    yard(ctx, t, 0.2); clock(ctx, t, T)
    spot(ctx, W/2, 360, top=600, a=0.15)
    prisoner(ctx, W/2, GROUND+80, 0.95, t, mood='scared', stache=False, look=0)
    namebox(ctx, W/2, GROUND+140, 'അനൂപ്', 36)
    d = b['t1'] - b['t0']
    tag(ctx, W/2, 600, 'ശരിയായാൽ സ്വാതന്ത്ര്യം!', '#2ecc71', prog(t, b['t0']+d*0.45, 0.3), size=46, w=640)
    tag(ctx, W/2, 720, 'തെറ്റിയാൽ ഇരുട്ടുമുറി!', '#e8283c', prog(t, b['t0']+d*0.75, 0.3), size=46, w=640)

def sc_clock(ctx, t, b, T):
    sky(ctx, t); bricks(ctx, top=1100); ground(ctx)
    v = CLOCK0 - max(0, t - T['h6']['t0'])
    clock_pole(ctx, W/2, v, top=900)
    ctx.save(); ctx.translate(W/2, 900); s = 2.0 + 0.06*math.sin(t*6); ctx.scale(s/0.75, s/0.75); ctx.translate(-W/2, -900)
    led(ctx, W/2, 900, 0.75, v); ctx.restore()
    pill(ctx, W/2, 1250, 460, 96, '#ffd23f', '10 മിനിറ്റ്', tcol='#141414', size=52, p=prog(t, b['t0']+0.4, 0.3))

def sc_ask(ctx, t, b, T):
    yard(ctx, t); clock(ctx, t, T)
    for x, nm, mood, st in ((200, 'അനൂപ്', 'neutral', False), (560, 'രാജു', 'sus', True), (880, 'ബിജു', 'neutral', False)):
        prisoner(ctx, x, GROUND+60, 0.72, t, mood=mood, stache=st, talk=talkv(t, b, 0.3, 0.95) if x == 200 else 0, look=0.6 if x == 200 else -0.6,
                 hair='#101010' if nm == 'ബിജു' else '#1b1410')
        namebox(ctx, x, GROUND+125, nm, 32)
    wd.bubble(ctx, 330, 900, 'നിങ്ങൾ ആരാണ്?', p=prog(t, b['t0']+b['d']*0.35, 0.3), tail=-1)

def sc_raju(ctx, t, b, T):
    yard(ctx, t, 0.3); clock(ctx, t, T)
    spot(ctx, RX, 340, top=600, a=0.2)
    two(ctx, t, talk_r=talkv(t, b), mood_r='sus')
    dim_fig(ctx, BXX)
    wd.bubble(ctx, RX+150, 830, 'ഞങ്ങൾ രണ്ടുപേരും നുണയന്മാരാണ്!', size=54, p=prog(t, b['t0']+0.1, 0.3), tail=-1)

def sc_biju(ctx, t, b, T):
    yard(ctx, t, 0.3); clock(ctx, t, T)
    spot(ctx, BXX, 340, top=600, a=0.2)
    two(ctx, t, mood_b='neutral')
    dim_fig(ctx, RX)
    wd.bubble(ctx, BXX-80, 880, '. . .', size=70, p=prog(t, b['t0']+0.3, 0.3), tail=1)

def sc_confused(ctx, t, b, T):
    yard(ctx, t, 0.25); clock(ctx, t, T)
    spot(ctx, W/2, 380, top=560, a=0.18)
    prisoner(ctx, W/2, GROUND+110, 1.0, t, mood='scared', stache=False, look=math.sin(t*3))
    ctx.save(); ctx.translate(W/2+80, GROUND-400 + 10*((t*1.5) % 1)); ctx.move_to(0, -22); ctx.curve_to(16, 0, 14, 18, 0, 18); ctx.curve_to(-14, 18, -16, 0, 0, -22)
    ctx.set_source_rgba(*hexc('#8fd3ff')); ctx.fill(); ctx.restore()
    d = b['t1'] - b['t0']
    thought(ctx, 230, 860, '?', prog(t, b['t0']+0.2, 0.3), 90)
    thought(ctx, 860, 800, '?', prog(t, b['t0']+0.5, 0.3), 90)
    ctx.save(); ctx.translate(W/2, 640); sc = back(prog(t, b['t0']+d*0.35, 0.3))
    if sc > 0.05:
        ctx.scale(sc, sc); rrect(ctx, -300, -62, 600, 124, 16); fill_stroke(ctx, '#f4ead2', 4)
        mltext.draw(ctx, 'രാജു: *സത്യമോ? നുണയോ?*', 0, 2, 52, color=(0.1, 0.1, 0.12), stroke=None, hi=(0.78, 0.12, 0.1), max_w=560, max_lines=1)
    ctx.restore()

def sc_question(ctx, t, b, T):
    yard(ctx, t, 0.4); clock(ctx, t, T)
    two(ctx, t)
    flick_tags(ctx, t, y=900)
    pill(ctx, W/2, 640, 820, 104, '#ffd23f', 'ആര് സത്യവാൻ? ആര് നുണയൻ?', tcol='#141414', size=48, p=prog(t, b['t0']+0.5, 0.3))

def sc_think(ctx, t, b, T):
    yard(ctx, t, 0.65)
    two(ctx, t)
    left = 5 - (t - b['t1'])
    led(ctx, W/2, 620, 1.6, clamp(left, 0, 5) if t > b['t1'] else 5)

def sc_end(ctx, t, b, T):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, *hexc('#2a1546')); g.add_color_stop_rgba(1, *hexc('#0c0e18')); ctx.set_source(g); ctx.paint()
    ctx.save(); ctx.translate(W/2, 600); ctx.rotate(-0.03)
    ctx.set_source_rgba(0, 0, 0, 0.35); ctx.rectangle(-410, -150, 840, 300); ctx.fill()
    ctx.rectangle(-420, -160, 840, 300); fill_stroke(ctx, '#f4ead2', 4)
    mltext.draw(ctx, 'രാജു? ബിജു?', 0, -55, 66, color=(0.1, 0.1, 0.12), stroke=None, max_w=760, max_lines=1)
    mltext.draw(ctx, 'ആര് *സത്യവാൻ?* ആര് *നുണയൻ?*', 0, 45, 58, color=(0.1, 0.1, 0.12), stroke=None, hi=(0.78, 0.12, 0.1), max_w=760, max_lines=1)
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

SCENES = dict(hook=sc_hook, jailer=sc_jailer, two=sc_two, rule=sc_rule, free=sc_free, clock=sc_clock, ask=sc_ask,
              raju=sc_raju, biju=sc_biju, confused=sc_confused, question=sc_question, think=sc_think, end=sc_end)

BEATS = [
    dict(id='h1', sc='hook', ml='നൂറിൽ ഒരാൾക്കു മാത്രമേ ഇത് കണ്ടുപിടിക്കാൻ പറ്റൂ!', en='*1%* പേർക്കു മാത്രമേ ഇത് കണ്ടുപിടിക്കാൻ പറ്റൂ!'),
    dict(id='h2', sc='jailer', ml='തടവുകാരൻ അനൂപിന്, ജയിലർ ഒരു പരീക്ഷണം കൊടുത്തു.', en='തടവുകാരൻ *അനൂപിന്* ഒരു *പരീക്ഷണം!*'),
    dict(id='h3', sc='two', ml='മുന്നിൽ രണ്ടു തടവുകാർ. രാജുവും, ബിജുവും.', en='മുന്നിൽ *രാജുവും ബിജുവും*'),
    dict(id='h4', sc='rule', ml='ഓരോരുത്തരും, ഒന്നുകിൽ എപ്പോഴും സത്യം മാത്രം പറയും. അല്ലെങ്കിൽ, എപ്പോഴും നുണ മാത്രം പറയും.', en='ഒന്നുകിൽ *എപ്പോഴും സത്യം*, അല്ലെങ്കിൽ *എപ്പോഴും നുണ*'),
    dict(id='h5', sc='free', ml='ഓരോരുത്തരും സത്യവാനാണോ, നുണയനാണോ എന്ന് ശരിയായി പറഞ്ഞാൽ, അനൂപിന് സ്വാതന്ത്ര്യം!', en='രണ്ടുപേരെയും ശരിയായി പറഞ്ഞാൽ *സ്വാതന്ത്ര്യം!*'),
    dict(id='h6', sc='clock', ml='സമയം, പത്തു മിനിറ്റ് മാത്രം!', en='സമയം *10 മിനിറ്റ്* മാത്രം!'),
    dict(id='h7', sc='ask', ml='അനൂപ് ചോദിച്ചു, നിങ്ങൾ ആരാണ്?', en='അനൂപ് ചോദിച്ചു: *നിങ്ങൾ ആരാണ്?*'),
    dict(id='h8', sc='raju', ml='ഞങ്ങൾ രണ്ടുപേരും നുണയന്മാരാണ്!', en='രാജു: ഞങ്ങൾ രണ്ടുപേരും *നുണയന്മാരാണ്!*', spk=MALE, pre=0.1),
    dict(id='h9', sc='biju', ml='ബിജു ഒന്നും മിണ്ടിയില്ല.', en='ബിജു *ഒന്നും മിണ്ടിയില്ല*', post=0.3),
    dict(id='h10', sc='confused', ml='അനൂപ് ആകെ കുഴങ്ങി. രാജു പറഞ്ഞത് സത്യമോ, നുണയോ?', en='രാജു പറഞ്ഞത് *സത്യമോ നുണയോ?*'),
    dict(id='h11', sc='question', ml='ഇനി ചോദ്യം. രാജുവും ബിജുവും, ആരാണ് സത്യവാൻ? ആരാണ് നുണയൻ?', en='ഇനി ചോദ്യം: ആര് *സത്യവാൻ?* ആര് *നുണയൻ?*', pre=0.3),
    dict(id='h12', sc='think', ml='അഞ്ചു സെക്കൻഡ് ആലോചിക്കൂ!', en='*ആലോചിക്കൂ...*', post=4.6),
    dict(id='h13', sc='end', ml='ഉത്തരം കമന്റ് ചെയ്യൂ! കൂടുതൽ രഹസ്യങ്ങൾക്ക് ഫോളോ ചെയ്യൂ!', en=None, post=1.1),
]

def main():
    assert liars_verify.solve() == [(False, True)]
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
    name = 'KP_Two_Prisoners_One_Sentence_Mini'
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
        if b['sc'] == 'two': sfx += [(b['t0']+0.1, 'pop', 0.5), (b['t0']+0.7, 'pop', 0.5)]
        if b['sc'] == 'rule':
            d = b['t1']-b['t0']; sfx += [(b['t0']+0.2, 'pop', 0.6), (b['t0']+d*0.5, 'wrong', 0.35)]
        if b['sc'] == 'free':
            d = b['t1']-b['t0']; sfx += [(b['t0']+d*0.45, 'pop', 0.6), (b['t0']+d*0.75, 'wrong', 0.35)]
        if b['sc'] in ('raju', 'biju', 'ask'): sfx.append((b['t0']+0.2, 'pop', 0.5))
        if b['sc'] == 'think':
            for k in range(5): sfx.append((b['t1']+k, 'tick', 0.5))
        if b['sc'] == 'end':
            for k in range(6): sfx.append((b['t0']+0.3+k*0.17, 'tick', 0.25))
    aud = f'{out}/{name}.wav'; build_mix(aud, tl, sfx, total); render_raw(f'{out}/{name}.mp4', total, draw, aud)

if __name__ == '__main__': main()
