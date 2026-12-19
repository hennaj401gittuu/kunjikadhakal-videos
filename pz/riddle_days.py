"""Logic-riddle Short (Kandupidi 1:30 PM, 19 Dec 2026): TWO GUARDS, WHICH DAY? ALL on-screen text Malayalam.
Prisoner Harish has lost track of the days in a dark cell. Name today's day correctly -> freedom.
Guard Kuttan lies on Mon/Tue/Wed (truth otherwise), guard Basheer lies on Thu/Fri/Sat (truth otherwise); both truthful on Sunday.
Both say: "Yesterday was my lying day." ANSWER (never shown): Thursday. Checked in days_verify.py.
Reuses riddle_liars / riddle_bridge / riddle_guards jail-yard art."""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/pz')
import case_kathakali as K          # FIRST: mlpatch + Malayalam caption / bubble / comment box
import mltext, wd
from wd import W, H, NARR, text, pill, namebox, suspect, spot, build_mix, render_raw
from pz import clamp, prog, sprog, back, hexc, rrect, fill_stroke
from riddle_bridge import sky, ground, led, clock_pole, prisoner, thought, GROUND
from riddle_guards import bricks
from riddle_liars import Timeline, talkv, dim_fig
import days_verify

CLOCK0 = 600
KX, BX = 300, 780
MALE = ('male', 1.0, 0.94)
DAYS = ['തിങ്കൾ', 'ചൊവ്വ', 'ബുധൻ', 'വ്യാഴം', 'വെള്ളി', 'ശനി', 'ഞായർ']
LIE = {'കുട്ടൻ': {0, 1, 2}, 'ബഷീർ': {3, 4, 5}}
GUARD = {'കുട്ടൻ': dict(robe='#55663f', hair='#1b1410'), 'ബഷീർ': dict(robe='#3f5a7a', hair='#0e0e10')}

def yard(ctx, t, dark=0.0, top=760):
    sky(ctx, t); bricks(ctx, top=top); ground(ctx)
    if dark: ctx.set_source_rgba(0.03, 0.02, 0.1, dark); ctx.paint()

def clock(ctx, t, T, x=880, y=470, s=0.42):
    t0 = T['h4']['t0']
    led(ctx, x, y, s, CLOCK0 - max(0, t - t0) if t > t0 else CLOCK0)

def guard(ctx, x, nm, t, s=0.8, talk=0.0, mood='neutral', look=0.0, p=1.0, pose='down', name=True):
    if p <= 0: return
    g = GUARD[nm]; sc = back(p)
    ctx.save(); ctx.translate(x, GROUND+60); ctx.scale(sc, sc); ctx.translate(-x, -(GROUND+60))
    suspect(ctx, x, GROUND+60, s, g['robe'], t, cap='police', mood=mood, talk=talk, stache=True, look=look, hair=g['hair'], pose=pose)
    if name: namebox(ctx, x, GROUND+110, nm, 34)
    ctx.restore()

def guards(ctx, t, s=0.8, **kw):
    guard(ctx, KX, 'കുട്ടൻ', t, s, look=0.4, **kw); guard(ctx, BX, 'ബഷീർ', t, s, look=-0.4, **kw)

def calendar(ctx, t, cy, rows, reveal=None, sunday=0.0, p=1.0, q=False):
    """week card: header of 7 Malayalam day names; one row per guard with red 'നുണ' / green 'സത്യം' cells.
    reveal: {name: 0..1} fraction of cells shown (default all)."""
    if p <= 0: return
    reveal = reveal or {}
    NW, CW, HH, RH = 150, 118, 72, 104
    tw = NW + 7*CW; x0 = -tw/2
    th = HH + RH*len(rows)
    ctx.save(); ctx.translate(W/2, cy); sc = back(p); ctx.scale(sc, sc)
    ctx.set_source_rgba(0, 0, 0, 0.35); rrect(ctx, x0-14, -th/2-6, tw+40, th+36, 20); ctx.fill()
    rrect(ctx, x0-20, -th/2-16, tw+40, th+32, 20); fill_stroke(ctx, '#f4ead2', 5)
    y = -th/2
    for i, d in enumerate(DAYS):
        cx = x0 + NW + CW*i + CW/2
        if q:
            ctx.save(); ctx.translate(0, 4*math.sin(t*5 + i))
        mltext.draw(ctx, d, cx, y + HH/2, 34, color=(0.12, 0.1, 0.14), stroke=None, max_w=CW-10, max_lines=1)
        if q: ctx.restore()
    for r, nm in enumerate(rows):
        ry = y + HH + RH*r
        mltext.draw(ctx, nm, x0 + NW/2, ry + RH/2, 36, color=(0.12, 0.1, 0.14), stroke=None, max_w=NW-12, max_lines=1)
        f = reveal.get(nm, 1.0)
        for i in range(7):
            cf = clamp(f*7 - i)
            if cf <= 0: continue
            lie = i in LIE[nm]
            cx = x0 + NW + CW*i
            ctx.save(); ctx.translate(cx + CW/2, ry + RH/2); s2 = back(cf); ctx.scale(s2, s2)
            rrect(ctx, -CW/2+6, -RH/2+8, CW-12, RH-16, 14)
            ctx.set_source_rgba(*hexc('#e8283c' if lie else '#2ecc71')); ctx.fill()
            mltext.draw(ctx, 'നുണ' if lie else 'സത്യം', 0, 2, 32, color=(1, 1, 1), stroke=None, max_w=CW-22, max_lines=1)
            ctx.restore()
    if sunday > 0:
        cx = x0 + NW + CW*6
        ctx.set_source_rgba(*hexc('#ffd23f', sunday)); ctx.set_line_width(9)
        rrect(ctx, cx-2, y+4, CW+4, th-8, 16); ctx.stroke()
    ctx.restore()

