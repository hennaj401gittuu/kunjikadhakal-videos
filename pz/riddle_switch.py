"""Logic-riddle Short: 3 switches outside a closed cell, 1 old yellow bulb inside, enter ONCE.
ANSWER (never shown): switch 1 on for 10 min then off, switch 2 on, go in: lit=2, warm=1, cold=3.
Checked by brute force in switch_verify.py. Reuses riddle_bridge / riddle_hats art."""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/pz')
from wd import (W, H, NARR, text, text_w, caption, pill, namebox, bubble, suspect, spot, build_mix, render_raw)
from pz import Timeline, clamp, prog, sprog, back, hexc, rrect, fill_stroke, OUT
from riddle_bridge import sky, wall, ground, led, clock_pole, prisoner, paper, dashed_arrow, thought, GROUND

CLOCK0 = 600
SWX = (190, 300, 410); SWY = 960       # switch panel (outside view)
DOOR = (650, 760, 300, GROUND-760)      # x, y, w, h

def yard_bg(ctx, t, dark=0.0):
    sky(ctx, t); wall(ctx, t); ground(ctx)
    if dark: ctx.set_source_rgba(0.03, 0.02, 0.1, dark); ctx.paint()

def clock(ctx, t, T, x=930, y=430, s=0.55):
    led(ctx, x, y, s, CLOCK0 - max(0, t - T['h2']['t0']))

