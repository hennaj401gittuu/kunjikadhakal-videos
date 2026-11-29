import sys, cairo, math
sys.argv = ['x', 'none']
sys.path.insert(0, '/home/claude/det2')
import ep2
from ep2 import *
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
c.save(); c.translate(W/2, H/2); c.scale(1.25, 1.25); c.translate(-900, -620)
bgs.paint(c, 'room'); almirah(c, 0, open_=True, box='empty'); powder(c, 0)
c.restore()
glow(c, 960, 640, 800, (1, 0.8, 0.4), 0.18)
human(c, 300, 1360, 1.0, SARASWATHI, dict(face=1, expr='scared', arm_l='up', arm_r='up'), 0.3)
human(c, 1500, 1330, 1.08, SHIBU, dict(face=-1, expr='smug', arm_l='hip', arm_r='down'), 0.3)
human(c, 860, 1390, 1.12, ARJUN, dict(face=1, expr='shock', arm_r='point', arm_l='hip'), 0.3)
c.rectangle(0, 0, W, 250); c.set_source_rgba(0, 0, 0, 1); c.fill()
text(c, 'WHO STOLE THE GOLD?', W/2, 178, 140, '#ffffff')
s.write_to_png('/home/claude/det2/out/thumb_full.png')
