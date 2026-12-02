"""Thumbnail for Hard Malayalam Riddles #3: black top bar + sadya kitchen with 8 payasam pots, scared cook Raju, shocked Meenu, thinking Arjun."""
import sys, math, cairo
sys.argv = ['thumb', 'x']
import importlib.util
spec = importlib.util.spec_from_file_location('rv3', '/home/claude/riddles3/rv3.py'); rv = importlib.util.module_from_spec(spec); spec.loader.exec_module(rv)
from chars import human, ARJUN, MEENU, RAJU
W, H = 1920, 1080
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
ctx.save(); ctx.translate(-300, -330); ctx.scale(1.32, 1.32)
rv.rbgs.paint(ctx, 'kitchen')
for k, x in enumerate(rv.POT_X): rv.uruli(ctx, x, rv.POT_Y + 10, 0.8, glow_=1.0 if k == 2 else 0, bad=k == 2, t=k)
ctx.restore()
rv.tagb(ctx, 640, 960, '1 POT IS SPOILED!', 1.0, '#ffffff', bg='#c8302a', size=58)
human(ctx, 1000, 1320, 1.0, RAJU, dict(face=-1, expr='scared', arm_l='down', arm_r='up'), 1.0)
human(ctx, 280, 1260, 0.95, ARJUN, dict(face=1, expr='think', arm_l='chin', arm_r='down'), 1.0)
human(ctx, 1500, 1280, 0.92, MEENU, dict(face=-1, expr='shock', arm_l='chips', arm_r='up'), 1.0)
rv.ftext(ctx, '?', 1260, 640, 220, '#ffd23f')
ctx.rectangle(0, 0, W, 300); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
rv.ftext(ctx, 'HARD RIDDLES #3', W/2, 215, 190, '#ffffff', outline_=False)
rv.tagb(ctx, 1450, 390, 'ONLY 6% SOLVE', 1.0, '#1a1a1a', bg='#ffd23f', size=84)
surf.write_to_png('/home/claude/riddles3/out/thumb.png')
from PIL import Image
im = Image.open('/home/claude/riddles3/out/thumb.png').convert('RGB').resize((1280, 720), Image.LANCZOS)
im.save('/home/claude/riddles3/out/KP_Hard_Malayalam_Riddles_3_thumb.jpg', quality=90)
im.resize((320, 180), Image.LANCZOS).save('/home/claude/riddles3/out/thumb_small.png')