# ------------------------------------------------------------------ props
def bulb(ctx, x, y, s=1.0, on=False, t=0.0, wire=200, q=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_source_rgba(*hexc('#1a1a1a')); ctx.set_line_width(5); ctx.move_to(0, -wire); ctx.line_to(0, -60); ctx.stroke()
    if on:
        rg = cairo.RadialGradient(0, 20, 10, 0, 20, 330); rg.add_color_stop_rgba(0, 1, 0.93, 0.55, 0.85); rg.add_color_stop_rgba(1, 1, 0.8, 0.3, 0)
        ctx.set_source(rg); ctx.arc(0, 20, 330, 0, 2*math.pi); ctx.fill()
    rrect(ctx, -26, -64, 52, 50, 6); fill_stroke(ctx, '#8d8d94', 4)
    ctx.set_source_rgba(0, 0, 0, 0.3); ctx.set_line_width(3)
    for k in range(3): ctx.move_to(-26, -54+k*14); ctx.line_to(26, -50+k*14); ctx.stroke()
    ctx.move_to(-24, -16); ctx.curve_to(-30, 0, -70, 20, -70, 60); ctx.curve_to(-70, 110, -36, 138, 0, 138)
    ctx.curve_to(36, 138, 70, 110, 70, 60); ctx.curve_to(70, 20, 30, 0, 24, -16); ctx.close_path()
    fill_stroke(ctx, '#fff3a0' if on else '#e9e4d2', 5)
    ctx.set_source_rgba(*hexc('#c98a1e' if on else '#7d776a')); ctx.set_line_width(4)
    ctx.move_to(-14, -14); ctx.line_to(-18, 60); ctx.curve_to(-10, 40, 10, 40, 18, 60); ctx.line_to(14, -14); ctx.stroke()
    ctx.arc(-34, 50, 14, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()
    if q: text(ctx, '?', 0, 108, 80, '#e8283c')
    ctx.restore()

def switch(ctx, x, y, n, on, s=1.0, p=1.0, q=False):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p)*s; ctx.scale(sc, sc)
    ctx.set_source_rgba(0, 0, 0, 0.3); rrect(ctx, -40, -64, 90, 140, 12); ctx.fill()
    rrect(ctx, -46, -72, 92, 144, 12); fill_stroke(ctx, '#f3f0e6', 5)
    rrect(ctx, -18, -40, 36, 80, 8); fill_stroke(ctx, '#c9c4b5', 4)
    ty = -22 if on else 22
    rrect(ctx, -14, ty-20, 28, 40, 7); fill_stroke(ctx, '#2d6bff' if on else '#6a6a72', 4)
    text(ctx, 'ON' if on else 'OFF', 0, 62, 20, '#1e8e3e' if on else '#c0392b')
    ctx.arc(0, -112, 30, 0, 2*math.pi); fill_stroke(ctx, '#ffd23f', 4)
    text(ctx, str(n), 0, -100, 36, '#141414')
    if q: text(ctx, '?', 0, -152, 60, '#ffffff')
    ctx.restore()

def panel(ctx, states=(0, 0, 0), p=(1, 1, 1), q=False, x0=0, s=1.3, y=SWY):
    rrect(ctx, x0 + SWX[0]-80*s, y-200*s, (SWX[2]-SWX[0])*s+160*s, 300*s, 16); fill_stroke(ctx, '#4a4048', 5)
    for i, x in enumerate(SWX):
        switch(ctx, x0 + SWX[0] + (x-SWX[0])*s, y, i+1, states[i], s=s, p=p[i], q=q)

def cell_outside(ctx, t, dark=0.0, door_sign=None, sp=1.0):
    sky(ctx, t)
    # cell block front
    ctx.rectangle(0, 620, W, GROUND-620); ctx.set_source_rgba(*hexc('#6b5763')); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.22); ctx.set_line_width(3)
    for r in range(int((GROUND-620)/40)+1):
        yy = 620 + r*40; ctx.move_to(0, yy); ctx.line_to(W, yy); ctx.stroke()
        for k in range(14):
            xx = k*90 + (45 if r % 2 else 0); ctx.move_to(xx, yy); ctx.line_to(xx, yy+40); ctx.stroke()
    ctx.rectangle(0, 600, W, 30); fill_stroke(ctx, '#3c3038', 4)
    ground(ctx)
    x, y, w, h = DOOR
    ctx.rectangle(x-18, y-18, w+36, h+18); fill_stroke(ctx, '#2a2a30', 5)
    ctx.rectangle(x, y, w, h); fill_stroke(ctx, '#4d5560', 5)
    ctx.set_source_rgba(0, 0, 0, 0.3); ctx.set_line_width(4)
    for k in range(1, 4): ctx.move_to(x, y+k*h/4); ctx.line_to(x+w, y+k*h/4); ctx.stroke()
    for (rx, ry) in ((x+20, y+20), (x+w-20, y+20), (x+20, y+h-20), (x+w-20, y+h-20)):
        ctx.arc(rx, ry, 7, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#9aa3ad')); ctx.fill()
    ctx.arc(x+40, y+h/2, 16, 0, 2*math.pi); fill_stroke(ctx, '#c9a227', 4)
    text(ctx, 'ROOM', x+w/2, y-40, 40, '#ffd23f')
    if door_sign: paper(ctx, x+w/2, y+260, 270, 200, door_sign, ang=-0.04, p=sp, size=40)
    if dark: ctx.set_source_rgba(0.03, 0.02, 0.1, dark); ctx.paint()

def cell_inside(ctx, t, on=False):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, *hexc('#2b2631')); g.add_color_stop_rgba(1, *hexc('#151219')); ctx.set_source(g); ctx.paint()
    ctx.rectangle(120, 440, 840, 1040); fill_stroke(ctx, '#3d3640', 6)
    ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(3)
    for r in range(26):
        yy = 440 + r*40; ctx.move_to(120, yy); ctx.line_to(960, yy); ctx.stroke()
    ctx.move_to(120, 1300); ctx.line_to(960, 1300); ctx.line_to(1060, 1480); ctx.line_to(20, 1480); ctx.close_path(); fill_stroke(ctx, '#4b3b30', 5)
    # cot and bucket
    rrect(ctx, 170, 1200, 340, 50, 8); fill_stroke(ctx, '#7a6a5a', 4)
    for lx in (190, 470): ctx.rectangle(lx, 1250, 20, 70); fill_stroke(ctx, '#55483d', 3)
    # closed door on the right wall (no window)
    ctx.rectangle(760, 900, 170, 400); fill_stroke(ctx, '#4d5560', 5)
    ctx.arc(785, 1100, 12, 0, 2*math.pi); fill_stroke(ctx, '#c9a227', 3)
    bulb(ctx, 540, 640, 1.35, on=on, t=t, wire=150)
    if not on: ctx.set_source_rgba(0, 0, 0, 0.25); ctx.paint()

