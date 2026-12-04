"""Thumbnail for Hard Malayalam Riddles #4: black top bar + LUCKY BOX stage, smug host Arjun, shocked Meenu, open EMPTY box 3."""
import sys, math, cairo
sys.argv = ['thumb', 'none']
src = open('/home/claude/riddles4/rv4.py').read().split("if __name__ == '__main__':")[0]
g = {}; exec(compile(src, 'rv4', 'exec'), g)
human, ARJUN, MEENU = g['human'], g['ARJUN'], g['MEENU']
W, H = 1920, 1080
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
ctx.save(); ctx.translate(-260, -420); ctx.scale(1.3, 1.3)
g['rbgs'].paint(ctx, 'quiz')
for k, x in enumerate(g['BOX_X']):
    g['lbox'](ctx, x, g['BOX_Y'], 0.95, k + 1, 'open' if k == 2 else 'closed', 'empty' if k == 2 else None, hl=0.9 if k == 1 else 0)
ctx.restore()
human(ctx, 260, 1330, 1.05, ARJUN, dict(face=1, expr='smug', arm_l='chin', arm_r='down'), 1.0)
human(ctx, 1560, 1300, 1.0, MEENU, dict(face=-1, expr='shock', arm_l='chips', arm_r='up'), 1.0)
g['coin'](ctx, 1000, 520, 70, glint=1.2)
g['ftext'](ctx, '?', 1000, 430, 150, '#ffd23f')
g['tagb'](ctx, 760, 990, 'STAY OR SWITCH?', 1.0, '#ffffff', bg='#c8302a', size=58)
ctx.rectangle(0, 0, W, 300); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
g['ftext'](ctx, 'HARD RIDDLES #4', W/2, 215, 190, '#ffffff', outline_=False)
g['tagb'](ctx, 1460, 390, 'ONLY 6% SOLVE', 1.0, '#1a1a1a', bg='#ffd23f', size=84)
surf.write_to_png('/home/claude/riddles4/out/thumb.png')
from PIL import Image
im = Image.open('/home/claude/riddles4/out/thumb.png').convert('RGB').resize((1280, 720), Image.LANCZOS)
im.save('/home/claude/riddles4/out/KP_Hard_Malayalam_Riddles_4_thumb.jpg', quality=90)
im.resize((320, 180), Image.LANCZOS).save('/home/claude/riddles4/out/thumb_small.png')
