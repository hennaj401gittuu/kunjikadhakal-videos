import sys, cairo, math
sys.argv = ['x', 'none']
sys.path.insert(0, '/home/claude/det8')
exec(open('/home/claude/det8/ep8.py').read().split("if __name__ == '__main__':")[0])
import mltext
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
c.save(); c.translate(W/2, H/2 + 170); c.scale(1.18, 1.18); c.translate(-900, -700)
bgs.paint(c, 'yard8_night')
door_leaf(c, DOOR, 'open', 0.3)
elephant8(c, SHED_EL[0], SHED_EL[1], 1.05, 1, 0.3, scared=1.0)
fireworks(c, 0.35, 'white', 900, 1800, 60, 250, 3, seed=4)
glow(c, 1150, 700, 500, (1, 0.9, 0.6), 0.25)
human(c, 1330, YARD, SE*1.3, MADHAVAN, dict(face=-1, expr='shock', arm_l='up', arm_r='up'), 0.3)
human(c, 1080, YARD, SE*1.3, PRAKASH, dict(face=-1, expr='scared', arm_r='up', arm_l='up'), 0.3)
human(c, 640, YARD, SE*1.35, ARJUN, dict(face=1, expr='smug', arm_r='point', arm_l='hip'), 0.3)
wbox(c, 860, YARD + 30, 0.55, 'open', 0.3)
nett(c, 860, 560, 0.5, 1.0, 0.3)
c.restore()
c.rectangle(0, 0, W, 300); c.set_source_rgba(0, 0, 0, 1); c.fill()
mltext.draw(c, 'ആരാണ് സ്വർണ്ണ നെറ്റിപ്പട്ടം *മോഷ്ടിച്ചത്?*', W/2, 150, 120, color=(1, 1, 1), stroke=None, hi=(1, 0.82, 0.25), max_w=1200, max_lines=2)
s.write_to_png('/home/claude/det8/out/thumb_full.png')
from PIL import Image
im = Image.open('/home/claude/det8/out/thumb_full.png').convert('RGB'); im.save('/home/claude/det8/out/KP_Who_Stole_the_Golden_Nettipattam_thumb.jpg', quality=90)
im.resize((320, 180)).save('/home/claude/det8/out/thumb_small.png')
