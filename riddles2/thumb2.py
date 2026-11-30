"""Thumbnail for Hard Malayalam Riddles #2: black top bar + Wayanad well scene with 3 expressive characters + frog clue."""
import sys, math, cairo
sys.argv = ['thumb', 'x']
import importlib.util
spec = importlib.util.spec_from_file_location('rv2', '/home/claude/riddles2/rv2.py'); rv = importlib.util.module_from_spec(spec); spec.loader.exec_module(rv)
from chars import human, ARJUN, MEENU, KUNJAMMA
W, H = 1920, 1080
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
ctx.save(); ctx.translate(-260, -120); ctx.scale(1.3, 1.3)
rv.rbgs.paint(ctx, 'well')
ctx.restore()
# frog on the rim (clue) + depth tag
rv.frog(ctx, 760, 830, 1.5, 1.0, 0)
rv.tagb(ctx, 760, 560, '30 ft DEEP', 1.0, '#ffffff', bg='#c8302a', size=60)
human(ctx, 1240, 1250, 0.95, KUNJAMMA, dict(face=-1, expr='scared', arm_l='down', arm_r='up'), 1.0)
human(ctx, 250, 1220, 0.9, ARJUN, dict(face=1, expr='think', arm_l='chin', arm_r='down'), 1.0)
human(ctx, 1660, 1230, 0.9, MEENU, dict(face=-1, expr='shock', arm_l='chips', arm_r='up'), 1.0)
rv.ftext(ctx, '?', 1010, 760, 220, '#ffd23f')
ctx.rectangle(0, 0, W, 300); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
rv.ftext(ctx, 'HARD RIDDLES #2', W/2, 215, 190, '#ffffff', outline_=False)
rv.tagb(ctx, 1380, 390, 'ONLY 6% SOLVE', 1.0, '#1a1a1a', bg='#ffd23f', size=84)
surf.write_to_png('/home/claude/riddles2/out/thumb.png')
from PIL import Image
im = Image.open('/home/claude/riddles2/out/thumb.png').convert('RGB').resize((1280, 720), Image.LANCZOS)
im.save('/home/claude/riddles2/out/KP_Hard_Malayalam_Riddles_2_thumb.jpg', quality=90)
im.resize((320, 180), Image.LANCZOS).save('/home/claude/riddles2/out/thumb_small.png')
