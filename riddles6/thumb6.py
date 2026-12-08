"""Thumbnail for Hard Malayalam Riddles #6: black top bar + 17 temple elephants in the tharavadu yard, smug Arjun, shocked Meenu, angry son, will '1/2 1/3 1/9'."""
import sys, math, cairo
sys.argv = ['thumb', 'none']
src = open('/home/claude/riddles6/rv6.py').read().split("if __name__ == '__main__':")[0]
g = {}; exec(compile(src, 'rv6', 'exec'), g)
human, ARJUN, MEENU, VINOD = g['human'], g['ARJUN'], g['MEENU'], g['VINOD']
W, H = 1920, 1080
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
g['rbgs'].paint(ctx, 'well')
ctx.set_source_rgba(1, 0.85, 0.5, 0.12); ctx.paint()
pos = [(260 + (k % 6)*250 + (k//6 % 2)*110, 620 + (k//6)*95, 0.3 + (k//6)*0.05) for k in range(17)]
for k, (x, y, s) in enumerate(pos): g['elephant'](ctx, x, y + 40, s, 1 if k % 3 else -1, k*1.0, cap=(k % 4 == 0))
human(ctx, 300, 1320, 1.0, ARJUN, dict(face=1, expr='smug', arm_l='chin', arm_r='down'), 1.0)
human(ctx, 1000, 1300, 0.9, VINOD, dict(face=1, expr='angry', arm_l='hip', arm_r='point'), 1.0)
human(ctx, 1500, 1320, 0.95, MEENU, dict(face=-1, expr='shock', arm_l='chips', arm_r='up'), 1.0)
g['tagb'](ctx, 700, 520, '17 ആനകൾ', 1.0, '#ffffff', bg='#c8302a', size=64)
g['tagb'](ctx, 1280, 560, '1/2  1/3  1/9', 1.0, '#1a1a1a', bg='#ffffff', size=60)
g['ftext'](ctx, '?', 1760, 760, 220, '#ffd23f')
ctx.rectangle(0, 0, W, 300); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
g['ftext'](ctx, 'കടുകട്ടി കടങ്കഥകൾ #6', W/2, 205, 170, '#ffffff', outline_=False, maxw=1750)
g['tagb'](ctx, 1500, 390, '6% പേർക്ക് മാത്രം', 1.0, '#1a1a1a', bg='#ffd23f', size=76)
surf.write_to_png('/home/claude/riddles6/out/thumb.png')
from PIL import Image
im = Image.open('/home/claude/riddles6/out/thumb.png').convert('RGB').resize((1280, 720), Image.LANCZOS)
im.save('/home/claude/riddles6/out/KP_Hard_Malayalam_Riddles_6_thumb.jpg', quality=90)
im.resize((320, 180), Image.LANCZOS).save('/home/claude/riddles6/out/thumb_small.png')