def cell_bars(ctx, a=1.0):
    ctx.set_source_rgba(0.12, 0.12, 0.15, a);
    for k in range(9):
        x = 60 + k*120
        rrect(ctx, x-11, 560, 22, GROUND-500, 8); ctx.fill()
    ctx.rectangle(0, 620, W, 26); ctx.fill(); ctx.rectangle(0, 1380, W, 26); ctx.fill()

# ------------------------------------------------------------------ scenes
def sc_hook(ctx, t, b, T):
    yard(ctx, t, 0.35); clock(ctx, t, T)
    guards(ctx, t)
    thought(ctx, KX+60, 980, '?', prog(t, b['t0']+0.2, 0.3), 100)
    thought(ctx, BX+60, 980, '?', prog(t, b['t0']+0.4, 0.3), 100)
    ctx.save(); ctx.translate(W/2, 640); ctx.rotate(-0.05)
    pill(ctx, 0, 0, 620, 120, '#e8283c', '99% പേരും തോൽക്കും', size=56, p=prog(t, b['t0']+0.6, 0.3)); ctx.restore()

def sc_cell(ctx, t, b, T):
    yard(ctx, t, 0.72, top=520)
    # small high window with a sliver of light
    rrect(ctx, W/2-90, 560, 180, 110, 10); ctx.set_source_rgba(0.95, 0.75, 0.5, 0.5); ctx.fill()
    spot(ctx, W/2, 260, top=640, a=0.14)
    prisoner(ctx, W/2, GROUND+60, 0.95, t, mood='scared', stache=False, look=math.sin(t*1.7)*0.6)
    namebox(ctx, W/2, GROUND+110, 'ഹരീഷ്', 34)
    cell_bars(ctx, 0.92)
    d = b['t1'] - b['t0']
    pill(ctx, W/2, 760, 620, 100, '#ffd23f', 'ഇന്ന് ഏത് ദിവസം?', tcol='#141414', size=50, p=prog(t, b['t0']+d*0.5, 0.3))

def sc_jailer(ctx, t, b, T):
    sky(ctx, t); bricks(ctx, top=900); ground(ctx); clock(ctx, t, T)
    suspect(ctx, 300, GROUND+60, 0.85, '#5d4a2e', t, cap='police', mood='angry', pose='point', talk=talkv(t, b), stache=True)
    namebox(ctx, 300, GROUND+110, 'ജയിലർ', 34)
    prisoner(ctx, 770, GROUND+60, 0.8, t, mood='scared', stache=False, look=-1)
    namebox(ctx, 770, GROUND+110, 'ഹരീഷ്', 34)
    pill(ctx, 540, 640, 600, 100, '#2ecc71', 'ശരിയായാൽ മോചനം!', size=50, p=prog(t, b['t0']+0.9, 0.3))

def sc_clock(ctx, t, b, T):
    sky(ctx, t); bricks(ctx, top=1100); ground(ctx)
    v = CLOCK0 - max(0, t - T['h4']['t0'])
    clock_pole(ctx, W/2, v, top=900)
    ctx.save(); ctx.translate(W/2, 900); s = 2.0 + 0.06*math.sin(t*6); ctx.scale(s/0.75, s/0.75); ctx.translate(-W/2, -900)
    led(ctx, W/2, 900, 0.75, v); ctx.restore()
    pill(ctx, W/2, 1250, 460, 96, '#ffd23f', '10 മിനിറ്റ്', tcol='#141414', size=52, p=prog(t, b['t0']+0.4, 0.3))

