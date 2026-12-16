"""Thumbnail for Hard Malayalam Riddles #10: black top bar + Kochi tower: Shibu shocked, phone falling, scared Meenu, thinking Arjun."""
import sys, math, cairo
sys.argv = ['thumb', 'none']
src = open('/home/claude/riddles10/rv10.py').read().split("if __name__ == '__main__':")[0]
g = {}; exec(compile(src, 'rv10', 'exec'), g)
human, ARJUN, MEENU, SHIBU = g['human'], g['ARJUN'], g['MEENU'], g['SHIBU']
W, H = 1920, 1080
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
ctx.save(); ctx.translate(-480, -190); ctx.scale(1.5, 1.3); g['rbgs'].paint(ctx, 'flat10'); ctx.restore()
ctx.set_source_rgba(1, 0.6, 0.3, 0.10); ctx.paint()
human(ctx, 230, 1330, 1.0, ARJUN, dict(face=1, expr='think', arm_l='chin', arm_r='down'), 1.0)
human(ctx, 560, 1300, 1.0, MEENU, dict(face=1, expr='scared', arm_l='chips', arm_r='up'), 1.0)
human(ctx, 1600, 1340, 1.02, SHIBU, dict(face=-1, expr='shock', arm_l='up', arm_r='up'), 1.0)
g['glow'](ctx, 1225, 700, 260, (1, 0.9, 0.5), 0.6)
for k in range(5): ctx.move_to(1140 + k*42, 400); ctx.line_to(1140 + k*42, 500 + 22*(k % 2)); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(9); ctx.stroke()
g['phone'](ctx, 1225, 700, 1.05, rot=0.45, crack=1.0)
g['tagb'](ctx, 960, 985, '36 നില, 2 ഫോൺ!', 1.0, '#ffffff', bg='#c8302a', size=84)
ctx.rectangle(0, 0, W, 300); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
g['ftext'](ctx, 'കടുകട്ടി കടങ്കഥകൾ #10', W/2, 205, 170, '#ffffff', outline_=False, maxw=1750)
g['tagb'](ctx, 975, 372, '6% പേർക്ക് മാത്രം', 1.0, '#1a1a1a', bg='#ffd23f', size=70)
surf.write_to_png('/home/claude/riddles10/out/thumb.png')
from PIL import Image
im = Image.open('/home/claude/riddles10/out/thumb.png').convert('RGB').resize((1280, 720), Image.LANCZOS)
im.save('/home/claude/riddles10/out/KP_Hard_Malayalam_Riddles_10_thumb.jpg', quality=90)
im.resize((320, 180), Image.LANCZOS).save('/home/claude/riddles10/out/thumb_small.png')
