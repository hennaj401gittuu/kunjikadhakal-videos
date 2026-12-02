"""9:16 TRY IT Short for Kandupidi: SAY THE COLOUR, NOT THE WORD (Stroop effect).
Round 1: 8 colour words printed in their own colour (easy). Round 2: 8 colour words printed in a DIFFERENT colour:
naming the ink colour is slow and error-prone because reading is automatic and the word's answer competes with the
colour's answer (Stroop effect, J. R. Stroop 1935). Two 10 s rounds with a yellow pacing pointer, answer check,
brain science scenes, STROOP EFFECT name card, comment/share/follow end.
Reuses tryit_short.py (room, kid, caption2, badge, tag, check, sparkles, brain, signal, comment box, follow, build_mix).
Clear female narrator (pz.NARR).  python3 stroop_short.py stills | render"""
import sys, math, os, cairo
sys.path.insert(0, '/home/claude/tryit'); sys.path.insert(0, '/home/claude/pz'); sys.path.insert(0, '/home/claude/money')
import tryit_short as T
import wd
from wd import text, text_w
from pz import voice, wav_dur, clamp, prog, sprog, back, hexc, rrect, lerp, smooth, NARR
W, H = 1080, 1920
NAME = 'KP_Say_the_Colour_Not_the_Word_Mini'
OUT = T.OUT
RD = 8.0                       # seconds per round
grad, otext, badge, tag, check, sparkles = T.grad, T.otext, T.badge, T.tag, T.check, T.sparkles
INK = dict(RED='#ff3b30', BLUE='#3d86ff', GREEN='#2fd25a', YELLOW='#ffd60a', PURPLE='#b85cff', ORANGE='#ff8a1e')
ROUND1 = [('GREEN', 'GREEN'), ('RED', 'RED'), ('YELLOW', 'YELLOW'), ('BLUE', 'BLUE'),
          ('PURPLE', 'PURPLE'), ('ORANGE', 'ORANGE'), ('RED', 'RED'), ('BLUE', 'BLUE')]
ROUND2 = [('RED', 'BLUE'), ('GREEN', 'YELLOW'), ('BLUE', 'RED'), ('YELLOW', 'PURPLE'),
          ('PURPLE', 'GREEN'), ('ORANGE', 'BLUE'), ('BLUE', 'ORANGE'), ('GREEN', 'RED')]   # (word, ink)
assert all(w != i for w, i in ROUND2) and all(w == i for w, i in ROUND1)

COL_O, COL_G, COL_B, COL_R, COL_Y = T.COL_O, T.COL_G, T.COL_B, T.COL_R, T.COL_Y
BEATS = [
 dict(id='h1', sc='hook', ml='നിറം പറയൂ, വാക്ക് വായിക്കരുത്! മിക്കവരും തോൽക്കും!', l1='Say the COLOUR, not the word!', l2='99% FAIL – try it!', col=COL_O),
 dict(id='s2', sc='example', ml='വാക്ക് ബ്ലൂ, പക്ഷേ നിറം ചുവപ്പ്. പറയേണ്ടത്, ചുവപ്പ്!', l1='STEP 1: say the INK colour', l2='BLUE in red = say RED!', col=COL_R, badge='STEP 1'),
 dict(id='r1', sc='intro1', ml='റൗണ്ട് ഒന്ന്. എളുപ്പം. തുടങ്ങാം!', l1='ROUND 1: EASY', l2='8 SECONDS – GO!', col=COL_G, cd=True),
 dict(id='r2', sc='intro2', at=RD + 0.3, ml='ഇനി ശരിക്കുള്ള പരീക്ഷ! വാക്ക് വായിക്കരുത്, നിറം മാത്രം! തുടങ്ങാം!', l1='ROUND 2: say the COLOUR,', l2='NOT the word – GO!', col=COL_R, cd=True),
 dict(id='a1', sc='check2', at=RD + 0.3, ml='നാക്ക് കുടുങ്ങിയോ? ഉത്തരങ്ങൾ നോക്കൂ.', l1='Did your tongue get STUCK?', l2='Check your answers!', col=COL_O, post=1.0),
 dict(id='n0', sc='brain', ml='തലച്ചോർ, വാക്ക് തനിയെ വായിച്ചു പോകും.', l1='Your brain READS the word', l2='AUTOMATICALLY', col=COL_Y),
 dict(id='n1', sc='fight', ml='വാക്കും നിറവും തമ്മിൽ വഴക്കിടും. അതുകൊണ്ട് നിങ്ങൾ പതുക്കെ ആകും.', l1='The WORD and the COLOUR', l2='FIGHT – so you SLOW DOWN!', col=COL_R),
 dict(id='n2', sc='name', ml='ഇതിന്റെ പേരാണ്, സ്ട്രൂപ്പ് എഫക്ട്!', l1='This is called the', l2='STROOP EFFECT', col=COL_Y, post=0.6),
 dict(id='e1', sc='end1', ml='എത്ര എണ്ണം ശരിയായി? കമന്റിൽ പറയൂ!', l1='How many did you get right?', l2='Comment your score!', col=COL_G),
 dict(id='e2', sc='share', ml='കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ!', l1='Send this to a friend', l2='and watch them get STUCK!', col=COL_O),
 dict(id='e3', sc='follow', ml='കൂടുതൽ രഹസ്യങ്ങൾക്ക്, ഫോളോ ചെയ്യൂ!', l1='Follow for more', l2='MYSTERIES!', col=COL_Y, post=1.4),
]