def sc_guards(ctx, t, b, T):
    yard(ctx, t); clock(ctx, t, T)
    pk = prog(t, b['t0']+0.1, 0.35); pb = prog(t, b['t0']+b['d']*0.5, 0.35)
    spot(ctx, KX, 300, top=640, a=0.12*pk); spot(ctx, BX, 300, top=640, a=0.12*pb)
    guard(ctx, KX, 'കുട്ടൻ', t, p=pk, look=0.4); guard(ctx, BX, 'ബഷീർ', t, p=pb, look=-0.4)
    pill(ctx, W/2, 640, 520, 96, '#141826', 'രണ്ടു കാവൽക്കാർ', size=48, p=prog(t, b['t0']+0.3, 0.3))

def sc_kweek(ctx, t, b, T):
    yard(ctx, t, 0.3); clock(ctx, t, T)
    spot(ctx, KX, 300, top=640, a=0.18)
    guards(ctx, t, s=0.72); dim_fig(ctx, BX, 0.5)
    d = b['t1'] - b['t0']
    calendar(ctx, t, 720, ['കുട്ടൻ'], reveal={'കുട്ടൻ': prog(t, b['t0']+0.3, d*0.6)}, p=prog(t, b['t0'], 0.3))

def sc_bweek(ctx, t, b, T):
    yard(ctx, t, 0.3); clock(ctx, t, T)
    spot(ctx, BX, 300, top=640, a=0.18)
    guards(ctx, t, s=0.72); dim_fig(ctx, KX, 0.5)
    d = b['t1'] - b['t0']
    calendar(ctx, t, 770, ['കുട്ടൻ', 'ബഷീർ'], reveal={'ബഷീർ': prog(t, b['t0']+0.3, d*0.6)})

def sc_sunday(ctx, t, b, T):
    yard(ctx, t, 0.3); clock(ctx, t, T)
    guards(ctx, t, s=0.72, mood='smile')
    calendar(ctx, t, 770, ['കുട്ടൻ', 'ബഷീർ'], sunday=prog(t, b['t0']+0.3, 0.3)*(0.75+0.25*math.sin(t*8)))

def sc_ask(ctx, t, b, T):
    yard(ctx, t); clock(ctx, t, T)
    prisoner(ctx, 190, GROUND+60, 0.72, t, mood='neutral', stache=False, talk=talkv(t, b, 0.3, 0.95), look=0.6)
    namebox(ctx, 190, GROUND+110, 'ഹരീഷ്', 32)
    guard(ctx, 560, 'കുട്ടൻ', t, s=0.72, look=-0.6); guard(ctx, 880, 'ബഷീർ', t, s=0.72, look=-0.6)
    wd.bubble(ctx, 330, 960, 'ഇന്ന് ഏത് ദിവസമാണ്?', p=prog(t, b['t0']+b['d']*0.35, 0.3), tail=-1)

def sc_say(ctx, t, b, T, who):
    yard(ctx, t, 0.3); clock(ctx, t, T)
    x, ox = (KX, BX) if who == 'കുട്ടൻ' else (BX, KX)
    spot(ctx, x, 340, top=600, a=0.2)
    guard(ctx, x, who, t, talk=talkv(t, b), look=0.0)
    other = 'ബഷീർ' if who == 'കുട്ടൻ' else 'കുട്ടൻ'
    guard(ctx, ox, other, t, look=0.4 if ox < x else -0.4)
    dim_fig(ctx, ox)
    wd.bubble(ctx, x + (120 if who == 'കുട്ടൻ' else -120), 900, 'ഇന്നലെ എന്റെ *നുണദിവസമായിരുന്നു!*', size=52,
              p=prog(t, b['t0']+0.05, 0.3), tail=-1 if who == 'കുട്ടൻ' else 1)

def sc_kuttan(ctx, t, b, T): sc_say(ctx, t, b, T, 'കുട്ടൻ')
def sc_basheer(ctx, t, b, T): sc_say(ctx, t, b, T, 'ബഷീർ')

