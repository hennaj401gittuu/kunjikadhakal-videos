import sys, cairo, math
sys.argv = ['x', 'none']; sys.path.insert(0, '/home/claude/det10')
exec(open('/home/claude/det10/ep10.py').read().split("if __name__ == '__main__':")[0])
import mltext
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
c.save(); c.translate(W/2, 800); c.scale(1.55, 1.55); c.translate(-930, -625)
bgs.paint(c, 'bed10'); window_live(c, 0.4, True); cage(c, 900 - 170, 395 + 12, 0.85, 0.1, 1.0)
notes(c, 775, 372, 0.3, 0.6)
human(c, 480, F + 60, SI*1.25, KURIACHAN, dict(face=1, expr='scared', arm_l='up', arm_r='up'), 0.3)
human(c, 1380, F + 60, SI*1.25, PAULSON, dict(face=-1, expr='shock', arm_l='up', arm_r='hold', hold_prop='umb'), 0.3)
human(c, 1010, F + 40, SI*1.25, ARJUN, dict(face=-1, expr='think', arm_l='hip', arm_r='chin'), 0.3)
glow(c, 745, 720, 260, (1, 0.95, 0.8), 0.6); jewel_box(c, 745, 845, 1.15, 1.0, True, 0.75)
c.restore()
c.rectangle(0, 0, W, 300); c.set_source_rgba(0, 0, 0, 1); c.fill()
mltext.draw(c, 'ആരാണ് വജ്രമാല *മോഷ്ടിച്ചത്?*', W/2, 150, 150, color=(1, 1, 1), stroke=None, hi=(1, 0.82, 0.25), max_w=1780, max_lines=1)
s.write_to_png(OUT + '/thumb_full.png')
from PIL import Image
im = Image.open(OUT + '/thumb_full.png').convert('RGB').resize((1280, 720), Image.LANCZOS); im.save(OUT + '/KP_Who_Stole_the_Diamond_Necklace_thumb.jpg', quality=92); im.resize((320, 180), Image.LANCZOS).save(OUT + '/thumb_small.png')