class TL:
    """timeline with several countdowns: a beat with cd=True starts a round at its end; 'at' is relative to the last round start"""
    def __init__(self, beats, lead=0.15, gap=0.22):
        self.beats = beats; self.by = {}; t = lead; self.cds = []
        for b in beats:
            b['wav'] = voice(b['ml'], NARR); b['d'] = wav_dur(b['wav'])
            if 'at' in b and self.cds: t = max(t, self.cds[-1] + b['at'])
            b['t0'] = t; b['t1'] = t + b['d']; t = b['t1'] + gap + b.get('post', 0)
            if b.get('cd'): c = b['t1'] + 0.5; self.cds.append(c); t = max(t, c)
            self.by[b['id']] = b
        self.end = t
        self.cd0 = self.cds[0]

# ------------------------------------------------------------------ art
def board_bg(ctx):
    ctx.set_source(grad(0, H, '#141836', '#232a5a')); ctx.paint()
    rrect(ctx, 50, 440, 980, 900, 40); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    rrect(ctx, 40, 430, 1000, 900, 40); ctx.set_source(grad(430, 1330, '#0d1028', '#1a1f45')); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.18); ctx.set_line_width(4); rrect(ctx, 40, 430, 1000, 900, 40); ctx.stroke()

def word_xy(k): return (300 if k % 2 == 0 else 780), 560 + (k//2)*205

def ink_word(ctx, s, x, y, ink, size=120, alpha=1.0, sc=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.select_font_face('Poppins ExtraBold', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    xb, yb, w, h, xa, ya = ctx.text_extents(s)
    ctx.move_to(-(w/2 + xb), size*0.36); ctx.text_path(s)
    ctx.set_source_rgba(*hexc(INK[ink], alpha)); ctx.fill()
    ctx.restore()

def grid(ctx, words, t, t0, pace=None, answers=0.0):
    for k, (w_, ink) in enumerate(words):
        x, y = word_xy(k); p = back(prog(t, t0 + 0.06*k, 0.3))
        if p <= 0: continue
        ink_word(ctx, w_, x, y, ink, 104, sc=max(0.01, p))
        if answers > 0:
            a = prog(answers, k*0.11, 0.12)
            if a > 0:
                tw = text_w(ctx, ink, 40) + 70
                rrect(ctx, x - tw/2, y + 58, tw, 60, 30); ctx.set_source_rgba(1, 1, 1, 0.95*a); ctx.fill()
                ctx.arc(x - tw/2 + 32, y + 88, 16, 0, 2*math.pi); ctx.set_source_rgba(*hexc(INK[ink], a)); ctx.fill()
                text(ctx, ink, x + 16, y + 103, 40, '#1b1b2a', alpha=a)
    if pace is not None and 0 <= pace < len(words):
        k = int(pace); x, y = word_xy(k); f = pace - k
        ctx.set_source_rgba(1, 0.85, 0.2, 0.9*(1 - 0.5*f)); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(x - 170, y + 75); ctx.line_to(x + 170, y + 75); ctx.stroke()
        ctx.move_to(x - 230, y - 22); ctx.line_to(x - 190, y); ctx.line_to(x - 230, y + 22); ctx.close_path(); ctx.fill()

def ring(ctx, x, y, r, rem, alpha=1.0):
    frac = clamp(rem/RD); col = '#2fd27a' if rem > 5 else ('#ffb52a' if rem > 2.5 else '#ff4a3c')
    ctx.save(); ctx.translate(x, y)
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source_rgba(0.08, 0.08, 0.2, 0.9*alpha); ctx.fill()
    ctx.set_line_width(r*0.18); ctx.set_source_rgba(1, 1, 1, 0.15*alpha); ctx.arc(0, 0, r*0.84, 0, 2*math.pi); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc(col, alpha))
    if frac > 0.001: ctx.new_path(); ctx.arc(0, 0, r*0.84, -math.pi/2, -math.pi/2 + 2*math.pi*frac); ctx.stroke()
    text(ctx, str(int(math.ceil(rem)) if rem > 0 else 0), 0, r*0.32, r*0.9, '#ffffff', alpha=alpha)
    ctx.restore()

def x_mark(ctx, x, y, p, r=60):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source_rgba(*hexc('#e2362c')); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(r*0.24); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-r*0.4, -r*0.4); ctx.line_to(r*0.4, r*0.4); ctx.move_to(r*0.4, -r*0.4); ctx.line_to(-r*0.4, r*0.4); ctx.stroke()
    ctx.restore()

def bubble(ctx, x, y, s, ink, p, tail=1):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); sc = back(p); ctx.scale(sc, sc)
    w = text_w(ctx, s, 84) + 80
    rrect(ctx, -w/2, -80, w, 150, 50); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    ctx.move_to(tail*30, 65); ctx.line_to(tail*90, 130); ctx.line_to(tail*90 - tail*20, 65); ctx.close_path(); ctx.fill()
    ink_word(ctx, s, 0, -5, ink, 84)
    ctx.restore()

