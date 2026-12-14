"""Thumbnail for Hard Malayalam Riddles #9: black top bar + Mammu's watermelon stall: shocked Meenu, smug Mammu, thinking Arjun, '100 കിലോ → ?' tag."""
import sys, math, cairo
sys.argv = ['thumb', 'none']
src = open('/home/claude/riddles9/rv9.py').read().split("if __name__ == '__main__':")[0]
g = {}; exec(compile(src, 'rv9', 'exec'), g)
human, ARJUN, MEENU, MAMMU = g['human'], g['ARJUN'], g['MEENU'], g['MAMMU']
W, H = 1920, 1080
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
g['rbgs'].paint(ctx, 'market')
g['board'](ctx, 640, 428, 440, 92, 'മമ്മുക്കയുടെ പഴക്കട', bg='#1a6a3a', size=44)
ctx.set_source_rgba(1, 0.7, 0.3, 0.12); ctx.paint()
for (x, y, r, rot) in g['MELONS']: g['melon'](ctx, x + 380, y + 40, r*1.25, rot)
g['melon'](ctx, 1240, 1040, 95, 0, cut=True)
human(ctx, 1650, 1330, 1.05, MAMMU, dict(face=-1, expr='smug', arm_l='hip', arm_r='point'), 1.0)
human(ctx, 260, 1320, 1.0, MEENU, dict(face=1, expr='shock', arm_l='chips', arm_r='up'), 1.0)
human(ctx, 560, 1340, 1.0, ARJUN, dict(face=1, expr='think', arm_l='chin', arm_r='down'), 1.0)
g['tagb'](ctx, 1000, 520, '100 കിലോ = ? കിലോ', 1.0, '#ffffff', bg='#c8302a', size=70)
ctx.rectangle(0, 0, W, 300); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
g['ftext'](ctx, 'കടുകട്ടി കടങ്കഥകൾ #9', W/2, 205, 170, '#ffffff', outline_=False, maxw=1750)
g['tagb'](ctx, 1560, 390, '6% പേർക്ക് മാത്രം', 1.0, '#1a1a1a', bg='#ffd23f', size=76)
surf.write_to_png('/home/claude/riddles9/out/thumb.png')
from PIL import Image
im = Image.open('/home/claude/riddles9/out/thumb.png').convert('RGB').resize((1280, 720), Image.LANCZOS)
im.save('/home/claude/riddles9/out/KP_Hard_Malayalam_Riddles_9_thumb.jpg', quality=90)
im.resize((320, 180), Image.LANCZOS).save('/home/claude/riddles9/out/thumb_small.png')