def sc_confused(ctx, t, b, T):
    yard(ctx, t, 0.25); clock(ctx, t, T)
    spot(ctx, W/2, 380, top=560, a=0.18)
    prisoner(ctx, W/2, GROUND+110, 1.0, t, mood='scared', stache=False, look=math.sin(t*3))
    ctx.save(); ctx.translate(W/2+95, GROUND-560 + 10*((t*1.5) % 1)); ctx.move_to(0, -22); ctx.curve_to(16, 0, 14, 18, 0, 18); ctx.curve_to(-14, 18, -16, 0, 0, -22)
    ctx.set_source_rgba(*hexc('#8fd3ff')); ctx.fill(); ctx.restore()
    d = b['t1'] - b['t0']
    thought(ctx, 240, 840, '?', prog(t, b['t0']+0.2, 0.3), 90)
    thought(ctx, 840, 780, '?', prog(t, b['t0']+0.5, 0.3), 90)
    ctx.save(); ctx.translate(W/2, 640); sc = back(prog(t, b['t0']+d*0.35, 0.3))
    if sc > 0.05:
        ctx.scale(sc, sc); rrect(ctx, -330, -62, 660, 124, 16); fill_stroke(ctx, '#f4ead2', 4)
        mltext.draw(ctx, 'ആര് *സത്യം?* ആര് *നുണ?*', 0, 2, 54, color=(0.1, 0.1, 0.12), stroke=None, hi=(0.78, 0.12, 0.1), max_w=600, max_lines=1)
    ctx.restore()

def sc_question(ctx, t, b, T):
    yard(ctx, t, 0.4); clock(ctx, t, T)
    guards(ctx, t, s=0.72)
    calendar(ctx, t, 780, ['കുട്ടൻ', 'ബഷീർ'], q=True)
    pill(ctx, W/2, 560, 640, 100, '#ffd23f', 'ഇന്ന് ഏത് ദിവസം?', tcol='#141414', size=50, p=prog(t, b['t0']+0.5, 0.3))

def sc_think(ctx, t, b, T):
    yard(ctx, t, 0.65)
    guards(ctx, t, s=0.72)
    left = 5 - (t - b['t1'])
    led(ctx, W/2, 760, 1.6, clamp(left, 0, 5) if t > b['t1'] else 5)

def sc_end(ctx, t, b, T):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, *hexc('#2a1546')); g.add_color_stop_rgba(1, *hexc('#0c0e18')); ctx.set_source(g); ctx.paint()
    ctx.save(); ctx.translate(W/2, 620); ctx.rotate(-0.03)
    ctx.set_source_rgba(0, 0, 0, 0.35); ctx.rectangle(-410, -130, 840, 280); ctx.fill()
    ctx.rectangle(-420, -140, 840, 280); fill_stroke(ctx, '#f4ead2', 4)
    mltext.draw(ctx, 'ഇന്ന് *ഏത് ദിവസം?*', 0, 0, 76, color=(0.1, 0.1, 0.12), stroke=None, hi=(0.78, 0.12, 0.1), max_w=760, max_lines=1)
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

SCENES = dict(hook=sc_hook, cell=sc_cell, jailer=sc_jailer, clock=sc_clock, guards=sc_guards, kweek=sc_kweek, bweek=sc_bweek,
              sunday=sc_sunday, ask=sc_ask, kuttan=sc_kuttan, basheer=sc_basheer, confused=sc_confused,
              question=sc_question, think=sc_think, end=sc_end)