def bolt(ctx, x, y, t):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.1*math.sin(t*20)); a = 0.6 + 0.4*abs(math.sin(t*12))
    ctx.move_to(-30, -110); ctx.line_to(20, -20); ctx.line_to(-10, -10); ctx.line_to(30, 110); ctx.line_to(-25, 5); ctx.line_to(5, -5); ctx.close_path()
    ctx.set_source_rgba(1, 0.9, 0.2, a); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, a); ctx.set_line_width(5); ctx.stroke(); ctx.restore()

def sweat(ctx, x, y, t):
    yy = y + 20*((t*0.7) % 1)
    ctx.save(); ctx.translate(x, yy)
    ctx.move_to(0, -30); ctx.curve_to(20, 0, 22, 20, 0, 24); ctx.curve_to(-22, 20, -20, 0, 0, -30)
    ctx.set_source_rgba(0.55, 0.85, 1, 0.95); ctx.fill(); ctx.restore()

def float_cards(ctx, t, t0):
    for k, (w_, ink, x, y, r) in enumerate((('BLUE', 'RED', 780, 620, -0.12), ('GREEN', 'PURPLE', 800, 860, 0.1), ('RED', 'YELLOW', 760, 1100, -0.06))):
        p = back(prog(t, t0 + 0.25 + 0.2*k, 0.35))
        if p <= 0: continue
        ctx.save(); ctx.translate(x, y + 14*math.sin(t*2.4 + k)); ctx.rotate(r + 0.04*math.sin(t*3 + k)); ctx.scale(p, p)
        rrect(ctx, -190, -85, 380, 170, 30); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
        rrect(ctx, -195, -95, 380, 170, 30); ctx.set_source(grad(-95, 75, '#1c2150', '#0e1130')); ctx.fill()
        ink_word(ctx, w_, -5, -10, ink, 96)
        ctx.restore()