def eye_no(ctx, x, y, p=1.0):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    ctx.arc(0, 0, 100, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
    ctx.move_to(-70, 0); ctx.curve_to(-30, -45, 30, -45, 70, 0); ctx.curve_to(30, 45, -30, 45, -70, 0); fill_stroke(ctx, '#ffffff', 5)
    ctx.arc(0, 0, 22, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#1a1a1a')); ctx.fill()
    ctx.set_source_rgba(*hexc('#e8283c')); ctx.set_line_width(16)
    ctx.arc(0, 0, 92, 0, 2*math.pi); ctx.stroke(); ctx.move_to(-65, -65); ctx.line_to(65, 65); ctx.stroke()
    ctx.restore()

def talkv(t, b): return abs(math.sin(t*14))*0.7 if b['t0'] < t < b['t1'] else 0

# ------------------------------------------------------------------ scenes
def sc_hook(ctx, t, b, T):
    yard_bg(ctx, t, 0.25)
    bulb(ctx, W/2, 760, 1.5, on=(int(t*3) % 2 == 0), t=t, wire=330, q=True)
    for i, x in enumerate((340, 540, 740)):
        switch(ctx, x, 1250, i+1, 0, s=1.2, p=prog(t, b['t0']+0.15+i*0.12, 0.3), q=True)
    ctx.save(); ctx.translate(W/2, 1530); ctx.rotate(-0.05); pill(ctx, 0, 0, 520, 120, '#e8283c', '99% FAIL', size=62, p=prog(t, b['t0']+0.6, 0.3)); ctx.restore()

def sc_jailer(ctx, t, b, T):
    yard_bg(ctx, t); clock(ctx, t, T)
    suspect(ctx, 290, GROUND+40, 0.85, '#c8b07a', t, cap='police', mood='angry', pose='point', talk=talkv(t, b))
    namebox(ctx, 290, GROUND+100, 'JAILER', 30)
    prisoner(ctx, 760, GROUND+40, 0.8, t, mood='scared', stache=True, look=-1)
    namebox(ctx, 760, GROUND+100, 'MANOJ', 30)
    pill(ctx, 540, 640, 420, 100, '#2ecc71', 'WIN = FREE', size=52, p=prog(t, b['t0']+0.8, 0.3))

def sc_cell(ctx, t, b, T):
    cell_inside(ctx, t, on=False); clock(ctx, t, T)
    paper(ctx, 300, 520, 330, 110, [('CLOSED ROOM', '#c0392b')], ang=-0.05, p=prog(t, b['t0']+0.3, 0.3), size=40)
    pill(ctx, 540, 1000, 440, 84, '#ff9a1e', 'OLD YELLOW BULB', size=40, p=prog(t, b['t0']+1.0, 0.3))

def sc_switches(ctx, t, b, T):
    cell_outside(ctx, t); clock(ctx, t, T)
    panel(ctx, p=[prog(t, b['t0']+0.2+i*0.25, 0.3) for i in range(3)])
    x, y, w, h = DOOR
    for i, sx in enumerate(SWX):
        dashed_arrow(ctx, SWX[0]+(sx-SWX[0])*1.3, SWY+120, x+30, y+420+i*60, prog(t, b['t0']+1.2+i*0.25, 0.4))
    pill(ctx, 300, 1260, 400, 84, '#e8283c', 'ONLY 1 WORKS', size=42, p=prog(t, b['t0']+2.0, 0.3))

def sc_nosee(ctx, t, b, T):
    cell_outside(ctx, t, 0.1); clock(ctx, t, T)
    panel(ctx)
    eye_no(ctx, 750, 1060, prog(t, b['t0']+0.3, 0.35))
    pill(ctx, 300, 1260, 380, 84, '#141826', 'NO WINDOW', size=42, p=prog(t, b['t0']+1.0, 0.3))

def sc_flip(ctx, t, b, T):
    cell_outside(ctx, t); clock(ctx, t, T)
    k = int((t - b['t0'])*3)
    st = tuple(((k >> i) ^ (k >> (i+1))) & 1 for i in range(3))
    panel(ctx, states=st)
    pill(ctx, 300, 1260, 460, 84, '#2d6bff', 'FLIP AS YOU LIKE', size=40, p=prog(t, b['t0']+0.3, 0.3))

def sc_once(ctx, t, b, T):
    cell_outside(ctx, t, door_sign=[('ENTER', '#1a1a1a'), ('ONCE ONLY', '#c0392b')], sp=prog(t, b['t0']+0.2, 0.3)); clock(ctx, t, T)
    panel(ctx)
    prisoner(ctx, 800, GROUND+30, 0.78, t, mood='sus', stache=True, look=1)
    p = prog(t, b['t0']+1.8, 0.3)
    if p > 0:
        ctx.save(); ctx.translate(SWX[0]+143, SWY-40); ctx.scale(1.3*back(p), 1.3*back(p))
        ctx.set_source_rgba(*hexc('#e8283c')); ctx.set_line_width(20)
        ctx.move_to(-170, -150); ctx.line_to(170, 150); ctx.move_to(170, -150); ctx.line_to(-170, 150); ctx.stroke(); ctx.restore()
        pill(ctx, 340, 1300, 480, 84, '#e8283c', 'NO TOUCHING AFTER', size=36, p=p)

def sc_clock(ctx, t, b, T):
    yard_bg(ctx, t, 0.2)
    clock_pole(ctx, W/2, CLOCK0 - max(0, t - T['h2']['t0']), top=900)
    ctx.save(); ctx.translate(W/2, 900); s = 2.0 + 0.06*math.sin(t*6); ctx.scale(s/0.75, s/0.75); ctx.translate(-W/2, -900)
    led(ctx, W/2, 900, 0.75, CLOCK0 - max(0, t - T['h2']['t0'])); ctx.restore()
    pill(ctx, W/2, 1250, 420, 90, '#ffd23f', '10 MINUTES', tcol='#141414', size=48, p=prog(t, b['t0']+0.4, 0.3))

def sc_manoj(ctx, t, b, T):
    cell_outside(ctx, t, 0.15); clock(ctx, t, T)
    panel(ctx)
    happy = t > b['t0'] + (b['t1']-b['t0'])*0.55
    spot(ctx, 450, 360, top=640, a=0.18)
    prisoner(ctx, 450, GROUND+30, 0.85, t, mood='happy' if happy else 'sus', stache=True, look=-0.8, talk=talkv(t, b) if happy else 0)
    thought(ctx, 560, 1150, '!' if happy else '?', prog(t, b['t0']+0.2, 0.3), 90)

def sc_question(ctx, t, b, T):
    cell_outside(ctx, t, 0.45); clock(ctx, t, T)
    bulb(ctx, 750, 980, 0.9, on=False, wire=120, q=True)
    panel(ctx, q=True, x0=-20, s=1.1, y=1080)
    pill(ctx, W/2, 1330, 520, 96, '#ffd23f', 'WHICH SWITCH?', tcol='#141414', size=50, p=prog(t, b['t0']+0.5, 0.3))

def sc_think(ctx, t, b, T):
    cell_outside(ctx, t, 0.55)
    left = 5 - (t - b['t1'])
    led(ctx, W/2, 620, 1.8, clamp(left, 0, 5) if t > b['t1'] else 5)
    panel(ctx, q=True, x0=60, y=1140)

def sc_end(ctx, t, b, T):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, *hexc('#2a1546')); g.add_color_stop_rgba(1, *hexc('#0c0e18')); ctx.set_source(g); ctx.paint()
    paper(ctx, W/2, 700, 840, 300, [('WHICH SWITCH', '#1a1a1a'), ('AND HOW?', '#c0392b')], p=1, size=64)
    rrect(ctx, 250, 1000, 580, 110, 55); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    word = 'ANSWER'; ty = b['t0'] + 0.3; n = int(clamp((t - ty)/1.0)*len(word)) if t >= ty else 0
    full = text_w(ctx, word, 56)
    if n: text(ctx, word[:n], W/2 - full/2, 1076, 56, '#141414', align='l')
    cx = W/2 - full/2 + (text_w(ctx, word[:n], 56) + 6 if n else 0)
    if (t*2) % 1 < 0.6: ctx.rectangle(cx, 1020, 8, 70); ctx.set_source_rgba(*hexc('#e8283c')); ctx.fill()
    text(ctx, 'Type ANSWER in the comments!', W/2, 1200, 46, '#ffd23f')
    p = 1 + 0.06*math.sin(t*8)
    ctx.save(); ctx.translate(W/2, 1340); ctx.scale(p, p); rrect(ctx, -170, -50, 340, 100, 50); ctx.set_source_rgba(*hexc('#2d6bff')); ctx.fill()
    text(ctx, '+ Follow', 0, 16, 46, '#ffffff'); ctx.restore()
    text(ctx, 'Follow for more mysteries!', W/2, 1450, 38, '#ffffff')

SCENES = dict(hook=sc_hook, jailer=sc_jailer, cell=sc_cell, switches=sc_switches, nosee=sc_nosee, flip=sc_flip,
              once=sc_once, clock=sc_clock, manoj=sc_manoj, question=sc_question, think=sc_think, end=sc_end)

BEATS = [
    dict(id='h1', sc='hook', ml='തൊണ്ണൂറ്റി ഒൻപതു ശതമാനം പേർക്കും ഇത് തെറ്റും!', en='*99%* get this *WRONG!*'),
    dict(id='h2', sc='jailer', ml='ജയിലർ തടവുകാരൻ മനോജിനോട് പറഞ്ഞു, ഇത് ശരിയാക്കിയാൽ നീ സ്വതന്ത്രൻ!', en='The jailer tells *Manoj:* get this right and you go *FREE!*'),
    dict(id='h3', sc='cell', ml='അടച്ചിട്ട ഒരു മുറിക്കുള്ളിൽ, ഒരു പഴയ മഞ്ഞ ബൾബ് തൂങ്ങിക്കിടക്കുന്നു.', en='Inside a *closed room* hangs one *old yellow bulb.*'),
    dict(id='h4', sc='switches', ml='മുറിക്കു പുറത്ത് മതിലിൽ മൂന്നു സ്വിച്ചുകൾ. അതിൽ ഒന്നു മാത്രമാണ് ബൾബിന്റേത്.', en='Outside the room: *3 switches.* Only *ONE* works the bulb.'),
    dict(id='h5', sc='nosee', ml='മുറിക്ക് ജനലില്ല. വാതിൽ അടച്ചാൽ പുറത്തു നിന്ന് വെളിച്ചം കാണില്ല.', en='*No window.* From outside you *can\'t see* the light.'),
    dict(id='h6', sc='flip', ml='സ്വിച്ചുകൾ എത്ര തവണ വേണമെങ്കിലും ഓണും ഓഫും ആക്കാം.', en='Flip the switches *as many times* as you like.'),
    dict(id='h7', sc='once', ml='പക്ഷേ, മുറിയിൽ ഒരേയൊരു തവണ മാത്രം കയറാം. അതിനു ശേഷം സ്വിച്ച് തൊടാൻ പാടില്ല!', en='But you can enter the room only *ONCE.* No touching switches after!'),
    dict(id='h8', sc='clock', ml='സമയം, പത്തു മിനിറ്റ് മാത്രം!', en='You have just *10 minutes!*'),
    dict(id='h9', sc='manoj', ml='മനോജ് ഒന്ന് ആലോചിച്ചു, പിന്നെ ചിരിച്ചു, എനിക്കു കിട്ടി!', en='Manoj thinks... then smiles: *"I\'ve got it!"*'),
    dict(id='h10', sc='question', ml='ഏതു സ്വിച്ചാണ് ബൾബിന്റേത് എന്ന്, മനോജ് എങ്ങനെ കണ്ടുപിടിക്കും?', en='*HOW* will Manoj find the *right switch?*'),
    dict(id='h11', sc='think', ml='അഞ്ചു സെക്കൻഡ് ആലോചിക്കൂ!', en='Think for *5 seconds!*', post=4.6),
    dict(id='h12', sc='end', ml='ഉത്തരം കമന്റ് ചെയ്യൂ! കൂടുതൽ മിസ്റ്ററികൾക്ക് ഫോളോ ചെയ്യൂ!', en='Type *ANSWER* in the comments! *Follow* for more!', post=1.8),
]

def main():
    stills = 'stills' in sys.argv
    tl = Timeline(BEATS, lead=0.15, gap=0.1, think=0, spk=NARR); T = tl.by; total = tl.end + 0.3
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
        caption(ctx, b.get('en'), t, t0, t1, y=230)
    out = '/home/claude/pz/out'; os.makedirs(out, exist_ok=True)
    name = 'KP_Three_Switches_One_Bulb_Mini'
    print('TOTAL', round(total, 1))
    if stills:
        for i, b in enumerate(tl.beats):
            for k, f in enumerate((0.35, 0.9)):
                tt = b['t0'] + (b['t1']-b['t0'])*f + (3 if b['sc'] == 'think' and k else 0) + (1.0 if b['sc'] == 'end' and k else 0)
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); draw(ctx, tt); surf.write_to_png(f'{out}/s{i:02d}{k}.png')
        return
    sfx = []
    for i, b in enumerate(tl.beats):
        if i: sfx.append((b['t0']-0.12, 'whoosh', 0.55))
        if b['id'] == 'h1': sfx.append((b['t0']+0.6, 'thud', 0.7))
        if b['sc'] == 'switches':
            for k in range(3): sfx.append((b['t0']+0.2+k*0.25, 'pop', 0.6))
        if b['sc'] == 'flip':
            for k in range(int((b['t1']-b['t0'])*3)): sfx.append((b['t0']+k/3, 'tick', 0.4))
        if b['sc'] in ('nosee', 'once'): sfx.append((b['t0']+0.3, 'wrong', 0.4))
        if b['id'] == 'h9': sfx.append((b['t0']+(b['t1']-b['t0'])*0.55, 'pop', 0.7))
        if b['sc'] == 'think':
            for k in range(5): sfx.append((b['t1']+k, 'tick', 0.5))
        if b['sc'] == 'end':
            for k in range(6): sfx.append((b['t0']+0.3+k*0.17, 'tick', 0.25))
    aud = f'{out}/{name}.wav'; build_mix(aud, tl, sfx, total); render_raw(f'{out}/{name}.mp4', total, draw, aud)

if __name__ == '__main__': main()
