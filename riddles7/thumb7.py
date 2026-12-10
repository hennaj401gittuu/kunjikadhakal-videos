"""Thumbnail for Hard Malayalam Riddles #7: black top bar + Velu's paddy stall with a big two-pan balance and weights 1/3/9/27, smug Arjun, shocked Meenu, confused Velu."""
import sys, math, cairo
sys.argv = ['thumb', 'none']
src = open('/home/claude/riddles7/rv7.py').read().split("if __name__ == '__main__':")[0]
g = {}; exec(compile(src, 'rv7', 'exec'), g)
human, ARJUN, MEENU, VELU7 = g['human'], g['ARJUN'], g['MEENU'], g['VELU7']
W, H = 1920, 1080
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
g['rbgs'].paint(ctx, 'church')
ctx.set_source_rgba(1, 0.75, 0.4, 0.10); ctx.paint()
g['scale2'](ctx, 960, 1000, 0.95, 0.5, [('r', '?')], [('w', 9), ('w', 27)])
human(ctx, 260, 1330, 1.0, ARJUN, dict(face=1, expr='smug', arm_l='chin', arm_r='down'), 1.0)
human(ctx, 1600, 1320, 0.92, MEENU, dict(face=-1, expr='shock', arm_l='chips', arm_r='up'), 1.0)
human(ctx, 500, 1300, 0.8, VELU7, dict(face=1, expr='scared', arm_l='hip', arm_r='point'), 1.0)
for k, kg in enumerate((1, 3)): g['weight'](ctx, 860 + k*130, 1060, 1.6, kg, glow=True)
g['tagb'](ctx, 700, 470, '1 – 40 കിലോ', 1.0, '#ffffff', bg='#c8302a', size=64)
g['ftext'](ctx, '?', 1810, 660, 220, '#ffd23f')
ctx.rectangle(0, 0, W, 300); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
g['ftext'](ctx, 'കടുകട്ടി കടങ്കഥകൾ #7', W/2, 205, 170, '#ffffff', outline_=False, maxw=1750)
g['tagb'](ctx, 1500, 390, '6% പേർക്ക് മാത്രം', 1.0, '#1a1a1a', bg='#ffd23f', size=76)
surf.write_to_png('/home/claude/riddles7/out/thumb.png')
from PIL import Image
im = Image.open('/home/claude/riddles7/out/thumb.png').convert('RGB').resize((1280, 720), Image.LANCZOS)
im.save('/home/claude/riddles7/out/KP_Hard_Malayalam_Riddles_7_thumb.jpg', quality=90)
im.resize((320, 180), Image.LANCZOS).save('/home/claude/riddles7/out/thumb_small.png')