# ------------------------------------------------------------------ draw
def draw_factory(tl):
    c1, c2 = tl.cds
    def draw(ctx, t):
        i = 0
        for j, b in enumerate(tl.beats):
            if t >= b['t0'] - 0.12: i = j
        b = tl.beats[i]; t0, t1 = b['t0'], b['t1']; sc = b['sc']
        rnd = None
        if c1 <= t < c1 + RD + 0.25: sc, rnd = 'round', 1
        elif c2 <= t < c2 + RD + 0.25: sc, rnd = 'round', 2
        if sc == 'intro1' and t >= c1: sc, rnd = 'round', 1
        z = 1.0 + 0.07*(1 - sprog(t, t0 - 0.12, 0.35)) + 0.02*prog(t, t0, max(1, t1 - t0 + 0.5))
        if sc == 'round': z = 1.0
        ctx.save(); ctx.translate(W/2, H*0.45); ctx.scale(z, z); ctx.translate(-W/2, -H*0.45)
        if sc == 'hook':
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.35)
            T.kid(ctx, 300, T.FEET, 0.85, t, aR=0.9, mood='wow')
            float_cards(ctx, t, t0)
            p = back(prog(t, t0 + 1.0, 0.3))
            if p > 0:
                ctx.save(); ctx.translate(560, 1330); ctx.rotate(-0.05); ctx.scale(p, p)
                rrect(ctx, -190, -60, 380, 120, 60); ctx.set_source_rgba(*hexc('#e2362c')); ctx.fill()
                text(ctx, '99% FAIL', 0, 26, 74, '#ffffff'); ctx.restore()
        elif sc == 'rule':
            ctx.set_source_surface(T.blur_room()); ctx.paint(); T.vignette(ctx, 0.3)
            T.kid(ctx, 280, 1650, 0.72, t, aR=0.6, mood='smile', talk=0.6)
            badge(ctx, 540, 500, 'STEP 1', prog(t, t0 + 0.2, 0.35))
            p = back(prog(t, t0 + 0.6, 0.35))
            if p > 0:
                ctx.save(); ctx.translate(730, 860); ctx.scale(p, p)
                rrect(ctx, -270, -170, 540, 340, 36); ctx.set_source(grad(-170, 170, '#1c2150', '#0e1130')); ctx.fill()
                ink_word(ctx, 'GREEN', 0, -40, 'ORANGE', 110)
                text(ctx, 'INK COLOUR = ORANGE', 0, 110, 40, '#ffffff')
                ctx.restore()
            tag(ctx, 730, 1150, 'SAY IT OUT LOUD!', prog(t, t0 + 1.6, 0.3), col='#ffd23f', size=46)
        elif sc == 'example':
            board_bg(ctx)
            ink_word(ctx, 'BLUE', 540, 700, 'RED', 230, sc=max(0.01, back(prog(t, t0, 0.35))))
            badge(ctx, 540, 500, 'STEP 1', prog(t, t0 + 0.1, 0.35))
            p1 = prog(t, t0 + 1.0, 0.3); p2 = prog(t, t0 + 2.2, 0.3)
            if p1 > 0:
                otext(ctx, 'NOT', 330, 1000, 60, '#ff6a5a', alpha=p1); ink_word(ctx, 'BLUE', 330, 1110, 'BLUE', 90, alpha=p1)
                x_mark(ctx, 330, 1250, prog(t, t0 + 1.3, 0.3), 50)
            if p2 > 0:
                otext(ctx, 'SAY', 760, 1000, 60, '#3fe08a', alpha=p2); ink_word(ctx, 'RED', 760, 1110, 'RED', 90, alpha=p2)
                check(ctx, 760, 1250, prog(t, t0 + 2.5, 0.3) * 0.6)
        elif sc == 'intro1' or sc == 'intro2':
            board_bg(ctx)
            label = 'ROUND 1' if sc == 'intro1' else 'ROUND 2'
            p = back(prog(t, t0 + 0.1, 0.4))
            if p > 0:
                ctx.save(); ctx.translate(540, 760); ctx.scale(p, p)
                otext(ctx, label, 0, 0, 170, '#ffffff', lw=20)
                otext(ctx, 'EASY' if sc == 'intro1' else 'HARD', 0, 190, 150, '#3fe08a' if sc == 'intro1' else '#ff4a4a', lw=20)
                ctx.restore()
            if sc == 'intro2': tag(ctx, 540, 1150, 'DON\'T READ – SAY THE COLOUR', prog(t, t0 + 1.0, 0.3), col='#ffd23f', size=40)
            ring(ctx, 540, 1400, 80, RD, alpha=prog(t, t0 + 0.5, 0.3))
        elif sc == 'round':
            board_bg(ctx)
            c = c1 if rnd == 1 else c2; words = ROUND1 if rnd == 1 else ROUND2
            el = t - c; spw = 0.95
            grid(ctx, words, t, c, pace=(el - 0.4)/spw if 0.4 <= el < RD else None)
            ring(ctx, 540, 1410, 80, clamp(RD - el, 0, RD))
            if el < 1.2: otext(ctx, 'GO!', 540, 1000, 200, '#3fe08a', lw=22, alpha=1 - prog(el, 0.6, 0.6))
        elif sc == 'done1':
            board_bg(ctx); grid(ctx, ROUND1, t, -10)
            for k in range(8):
                x, y = word_xy(k); check(ctx, x + 175, y - 30, prog(t, t0 + 0.2 + 0.08*k, 0.25)*0.35)
            ring(ctx, 540, 1410, 80, 0)
        elif sc == 'check2':
            board_bg(ctx); grid(ctx, ROUND2, t, -10, answers=prog(t, t0 + 0.4, 1.2))
            tag(ctx, 540, 1410, 'SAY THESE', prog(t, t0 + 0.3, 0.3), col='#ffd23f', size=46)
        elif sc == 'brain':
            ctx.set_source(grad(0, H, '#12103a', '#2a1650')); ctx.paint()
            sparkles(ctx, t, n=10, ymin=450, ymax=1400, col=(0.7, 0.7, 1))
            T.brain(ctx, 720, 760, 1.25, t, glow=0.8 + 0.2*math.sin(t*4))
            p = back(prog(t, t0 + 0.1, 0.35))
            if p > 0:
                ctx.save(); ctx.translate(260, 1150); ctx.scale(p, p)
                rrect(ctx, -180, -90, 360, 180, 30); ctx.set_source(grad(-90, 90, '#1c2150', '#0e1130')); ctx.fill()
                ink_word(ctx, 'BLUE', 0, -5, 'RED', 110); ctx.restore()
            T.signal(ctx, [(330, 1060), (480, 960), (640, 860)], t, p=prog(t, t0 + 0.8, 0.5), speed=4.0)
            tag(ctx, 720, 1080, 'READING = AUTOMATIC', prog(t, t0 + 1.4, 0.3), col='#ffd23f', size=40)
            tag(ctx, 720, 1220, 'FAST!', prog(t, t0 + 2.4, 0.3), col='#3fe08a', size=56)
        elif sc == 'fight':
            ctx.set_source(grad(0, H, '#2a0f2a', '#3a1446')); ctx.paint()
            T.brain(ctx, 540, 1060, 1.05, t, glow=0.6 + 0.4*abs(math.sin(t*6)))
            sweat(ctx, 700, 930, t); sweat(ctx, 380, 960, t + 0.4)
            otext(ctx, 'WORD', 270, 500, 50, '#ffffff', alpha=prog(t, t0 + 0.2, 0.3))
            otext(ctx, 'COLOUR', 810, 500, 50, '#ffffff', alpha=prog(t, t0 + 0.6, 0.3))
            bubble(ctx, 270 + 6*math.sin(t*14), 640, 'BLUE!', 'BLUE', prog(t, t0 + 0.2, 0.3), tail=1)
            bubble(ctx, 810 - 6*math.sin(t*14), 640, 'RED!', 'RED', prog(t, t0 + 0.6, 0.3), tail=-1)
            if t > t0 + 1.2: bolt(ctx, 540, 650, t)
            tag(ctx, 540, 1380, 'TRAFFIC JAM IN YOUR BRAIN', prog(t, t0 + 2.4, 0.3), col='#ff8a1e', size=40)
        elif sc == 'name':
            ctx.set_source_rgba(*hexc('#12103a')); ctx.paint()
            ctx.save(); ctx.translate(540, 900); ctx.rotate(t*0.2)
            for k in range(16):
                ctx.move_to(0, 0); ctx.arc(0, 0, 1600, k*2*math.pi/16, (k + 0.5)*2*math.pi/16); ctx.close_path(); ctx.set_source_rgba(0.35, 0.3, 0.9, 0.18); ctx.fill()
            ctx.restore()
            T.brain(ctx, 540, 640 + 10*math.sin(t*3), 0.9*max(0.01, back(prog(t, t0, 0.4))), t)
            p = back(prog(t, t0 + 0.5, 0.4))
            if p > 0:
                ctx.save(); ctx.translate(540, 1000); ctx.scale(p, p)
                otext(ctx, 'STROOP', 0, 0, 150, '#ffd23f', lw=18)
                otext(ctx, 'EFFECT', 0, 150, 130, '#ffffff', lw=18)
                ctx.restore()
            tag(ctx, 540, 1300, 'John Ridley Stroop, 1935', prog(t, t0 + 1.4, 0.3), col='#ffffff', bg='#2a2a6a', size=40)
            sparkles(ctx, t, n=16, ymin=450, ymax=1350)
        elif sc in ('end1', 'share'):
            ctx.set_source_surface(T.room()); ctx.paint(); T.vignette(ctx, 0.3)
            T.kid(ctx, 540, T.FEET, 1.0, t, aR=0.9 + 0.1*math.sin(t*3), mood='smile' if sc == 'end1' else 'wow')
            if sc == 'end1': T.comment_box(ctx, 1080, '6 out of 8 - SO HARD!', t, t0)
            else:
                for k, x in enumerate((210, 870)): otext(ctx, 'HA', x, 620 + 10*math.sin(t*6 + k), 90, '#ffd23f', alpha=prog(t, t0 + 0.3 + 0.2*k, 0.2))
                tag(ctx, 540, 500, 'SEND TO A FRIEND', prog(t, t0 + 0.2, 0.3), col='#ffffff', bg='#ff7a2a', size=50)
        elif sc == 'follow':
            ctx.set_source(grad(0, H, '#1a1440', '#3a1a5a')); ctx.paint()
            sparkles(ctx, t, n=18, ymin=420, ymax=1400, col=(0.9, 0.8, 1))
            T.brain(ctx, 540, 660 + 10*math.sin(t*3), 0.9, t)
            T.follow_btn(ctx, 540, 960, t, following=(t - t0) > 2.4)
            T.hand_tap(ctx, 540, 960, t, t0 + 1.8)
            otext(ctx, 'NEW TRICKS EVERY DAY', 540, 1180, 56, '#ffd23f', alpha=prog(t, t0 + 0.5, 0.3))
        ctx.restore()
        if sc != 'round':
            fl = 1 - prog(t, t0 - 0.12, 0.12)
            if 0 < fl < 1 and i: ctx.set_source_rgba(1, 1, 1, 0.22*fl); ctx.paint()
        g = cairo.LinearGradient(0, 0, 0, 420); g.add_color_stop_rgba(0, 0, 0, 0, 0.45); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.set_source(g); ctx.rectangle(0, 0, W, 420); ctx.fill()
        if sc == 'round':
            el = t - (c1 if rnd == 1 else c2)
            T.caption2(ctx, 'ROUND %d: say each' % rnd, 'COLOUR out loud!', COL_G if rnd == 1 else COL_R, t, (c1 if rnd == 1 else c2) - 0.6, (c1 if rnd == 1 else c2))
        else:
            T.caption2(ctx, b['l1'], b['l2'], b['col'], t, t0, t1)
    return draw

