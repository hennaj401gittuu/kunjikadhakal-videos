"""Thumbnail for Hard Malayalam Riddles #5: black top bar + 100-doors corridor, smug Arjun, shocked Meenu, scared Babu, glowing open doors."""
import sys, math, cairo
sys.argv = ['thumb', 'none']
src = open('/home/claude/riddles5/rv5.py').read().split("if __name__ == '__main__':")[0]
g = {}; exec(compile(src, 'rv5', 'exec'), g)
human, ARJUN, MEENU, BABU = g['human'], g['ARJUN'], g['MEENU'], g['BABU']
W, H = 1920, 1080
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
ctx.save(); ctx.translate(-80, -60); ctx.scale(1.1, 1.1)
g['corridor_world'](ctx, 1.0, g['B'][0], opened=(1, 4, 9))
for n in (1, 4, 9):
    x = 120 + (n - 1)*186; g['glow'](ctx, x, 640, 230, (1, 0.85, 0.3), 0.55)
    g['door'](ctx, x, 815, 120, 380, n, opened=True, hl=1.0)
ctx.restore()
human(ctx, 300, 1300, 1.0, ARJUN, dict(face=1, expr='smug', arm_l='chin', arm_r='down'), 1.0)
human(ctx, 1000, 1290, 0.85, BABU, dict(face=1, expr='scared', arm_l='up', arm_r='up'), 1.0)
human(ctx, 1440, 1300, 0.95, MEENU, dict(face=-1, expr='shock', arm_l='chips', arm_r='up'), 1.0)
g['tagb'](ctx, 760, 520, '100 വാതിൽ', 1.0, '#ffffff', bg='#c8302a', size=60)
g['ftext'](ctx, '?', 1180, 560, 190, '#ffd23f')
ctx.rectangle(0, 0, W, 300); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
g['ftext'](ctx, 'കടുകട്ടി കടങ്കഥകൾ #5', W/2, 205, 170, '#ffffff', outline_=False, maxw=1750)
g['tagb'](ctx, 1500, 390, '6% പേർക്ക് മാത്രം', 1.0, '#1a1a1a', bg='#ffd23f', size=76)
surf.write_to_png('/home/claude/riddles5/out/thumb.png')
from PIL import Image
im = Image.open('/home/claude/riddles5/out/thumb.png').convert('RGB').resize((1280, 720), Image.LANCZOS)
im.save('/home/claude/riddles5/out/KP_Hard_Malayalam_Riddles_5_thumb.jpg', quality=90)
im.resize((320, 180), Image.LANCZOS).save('/home/claude/riddles5/out/thumb_small.png')
