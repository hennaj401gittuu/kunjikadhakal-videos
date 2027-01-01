"""Thumbnail for Hard Malayalam Riddles #12: black top bar + bedroom scene: ringing alarm clock, Kuttan shocked, Meenu laughing."""
import sys, math, cairo
sys.argv = ['thumb', 'none']
sys.path.insert(0, '/home/claude/pz'); import pz
src = open('/home/claude/riddles12/rv12.py').read().split("if __name__ == '__main__':")[0]
g = {}; exec(compile(src, 'rv12', 'exec'), g)
human, KUTTAN, MEENU, ARJUN = g['human'], g['KUTTAN'], g['MEENU'], g['ARJUN']
W, H = 1920, 1080
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
ctx.save(); ctx.translate(-200, -200); ctx.scale(1.3, 1.3); g['rbgs'].paint(ctx, 'room'); ctx.restore()
ctx.set_source_rgba(1, 0.6, 0.3, 0.06); ctx.paint()
g['alarm_clock'](ctx, 960, 1020, 1.55, 9, 0, 0.3, ring=1.0)
human(ctx, 380, 1400, 1.05, KUTTAN, dict(face=1, expr='shock', arm_l='up', arm_r='up'), 1.0)
human(ctx, 1560, 1330, 0.95, MEENU, dict(face=-1, expr='laugh', arm_l='chips', arm_r='eat'), 1.0)
g['tagb'](ctx, 960, 500, '8 മണി – 9 മണി = ?', 1.0, '#ffffff', bg='#c8302a', size=70)
ctx.rectangle(0, 0, W, 300); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
g['ftext'](ctx, 'കടുകട്ടി കടങ്കഥകൾ #12', W/2, 205, 170, '#ffffff', outline_=False, maxw=1750)
g['tagb'](ctx, 975, 372, '6% പേർക്ക് മാത്രം', 1.0, '#1a1a1a', bg='#ffd23f', size=70)
surf.write_to_png('/home/claude/riddles12/out/thumb.png')
from PIL import Image
im = Image.open('/home/claude/riddles12/out/thumb.png').convert('RGB').resize((1280, 720), Image.LANCZOS)
im.save('/home/claude/riddles12/out/KP_Hard_Malayalam_Riddles_12_thumb.jpg', quality=90)
im.resize((320, 180), Image.LANCZOS).save('/home/claude/riddles12/out/thumb_small.png')