def sfx_list(tl):
    sfx = []
    for i, b in enumerate(tl.beats):
        if i: sfx.append((b['t0'] - 0.12, 'whoosh', 0.5))
        if b['id'] == 'h1': sfx.append((b['t0'] + 0.3, 'pop', 0.7)); sfx.append((b['t0'] + 1.0, 'pop', 0.6))
        if b.get('badge'): sfx.append((b['t0'] + 0.2, 'pop', 0.7))
        if b['sc'] == 'example': sfx.append((b['t0'] + 2.5, 'right', 0.5))
        if b['sc'] in ('brain', 'fight', 'name'): sfx.append((b['t0'] + 0.5, 'pop', 0.5))
        if b['sc'] == 'check2':
            for k in range(8): sfx.append((b['t0'] + 0.4 + k*0.13, 'pop', 0.3))
        if b['sc'] == 'end1':
            for k in range(8): sfx.append((b['t0'] + 0.35 + k*0.15, 'tick', 0.25))
        if b['sc'] == 'follow': sfx.append((b['t0'] + 2.4, 'pop', 0.6))
    for c in tl.cds:
        sfx.append((c, 'pop', 0.6))
        for k in range(int(RD)): sfx.append((c + k, 'tick', 0.2 if k < 5 else 0.4))
        sfx.append((c + RD, 'right', 0.5))
    return sfx

if __name__ == '__main__':
    tl = TL(BEATS)
    total = tl.end + 0.4
    draw = draw_factory(tl)
    print('TOTAL', round(total, 1), 'rounds', [round(c, 1) for c in tl.cds])
    for b in tl.beats: print(b['id'], round(b['t0'], 1), round(b['t1'], 1))
    if 'stills' in sys.argv:
        k = 0; times = []
        for b in tl.beats: times += [b['t0'] + 0.9, b['t1'] - 0.05]
        times += [tl.cds[0] + 3, tl.cds[1] + 5]
        for tt in sorted(times):
            surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); draw(ctx, tt)
            surf.write_to_png(f'{OUT}/st{k:02d}.png'); k += 1
    elif 'render' in sys.argv:
        aud = f'{OUT}/{NAME}.wav'; T.build_mix(aud, tl, sfx_list(tl), total)
        wd.render_raw(f'{OUT}/{NAME}.mp4', total, draw, aud)
