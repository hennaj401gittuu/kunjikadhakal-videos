import sys, cairo, math
sys.argv = ['x', 'none']
sys.path.insert(0, '/home/claude/det6')
exec(open('/home/claude/det6/ep6.py').read().split("if __name__ == '__main__':")[0])
import mltext
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
c.save(); c.translate(W/2, H/2 + 120); c.scale(1.2, 1.2); c.translate(-1000, -700)
bgs.paint(c, 'bak')
oven_panel(c, 'stop', 0.3)
glow(c, 1150, 760, 600, (1, 0.9, 0.6), 0.25)
drops(c, 1.0, 1.0, True)
human(c, 1640, FLOOR + 10, 0.62, NITHIN, dict(face=-1, expr='shock', arm_l='up', arm_r='up'), 0.3)
human(c, 1180, FLOOR + 10, 0.64, RESHMA, dict(face=-1, expr='scared', arm_r='hold', hold_prop='phone'), 0.3)
human(c, 640, FLOOR + 10, 0.7, ARJUN, dict(face=1, expr='smug', arm_r='point', arm_l='hip'), 0.3)
ticket(c, 900, FLOOR + 20, 0.55, 0.3, hl=True)
c.restore()
c.rectangle(0, 0, W, 300); c.set_source_rgba(0, 0, 0, 1); c.fill()
mltext.draw(c, 'ആരാണ് ക്രിസ്മസ് പണം *മോഷ്ടിച്ചത്?*', W/2, 150, 120, color=(1, 1, 1), stroke=None, hi=(1, 0.82, 0.25), max_w=1200, max_lines=2)
s.write_to_png('/home/claude/det6/out/thumb_full.png')
from PIL import Image
im = Image.open('/home/claude/det6/out/thumb_full.png').convert('RGB'); im.save('/home/claude/det6/out/KP_Who_Stole_the_Christmas_Cash_thumb.jpg', quality=90)
im.resize((320, 180)).save('/home/claude/det6/out/thumb_small.png')