BEATS = [
    dict(id='h1', sc='hook', ml='നൂറിൽ ഒരാൾക്കു മാത്രമേ ഇത് കണ്ടുപിടിക്കാൻ പറ്റൂ!', en='*1%* പേർക്കു മാത്രമേ ഇത് *കണ്ടുപിടിക്കാൻ* പറ്റൂ!'),
    dict(id='h2', sc='cell', ml='തടവുകാരൻ ഹരീഷിന്, ഇന്ന് ഏത് ദിവസമാണെന്ന് ഓർമ്മയില്ല.', en='തടവുകാരൻ *ഹരീഷിന്* ദിവസം *ഓർമ്മയില്ല*'),
    dict(id='h3', sc='jailer', ml='ജയിലർ പറഞ്ഞു, ദിവസം ശരിയായി പറഞ്ഞാൽ മോചനം!', en='ദിവസം *ശരിയായി* പറഞ്ഞാൽ *മോചനം!*'),
    dict(id='h4', sc='clock', ml='സമയം, പത്തു മിനിറ്റ് മാത്രം!', en='സമയം *10 മിനിറ്റ്* മാത്രം!'),
    dict(id='h5', sc='guards', ml='രണ്ടു കാവൽക്കാർ, കുട്ടനും ബഷീറും.', en='മുന്നിൽ *കുട്ടനും ബഷീറും*'),
    dict(id='h6', sc='kweek', ml='കുട്ടൻ, തിങ്കൾ, ചൊവ്വ, ബുധൻ ദിവസങ്ങളിൽ നുണ മാത്രം പറയും, ബാക്കി ദിവസം സത്യം.', en='കുട്ടൻ: *തിങ്കൾ ചൊവ്വ ബുധൻ* നുണ മാത്രം'),
    dict(id='h7', sc='bweek', ml='ബഷീർ, വ്യാഴം, വെള്ളി, ശനി ദിവസങ്ങളിൽ നുണ മാത്രം, ബാക്കി ദിവസം സത്യം.', en='ബഷീർ: *വ്യാഴം വെള്ളി ശനി* നുണ മാത്രം'),
    dict(id='h8', sc='sunday', ml='ഞായറാഴ്ച, രണ്ടുപേരും സത്യം മാത്രം പറയും.', en='*ഞായർ*: രണ്ടുപേരും *സത്യം*'),
    dict(id='h9', sc='ask', ml='ഇന്ന് ഏത് ദിവസമാണ്?', spk=MALE, en='ഹരീഷ്: ഇന്ന് *ഏത് ദിവസമാണ്?*'),
    dict(id='h10', sc='kuttan', ml='ഇന്നലെ, എന്റെ നുണദിവസമായിരുന്നു!', en='കുട്ടൻ: ഇന്നലെ എന്റെ *നുണദിവസമായിരുന്നു!*', spk=MALE, pre=0.1),
    dict(id='h11', sc='basheer', ml='ഇന്നലെ, എന്റെ നുണദിവസമായിരുന്നു!', en='ബഷീറും: ഇന്നലെ എന്റെ *നുണദിവസമായിരുന്നു!*', spk=MALE, pre=0.1, post=0.2),
    dict(id='h12', sc='confused', ml='ഹരീഷ് കുഴങ്ങി. ആരാണ് സത്യം പറയുന്നത്?', en='ആരാണ് *സത്യം* പറയുന്നത്?'),
    dict(id='h13', sc='question', ml='ഇനി ചോദ്യം. ഇന്ന് ഏത് ദിവസമാണ്?', en='ഇനി ചോദ്യം: ഇന്ന് *ഏത് ദിവസം?*', pre=0.3),
    dict(id='h14', sc='think', ml='അഞ്ചു സെക്കൻഡ് ആലോചിക്കൂ!', en='*ആലോചിക്കൂ...*', post=4.6),
    dict(id='h15', sc='end', ml='ഉത്തരം കമന്റ് ചെയ്യൂ! കൂടുതൽ രഹസ്യങ്ങൾക്ക് ഫോളോ ചെയ്യൂ!', en=None, post=0.8),
]

def main():
    assert days_verify.solve() == ['Thu']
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
    name = 'KP_Two_Guards_Which_Day_Mini'
    print('TOTAL', round(total, 1))
    if stills:
        for i, b in enumerate(tl.beats):
            for k, f in enumerate((0.35, 0.95)):
                tt = b['t0'] + (b['t1']-b['t0'])*f + (3 if b['sc'] == 'think' and k else 0) + (1.2 if b['sc'] == 'end' and k else 0)
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); draw(ctx, tt); surf.write_to_png(f'{out}/d{i:02d}{k}.png')
        return
    sfx = []
    for i, b in enumerate(tl.beats):
        d = b['t1'] - b['t0']
        if i: sfx.append((b['t0']-0.12, 'whoosh', 0.55))
        if b['id'] == 'h1': sfx.append((b['t0']+0.6, 'thud', 0.7))
        if b['sc'] == 'guards': sfx += [(b['t0']+0.1, 'pop', 0.5), (b['t0']+d*0.5, 'pop', 0.5)]
        if b['sc'] in ('kweek', 'bweek'):
            for k in range(7): sfx.append((b['t0']+0.3+d*0.6*k/7, 'tick', 0.35))
        if b['sc'] == 'sunday': sfx.append((b['t0']+0.3, 'pop', 0.6))
        if b['sc'] == 'cell': sfx.append((b['t0']+d*0.5, 'pop', 0.5))
        if b['sc'] == 'jailer': sfx.append((b['t0']+0.9, 'pop', 0.6))
        if b['sc'] in ('kuttan', 'basheer', 'ask'): sfx.append((b['t0']+0.1, 'pop', 0.5))
        if b['sc'] == 'question': sfx.append((b['t0']+0.5, 'pop', 0.6))
        if b['sc'] == 'think':
            for k in range(5): sfx.append((b['t1']+k, 'tick', 0.5))
        if b['sc'] == 'end':
            for k in range(6): sfx.append((b['t0']+0.3+k*0.17, 'tick', 0.25))
    aud = f'{out}/{name}.wav'; build_mix(aud, tl, sfx, total); render_raw(f'{out}/{name}.mp4', total, draw, aud)

if __name__ == '__main__': main()
