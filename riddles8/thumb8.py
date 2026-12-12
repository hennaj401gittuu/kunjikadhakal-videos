"""Thumbnail for Hard Malayalam Riddles #8: black top bar + Leela Bakery round cake with dashed 3-cut lines and a knife, smug Ammini, shocked Meenu, thinking Arjun."""
import sys, math, cairo
sys.argv = ['thumb', 'none']
src = open('/home/claude/riddles8/rv8.py').read().split("if __name__ == '__main__':")[0]
g = {}; exec(compile(src, 'rv8', 'exec'), g)
human, ARJUN, MEENU, AMMINI = g['human'], g['ARJUN'], g['MEENU'], g['AMMINI']
W, H = 1920, 1080
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
g['rbgs'].paint(ctx, 'bakery')
ctx.set_source_rgba(1, 0.75, 0.4, 0.10); ctx.paint()
human(ctx, 1630, 1300, 1.05, AMMINI, dict(face=-1, expr='smug', arm_l='hip', arm_r='point'), 1.0)
human(ctx, 280, 1300, 1.0, MEENU, dict(face=1, expr='shock', arm_l='chips', arm_r='up'), 1.0)
human(ctx, 560, 1330, 1.0, ARJUN, dict(face=1, expr='think', arm_l='chin', arm_r='down'), 1.0)
g['paint_clip'](ctx, 'bakery', 900)
g['round_cake'](ctx, 1080, 960, 300, 190, 2, True, 1.0, glow=1.0)
g['knife'](ctx, 1450, 860, -0.25, 1.0)
g['tagb'](ctx, 1080, 520, '3 മുറിവ് = 8 കഷണം?', 1.0, '#ffffff', bg='#c8302a', size=64)
ctx.rectangle(0, 0, W, 300); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
g['ftext'](ctx, 'കടുകട്ടി കടങ്കഥകൾ #8', W/2, 205, 170, '#ffffff', outline_=False, maxw=1750)
g['tagb'](ctx, 1560, 390, '6% പേർക്ക് മാത്രം', 1.0, '#1a1a1a', bg='#ffd23f', size=76)
surf.write_to_png('/home/claude/riddles8/out/thumb.png')
from PIL import Image
im = Image.open('/home/claude/riddles8/out/thumb.png').convert('RGB').resize((1280, 720), Image.LANCZOS)
im.save('/home/claude/riddles8/out/KP_Hard_Malayalam_Riddles_8_thumb.jpg', quality=90)
im.resize((320, 180), Image.LANCZOS).save('/home/claude/riddles8/out/thumb_small.png')
