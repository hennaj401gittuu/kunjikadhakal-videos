"""Thumbnail for Hard Malayalam Riddles #11: black top bar + census scene: Vinod confused, Babu smug, 3 daughters, house plate '?'."""
import sys, math, cairo
sys.argv = ['thumb', 'none']
src = open('/home/claude/riddles11/rv11.py').read().split("if __name__ == '__main__':")[0]
g = {}; exec(compile(src, 'rv11', 'exec'), g)
human, VINOD, BABU, ANU, MEENU = g['human'], g['VINOD'], g['BABU'], g['ANU'], g['MEENU']
W, H = 1920, 1080
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
ctx.save(); ctx.translate(-700, -260); ctx.scale(1.45, 1.35); g['rbgs'].paint(ctx, 'well'); g['plate'](ctx, 1290, 600, 0.9); ctx.restore()
ctx.set_source_rgba(1, 0.6, 0.3, 0.08); ctx.paint()
human(ctx, 330, 1380, 1.05, VINOD, dict(face=1, expr='shock', arm_l='up', arm_r='up'), 1.0)
human(ctx, 860, 1360, 1.0, BABU, dict(face=-1, expr='smug', arm_l='hip', arm_r='point'), 1.0)
for k, (x, s) in enumerate(((1300, 0.60), (1490, 0.64), (1700, 0.70))):
    human(ctx, x, 1150, s, ANU, dict(face=-1, expr='laugh' if k == 2 else 'smile', arm_l='down', arm_r='wave' if k == 2 else 'down'), 1.0 + k)
g['tagb'](ctx, 1300, 860, '? × ? × ? = 36', 1.0, '#ffffff', bg='#c8302a', size=76)
ctx.rectangle(0, 0, W, 300); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
g['ftext'](ctx, 'കടുകട്ടി കടങ്കഥകൾ #11', W/2, 205, 170, '#ffffff', outline_=False, maxw=1750)
g['tagb'](ctx, 975, 372, '6% പേർക്ക് മാത്രം', 1.0, '#1a1a1a', bg='#ffd23f', size=70)
surf.write_to_png('/home/claude/riddles11/out/thumb.png')
from PIL import Image
im = Image.open('/home/claude/riddles11/out/thumb.png').convert('RGB').resize((1280, 720), Image.LANCZOS)
im.save('/home/claude/riddles11/out/KP_Hard_Malayalam_Riddles_11_thumb.jpg', quality=90)
im.resize((320, 180), Image.LANCZOS).save('/home/claude/riddles11/out/thumb_small.png')
