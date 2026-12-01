import sys, cairo, math
sys.argv = ['x', 'none']
sys.path.insert(0, '/home/claude/det3')
import ep3
from ep3 import *
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
c.save(); c.translate(W/2, H/2); c.scale(1.2, 1.2); c.translate(-960, -600)
bgs.paint(c, 'office'); cabinet_front(c, 0, has_trophy=False); window_glass(c, 0, broken=True); boot_sole(c, 640, FLOOR + 40, 0.42, rot=-1.3)
c.restore()
glow(c, 960, 640, 800, (1, 0.8, 0.4), 0.15)
# small trophy ghost with question mark in the empty cabinet
c.save(); c.translate(W/2, H/2); c.scale(1.2, 1.2); c.translate(-960, -600)
c.push_group(); trophy(c, CAB[0] + CAB[2]/2, CAB[1] + 255, 0.62, 0, glint=False); c.pop_group_to_source(); c.paint_with_alpha(0.35)
text(c, '?', CAB[0] + CAB[2]/2, CAB[1] + 170, 150, '#ffd23f')
c.restore()
human(c, 330, 1400, 1.02, LATHA, dict(face=1, expr='scared', arm_l='up', arm_r='up'), 0.3)
human(c, 1520, 1360, 1.0, SAJEEV, dict(face=-1, expr='smug', arm_l='hip', arm_r='down'), 0.3)
human(c, 900, 1400, 1.1, ARJUN, dict(face=1, expr='shock', arm_r='point', arm_l='hip'), 0.3)
c.rectangle(0, 0, W, 250); c.set_source_rgba(0, 0, 0, 1); c.fill()
text(c, 'WHO STOLE THE TROPHY?', W/2, 178, 132, '#ffffff')
s.write_to_png('/home/claude/det3/out/thumb_full.png')
from PIL import Image
im = Image.open('/home/claude/det3/out/thumb_full.png').convert('RGB'); im.save('/home/claude/det3/out/KP_Who_Stole_the_School_Trophy_thumb.jpg', quality=90)
im.resize((320, 180)).save('/home/claude/det3/out/thumb_small.png')
